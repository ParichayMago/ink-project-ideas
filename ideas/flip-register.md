# Flip Register

**Stop-motion animation.** A stop-motion animator bumped the camera between exposures. Build a desktop review tool for registering frames without repainting them.

## Practice fixture

Create three 100×100 PNGs with two fixed corner marks and a moving red square. In frame two shift the entire image by (+3,+2) pixels. Give the frames names ending in 1, 2, and 10.

## Milestone map

1. [See the bump](#milestone-1-see-the-bump)
2. [Correct a single frame](#milestone-2-correct-a-single-frame)
3. [Export the registered sequence](#milestone-3-export-the-registered-sequence)

## Milestone 1. See the bump

**Done when** — Load a sequence and compare adjacent frames against a stable reference.

| Turn | When to use it | Example prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Open | Something jumps in my little animation. Help me see which frame moved. | Load the three images. Step through 1, 2, 10 in numeric order and identify the shifted corner marks in frame two. |
| 2 | Once the jump is visible | I’d like to fade the previous frame in while I line things up. | Sweep the overlay from zero to full. At each extreme exactly one source is visible and the middle reveals both corner marks. |
| 3 | After comparing neighbors | The moving red square distracts me. Let me watch a fixed part of the set. | Focus the view on one corner. Step back and forth and check the viewed area stays registered to the same canvas coordinates. |
| 4 | Once the corner tells the story | Let me flick between just these two frames without advancing the whole sequence. | Toggle the selected pair several times. Check the third frame is never shown and leaving comparison restores the original playhead. |

## Milestone 2. Correct a single frame

**Done when** — Apply reversible alignment changes while preserving the subject’s motion.

| Turn | When to use it | Example prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Open | Help me straighten that one bumped frame without touching the rest of the shot. | Move frame two by −3,−2 pixels. Overlay the corner marks and verify both coincide to one pixel. |
| 2 | After alignment | I need to compare my correction with the untouched take. | Toggle before/after twice. The correction returns exactly and the other frames keep zero translation. |
| 3 | When the corners agree | The red square is supposed to move. Make it easy to check I haven’t pinned the subject instead. | Track the square against the fixed corner. After correction the intended subject displacement is still visible. |
| 4 | After trying another adjustment | I went one nudge too far. Undo just that last nudge. | Apply two single-pixel edits, undo one and inspect the indicated offset. Confirm the first edit remains. |

## Milestone 3. Export the registered sequence

**Done when** — Make a new image sequence with predictable borders, names, and timing.

| Turn | When to use it | Example prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Open | I want to hand the corrected shot to an editor as ordinary image frames. | Export into a fresh folder. Verify frame count, order, image dimensions, corner alignment and unchanged source hashes. |
| 2 | After seeing the edges | I’d rather crop all frames to the area they have in common. | Using only the known (−3,−2) correction on frame two, check an integer-aligned common crop of 97×98 pixels across all frames. |
| 3 | When the crop looks good | Hold the last pose for two extra beats in the export. | At one output frame per beat, check five files in sequence and identical final three frames. |
| 4 | Before rendering a second version | Let me reopen a project tomorrow and reproduce this export. | Restart, reopen and export to a second folder. Compare decoded pixel arrays, frame order, crop and the final hold. |

[Back to all projects](../README.md)
