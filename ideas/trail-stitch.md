# Trail Stitch

**Offline GPS tracks.** A hiker records one walk on two devices. Build an offline tool that can join their tracks while keeping missing evidence visible.

## Practice fixture

Make two small GPX tracks on the equator. A logs longitudes 0.000, 0.001, 0.002 at 10:00, 10:01, 10:02 UTC. B logs 0.002, 0.003, 0.004 at 10:02, 10:03, 10:04. Make a second version of B by shifting all three timestamps forward 18 minutes, to 10:20, 10:21, and 10:22 UTC. Keep the coordinates unchanged.

## Milestone map

1. [Join overlapping tracks](#milestone-1-join-overlapping-tracks)
2. [Keep gaps honest](#milestone-2-keep-gaps-honest)
3. [Export a trustworthy walk](#milestone-3-export-a-trustworthy-walk)

## Milestone 1. Join overlapping tracks

**Done when** — Import overlapping tracks and inspect the joined timeline.

| Turn | When to use it | Example prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Open | My watch died and my phone caught the rest of the walk. Help me put them together. | Join A and B. Count five chronological fixes with one copy of the shared 10:02 fix. |
| 2 | When the join works | I’d like to know which device contributed the point at the handoff. | Inspect 10:01, 10:02, and 10:03. Expect A, both sources, and B respectively. |
| 3 | After checking sources | The devices sometimes disagree at the same timestamp. Show me the choice. | Move B’s 10:02 fix away from A’s. Confirm the disagreement is visible and picking one does not alter either input. |
| 4 | Once the handoff is clear | I dropped the files in the opposite order this time. Should I get the same walk? | Import B then A, choose the same conflict resolution and compare the ordered coordinates and source labels. |

## Milestone 2. Keep gaps honest

**Done when** — Represent missing time and distance explicitly during cleanup.

| Turn | When to use it | Example prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Open | There’s a hole where I forgot to record. Help me see it without pretending I walked a straight line. | Load the 10:20 variant. Inspect the boundary for an explicit gap and a duration of 18 minutes after 10:02. |
| 2 | When gaps show up | A normal one-minute sample interval shouldn’t be giving me gap warnings. | Try a five-minute threshold on both fixtures. Expect no warning on the original and one on the delayed variant. |
| 3 | After finding the real gap | Can I compare recorded distance with the straight-line jump across that gap? | Move the first resumed fix farther away. Verify the jump is reported separately and never increases the recorded segment total. |
| 4 | When reviewing the jump | I accidentally marked the wrong boundary. Let me undo just that edit. | Mark another split, undo it, and check the genuine 18-minute gap and prior source choice survive. |

## Milestone 3. Export a trustworthy walk

**Done when** — Produce a GPX file that another reader can interpret without filling gaps.

| Turn | When to use it | Example prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Open | I want to archive this walk in a format I can open somewhere else. | Export the gapped walk and parse it with an independent XML reader. Check for two track segments and chronological fixes in each. |
| 2 | After export | My phone logs local offsets. I don’t want those points shifting by hours. | Represent 10:02 UTC as 11:02+01:00 on one device. Export and verify both instants resolve to the same time. |
| 3 | Once times line up | Some points have no elevation. Keep that different from sea level. | Give one point zero elevation and omit elevation on its neighbor. Reopen the exported file and distinguish zero from missing. |
| 4 | Before filing it away | Give me a short note of the choices I made at the join. | Compare the note with the conflicting fix, chosen source and number of gaps. Verify both source files are byte-identical to their originals. |

[Back to all projects](../README.md)
