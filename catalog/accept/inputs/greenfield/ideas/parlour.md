# parlour — Interactive fiction classroom engine

## Persona

Creative writing teacher

## Stack

- Language: Python
- Build: python3 -m compileall -q src
- Test: python3 -m unittest discover -s tests
- Marker: pyproject.toml
- Starter: Start with a pyproject.toml, src/main.py, and a unittest folder that prints the project name and a local smoke check.

Proposed dependencies by session
- S5: Pydantic

## Product thinking

I want my class to write original short text adventures with understandable rules and reproducible playthroughs.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Run a room description** (add) | Load an original story with rooms and exits. | Moving through exits displays the correct room in order. | A three-room author-written classroom story. | From observed results | None new |
| 2 | **Interpret actions and objects** (add) | Support named actions with contextual object availability. | The action targets the available object and reports real ambiguity. | A small story with two identically named objects in different rooms. | From observed results | None new |
| 3 | **Track inventory and conditions** (add) | Gate a passage using an inventory item and a simple condition. | Only the prescribed route becomes available after taking the item. | A hand-authored branch with two routes and one key. | From observed results | None new |
| 4 | **Write alternative dialogue choices** (add) | Represent choices without rewriting unrelated story state. | Response text and story flags match each route. | A conversation with two responses and one optional return path. | From observed results | None new |
| 5 | **Save and restore progress** (support) | Reload a game state across local sessions. | The continued story reaches the same outcome as uninterrupted play. | A save with inventory, flags and NPC context. | From observed results | Pydantic |
| 6 | **Validate a draft story** (add) | Report missing destinations and unreachable scenes. | Diagnostics identify both separately. | One dangling exit and one intentionally unreachable ending. | From observed results | None new |
| 7 | **Replay a playtest** (add) | Capture the sequence of authored actions and decisions. | Replays yield the expected final state in both cases. | Two distinct paths to one scene with different inventory. | From observed results | None new |
| 8 | **Handle revised stories and old saves** (reliability) | Explain version mismatches and handle a declared rename. | Mapped objects survive and unsupported content triggers a warning. | A renamed object and one save referring to removed content. | From observed results | None new |
| 9 | **Prepare classroom review** (support) | Review student playtest files and show rule coverage. | Coverage identifies the untested ending without judging story quality. | Synthetic playthroughs exercising two of three endings. | From observed results | None new |
| 10 | **Package a story for class** (add) | Export authored files, rules and independent playthroughs. | A clean local install reproduces both routes. | An original multi-room story with two submitted routes. | From observed results | None new |

## Session plans

### S1 — Run a room description (add)

**Turn-1 intent:** Load an original story with rooms and exits.

**Fixtures:** A three-room author-written classroom story.

**Hidden checks:** Moving through exits displays the correct room in order.

### S2 — Interpret actions and objects (add)

**Turn-1 intent:** Support named actions with contextual object availability.

**Fixtures:** A small story with two identically named objects in different rooms.

**Hidden checks:** The action targets the available object and reports real ambiguity.

### S3 — Track inventory and conditions (add)

**Turn-1 intent:** Gate a passage using an inventory item and a simple condition.

**Fixtures:** A hand-authored branch with two routes and one key.

**Hidden checks:** Only the prescribed route becomes available after taking the item.

### S4 — Write alternative dialogue choices (add)

**Turn-1 intent:** Represent choices without rewriting unrelated story state.

**Fixtures:** A conversation with two responses and one optional return path.

**Hidden checks:** Response text and story flags match each route.

### S5 — Save and restore progress (support)

**Turn-1 intent:** Reload a game state across local sessions.

**Fixtures:** A save with inventory, flags and NPC context.

**Hidden checks:** The continued story reaches the same outcome as uninterrupted play.

### S6 — Validate a draft story (add)

**Turn-1 intent:** Report missing destinations and unreachable scenes.

**Fixtures:** One dangling exit and one intentionally unreachable ending.

**Hidden checks:** Diagnostics identify both separately.

### S7 — Replay a playtest (add)

**Turn-1 intent:** Capture the sequence of authored actions and decisions.

**Fixtures:** Two distinct paths to one scene with different inventory.

**Hidden checks:** Replays yield the expected final state in both cases.

### S8 — Handle revised stories and old saves (reliability)

**Turn-1 intent:** Explain version mismatches and handle a declared rename.

**Fixtures:** A renamed object and one save referring to removed content.

**Hidden checks:** Mapped objects survive and unsupported content triggers a warning.

### S9 — Prepare classroom review (support)

**Turn-1 intent:** Review student playtest files and show rule coverage.

**Fixtures:** Synthetic playthroughs exercising two of three endings.

**Hidden checks:** Coverage identifies the untested ending without judging story quality.

### S10 — Package a story for class (add)

**Turn-1 intent:** Export authored files, rules and independent playthroughs.

**Fixtures:** An original multi-room story with two submitted routes.

**Hidden checks:** A clean local install reproduces both routes.

[Source idea](https://github.com/KothiyalAkshat99/greenfield-ideas/blob/b3f641e74ab62e49843fb212992bb5cd830f8c2d/parlour.md)
