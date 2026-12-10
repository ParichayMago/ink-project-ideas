# filament-3d-print-slicer — Filament 3D-print slicer

## Persona

Fabrication technician who tests changes on a small, repeatable example before asking for more.

## Stack

- Language: Rust
- Build: cargo build --offline
- Test: cargo test --offline
- Marker: Cargo.toml
- Starter: Start with a Cargo binary with src/main.rs that prints the project name and a local smoke check.

## Product thinking

I work as a fabrication technician and need this tool for my local workflow. A maker turns solid models into inspectable, layer-by-layer toolpaths. Robust polygon operations, thin walls, variable layers, support generation, and motion planning interact.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Layer geometry** (add) | Show me what this hollow part looks like one slice at a time. | At several heights count contour loops and compare dimensions with the input. Final exercise: Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — the outline changes at the ledge, the first wide slice follows the sampling rule, and the same outlines are produced. | Slice a box with a through-hole. | See S1 | None new |
| 2 | **Shells and bridges** (add) | I want to know where a new layer starts hanging over empty space. | Inspect the overhanging span and both supported ends on the first layer above the gap. Final exercise: Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — bridge ends land on both walls, the span still lands on the narrow wall, and anchors follow the rotated walls. | Slice a stepped ledge and a simple bridge over two posts. | See S2 | None new |
| 3 | **Deposition paths** (add) | I want to see what actually gets filled around thin walls and holes. | Inspect perimeter and infill coverage and verify no extrusion crosses the through-hole. Final exercise: Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — the crossing move has no extrusion, each deposition path stays on an island, and travel moves still add no material. | Slice a thin-wall coupon. | See S3 | None new |
| 4 | **Layer inspection** (add) | Help me explain an odd patch in the planned print before exporting it. | Cross-check the segment’s physical height and extrusion role in the path list. Final exercise: Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — both tools are initially visible, only the other tool’s paths remain, and hidden paths from the prior layer disappear. | Pick a visible segment and identify its layer and role. | See S4 | None new |
| 5 | **Toolpath export** (support) | Let me compare two slicing profiles before using a printer. | Check travel versus extrusion, the bounding box, and material estimates using the same filament diameter. Final exercise: Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — its coordinates include the translation, decoded physical corners agree, and only that copy’s coordinates shift. | Render both exports in an independent toolpath viewer. | See S5 | None new |
| 6 | **Adaptive layer heights** (add) | Help me spend fine layers on curves and coarse layers on flat walls. | The curved region uses the selected finer spacing. Final exercise: Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — fine layers capture its lip, the fine band follows it, and adjacent layer heights satisfy the cap. | Slice a dome over a straight base. | See S6 | None new |
| 7 | **Support structures** (add) | I want supports that hold an overhang and can actually be removed. | Support reaches the designated contact region. Final exercise: Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — the channel stays clear, neighboring support can still form, and support becomes eligible inside the channel. | Slice a shelf above a base. | See S7 | None new |
| 8 | **Multi-material slicing** (add) | Help me print a part with two distinguishable materials. | Paths carry the intended tool IDs. Final exercise: Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — tool changes have explicit purge segments, its redundant change disappears, and the purge count matches the new transitions. | Assign materials to two touching volumes. | See S8 | None new |
| 9 | **Seam placement** (add) | Help me hide start marks on the back of a curved part. | Perimeter starts can be located by angle. Final exercise: Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — layer starts cluster on it, the seam follows the marked corner, and the preview shows the replacement start positions. | Slice a marked cylinder. | See S9 | None new |
| 10 | **Print-time estimation** (add) | I want realistic comparisons of two jobs before occupying a printer. | Predicted time includes acceleration. Final exercise: Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — each has a separate estimate, the short path’s estimate increases, and estimated duration increases by the dwell interval. | Estimate a straight segment under known speed limits. | See S10 | None new |

## Session plans

### S1 — Layer geometry (add)

**Turn-1 intent:** Show me what this hollow part looks like one slice at a time.

**Fixtures:** Slice a box with a through-hole.

**Hidden checks:** At several heights count contour loops and compare dimensions with the input. Final exercise: Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — the outline changes at the ledge, the first wide slice follows the sampling rule, and the same outlines are produced.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Let me scrub through the hollow section. | Count loops below, through and above the hole. |
| If a hole closes on some layers | Show me the first layer whose inner contour disappears. | Compare loops immediately below, at and above the affected height. |
| The hole opens and closes at the expected heights | Move the part up by half a layer. | Compare the sampled heights and first occupied slice. |
| The initial occupied slice is correct | Show a layer where a contour fails to close. | Feed an open test mesh and locate the gap. |
| A broken loop can be identified | Keep the original orientation when I reopen. | Match numbered slice outlines to saved heights. |
| The turn-five check passes | Let me inspect a layer exactly at a ledge. | Slice a stepped block. The outline changes at the ledge. |
| The outline changes at the ledge | Now I’d like to move the ledge by half a layer. | Move the ledge by half a layer. The first wide slice follows the sampling rule. |
| If the turn-six result differs | Can we trace what happens when we slice a stepped block? I expected this result — the outline changes at the ledge. | Capture the failing case, then repeat it once after the change. Confirm that the outline changes at the ledge. |
| The first wide slice follows the sampling rule | Now help me reverse triangle order. | Reverse triangle order. The same outlines are produced. |
| The same outlines are produced | Can we keep the turn-three example working when we reverse triangle order? Give me a repeatable check for both. | On the earlier fixture, repeat the turn-three check. Compare the sampled heights and first occupied slice. Then use the newer fixture to reverse triangle order and confirm that the same outlines are produced. |
| Both the earlier workflow and the turn-eight case pass | Give me the slices immediately above and below the ledge. | Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — the outline changes at the ledge, the first wide slice follows the sampling rule, and the same outlines are produced. |

### S2 — Shells and bridges (add)

**Turn-1 intent:** I want to know where a new layer starts hanging over empty space.

**Fixtures:** Slice a stepped ledge and a simple bridge over two posts.

**Hidden checks:** Inspect the overhanging span and both supported ends on the first layer above the gap. Final exercise: Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — bridge ends land on both walls, the span still lands on the narrow wall, and anchors follow the rotated walls.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Highlight the unsupported underside. | Inspect the ledge edge against the preceding contour. |
| If a bridge is marked supported in midair | Show which part of the previous slice supports it. | Inspect the bridge span and each post separately. |
| The overhang highlight follows the prior layer | Show where the bridge can anchor. | Count supported regions on the first bridge layer. |
| The bridge anchors are identifiable | Let me compare two layer heights. | Compare overhang classification at the same physical Z. |
| You need local control of supports | Keep support away from a chosen face. | Mark one exclusion and inspect that area and its neighbor. |
| The turn-five check passes | Can a bridge keep a perimeter anchor? | Slice a slot between walls. Bridge ends land on both walls. |
| Bridge ends land on both walls | What happens if we widen just one wall? | Widen just one wall. The span still lands on the narrow wall. |
| If the turn-six result differs | Can we trace what happens when we slice a slot between walls? I expected this result — bridge ends land on both walls. | Keep the original input and rerun the smallest failing step after the repair. Confirm that bridge ends land on both walls. |
| The span still lands on the narrow wall | Can we rotate the model a quarter turn? | Rotate the model a quarter turn. Anchors follow the rotated walls. |
| Anchors follow the rotated walls | Let’s keep a regression for the turn-four change alongside this case. It should catch a change where we rotate the model a quarter turn and lose the expected result. | On the earlier fixture, repeat the turn-four check. Compare overhang classification at the same physical Z. Then use the newer fixture to rotate the model a quarter turn and confirm that anchors follow the rotated walls. |
| Both the earlier workflow and the turn-eight case pass | Make a bridge preview with both supporting walls marked. | Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — bridge ends land on both walls, the span still lands on the narrow wall, and anchors follow the rotated walls. |

### S3 — Deposition paths (add)

**Turn-1 intent:** I want to see what actually gets filled around thin walls and holes.

**Fixtures:** Slice a thin-wall coupon.

**Hidden checks:** Inspect perimeter and infill coverage and verify no extrusion crosses the through-hole. Final exercise: Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — the crossing move has no extrusion, each deposition path stays on an island, and travel moves still add no material.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Let me compare one and two perimeters. | Count loops at the same height. |
| If a path crosses the through-hole | Separate travel from actual extrusion on that move. | Inspect extrusion change on every crossing of the empty contour. |
| Perimeters match the selected count | What happens where a wall narrows below a line width? | Use a tapered coupon and locate the transition. |
| Thin-wall behavior is visible | Show the start and end of each extrusion. | Inspect travel into the hole and count extrusion there. |
| Travel can be separated from extrusion | Rotate the same infill on the next layer. | Compare path angle and hollow-region coverage. |
| The turn-five check passes | Let me tell travel from extrusion. | Slice two isolated islands. The crossing move has no extrusion. |
| The crossing move has no extrusion | Help me add a third island. | Add a third island. Each deposition path stays on an island. |
| If the turn-six result differs | Can we trace what happens when we slice two isolated islands? I expected this result — the crossing move has no extrusion. | Record the discrepancy and retry the same steps after the fix. Confirm that the crossing move has no extrusion. |
| Each deposition path stays on an island | Next I want to reverse island order. | Reverse island order. Travel moves still add no material. |
| Travel moves still add no material | Can we compare the turn-five example with what happens when we reverse island order? I want to be able to repeat both on the next build. | On the earlier fixture, repeat the turn-five check. Compare path angle and hollow-region coverage. Then use the newer fixture to reverse island order and confirm that travel moves still add no material. |
| Both the earlier workflow and the turn-eight case pass | Show me a deposition-only view of the three separate islands. | Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — the crossing move has no extrusion, each deposition path stays on an island, and travel moves still add no material. |

### S4 — Layer inspection (add)

**Turn-1 intent:** Help me explain an odd patch in the planned print before exporting it.

**Fixtures:** Pick a visible segment and identify its layer and role.

**Hidden checks:** Cross-check the segment’s physical height and extrusion role in the path list. Final exercise: Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — both tools are initially visible, only the other tool’s paths remain, and hidden paths from the prior layer disappear.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Separate travel from deposited material. | Hide travel and inspect a crossing over the void. |
| If picking a segment selects a different layer | Show its physical Z and index under the cursor. | Pick similar paths on adjacent slices and compare heights. |
| Travel and material are distinguishable | Let me measure the gap between neighboring passes. | Compare spacing on a straight stretch with the profile. |
| Spacing matches the profile | Find the first layer a small feature disappears. | Step across a known height and record the transition. |
| The feature disappearance has a known height | Bookmark the suspicious layer for review. | Reopen and confirm height, camera and segment selection. |
| The turn-five check passes | Can I inspect just one tool on one layer? | Select a dual-color layer. Both tools are initially visible. |
| Both tools are initially visible | Can we hide one tool? | Hide one tool. Only the other tool’s paths remain. |
| If the turn-six result differs | Can we trace what happens when we select a dual-color layer? I expected this result — both tools are initially visible. | Repeat the turn-six test from its starting state. Confirm that both tools are initially visible. |
| Only the other tool’s paths remain | I’d also like to step to a single-tool layer. | Step to a single-tool layer. Hidden paths from the prior layer disappear. |
| Hidden paths from the prior layer disappear | Can we keep a regression case for what happens when we step to a single-tool layer? I’d like it exercised alongside the opening example. | On the earlier fixture, repeat the turn-one check. Pick a visible segment and identify its layer and role. Cross-check the segment’s physical height and extrusion role in the path list. Then use the newer fixture to step to a single-tool layer and confirm that hidden paths from the prior layer disappear. |
| Both the earlier workflow and the turn-eight case pass | Give the operator a single-tool proof at the layer change. | Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — both tools are initially visible, only the other tool’s paths remain, and hidden paths from the prior layer disappear. |

### S5 — Toolpath export (support)

**Turn-1 intent:** Let me compare two slicing profiles before using a printer.

**Fixtures:** Render both exports in an independent toolpath viewer.

**Hidden checks:** Check travel versus extrusion, the bounding box, and material estimates using the same filament diameter. Final exercise: Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — its coordinates include the translation, decoded physical corners agree, and only that copy’s coordinates shift.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Include the actual motion units in the output. | Verify a known 20 mm path in another reader. |
| If the viewer scales the paths incorrectly | Trace a known move from model units to output units. | Measure the same 20 mm move in both readers. |
| The external viewer reads the units | Keep profile A and profile B distinguishable. | Compare embedded settings and path totals. |
| Profile outputs are distinguishable | Tell me when generated moves exceed the chosen envelope. | Place a model partly outside and inspect the preflight. |
| Preflight identifies out-of-bounds paths | Re-export the original profile after switching back. | Compare normalized moves and total extrusion. |
| The turn-five check passes | Can the exported path return to the intended origin? | Export a translated square. Its coordinates include the translation. |
| Its coordinates include the translation | Now I’d like to switch distance mode in the preview reader. | Switch distance mode in the preview reader. Decoded physical corners agree. |
| If the turn-six result differs | Can we trace what happens when we export a translated square? I expected this result — its coordinates include the translation. | Capture the failing case, then repeat it once after the change. Confirm that its coordinates include the translation. |
| Decoded physical corners agree | Now help me export a second copy at a new offset. | Export a second copy at a new offset. Only that copy’s coordinates shift. |
| Only that copy’s coordinates shift | Can we keep the turn-three example working when we export a second copy at a new offset? Give me a repeatable check for both. | On the earlier fixture, repeat the turn-three check. Compare embedded settings and path totals. Then use the newer fixture to export a second copy at a new offset and confirm that only that copy’s coordinates shift. |
| Both the earlier workflow and the turn-eight case pass | Make a corner-coordinate check for the translated export. | Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — its coordinates include the translation, decoded physical corners agree, and only that copy’s coordinates shift. |

### S6 — Adaptive layer heights (add)

**Turn-1 intent:** Help me spend fine layers on curves and coarse layers on flat walls.

**Fixtures:** Slice a dome over a straight base.

**Hidden checks:** The curved region uses the selected finer spacing. Final exercise: Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — fine layers capture its lip, the fine band follows it, and adjacent layer heights satisfy the cap.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| The curved region uses the selected finer spacing | Set a minimum layer height. | Inspect the smallest interval. The configured limit holds. |
| If layers overlap or leave a gap | Show cumulative physical Z. | Compare adjacent layer bounds from bed to top. |
| The configured limit holds | Smooth abrupt height changes. | Plot adjacent thicknesses. Jumps obey the transition rule. |
| Jumps obey the transition rule | Keep a critical height exact. | Mark a shoulder. A boundary lands on it within tolerance. |
| A boundary lands on it within tolerance | Export and reread the varying layers. | Compare layer count, heights and top surface. |
| The turn-five check passes | Let me protect a fine horizontal groove. | Put a shallow groove on a sloped wall. Fine layers capture its lip. |
| Fine layers capture its lip | What happens if we shift the groove upward? | Shift the groove upward. The fine band follows it. |
| If the turn-six result differs | Can we trace what happens when we put a shallow groove on a sloped wall? I expected this result — fine layers capture its lip. | Keep the original input and rerun the smallest failing step after the repair. Confirm that fine layers capture its lip. |
| The fine band follows it | Can we cap the maximum step in height? | Cap the maximum step in height. Adjacent layer heights satisfy the cap. |
| Adjacent layer heights satisfy the cap | Let’s keep a regression for the turn-four change alongside this case. It should catch a change where we cap the maximum step in height and lose the expected result. | On the earlier fixture, repeat the turn-four check. Mark a shoulder. A boundary lands on it within tolerance. Then use the newer fixture to cap the maximum step in height and confirm that adjacent layer heights satisfy the cap. |
| Both the earlier workflow and the turn-eight case pass | Show the layer schedule through the protected groove. | Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — fine layers capture its lip, the fine band follows it, and adjacent layer heights satisfy the cap. |

### S7 — Support structures (add)

**Turn-1 intent:** I want supports that hold an overhang and can actually be removed.

**Fixtures:** Slice a shelf above a base.

**Hidden checks:** Support reaches the designated contact region. Final exercise: Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — the channel stays clear, neighboring support can still form, and support becomes eligible inside the channel.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Support reaches the designated contact region | Try support from the bed only. | Inspect isolated islands. The policy explains unsupported regions. |
| If support misses the shelf | Compare classified overhang and contact area. | Inspect the first supported layer from below. |
| The policy explains unsupported regions | Give support a separation gap. | Measure Z clearance. It matches the profile. |
| It matches the profile | Paint a support blocker. | Reslice. Only the blocked footprint changes. |
| Only the blocked footprint changes | Compare materials and removal access. | Inspect contact coverage and total support length in two profiles. |
| The turn-five check passes | Can I block support in a service channel? | Paint a blocker inside a channel. The channel stays clear. |
| The channel stays clear | Help me place an overhang beside it. | Place an overhang beside it. Neighboring support can still form. |
| If the turn-six result differs | Can we trace what happens when we paint a blocker inside a channel? I expected this result — the channel stays clear. | Record the discrepancy and retry the same steps after the fix. Confirm that the channel stays clear. |
| Neighboring support can still form | Next I want to remove the blocker. | Remove the blocker. Support becomes eligible inside the channel. |
| Support becomes eligible inside the channel | Can we compare the turn-five example with what happens when we remove the blocker? I want to be able to repeat both on the next build. | On the earlier fixture, repeat the turn-five check. Inspect contact coverage and total support length in two profiles. Then use the newer fixture to remove the blocker and confirm that support becomes eligible inside the channel. |
| Both the earlier workflow and the turn-eight case pass | Give me a section showing where the service channel stays open. | Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — the channel stays clear, neighboring support can still form, and support becomes eligible inside the channel. |

### S8 — Multi-material slicing (add)

**Turn-1 intent:** Help me print a part with two distinguishable materials.

**Fixtures:** Assign materials to two touching volumes.

**Hidden checks:** Paths carry the intended tool IDs. Final exercise: Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — tool changes have explicit purge segments, its redundant change disappears, and the purge count matches the new transitions.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Paths carry the intended tool IDs | Limit tool changes within a layer. | Count changes. Geometry coverage remains intact. |
| If a region uses the wrong tool | Trace mesh ownership at the boundary. | Compare tool IDs on either side of a known seam. |
| Geometry coverage remains intact | Allocate purge material. | Inspect a transition. Purge is assigned before the next part segment. |
| Purge is assigned before the next part segment | Keep registration between tools. | Apply a known offset. Alignment marks coincide. |
| Alignment marks coincide | Export the tool sequence. | Compare external preview, switch count and material totals. |
| The turn-five check passes | Can two colors share a purge tower? | Alternate tools on three layers. Tool changes have explicit purge segments. |
| Tool changes have explicit purge segments | Can we remove one color from the middle layer? | Remove one color from the middle layer. Its redundant change disappears. |
| If the turn-six result differs | Can we trace what happens when we alternate tools on three layers? I expected this result — tool changes have explicit purge segments. | Repeat the turn-six test from its starting state. Confirm that tool changes have explicit purge segments. |
| Its redundant change disappears | I’d also like to restore the color. | Restore the color. The purge count matches the new transitions. |
| The purge count matches the new transitions | Can we keep a regression case for what happens when we restore the color? I’d like it exercised alongside the opening example. | On the earlier fixture, repeat the turn-one check. Assign materials to two touching volumes. Paths carry the intended tool IDs. Then use the newer fixture to restore the color and confirm that the purge count matches the new transitions. |
| Both the earlier workflow and the turn-eight case pass | List the actual tool swaps beside their corresponding purges. | Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — tool changes have explicit purge segments, its redundant change disappears, and the purge count matches the new transitions. |

### S9 — Seam placement (add)

**Turn-1 intent:** Help me hide start marks on the back of a curved part.

**Fixtures:** Slice a marked cylinder.

**Hidden checks:** Perimeter starts can be located by angle. Final exercise: Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — layer starts cluster on it, the seam follows the marked corner, and the preview shows the replacement start positions.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Perimeter starts can be located by angle | Paint a preferred seam region. | Inspect all layers. Starts concentrate in the selected region. |
| If seams wander randomly | Show candidate starts and the active rule. | Repeat the same slice twice and compare layer start angles. |
| Starts concentrate in the selected region | Handle a layer lacking that region. | Examine the fallback. The reason is visible. |
| The reason is visible | Stagger seams on a second shell. | Compare inner and outer starts. Their relationship follows the profile. |
| Their relationship follows the profile | Reopen the orientation and paint settings. | Compare exported start coordinates against the saved preview. |
| The turn-five check passes | Let me hide a seam along a corner. | Mark one corner of a box. Layer starts cluster on it. |
| Layer starts cluster on it | Now I’d like to rotate the box on the bed. | Rotate the box on the bed. The seam follows the marked corner. |
| If the turn-six result differs | Can we trace what happens when we mark one corner of a box? I expected this result — layer starts cluster on it. | Capture the failing case, then repeat it once after the change. Confirm that layer starts cluster on it. |
| The seam follows the marked corner | Now help me exclude the marked region. | Exclude the marked region. The preview shows the replacement start positions. |
| The preview shows the replacement start positions | Can we keep the turn-three example working when we exclude the marked region? Give me a repeatable check for both. | On the earlier fixture, repeat the turn-three check. Examine the fallback. The reason is visible. Then use the newer fixture to exclude the marked region and confirm that the preview shows the replacement start positions. |
| Both the earlier workflow and the turn-eight case pass | Make a layer-start plot before and after the seam exclusion. | Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — layer starts cluster on it, the seam follows the marked corner, and the preview shows the replacement start positions. |

### S10 — Print-time estimation (add)

**Turn-1 intent:** I want realistic comparisons of two jobs before occupying a printer.

**Fixtures:** Estimate a straight segment under known speed limits.

**Hidden checks:** Predicted time includes acceleration. Final exercise: Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — each has a separate estimate, the short path’s estimate increases, and estimated duration increases by the dwell interval.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Predicted time includes acceleration | Include travel time. | Compare separated objects. Non-extrusion moves contribute to the estimate. |
| If short moves look impossibly fast | Expose the speed profile for one move. | Compare a long straight and equal-length short segments. |
| Non-extrusion moves contribute to the estimate | Model corner slowdowns. | Compare a square with a straight line. Turn penalties are visible. |
| Turn penalties are visible | Isolate warmup from motion. | Inspect the timeline. Fixed overhead is counted once. |
| Fixed overhead is counted once | Compare to a supplied machine log. | Report per-phase error and units. |
| The turn-five check passes | Can we calibrate time against two known moves? | Time a short and long straight path. Each has a separate estimate. |
| Each has a separate estimate | What happens if we lower acceleration only? | Lower acceleration only. The short path’s estimate increases. |
| If the turn-six result differs | Can we trace what happens when we time a short and long straight path? I expected this result — each has a separate estimate. | Keep the original input and rerun the smallest failing step after the repair. Confirm that each has a separate estimate. |
| The short path’s estimate increases | Can we add an explicit dwell? | Add an explicit dwell. Estimated duration increases by the dwell interval. |
| Estimated duration increases by the dwell interval | Let’s keep a regression for the turn-four change alongside this case. It should catch a change where we add an explicit dwell and lose the expected result. | On the earlier fixture, repeat the turn-four check. Inspect the timeline. Fixed overhead is counted once. Then use the newer fixture to add an explicit dwell and confirm that estimated duration increases by the dwell interval. |
| Both the earlier workflow and the turn-eight case pass | Give me a calibration sheet separating cruise, acceleration and dwell. | Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — each has a separate estimate, the short path’s estimate increases, and estimated duration increases by the dwell interval. |

[Source idea](https://github.com/ParichayMago/ink-project-ideas/blob/main/large-projects/design-engineering.md#12-filament-3d-print-slicer)
