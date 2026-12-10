# warp-draft — Warp Draft

## Persona

Handweaver

## Stack

- Language: Python
- Build: python3 -m compileall -q src
- Test: python3 -m unittest discover -s tests
- Marker: pyproject.toml
- Starter: Start with a pyproject.toml, src/main.py, and a unittest folder that prints the project name and a local smoke check.

## Product thinking

I draft simple weaving structures and need an accurate drawdown I can take to the loom.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Read a swatch** (add) | Turn a tiny draft into a drawdown showing which thread is on top. | Enter the fixture. Check the 4×4 preview alternates warp and weft on every row and reverses on the next pick. Final exercise: Give both yarns the same color. Use the structural view to identify the same up/down pattern as before. | Use four warp ends threaded on shafts 1,2,1,2. Start with two treadles, each lifting one shaft, and alternate the treadles for four picks. Use visibly different warp and weft colors. | See S1 | None new |
| 2 | **Explore repeats and floats** (add) | Repeat a draft and expose long runs of a single thread. | Tile the 4×4 draft to 12×12. Inspect boundaries at rows and columns 4 and 8 against a hand-tiled copy. Final exercise: Change one contributing cell via the draft, verify the warning clears, and undo to reproduce it. | Use four warp ends threaded on shafts 1,2,1,2. Start with two treadles, each lifting one shaft, and alternate the treadles for four picks. Use visibly different warp and weft colors. | See S2 | None new |
| 3 | **Take the draft to the loom** (add) | Carry the draft and current weaving position between work sessions. | Export or print a four-pick working sheet. Match every pick and treadle to the source draft. Final exercise: Transfer the saved draft to a fresh profile. Compare threading, treadling, colors, dimensions, and the exported working order. | Use four warp ends threaded on shafts 1,2,1,2. Start with two treadles, each lifting one shaft, and alternate the treadles for four picks. Use visibly different warp and weft colors. | See S3 | None new |
| 4 | **Edit shaft and treadle assignments** (add) | Change one assignment and compare the drawdown. | Only cells affected by the chosen assignment change. | A four-shaft draft with a repeated treadling sequence. | From observed results | None new |
| 5 | **Load a weaving interchange file** (support) | Read threading, tie-up and treadling without losing labels. | Known fields round-trip and the unsupported section is named. | A small labeled WIF-style fixture and an unsupported section. | From observed results | None new |
| 6 | **Plan color order** (add) | Assign warp and weft colors and review crossings. | Drawdown colors follow the visible thread at each checked crossing. | A two-color stripe with a distinctive reversed row. | From observed results | None new |
| 7 | **Review cloth measurements** (add) | Connect repeat length, width and ends per inch to a preview. | Displayed dimensions agree with manual calculation. | A draft with known density and repeat count. | From observed results | None new |
| 8 | **Compare pattern revisions** (add) | Keep past variants and see what changed in their structures. | The structural diff highlights only revised picks. | Two drafts with different pick order and unchanged threading. | From observed results | None new |
| 9 | **Work on a larger repeat** (optimise) | Inspect long floats without expanding every repeat onscreen. | The summary identifies the correct length, direction and location. | A long seeded draft containing one known longest float. | From observed results | None new |
| 10 | **Print a loom-ready work sheet** (add) | Include threading, color sequence and selected progress markers. | Printed and reopened plans identify the same next pick. | A saved cloth plan stopped midway through a repeat. | From observed results | None new |

## Session plans

### S1 — Read a swatch (add)

**Turn-1 intent:** Turn a tiny draft into a drawdown showing which thread is on top.

**Fixtures:** Use four warp ends threaded on shafts 1,2,1,2. Start with two treadles, each lifting one shaft, and alternate the treadles for four picks. Use visibly different warp and weft colors.

**Hidden checks:** Enter the fixture. Check the 4×4 preview alternates warp and weft on every row and reverses on the next pick. Final exercise: Give both yarns the same color. Use the structural view to identify the same up/down pattern as before.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| When the checkerboard appears | Let me point at a square and understand why that thread is showing. | Inspect an adjacent warp-up and weft-up pair. Trace the indicated end, shaft, treadle, and pick against the fixture. |
| After the explanation works | I want to experiment by changing just one warp end. | Rethread the second end onto shaft 1. Verify only that column changes and undo restores all sixteen cells. |
| When the draft edits cleanly | I work with similar yarn colors. Give me a way to read the structure anyway. | Give both yarns the same color. Use the structural view to identify the same up/down pattern as before. |

### S2 — Explore repeats and floats (add)

**Turn-1 intent:** Repeat a draft and expose long runs of a single thread.

**Fixtures:** Use four warp ends threaded on shafts 1,2,1,2. Start with two treadles, each lifting one shaft, and alternate the treadles for four picks. Use visibly different warp and weft colors.

**Hidden checks:** Tile the 4×4 draft to 12×12. Inspect boundaries at rows and columns 4 and 8 against a hand-tiled copy. Final exercise: Change one contributing cell via the draft, verify the warning clears, and undo to reproduce it.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| When repeats line up | Help me spot long floats before I put this on the loom. | Create a three-cell horizontal run surrounded by opposite cells. With a threshold of three, highlight those exact three. |
| After a basic float is found | A float can run right through the join between repeats. Can you show that? | Construct a repeat with two matching cells at one end and one at the other. Confirm the joined run is reported as length three. |
| Once the warning is useful | Let me try a fix and see whether I actually removed the float. | Change one contributing cell via the draft, verify the warning clears, and undo to reproduce it. |

### S3 — Take the draft to the loom (add)

**Turn-1 intent:** Carry the draft and current weaving position between work sessions.

**Fixtures:** Use four warp ends threaded on shafts 1,2,1,2. Start with two treadles, each lifting one shaft, and alternate the treadles for four picks. Use visibly different warp and weft colors.

**Hidden checks:** Export or print a four-pick working sheet. Match every pick and treadle to the source draft. Final exercise: Transfer the saved draft to a fresh profile. Compare threading, treadling, colors, dimensions, and the exported working order.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After using the sheet | I want to stop after pick three and know where to start tomorrow. | Mark pick three complete, restart, and check that pick four is next. |
| When resume works | I changed the repeat length. Please help me notice that my old place may be stale. | Save a position, then shorten the sequence below that position. Reopen and verify a valid, clearly identified pick. |
| Before packing up | Could another weaver open this on a machine without my preferences? | Transfer the saved draft to a fresh profile. Compare threading, treadling, colors, dimensions, and the exported working order. |

### S4 — Edit shaft and treadle assignments (add)

**Turn-1 intent:** Change one assignment and compare the drawdown.

**Fixtures:** A four-shaft draft with a repeated treadling sequence.

**Hidden checks:** Only cells affected by the chosen assignment change.

### S5 — Load a weaving interchange file (support)

**Turn-1 intent:** Read threading, tie-up and treadling without losing labels.

**Fixtures:** A small labeled WIF-style fixture and an unsupported section.

**Hidden checks:** Known fields round-trip and the unsupported section is named.

### S6 — Plan color order (add)

**Turn-1 intent:** Assign warp and weft colors and review crossings.

**Fixtures:** A two-color stripe with a distinctive reversed row.

**Hidden checks:** Drawdown colors follow the visible thread at each checked crossing.

### S7 — Review cloth measurements (add)

**Turn-1 intent:** Connect repeat length, width and ends per inch to a preview.

**Fixtures:** A draft with known density and repeat count.

**Hidden checks:** Displayed dimensions agree with manual calculation.

### S8 — Compare pattern revisions (add)

**Turn-1 intent:** Keep past variants and see what changed in their structures.

**Fixtures:** Two drafts with different pick order and unchanged threading.

**Hidden checks:** The structural diff highlights only revised picks.

### S9 — Work on a larger repeat (optimise)

**Turn-1 intent:** Inspect long floats without expanding every repeat onscreen.

**Fixtures:** A long seeded draft containing one known longest float.

**Hidden checks:** The summary identifies the correct length, direction and location.

### S10 — Print a loom-ready work sheet (add)

**Turn-1 intent:** Include threading, color sequence and selected progress markers.

**Fixtures:** A saved cloth plan stopped midway through a repeat.

**Hidden checks:** Printed and reopened plans identify the same next pick.

[Source idea](https://github.com/ParichayMago/ink-project-ideas/blob/main/ideas/warp-draft.md)
