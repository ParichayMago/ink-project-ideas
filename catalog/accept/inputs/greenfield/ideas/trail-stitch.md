# trail-stitch — Trail Stitch

## Persona

Hiker and GPS editor

## Stack

- Language: Python
- Build: python3 -m compileall -q src
- Test: python3 -m unittest discover -s tests
- Marker: pyproject.toml
- Starter: Start with a pyproject.toml, src/main.py, and a unittest folder that prints the project name and a local smoke check.

## Product thinking

I combine overlapping records of the same outing and need gaps, pauses and repairs to stay visible.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Join overlapping tracks** (add) | Import overlapping tracks and inspect the joined timeline. | Join A and B. Count five chronological fixes with one copy of the shared 10:02 fix. Final exercise: Import B then A, choose the same conflict resolution and compare the ordered coordinates and source labels. | Make two small GPX tracks on the equator. A logs longitudes 0.000, 0.001, 0.002 at 10:00, 10:01, 10:02 UTC. B logs 0.002, 0.003, 0.004 at 10:02, 10:03, 10:04. Make a second version of B by shifting all three timestamps forward 18 minutes, to 10:20, 10:21, and 10:22 UTC. Keep the coordinates unchanged. | See S1 | None new |
| 2 | **Keep gaps honest** (add) | Represent missing time and distance explicitly during cleanup. | Load the 10:20 variant. Inspect the boundary for an explicit gap and a duration of 18 minutes after 10:02. Final exercise: Mark another split, undo it, and check the genuine 18-minute gap and prior source choice survive. | Make two small GPX tracks on the equator. A logs longitudes 0.000, 0.001, 0.002 at 10:00, 10:01, 10:02 UTC. B logs 0.002, 0.003, 0.004 at 10:02, 10:03, 10:04. Make a second version of B by shifting all three timestamps forward 18 minutes, to 10:20, 10:21, and 10:22 UTC. Keep the coordinates unchanged. | See S2 | None new |
| 3 | **Export a trustworthy walk** (support) | Produce a GPX file that another reader can interpret without filling gaps. | Export the gapped walk and parse it with an independent XML reader. Check for two track segments and chronological fixes in each. Final exercise: Compare the note with the conflicting fix, chosen source and number of gaps. Verify both source files are byte-identical to their originals. | Make two small GPX tracks on the equator. A logs longitudes 0.000, 0.001, 0.002 at 10:00, 10:01, 10:02 UTC. B logs 0.002, 0.003, 0.004 at 10:02, 10:03, 10:04. Make a second version of B by shifting all three timestamps forward 18 minutes, to 10:20, 10:21, and 10:22 UTC. Keep the coordinates unchanged. | See S3 | None new |
| 4 | **Review alternate track matches** (add) | Choose between repeated visits to the same point. | The chosen join links the intended visits without altering the other segment. | An out-and-back route that passes the same junction twice. | From observed results | None new |
| 5 | **Read changing device formats** (support) | Compare GPX with an alternate timestamped export. | Position and time align while the unsupported field is reported. | Two variants with identical times and one unknown field. | From observed results | None new |
| 6 | **Preserve annotations while editing** (add) | Keep named stops tied to stable trace points. | Removing a duplicate segment preserves the correct marker. | A route with a shelter marker near two similar bends. | From observed results | None new |
| 7 | **Apply reversible cleanup** (add) | Record edits to noise and duplicate readings. | Undo restores original samples and redo reproduces the cleanup result. | A stationary pause with jitter and two moved measurements. | From observed results | None new |
| 8 | **Review sparse or contradictory inputs** (reliability) | Keep conflicting clocks and gaps separate for user choice. | The conflict is visible and no infeasible movement is assumed. | Two segments with overlapping timestamps kilometers apart. | From observed results | None new |
| 9 | **Work with a multi-day trek** (optimise) | Index and display several days without losing small gaps. | Daily summaries and gap counts agree with the reference. | Generated tracks with midnight boundaries and ten known gaps. | From observed results | None new |
| 10 | **Publish an auditable walk archive** (add) | Export cleaned tracks and an edit log without merging unknown intervals. | A fresh reader finds the same segment boundaries, gaps and stops. | A trail with labeled stops and an unresolved tunnel gap. | From observed results | None new |

## Session plans

### S1 — Join overlapping tracks (add)

**Turn-1 intent:** Import overlapping tracks and inspect the joined timeline.

**Fixtures:** Make two small GPX tracks on the equator. A logs longitudes 0.000, 0.001, 0.002 at 10:00, 10:01, 10:02 UTC. B logs 0.002, 0.003, 0.004 at 10:02, 10:03, 10:04. Make a second version of B by shifting all three timestamps forward 18 minutes, to 10:20, 10:21, and 10:22 UTC. Keep the coordinates unchanged.

**Hidden checks:** Join A and B. Count five chronological fixes with one copy of the shared 10:02 fix. Final exercise: Import B then A, choose the same conflict resolution and compare the ordered coordinates and source labels.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| When the join works | I’d like to know which device contributed the point at the handoff. | Inspect 10:01, 10:02, and 10:03. Expect A, both sources, and B respectively. |
| After checking sources | The devices sometimes disagree at the same timestamp. Show me the choice. | Move B’s 10:02 fix away from A’s. Confirm the disagreement is visible and picking one does not alter either input. |
| Once the handoff is clear | I dropped the files in the opposite order this time. Should I get the same walk? | Import B then A, choose the same conflict resolution and compare the ordered coordinates and source labels. |

### S2 — Keep gaps honest (add)

**Turn-1 intent:** Represent missing time and distance explicitly during cleanup.

**Fixtures:** Make two small GPX tracks on the equator. A logs longitudes 0.000, 0.001, 0.002 at 10:00, 10:01, 10:02 UTC. B logs 0.002, 0.003, 0.004 at 10:02, 10:03, 10:04. Make a second version of B by shifting all three timestamps forward 18 minutes, to 10:20, 10:21, and 10:22 UTC. Keep the coordinates unchanged.

**Hidden checks:** Load the 10:20 variant. Inspect the boundary for an explicit gap and a duration of 18 minutes after 10:02. Final exercise: Mark another split, undo it, and check the genuine 18-minute gap and prior source choice survive.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| When gaps show up | A normal one-minute sample interval shouldn’t be giving me gap warnings. | Try a five-minute threshold on both fixtures. Expect no warning on the original and one on the delayed variant. |
| After finding the real gap | Can I compare recorded distance with the straight-line jump across that gap? | Move the first resumed fix farther away. Verify the jump is reported separately and never increases the recorded segment total. |
| When reviewing the jump | I accidentally marked the wrong boundary. Let me undo just that edit. | Mark another split, undo it, and check the genuine 18-minute gap and prior source choice survive. |

### S3 — Export a trustworthy walk (support)

**Turn-1 intent:** Produce a GPX file that another reader can interpret without filling gaps.

**Fixtures:** Make two small GPX tracks on the equator. A logs longitudes 0.000, 0.001, 0.002 at 10:00, 10:01, 10:02 UTC. B logs 0.002, 0.003, 0.004 at 10:02, 10:03, 10:04. Make a second version of B by shifting all three timestamps forward 18 minutes, to 10:20, 10:21, and 10:22 UTC. Keep the coordinates unchanged.

**Hidden checks:** Export the gapped walk and parse it with an independent XML reader. Check for two track segments and chronological fixes in each. Final exercise: Compare the note with the conflicting fix, chosen source and number of gaps. Verify both source files are byte-identical to their originals.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After export | My phone logs local offsets. I don’t want those points shifting by hours. | Represent 10:02 UTC as 11:02+01:00 on one device. Export and verify both instants resolve to the same time. |
| Once times line up | Some points have no elevation. Keep that different from sea level. | Give one point zero elevation and omit elevation on its neighbor. Reopen the exported file and distinguish zero from missing. |
| Before filing it away | Give me a short note of the choices I made at the join. | Compare the note with the conflicting fix, chosen source and number of gaps. Verify both source files are byte-identical to their originals. |

### S4 — Review alternate track matches (add)

**Turn-1 intent:** Choose between repeated visits to the same point.

**Fixtures:** An out-and-back route that passes the same junction twice.

**Hidden checks:** The chosen join links the intended visits without altering the other segment.

### S5 — Read changing device formats (support)

**Turn-1 intent:** Compare GPX with an alternate timestamped export.

**Fixtures:** Two variants with identical times and one unknown field.

**Hidden checks:** Position and time align while the unsupported field is reported.

### S6 — Preserve annotations while editing (add)

**Turn-1 intent:** Keep named stops tied to stable trace points.

**Fixtures:** A route with a shelter marker near two similar bends.

**Hidden checks:** Removing a duplicate segment preserves the correct marker.

### S7 — Apply reversible cleanup (add)

**Turn-1 intent:** Record edits to noise and duplicate readings.

**Fixtures:** A stationary pause with jitter and two moved measurements.

**Hidden checks:** Undo restores original samples and redo reproduces the cleanup result.

### S8 — Review sparse or contradictory inputs (reliability)

**Turn-1 intent:** Keep conflicting clocks and gaps separate for user choice.

**Fixtures:** Two segments with overlapping timestamps kilometers apart.

**Hidden checks:** The conflict is visible and no infeasible movement is assumed.

### S9 — Work with a multi-day trek (optimise)

**Turn-1 intent:** Index and display several days without losing small gaps.

**Fixtures:** Generated tracks with midnight boundaries and ten known gaps.

**Hidden checks:** Daily summaries and gap counts agree with the reference.

### S10 — Publish an auditable walk archive (add)

**Turn-1 intent:** Export cleaned tracks and an edit log without merging unknown intervals.

**Fixtures:** A trail with labeled stops and an unresolved tunnel gap.

**Hidden checks:** A fresh reader finds the same segment boundaries, gaps and stops.

[Source idea](https://github.com/ParichayMago/ink-project-ideas/blob/main/ideas/trail-stitch.md)
