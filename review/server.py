"""Local HTTP viewer. Only the review endpoint can change the catalog."""

import json
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path
from urllib.parse import urlsplit

from .catalog import decide, list_cards, locate_card, read_card

STATIC = Path(__file__).resolve().parent
ASSETS = {"/": ("index.html", "text/html"), "/app.js": ("app.js", "text/javascript"),
          "/style.css": ("style.css", "text/css")}


def serve(root, port):
    class Handler(BaseHTTPRequestHandler):
        def reply(self, status, content, content_type):
            self.send_response(status)
            self.send_header("Content-Type", f"{content_type}; charset=utf-8")
            self.send_header("Content-Length", str(len(content)))
            self.send_header("Cache-Control", "no-store")
            self.send_header("X-Content-Type-Options", "nosniff")
            self.send_header("Content-Security-Policy", "default-src 'self'; frame-ancestors 'none'")
            self.end_headers()
            self.wfile.write(content)

        def json_reply(self, status, value):
            self.reply(status, json.dumps(value).encode("utf-8"), "application/json")

        def local_host(self):
            expected = self.server.server_port
            host = self.headers.get("Host", "")
            return host in (f"127.0.0.1:{expected}", f"localhost:{expected}")

        def do_GET(self):
            if not self.local_host():
                self.json_reply(403, {"error": "Use the local viewer address."})
                return
            path = urlsplit(self.path).path
            try:
                if path in ASSETS:
                    filename, content_type = ASSETS[path]
                    self.reply(200, (STATIC / filename).read_bytes(), content_type)
                elif path == "/api/ideas":
                    self.json_reply(200, list_cards(root))
                elif path.startswith("/api/ideas/"):
                    slug = path.removeprefix("/api/ideas/")
                    status, card_path = locate_card(root, slug)
                    self.json_reply(200, dict(read_card(card_path), status=status))
                else:
                    self.json_reply(404, {"error": "Page not found."})
            except FileNotFoundError:
                self.json_reply(404, {"error": "Project not found."})
            except (OSError, ValueError) as exc:
                self.json_reply(400, {"error": str(exc)})

        def do_POST(self):
            origin = self.headers.get("Origin")
            if not self.local_host() or origin not in (None, "http://" + self.headers.get("Host", "")):
                self.json_reply(403, {"error": "Use the local viewer address."})
                return
            if self.path != "/api/decisions":
                self.json_reply(404, {"error": "Page not found."})
                return
            try:
                length = int(self.headers.get("Content-Length", "0"))
                if not 0 < length <= 4096 or self.headers.get_content_type() != "application/json":
                    raise ValueError("send a small JSON decision")
                body = json.loads(self.rfile.read(length))
                if not isinstance(body, dict) or not isinstance(body.get("id"), str):
                    raise ValueError("decision must include a project id")
                status = decide(root, body["id"], body.get("decision"))
                self.json_reply(200, {"id": body["id"], "status": status})
            except FileNotFoundError:
                self.json_reply(404, {"error": "Project not found."})
            except (OSError, ValueError) as exc:
                self.json_reply(400, {"error": str(exc)})

    with HTTPServer(("127.0.0.1", port), Handler) as server:
        print(f"Idea review → http://127.0.0.1:{server.server_port}/", flush=True)
        try:
            server.serve_forever()
        except KeyboardInterrupt:
            pass
