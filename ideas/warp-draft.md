# Warp Draft

**Textile design.** A weaver wants to predict a swatch before threading a small loom. Build a draft editor in which changing one decision immediately changes the cloth preview.

## Practice fixture

Use four warp ends threaded on shafts 1,2,1,2. Start with two treadles, each lifting one shaft, and alternate the treadles for four picks. Use visibly different warp and weft colors.

## Milestone map

1. [Read a swatch](#milestone-1-read-a-swatch)
2. [Explore repeats and floats](#milestone-2-explore-repeats-and-floats)
3. [Take the draft to the loom](#milestone-3-take-the-draft-to-the-loom)

## Milestone 1. Read a swatch

**Done when** — Turn a tiny draft into a drawdown showing which thread is on top.

| Turn | When to use it | Example prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Open | I’d like to see what my little weaving draft will look like as cloth. | Enter the fixture. Check the 4×4 preview alternates warp and weft on every row and reverses on the next pick. |
| 2 | When the checkerboard appears | Let me point at a square and understand why that thread is showing. | Inspect an adjacent warp-up and weft-up pair. Trace the indicated end, shaft, treadle, and pick against the fixture. |
| 3 | After the explanation works | I want to experiment by changing just one warp end. | Rethread the second end onto shaft 1. Verify only that column changes and undo restores all sixteen cells. |
| 4 | When the draft edits cleanly | I work with similar yarn colors. Give me a way to read the structure anyway. | Give both yarns the same color. Use the structural view to identify the same up/down pattern as before. |

## Milestone 2. Explore repeats and floats

**Done when** — Repeat a draft and expose long runs of a single thread.

| Turn | When to use it | Example prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Open | A tiny swatch can hide trouble at the repeat. Show me a larger piece of this pattern. | Tile the 4×4 draft to 12×12. Inspect boundaries at rows and columns 4 and 8 against a hand-tiled copy. |
| 2 | When repeats line up | Help me spot long floats before I put this on the loom. | Create a three-cell horizontal run surrounded by opposite cells. With a threshold of three, highlight those exact three. |
| 3 | After a basic float is found | A float can run right through the join between repeats. Can you show that? | Construct a repeat with two matching cells at one end and one at the other. Confirm the joined run is reported as length three. |
| 4 | Once the warning is useful | Let me try a fix and see whether I actually removed the float. | Change one contributing cell via the draft, verify the warning clears, and undo to reproduce it. |

## Milestone 3. Take the draft to the loom

**Done when** — Carry the draft and current weaving position between work sessions.

| Turn | When to use it | Example prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Open | I need a loom-side copy that tells me what to do on each pick. | Export or print a four-pick working sheet. Match every pick and treadle to the source draft. |
| 2 | After using the sheet | I want to stop after pick three and know where to start tomorrow. | Mark pick three complete, restart, and check that pick four is next. |
| 3 | When resume works | I changed the repeat length. Please help me notice that my old place may be stale. | Save a position, then shorten the sequence below that position. Reopen and verify a valid, clearly identified pick. |
| 4 | Before packing up | Could another weaver open this on a machine without my preferences? | Transfer the saved draft to a fresh profile. Compare threading, treadling, colors, dimensions, and the exported working order. |

[Back to all projects](../README.md)
