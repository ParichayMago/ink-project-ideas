# Design, CAD, and fabrication

[Browse all 50 projects](README.md) · [How to choose a follow-up](README.md#using-a-milestone)

## 11. Parametric solid modeler

A designer edits dimensions and rebuilds a part with its feature history intact.

**Engineering depth.** Sketch solving, geometric tolerances, topology changes, and downstream references must survive edits.

**Milestones** — [Constrained sketch](#111-constrained-sketch) · [Profiles and extrusions](#112-profiles-and-extrusions) · [Feature history](#113-feature-history) · [Repeated components](#114-repeated-components) · [Interchange](#115-interchange) · [Revolve and sweep](#116-revolve-and-sweep) · [Boolean features](#117-boolean-features) · [Assembly mates](#118-assembly-mates) · [Dimensioned drawings](#119-dimensioned-drawings) · [Configuration families](#1110-configuration-families)

### 11.1 Constrained sketch

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Let me draw a bracket profile and change its width by typing a dimension. | Constrain parallel sides and a hole center. Vary the width and inspect which freedoms remain and which dimensions stay fixed. |
| 2 | If the opening check passes | Let me drag the free corner. | Identify which degrees of freedom remain. |
| 2 | If widening the bracket moves the wrong corner | Show which constraints still allow that motion. | Drag the free point and inspect fixed-face and hole-center distances. |
| 3 | The free corner moves predictably | Keep the hole centered when the plate widens. | Double width and compare both margins. |
| 4 | The hole stays centered | Explain the constraint that fights my edit. | Add conflicting widths and locate both dimensions. |
| 5 | A conflicting constraint is identifiable | Undo the conflict and drag again. | Verify the original freedoms and dimensions. |
| 6 | The turn-five check passes | Let me drag an underconstrained sketch. | Drag a rectangle corner. Only free dimensions change. |
| 7 | Only free dimensions change | Can we constrain its width? | Constrain its width. Horizontal dragging preserves width. |
| 7 | If the turn-six result differs | Can we trace what happens when we drag a rectangle corner? I expected this result — only free dimensions change. | Repeat the turn-six test from its starting state. Confirm that only free dimensions change. |
| 8 | Horizontal dragging preserves width | I’d also like to remove the constraint. | Remove the constraint. The horizontal degree of freedom returns. |
| 9 | The horizontal degree of freedom returns | Can we keep a regression case for what happens when we remove the constraint? I’d like it exercised alongside the opening example. | On the earlier fixture, repeat the turn-one check. Constrain parallel sides and a hole center. Vary the width and inspect which freedoms remain and which dimensions stay fixed. Then use the newer fixture to remove the constraint and confirm that the horizontal degree of freedom returns. |
| 10 | Both the earlier workflow and the turn-eight case pass | Make a sketch I can drag to demonstrate the remaining freedom. | Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — only free dimensions change, horizontal dragging preserves width, and the horizontal degree of freedom returns. |

### 11.2 Profiles and extrusions

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help me turn this flat outline into a part I can hold. | Extrude a rectangle with an interior circle and examine a section. The section should contain the rectangular exterior and circular void at both ends. |
| 2 | If the opening check passes | Show which loops make solid material. | Reverse the circle winding and inspect the void. |
| 2 | If the through-hole fills in | Show how the inner loop was classified. | Section the extrusion halfway through and compare its area with the sketch. |
| 3 | The inner loop stays hollow | Let the extrusion grow symmetrically. | Measure both faces relative to the sketch plane. |
| 4 | The extrusion is centered as intended | Help me close a tiny outline gap. | Introduce one gap, locate it and repair only that endpoint. |
| 5 | The outline gap can be fixed locally | Change the depth after reopening. | Compare section area and volume against area times depth. |
| 6 | The turn-five check passes | Can an extrusion keep an island? | Extrude concentric loops. The center remains hollow. |
| 7 | The center remains hollow | Now I’d like to move the inner loop outside. | Move the inner loop outside. The profile change is identified. |
| 7 | If the turn-six result differs | Can we trace what happens when we extrude concentric loops? I expected this result — the center remains hollow. | Capture the failing case, then repeat it once after the change. Confirm that the center remains hollow. |
| 8 | The profile change is identified | Now help me move it back inside. | Move it back inside. The through-hole returns. |
| 9 | The through-hole returns | Can we keep the turn-three example working when we move it back inside? Give me a repeatable check for both. | On the earlier fixture, repeat the turn-three check. Measure both faces relative to the sketch plane. Then use the newer fixture to move it back inside and confirm that the through-hole returns. |
| 10 | Both the earlier workflow and the turn-eight case pass | Give me a section through the extrusion showing the inner profile. | Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — the center remains hollow, the profile change is identified, and the through-hole returns. |

### 11.3 Feature history

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Punch two holes through the bracket and let me revise the original sketch. | Add a hole and fillet, change the base dimension, and inspect regenerated faces, hole depth, and any failed references. |
| 2 | If the opening check passes | Let me roll back to before the fillet. | Inspect the intermediate edge count. |
| 2 | If a fillet attaches to a different edge | Help me identify the lost edge reference before rebuilding. | Change one base dimension and inspect the feature target and radius. |
| 3 | The intermediate geometry is visible | Reorder two independent features. | Compare resulting dimensions and reference validity. |
| 4 | Independent features reorder cleanly | Help me repair a face reference after a split. | Split the supporting face and inspect the affected attachment. |
| 5 | A lost reference can be repaired | Undo a failed rebuild. | Recheck the last good hole and fillet geometry. |
| 6 | The turn-five check passes | Can I suppress an early feature? | Suppress a pocket used by a fillet. The dependent fillet is identified. |
| 7 | The dependent fillet is identified | What happens if we suppress an independent chamfer? | Suppress an independent chamfer. The pocket dependency stays visible. |
| 7 | If the turn-six result differs | Can we trace what happens when we suppress a pocket used by a fillet? I expected this result — the dependent fillet is identified. | Keep the original input and rerun the smallest failing step after the repair. Confirm that the dependent fillet is identified. |
| 8 | The pocket dependency stays visible | Can we restore the pocket? | Restore the pocket. The fillet resolves against its original edge. |
| 9 | The fillet resolves against its original edge | Let’s keep a regression for the turn-four change alongside this case. It should catch a change where we restore the pocket and lose the expected result. | On the earlier fixture, repeat the turn-four check. Split the supporting face and inspect the affected attachment. Then use the newer fixture to restore the pocket and confirm that the fillet resolves against its original edge. |
| 10 | Both the earlier workflow and the turn-eight case pass | Show a rebuild with the pocket both suppressed and restored. | Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — the dependent fillet is identified, the pocket dependency stays visible, and the fillet resolves against its original edge. |

### 11.4 Repeated components

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | I want to try the same bracket in several positions. | Place two instances and distinguish shared geometry from placement. Move the second instance and verify the first bracket keeps its world pose. |
| 2 | If the opening check passes | Rotate one instance about its own mounting hole. | Check the hole center before and after. |
| 2 | If rotating one bracket moves both | Separate its placement from the shared part geometry. | Rotate one and compare both instances’ world transforms. |
| 3 | Instance placement is independent | Change the master thickness once. | Inspect both instances and their transforms. |
| 4 | Shared geometry updates both brackets | Let me make one bracket independent. | Edit its copy and measure the original. |
| 5 | The detached copy can change alone | Reopen the assembly in its saved pose. | Compare instance count and world-space mounting points. |
| 6 | The turn-five check passes | I want one exception in a pattern. | Suppress the middle instance. The other centers stay fixed. |
| 7 | The other centers stay fixed | Help me increase spacing. | Increase spacing. The suppressed position remains empty. |
| 7 | If the turn-six result differs | Can we trace what happens when we suppress the middle instance? I expected this result — the other centers stay fixed. | Record the discrepancy and retry the same steps after the fix. Confirm that the other centers stay fixed. |
| 8 | The suppressed position remains empty | Next I want to restore the instance. | Restore the instance. Its center falls on the new pitch. |
| 9 | Its center falls on the new pitch | Can we compare the turn-five example with what happens when we restore the instance? I want to be able to repeat both on the next build. | On the earlier fixture, repeat the turn-five check. Compare instance count and world-space mounting points. Then use the newer fixture to restore the instance and confirm that its center falls on the new pitch. |
| 10 | Both the earlier workflow and the turn-eight case pass | Prepare a pattern drawing with the missing instance numbered. | Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — the other centers stay fixed, the suppressed position remains empty, and its center falls on the new pitch. |

### 11.5 Interchange

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Send this part to another CAD tool at the exact size I designed. | Export a known solid and reimport independently. Compare units, hole centers, watertightness, and volume within a stated tolerance. |
| 2 | If the opening check passes | Show the export’s length unit. | Measure a known 25 mm edge externally. |
| 2 | If the external part is the wrong size | Trace units from the sketch through the exported file. | Measure a known edge and hole diameter in an independent reader. |
| 3 | External dimensions are correct | Preserve a circular hole through interchange. | Check the reimported radius and axis. |
| 4 | The circular hole survives interchange | Let me export one instance from the assembly. | Verify its local or world transform under the chosen setting. |
| 5 | The chosen instance exports in the intended frame | Compare the exported revision to yesterday’s. | Check volume and dimensions for the intended change only. |
| 6 | The turn-five check passes | Let me check imported units. | Export a 25.4 mm cube. The receiving view measures one inch. |
| 7 | The receiving view measures one inch | Can we change only display units? | Change only display units. The physical volume stays fixed. |
| 7 | If the turn-six result differs | Can we trace what happens when we export a 25.4 mm cube? I expected this result — the receiving view measures one inch. | Repeat the turn-six test from its starting state. Confirm that the receiving view measures one inch. |
| 8 | The physical volume stays fixed | I’d also like to re-export the imported cube. | Re-export the imported cube. Its edge measures 25.4 mm on return. |
| 9 | Its edge measures 25.4 mm on return | Can we keep a regression case for what happens when we re-export the imported cube? I’d like it exercised alongside the opening example. | On the earlier fixture, repeat the turn-one check. Export a known solid and reimport independently. Compare units, hole centers, watertightness, and volume within a stated tolerance. Then use the newer fixture to re-export the imported cube and confirm that its edge measures 25.4 mm on return. |
| 10 | Both the earlier workflow and the turn-eight case pass | Give the recipient a solid with one known calibration dimension. | Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — the receiving view measures one inch, the physical volume stays fixed, and its edge measures 25.4 mm on return. |

### 11.6 Revolve and sweep

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help me model a turned handle and a bent tube. | Revolve a rectangular profile. Volume matches its annular cross-section times height. |
| 2 | Volume matches its annular cross-section times height | Sweep along an elbow. | Measure end sections. Both retain the designed area. |
| 2 | If the revolve fills the bore | Identify the profile side used as the axis. | Section the handle through its center. |
| 3 | Both retain the designed area | Control twist along the bend. | Follow a marked profile corner. Orientation is continuous. |
| 4 | Orientation is continuous | Flag an impossible bend. | Tighten its radius. The failing segment is identified. |
| 5 | The failing segment is identified | Rebuild from altered dimensions. | Compare length, bore and end orientation. |
| 6 | The turn-five check passes | Can a sweep follow a closed path? | Sweep a small circle around a loop. The seam closes. |
| 7 | The seam closes | Now I’d like to twist a marked asymmetric profile. | Twist a marked asymmetric profile. The seam mismatch is visible if present. |
| 7 | If the turn-six result differs | Can we trace what happens when we sweep a small circle around a loop? I expected this result — the seam closes. | Capture the failing case, then repeat it once after the change. Confirm that the seam closes. |
| 8 | The seam mismatch is visible if present | Now help me align its final orientation. | Align its final orientation. Matching corners meet at the seam. |
| 9 | Matching corners meet at the seam | Can we keep the turn-three example working when we align its final orientation? Give me a repeatable check for both. | On the earlier fixture, repeat the turn-three check. Follow a marked profile corner. Orientation is continuous. Then use the newer fixture to align its final orientation and confirm that matching corners meet at the seam. |
| 10 | Both the earlier workflow and the turn-eight case pass | Save a swept seam that another designer can measure for closure. | Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — the seam closes, the seam mismatch is visible if present, and matching corners meet at the seam. |

### 11.7 Boolean features

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Let me combine reusable solids into a housing. | Subtract a central box. The calculated volume loses exactly the overlap. |
| 2 | The calculated volume loses exactly the overlap | Intersect two offset blocks. | Measure the overlap. Its dimensions match the offsets. |
| 2 | If a subtraction adds material | Inspect operand order. | Repeat with unequal box sizes. |
| 3 | Its dimensions match the offsets | Move a cutter outside the part. | Rebuild. The remaining solid is unchanged. |
| 4 | The remaining solid is unchanged | Diagnose coplanar faces. | Compare touching and overlapping blocks. The two cases are distinguishable. |
| 5 | The two cases are distinguishable | Reorder two cuts. | Compare external surfaces and enclosed volume. |
| 6 | The turn-five check passes | Can I inspect the common volume? | Intersect two overlapping unit cubes. The overlap has measurable positive volume. |
| 7 | The overlap has measurable positive volume | What happens if we separate the cubes? | Separate the cubes. The intersection becomes empty. |
| 7 | If the turn-six result differs | Can we trace what happens when we intersect two overlapping unit cubes? I expected this result — the overlap has measurable positive volume. | Keep the original input and rerun the smallest failing step after the repair. Confirm that the overlap has measurable positive volume. |
| 8 | The intersection becomes empty | Can we bring faces into contact only? | Bring faces into contact only. Solid overlap remains zero. |
| 9 | Solid overlap remains zero | Let’s keep a regression for the turn-four change alongside this case. It should catch a change where we bring faces into contact only and lose the expected result. | On the earlier fixture, repeat the turn-four check. Compare touching and overlapping blocks. The two cases are distinguishable. Then use the newer fixture to bring faces into contact only and confirm that solid overlap remains zero. |
| 10 | Both the earlier workflow and the turn-eight case pass | Give me three solids demonstrating overlap, contact and separation. | Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — the overlap has measurable positive volume, the intersection becomes empty, and solid overlap remains zero. |

### 11.8 Assembly mates

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | I want a hinge to move while its mounting plate stays fixed. | Mate a shaft to a bore. Their axes coincide. |
| 2 | Their axes coincide | Leave rotation free. | Drag the arm. Translation remains constrained. |
| 2 | If the parts jump on mating | Show the chosen reference frames. | Compare both axes and their directions. |
| 3 | Translation remains constrained | Limit angular travel. | Drag to both stops. Measured angles match the specified range. |
| 4 | Measured angles match the specified range | Flag conflicting mates. | Fix both ends incompatibly. The conflicting relations are identified. |
| 5 | The conflicting relations are identified | Restore the assembly position. | Reopen at a midrange pose and verify freedoms. |
| 6 | The turn-five check passes | Let one slider reach a hard stop. | Mate a block to a rail. Motion stays on its axis. |
| 7 | Motion stays on its axis | Help me set a travel limit. | Set a travel limit. The block stops at the marked distance. |
| 7 | If the turn-six result differs | Can we trace what happens when we mate a block to a rail? I expected this result — motion stays on its axis. | Record the discrepancy and retry the same steps after the fix. Confirm that motion stays on its axis. |
| 8 | The block stops at the marked distance | Next I want to move the rail assembly. | Move the rail assembly. The permitted travel remains relative to the rail. |
| 9 | The permitted travel remains relative to the rail | Can we compare the turn-five example with what happens when we move the rail assembly? I want to be able to repeat both on the next build. | On the earlier fixture, repeat the turn-five check. Reopen at a midrange pose and verify freedoms. Then use the newer fixture to move the rail assembly and confirm that the permitted travel remains relative to the rail. |
| 10 | Both the earlier workflow and the turn-eight case pass | Can I hand off a slider with its two travel stops labeled? | Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — motion stays on its axis, the block stops at the marked distance, and the permitted travel remains relative to the rail. |

### 11.9 Dimensioned drawings

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help me produce a drawing someone can measure from. | Project a known part. Front and top views share the correct scale. |
| 2 | Front and top views share the correct scale | Add a section through the bore. | Inspect hatching. The hole remains empty. |
| 2 | If a view is mirrored | Show the projection convention. | Compare an asymmetric hole pattern across both views. |
| 3 | The hole remains empty | Dimension a feature by reference. | Resize the solid. The dimension updates. |
| 4 | The dimension updates | Keep annotations readable after a scale change. | Inspect crowded leaders. Their targets remain unambiguous. |
| 5 | Their targets remain unambiguous | Export a print proof. | Measure a scale bar and verify units and revision. |
| 6 | The turn-five check passes | Can I place a detail view on another sheet? | Enlarge a drilled corner. The detail shows its parent label. |
| 7 | The detail shows its parent label | Can we move the hole center? | Move the hole center. The detail dimension updates. |
| 7 | If the turn-six result differs | Can we trace what happens when we enlarge a drilled corner? I expected this result — the detail shows its parent label. | Repeat the turn-six test from its starting state. Confirm that the detail shows its parent label. |
| 8 | The detail dimension updates | I’d also like to rename the parent view. | Rename the parent view. The detail reference follows the parent. |
| 9 | The detail reference follows the parent | Can we keep a regression case for what happens when we rename the parent view? I’d like it exercised alongside the opening example. | On the earlier fixture, repeat the turn-one check. Project a known part. Front and top views share the correct scale. Then use the newer fixture to rename the parent view and confirm that the detail reference follows the parent. |
| 10 | Both the earlier workflow and the turn-eight case pass | Prepare a sheet where I can follow the parent view into the detail. | Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — the detail shows its parent label, the detail dimension updates, and the detail reference follows the parent. |

### 11.10 Configuration families

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | I want several sizes of the same bracket without forking the design. | Create two named width configurations. Each rebuilds to its specified dimension. |
| 2 | Each rebuilds to its specified dimension | Suppress a hole in one variant. | Compare face sets. Only that variant loses the hole. |
| 2 | If both sizes change together | Separate configuration values from shared expressions. | Change only the smaller width and measure both. |
| 3 | Only that variant loses the hole | Reference a configuration in an assembly. | Switch the part default. The placed variant remains pinned. |
| 4 | The placed variant remains pinned | Report an invalid parameter row. | Supply excessive thickness. The affected row is identified. |
| 5 | The affected row is identified | Export the family. | Match filenames, dimensions and suppressed features to the configuration table. |
| 6 | The turn-five check passes | Let one family member omit a hole. | Suppress it in the short configuration. The long configuration still has its hole. |
| 7 | The long configuration still has its hole | Now I’d like to switch lengths twice. | Switch lengths twice. Each hole state remains independent. |
| 7 | If the turn-six result differs | Can we trace what happens when we suppress it in the short configuration? I expected this result — the long configuration still has its hole. | Capture the failing case, then repeat it once after the change. Confirm that the long configuration still has its hole. |
| 8 | Each hole state remains independent | Now help me export both configurations. | Export both configurations. The outputs have the intended hole counts. |
| 9 | The outputs have the intended hole counts | Can we keep the turn-three example working when we export both configurations? Give me a repeatable check for both. | On the earlier fixture, repeat the turn-three check. Switch the part default. The placed variant remains pinned. Then use the newer fixture to export both configurations and confirm that the outputs have the intended hole counts. |
| 10 | Both the earlier workflow and the turn-eight case pass | Give manufacturing a pair of labeled family members to compare. | Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — the long configuration still has its hole, each hole state remains independent, and the outputs have the intended hole counts. |

## 12. Filament 3D-print slicer

A maker turns solid models into inspectable, layer-by-layer toolpaths.

**Engineering depth.** Robust polygon operations, thin walls, variable layers, support generation, and motion planning interact.

**Milestones** — [Layer geometry](#121-layer-geometry) · [Shells and bridges](#122-shells-and-bridges) · [Deposition paths](#123-deposition-paths) · [Layer inspection](#124-layer-inspection) · [Toolpath export](#125-toolpath-export) · [Adaptive layer heights](#126-adaptive-layer-heights) · [Support structures](#127-support-structures) · [Multi-material slicing](#128-multi-material-slicing) · [Seam placement](#129-seam-placement) · [Print-time estimation](#1210-print-time-estimation)

### 12.1 Layer geometry

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Show me what this hollow part looks like one slice at a time. | Slice a box with a through-hole. At several heights count contour loops and compare dimensions with the input. |
| 2 | If the opening check passes | Let me scrub through the hollow section. | Count loops below, through and above the hole. |
| 2 | If a hole closes on some layers | Show me the first layer whose inner contour disappears. | Compare loops immediately below, at and above the affected height. |
| 3 | The hole opens and closes at the expected heights | Move the part up by half a layer. | Compare the sampled heights and first occupied slice. |
| 4 | The initial occupied slice is correct | Show a layer where a contour fails to close. | Feed an open test mesh and locate the gap. |
| 5 | A broken loop can be identified | Keep the original orientation when I reopen. | Match numbered slice outlines to saved heights. |
| 6 | The turn-five check passes | Let me inspect a layer exactly at a ledge. | Slice a stepped block. The outline changes at the ledge. |
| 7 | The outline changes at the ledge | Now I’d like to move the ledge by half a layer. | Move the ledge by half a layer. The first wide slice follows the sampling rule. |
| 7 | If the turn-six result differs | Can we trace what happens when we slice a stepped block? I expected this result — the outline changes at the ledge. | Capture the failing case, then repeat it once after the change. Confirm that the outline changes at the ledge. |
| 8 | The first wide slice follows the sampling rule | Now help me reverse triangle order. | Reverse triangle order. The same outlines are produced. |
| 9 | The same outlines are produced | Can we keep the turn-three example working when we reverse triangle order? Give me a repeatable check for both. | On the earlier fixture, repeat the turn-three check. Compare the sampled heights and first occupied slice. Then use the newer fixture to reverse triangle order and confirm that the same outlines are produced. |
| 10 | Both the earlier workflow and the turn-eight case pass | Give me the slices immediately above and below the ledge. | Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — the outline changes at the ledge, the first wide slice follows the sampling rule, and the same outlines are produced. |

### 12.2 Shells and bridges

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | I want to know where a new layer starts hanging over empty space. | Slice a stepped ledge and a simple bridge over two posts. Inspect the overhanging span and both supported ends on the first layer above the gap. |
| 2 | If the opening check passes | Highlight the unsupported underside. | Inspect the ledge edge against the preceding contour. |
| 2 | If a bridge is marked supported in midair | Show which part of the previous slice supports it. | Inspect the bridge span and each post separately. |
| 3 | The overhang highlight follows the prior layer | Show where the bridge can anchor. | Count supported regions on the first bridge layer. |
| 4 | The bridge anchors are identifiable | Let me compare two layer heights. | Compare overhang classification at the same physical Z. |
| 5 | You need local control of supports | Keep support away from a chosen face. | Mark one exclusion and inspect that area and its neighbor. |
| 6 | The turn-five check passes | Can a bridge keep a perimeter anchor? | Slice a slot between walls. Bridge ends land on both walls. |
| 7 | Bridge ends land on both walls | What happens if we widen just one wall? | Widen just one wall. The span still lands on the narrow wall. |
| 7 | If the turn-six result differs | Can we trace what happens when we slice a slot between walls? I expected this result — bridge ends land on both walls. | Keep the original input and rerun the smallest failing step after the repair. Confirm that bridge ends land on both walls. |
| 8 | The span still lands on the narrow wall | Can we rotate the model a quarter turn? | Rotate the model a quarter turn. Anchors follow the rotated walls. |
| 9 | Anchors follow the rotated walls | Let’s keep a regression for the turn-four change alongside this case. It should catch a change where we rotate the model a quarter turn and lose the expected result. | On the earlier fixture, repeat the turn-four check. Compare overhang classification at the same physical Z. Then use the newer fixture to rotate the model a quarter turn and confirm that anchors follow the rotated walls. |
| 10 | Both the earlier workflow and the turn-eight case pass | Make a bridge preview with both supporting walls marked. | Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — bridge ends land on both walls, the span still lands on the narrow wall, and anchors follow the rotated walls. |

### 12.3 Deposition paths

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | I want to see what actually gets filled around thin walls and holes. | Slice a thin-wall coupon. Inspect perimeter and infill coverage and verify no extrusion crosses the through-hole. |
| 2 | If the opening check passes | Let me compare one and two perimeters. | Count loops at the same height. |
| 2 | If a path crosses the through-hole | Separate travel from actual extrusion on that move. | Inspect extrusion change on every crossing of the empty contour. |
| 3 | Perimeters match the selected count | What happens where a wall narrows below a line width? | Use a tapered coupon and locate the transition. |
| 4 | Thin-wall behavior is visible | Show the start and end of each extrusion. | Inspect travel into the hole and count extrusion there. |
| 5 | Travel can be separated from extrusion | Rotate the same infill on the next layer. | Compare path angle and hollow-region coverage. |
| 6 | The turn-five check passes | Let me tell travel from extrusion. | Slice two isolated islands. The crossing move has no extrusion. |
| 7 | The crossing move has no extrusion | Help me add a third island. | Add a third island. Each deposition path stays on an island. |
| 7 | If the turn-six result differs | Can we trace what happens when we slice two isolated islands? I expected this result — the crossing move has no extrusion. | Record the discrepancy and retry the same steps after the fix. Confirm that the crossing move has no extrusion. |
| 8 | Each deposition path stays on an island | Next I want to reverse island order. | Reverse island order. Travel moves still add no material. |
| 9 | Travel moves still add no material | Can we compare the turn-five example with what happens when we reverse island order? I want to be able to repeat both on the next build. | On the earlier fixture, repeat the turn-five check. Compare path angle and hollow-region coverage. Then use the newer fixture to reverse island order and confirm that travel moves still add no material. |
| 10 | Both the earlier workflow and the turn-eight case pass | Show me a deposition-only view of the three separate islands. | Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — the crossing move has no extrusion, each deposition path stays on an island, and travel moves still add no material. |

### 12.4 Layer inspection

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help me explain an odd patch in the planned print before exporting it. | Pick a visible segment and identify its layer and role. Cross-check the segment’s physical height and extrusion role in the path list. |
| 2 | If the opening check passes | Separate travel from deposited material. | Hide travel and inspect a crossing over the void. |
| 2 | If picking a segment selects a different layer | Show its physical Z and index under the cursor. | Pick similar paths on adjacent slices and compare heights. |
| 3 | Travel and material are distinguishable | Let me measure the gap between neighboring passes. | Compare spacing on a straight stretch with the profile. |
| 4 | Spacing matches the profile | Find the first layer a small feature disappears. | Step across a known height and record the transition. |
| 5 | The feature disappearance has a known height | Bookmark the suspicious layer for review. | Reopen and confirm height, camera and segment selection. |
| 6 | The turn-five check passes | Can I inspect just one tool on one layer? | Select a dual-color layer. Both tools are initially visible. |
| 7 | Both tools are initially visible | Can we hide one tool? | Hide one tool. Only the other tool’s paths remain. |
| 7 | If the turn-six result differs | Can we trace what happens when we select a dual-color layer? I expected this result — both tools are initially visible. | Repeat the turn-six test from its starting state. Confirm that both tools are initially visible. |
| 8 | Only the other tool’s paths remain | I’d also like to step to a single-tool layer. | Step to a single-tool layer. Hidden paths from the prior layer disappear. |
| 9 | Hidden paths from the prior layer disappear | Can we keep a regression case for what happens when we step to a single-tool layer? I’d like it exercised alongside the opening example. | On the earlier fixture, repeat the turn-one check. Pick a visible segment and identify its layer and role. Cross-check the segment’s physical height and extrusion role in the path list. Then use the newer fixture to step to a single-tool layer and confirm that hidden paths from the prior layer disappear. |
| 10 | Both the earlier workflow and the turn-eight case pass | Give the operator a single-tool proof at the layer change. | Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — both tools are initially visible, only the other tool’s paths remain, and hidden paths from the prior layer disappear. |

### 12.5 Toolpath export

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Let me compare two slicing profiles before using a printer. | Render both exports in an independent toolpath viewer. Check travel versus extrusion, the bounding box, and material estimates using the same filament diameter. |
| 2 | If the opening check passes | Include the actual motion units in the output. | Verify a known 20 mm path in another reader. |
| 2 | If the viewer scales the paths incorrectly | Trace a known move from model units to output units. | Measure the same 20 mm move in both readers. |
| 3 | The external viewer reads the units | Keep profile A and profile B distinguishable. | Compare embedded settings and path totals. |
| 4 | Profile outputs are distinguishable | Tell me when generated moves exceed the chosen envelope. | Place a model partly outside and inspect the preflight. |
| 5 | Preflight identifies out-of-bounds paths | Re-export the original profile after switching back. | Compare normalized moves and total extrusion. |
| 6 | The turn-five check passes | Can the exported path return to the intended origin? | Export a translated square. Its coordinates include the translation. |
| 7 | Its coordinates include the translation | Now I’d like to switch distance mode in the preview reader. | Switch distance mode in the preview reader. Decoded physical corners agree. |
| 7 | If the turn-six result differs | Can we trace what happens when we export a translated square? I expected this result — its coordinates include the translation. | Capture the failing case, then repeat it once after the change. Confirm that its coordinates include the translation. |
| 8 | Decoded physical corners agree | Now help me export a second copy at a new offset. | Export a second copy at a new offset. Only that copy’s coordinates shift. |
| 9 | Only that copy’s coordinates shift | Can we keep the turn-three example working when we export a second copy at a new offset? Give me a repeatable check for both. | On the earlier fixture, repeat the turn-three check. Compare embedded settings and path totals. Then use the newer fixture to export a second copy at a new offset and confirm that only that copy’s coordinates shift. |
| 10 | Both the earlier workflow and the turn-eight case pass | Make a corner-coordinate check for the translated export. | Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — its coordinates include the translation, decoded physical corners agree, and only that copy’s coordinates shift. |

### 12.6 Adaptive layer heights

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help me spend fine layers on curves and coarse layers on flat walls. | Slice a dome over a straight base. The curved region uses the selected finer spacing. |
| 2 | The curved region uses the selected finer spacing | Set a minimum layer height. | Inspect the smallest interval. The configured limit holds. |
| 2 | If layers overlap or leave a gap | Show cumulative physical Z. | Compare adjacent layer bounds from bed to top. |
| 3 | The configured limit holds | Smooth abrupt height changes. | Plot adjacent thicknesses. Jumps obey the transition rule. |
| 4 | Jumps obey the transition rule | Keep a critical height exact. | Mark a shoulder. A boundary lands on it within tolerance. |
| 5 | A boundary lands on it within tolerance | Export and reread the varying layers. | Compare layer count, heights and top surface. |
| 6 | The turn-five check passes | Let me protect a fine horizontal groove. | Put a shallow groove on a sloped wall. Fine layers capture its lip. |
| 7 | Fine layers capture its lip | What happens if we shift the groove upward? | Shift the groove upward. The fine band follows it. |
| 7 | If the turn-six result differs | Can we trace what happens when we put a shallow groove on a sloped wall? I expected this result — fine layers capture its lip. | Keep the original input and rerun the smallest failing step after the repair. Confirm that fine layers capture its lip. |
| 8 | The fine band follows it | Can we cap the maximum step in height? | Cap the maximum step in height. Adjacent layer heights satisfy the cap. |
| 9 | Adjacent layer heights satisfy the cap | Let’s keep a regression for the turn-four change alongside this case. It should catch a change where we cap the maximum step in height and lose the expected result. | On the earlier fixture, repeat the turn-four check. Mark a shoulder. A boundary lands on it within tolerance. Then use the newer fixture to cap the maximum step in height and confirm that adjacent layer heights satisfy the cap. |
| 10 | Both the earlier workflow and the turn-eight case pass | Show the layer schedule through the protected groove. | Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — fine layers capture its lip, the fine band follows it, and adjacent layer heights satisfy the cap. |

### 12.7 Support structures

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | I want supports that hold an overhang and can actually be removed. | Slice a shelf above a base. Support reaches the designated contact region. |
| 2 | Support reaches the designated contact region | Try support from the bed only. | Inspect isolated islands. The policy explains unsupported regions. |
| 2 | If support misses the shelf | Compare classified overhang and contact area. | Inspect the first supported layer from below. |
| 3 | The policy explains unsupported regions | Give support a separation gap. | Measure Z clearance. It matches the profile. |
| 4 | It matches the profile | Paint a support blocker. | Reslice. Only the blocked footprint changes. |
| 5 | Only the blocked footprint changes | Compare materials and removal access. | Inspect contact coverage and total support length in two profiles. |
| 6 | The turn-five check passes | Can I block support in a service channel? | Paint a blocker inside a channel. The channel stays clear. |
| 7 | The channel stays clear | Help me place an overhang beside it. | Place an overhang beside it. Neighboring support can still form. |
| 7 | If the turn-six result differs | Can we trace what happens when we paint a blocker inside a channel? I expected this result — the channel stays clear. | Record the discrepancy and retry the same steps after the fix. Confirm that the channel stays clear. |
| 8 | Neighboring support can still form | Next I want to remove the blocker. | Remove the blocker. Support becomes eligible inside the channel. |
| 9 | Support becomes eligible inside the channel | Can we compare the turn-five example with what happens when we remove the blocker? I want to be able to repeat both on the next build. | On the earlier fixture, repeat the turn-five check. Inspect contact coverage and total support length in two profiles. Then use the newer fixture to remove the blocker and confirm that support becomes eligible inside the channel. |
| 10 | Both the earlier workflow and the turn-eight case pass | Give me a section showing where the service channel stays open. | Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — the channel stays clear, neighboring support can still form, and support becomes eligible inside the channel. |

### 12.8 Multi-material slicing

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help me print a part with two distinguishable materials. | Assign materials to two touching volumes. Paths carry the intended tool IDs. |
| 2 | Paths carry the intended tool IDs | Limit tool changes within a layer. | Count changes. Geometry coverage remains intact. |
| 2 | If a region uses the wrong tool | Trace mesh ownership at the boundary. | Compare tool IDs on either side of a known seam. |
| 3 | Geometry coverage remains intact | Allocate purge material. | Inspect a transition. Purge is assigned before the next part segment. |
| 4 | Purge is assigned before the next part segment | Keep registration between tools. | Apply a known offset. Alignment marks coincide. |
| 5 | Alignment marks coincide | Export the tool sequence. | Compare external preview, switch count and material totals. |
| 6 | The turn-five check passes | Can two colors share a purge tower? | Alternate tools on three layers. Tool changes have explicit purge segments. |
| 7 | Tool changes have explicit purge segments | Can we remove one color from the middle layer? | Remove one color from the middle layer. Its redundant change disappears. |
| 7 | If the turn-six result differs | Can we trace what happens when we alternate tools on three layers? I expected this result — tool changes have explicit purge segments. | Repeat the turn-six test from its starting state. Confirm that tool changes have explicit purge segments. |
| 8 | Its redundant change disappears | I’d also like to restore the color. | Restore the color. The purge count matches the new transitions. |
| 9 | The purge count matches the new transitions | Can we keep a regression case for what happens when we restore the color? I’d like it exercised alongside the opening example. | On the earlier fixture, repeat the turn-one check. Assign materials to two touching volumes. Paths carry the intended tool IDs. Then use the newer fixture to restore the color and confirm that the purge count matches the new transitions. |
| 10 | Both the earlier workflow and the turn-eight case pass | List the actual tool swaps beside their corresponding purges. | Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — tool changes have explicit purge segments, its redundant change disappears, and the purge count matches the new transitions. |

### 12.9 Seam placement

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help me hide start marks on the back of a curved part. | Slice a marked cylinder. Perimeter starts can be located by angle. |
| 2 | Perimeter starts can be located by angle | Paint a preferred seam region. | Inspect all layers. Starts concentrate in the selected region. |
| 2 | If seams wander randomly | Show candidate starts and the active rule. | Repeat the same slice twice and compare layer start angles. |
| 3 | Starts concentrate in the selected region | Handle a layer lacking that region. | Examine the fallback. The reason is visible. |
| 4 | The reason is visible | Stagger seams on a second shell. | Compare inner and outer starts. Their relationship follows the profile. |
| 5 | Their relationship follows the profile | Reopen the orientation and paint settings. | Compare exported start coordinates against the saved preview. |
| 6 | The turn-five check passes | Let me hide a seam along a corner. | Mark one corner of a box. Layer starts cluster on it. |
| 7 | Layer starts cluster on it | Now I’d like to rotate the box on the bed. | Rotate the box on the bed. The seam follows the marked corner. |
| 7 | If the turn-six result differs | Can we trace what happens when we mark one corner of a box? I expected this result — layer starts cluster on it. | Capture the failing case, then repeat it once after the change. Confirm that layer starts cluster on it. |
| 8 | The seam follows the marked corner | Now help me exclude the marked region. | Exclude the marked region. The preview shows the replacement start positions. |
| 9 | The preview shows the replacement start positions | Can we keep the turn-three example working when we exclude the marked region? Give me a repeatable check for both. | On the earlier fixture, repeat the turn-three check. Examine the fallback. The reason is visible. Then use the newer fixture to exclude the marked region and confirm that the preview shows the replacement start positions. |
| 10 | Both the earlier workflow and the turn-eight case pass | Make a layer-start plot before and after the seam exclusion. | Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — layer starts cluster on it, the seam follows the marked corner, and the preview shows the replacement start positions. |

### 12.10 Print-time estimation

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | I want realistic comparisons of two jobs before occupying a printer. | Estimate a straight segment under known speed limits. Predicted time includes acceleration. |
| 2 | Predicted time includes acceleration | Include travel time. | Compare separated objects. Non-extrusion moves contribute to the estimate. |
| 2 | If short moves look impossibly fast | Expose the speed profile for one move. | Compare a long straight and equal-length short segments. |
| 3 | Non-extrusion moves contribute to the estimate | Model corner slowdowns. | Compare a square with a straight line. Turn penalties are visible. |
| 4 | Turn penalties are visible | Isolate warmup from motion. | Inspect the timeline. Fixed overhead is counted once. |
| 5 | Fixed overhead is counted once | Compare to a supplied machine log. | Report per-phase error and units. |
| 6 | The turn-five check passes | Can we calibrate time against two known moves? | Time a short and long straight path. Each has a separate estimate. |
| 7 | Each has a separate estimate | What happens if we lower acceleration only? | Lower acceleration only. The short path’s estimate increases. |
| 7 | If the turn-six result differs | Can we trace what happens when we time a short and long straight path? I expected this result — each has a separate estimate. | Keep the original input and rerun the smallest failing step after the repair. Confirm that each has a separate estimate. |
| 8 | The short path’s estimate increases | Can we add an explicit dwell? | Add an explicit dwell. Estimated duration increases by the dwell interval. |
| 9 | Estimated duration increases by the dwell interval | Let’s keep a regression for the turn-four change alongside this case. It should catch a change where we add an explicit dwell and lose the expected result. | On the earlier fixture, repeat the turn-four check. Inspect the timeline. Fixed overhead is counted once. Then use the newer fixture to add an explicit dwell and confirm that estimated duration increases by the dwell interval. |
| 10 | Both the earlier workflow and the turn-eight case pass | Give me a calibration sheet separating cruise, acceleration and dwell. | Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — each has a separate estimate, the short path’s estimate increases, and estimated duration increases by the dwell interval. |

## 13. PCB layout editor

An electronics designer places parts, routes nets, and hands off manufacturing files.

**Engineering depth.** Geometric clearance, connectivity, copper pours, layer changes, and manufacturing interchange must agree.

**Milestones** — [Board and netlist](#131-board-and-netlist) · [Footprints and libraries](#132-footprints-and-libraries) · [Routing and rules](#133-routing-and-rules) · [Board outline and keepouts](#134-board-outline-and-keepouts) · [Fabrication output](#135-fabrication-output) · [Differential-pair routing](#136-differential-pair-routing) · [Copper zones](#137-copper-zones) · [Schematic reconciliation](#138-schematic-reconciliation) · [Panelization](#139-panelization) · [Assembly verification](#1310-assembly-verification)

### 13.1 Board and netlist

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Place these connectors on a small board and show what still needs wiring. | Give two footprints identically numbered pins on different components. Verify net identity survives rotation and a save/reopen. |
| 2 | If the opening check passes | Highlight every pad on one net. | Two same-numbered pads on different parts must stay distinguishable. |
| 2 | If a wire points to the wrong connector | Identify this pad by component and pin together. | Compare two connectors sharing pin number one after rotation. |
| 3 | Each highlighted pad belongs to the right net | Move a connector without losing its connections. | Inspect remaining unrouted links. |
| 4 | Moving a connector preserves its links | Help me place a footprint on the back. | Verify pad labels and mirrored orientation. |
| 5 | Bottom-side orientation is clear | Undo one placement change. | Compare footprint pose and net assignments. |
| 6 | The turn-five check passes | Can I inspect a net across renamed parts? | Rename a resistor on a two-pin net. The same pins remain connected. |
| 7 | The same pins remain connected | What happens if we add a second resistor of the same value? | Add a second resistor of the same value. Selection distinguishes its reference. |
| 7 | If the turn-six result differs | Can we trace what happens when we rename a resistor on a two-pin net? I expected this result — the same pins remain connected. | Keep the original input and rerun the smallest failing step after the repair. Confirm that the same pins remain connected. |
| 8 | Selection distinguishes its reference | Can we remove just that resistor? | Remove just that resistor. The original net keeps both original pins. |
| 9 | The original net keeps both original pins | Let’s keep a regression for the turn-four change alongside this case. It should catch a change where we remove just that resistor and lose the expected result. | On the earlier fixture, repeat the turn-four check. Verify pad labels and mirrored orientation. Then use the newer fixture to remove just that resistor and confirm that the original net keeps both original pins. |
| 10 | Both the earlier workflow and the turn-eight case pass | Give a reviewer a pin-to-pin list for the renamed net. | Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — the same pins remain connected, selection distinguishes its reference, and the original net keeps both original pins. |

### 13.2 Footprints and libraries

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | I need a reusable part that matches my connector drawing. | Enter a small numbered pad array and measure its pitch. Compare first-to-last pad distance with the number of pitch intervals in the drawing. |
| 2 | If the opening check passes | Let me move the footprint origin. | Verify physical pad-to-pad distances. |
| 2 | If a library edit scrambles pad numbers | Preserve the electrical pin mapping during the footprint edit. | Compare net-to-pad pairs for both instances before and after. |
| 3 | Pad pitch survives an origin change | Show the difference between plated and mechanical holes. | Inspect drill classes on one of each. |
| 4 | Hole classes are distinguishable | Revise a library part already used twice. | Check both instance rotations and affected pad IDs. |
| 5 | The library revision maps correctly to its instances | Package the design with its footprint revision. | Reopen without the original library and compare pads. |
| 6 | The turn-five check passes | Can I preview a footprint revision on a populated board? | Widen one pad in a library copy. Preview highlights only the changed pad. |
| 7 | Preview highlights only the changed pad | Help me update one of two placed instances. | Update one of two placed instances. The other keeps its old land pattern. |
| 7 | If the turn-six result differs | Can we trace what happens when we widen one pad in a library copy? I expected this result — preview highlights only the changed pad. | Record the discrepancy and retry the same steps after the fix. Confirm that preview highlights only the changed pad. |
| 8 | The other keeps its old land pattern | Next I want to rotate the updated instance. | Rotate the updated instance. Its numbered pads stay on their assigned nets. |
| 9 | Its numbered pads stay on their assigned nets | Can we compare the turn-five example with what happens when we rotate the updated instance? I want to be able to repeat both on the next build. | On the earlier fixture, repeat the turn-five check. Reopen without the original library and compare pads. Then use the newer fixture to rotate the updated instance and confirm that its numbered pads stay on their assigned nets. |
| 10 | Both the earlier workflow and the turn-eight case pass | Show the assembler both footprint revisions with pin one aligned. | Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — preview highlights only the changed pad, the other keeps its old land pattern, and its numbered pads stay on their assigned nets. |

### 13.3 Routing and rules

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help me route a pair of nets through a crowded corner. | Introduce one disconnect, one clearance violation, and a valid via to a second layer. Check the reported locations against the fixture. |
| 2 | If the opening check passes | Let me inspect clearance at the narrowest point. | Measure a known track-to-pad gap. |
| 2 | If a valid via looks disconnected | Follow the net through its layer transition. | Inspect continuity on both layers and the via’s assigned net. |
| 3 | Clearance is measurable | Route to the other side through a via. | Check layer connectivity on both ends. |
| 4 | The layer transition is electrically continuous | Can a copper pour respect an isolated net? | Refill around a marked pad and inspect the clearance boundary. |
| 5 | A refill respects the intended isolation | Undo a short and rerun the rules. | Verify exactly that violation clears. |
| 6 | The turn-five check passes | Let me inspect a clearance corner. | Route beside a rectangular pad. The closest gap is measurable. |
| 7 | The closest gap is measurable | Can we move the track one grid unit inward? | Move the track one grid unit inward. A below-limit gap raises a violation. |
| 7 | If the turn-six result differs | Can we trace what happens when we route beside a rectangular pad? I expected this result — the closest gap is measurable. | Repeat the turn-six test from its starting state. Confirm that the closest gap is measurable. |
| 8 | A below-limit gap raises a violation | I’d also like to move it exactly to the permitted clearance. | Move it exactly to the permitted clearance. The reported result follows the stated inclusive limit. |
| 9 | The reported result follows the stated inclusive limit | Can we keep a regression case for what happens when we move it exactly to the permitted clearance? I’d like it exercised alongside the opening example. | On the earlier fixture, repeat the turn-one check. Introduce one disconnect, one clearance violation, and a valid via to a second layer. Check the reported locations against the fixture. Then use the newer fixture to move it exactly to the permitted clearance and confirm that the reported result follows the stated inclusive limit. |
| 10 | Both the earlier workflow and the turn-eight case pass | Make a clearance proof at one grid unit below and exactly on the limit. | Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — the closest gap is measurable, a below-limit gap raises a violation, and the reported result follows the stated inclusive limit. |

### 13.4 Board outline and keepouts

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help me fit this board into its enclosure. | Draw a rectangular board with a slot and one mounting keepout. Check rectangle dimensions, slot clearance and keepout center against the mechanical sketch. |
| 2 | If the opening check passes | Move the slot relative to a fixed mounting hole. | Compare their center distance. |
| 2 | If the keepout moves when I move the slot | Keep each mechanical constraint attached to its own geometry. | Compare slot-to-hole distance and keepout center independently. |
| 3 | The slot location is measurable | Warn when a component crosses the edge. | Nudge a footprint across and back. |
| 4 | The edge check catches one crossing | Keep routing away from the mounting screw. | Place a track inside and outside the designated clearance. |
| 5 | The screw keepout covers its intended region | Send a dimensioned mechanical proof. | Inspect overall size, hole pitch and slot position in the proof. |
| 6 | The turn-five check passes | Can a keepout apply to just one layer? | Place a top-layer keepout. A crossing top track is flagged. |
| 7 | A crossing top track is flagged | Now I’d like to route through the same area on the bottom. | Route through the same area on the bottom. The bottom crossing stays clear of that rule. |
| 7 | If the turn-six result differs | Can we trace what happens when we place a top-layer keepout? I expected this result — a crossing top track is flagged. | Capture the failing case, then repeat it once after the change. Confirm that a crossing top track is flagged. |
| 8 | The bottom crossing stays clear of that rule | Now help me extend the keepout to both layers. | Extend the keepout to both layers. Both crossings are flagged. |
| 9 | Both crossings are flagged | Can we keep the turn-three example working when we extend the keepout to both layers? Give me a repeatable check for both. | On the earlier fixture, repeat the turn-three check. Nudge a footprint across and back. Then use the newer fixture to extend the keepout to both layers and confirm that both crossings are flagged. |
| 10 | Both the earlier workflow and the turn-eight case pass | Give me a layer-by-layer view of the keepout crossings. | Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — a crossing top track is flagged, the bottom crossing stays clear of that rule, and both crossings are flagged. |

### 13.5 Fabrication output

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | I need to inspect what the board house will actually receive. | Open copper and drill exports in an independent viewer. Check a known hole offset, layer mirroring, board outline, and units. |
| 2 | If the opening check passes | Keep top and bottom legends oriented correctly. | Read asymmetric labels in another viewer. |
| 2 | If bottom artwork is mirrored twice | Show me the orientation convention used for this layer. | Compare an asymmetric bottom-side label in the fabrication viewer. |
| 3 | Bottom labels read correctly | Distinguish plated and unplated drill files. | Count both classes against the board. |
| 4 | Both drill classes are present | Keep assembly coordinates tied to the chosen origin. | Check one off-center rotated part in the placement list. |
| 5 | Placement coordinates agree with the drawing | Rebuild the fabrication bundle after one hole moves. | Diff drill coordinates and inspect unaffected copper. |
| 6 | The turn-five check passes | Let me verify the drill handoff. | Export two hole diameters. The drill table lists both tools. |
| 7 | The drill table lists both tools | What happens if we shift the fabrication origin? | Shift the fabrication origin. Drills and copper shift together. |
| 7 | If the turn-six result differs | Can we trace what happens when we export two hole diameters? I expected this result — the drill table lists both tools. | Keep the original input and rerun the smallest failing step after the repair. Confirm that the drill table lists both tools. |
| 8 | Drills and copper shift together | Can we reload the fabrication set? | Reload the fabrication set. Drill centers coincide with their intended pads. |
| 9 | Drill centers coincide with their intended pads | Let’s keep a regression for the turn-four change alongside this case. It should catch a change where we reload the fabrication set and lose the expected result. | On the earlier fixture, repeat the turn-four check. Check one off-center rotated part in the placement list. Then use the newer fixture to reload the fabrication set and confirm that drill centers coincide with their intended pads. |
| 10 | Both the earlier workflow and the turn-eight case pass | Prepare an overlay of the exported drills on the copper pads. | Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — the drill table lists both tools, drills and copper shift together, and drill centers coincide with their intended pads. |

### 13.6 Differential-pair routing

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help me route a matched pair across this board. | Route two parallel tracks. Their measured gap matches the pair rule. |
| 2 | Their measured gap matches the pair rule | Preserve spacing at a corner. | Inspect inside and outside corners. The minimum gap holds. |
| 2 | If pair members cross unexpectedly | Show polarity along the route. | Trace each named pin end to end. |
| 3 | The minimum gap holds | Match the pair lengths. | Add a tuning section. Skew decreases measurably. |
| 4 | Skew decreases measurably | Transition through paired vias. | Inspect layer changes. Both nets remain continuous. |
| 5 | Both nets remain continuous | Export and remeasure the pair. | Compare endpoints, minimum gap and lengths against the design. |
| 6 | The turn-five check passes | Can the pair stay matched through a bend? | Route a pair around a corner. Both member lengths are visible. |
| 7 | Both member lengths are visible | Help me add compensation only to the shorter member. | Add compensation only to the shorter member. Skew decreases. |
| 7 | If the turn-six result differs | Can we trace what happens when we route a pair around a corner? I expected this result — both member lengths are visible. | Record the discrepancy and retry the same steps after the fix. Confirm that both member lengths are visible. |
| 8 | Skew decreases | Next I want to swap the display order of members. | Swap the display order of members. Lengths stay attached to the correct nets. |
| 9 | Lengths stay attached to the correct nets | Can we compare the turn-five example with what happens when we swap the display order of members? I want to be able to repeat both on the next build. | On the earlier fixture, repeat the turn-five check. Compare endpoints, minimum gap and lengths against the design. Then use the newer fixture to swap the display order of members and confirm that lengths stay attached to the correct nets. |
| 10 | Both the earlier workflow and the turn-eight case pass | Give me a length report showing where the pair gained and lost skew. | Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — both member lengths are visible, skew decreases, and lengths stay attached to the correct nets. |

### 13.7 Copper zones

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Let me give the board a ground plane I can inspect. | Fill around one ground pad and one signal pad. Only the ground pad connects. |
| 2 | Only the ground pad connects | Set thermal relief geometry. | Count spokes. Widths and count match the setting. |
| 2 | If a signal pad is swallowed | Trace the zone’s net and clearance rule. | Inspect copper around both labeled pads. |
| 3 | Widths and count match the setting | Detect isolated copper islands. | Block a narrow neck. The disconnected region is identified. |
| 4 | The disconnected region is identified | Set priority for overlapping zones. | Refill twice. Ownership at the overlap is stable. |
| 5 | Ownership at the overlap is stable | Compare plot to preview. | Check spokes, voids and islands in an independent viewer. |
| 6 | The turn-five check passes | Let me inspect an isolated copper island. | Pour around an unconnected pocket. Its island status is visible. |
| 7 | Its island status is visible | Can we add a same-net neck? | Add a same-net neck. The pocket becomes connected. |
| 7 | If the turn-six result differs | Can we trace what happens when we pour around an unconnected pocket? I expected this result — its island status is visible. | Repeat the turn-six test from its starting state. Confirm that its island status is visible. |
| 8 | The pocket becomes connected | I’d also like to cut the neck using a keepout. | Cut the neck using a keepout. The pocket returns to island status. |
| 9 | The pocket returns to island status | Can we keep a regression case for what happens when we cut the neck using a keepout? I’d like it exercised alongside the opening example. | On the earlier fixture, repeat the turn-one check. Fill around one ground pad and one signal pad. Only the ground pad connects. Then use the newer fixture to cut the neck using a keepout and confirm that the pocket returns to island status. |
| 10 | Both the earlier workflow and the turn-eight case pass | Give me a pour comparison showing the island with and without its neck. | Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — its island status is visible, the pocket becomes connected, and the pocket returns to island status. |

### 13.8 Schematic reconciliation

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help me carry a schematic revision into a partly routed board. | Rename a reference designator. The physical footprint keeps its nets and placement. |
| 2 | The physical footprint keeps its nets and placement | Add one new part. | Inspect the change preview. The existing layout stays in place. |
| 2 | If a rename creates a duplicate | Match symbols to footprints by identity. | Compare the instance count before and after reconciliation. |
| 3 | The existing layout stays in place | Swap two schematic connections. | Recheck ratsnest. Both affected pads update. |
| 4 | Both affected pads update | Keep a board-only mounting hole. | Apply the update. The mechanical item survives. |
| 5 | The mechanical item survives | Reimport the same revision. | Verify the second change set is empty. |
| 6 | The turn-five check passes | Can I preview a pin swap before applying it? | Swap two pins in the source. The preview names both affected nets. |
| 7 | The preview names both affected nets | Now I’d like to reject the swap. | Reject the swap. Existing board assignments remain. |
| 7 | If the turn-six result differs | Can we trace what happens when we swap two pins in the source? I expected this result — the preview names both affected nets. | Capture the failing case, then repeat it once after the change. Confirm that the preview names both affected nets. |
| 8 | Existing board assignments remain | Now help me accept only that swap on a fresh preview. | Accept only that swap on a fresh preview. Unrelated nets keep their assignments. |
| 9 | Unrelated nets keep their assignments | Can we keep the turn-three example working when we accept only that swap on a fresh preview? Give me a repeatable check for both. | On the earlier fixture, repeat the turn-three check. Recheck ratsnest. Both affected pads update. Then use the newer fixture to accept only that swap on a fresh preview and confirm that unrelated nets keep their assignments. |
| 10 | Both the earlier workflow and the turn-eight case pass | Make a before-and-after pin-to-net report for just the accepted swap. | Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — the preview names both affected nets, existing board assignments remain, and unrelated nets keep their assignments. |

### 13.9 Panelization

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help me lay out several copies for a production panel. | Repeat an asymmetric board in a grid. Copy origins and rotations match the layout. |
| 2 | Copy origins and rotations match the layout | Add rails and tooling holes. | Measure their positions. Product copper stays intact. |
| 2 | If a rotated copy is wrong | Inspect one corner landmark per instance. | Compare the panel transforms with the source board. |
| 3 | Product copper stays intact | Distinguish repeated reference labels. | Inspect the assembly map. Each placed item is unambiguous. |
| 4 | Each placed item is unambiguous | Preserve intentional cutouts. | Compare the repeated outlines. Each source slot appears once per copy. |
| 5 | Each source slot appears once per copy | Hand off the panel files. | Reopen drill and outline exports and count copies and holes. |
| 6 | The turn-five check passes | Can a panel include one rotated copy? | Arrange two boards with one rotated. Both outlines stay inside the panel. |
| 7 | Both outlines stay inside the panel | What happens if we add tooling holes at panel coordinates? | Add tooling holes at panel coordinates. Their positions ignore board rotation. |
| 7 | If the turn-six result differs | Can we trace what happens when we arrange two boards with one rotated? I expected this result — both outlines stay inside the panel. | Keep the original input and rerun the smallest failing step after the repair. Confirm that both outlines stay inside the panel. |
| 8 | Their positions ignore board rotation | Can we inspect the second board’s drill layer? | Inspect the second board’s drill layer. Its drill centers coincide with its rotated pads. |
| 9 | Its drill centers coincide with its rotated pads | Let’s keep a regression for the turn-four change alongside this case. It should catch a change where we inspect the second board’s drill layer and lose the expected result. | On the earlier fixture, repeat the turn-four check. Compare the repeated outlines. Each source slot appears once per copy. Then use the newer fixture to inspect the second board’s drill layer and confirm that its drill centers coincide with its rotated pads. |
| 10 | Both the earlier workflow and the turn-eight case pass | Give the fabricator a panel drawing with one rotated drill target marked. | Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — both outlines stay inside the panel, their positions ignore board rotation, and its drill centers coincide with its rotated pads. |

### 13.10 Assembly verification

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | I want a placement list and a visual way to catch wrong orientations. | Generate a top/bottom placement proof. Asymmetric pin-one marks match the board. |
| 2 | Asymmetric pin-one marks match the board | Group equivalent BOM items. | Compare quantities. Each fitted component appears once. |
| 2 | If bottom parts face the wrong way | Show the viewing convention. | Compare one labeled bottom footprint against its pads. |
| 3 | Each fitted component appears once | Mark an optional part unfitted. | Inspect the chosen variant. It is omitted from the placement list. |
| 4 | It is omitted from the placement list | Rotate a component in the design. | Update the proof. Only that instance’s pose changes. |
| 5 | Only that instance’s pose changes | Deliver the assembly package. | Cross-check reference IDs across BOM, placement list and drawing. |
| 6 | The turn-five check passes | Can I catch a reversed diode in the handoff? | Mark a diode’s cathode in the footprint. The assembly drawing identifies that end. |
| 7 | The assembly drawing identifies that end | Help me rotate the placed diode 180 degrees. | Rotate the placed diode 180 degrees. The cathode mark follows it. |
| 7 | If the turn-six result differs | Can we trace what happens when we mark a diode’s cathode in the footprint? I expected this result — the assembly drawing identifies that end. | Record the discrepancy and retry the same steps after the fix. Confirm that the assembly drawing identifies that end. |
| 8 | The cathode mark follows it | Next I want to flip the part to the bottom. | Flip the part to the bottom. The bottom drawing and placement rotation agree. |
| 9 | The bottom drawing and placement rotation agree | Can we compare the turn-five example with what happens when we flip the part to the bottom? I want to be able to repeat both on the next build. | On the earlier fixture, repeat the turn-five check. Cross-check reference IDs across BOM, placement list and drawing. Then use the newer fixture to flip the part to the bottom and confirm that the bottom drawing and placement rotation agree. |
| 10 | Both the earlier workflow and the turn-eight case pass | Give assembly a bottom-side diode detail with its cathode clearly marked. | Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — the assembly drawing identifies that end, the cathode mark follows it, and the bottom drawing and placement rotation agree. |

## 14. Analog circuit simulator

A student draws low-voltage circuits and compares their behavior over time and frequency.

**Engineering depth.** Matrix conditioning, nonlinear device models, adaptive stepping, and convergence diagnostics make numerical behavior visible.

**Milestones** — [DC operating point](#141-dc-operating-point) · [Model library](#142-model-library) · [Transient solver](#143-transient-solver) · [Nonlinear operating points](#144-nonlinear-operating-points) · [AC analysis](#145-ac-analysis) · [Parameter sweeps](#146-parameter-sweeps) · [Controlled sources](#147-controlled-sources) · [Frequency-domain noise](#148-frequency-domain-noise) · [Tolerance analysis](#149-tolerance-analysis) · [Subcircuits and hierarchy](#1410-subcircuits-and-hierarchy)

### 14.1 DC operating point

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Let me draw a little divider and probe any node. | Drive two equal resistors in series from 1 V. Expect 0.5 V at the midpoint. Disconnect the reference and inspect the diagnostic. |
| 2 | If the opening check passes | Let me probe voltage between two nodes. | Reverse probe order and compare signs. |
| 2 | If the midpoint differs from half the supply | Show the node values and resistor connections behind this probe. | Compare against a 1 V equal-resistor divider with an explicit ground. |
| 3 | Probe polarity is correct | Change one resistor while keeping the probes. | Compare with the voltage-divider expression. |
| 4 | Changing resistance gives the expected voltage | Explain why an isolated branch cannot be solved. | Disconnect its reference and locate the affected branch. |
| 5 | The disconnected reference is diagnosed | Restore the circuit and repeat the solve. | Compare node voltages and source current. |
| 6 | The turn-five check passes | Can I use a divider as a reference? | Connect equal resistors across 2 V. The midpoint reads 1 V. |
| 7 | The midpoint reads 1 V | Help me double the lower resistance. | Double the lower resistance. The midpoint reads about 1.333 V. |
| 7 | If the turn-six result differs | Can we trace what happens when we connect equal resistors across 2 V? I expected this result — the midpoint reads 1 V. | Record the discrepancy and retry the same steps after the fix. Confirm that the midpoint reads 1 V. |
| 8 | The midpoint reads about 1.333 V | Next I want to reverse the supply. | Reverse the supply. The midpoint sign reverses. |
| 9 | The midpoint sign reverses | Can we compare the turn-five example with what happens when we reverse the supply? I want to be able to repeat both on the next build. | On the earlier fixture, repeat the turn-five check. Compare node voltages and source current. Then use the newer fixture to reverse the supply and confirm that the midpoint sign reverses. |
| 10 | Both the earlier workflow and the turn-eight case pass | Give me measured and calculated readings for the three divider setups. | Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — the midpoint reads 1 V, the midpoint reads about 1.333 V, and the midpoint sign reverses. |

### 14.2 Model library

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help me compare simple component models in the same circuit. | Swap two resistor models in the divider and inspect the calculated current. Use unequal known values and compare each current against the same circuit calculation. |
| 2 | If the opening check passes | Show me which parameter belongs to this instance. | Change one of two identical components and compare values. |
| 2 | If editing one resistor changes both | Distinguish model defaults from instance overrides. | Set unequal values and recompute the divider. |
| 3 | Instance overrides stay independent | Let a parameter reference another value. | Double a reference resistance and check dependent values. |
| 4 | Parameter references evaluate | Catch a circular parameter definition. | Make a two-name cycle and inspect its diagnostic. |
| 5 | A parameter cycle gives a useful diagnostic | Save a model with the circuit. | Reload without a user library and repeat the divider calculation. |
| 6 | The turn-five check passes | Let me inspect inherited model values. | Override one resistor model value. Its instance reports the override. |
| 7 | Its instance reports the override | Can we add another instance without an override? | Add another instance without an override. It reports the library value. |
| 7 | If the turn-six result differs | Can we trace what happens when we override one resistor model value? I expected this result — its instance reports the override. | Repeat the turn-six test from its starting state. Confirm that its instance reports the override. |
| 8 | It reports the library value | I’d also like to change the library default. | Change the library default. Only the inheriting instance changes. |
| 9 | Only the inheriting instance changes | Can we keep a regression case for what happens when we change the library default? I’d like it exercised alongside the opening example. | On the earlier fixture, repeat the turn-one check. Swap two resistor models in the divider and inspect the calculated current. Use unequal known values and compare each current against the same circuit calculation. Then use the newer fixture to change the library default and confirm that only the inheriting instance changes. |
| 10 | Both the earlier workflow and the turn-eight case pass | Save a model card separating inherited and overridden values. | Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — its instance reports the override, it reports the library value, and only the inheriting instance changes. |

### 14.3 Transient solver

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Show me how a capacitor charges after I flip the input. | For an ideal RC step, inspect voltage at one time constant, about 63.2% of the step. Halve the maximum step and compare convergence. |
| 2 | If the opening check passes | Let me zoom into the first part of the charge. | Check initial voltage and the one-time-constant marker. |
| 2 | If the charging curve depends strongly on step size | Help me find a time step where the result settles. | Compare voltage at one time constant over three successively smaller steps. |
| 3 | The charge curve reaches the expected marker | Compare charge and discharge from the same state. | Inspect opposite slopes for equal step magnitudes. |
| 4 | Opposite steps behave symmetrically | Help me tell a coarse time step from a circuit effect. | Halve the maximum step until sampled voltages stabilize. |
| 5 | The sampled curve has converged | Save the run with its initial conditions. | Reopen and overlay the original and repeated traces. |
| 6 | The turn-five check passes | Can I measure an RC time constant? | Step a discharged RC network. Voltage reaches about 63 percent at one time constant. |
| 7 | Voltage reaches about 63 percent at one time constant | Now I’d like to double capacitance. | Double capacitance. The time to that level doubles. |
| 7 | If the turn-six result differs | Can we trace what happens when we step a discharged RC network? I expected this result — voltage reaches about 63 percent at one time constant. | Capture the failing case, then repeat it once after the change. Confirm that voltage reaches about 63 percent at one time constant. |
| 8 | The time to that level doubles | Now help me halve the maximum time step. | Halve the maximum time step. The measured crossing converges. |
| 9 | The measured crossing converges | Can we keep the turn-three example working when we halve the maximum time step? Give me a repeatable check for both. | On the earlier fixture, repeat the turn-three check. Inspect opposite slopes for equal step magnitudes. Then use the newer fixture to halve the maximum time step and confirm that the measured crossing converges. |
| 10 | Both the earlier workflow and the turn-eight case pass | Plot the measured and expected RC crossing on the same axes. | Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — voltage reaches about 63 percent at one time constant, the time to that level doubles, and the measured crossing converges. |

### 14.4 Nonlinear operating points

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | I want to see how a diode behaves as I turn up a small source. | Sweep a diode and series resistor over a bounded low-voltage range. At one converged point, add the reported diode and resistor drops and compare with the supply. |
| 2 | If the opening check passes | Show voltage and current on the same sweep. | Check resistor drop equals current times resistance. |
| 2 | If a sweep point looks suspicious | Show its convergence status alongside the reported current. | Limit iterations at one point and inspect residual and status. |
| 3 | Voltage and current satisfy the resistor relation | Let me compare warm and cold starting guesses. | Compare converged solutions for the same circuit. |
| 4 | Different starting guesses converge | Explain when a point failed to converge. | Limit solver iterations and inspect residual reporting. |
| 5 | Failed points are distinguishable from valid points | Repeat the sweep in reverse. | Compare matching operating points within the stated solver tolerance. |
| 6 | The turn-five check passes | Can a diode curve cross zero smoothly? | Sweep a diode through zero bias. Current changes continuously near zero. |
| 7 | Current changes continuously near zero | What happens if we reverse its orientation? | Reverse its orientation. The forward branch changes direction. |
| 7 | If the turn-six result differs | Can we trace what happens when we sweep a diode through zero bias? I expected this result — current changes continuously near zero. | Keep the original input and rerun the smallest failing step after the repair. Confirm that current changes continuously near zero. |
| 8 | The forward branch changes direction | Can we repeat the sweep backward? | Repeat the sweep backward. Stable operating points agree at matching biases. |
| 9 | Stable operating points agree at matching biases | Let’s keep a regression for the turn-four change alongside this case. It should catch a change where we repeat the sweep backward and lose the expected result. | On the earlier fixture, repeat the turn-four check. Limit solver iterations and inspect residual reporting. Then use the newer fixture to repeat the sweep backward and confirm that stable operating points agree at matching biases. |
| 10 | Both the earlier workflow and the turn-eight case pass | Give me both diode sweeps with polarity and direction labeled. | Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — current changes continuously near zero, the forward branch changes direction, and stable operating points agree at matching biases. |

### 14.5 AC analysis

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | I want to compare the measured and predicted cutoff across component changes. | Sweep a first-order RC low-pass. Check the approximately −3 dB point against 1/(2πRC) before and after doubling C. |
| 2 | If the opening check passes | Read gain and phase at my cursor. | Check the first-order filter phase near cutoff. |
| 2 | If the cutoff marker is misplaced | Find the frequency where gain drops relative to the actual passband. | Compare the reference RC cutoff before and after doubling capacitance. |
| 3 | Gain and phase can be measured | Sweep two capacitor values together. | Doubling C should halve the cutoff. |
| 4 | Doubling capacitance shifts cutoff as expected | Let me see linear and logarithmic frequency axes. | Switch axes and compare values at identical frequencies. |
| 5 | The same frequency reads correctly on both axes | Export the sweep for independent plotting. | Parse frequency, magnitude, phase and units from the file. |
| 6 | The turn-five check passes | Let me compare phase as well as gain. | Sample an RC low-pass at cutoff. Phase is about minus 45 degrees. |
| 7 | Phase is about minus 45 degrees | Help me sweep a decade above cutoff. | Sweep a decade above cutoff. Phase approaches minus 90 degrees. |
| 7 | If the turn-six result differs | Can we trace what happens when we sample an RC low-pass at cutoff? I expected this result — phase is about minus 45 degrees. | Record the discrepancy and retry the same steps after the fix. Confirm that phase is about minus 45 degrees. |
| 8 | Phase approaches minus 90 degrees | Next I want to double the capacitor. | Double the capacitor. The phase crossing moves to half the frequency. |
| 9 | The phase crossing moves to half the frequency | Can we compare the turn-five example with what happens when we double the capacitor? I want to be able to repeat both on the next build. | On the earlier fixture, repeat the turn-five check. Parse frequency, magnitude, phase and units from the file. Then use the newer fixture to double the capacitor and confirm that the phase crossing moves to half the frequency. |
| 10 | Both the earlier workflow and the turn-eight case pass | Mark the old and new cutoff frequencies on one Bode plot. | Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — phase is about minus 45 degrees, phase approaches minus 90 degrees, and the phase crossing moves to half the frequency. |

### 14.6 Parameter sweeps

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help me see which resistor matters most to this output. | Sweep one divider resistor. The voltage follows the analytic divider curve. |
| 2 | The voltage follows the analytic divider curve | Sweep two parameters together. | Inspect table dimensions. Every requested combination occurs once. |
| 2 | If the sweep appears flat | Show the resolved instance parameter per point. | Compare the first and last circuit values. |
| 3 | Every requested combination occurs once | Select an operating constraint. | Filter by voltage. Boundary points follow the stated inequality. |
| 4 | Boundary points follow the stated inequality | Reuse a sweep with another source. | Compare configurations. Component values stay fixed. |
| 5 | Component values stay fixed | Export the sweep table. | Recalculate three points independently. |
| 6 | The turn-five check passes | Can I sweep two component values independently? | Sweep two resistances in a divider. Each pair gets its own result. |
| 7 | Each pair gets its own result | Can we include equal-value pairs? | Include equal-value pairs. They all produce half the supply. |
| 7 | If the turn-six result differs | Can we trace what happens when we sweep two resistances in a divider? I expected this result — each pair gets its own result. | Repeat the turn-six test from its starting state. Confirm that each pair gets its own result. |
| 8 | They all produce half the supply | I’d also like to reverse the outer sweep. | Reverse the outer sweep. Indexed results match by parameter pair. |
| 9 | Indexed results match by parameter pair | Can we keep a regression case for what happens when we reverse the outer sweep? I’d like it exercised alongside the opening example. | On the earlier fixture, repeat the turn-one check. Sweep one divider resistor. The voltage follows the analytic divider curve. Then use the newer fixture to reverse the outer sweep and confirm that indexed results match by parameter pair. |
| 10 | Both the earlier workflow and the turn-eight case pass | Make a sweep table I can check by its equal-resistance diagonal. | Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — each pair gets its own result, they all produce half the supply, and indexed results match by parameter pair. |

### 14.7 Controlled sources

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Let me model a small amplifier as a behavioral block. | Drive an ideal voltage-controlled source. Output equals gain times control voltage. |
| 2 | Output equals gain times control voltage | Give the output finite resistance. | Add a load. The measured drop matches the equivalent circuit. |
| 2 | If the gain sign reverses | Label the controlling and output polarities. | Reverse one probe and inspect the sign. |
| 3 | The measured drop matches the equivalent circuit | Use a current-controlled source. | Compare branch currents. Gain uses the correct dimensions. |
| 4 | Gain uses the correct dimensions | Diagnose an undefined control branch. | Remove its reference. The diagnostic names the affected source. |
| 5 | The diagnostic names the affected source | Package the block for reuse. | Simulate two independent instances at different inputs. |
| 6 | The turn-five check passes | Let me check a dependent source’s polarity. | Apply a positive control to a gain-two voltage source. The output doubles. |
| 7 | The output doubles | Now I’d like to reverse the sensing terminals. | Reverse the sensing terminals. The output changes sign. |
| 7 | If the turn-six result differs | Can we trace what happens when we apply a positive control to a gain-two voltage source? I expected this result — the output doubles. | Capture the failing case, then repeat it once after the change. Confirm that the output doubles. |
| 8 | The output changes sign | Now help me set gain to zero. | Set gain to zero. The output remains zero across the sweep. |
| 9 | The output remains zero across the sweep | Can we keep the turn-three example working when we set gain to zero? Give me a repeatable check for both. | On the earlier fixture, repeat the turn-three check. Compare branch currents. Gain uses the correct dimensions. Then use the newer fixture to set gain to zero and confirm that the output remains zero across the sweep. |
| 10 | Both the earlier workflow and the turn-eight case pass | Give me a polarity test card for the controlled source. | Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — the output doubles, the output changes sign, and the output remains zero across the sweep. |

### 14.8 Frequency-domain noise

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | I want to compare noise at two points in a quiet circuit. | Analyze a resistor at a stated temperature. Its reported voltage-noise density matches the reference model. |
| 2 | Its reported voltage-noise density matches the reference model | Combine independent sources. | Double equal independent contributions. Powers add as expected. |
| 2 | If density and integrated noise disagree | Show spectral units and bandwidth. | Integrate a flat reference spectrum over a known band. |
| 3 | Powers add as expected | Inspect one source at a time. | Compare the listed contributions. Their sum recovers total noise power. |
| 4 | Their sum recovers total noise power | Apply a low-pass filter. | Narrow bandwidth. Integrated output noise falls. |
| 5 | Integrated output noise falls | Export a labeled spectrum. | Reintegrate the sampled curve under the stated convention. |
| 6 | The turn-five check passes | Can I tell which resistor dominates noise? | Compare equal resistors at equal temperatures. Their source noise densities agree. |
| 7 | Their source noise densities agree | What happens if we double one temperature in kelvin? | Double one temperature in kelvin. Its noise power density doubles. |
| 7 | If the turn-six result differs | Can we trace what happens when we compare equal resistors at equal temperatures? I expected this result — their source noise densities agree. | Keep the original input and rerun the smallest failing step after the repair. Confirm that their source noise densities agree. |
| 8 | Its noise power density doubles | Can we narrow the integration band? | Narrow the integration band. Integrated white noise power falls with bandwidth. |
| 9 | Integrated white noise power falls with bandwidth | Let’s keep a regression for the turn-four change alongside this case. It should catch a change where we narrow the integration band and lose the expected result. | On the earlier fixture, repeat the turn-four check. Narrow bandwidth. Integrated output noise falls. Then use the newer fixture to narrow the integration band and confirm that integrated white noise power falls with bandwidth. |
| 10 | Both the earlier workflow and the turn-eight case pass | Give me a noise budget separating density from integrated power. | Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — their source noise densities agree, its noise power density doubles, and integrated white noise power falls with bandwidth. |

### 14.9 Tolerance analysis

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help me estimate how part tolerances affect a batch of circuits. | Vary two divider resistors over bounded ranges. Results stay inside analytic extremes. |
| 2 | Results stay inside analytic extremes | Use a repeatable seed. | Repeat the experiment. Sampled values match. |
| 2 | If samples exceed the bounds | Show sampled parameters for the extreme run. | Recalculate that divider point directly. |
| 3 | Sampled values match | Compare random variation with worst corners. | Evaluate all corners. The reference extrema are visible. |
| 4 | The reference extrema are visible | Relate drift to one component. | Plot output versus that value. Sensitivity direction matches a manual perturbation. |
| 5 | Sensitivity direction matches a manual perturbation | Share the experiment. | Reopen with the distribution, seed, units and sample count intact. |
| 6 | The turn-five check passes | Let me reproduce one tolerance outlier. | Record a sample seed. Rerunning yields the same component values. |
| 7 | Rerunning yields the same component values | Help me set one tolerance to zero. | Set one tolerance to zero. That component stays fixed. |
| 7 | If the turn-six result differs | Can we trace what happens when we record a sample seed? I expected this result — rerunning yields the same component values. | Record the discrepancy and retry the same steps after the fix. Confirm that rerunning yields the same component values. |
| 8 | That component stays fixed | Next I want to rerun the same seed with tighter tolerances. | Rerun the same seed with tighter tolerances. Sampled values stay within the revised bounds. |
| 9 | Sampled values stay within the revised bounds | Can we compare the turn-five example with what happens when we rerun the same seed with tighter tolerances? I want to be able to repeat both on the next build. | On the earlier fixture, repeat the turn-five check. Reopen with the distribution, seed, units and sample count intact. Then use the newer fixture to rerun the same seed with tighter tolerances and confirm that sampled values stay within the revised bounds. |
| 10 | Both the earlier workflow and the turn-eight case pass | Save one tolerance outlier with its exact component values. | Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — rerunning yields the same component values, that component stays fixed, and sampled values stay within the revised bounds. |

### 14.10 Subcircuits and hierarchy

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | I want to probe a reusable amplifier inside a bigger schematic. | Instantiate two identical divider subcircuits. Internal nodes have independent values. |
| 2 | Internal nodes have independent values | Expose a gain parameter. | Override one instance. The sibling remains at default. |
| 2 | If instances share a hidden node | Show qualified node names. | Drive the instances with different sources and compare probes. |
| 3 | The sibling remains at default | Nest one module inside another. | Probe its internal node. The complete path identifies the signal. |
| 4 | The complete path identifies the signal | Catch recursive definitions. | Create a cycle. The module chain is reported. |
| 5 | The module chain is reported | Flatten and compare. | Run flat and hierarchical versions and compare named boundary voltages. |
| 6 | The turn-five check passes | Can two subcircuits have identical internal labels? | Instantiate two dividers named alike internally. Each midpoint resolves within its instance. |
| 7 | Each midpoint resolves within its instance | Can we override one divider? | Override one divider. Only its output shifts. |
| 7 | If the turn-six result differs | Can we trace what happens when we instantiate two dividers named alike internally? I expected this result — each midpoint resolves within its instance. | Repeat the turn-six test from its starting state. Confirm that each midpoint resolves within its instance. |
| 8 | Only its output shifts | I’d also like to probe both by hierarchical path. | Probe both by hierarchical path. Both traces identify distinct instances. |
| 9 | Both traces identify distinct instances | Can we keep a regression case for what happens when we probe both by hierarchical path? I’d like it exercised alongside the opening example. | On the earlier fixture, repeat the turn-one check. Instantiate two identical divider subcircuits. Internal nodes have independent values. Then use the newer fixture to probe both by hierarchical path and confirm that both traces identify distinct instances. |
| 10 | Both the earlier workflow and the turn-eight case pass | Give me a probe list that distinguishes the two internal midpoints. | Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — each midpoint resolves within its instance, only its output shifts, and both traces identify distinct instances. |

## 15. Digital logic simulator and waveform viewer

A student builds clocked circuits and traces a wrong output back through logic.

**Engineering depth.** Event scheduling, four-state values, simultaneous updates, and hierarchical tracing demand precise semantics.

**Milestones** — [Combinational logic](#151-combinational-logic) · [Reusable circuit blocks](#152-reusable-circuit-blocks) · [Clocked logic](#153-clocked-logic) · [Testbench stimuli](#154-testbench-stimuli) · [Trace debugging](#155-trace-debugging) · [Propagation delays](#156-propagation-delays) · [Shared buses](#157-shared-buses) · [Memory components](#158-memory-components) · [Multiple clock domains](#159-multiple-clock-domains) · [Assertions and coverage](#1510-assertions-and-coverage)

### 15.1 Combinational logic

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Let me wire up a small adder and inspect its signals. | Enumerate every pair of two-bit inputs against integer addition. Leave an input undriven and inspect the documented unknown state. |
| 2 | If the opening check passes | Inspect the carry from a single addition. | Compare low and high bits with the truth table. |
| 2 | If one adder row is wrong | Follow the bad carry through a single input combination. | Inspect intermediate bits and compare with the hand-calculated sum. |
| 3 | The carry can be traced | Let an input float without silently becoming zero. | Inspect the propagated four-state value. |
| 4 | Undriven inputs propagate the declared unknown state | Show me a bus in binary and hexadecimal. | Compare values at boundary 0111 to 1000. |
| 5 | The bus representation is unambiguous | Save and reload the adder. | Re-run every input combination. |
| 6 | The turn-five check passes | Can I compare a gate against a small truth table? | Enumerate both inputs of XOR. Only unequal pairs read high. |
| 7 | Only unequal pairs read high | Can we tie both inputs together? | Tie both inputs together. Output stays low for both stable levels. |
| 7 | If the turn-six result differs | Can we trace what happens when we enumerate both inputs of XOR? I expected this result — only unequal pairs read high. | Repeat the turn-six test from its starting state. Confirm that only unequal pairs read high. |
| 8 | Output stays low for both stable levels | I’d also like to invert one tied input. | Invert one tied input. Output stays high for both stable levels. |
| 9 | Output stays high for both stable levels | Can we keep a regression case for what happens when we invert one tied input? I’d like it exercised alongside the opening example. | On the earlier fixture, repeat the turn-one check. Enumerate every pair of two-bit inputs against integer addition. Leave an input undriven and inspect the documented unknown state. Then use the newer fixture to invert one tied input and confirm that output stays high for both stable levels. |
| 10 | Both the earlier workflow and the turn-eight case pass | Make the XOR result easy to compare against all four input pairs. | Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — only unequal pairs read high, output stays low for both stable levels, and output stays high for both stable levels. |

### 15.2 Reusable circuit blocks

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | I want to build a larger circuit out of parts I already understand. | Place two instances of a one-bit adder and check carry propagation. Try a carry from the low bit into the high bit and inspect the two instances separately. |
| 2 | If the opening check passes | Rename an internal wire in just the block definition. | Verify both instances retain distinct signal paths. |
| 2 | If two block instances share a signal unexpectedly | Trace the hierarchy for that one internal wire. | Drive different input patterns and inspect both instance paths. |
| 3 | The renamed wire is visible through its hierarchy | Let me look inside one instance while it runs. | Feed different operands and inspect each local signal. |
| 4 | The instances have distinct states | Catch a port-width mismatch during wiring. | Connect a two-bit source to a one-bit port and inspect the indicated range. |
| 5 | A port-width error is localized | Reopen a nested circuit. | Compare instance hierarchy and adder truth table. |
| 6 | The turn-five check passes | Let me revise a block pin order. | Swap two displayed input pins. Existing wires retain their logical connections. |
| 7 | Existing wires retain their logical connections | Now I’d like to instantiate the revised block. | Instantiate the revised block. Its pin labels match the definition. |
| 7 | If the turn-six result differs | Can we trace what happens when we swap two displayed input pins? I expected this result — existing wires retain their logical connections. | Capture the failing case, then repeat it once after the change. Confirm that existing wires retain their logical connections. |
| 8 | Its pin labels match the definition | Now help me rename one pin. | Rename one pin. An existing wire still drives its intended signal. |
| 9 | An existing wire still drives its intended signal | Can we keep the turn-three example working when we rename one pin? Give me a repeatable check for both. | On the earlier fixture, repeat the turn-three check. Feed different operands and inspect each local signal. Then use the newer fixture to rename one pin and confirm that an existing wire still drives its intended signal. |
| 10 | Both the earlier workflow and the turn-eight case pass | Give me a pin map before and after the reusable block edit. | Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — existing wires retain their logical connections, its pin labels match the definition, and an existing wire still drives its intended signal. |

### 15.3 Clocked logic

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | I need to see what registers sampled on the same edge. | Connect two registers in series. Verify a value takes two active edges to traverse them regardless of component construction order. |
| 2 | If the opening check passes | Let me single-step clock edges. | Compare both register values around one edge. |
| 2 | If register order changes the answer | Show what both registers sampled before any outputs updated. | Reverse construction order and compare state at each rising edge. |
| 3 | Each clock edge samples the expected values | Make reset timing explicit. | Assert reset between edges and observe the declared reset behavior. |
| 4 | The reset semantics are visible | Help me inspect two simultaneous updates. | Reverse construction order and compare their timestamps and state. |
| 5 | Event ordering is reproducible | Repeat the clocked run from reset. | Compare traces across ten edges. |
| 6 | The turn-five check passes | Can I inspect reset priority? | Assert reset on a rising edge. The register takes its reset value. |
| 7 | The register takes its reset value | What happens if we hold reset through a data change? | Hold reset through a data change. Stored output stays reset. |
| 7 | If the turn-six result differs | Can we trace what happens when we assert reset on a rising edge? I expected this result — the register takes its reset value. | Keep the original input and rerun the smallest failing step after the repair. Confirm that the register takes its reset value. |
| 8 | Stored output stays reset | Can we release reset before the next edge? | Release reset before the next edge. The next edge captures data. |
| 9 | The next edge captures data | Let’s keep a regression for the turn-four change alongside this case. It should catch a change where we release reset before the next edge and lose the expected result. | On the earlier fixture, repeat the turn-four check. Reverse construction order and compare their timestamps and state. Then use the newer fixture to release reset before the next edge and confirm that the next edge captures data. |
| 10 | Both the earlier workflow and the turn-eight case pass | Save a waveform showing the edge where reset releases. | Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — the register takes its reset value, stored output stays reset, and the next edge captures data. |

### 15.4 Testbench stimuli

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | I need a short repeatable test for this counter. | Drive reset and a known number of clock pulses from a saved sequence. Compare the last count and the number of clock edges with the scripted values. |
| 2 | If the opening check passes | Let me hold a signal for several cycles. | Count sampled edges during the hold. |
| 2 | If a testbench transition lands on the wrong tick | Expose its scheduled time and actual sampling edge. | Use one transition midway between edges and inspect both times. |
| 3 | The hold lasts the right cycle count | Compare expected output at a chosen edge. | Introduce one wrong expected bit and locate it. |
| 4 | The first wrong bit can be found | Keep asynchronous events between ticks. | Schedule an input halfway through a period and inspect its timestamp. |
| 5 | Between-edge events retain their times | Rerun after editing just one stimulus. | Diff signal changes before and after that edit. |
| 6 | The turn-five check passes | Let me express a repeated pulse train. | Generate four pulses. The trace has four rising edges. |
| 7 | The trace has four rising edges | Help me shift the start one tick. | Shift the start one tick. Every edge shifts by one tick. |
| 7 | If the turn-six result differs | Can we trace what happens when we generate four pulses? I expected this result — the trace has four rising edges. | Record the discrepancy and retry the same steps after the fix. Confirm that the trace has four rising edges. |
| 8 | Every edge shifts by one tick | Next I want to cancel the last pulse. | Cancel the last pulse. The first three keep their timings. |
| 9 | The first three keep their timings | Can we compare the turn-five example with what happens when we cancel the last pulse? I want to be able to repeat both on the next build. | On the earlier fixture, repeat the turn-five check. Diff signal changes before and after that edit. Then use the newer fixture to cancel the last pulse and confirm that the first three keep their timings. |
| 10 | Both the earlier workflow and the turn-eight case pass | Give me a stimulus listing with each pulse’s start tick. | Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — the trace has four rising edges, every edge shifts by one tick, and the first three keep their timings. |

### 15.5 Trace debugging

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help me find the first cycle where this counter diverges. | Reset on a known edge, compare against an expected trace, and export/reopen the waveform. Check the first mismatching timestamp and hierarchical signal name. |
| 2 | If the opening check passes | Jump straight to the first differing cycle. | Seed one mismatch and verify the cursor time. |
| 2 | If the debugger jumps one edge late | Line up the expected and captured counter traces at reset. | Locate the earliest timestamp at which the compared values differ. |
| 3 | The cursor reaches the first mismatch | Group buses without hiding individual bits. | Compare a grouped value with its expanded signals. |
| 4 | Bus expansion agrees with grouped values | Explain the previous driver of a bad signal. | Follow a register output back through one active edge. |
| 5 | The driver can be traced across an edge | Share a portable waveform with a teammate. | Open externally and compare clock, hierarchy and first mismatch. |
| 6 | The turn-five check passes | Can I bookmark the first divergence? | Compare expected and actual counters. The first unequal tick is marked. |
| 7 | The first unequal tick is marked | Can we fix the stimulus before that tick? | Fix the stimulus before that tick. The mismatch moves or clears. |
| 7 | If the turn-six result differs | Can we trace what happens when we compare expected and actual counters? I expected this result — the first unequal tick is marked. | Repeat the turn-six test from its starting state. Confirm that the first unequal tick is marked. |
| 8 | The mismatch moves or clears | I’d also like to step to the preceding tick. | Step to the preceding tick. Both values agree there. |
| 9 | Both values agree there | Can we keep a regression case for what happens when we step to the preceding tick? I’d like it exercised alongside the opening example. | On the earlier fixture, repeat the turn-one check. Reset on a known edge, compare against an expected trace, and export/reopen the waveform. Check the first mismatching timestamp and hierarchical signal name. Then use the newer fixture to step to the preceding tick and confirm that both values agree there. |
| 10 | Both the earlier workflow and the turn-eight case pass | Package the last matching and first divergent counter ticks. | Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — the first unequal tick is marked, the mismatch moves or clears, and both values agree there. |

### 15.6 Propagation delays

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help me see whether a short pulse actually reaches the output. | Drive a gate with a known delay. Output transitions appear at the specified times. |
| 2 | Output transitions appear at the specified times | Compare inertial and transport behavior. | Inject a narrow pulse. Each mode follows its documented rule. |
| 2 | If a pulse arrives immediately | Show scheduled and committed transitions. | Compare an isolated edge with the gate delay. |
| 3 | Each mode follows its documented rule | Use different rise and fall delays. | Measure edge lags. Each has the configured value. |
| 4 | Each has the configured value | Trace a glitch through a reconvergent path. | Inspect both path delays. The hazard duration is measurable. |
| 5 | The hazard duration is measurable | Export a timing diagram. | Compare its timestamps to the simulator event list. |
| 6 | The turn-five check passes | Let me distinguish a short pulse from a settled value. | Pulse an inverter for less than its modeled delay. The trace follows the stated delay model. |
| 7 | The trace follows the stated delay model | Now I’d like to lengthen the pulse past the delay. | Lengthen the pulse past the delay. A settled output transition appears. |
| 7 | If the turn-six result differs | Can we trace what happens when we pulse an inverter for less than its modeled delay? I expected this result — the trace follows the stated delay model. | Capture the failing case, then repeat it once after the change. Confirm that the trace follows the stated delay model. |
| 8 | A settled output transition appears | Now help me change only the falling delay. | Change only the falling delay. Only the affected edge timing changes. |
| 9 | Only the affected edge timing changes | Can we keep the turn-three example working when we change only the falling delay? Give me a repeatable check for both. | On the earlier fixture, repeat the turn-three check. Measure edge lags. Each has the configured value. Then use the newer fixture to change only the falling delay and confirm that only the affected edge timing changes. |
| 10 | Both the earlier workflow and the turn-eight case pass | Mark both stimulus and delayed output edges on one waveform. | Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — the trace follows the stated delay model, a settled output transition appears, and only the affected edge timing changes. |

### 15.7 Shared buses

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help several simulated devices take turns on one bus. | Enable one tri-state driver. Its value appears on the wire. |
| 2 | Its value appears on the wire | Drive the same value twice. | Enable equal drivers. The resolved bit remains known. |
| 2 | If a released driver still dominates | Show each driver’s contribution. | Disable all drivers and inspect the high-impedance state. |
| 3 | The resolved bit remains known | Create a contention deliberately. | Enable opposite drivers. The conflicted bit is marked unknown. |
| 4 | The conflicted bit is marked unknown | Inspect a partly driven word. | Mix driven and floating bits. The display preserves each bit’s state. |
| 5 | The display preserves each bit’s state | Save a bus handover test. | Replay driver-enable order and check the resolved waveform. |
| 6 | The turn-five check passes | Can I see which driver wins a bus? | Drive opposite levels simultaneously. The trace marks contention. |
| 7 | The trace marks contention | What happens if we release one driver? | Release one driver. The remaining driver sets the level. |
| 7 | If the turn-six result differs | Can we trace what happens when we drive opposite levels simultaneously? I expected this result — the trace marks contention. | Keep the original input and rerun the smallest failing step after the repair. Confirm that the trace marks contention. |
| 8 | The remaining driver sets the level | Can we release both drivers? | Release both drivers. The bus enters its undriven state. |
| 9 | The bus enters its undriven state | Let’s keep a regression for the turn-four change alongside this case. It should catch a change where we release both drivers and lose the expected result. | On the earlier fixture, repeat the turn-four check. Mix driven and floating bits. The display preserves each bit’s state. Then use the newer fixture to release both drivers and confirm that the bus enters its undriven state. |
| 10 | Both the earlier workflow and the turn-eight case pass | Give me a bus trace with each driver enable visible. | Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — the trace marks contention, the remaining driver sets the level, and the bus enters its undriven state. |

### 15.8 Memory components

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Let me build and inspect a tiny working memory. | Write two different addresses. Subsequent reads return their corresponding values. |
| 2 | Subsequent reads return their corresponding values | Mask a byte on write. | Update half a word. Untouched bytes retain their values. |
| 2 | If writes leak into adjacent cells | Trace decoded address and byte enables. | Write a single cell between two sentinels. |
| 3 | Untouched bytes retain their values | Define same-edge read/write behavior. | Exercise one address. The observed value matches the declared policy. |
| 4 | The observed value matches the declared policy | Initialize from a file. | Load a known pattern. Address order and width match. |
| 5 | Address order and width match | Dump the final memory. | Reload and compare every cell and unknown bit. |
| 6 | The turn-five check passes | Can I inspect a partial memory write? | Initialize a two-byte word. Both bytes read back. |
| 7 | Both bytes read back | Help me write one byte with a mask. | Write one byte with a mask. The other byte stays intact. |
| 7 | If the turn-six result differs | Can we trace what happens when we initialize a two-byte word? I expected this result — both bytes read back. | Record the discrepancy and retry the same steps after the fix. Confirm that both bytes read back. |
| 8 | The other byte stays intact | Next I want to read through another address. | Read through another address. The original word retains its masked update. |
| 9 | The original word retains its masked update | Can we compare the turn-five example with what happens when we read through another address? I want to be able to repeat both on the next build. | On the earlier fixture, repeat the turn-five check. Reload and compare every cell and unknown bit. Then use the newer fixture to read through another address and confirm that the original word retains its masked update. |
| 10 | Both the earlier workflow and the turn-eight case pass | Save a masked-write example with the before and after bytes. | Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — both bytes read back, the other byte stays intact, and the original word retains its masked update. |

### 15.9 Multiple clock domains

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help me reason about a request crossing two simulated clock domains. | Run unrelated periodic clocks. Their edge times follow independent sequences. |
| 2 | Their edge times follow independent sequences | Inspect a synchronizer model. | Toggle an input near an edge. The sampled sequence is visible. |
| 2 | If edges slide onto the same tick | Show scheduling precision. | Compare repeated timestamps with exact rational periods. |
| 3 | The sampled sequence is visible | Flag setup-window ambiguity. | Sweep transitions across the edge. The model flags only the configured interval. |
| 4 | The model flags only the configured interval | Follow a request and acknowledgement. | Vary clock phase. Requests can be counted end to end. |
| 5 | Requests can be counted end to end | Replay a phase-sensitive case. | Compare event order and sampling diagnostics under the same seed. |
| 6 | The turn-five check passes | Let me compare two unrelated clocks. | Count edges for periods three and five. Their rising edges coincide every fifteen ticks. |
| 7 | Their rising edges coincide every fifteen ticks | Can we offset one phase by one tick? | Offset one phase by one tick. Coincidence ticks shift predictably. |
| 7 | If the turn-six result differs | Can we trace what happens when we count edges for periods three and five? I expected this result — their rising edges coincide every fifteen ticks. | Repeat the turn-six test from its starting state. Confirm that their rising edges coincide every fifteen ticks. |
| 8 | Coincidence ticks shift predictably | I’d also like to pause one clock. | Pause one clock. The other counter continues. |
| 9 | The other counter continues | Can we keep a regression case for what happens when we pause one clock? I’d like it exercised alongside the opening example. | On the earlier fixture, repeat the turn-one check. Run unrelated periodic clocks. Their edge times follow independent sequences. Then use the newer fixture to pause one clock and confirm that the other counter continues. |
| 10 | Both the earlier workflow and the turn-eight case pass | Give me a trace clearly marking coincident edges of both clocks. | Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — their rising edges coincide every fifteen ticks, coincidence ticks shift predictably, and the other counter continues. |

### 15.10 Assertions and coverage

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help me see what my digital design’s tests have missed. | Assert that grants are mutually exclusive. A seeded double grant gives one counterexample. |
| 2 | A seeded double grant gives one counterexample | Check a bounded response property. | Delay an acknowledgement. The exact missed deadline is reported. |
| 2 | If a valid cycle trips the assertion | Show sampling edge and evaluated bits. | Compare just-before and just-after-edge states. |
| 3 | The exact missed deadline is reported | Measure case coverage. | Omit one input combination. It appears as uncovered. |
| 4 | It appears as uncovered | Minimize a failing sequence. | Remove irrelevant stimulus. The same assertion still fails. |
| 5 | The same assertion still fails | Package a regression test. | Replay the minimal test against a corrected and original circuit. |
| 6 | The turn-five check passes | Can a passing assertion still lack coverage? | Run an implication whose trigger never fires. The trigger count is zero. |
| 7 | The trigger count is zero | Now I’d like to stimulate the trigger once legally. | Stimulate the trigger once legally. Coverage increments once. |
| 7 | If the turn-six result differs | Can we trace what happens when we run an implication whose trigger never fires? I expected this result — the trigger count is zero. | Capture the failing case, then repeat it once after the change. Confirm that the trigger count is zero. |
| 8 | Coverage increments once | Now help me violate the response on the next trigger. | Violate the response on the next trigger. The failure names its triggering cycle. |
| 9 | The failure names its triggering cycle | Can we keep the turn-three example working when we violate the response on the next trigger? Give me a repeatable check for both. | On the earlier fixture, repeat the turn-three check. Omit one input combination. It appears as uncovered. Then use the newer fixture to violate the response on the next trigger and confirm that the failure names its triggering cycle. |
| 10 | Both the earlier workflow and the turn-eight case pass | Make a report that separates untriggered assertions from tested ones. | Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — the trigger count is zero, coverage increments once, and the failure names its triggering cycle. |

## 16. Digital sculpting studio

A sculptor shapes dense meshes using pressure-sensitive brushes and local refinements.

**Engineering depth.** Dynamic topology, surface sampling, symmetry, undo memory, and multiresolution detail can conflict.

**Milestones** — [Brush a surface](#161-brush-a-surface) · [Brush behavior](#162-brush-behavior) · [Local detail](#163-local-detail) · [Masks and layers](#164-masks-and-layers) · [Multiresolution work](#165-multiresolution-work) · [Retopology](#166-retopology) · [Surface detail baking](#167-surface-detail-baking) · [Surface painting](#168-surface-painting) · [Pose tools](#169-pose-tools) · [Scan cleanup](#1610-scan-cleanup)

### 16.1 Brush a surface

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Give me clay I can push and smooth with a stylus. | Replay a recorded stroke with varying pressure twice. Compare the affected region and verify zero pressure leaves vertices unmoved. |
| 2 | If the opening check passes | Show how pressure changes the stroke. | Replay half and full pressure along the same path. |
| 2 | If repeating a stroke gives a different footprint | Show me the sampled pressure and surface points. | Replay the same stroke against two identical sphere copies. |
| 3 | Pressure changes the stroke predictably | Mirror a stroke through the center plane. | Compare vertex displacements on paired vertices. |
| 4 | Mirrored displacements agree | Keep a masked patch untouched. | Draw across the mask edge and inspect protected vertices. |
| 5 | Masked vertices stay protected | Undo the complete stroke in one action. | Compare vertex positions with the original mesh. |
| 6 | The turn-five check passes | Can the brush respect a mesh boundary? | Stroke across an open rim. The rim remains identifiable. |
| 7 | The rim remains identifiable | Now I’d like to pin the rim. | Pin the rim. Pinned vertices stay fixed. |
| 7 | If the turn-six result differs | Can we trace what happens when we stroke across an open rim? I expected this result — the rim remains identifiable. | Capture the failing case, then repeat it once after the change. Confirm that the rim remains identifiable. |
| 8 | Pinned vertices stay fixed | Now help me release one rim vertex. | Release one rim vertex. Only released vertices can follow the stroke. |
| 9 | Only released vertices can follow the stroke | Can we keep the turn-three example working when we release one rim vertex? Give me a repeatable check for both. | On the earlier fixture, repeat the turn-three check. Compare vertex displacements on paired vertices. Then use the newer fixture to release one rim vertex and confirm that only released vertices can follow the stroke. |
| 10 | Both the earlier workflow and the turn-eight case pass | Give me a mesh patch showing which rim vertices were pinned. | Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — the rim remains identifiable, pinned vertices stay fixed, and only released vertices can follow the stroke. |

### 16.2 Brush behavior

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | I want clay and smoothing brushes that feel different under the same hand motion. | Replay one stroke on identical sphere copies. Compare displacement and roughness in the marked area before and after each brush. |
| 2 | If the opening check passes | Change radius without changing peak strength. | Compare center displacement and affected area. |
| 2 | If brush size changes depth unexpectedly | Separate the radius adjustment from the peak displacement. | Measure the center and footprint of two strokes at equal pressure. |
| 3 | Radius and strength can be varied independently | Smooth a noisy ridge without flattening the whole surface. | Measure roughness on and outside the ridge. |
| 4 | Smoothing stays within the ridge | Let me invert a brush temporarily. | Reverse a short displacement and inspect the direction. |
| 5 | The inverse brush pushes the other way | Save a brush preset and try it again. | Compare footprint and strength on an untouched sphere. |
| 6 | The turn-five check passes | Let me taper a stroke by pressure. | Draw a rising-pressure line. Its depth increases. |
| 7 | Its depth increases | What happens if we reverse the pressure ramp? | Reverse the pressure ramp. Depth tapers in the opposite direction. |
| 7 | If the turn-six result differs | Can we trace what happens when we draw a rising-pressure line? I expected this result — its depth increases. | Keep the original input and rerun the smallest failing step after the repair. Confirm that its depth increases. |
| 8 | Depth tapers in the opposite direction | Can we use constant pressure? | Use constant pressure. Variation stays within the brush’s documented spacing behavior. |
| 9 | Variation stays within the brush’s documented spacing behavior | Let’s keep a regression for the turn-four change alongside this case. It should catch a change where we use constant pressure and lose the expected result. | On the earlier fixture, repeat the turn-four check. Reverse a short displacement and inspect the direction. Then use the newer fixture to use constant pressure and confirm that variation stays within the brush’s documented spacing behavior. |
| 10 | Both the earlier workflow and the turn-eight case pass | Save three pressure strokes under the same brush settings. | Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — its depth increases, depth tapers in the opposite direction, and variation stays within the brush’s documented spacing behavior. |

### 16.3 Local detail

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | I want a sharp crease on one cheek without making the whole model heavier. | Refine under the brush, inspect triangle density inside and outside it, and check open boundaries or seams after undo. |
| 2 | If the opening check passes | Keep triangles dense only around the crease. | Compare local and remote edge lengths. |
| 2 | If detail refinement opens a seam | Show the boundary where old faces meet the refined patch. | Count boundary edges before and after one local refinement. |
| 3 | Refinement stays local | Refine a stroke near an open boundary. | Count boundary loops before and after. |
| 4 | The nearby boundary is intact | Help me notice accidental self-overlap. | Inspect a folded fixture under the sculpting preview. |
| 5 | Any folded-over area can be inspected | Undo the refinement itself. | Compare face count and connectivity with the starting mesh. |
| 6 | The turn-five check passes | Can I refine one eyelid locally? | Subdivide a marked patch. Neighboring density stays stable outside the transition. |
| 7 | Neighboring density stays stable outside the transition | Help me brush near the border. | Brush near the border. No crack appears at the join. |
| 7 | If the turn-six result differs | Can we trace what happens when we subdivide a marked patch? I expected this result — neighboring density stays stable outside the transition. | Record the discrepancy and retry the same steps after the fix. Confirm that neighboring density stays stable outside the transition. |
| 8 | No crack appears at the join | Next I want to undo the refinement. | Undo the refinement. The original patch topology returns. |
| 9 | The original patch topology returns | Can we compare the turn-five example with what happens when we undo the refinement? I want to be able to repeat both on the next build. | On the earlier fixture, repeat the turn-five check. Compare face count and connectivity with the starting mesh. Then use the newer fixture to undo the refinement and confirm that the original patch topology returns. |
| 10 | Both the earlier workflow and the turn-eight case pass | Show the refined eyelid beside its original topology. | Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — neighboring density stays stable outside the transition, no crack appears at the join, and the original patch topology returns. |

### 16.4 Masks and layers

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | I want to try a bolder expression and dial it back later. | Record one deformation separately on a marked region. Mute the deformation and compare the marked vertices with their original positions. |
| 2 | If the opening check passes | Fade the expression halfway. | Measure a known vertex displacement at weights 0, 0.5 and 1. |
| 2 | If fading the layer distorts unrelated areas | Limit the layer’s influence to its recorded displacement. | Compare inside and outside vertices at weights zero and one. |
| 3 | Layer weight interpolates the displacement | Protect the eyelids while editing the cheek. | Compare protected vertices before and after. |
| 4 | The eyelid stays protected | Combine two layers in a different order. | Inspect the stated combination rule on overlapping strokes. |
| 5 | Overlapping layers have a predictable result | Reopen with one layer muted. | Check visibility, weight and resulting surface. |
| 6 | The turn-five check passes | Let me blend two sculpt layers. | Offset one patch on each layer. Both offsets appear at full weight. |
| 7 | Both offsets appear at full weight | Can we halve one layer? | Halve one layer. Its displacement halves. |
| 7 | If the turn-six result differs | Can we trace what happens when we offset one patch on each layer? I expected this result — both offsets appear at full weight. | Repeat the turn-six test from its starting state. Confirm that both offsets appear at full weight. |
| 8 | Its displacement halves | I’d also like to invert the mask on that layer. | Invert the mask on that layer. The other layer keeps its affected vertices. |
| 9 | The other layer keeps its affected vertices | Can we keep a regression case for what happens when we invert the mask on that layer? I’d like it exercised alongside the opening example. | On the earlier fixture, repeat the turn-one check. Record one deformation separately on a marked region. Mute the deformation and compare the marked vertices with their original positions. Then use the newer fixture to invert the mask on that layer and confirm that the other layer keeps its affected vertices. |
| 10 | Both the earlier workflow and the turn-eight case pass | Give me a layer comparison with both masks visible. | Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — both offsets appear at full weight, its displacement halves, and the other layer keeps its affected vertices. |

### 16.5 Multiresolution work

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Let me reshape the silhouette and keep the pores I sculpted earlier. | Change a coarse shape, return to the fine level, save/reopen, and compare local detail placement and silhouette with a reference. |
| 2 | If the opening check passes | Keep the low-resolution silhouette editable. | Move the coarse cheek and inspect the fine outline. |
| 2 | If returning to high detail shifts the pores | Track the fine features against a coarse reference point. | Move the coarse cheek, return to the fine level and compare local offsets. |
| 3 | The coarse edit carries fine detail | Show what detail belongs to each level. | Toggle adjacent levels and compare local features. |
| 4 | Each level’s contribution is visible | Warn before changing topology would orphan a detail level. | Try a local remesh on a copy and inspect the recovery choice. |
| 5 | Topology changes are handled deliberately | Export the chosen subdivision level. | Compare face count, units and silhouette in a separate viewer. |
| 6 | The turn-five check passes | Can coarse edits carry detailed pores? | Crease a high-resolution patch. Its detail is visible. |
| 7 | Its detail is visible | Now I’d like to move the coarse silhouette. | Move the coarse silhouette. The crease follows the displaced surface. |
| 7 | If the turn-six result differs | Can we trace what happens when we crease a high-resolution patch? I expected this result — its detail is visible. | Capture the failing case, then repeat it once after the change. Confirm that its detail is visible. |
| 8 | The crease follows the displaced surface | Now help me return to full resolution. | Return to full resolution. The fine relief remains visible. |
| 9 | The fine relief remains visible | Can we keep the turn-three example working when we return to full resolution? Give me a repeatable check for both. | On the earlier fixture, repeat the turn-three check. Toggle adjacent levels and compare local features. Then use the newer fixture to return to full resolution and confirm that the fine relief remains visible. |
| 10 | Both the earlier workflow and the turn-eight case pass | Make a coarse-to-fine comparison of the moved crease. | Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — its detail is visible, the crease follows the displaced surface, and the fine relief remains visible. |

### 16.6 Retopology

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help me build a clean low-density surface over a detailed sculpt. | Draw a quad patch on a sphere. Its vertices stay on the reference surface. |
| 2 | Its vertices stay on the reference surface | Guide loops around an opening. | Inspect neighboring quads. The loop follows its marked rim. |
| 2 | If vertices jump to the far side | Show projection direction and hit distance. | Compare near and far surfaces on a thin shell. |
| 3 | The loop follows its marked rim | Relax spacing without shrinking the outline. | Measure boundary vertices. The outline remains fixed. |
| 4 | The outline remains fixed | Mirror and join the seam. | Count seam vertices. Duplicates are merged as intended. |
| 5 | Duplicates are merged as intended | Export the base mesh. | Check normals, open boundaries and reference deviation. |
| 6 | The turn-five check passes | Let me trace loops around an opening. | Retopologize a mesh with one hole. The hole stays open. |
| 7 | The hole stays open | What happens if we move one loop toward the rim? | Move one loop toward the rim. Neighboring faces retain their winding. |
| 7 | If the turn-six result differs | Can we trace what happens when we retopologize a mesh with one hole? I expected this result — the hole stays open. | Keep the original input and rerun the smallest failing step after the repair. Confirm that the hole stays open. |
| 8 | Neighboring faces retain their winding | Can we project the loop back to the source? | Project the loop back to the source. Vertices land on the intended side. |
| 9 | Vertices land on the intended side | Let’s keep a regression for the turn-four change alongside this case. It should catch a change where we project the loop back to the source and lose the expected result. | On the earlier fixture, repeat the turn-four check. Count seam vertices. Duplicates are merged as intended. Then use the newer fixture to project the loop back to the source and confirm that vertices land on the intended side. |
| 10 | Both the earlier workflow and the turn-eight case pass | Give me a topology view I can use to trace the rim loop. | Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — the hole stays open, neighboring faces retain their winding, and vertices land on the intended side. |

### 16.7 Surface detail baking

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | I want a lighter model that still shows the fine sculpted detail. | Bake a marked bump onto a flat low-poly patch. Lighting reveals it at the expected UV position. |
| 2 | Lighting reveals it at the expected UV position | Adjust the projection cage. | Inspect missed rays. The target region is covered. |
| 2 | If the bump looks like a dent | Show the normal-map convention. | Compare lighting under two known light directions. |
| 3 | The target region is covered | Control padding near UV borders. | Downsample the map. Neighboring islands do not bleed together. |
| 4 | Neighboring islands do not bleed together | Compare tangent orientations. | Rotate one island. The world-space shading stays consistent. |
| 5 | The world-space shading stays consistent | Reopen the baked asset externally. | Compare landmarks, shading and map orientation. |
| 6 | The turn-five check passes | Can I catch a flipped tangent seam? | Bake a slanted ridge across a UV seam. Lighting follows the ridge on both sides. |
| 7 | Lighting follows the ridge on both sides | Help me mirror one island. | Mirror one island. Its handedness is accounted for. |
| 7 | If the turn-six result differs | Can we trace what happens when we bake a slanted ridge across a UV seam? I expected this result — lighting follows the ridge on both sides. | Record the discrepancy and retry the same steps after the fix. Confirm that lighting follows the ridge on both sides. |
| 8 | Its handedness is accounted for | Next I want to rotate the light. | Rotate the light. The seam does not reverse the apparent relief. |
| 9 | The seam does not reverse the apparent relief | Can we compare the turn-five example with what happens when we rotate the light? I want to be able to repeat both on the next build. | On the earlier fixture, repeat the turn-five check. Compare landmarks, shading and map orientation. Then use the newer fixture to rotate the light and confirm that the seam does not reverse the apparent relief. |
| 10 | Both the earlier workflow and the turn-eight case pass | Give the painter a seam proof under a moving light. | Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — lighting follows the ridge on both sides, its handedness is accounted for, and the seam does not reverse the apparent relief. |

### 16.8 Surface painting

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Let me add color and roughness directly onto the sculpt. | Paint a colored stroke across a marked patch. Its color sticks to the surface while rotating. |
| 2 | Its color sticks to the surface while rotating | Paint across a UV seam. | Inspect both islands. The visible stroke stays continuous. |
| 2 | If paint slides with the camera | Show the stored surface coordinates. | Orbit and reselect the original painted point. |
| 3 | The visible stroke stays continuous | Keep roughness separate from color. | Change one channel. The other map is numerically unchanged. |
| 4 | The other map is numerically unchanged | Mask a material region. | Brush over its border. Protected texels retain their values. |
| 5 | Protected texels retain their values | Export the material maps. | Reapply them to the same mesh in a clean scene. |
| 6 | The turn-five check passes | Let me paint through a UV seam. | Draw across adjacent surface patches. The line meets across the seam. |
| 7 | The line meets across the seam | Can we sample color on both sides? | Sample color on both sides. Matching stroke centers give matching colors. |
| 7 | If the turn-six result differs | Can we trace what happens when we draw across adjacent surface patches? I expected this result — the line meets across the seam. | Repeat the turn-six test from its starting state. Confirm that the line meets across the seam. |
| 8 | Matching stroke centers give matching colors | I’d also like to undo just that stroke. | Undo just that stroke. Earlier paint survives on both islands. |
| 9 | Earlier paint survives on both islands | Can we keep a regression case for what happens when we undo just that stroke? I’d like it exercised alongside the opening example. | On the earlier fixture, repeat the turn-one check. Paint a colored stroke across a marked patch. Its color sticks to the surface while rotating. Then use the newer fixture to undo just that stroke and confirm that earlier paint survives on both islands. |
| 10 | Both the earlier workflow and the turn-eight case pass | Save a seam-crossing stroke with sample points on both islands. | Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — the line meets across the seam, matching stroke centers give matching colors, and earlier paint survives on both islands. |

### 16.9 Pose tools

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help me try a new pose without losing this sculpture’s proportions. | Bend a marked limb. The intended joint moves and the torso stays fixed. |
| 2 | The intended joint moves and the torso stays fixed | Taper influence near the joint. | Inspect a ring of vertices. The bend has no abrupt seam. |
| 2 | If unrelated parts deform | Display the influence region. | Compare two nearby but disconnected surfaces. |
| 3 | The bend has no abrupt seam | Pin a second landmark. | Drag the limb. The pin remains in place. |
| 4 | The pin remains in place | Compare two pose variants. | Toggle variants. The neutral sculpt stays recoverable. |
| 5 | The neutral sculpt stays recoverable | Restore the chosen pose later. | Compare joint angles and selected landmark distances. |
| 6 | The turn-five check passes | Can I pose only the hand? | Anchor the forearm before bending a wrist. Anchored vertices stay fixed. |
| 7 | Anchored vertices stay fixed | Now I’d like to soften the wrist falloff. | Soften the wrist falloff. The transition spans more vertices. |
| 7 | If the turn-six result differs | Can we trace what happens when we anchor the forearm before bending a wrist? I expected this result — anchored vertices stay fixed. | Capture the failing case, then repeat it once after the change. Confirm that anchored vertices stay fixed. |
| 8 | The transition spans more vertices | Now help me return the joint to rest. | Return the joint to rest. The unposed silhouette matches its reference. |
| 9 | The unposed silhouette matches its reference | Can we keep the turn-three example working when we return the joint to rest? Give me a repeatable check for both. | On the earlier fixture, repeat the turn-three check. Drag the limb. The pin remains in place. Then use the newer fixture to return the joint to rest and confirm that the unposed silhouette matches its reference. |
| 10 | Both the earlier workflow and the turn-eight case pass | Give the rigger a rest-pose overlay after the wrist test. | Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — anchored vertices stay fixed, the transition spans more vertices, and the unposed silhouette matches its reference. |

### 16.10 Scan cleanup

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help me turn a rough scan into a usable sculpt base. | Open a scan with a small hole and detached speck. Both can be located separately. |
| 2 | Both can be located separately | Remove just the confirmed debris. | Count components. The intentional part remains. |
| 2 | If a real component is flagged as debris | Show connected components by size. | Compare a loose speck and an intentional small part. |
| 3 | The intentional part remains | Fill one selected hole. | Inspect the boundary. A neighboring opening stays open. |
| 4 | A neighboring opening stays open | Smooth scan noise while retaining a sharp ridge. | Compare cross-sections. The ridge location is stable. |
| 5 | The ridge location is stable | Produce a cleanup report. | Compare component count, open edges and size before and after. |
| 6 | The turn-five check passes | Let me distinguish holes from scan noise. | Import a ring with one isolated speck. The speck is identifiable separately. |
| 7 | The speck is identifiable separately | What happens if we remove only small disconnected components? | Remove only small disconnected components. The ring opening remains. |
| 7 | If the turn-six result differs | Can we trace what happens when we import a ring with one isolated speck? I expected this result — the speck is identifiable separately. | Keep the original input and rerun the smallest failing step after the repair. Confirm that the speck is identifiable separately. |
| 8 | The ring opening remains | Can we smooth the ring edge? | Smooth the ring edge. Its opening stays connected through the mesh. |
| 9 | Its opening stays connected through the mesh | Let’s keep a regression for the turn-four change alongside this case. It should catch a change where we smooth the ring edge and lose the expected result. | On the earlier fixture, repeat the turn-four check. Compare cross-sections. The ridge location is stable. Then use the newer fixture to smooth the ring edge and confirm that its opening stays connected through the mesh. |
| 10 | Both the earlier workflow and the turn-eight case pass | Show which disconnected components disappeared from the cleaned scan. | Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — the speck is identifiable separately, the ring opening remains, and its opening stays connected through the mesh. |

## 17. Garment pattern CAD

A pattern maker drafts, grades, and tiles sewing patterns for different sizes.

**Engineering depth.** Curve offsets, sewn-edge matching, grading rules, and physical print scale make edits interdependent.

**Milestones** — [Draft a block](#171-draft-a-block) · [Darts and allowances](#172-darts-and-allowances) · [Grade and true](#173-grade-and-true) · [Fabric layout](#174-fabric-layout) · [Tile a pattern](#175-tile-a-pattern) · [Measurement sets](#176-measurement-sets) · [Sleeves and armholes](#177-sleeves-and-armholes) · [Pleats and folds](#178-pleats-and-folds) · [Plaid matching](#179-plaid-matching) · [Pattern revision handoff](#1710-pattern-revision-handoff)

### 17.1 Draft a block

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Let me draft a bodice from measurements and inspect the sewn edges. | Draft a simple measured outline. Change one width and check edge lengths, mirrored pieces, and a fixed reference point. |
| 2 | If the opening check passes | Move the shoulder point without changing the center line. | Measure the center length and shoulder angle. |
| 2 | If the two sewn edges disagree | Measure between the same pair of seam notches on both pieces. | Compare stitch-line lengths with the chosen ease value. |
| 3 | Fixed reference dimensions hold | Distinguish stitch lines from cut edges. | Measure both on a straight seam with known allowance. |
| 4 | Sewn and cut edges are distinguishable | Let me label matching notches. | Compare notch order on the two sewn edges. |
| 5 | The matching notches line up | Recover the original measurements after an edit. | Undo and compare the drafted outline. |
| 6 | The turn-five check passes | Can I draft with a half-body measurement? | Draw a quarter-chest width from a full measurement. The piece width equals one quarter plus its chosen ease. |
| 7 | The piece width equals one quarter plus its chosen ease | What happens if we change only ease? | Change only ease. The recorded body measurement stays fixed. |
| 7 | If the turn-six result differs | Can we trace what happens when we draw a quarter-chest width from a full measurement? I expected this result — the piece width equals one quarter plus its chosen ease. | Keep the original input and rerun the smallest failing step after the repair. Confirm that the piece width equals one quarter plus its chosen ease. |
| 8 | The recorded body measurement stays fixed | Can we switch to inches? | Switch to inches. The physical width matches the metric draft. |
| 9 | The physical width matches the metric draft | Let’s keep a regression for the turn-four change alongside this case. It should catch a change where we switch to inches and lose the expected result. | On the earlier fixture, repeat the turn-four check. Compare notch order on the two sewn edges. Then use the newer fixture to switch to inches and confirm that the physical width matches the metric draft. |
| 10 | Both the earlier workflow and the turn-eight case pass | Give me a block measurement sheet separating body width from ease. | Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — the piece width equals one quarter plus its chosen ease, the recorded body measurement stays fixed, and the physical width matches the metric draft. |

### 17.2 Darts and allowances

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help me turn the fitted shape into pieces someone can cut. | Open and close one dart and inspect the sewn edge. Compare closed seam shape and dart intake against the marked original. |
| 2 | If the opening check passes | Rotate the dart to a different seam. | Compare intake and closed outline. |
| 2 | If closing the dart changes its intake | Trace the rotated dart legs on the closed outline. | Measure both legs and the sewn outline before and after rotating. |
| 3 | The rotated dart closes cleanly | Widen the allowance along only one edge. | Measure offsets on that edge and its neighbors. |
| 4 | Different edges have different allowances | Make tight concave corners cuttable. | Zoom in and inspect offset intersections. |
| 5 | Concave offsets form printable corners | Print a scaled sample of the dart. | Measure leg lengths and match the intended notch pair. |
| 6 | The turn-five check passes | Let me move a dart without changing intake. | Pivot a side dart toward the shoulder. Its total intake is preserved. |
| 7 | Its total intake is preserved | Help me close the relocated dart. | Close the relocated dart. Its legs meet. |
| 7 | If the turn-six result differs | Can we trace what happens when we pivot a side dart toward the shoulder? I expected this result — its total intake is preserved. | Record the discrepancy and retry the same steps after the fix. Confirm that its total intake is preserved. |
| 8 | Its legs meet | Next I want to add seam allowance afterward. | Add seam allowance afterward. Allowance tracks the revised stitching line. |
| 9 | Allowance tracks the revised stitching line | Can we compare the turn-five example with what happens when we add seam allowance afterward? I want to be able to repeat both on the next build. | On the earlier fixture, repeat the turn-five check. Measure leg lengths and match the intended notch pair. Then use the newer fixture to add seam allowance afterward and confirm that allowance tracks the revised stitching line. |
| 10 | Both the earlier workflow and the turn-eight case pass | Make a stitching-line overlay for the original and rotated dart. | Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — its total intake is preserved, its legs meet, and allowance tracks the revised stitching line. |

### 17.3 Grade and true

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Add another size and help me find seams that will no longer match. | Set a known grading rule and intentionally mismatch a side seam. Compare sewn lengths with any specified ease and check notch placement. |
| 2 | If the opening check passes | Grade only the chosen size. | Check the base outline stays fixed. |
| 2 | If grading shifts the base size | Keep the measurement rule separate from its result on each size. | Grade one size and overlay the original base outline. |
| 3 | Base and graded sizes stay distinct | Show excess length between consecutive notches. | Compare each interval on the paired seams. |
| 4 | The mismatched seam interval is located | Keep intended ease when I true a seam. | Measure the requested difference after correction. |
| 5 | Intended ease is preserved | Undo the grading change across related pieces. | Compare outlines and seam-length report. |
| 6 | The turn-five check passes | Can I check a graded seam between notches? | Walk two seams from matching notches. Segment lengths are visible. |
| 7 | Segment lengths are visible | Can we change ease in one size? | Change ease in one size. Only its segment discrepancy changes. |
| 7 | If the turn-six result differs | Can we trace what happens when we walk two seams from matching notches? I expected this result — segment lengths are visible. | Repeat the turn-six test from its starting state. Confirm that segment lengths are visible. |
| 8 | Only its segment discrepancy changes | I’d also like to reverse the walking direction. | Reverse the walking direction. The absolute discrepancy stays equal. |
| 9 | The absolute discrepancy stays equal | Can we keep a regression case for what happens when we reverse the walking direction? I’d like it exercised alongside the opening example. | On the earlier fixture, repeat the turn-one check. Set a known grading rule and intentionally mismatch a side seam. Compare sewn lengths with any specified ease and check notch placement. Then use the newer fixture to reverse the walking direction and confirm that the absolute discrepancy stays equal. |
| 10 | Both the earlier workflow and the turn-eight case pass | Give me notch-to-notch seam lengths for the affected sizes. | Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — segment lengths are visible, only its segment discrepancy changes, and the absolute discrepancy stays equal. |

### 17.4 Fabric layout

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | I want to estimate fabric before I commit to cutting. | Arrange two labeled pieces on a roll of known width. Measure the occupied width and inspect any piece that protrudes beyond the roll. |
| 2 | If the opening check passes | Keep the grainline parallel to the selvage. | Rotate a piece and inspect its permitted angles. |
| 2 | If pieces appear to fit only on screen | Check the layout in physical roll units. | Compare true roll width and the widest crosswise span including allowances. |
| 3 | Grain constraints are visible | Let me work with a folded piece. | Place its fold edge and check projected fabric width. |
| 4 | The folded piece fits its usable width | Flag an overlap hidden by matching outlines. | Stack two pieces and inspect the conflict region. |
| 5 | Overlaps can be detected | Save two arrangements for comparison. | Compare used length and verify both contain all required pieces. |
| 6 | The turn-five check passes | Let me cut directional fabric. | Mark a one-way nap. All placed arrows point the same direction. |
| 7 | All placed arrows point the same direction | Now I’d like to allow a mirrored pair. | Allow a mirrored pair. Its nap still faces the chosen end. |
| 7 | If the turn-six result differs | Can we trace what happens when we mark a one-way nap? I expected this result — all placed arrows point the same direction. | Capture the failing case, then repeat it once after the change. Confirm that all placed arrows point the same direction. |
| 8 | Its nap still faces the chosen end | Now help me shorten the fabric length. | Shorten the fabric length. Overflowing pieces are identified. |
| 9 | Overflowing pieces are identified | Can we keep the turn-three example working when we shorten the fabric length? Give me a repeatable check for both. | On the earlier fixture, repeat the turn-three check. Place its fold edge and check projected fabric width. Then use the newer fixture to shorten the fabric length and confirm that overflowing pieces are identified. |
| 10 | Both the earlier workflow and the turn-eight case pass | Print a cutting layout with the nap arrows visible on every piece. | Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — all placed arrows point the same direction, its nap still faces the chosen end, and overflowing pieces are identified. |

### 17.5 Tile a pattern

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | I need to tape this together from ordinary paper at the right scale. | Reconstruct a two-page seam on a printed or measured PDF proof. Verify the scale square, registration marks, and curve continuity. |
| 2 | If the opening check passes | Choose a page size without changing pattern scale. | Compare the scale square on A4 and Letter proofs. |
| 2 | If the taped pages do not line up | Show where page scaling or overlap entered the tiled output. | Measure the scale square and align a curve crossing two sheets. |
| 3 | Pattern scale holds on two paper sizes | Show which neighboring pages meet. | Reassemble a four-page corner from registration marks. |
| 4 | Adjacent sheets register | Keep size labels legible where outlines overlap. | Inspect a nested-size junction at print scale. |
| 5 | Size labels remain readable at print scale | Reprint only one damaged sheet. | Compare its marks and geometry against the original sheet. |
| 6 | The turn-five check passes | Can I tile a piece crossing four pages? | Place a notch at a four-page junction. The assembled outline has one notch. |
| 7 | The assembled outline has one notch | What happens if we change overlap width? | Change overlap width. Neighboring registration marks still pair. |
| 7 | If the turn-six result differs | Can we trace what happens when we place a notch at a four-page junction? I expected this result — the assembled outline has one notch. | Keep the original input and rerun the smallest failing step after the repair. Confirm that the assembled outline has one notch. |
| 8 | Neighboring registration marks still pair | Can we print at actual size? | Print at actual size. The calibration square measures its stated length. |
| 9 | The calibration square measures its stated length | Let’s keep a regression for the turn-four change alongside this case. It should catch a change where we print at actual size and lose the expected result. | On the earlier fixture, repeat the turn-four check. Inspect a nested-size junction at print scale. Then use the newer fixture to print at actual size and confirm that the calibration square measures its stated length. |
| 10 | Both the earlier workflow and the turn-eight case pass | Give me a four-tile assembly proof around that notch. | Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — the assembled outline has one notch, neighboring registration marks still pair, and the calibration square measures its stated length. |

### 17.6 Measurement sets

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | I want to fit the same pattern to several people. | Apply two labeled measurement sets. Each drafted outline reflects its own measurements. |
| 2 | Each drafted outline reflects its own measurements | Record units per import. | Import inch and centimeter equivalents. Resulting lengths agree. |
| 2 | If one profile changes another | Show which values are shared. | Edit one waist measurement and reopen both profiles. |
| 3 | Resulting lengths agree | Flag a missing required measurement. | Remove one value. The dependent pieces are identified. |
| 4 | The dependent pieces are identified | Keep a deliberate ease override. | Update body dimensions. The override remains visible. |
| 5 | The override remains visible | Compare the fitted sets. | Export a table of body, ease and finished dimensions. |
| 6 | The turn-five check passes | Can two clients share a block? | Create two measurement profiles. Their derived widths are distinct. |
| 7 | Their derived widths are distinct | Help me change one waist value. | Change one waist value. The other client’s piece is unchanged. |
| 7 | If the turn-six result differs | Can we trace what happens when we create two measurement profiles? I expected this result — their derived widths are distinct. | Record the discrepancy and retry the same steps after the fix. Confirm that their derived widths are distinct. |
| 8 | The other client’s piece is unchanged | Next I want to return to the first profile. | Return to the first profile. Its revised width returns. |
| 9 | Its revised width returns | Can we compare the turn-five example with what happens when we return to the first profile? I want to be able to repeat both on the next build. | On the earlier fixture, repeat the turn-five check. Export a table of body, ease and finished dimensions. Then use the newer fixture to return to the first profile and confirm that its revised width returns. |
| 10 | Both the earlier workflow and the turn-eight case pass | Make a size comparison that uses each client’s own measurements. | Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — their derived widths are distinct, the other client’s piece is unchanged, and its revised width returns. |

### 17.7 Sleeves and armholes

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help me fit a sleeve into an armhole without guessing where to ease it. | Pair a sleeve cap with an armhole. Measured lengths and ease difference are visible. |
| 2 | Measured lengths and ease difference are visible | Divide ease between notches. | Measure each interval. Segment allowances add to the total. |
| 2 | If the cap is measured along the cut edge | Highlight the sewing paths. | Compare both seam lines with offsets hidden. |
| 3 | Segment allowances add to the total | Adjust cap height. | Recalculate. Cuff length stays fixed. |
| 4 | Cuff length stays fixed | Distinguish front and back. | Mirror the piece. Notch identity remains clear. |
| 5 | Notch identity remains clear | Print a matched proof. | Walk the printed seam between marked notches. |
| 6 | The turn-five check passes | Let me distribute sleeve ease between cap notches. | Compare the front and back cap segments. Their lengths are reported separately. |
| 7 | Their lengths are reported separately | Can we move a cap notch? | Move a cap notch. The ease split changes. |
| 7 | If the turn-six result differs | Can we trace what happens when we compare the front and back cap segments? I expected this result — their lengths are reported separately. | Repeat the turn-six test from its starting state. Confirm that their lengths are reported separately. |
| 8 | The ease split changes | I’d also like to walk the whole cap. | Walk the whole cap. Segment totals equal the full cap length. |
| 9 | Segment totals equal the full cap length | Can we keep a regression case for what happens when we walk the whole cap? I’d like it exercised alongside the opening example. | On the earlier fixture, repeat the turn-one check. Pair a sleeve cap with an armhole. Measured lengths and ease difference are visible. Then use the newer fixture to walk the whole cap and confirm that segment totals equal the full cap length. |
| 10 | Both the earlier workflow and the turn-eight case pass | Label the front and back sleeve ease on one fitting sheet. | Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — their lengths are reported separately, the ease split changes, and segment totals equal the full cap length. |

### 17.8 Pleats and folds

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help me design a pleat and see the finished width before cutting. | Fold one marked pleat. Its modeled intake matches the reduction in width. |
| 2 | Its modeled intake matches the reduction in width | Repeat the pleat across a panel. | Count repetitions. Finished width matches the sum of intakes. |
| 2 | If the fold opens the wrong way | Show mountain and valley directions. | Check the visible face on a paper mock-up. |
| 3 | Finished width matches the sum of intakes | Try an inverted pleat. | Compare edge positions. The center stays marked. |
| 4 | The center stays marked | Add an allowance after folding. | Reopen the pattern. Fold lines and cut lines remain distinct. |
| 5 | Fold lines and cut lines remain distinct | Export cutting and pressing marks. | Compare the two outputs against the unfolded piece. |
| 6 | The turn-five check passes | Can I print folded and unfolded pleats? | Mark a box pleat. Its two fold lines are distinct. |
| 7 | Its two fold lines are distinct | Now I’d like to close the pleat in preview. | Close the pleat in preview. Finished width reduces by its intake. |
| 7 | If the turn-six result differs | Can we trace what happens when we mark a box pleat? I expected this result — its two fold lines are distinct. | Capture the failing case, then repeat it once after the change. Confirm that its two fold lines are distinct. |
| 8 | Finished width reduces by its intake | Now help me reopen the preview. | Reopen the preview. The cutting width returns. |
| 9 | The cutting width returns | Can we keep the turn-three example working when we reopen the preview? Give me a repeatable check for both. | On the earlier fixture, repeat the turn-three check. Compare edge positions. The center stays marked. Then use the newer fixture to reopen the preview and confirm that the cutting width returns. |
| 10 | Both the earlier workflow and the turn-eight case pass | Give me the cut width and finished width on the pleat proof. | Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — its two fold lines are distinct, finished width reduces by its intake, and the cutting width returns. |

### 17.9 Plaid matching

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | I want checks to meet across a seam when I lay pieces on patterned fabric. | Lay two pieces against a striped repeat. Marked seam points meet the same stripe. |
| 2 | Marked seam points meet the same stripe | Set unequal horizontal and vertical repeats. | Inspect the layout. Each axis uses its own interval. |
| 2 | If marks match at cut edges only | Align using the sewn seam. | Compare stripe phase at paired stitch notches. |
| 3 | Each axis uses its own interval | Lock one visible seam match. | Nudge the second piece. The conflict is detectable. |
| 4 | The conflict is detectable | Compare fabric usage with matches enabled. | Inspect two layouts. Length and unresolved matches are reported. |
| 5 | Length and unresolved matches are reported | Make a cutter’s placement sheet. | Measure repeat offsets on both pieces. |
| 6 | The turn-five check passes | Let me match a stripe across a seam. | Place corresponding notches on one stripe. The sewn seam preview aligns. |
| 7 | The sewn seam preview aligns | What happens if we shift one piece by one full repeat? | Shift one piece by one full repeat. Alignment returns. |
| 7 | If the turn-six result differs | Can we trace what happens when we place corresponding notches on one stripe? I expected this result — the sewn seam preview aligns. | Keep the original input and rerun the smallest failing step after the repair. Confirm that the sewn seam preview aligns. |
| 8 | Alignment returns | Can we shift by half a repeat? | Shift by half a repeat. The preview shows the mismatch. |
| 9 | The preview shows the mismatch | Let’s keep a regression for the turn-four change alongside this case. It should catch a change where we shift by half a repeat and lose the expected result. | On the earlier fixture, repeat the turn-four check. Inspect two layouts. Length and unresolved matches are reported. Then use the newer fixture to shift by half a repeat and confirm that the preview shows the mismatch. |
| 10 | Both the earlier workflow and the turn-eight case pass | Show the intended meeting stripe on both sides of the seam. | Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — the sewn seam preview aligns, alignment returns, and the preview shows the mismatch. |

### 17.10 Pattern revision handoff

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help a sample maker tell exactly what changed after a fitting. | Compare two revisions differing at one side seam. The altered outline is visible. |
| 2 | The altered outline is visible | Explain which measurements changed. | Alter ease only. Body measurements remain distinct. |
| 2 | If the whole pattern looks shifted | Align revisions by a fixed construction point. | Compare a translated but otherwise identical piece. |
| 3 | Body measurements remain distinct | Carry feedback on a notch forward. | Move that notch. The note follows its identity. |
| 4 | The note follows its identity | Mark a superseded piece. | Assemble a revision packet. The replacement is unambiguous. |
| 5 | The replacement is unambiguous | Verify the packet in a fresh workspace. | Compare size, revision, seam lengths and included piece IDs. |
| 6 | The turn-five check passes | Give me a revision for one size only. | Revise the cuff for size M. Other cuffs stay unchanged. |
| 7 | Other cuffs stay unchanged | Help me compare the old and new stitching lines. | Compare the old and new stitching lines. Only the M cuff differs. |
| 7 | If the turn-six result differs | Can we trace what happens when we revise the cuff for size M? I expected this result — other cuffs stay unchanged. | Record the discrepancy and retry the same steps after the fix. Confirm that other cuffs stay unchanged. |
| 8 | Only the M cuff differs | Next I want to print the revised piece. | Print the revised piece. Its revision and size appear together. |
| 9 | Its revision and size appear together | Can we compare the turn-five example with what happens when we print the revised piece? I want to be able to repeat both on the next build. | On the earlier fixture, repeat the turn-five check. Compare size, revision, seam lengths and included piece IDs. Then use the newer fixture to print the revised piece and confirm that its revision and size appear together. |
| 10 | Both the earlier workflow and the turn-eight case pass | Give the cutter a replacement sheet for the revised size-M cuff. | Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — other cuffs stay unchanged, only the M cuff differs, and its revision and size appear together. |

## 18. Linkage design simulator

A mechanism designer explores how planar linkages move, lock, and trace paths.

**Engineering depth.** Closed-chain constraints, multiple assembly configurations, singularities, and continuous motion resist simple animation.

**Milestones** — [Assemble a linkage](#181-assemble-a-linkage) · [Assembly configurations](#182-assembly-configurations) · [Drive and trace](#183-drive-and-trace) · [Motion measurements](#184-motion-measurements) · [Explore near lockup](#185-explore-near-lockup) · [Cam and follower](#186-cam-and-follower) · [Gear trains](#187-gear-trains) · [Workspace envelopes](#188-workspace-envelopes) · [Force transmission](#189-force-transmission) · [Dimension fitting](#1810-dimension-fitting)

### 18.1 Assemble a linkage

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Let me pin a four-bar together and drag it around. | Measure link lengths throughout a drag. Attempt an impossible configuration and inspect the last valid state. |
| 2 | If the opening check passes | Show which pivots are fixed. | Drag fixed and free pivots and measure their movement. |
| 2 | If a bar stretches during dragging | Identify which closure constraint has the largest error. | Drag through a short arc and measure every link between pivots. |
| 3 | The fixed pivots stay fixed | Let me enter an exact bar length. | Verify all constraints after the change. |
| 4 | The driven length stays exact | Explain why this assembly cannot close. | Try an impossible length set and inspect the highlighted loop. |
| 5 | The impossible configuration is explained | Undo the impossible edit. | Compare the restored pose and link lengths. |
| 6 | The turn-five check passes | Can one link pivot around a fixed point? | Lock a pivot and rotate a bar. Distance to the pivot stays constant. |
| 7 | Distance to the pivot stays constant | Help me move the ground point. | Move the ground point. The rotation center follows. |
| 7 | If the turn-six result differs | Can we trace what happens when we lock a pivot and rotate a bar? I expected this result — distance to the pivot stays constant. | Record the discrepancy and retry the same steps after the fix. Confirm that distance to the pivot stays constant. |
| 8 | The rotation center follows | Next I want to duplicate the bar as an independent link. | Duplicate the bar as an independent link. Its pose can change independently. |
| 9 | Its pose can change independently | Can we compare the turn-five example with what happens when we duplicate the bar as an independent link? I want to be able to repeat both on the next build. | On the earlier fixture, repeat the turn-five check. Compare the restored pose and link lengths. Then use the newer fixture to duplicate the bar as an independent link and confirm that its pose can change independently. |
| 10 | Both the earlier workflow and the turn-eight case pass | Give me a plot showing the bar’s distance from its fixed pivot. | Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — distance to the pivot stays constant, the rotation center follows, and its pose can change independently. |

### 18.2 Assembly configurations

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help me compare the two ways this linkage can fold together. | Use the same four lengths to assemble a crossed and an open configuration. Measure all four bars in both configurations and check which side the elbow occupies. |
| 2 | If the opening check passes | Let me switch between the crossed and open configurations deliberately. | Compare pivot locations and unchanged lengths. |
| 2 | If switching arrangements changes a length | Reuse the same link dimensions when choosing the other assembly. | Compare four lengths and the signed elbow orientation. |
| 3 | Both branches use the intended dimensions | Keep the selected branch during a small drag. | Move the crank through neighboring angles and inspect continuity. |
| 4 | A small drag preserves the branch | Let me mark a reference pose. | Return to it after switching configurations. |
| 5 | The reference pose can be recovered | Save both arrangements separately. | Reopen and compare their signed orientations. |
| 6 | The turn-five check passes | Can I choose the crossed assembly branch? | Solve a four-bar in both branches. The coupler lies on opposite sides. |
| 7 | The coupler lies on opposite sides | Can we move a pivot slightly? | Move a pivot slightly. Each branch stays identifiable. |
| 7 | If the turn-six result differs | Can we trace what happens when we solve a four-bar in both branches? I expected this result — the coupler lies on opposite sides. | Repeat the turn-six test from its starting state. Confirm that the coupler lies on opposite sides. |
| 8 | Each branch stays identifiable | I’d also like to reopen the crossed pose. | Reopen the crossed pose. It returns on the same side. |
| 9 | It returns on the same side | Can we keep a regression case for what happens when we reopen the crossed pose? I’d like it exercised alongside the opening example. | On the earlier fixture, repeat the turn-one check. Use the same four lengths to assemble a crossed and an open configuration. Measure all four bars in both configurations and check which side the elbow occupies. Then use the newer fixture to reopen the crossed pose and confirm that it returns on the same side. |
| 10 | Both the earlier workflow and the turn-eight case pass | Save both assembly branches at an identical input angle. | Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — the coupler lies on opposite sides, each branch stays identifiable, and it returns on the same side. |

### 18.3 Drive and trace

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Turn the input crank and show where a point on the coupler goes. | Run one revolution on a crank-rocker fixture. Compare start/end positions, fixed pivots, and traversal continuity. |
| 2 | If the opening check passes | Mark one coupler point away from its center. | Check its path relative to both endpoints. |
| 2 | If the trace fails to close | Compare the initial and final crank angle and assembly configuration. | Measure coupler displacement after exactly one revolution. |
| 3 | An offset point stays on its coupler | Play at different speeds without changing the curve. | Compare traces by crank angle. |
| 4 | Playback speed leaves the curve unchanged | Let me inspect the curve at a specific input angle. | Compare the plotted and measured point positions. |
| 5 | A point can be read at a chosen angle | Export one full revolution. | Check closure, angular ordering and unit labels. |
| 6 | The turn-five check passes | Let me trace a point off the centerline. | Offset a marker on a rotating link. Its trace follows that marker. |
| 7 | Its trace follows that marker | Now I’d like to reverse the drive. | Reverse the drive. Trace order reverses. |
| 7 | If the turn-six result differs | Can we trace what happens when we offset a marker on a rotating link? I expected this result — its trace follows that marker. | Capture the failing case, then repeat it once after the change. Confirm that its trace follows that marker. |
| 8 | Trace order reverses | Now help me stop after half a turn. | Stop after half a turn. The plotted trace covers only the traveled arc. |
| 9 | The plotted trace covers only the traveled arc | Can we keep the turn-three example working when we stop after half a turn? Give me a repeatable check for both. | On the earlier fixture, repeat the turn-three check. Compare traces by crank angle. Then use the newer fixture to stop after half a turn and confirm that the plotted trace covers only the traveled arc. |
| 10 | Both the earlier workflow and the turn-eight case pass | Give me the offset-point trace with travel direction marked. | Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — its trace follows that marker, trace order reverses, and the plotted trace covers only the traveled arc. |

### 18.4 Motion measurements

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | I want to know where the output arm slows down or changes direction. | Plot output angle over a full crank revolution. Compare successive positions around a reversal with the displayed direction change. |
| 2 | If the opening check passes | Read the angle between two chosen links. | Compare the result at an easy right-angle pose. |
| 2 | If angles jump at a full rotation | Show continuous motion without introducing a false velocity spike. | Pass through the angle wrap and compare neighboring samples. |
| 3 | The angle agrees at a known pose | Smooth the velocity estimate without hiding reversals. | Compare zero crossings at two sample resolutions. |
| 4 | A reversal survives velocity smoothing | Display angular units consistently. | Switch degrees and radians at the same pose. |
| 5 | The units are clear | Share measurements for three marked poses. | Check exported angle and velocity labels and pose IDs. |
| 6 | The turn-five check passes | Can I measure signed angular speed? | Rotate one turn per second. Magnitude reads one revolution per second. |
| 7 | Magnitude reads one revolution per second | What happens if we reverse direction? | Reverse direction. The sign reverses. |
| 7 | If the turn-six result differs | Can we trace what happens when we rotate one turn per second? I expected this result — magnitude reads one revolution per second. | Keep the original input and rerun the smallest failing step after the repair. Confirm that magnitude reads one revolution per second. |
| 8 | The sign reverses | Can we change displayed units to degrees per second? | Change displayed units to degrees per second. Magnitude reads 360. |
| 9 | Magnitude reads 360 | Let’s keep a regression for the turn-four change alongside this case. It should catch a change where we change displayed units to degrees per second and lose the expected result. | On the earlier fixture, repeat the turn-four check. Switch degrees and radians at the same pose. Then use the newer fixture to change displayed units to degrees per second and confirm that magnitude reads 360. |
| 10 | Both the earlier workflow and the turn-eight case pass | Put the signed angular speed in both units on one measurement sheet. | Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — magnitude reads one revolution per second, the sign reverses, and magnitude reads 360. |

### 18.5 Explore near lockup

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | I want to know why a small dimension edit makes the motion jump. | Approach a known toggle configuration from both sides. Inspect the warning and assembly configuration, then undo the edit and replay. |
| 2 | If the opening check passes | Warn before a continuous drag crosses a toggle. | Approach it from both sides and inspect warning onset. |
| 2 | If the mechanism flips near the toggle | Let me see the last continuous pose before the branch changes. | Approach from both sides with smaller angular increments. |
| 3 | The approaching toggle is visible | Keep the branch choice visible while exploring. | Trace signed elbow orientation near the limit. |
| 4 | The branch orientation can be followed | Let me compare two neighboring dimensions. | Inspect reachable angle ranges for both variants. |
| 5 | The two dimension variants can be distinguished | Replay the edited linkage after undo. | Compare continuity and link-length errors with the original run. |
| 6 | The turn-five check passes | Let me approach lockup from both directions. | Drive slowly toward a toggle. The warning appears near alignment. |
| 7 | The warning appears near alignment | Help me reverse just before alignment. | Reverse just before alignment. The branch remains continuous. |
| 7 | If the turn-six result differs | Can we trace what happens when we drive slowly toward a toggle? I expected this result — the warning appears near alignment. | Record the discrepancy and retry the same steps after the fix. Confirm that the warning appears near alignment. |
| 8 | The branch remains continuous | Next I want to reduce the step size. | Reduce the step size. The estimated lock angle converges. |
| 9 | The estimated lock angle converges | Can we compare the turn-five example with what happens when we reduce the step size? I want to be able to repeat both on the next build. | On the earlier fixture, repeat the turn-five check. Compare continuity and link-length errors with the original run. Then use the newer fixture to reduce the step size and confirm that the estimated lock angle converges. |
| 10 | Both the earlier workflow and the turn-eight case pass | Mark the closest stable poses on both approaches to lockup. | Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — the warning appears near alignment, the branch remains continuous, and the estimated lock angle converges. |

### 18.6 Cam and follower

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help me design a cam that raises a follower through a given motion. | Turn a circular centered cam. Follower height stays constant. |
| 2 | Follower height stays constant | Offset the rotating disk. | Measure follower travel. Displacement becomes periodic. |
| 2 | If a concentric cam oscillates | Trace the contact point and axis. | Compare radius at four quarter turns. |
| 3 | Displacement becomes periodic | Define a dwell interval. | Inspect the height curve. It stays flat over the chosen angles. |
| 4 | It stays flat over the chosen angles | Flag loss of contact. | Create a steep profile. The questionable interval is marked. |
| 5 | The questionable interval is marked | Export the motion table. | Compare angles, displacements and cycle closure. |
| 6 | The turn-five check passes | Can a follower lose contact? | Run a prescribed cam with a return spring. Clearance is reported relative to the cam. |
| 7 | Clearance is reported relative to the cam | Can we reduce spring force at speed? | Reduce spring force at speed. Any loss of contact is identified. |
| 7 | If the turn-six result differs | Can we trace what happens when we run a prescribed cam with a return spring? I expected this result — clearance is reported relative to the cam. | Repeat the turn-six test from its starting state. Confirm that clearance is reported relative to the cam. |
| 8 | Any loss of contact is identified | I’d also like to run at low speed again. | Run at low speed again. The contact trace returns to its reference. |
| 9 | The contact trace returns to its reference | Can we keep a regression case for what happens when we run at low speed again? I’d like it exercised alongside the opening example. | On the earlier fixture, repeat the turn-one check. Turn a circular centered cam. Follower height stays constant. Then use the newer fixture to run at low speed again and confirm that the contact trace returns to its reference. |
| 10 | Both the earlier workflow and the turn-eight case pass | Show me the first cam angle where the follower loses contact. | Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — clearance is reported relative to the cam, any loss of contact is identified, and the contact trace returns to its reference. |

### 18.7 Gear trains

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Let me explore how a train of gears changes speed and direction. | Mesh external gears of 20 and 40 teeth. The driven gear turns half as fast in reverse. |
| 2 | The driven gear turns half as fast in reverse | Add an idler. | Compare final motion. Ratio magnitude stays fixed while direction reverses. |
| 2 | If the ratio is inverted | Trace driver and driven tooth counts. | Mark one revolution on the smaller gear. |
| 3 | Ratio magnitude stays fixed while direction reverses | Put two gears on one shaft. | Rotate either. Their angular increments agree. |
| 4 | Their angular increments agree | Detect an impossible closed train. | Introduce inconsistent ratios. The responsible loop is shown. |
| 5 | The responsible loop is shown | Save the train and replay. | Compare shaft angles after a whole number of input revolutions. |
| 6 | The turn-five check passes | Can an idler preserve the end ratio? | Drive two external gears. Their directions oppose. |
| 7 | Their directions oppose | Now I’d like to insert an idler. | Insert an idler. End gears now rotate in the same direction. |
| 7 | If the turn-six result differs | Can we trace what happens when we drive two external gears? I expected this result — their directions oppose. | Capture the failing case, then repeat it once after the change. Confirm that their directions oppose. |
| 8 | End gears now rotate in the same direction | Now help me change only the idler tooth count. | Change only the idler tooth count. The magnitude of the end ratio stays fixed. |
| 9 | The magnitude of the end ratio stays fixed | Can we keep the turn-three example working when we change only the idler tooth count? Give me a repeatable check for both. | On the earlier fixture, repeat the turn-three check. Rotate either. Their angular increments agree. Then use the newer fixture to change only the idler tooth count and confirm that the magnitude of the end ratio stays fixed. |
| 10 | Both the earlier workflow and the turn-eight case pass | Give me an annotated end-ratio calculation with the idler present. | Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — their directions oppose, end gears now rotate in the same direction, and the magnitude of the end ratio stays fixed. |

### 18.8 Workspace envelopes

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help me find everywhere this mechanism can reach. | Sweep a marked tip through its allowed travel. Reachable points stay inside computed bounds. |
| 2 | Reachable points stay inside computed bounds | Add an obstacle. | Sweep around it. Configurations in contact are distinguished. |
| 2 | If valid positions are missing | Show the sampling intervals. | Compare a coarse sweep with a finer check. |
| 3 | Configurations in contact are distinguished | Compare two linkage lengths. | Overlay envelopes. Regions gained and lost are visible. |
| 4 | Regions gained and lost are visible | Inspect a point near the boundary. | Query attainable poses. Returned tips fall within tolerance. |
| 5 | Returned tips fall within tolerance | Export the envelope with settings. | Reopen and compare units, bounds and sampling resolution. |
| 6 | The turn-five check passes | Let me exclude a forbidden sector. | Trace endpoint reach with a joint limit. Points outside that sector disappear. |
| 7 | Points outside that sector disappear | What happens if we widen the limit? | Widen the limit. Newly reachable points appear. |
| 7 | If the turn-six result differs | Can we trace what happens when we trace endpoint reach with a joint limit? I expected this result — points outside that sector disappear. | Keep the original input and rerun the smallest failing step after the repair. Confirm that points outside that sector disappear. |
| 8 | Newly reachable points appear | Can we restore the old limit? | Restore the old limit. The original envelope returns. |
| 9 | The original envelope returns | Let’s keep a regression for the turn-four change alongside this case. It should catch a change where we restore the old limit and lose the expected result. | On the earlier fixture, repeat the turn-four check. Query attainable poses. Returned tips fall within tolerance. Then use the newer fixture to restore the old limit and confirm that the original envelope returns. |
| 10 | Both the earlier workflow and the turn-eight case pass | Overlay the endpoint envelopes before and after widening the limit. | Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — points outside that sector disappear, newly reachable points appear, and the original envelope returns. |

### 18.9 Force transmission

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help me understand where a quiet, slow linkage has poor mechanical advantage. | Apply a known static lever load. Predicted input/output force ratio matches lever arms. |
| 2 | Predicted input/output force ratio matches lever arms | Vary input angle. | Plot required effort. Its extreme aligns with the unfavorable geometry. |
| 2 | If effort grows on the wrong side | Show moment arms about the pivot. | Reverse the load direction and inspect signs. |
| 3 | Its extreme aligns with the unfavorable geometry | Add a spring load. | Compare two extensions. Force follows the stated spring model. |
| 4 | Force follows the stated spring model | Flag an undefined value at exact lockup. | Evaluate nearby poses. The singular case is identified. |
| 5 | The singular case is identified | Export a quasistatic comparison. | Check assumptions, units and selected poses. |
| 6 | The turn-five check passes | Help me check static leverage. | Apply a known load to a horizontal arm. Moment equals force times perpendicular distance. |
| 7 | Moment equals force times perpendicular distance | Help me move the load halfway inward. | Move the load halfway inward. Moment halves. |
| 7 | If the turn-six result differs | Can we trace what happens when we apply a known load to a horizontal arm? I expected this result — moment equals force times perpendicular distance. | Record the discrepancy and retry the same steps after the fix. Confirm that moment equals force times perpendicular distance. |
| 8 | Moment halves | Next I want to align force with the arm. | Align force with the arm. Its moment about the pivot vanishes. |
| 9 | Its moment about the pivot vanishes | Can we compare the turn-five example with what happens when we align force with the arm? I want to be able to repeat both on the next build. | On the earlier fixture, repeat the turn-five check. Check assumptions, units and selected poses. Then use the newer fixture to align force with the arm and confirm that its moment about the pivot vanishes. |
| 10 | Both the earlier workflow and the turn-eight case pass | Show the force line, pivot and moment arm on the same pose. | Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — moment equals force times perpendicular distance, moment halves, and its moment about the pivot vanishes. |

### 18.10 Dimension fitting

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | I want a linkage tip to pass close to a handful of design points. | Fit dimensions to a known curve sample. Fitting reduces error from a perturbed starting set. |
| 2 | Fitting reduces error from a perturbed starting set | Weight one critical point. | Increase its weight. Its residual contribution changes visibly. |
| 2 | If the fit improves by changing scale | Show target units and fixed pivots. | Refit with reference distances locked. |
| 3 | Its residual contribution changes visibly | Put limits on link lengths. | Request an infeasible point. Bounds are respected. |
| 4 | Bounds are respected | Compare two candidate mechanisms. | Overlay residuals. Branch changes remain apparent. |
| 5 | Branch changes remain apparent | Reopen the chosen solution. | Recompute target distances from its saved dimensions. |
| 6 | The turn-five check passes | Can I fit lengths against noisy targets? | Fit a link to three measured positions. Residuals are reported per target. |
| 7 | Residuals are reported per target | Can we perturb one target? | Perturb one target. The largest residual is identifiable. |
| 7 | If the turn-six result differs | Can we trace what happens when we fit a link to three measured positions? I expected this result — residuals are reported per target. | Repeat the turn-six test from its starting state. Confirm that residuals are reported per target. |
| 8 | The largest residual is identifiable | I’d also like to hold one link length fixed. | Hold one link length fixed. The fit preserves its exact value. |
| 9 | The fit preserves its exact value | Can we keep a regression case for what happens when we hold one link length fixed? I’d like it exercised alongside the opening example. | On the earlier fixture, repeat the turn-one check. Fit dimensions to a known curve sample. Fitting reduces error from a perturbed starting set. Then use the newer fixture to hold one link length fixed and confirm that the fit preserves its exact value. |
| 10 | Both the earlier workflow and the turn-eight case pass | Give me per-target residuals alongside the locked link dimension. | Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — residuals are reported per target, the largest residual is identifiable, and the fit preserves its exact value. |

## 19. Offline GIS and map composer

A cartographer combines local datasets into maps with defensible distances and print layouts.

**Engineering depth.** Coordinate transforms, dateline crossings, spatial indexing, generalization, and labels introduce subtle errors.

**Milestones** — [Layer alignment](#191-layer-alignment) · [Editing survey features](#192-editing-survey-features) · [Spatial queries](#193-spatial-queries) · [Labels and styling](#194-labels-and-styling) · [Print composition](#195-print-composition) · [Raster terrain analysis](#196-raster-terrain-analysis) · [Network routing](#197-network-routing) · [Field data reconciliation](#198-field-data-reconciliation) · [Tile package generation](#199-tile-package-generation) · [Temporal mapping](#1910-temporal-mapping)

### 19.1 Layer alignment

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | These two surveys use different coordinate systems. Help me put them on one map. | Load two representations of the same three landmarks. Check coincidence against a stated tolerance and inspect units. |
| 2 | If the opening check passes | Show the units of the coordinates under my cursor. | Compare a known landmark in geographic and projected coordinates. |
| 2 | If landmarks separate after import | Show which projection and axis order each layer uses. | Compare the transformed coordinates of three known landmarks. |
| 3 | Landmark coordinates agree in their declared systems | Let me assign a missing source projection explicitly. | Remove metadata and compare alignment before and after assignment. |
| 4 | A missing projection can be assigned | Handle a layer crossing the dateline. | Inspect nearby points on each side at world and local zoom. |
| 5 | Cross-dateline points remain neighbors | Save the layer stack and reopen offline. | Compare extent, projection and landmark coincidence. |
| 6 | The turn-five check passes | Can I align a shifted survey overlay? | Compare two shared monuments. Their offsets are measurable. |
| 7 | Their offsets are measurable | Can we apply translation from one monument? | Apply translation from one monument. The other becomes an independent check. |
| 7 | If the turn-six result differs | Can we trace what happens when we compare two shared monuments? I expected this result — their offsets are measurable. | Repeat the turn-six test from its starting state. Confirm that their offsets are measurable. |
| 8 | The other becomes an independent check | I’d also like to switch coordinate display units. | Switch coordinate display units. The same map points coincide. |
| 9 | The same map points coincide | Can we keep a regression case for what happens when we switch coordinate display units? I’d like it exercised alongside the opening example. | On the earlier fixture, repeat the turn-one check. Load two representations of the same three landmarks. Check coincidence against a stated tolerance and inspect units. Then use the newer fixture to switch coordinate display units and confirm that the same map points coincide. |
| 10 | Both the earlier workflow and the turn-eight case pass | Give the field team an alignment proof using the unused monument. | Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — their offsets are measurable, the other becomes an independent check, and the same map points coincide. |

### 19.2 Editing survey features

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | I want to correct the survey geometry without losing its attributes. | Move a vertex on one named parcel and inspect its boundary. Verify the changed parcel’s ID and attributes, and check the neighbor’s boundary. |
| 2 | If the opening check passes | Snap a new corner to a neighboring feature. | Measure the gap between the two coordinates. |
| 2 | If moving a corner disconnects its neighbor | Show the snapped and stored coordinates separately. | Reopen and measure the shared boundary gap. |
| 3 | The shared corner snaps precisely | Keep polygon holes intact when I edit. | Move the outer ring and inspect the inner ring. |
| 4 | The feature’s hole remains intact | Catch a self-crossing boundary. | Drag a vertex across the opposite edge and inspect the validation. |
| 5 | A self-intersection can be identified | Undo a geometry edit after updating an attribute. | Verify both operations follow the recorded edit order. |
| 6 | The turn-five check passes | Let me share a boundary between parcels. | Move a shared corner. Both parcels meet at the moved vertex. |
| 7 | Both parcels meet at the moved vertex | Now I’d like to undo the move. | Undo the move. Both original outlines return. |
| 7 | If the turn-six result differs | Can we trace what happens when we move a shared corner? I expected this result — both parcels meet at the moved vertex. | Capture the failing case, then repeat it once after the change. Confirm that both parcels meet at the moved vertex. |
| 8 | Both original outlines return | Now help me snap a new point near the corner. | Snap a new point near the corner. The vertex count reveals whether it merged. |
| 9 | The vertex count reveals whether it merged | Can we keep the turn-three example working when we snap a new point near the corner? Give me a repeatable check for both. | On the earlier fixture, repeat the turn-three check. Move the outer ring and inspect the inner ring. Then use the newer fixture to snap a new point near the corner and confirm that the vertex count reveals whether it merged. |
| 10 | Both the earlier workflow and the turn-eight case pass | Give me a parcel overlay highlighting the shared moved vertex. | Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — both parcels meet at the moved vertex, both original outlines return, and the vertex count reveals whether it merged. |

### 19.3 Spatial queries

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Let me count sites inside a district and inspect the boundary cases. | Include a point in a polygon hole and one on an edge. Check the counts against the displayed boundary convention. |
| 2 | If the opening check passes | Let me inspect the sites included in a count. | Match each returned ID to its location. |
| 2 | If the boundary point is counted twice | Make the edge-inclusion rule visible for this query. | Evaluate interior, exterior, hole and boundary points individually. |
| 3 | Returned IDs match the map | Make boundary inclusion an explicit choice. | Compare counts for edge, interior and exterior points. |
| 4 | Boundary membership is explicit | Re-run the query after moving a site. | Compare an indexed lookup with a direct scan. |
| 5 | An edited feature updates the query | Export the selected features with their source IDs. | Reopen and count unique IDs and preserved geometry. |
| 6 | The turn-five check passes | Can I ask which parcels just touch a buffer? | Place one parcel on its boundary. The query identifies the chosen predicate. |
| 7 | The query identifies the chosen predicate | What happens if we move it slightly inside? | Move it slightly inside. Its intersection has positive area. |
| 7 | If the turn-six result differs | Can we trace what happens when we place one parcel on its boundary? I expected this result — the query identifies the chosen predicate. | Keep the original input and rerun the smallest failing step after the repair. Confirm that the query identifies the chosen predicate. |
| 8 | Its intersection has positive area | Can we negate the predicate? | Negate the predicate. Inside and outside result sets reconcile. |
| 9 | Inside and outside result sets reconcile | Let’s keep a regression for the turn-four change alongside this case. It should catch a change where we negate the predicate and lose the expected result. | On the earlier fixture, repeat the turn-four check. Compare an indexed lookup with a direct scan. Then use the newer fixture to negate the predicate and confirm that inside and outside result sets reconcile. |
| 10 | Both the earlier workflow and the turn-eight case pass | Show me which parcels only touch and which actually overlap. | Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — the query identifies the chosen predicate, its intersection has positive area, and inside and outside result sets reconcile. |

### 19.4 Labels and styling

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help me make this map readable at two very different scales. | Style roads and sites and compare a dense and sparse area. Compare a road and a point with their legends at both scales. |
| 2 | If the opening check passes | Prioritize town labels over minor landmarks. | Inspect a deliberate label collision. |
| 2 | If the legend disagrees with the map | Show which rule generated this sample symbol. | Compare the symbol on the map and legend at the same scale. |
| 3 | Priority labels win the intended collision | Change line widths as I zoom. | Compare apparent widths and their legend symbols. |
| 4 | Line widths work at both scales | Keep missing attribute values recognizable. | Add an unclassified feature and inspect its symbol. |
| 5 | Unknown classes remain recognizable | Save a style for the next survey. | Apply it to a second dataset and inspect known and missing classes. |
| 6 | The turn-five check passes | Let me label two nearby towns at different scales. | Zoom until names collide. The priority rule chooses a visible name. |
| 7 | The priority rule chooses a visible name | Help me swap their priorities. | Swap their priorities. The preferred name changes. |
| 7 | If the turn-six result differs | Can we trace what happens when we zoom until names collide? I expected this result — the priority rule chooses a visible name. | Record the discrepancy and retry the same steps after the fix. Confirm that the priority rule chooses a visible name. |
| 8 | The preferred name changes | Next I want to print at the same scale. | Print at the same scale. Accepted labels match the layout preview. |
| 9 | Accepted labels match the layout preview | Can we compare the turn-five example with what happens when we print at the same scale? I want to be able to repeat both on the next build. | On the earlier fixture, repeat the turn-five check. Apply it to a second dataset and inspect known and missing classes. Then use the newer fixture to print at the same scale and confirm that accepted labels match the layout preview. |
| 10 | Both the earlier workflow and the turn-eight case pass | Give me a conflict proof with both labeling priorities. | Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — the priority rule chooses a visible name, the preferred name changes, and accepted labels match the layout preview. |

### 19.5 Print composition

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Give me a map sheet I can hand to a field team offline. | Export at two scales and inspect a known reference distance, legend, label collisions, and clipping at the page edge. |
| 2 | If the opening check passes | Place a scale bar where it remains true. | Compare its distance against a reference at the map location. |
| 2 | If the printed scale is wrong | Check ground scale at the map location and intended paper size. | Measure one known span on the exported proof. |
| 3 | The scale bar checks out | Fit a second inset without changing the main extent. | Compare landmark positions in both frames. |
| 4 | The inset leaves the main map fixed | Help me catch clipped labels before printing. | Inspect labels crossing each page margin. |
| 5 | Edge labels fit the sheet | Export a second page size with the same ground scale. | Measure a reference span in both proofs. |
| 6 | The turn-five check passes | Can I use two map frames at distinct scales? | Place an inset beside a main map. Each has its own scale bar. |
| 7 | Each has its own scale bar | Can we pan the inset? | Pan the inset. The main frame stays fixed. |
| 7 | If the turn-six result differs | Can we trace what happens when we place an inset beside a main map? I expected this result — each has its own scale bar. | Repeat the turn-six test from its starting state. Confirm that each has its own scale bar. |
| 8 | The main frame stays fixed | I’d also like to export the layout. | Export the layout. Both bars measure correctly against known distances. |
| 9 | Both bars measure correctly against known distances | Can we keep a regression case for what happens when we export the layout? I’d like it exercised alongside the opening example. | On the earlier fixture, repeat the turn-one check. Export at two scales and inspect a known reference distance, legend, label collisions, and clipping at the page edge. Then use the newer fixture to export the layout and confirm that both bars measure correctly against known distances. |
| 10 | Both the earlier workflow and the turn-eight case pass | Export a sheet where both scale bars can be measured. | Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — each has its own scale bar, the main frame stays fixed, and both bars measure correctly against known distances. |

### 19.6 Raster terrain analysis

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help me read terrain from a local elevation grid. | Load an inclined plane. The computed slope is spatially uniform away from edges. |
| 2 | The computed slope is spatially uniform away from edges | Show aspect as well as slope. | Rotate the ramp. Downhill direction rotates correspondingly. |
| 2 | If slopes vary with display zoom | Compute from physical grid spacing. | Compare two zoom levels over the same cells. |
| 3 | Downhill direction rotates correspondingly | Keep missing elevations unknown. | Punch a hole. The void is distinguished from sea level. |
| 4 | The void is distinguished from sea level | Derive contours at fixed intervals. | Intersect the plane. Contour spacing is uniform. |
| 5 | Contour spacing is uniform | Export the analysis grid. | Compare georeferencing, units and sampled values. |
| 6 | The turn-five check passes | Can I distinguish a pit from missing terrain? | Compute a slope grid with a no-data cell. The missing location stays marked. |
| 7 | The missing location stays marked | Now I’d like to fill a real depression. | Fill a real depression. Its drainage behavior changes. |
| 7 | If the turn-six result differs | Can we trace what happens when we compute a slope grid with a no-data cell? I expected this result — the missing location stays marked. | Capture the failing case, then repeat it once after the change. Confirm that the missing location stays marked. |
| 8 | Its drainage behavior changes | Now help me rerun without filling. | Rerun without filling. The original depression returns. |
| 9 | The original depression returns | Can we keep the turn-three example working when we rerun without filling? Give me a repeatable check for both. | On the earlier fixture, repeat the turn-three check. Punch a hole. The void is distinguished from sea level. Then use the newer fixture to rerun without filling and confirm that the original depression returns. |
| 10 | Both the earlier workflow and the turn-eight case pass | Mark the pit and the missing cell separately on the terrain result. | Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — the missing location stays marked, its drainage behavior changes, and the original depression returns. |

### 19.7 Network routing

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help me plan a path along a surveyed trail network. | Build a diamond with known edge lengths. The lower-cost route is selected. |
| 2 | The lower-cost route is selected | Respect one-way sections. | Reverse the request. The return route follows valid directions. |
| 2 | If the route jumps between nearby paths | Show actual connected nodes. | Cross two unsplit edges and test reachability. |
| 3 | The return route follows valid directions | Close a trail temporarily. | Recalculate. The closed edge is excluded. |
| 4 | The closed edge is excluded | Price steep climbs differently. | Raise uphill cost. The alternative route becomes competitive. |
| 5 | The alternative route becomes competitive | Save the route sheet. | Sum segment distances and compare with the route total. |
| 6 | The turn-five check passes | Can I route with a closed bridge? | Close the shortest crossing. The route uses another open crossing. |
| 7 | The route uses another open crossing | What happens if we close that crossing too? | Close that crossing too. Disconnected endpoints are reported. |
| 7 | If the turn-six result differs | Can we trace what happens when we close the shortest crossing? I expected this result — the route uses another open crossing. | Keep the original input and rerun the smallest failing step after the repair. Confirm that the route uses another open crossing. |
| 8 | Disconnected endpoints are reported | Can we reopen the first bridge? | Reopen the first bridge. The original path becomes available. |
| 9 | The original path becomes available | Let’s keep a regression for the turn-four change alongside this case. It should catch a change where we reopen the first bridge and lose the expected result. | On the earlier fixture, repeat the turn-four check. Raise uphill cost. The alternative route becomes competitive. Then use the newer fixture to reopen the first bridge and confirm that the original path becomes available. |
| 10 | Both the earlier workflow and the turn-eight case pass | Give me a route report naming the blocked crossings. | Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — the route uses another open crossing, disconnected endpoints are reported, and the original path becomes available. |

### 19.8 Field data reconciliation

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help me bring two offline survey edits back to the master map. | Edit different features in two copies. Both changes appear on merge. |
| 2 | Both changes appear on merge | Resolve a conflicting vertex move. | Compare both geometries. The selected one is explicit. |
| 2 | If a feature gets duplicated | Show the source feature IDs. | Merge a geometry move against a name edit. |
| 3 | The selected one is explicit | Keep survey accuracy per observation. | Combine two readings. Neither provenance record disappears. |
| 4 | Neither provenance record disappears | Accept only reviewed edits. | Reject a change. The master remains as before for that feature. |
| 5 | The master remains as before for that feature | Reimport the same field package. | Confirm idempotence and audit the decision log. |
| 6 | The turn-five check passes | Let me review one field edit without accepting others. | Import geometry and label changes. Both appear in review. |
| 7 | Both appear in review | Help me accept only the label. | Accept only the label. Geometry stays at the base coordinates. |
| 7 | If the turn-six result differs | Can we trace what happens when we import geometry and label changes? I expected this result — both appear in review. | Record the discrepancy and retry the same steps after the fix. Confirm that both appear in review. |
| 8 | Geometry stays at the base coordinates | Next I want to resolve the geometry later. | Resolve the geometry later. The label decision survives. |
| 9 | The label decision survives | Can we compare the turn-five example with what happens when we resolve the geometry later? I want to be able to repeat both on the next build. | On the earlier fixture, repeat the turn-five check. Confirm idempotence and audit the decision log. Then use the newer fixture to resolve the geometry later and confirm that the label decision survives. |
| 10 | Both the earlier workflow and the turn-eight case pass | Prepare a reconciliation list showing which label edit I accepted. | Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — both appear in review, geometry stays at the base coordinates, and the label decision survives. |

### 19.9 Tile package generation

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | I need a navigable offline map for an area with poor connectivity. | Package a small extent at two zooms. Both levels display without network access. |
| 2 | Both levels display without network access | Control label density by zoom. | Inspect a town at both levels. The chosen classes change as specified. |
| 2 | If a border tile is blank | Show its extent and row convention. | Compare adjacent tiles across the seam. |
| 3 | The chosen classes change as specified | Limit the package footprint. | Apply a boundary polygon. Unnecessary tiles are identifiable. |
| 4 | Unnecessary tiles are identifiable | Update a changed road. | Compare tile hashes. Affected tiles refresh. |
| 5 | Affected tiles refresh | Open the bundle on a clean device. | Verify metadata, bounds and cross-tile navigation. |
| 6 | The turn-five check passes | Can I check the edges of an offline tile pack? | Package an area crossing a tile boundary. Both sides render offline. |
| 7 | Both sides render offline | Can we remove one boundary tile in a test copy? | Remove one boundary tile in a test copy. Its missing coordinate is identified. |
| 7 | If the turn-six result differs | Can we trace what happens when we package an area crossing a tile boundary? I expected this result — both sides render offline. | Repeat the turn-six test from its starting state. Confirm that both sides render offline. |
| 8 | Its missing coordinate is identified | I’d also like to regenerate only that tile. | Regenerate only that tile. The boundary becomes continuous. |
| 9 | The boundary becomes continuous | Can we keep a regression case for what happens when we regenerate only that tile? I’d like it exercised alongside the opening example. | On the earlier fixture, repeat the turn-one check. Package a small extent at two zooms. Both levels display without network access. Then use the newer fixture to regenerate only that tile and confirm that the boundary becomes continuous. |
| 10 | Both the earlier workflow and the turn-eight case pass | Give me a boundary tile checklist for the offline package. | Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — both sides render offline, its missing coordinate is identified, and the boundary becomes continuous. |

### 19.10 Temporal mapping

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help me see how a district changed over time. | Load three dated boundaries. Moving the time cursor selects the intended version. |
| 2 | Moving the time cursor selects the intended version | Animate observations with irregular dates. | Step between events. Order follows absolute time. |
| 2 | If two revisions show at the handover | Show interval endpoint rules. | Test exactly before, at and after the transition. |
| 3 | Order follows absolute time | Compare two dates side by side. | Lock extent. A landmark occupies matching screen positions. |
| 4 | A landmark occupies matching screen positions | Include undated records deliberately. | Toggle their visibility. Dated counts stay stable. |
| 5 | Dated counts stay stable | Export a time series of map sheets. | Compare labels, dates and extents on the first and final sheets. |
| 6 | The turn-five check passes | Let me compare events just before midnight. | Filter a local day. Only events inside its bounds appear. |
| 7 | Only events inside its bounds appear | Now I’d like to switch display zone. | Switch display zone. Timestamps change without moving the underlying instants. |
| 7 | If the turn-six result differs | Can we trace what happens when we filter a local day? I expected this result — only events inside its bounds appear. | Capture the failing case, then repeat it once after the change. Confirm that only events inside its bounds appear. |
| 8 | Timestamps change without moving the underlying instants | Now help me scrub across the cutoff. | Scrub across the cutoff. Boundary events enter on the intended side. |
| 9 | Boundary events enter on the intended side | Can we keep the turn-three example working when we scrub across the cutoff? Give me a repeatable check for both. | On the earlier fixture, repeat the turn-three check. Lock extent. A landmark occupies matching screen positions. Then use the newer fixture to scrub across the cutoff and confirm that boundary events enter on the intended side. |
| 10 | Both the earlier workflow and the turn-eight case pass | Print the two local-day result lists with their cutoff instants. | Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — only events inside its bounds appear, timestamps change without moving the underlying instants, and boundary events enter on the intended side. |

## 20. Building information modeler

An architect maintains a small building model whose plans, sections, and schedules update together.

**Engineering depth.** Parametric joins, level-relative objects, section geometry, and stable quantities must survive remodeling.

**Milestones** — [Walls and openings](#201-walls-and-openings) · [Rooms and quantities](#202-rooms-and-quantities) · [Levels and sections](#203-levels-and-sections) · [Revisions and design options](#204-revisions-and-design-options) · [Schedules and exchange](#205-schedules-and-exchange) · [Stairs and ramps](#206-stairs-and-ramps) · [Structural grids](#207-structural-grids) · [Linked models and clashes](#208-linked-models-and-clashes) · [Construction phases](#209-construction-phases) · [Model issue exchange](#2010-model-issue-exchange)

### 20.1 Walls and openings

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Let me lay out two rooms and cut a shared doorway. | Move the door along the wall. Check both room views and confirm the cut is present in a section through the new position. |
| 2 | If the opening check passes | Join two walls at a corner. | Inspect the section for a gap or overlap. |
| 2 | If a door moves but the old opening remains | Follow the hosted cut when I slide the door. | Section through its old and new centers and inspect wall geometry. |
| 3 | The wall join closes correctly | Slide a hosted window along a wall. | Check the opening moves with the instance. |
| 4 | A hosted opening follows its wall | Change wall thickness on one side. | Compare room dimensions and the fixed reference face. |
| 5 | The wall reference face stays put | Undo a doorway deletion. | Verify the door and wall cut both return. |
| 6 | The turn-five check passes | Can I shift a window inside a wall? | Slide a window along its host. The opening follows it. |
| 7 | The opening follows it | Now I’d like to shorten the wall past the window. | Shorten the wall past the window. The invalid placement is identified. |
| 7 | If the turn-six result differs | Can we trace what happens when we slide a window along its host? I expected this result — the opening follows it. | Capture the failing case, then repeat it once after the change. Confirm that the opening follows it. |
| 8 | The invalid placement is identified | Now help me restore the wall length. | Restore the wall length. The opening attaches at its intended offset. |
| 9 | The opening attaches at its intended offset | Can we keep the turn-three example working when we restore the wall length? Give me a repeatable check for both. | On the earlier fixture, repeat the turn-three check. Check the opening moves with the instance. Then use the newer fixture to restore the wall length and confirm that the opening attaches at its intended offset. |
| 10 | Both the earlier workflow and the turn-eight case pass | Give me a wall elevation with the restored opening offset marked. | Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — the opening follows it, the invalid placement is identified, and the opening attaches at its intended offset. |

### 20.2 Rooms and quantities

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | I want to know how much usable space the plan contains. | Enclose a rectangular room of known internal dimensions and check its area. Compare reported square units with inside length times inside width. |
| 2 | If the opening check passes | Split the room with a partition. | Compare the two inner areas with measured geometry. |
| 2 | If one closed room reports no area | Show me the first open segment in its boundary. | Close one deliberate gap and compare area with the rectangle dimensions. |
| 3 | Both resulting areas agree with their geometry | Help me find a tiny opening that prevents a room closing. | Introduce one gap and locate its boundary. |
| 4 | Small enclosure gaps are identifiable | Keep the room name when a wall moves. | Resize and check ID, label and recalculated area. |
| 5 | The room retains its identity | Export a room schedule. | Match each ID and area to the plan. |
| 6 | The turn-five check passes | Can I split a room temporarily? | Add a full partition. One room becomes two bounded areas. |
| 7 | One room becomes two bounded areas | What happens if we open a gap in the partition? | Open a gap in the partition. The boundary condition is visible. |
| 7 | If the turn-six result differs | Can we trace what happens when we add a full partition? I expected this result — one room becomes two bounded areas. | Keep the original input and rerun the smallest failing step after the repair. Confirm that one room becomes two bounded areas. |
| 8 | The boundary condition is visible | Can we close the gap again? | Close the gap again. The two areas sum to the expected floor area. |
| 9 | The two areas sum to the expected floor area | Let’s keep a regression for the turn-four change alongside this case. It should catch a change where we close the gap again and lose the expected result. | On the earlier fixture, repeat the turn-four check. Resize and check ID, label and recalculated area. Then use the newer fixture to close the gap again and confirm that the two areas sum to the expected floor area. |
| 10 | Both the earlier workflow and the turn-eight case pass | Make a room-area schedule before and after the partition closes. | Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — one room becomes two bounded areas, the boundary condition is visible, and the two areas sum to the expected floor area. |

### 20.3 Levels and sections

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | I want to raise the second floor and see what follows it. | Attach one opening to a level and another to an absolute height. Raise the level and inspect both in plan and section. |
| 2 | If the opening check passes | Tie a wall top to the level above. | Raise the level and measure wall height. |
| 2 | If raising a level moves a fixed-height opening | Show whether that opening follows a level or an absolute elevation. | Compare a relative and absolute fixture after the same level edit. |
| 3 | The wall follows its upper level | Let me offset one opening from its level. | Change the level and inspect its relative and absolute heights. |
| 4 | The opening offset behaves correctly | Move a section line past a window. | Compare the cut and projected geometry. |
| 5 | The section changes at the right location | Reopen at the same section position. | Verify section plane, visible levels and hosted openings. |
| 6 | The turn-five check passes | Let a section follow a shifted level. | Cut through a known floor elevation. The section labels its height. |
| 7 | The section labels its height | Help me raise only that level. | Raise only that level. Attached geometry follows it. |
| 7 | If the turn-six result differs | Can we trace what happens when we cut through a known floor elevation? I expected this result — the section labels its height. | Record the discrepancy and retry the same steps after the fix. Confirm that the section labels its height. |
| 8 | Attached geometry follows it | Next I want to move the section cut sideways. | Move the section cut sideways. The level label retains its elevation. |
| 9 | The level label retains its elevation | Can we compare the turn-five example with what happens when we move the section cut sideways? I want to be able to repeat both on the next build. | On the earlier fixture, repeat the turn-five check. Verify section plane, visible levels and hosted openings. Then use the newer fixture to move the section cut sideways and confirm that the level label retains its elevation. |
| 10 | Both the earlier workflow and the turn-eight case pass | Give me a section proof marking the moved floor elevation. | Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — the section labels its height, attached geometry follows it, and the level label retains its elevation. |

### 20.4 Revisions and design options

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | I want to compare two layouts before committing to either. | Branch a floor layout and move one wall in the alternate. Switch between options and verify only the alternate contains the moved wall. |
| 2 | If the opening check passes | Distinguish added and removed openings. | Make one substitution and inspect the comparison. |
| 2 | If an alternate changes the base layout | Show which objects are shared and which are option-specific. | Move an alternate-only wall and compare both plan outlines. |
| 3 | Each option shows the intended changes | Keep shared type definitions deliberate. | Change a door type and check both options’ resulting instances. |
| 4 | Shared type changes are understood | Let me promote just the alternate layout. | Verify active rooms, walls and schedules agree. |
| 5 | The preferred layout has been chosen | Save a revision snapshot for discussion. | Reopen it after another edit and compare the prior option. |
| 6 | The turn-five check passes | Can two options share a base wall? | Place a door in one option. The alternative remains door-free. |
| 7 | The alternative remains door-free | Can we change shared wall height? | Change shared wall height. Both options update their shared geometry. |
| 7 | If the turn-six result differs | Can we trace what happens when we place a door in one option? I expected this result — the alternative remains door-free. | Repeat the turn-six test from its starting state. Confirm that the alternative remains door-free. |
| 8 | Both options update their shared geometry | I’d also like to switch options in the schedule. | Switch options in the schedule. Only active-option doors are counted. |
| 9 | Only active-option doors are counted | Can we keep a regression case for what happens when we switch options in the schedule? I’d like it exercised alongside the opening example. | On the earlier fixture, repeat the turn-one check. Branch a floor layout and move one wall in the alternate. Switch between options and verify only the alternate contains the moved wall. Then use the newer fixture to switch options in the schedule and confirm that only active-option doors are counted. |
| 10 | Both the earlier workflow and the turn-eight case pass | Prepare one drawing per option showing the shared wall and door choice. | Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — the alternative remains door-free, both options update their shared geometry, and only active-option doors are counted. |

### 20.5 Schedules and exchange

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | I need drawings and a door list that tell the same story. | Duplicate a type, rename an instance, and export plans and schedules. Match counts, IDs, dimensions, and unit conversions. |
| 2 | If the opening check passes | List each physical door exactly once. | Count mirrored or copied instances by ID. |
| 2 | If the schedule double-counts a door | Trace the two rows back to their physical instances. | Compare IDs and counts against a marked plan. |
| 3 | Each physical door appears once | Change units for the handoff. | Compare a known opening across metric and imperial exports. |
| 4 | Unit conversion is correct | Flag a scheduled item missing from its plan view. | Hide one instance and inspect the discrepancy explanation. |
| 5 | Plan and schedule discrepancies can be inspected | Deliver a revised sheet and schedule together. | Match revision IDs, door counts and opening dimensions. |
| 6 | The turn-five check passes | Let me reconcile room areas with a schedule. | Schedule two known rooms. Totals equal their measured sum. |
| 7 | Totals equal their measured sum | Now I’d like to exclude one floor. | Exclude one floor. Its rooms leave the total. |
| 7 | If the turn-six result differs | Can we trace what happens when we schedule two known rooms? I expected this result — totals equal their measured sum. | Capture the failing case, then repeat it once after the change. Confirm that totals equal their measured sum. |
| 8 | Its rooms leave the total | Now help me reimport exported rows. | Reimport exported rows. Room IDs still match the scheduled rooms. |
| 9 | Room IDs still match the scheduled rooms | Can we keep the turn-three example working when we reimport exported rows? Give me a repeatable check for both. | On the earlier fixture, repeat the turn-three check. Compare a known opening across metric and imperial exports. Then use the newer fixture to reimport exported rows and confirm that room IDs still match the scheduled rooms. |
| 10 | Both the earlier workflow and the turn-eight case pass | Give me a schedule that can be reconciled to the two room IDs. | Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — totals equal their measured sum, its rooms leave the total, and room IDs still match the scheduled rooms. |

### 20.6 Stairs and ramps

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help me connect two floors with a stair that fits its opening. | Span a known floor height. The sum of risers reaches the landing. |
| 2 | The sum of risers reaches the landing | Try an intermediate landing. | Measure both flights. Their rises add to the level difference. |
| 2 | If the final riser is different unexpectedly | Show rounding across the full flight. | Compare every riser and total rise. |
| 3 | Their rises add to the level difference | Move the upper floor. | Rebuild the stair. The top remains attached. |
| 4 | The top remains attached | Inspect head clearance in section. | Lower an obstacle. The reduced clearance is visible. |
| 5 | The reduced clearance is visible | Print plan and section together. | Match tread count, direction arrow and top elevation. |
| 6 | The turn-five check passes | Can a ramp report its actual slope? | Rise one unit over twelve horizontal units. The ratio reads one in twelve. |
| 7 | The ratio reads one in twelve | What happens if we lengthen the run at fixed rise? | Lengthen the run at fixed rise. Slope decreases. |
| 7 | If the turn-six result differs | Can we trace what happens when we rise one unit over twelve horizontal units? I expected this result — the ratio reads one in twelve. | Keep the original input and rerun the smallest failing step after the repair. Confirm that the ratio reads one in twelve. |
| 8 | Slope decreases | Can we add a level landing? | Add a level landing. Its length is counted separately from sloped run. |
| 9 | Its length is counted separately from sloped run | Let’s keep a regression for the turn-four change alongside this case. It should catch a change where we add a level landing and lose the expected result. | On the earlier fixture, repeat the turn-four check. Lower an obstacle. The reduced clearance is visible. Then use the newer fixture to add a level landing and confirm that its length is counted separately from sloped run. |
| 10 | Both the earlier workflow and the turn-eight case pass | Mark the rise, horizontal run and landing on one ramp section. | Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — the ratio reads one in twelve, slope decreases, and its length is counted separately from sloped run. |

### 20.7 Structural grids

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help me coordinate columns on a shared set of building axes. | Place a column at a grid crossing. Its location follows both axes. |
| 2 | Its location follows both axes | Create a nonuniform bay. | Measure adjacent grid spacings. Only the intended bay changes. |
| 2 | If columns move with only one axis | Show the two grid references. | Shift each axis independently. |
| 3 | Only the intended bay changes | Repeat a column between levels. | Inspect references. Each instance has an identifiable level. |
| 4 | Each instance has an identifiable level | Rename a grid globally. | Compare plan and section tags. They show the same new label. |
| 5 | They show the same new label | Export the grid schedule. | Check axis locations and column IDs against the model. |
| 6 | The turn-five check passes | Let me rename a structural grid. | Rename grid B. Attached references use its new name. |
| 7 | Attached references use its new name | Help me move it perpendicular to itself. | Move it perpendicular to itself. Attached columns follow. |
| 7 | If the turn-six result differs | Can we trace what happens when we rename grid B? I expected this result — attached references use its new name. | Record the discrepancy and retry the same steps after the fix. Confirm that attached references use its new name. |
| 8 | Attached columns follow | Next I want to offset one column from the grid. | Offset one column from the grid. Its stored offset survives a further move. |
| 9 | Its stored offset survives a further move | Can we compare the turn-five example with what happens when we offset one column from the grid? I want to be able to repeat both on the next build. | On the earlier fixture, repeat the turn-five check. Check axis locations and column IDs against the model. Then use the newer fixture to offset one column from the grid and confirm that its stored offset survives a further move. |
| 10 | Both the earlier workflow and the turn-eight case pass | Give me a grid-change report naming the offset column. | Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — attached references use its new name, attached columns follow, and its stored offset survives a further move. |

### 20.8 Linked models and clashes

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help an architect review a services model against the building. | Link a marked duct through a wall. The crossing is located in model space. |
| 2 | The crossing is located in model space | Distinguish touching from penetration. | Offset the duct slightly. Clash status follows tolerance. |
| 2 | If everything clashes after linking | Show the coordination transform. | Align three shared reference points before testing. |
| 3 | Clash status follows tolerance | Group repeated instances of one issue. | Inspect grouped reports. No physical intersection is lost. |
| 4 | No physical intersection is lost | Track an issue after the link is revised. | Move the duct clear. Its old issue becomes resolved. |
| 5 | Its old issue becomes resolved | Send a viewpoint for review. | Reopen it and locate the same geometry and model revisions. |
| 6 | The turn-five check passes | Can I distinguish new clashes from known ones? | Intersect one linked beam with a duct. One clash is recorded. |
| 7 | One clash is recorded | Can we move both linked models together? | Move both linked models together. Their relative clash persists. |
| 7 | If the turn-six result differs | Can we trace what happens when we intersect one linked beam with a duct? I expected this result — one clash is recorded. | Repeat the turn-six test from its starting state. Confirm that one clash is recorded. |
| 8 | Their relative clash persists | I’d also like to shift only the duct clear. | Shift only the duct clear. The recorded clash becomes resolved. |
| 9 | The recorded clash becomes resolved | Can we keep a regression case for what happens when we shift only the duct clear? I’d like it exercised alongside the opening example. | On the earlier fixture, repeat the turn-one check. Link a marked duct through a wall. The crossing is located in model space. Then use the newer fixture to shift only the duct clear and confirm that the recorded clash becomes resolved. |
| 10 | Both the earlier workflow and the turn-eight case pass | Show the clash from one saved viewpoint before and after clearance. | Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — one clash is recorded, their relative clash persists, and the recorded clash becomes resolved. |

### 20.9 Construction phases

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | I want demolition and new work to read clearly on drawings. | Mark one wall existing and one demolished. Their visibility follows the selected phase. |
| 2 | Their visibility follows the selected phase | Add a replacement opening. | Inspect both phases. The new cut begins at its assigned phase. |
| 2 | If demolition removes the wall from all drawings | Preserve its earlier lifecycle state. | Compare before and after phases. |
| 3 | The new cut begins at its assigned phase | Schedule work by phase. | Compare totals. Objects count once under the chosen rule. |
| 4 | Objects count once under the chosen rule | Show temporary construction. | Set start and end phases. It appears only during that interval. |
| 5 | It appears only during that interval | Export phased sheets. | Compare line styles, legend and quantities against the model. |
| 6 | The turn-five check passes | Can a demolition drawing omit future work? | Schedule an existing wall for removal. It appears on the demolition view. |
| 7 | It appears on the demolition view | Now I’d like to add a replacement in the next phase. | Add a replacement in the next phase. It appears only from that phase. |
| 7 | If the turn-six result differs | Can we trace what happens when we schedule an existing wall for removal? I expected this result — it appears on the demolition view. | Capture the failing case, then repeat it once after the change. Confirm that it appears on the demolition view. |
| 8 | It appears only from that phase | Now help me compare quantities across phases. | Compare quantities across phases. The wall counts match their active intervals. |
| 9 | The wall counts match their active intervals | Can we keep the turn-three example working when we compare quantities across phases? Give me a repeatable check for both. | On the earlier fixture, repeat the turn-three check. Compare totals. Objects count once under the chosen rule. Then use the newer fixture to compare quantities across phases and confirm that the wall counts match their active intervals. |
| 10 | Both the earlier workflow and the turn-eight case pass | Give me demolition and replacement views of the same wall. | Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — it appears on the demolition view, it appears only from that phase, and the wall counts match their active intervals. |

### 20.10 Model issue exchange

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help two reviewers discuss changes at the same location in a building. | Attach an issue to a door and camera view. Reopening points to the right door. |
| 2 | Reopening points to the right door | Assign and resolve an issue. | Inspect history. Author and decision are preserved. |
| 2 | If an issue follows the wrong door | Show instance and model revision IDs. | Swap identical-looking instances and revisit both. |
| 3 | Author and decision are preserved | Carry an issue through a model move. | Reopen the viewpoint. Its referenced element is identifiable. |
| 4 | Its referenced element is identifiable | Merge independent review notes. | Import both packets. Neither note overwrites its sibling. |
| 5 | Neither note overwrites its sibling | Deliver a revision register. | Compare issue state, linked objects and referenced drawing revisions. |
| 6 | The turn-five check passes | Let me send an issue tied to a view. | Mark one wall from a section. The issue retains its wall and viewpoint. |
| 7 | The issue retains its wall and viewpoint | What happens if we rename the wall? | Rename the wall. The issue still resolves by identity. |
| 7 | If the turn-six result differs | Can we trace what happens when we mark one wall from a section? I expected this result — the issue retains its wall and viewpoint. | Keep the original input and rerun the smallest failing step after the repair. Confirm that the issue retains its wall and viewpoint. |
| 8 | The issue still resolves by identity | Can we reopen the exchanged issue? | Reopen the exchanged issue. The section frames the same element. |
| 9 | The section frames the same element | Let’s keep a regression for the turn-four change alongside this case. It should catch a change where we reopen the exchanged issue and lose the expected result. | On the earlier fixture, repeat the turn-four check. Import both packets. Neither note overwrites its sibling. Then use the newer fixture to reopen the exchanged issue and confirm that the section frames the same element. |
| 10 | Both the earlier workflow and the turn-eight case pass | Package the wall issue with the section a reviewer needs to reopen. | Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — the issue retains its wall and viewpoint, the issue still resolves by identity, and the section frames the same element. |
