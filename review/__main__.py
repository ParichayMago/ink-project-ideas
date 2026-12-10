"""Validate, review, or export catalog ideas."""

import argparse
from collections import Counter
from pathlib import Path

from .catalog import CATALOG, list_cards, locate_card, read_card, read_json
from .exporters import accepted_inputs, render_export, write_export
from .server import serve
from .starter import starter_files


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--catalog", type=Path, default=CATALOG)
    commands = parser.add_subparsers(dest="command", required=True)
    commands.add_parser("validate", help="validate all card files")
    web = commands.add_parser("serve", help="open the local review server")
    web.add_argument("--port", type=int, default=8765)
    bulk = commands.add_parser("export-accepted", help="render both input formats for accepted cards")
    bulk.add_argument("--output", required=True, type=Path, help="new output directory")
    export = commands.add_parser("export", help="render a handoff for one project")
    export.add_argument("idea")
    export.add_argument("target", choices=("ink", "greenfield"))
    export.add_argument("--output", required=True, type=Path)
    export.add_argument("--runtime", type=Path, help="operator-provided JSON settings file")
    export.add_argument("--preview", action="store_true", help="allow draft or unaccepted cards")
    export.add_argument("--with-starter", action="store_true", help="include a buildable smoke-test starter")
    args = parser.parse_args()

    try:
        if args.command == "validate":
            cards = list_cards(args.catalog)
            for group in ("collection", "status"):
                counts = Counter(card[group] for card in cards)
                print(", ".join(f"{name}={count}" for name, count in sorted(counts.items())))
            print(f"{len(cards)} valid cards")
        elif args.command == "serve":
            serve(args.catalog, args.port)
        elif args.command == "export-accepted":
            write_export(args.output, accepted_inputs(args.catalog))
            print(f"Accepted inputs written to {args.output}")
        else:
            status, path = locate_card(args.catalog, args.idea)
            if status != "accept" and not args.preview:
                raise ValueError("accept this idea in the viewer or use --preview")
            if not args.runtime and not args.preview:
                raise ValueError("provide --runtime for a pipeline handoff or use --preview")
            runtime = read_json(args.runtime) if args.runtime else None
            if args.runtime and not isinstance(runtime, dict):
                raise ValueError("runtime must be a JSON object")
            card = read_card(path)
            files = render_export(card, args.target, runtime)
            if args.with_starter:
                files.update({f"starter/{path}": value for path, value in starter_files(card).items()})
            write_export(args.output, files)
            label = "Preview" if args.preview else "Handoff"
            print(f"{label} written to {args.output}")
    except (OSError, ValueError) as exc:
        parser.exit(1, f"{exc}\n")


if __name__ == "__main__":
    main()
