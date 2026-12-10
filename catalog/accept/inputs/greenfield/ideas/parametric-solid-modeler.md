# parametric-solid-modeler — Parametric solid modeler

## Persona

Mechanical designer who tests changes on a small, repeatable example before asking for more.

## Stack

- Language: C++
- Build: cmake -S . -B build && cmake --build build
- Test: ctest --test-dir build --output-on-failure
- Marker: CMakeLists.txt
- Starter: Start with a CMake C++ executable and a CTest smoke test that prints the project name and a local smoke check.

## Product thinking

I work as a mechanical designer and need this tool for my local workflow. A designer edits dimensions and rebuilds a part with its feature history intact. Sketch solving, geometric tolerances, topology changes, and downstream references must survive edits.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Constrained sketch** (add) | Let me draw a bracket profile and change its width by typing a dimension. | Vary the width and inspect which freedoms remain and which dimensions stay fixed. Final exercise: Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — only free dimensions change, horizontal dragging preserves width, and the horizontal degree of freedom returns. | Constrain parallel sides and a hole center. | See S1 | None new |
| 2 | **Profiles and extrusions** (add) | Help me turn this flat outline into a part I can hold. | The section should contain the rectangular exterior and circular void at both ends. Final exercise: Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — the center remains hollow, the profile change is identified, and the through-hole returns. | Extrude a rectangle with an interior circle and examine a section. | See S2 | None new |
| 3 | **Feature history** (add) | Punch two holes through the bracket and let me revise the original sketch. | Add a hole and fillet, change the base dimension, and inspect regenerated faces, hole depth, and any failed references. Final exercise: Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — the dependent fillet is identified, the pocket dependency stays visible, and the fillet resolves against its original edge. | Add a hole and fillet, change the base dimension, and inspect regenerated faces, hole depth, and any failed references. | See S3 | None new |
| 4 | **Repeated components** (add) | I want to try the same bracket in several positions. | Move the second instance and verify the first bracket keeps its world pose. Final exercise: Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — the other centers stay fixed, the suppressed position remains empty, and its center falls on the new pitch. | Place two instances and distinguish shared geometry from placement. | See S4 | None new |
| 5 | **Interchange** (support) | Send this part to another CAD tool at the exact size I designed. | Compare units, hole centers, watertightness, and volume within a stated tolerance. Final exercise: Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — the receiving view measures one inch, the physical volume stays fixed, and its edge measures 25.4 mm on return. | Export a known solid and reimport independently. | See S5 | None new |
| 6 | **Revolve and sweep** (add) | Help me model a turned handle and a bent tube. | Volume matches its annular cross-section times height. Final exercise: Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — the seam closes, the seam mismatch is visible if present, and matching corners meet at the seam. | Revolve a rectangular profile. | See S6 | None new |
| 7 | **Boolean features** (add) | Let me combine reusable solids into a housing. | The calculated volume loses exactly the overlap. Final exercise: Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — the overlap has measurable positive volume, the intersection becomes empty, and solid overlap remains zero. | Subtract a central box. | See S7 | None new |
| 8 | **Assembly mates** (add) | I want a hinge to move while its mounting plate stays fixed. | Their axes coincide. Final exercise: Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — motion stays on its axis, the block stops at the marked distance, and the permitted travel remains relative to the rail. | Mate a shaft to a bore. | See S8 | None new |
| 9 | **Dimensioned drawings** (add) | Help me produce a drawing someone can measure from. | Front and top views share the correct scale. Final exercise: Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — the detail shows its parent label, the detail dimension updates, and the detail reference follows the parent. | Project a known part. | See S9 | None new |
| 10 | **Configuration families** (add) | I want several sizes of the same bracket without forking the design. | Each rebuilds to its specified dimension. Final exercise: Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — the long configuration still has its hole, each hole state remains independent, and the outputs have the intended hole counts. | Create two named width configurations. | See S10 | None new |

## Session plans

### S1 — Constrained sketch (add)

**Turn-1 intent:** Let me draw a bracket profile and change its width by typing a dimension.

**Fixtures:** Constrain parallel sides and a hole center.

**Hidden checks:** Vary the width and inspect which freedoms remain and which dimensions stay fixed. Final exercise: Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — only free dimensions change, horizontal dragging preserves width, and the horizontal degree of freedom returns.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Let me drag the free corner. | Identify which degrees of freedom remain. |
| If widening the bracket moves the wrong corner | Show which constraints still allow that motion. | Drag the free point and inspect fixed-face and hole-center distances. |
| The free corner moves predictably | Keep the hole centered when the plate widens. | Double width and compare both margins. |
| The hole stays centered | Explain the constraint that fights my edit. | Add conflicting widths and locate both dimensions. |
| A conflicting constraint is identifiable | Undo the conflict and drag again. | Verify the original freedoms and dimensions. |
| The turn-five check passes | Let me drag an underconstrained sketch. | Drag a rectangle corner. Only free dimensions change. |
| Only free dimensions change | Can we constrain its width? | Constrain its width. Horizontal dragging preserves width. |
| If the turn-six result differs | Can we trace what happens when we drag a rectangle corner? I expected this result — only free dimensions change. | Repeat the turn-six test from its starting state. Confirm that only free dimensions change. |
| Horizontal dragging preserves width | I’d also like to remove the constraint. | Remove the constraint. The horizontal degree of freedom returns. |
| The horizontal degree of freedom returns | Can we keep a regression case for what happens when we remove the constraint? I’d like it exercised alongside the opening example. | On the earlier fixture, repeat the turn-one check. Constrain parallel sides and a hole center. Vary the width and inspect which freedoms remain and which dimensions stay fixed. Then use the newer fixture to remove the constraint and confirm that the horizontal degree of freedom returns. |
| Both the earlier workflow and the turn-eight case pass | Make a sketch I can drag to demonstrate the remaining freedom. | Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — only free dimensions change, horizontal dragging preserves width, and the horizontal degree of freedom returns. |

### S2 — Profiles and extrusions (add)

**Turn-1 intent:** Help me turn this flat outline into a part I can hold.

**Fixtures:** Extrude a rectangle with an interior circle and examine a section.

**Hidden checks:** The section should contain the rectangular exterior and circular void at both ends. Final exercise: Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — the center remains hollow, the profile change is identified, and the through-hole returns.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Show which loops make solid material. | Reverse the circle winding and inspect the void. |
| If the through-hole fills in | Show how the inner loop was classified. | Section the extrusion halfway through and compare its area with the sketch. |
| The inner loop stays hollow | Let the extrusion grow symmetrically. | Measure both faces relative to the sketch plane. |
| The extrusion is centered as intended | Help me close a tiny outline gap. | Introduce one gap, locate it and repair only that endpoint. |
| The outline gap can be fixed locally | Change the depth after reopening. | Compare section area and volume against area times depth. |
| The turn-five check passes | Can an extrusion keep an island? | Extrude concentric loops. The center remains hollow. |
| The center remains hollow | Now I’d like to move the inner loop outside. | Move the inner loop outside. The profile change is identified. |
| If the turn-six result differs | Can we trace what happens when we extrude concentric loops? I expected this result — the center remains hollow. | Capture the failing case, then repeat it once after the change. Confirm that the center remains hollow. |
| The profile change is identified | Now help me move it back inside. | Move it back inside. The through-hole returns. |
| The through-hole returns | Can we keep the turn-three example working when we move it back inside? Give me a repeatable check for both. | On the earlier fixture, repeat the turn-three check. Measure both faces relative to the sketch plane. Then use the newer fixture to move it back inside and confirm that the through-hole returns. |
| Both the earlier workflow and the turn-eight case pass | Give me a section through the extrusion showing the inner profile. | Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — the center remains hollow, the profile change is identified, and the through-hole returns. |

### S3 — Feature history (add)

**Turn-1 intent:** Punch two holes through the bracket and let me revise the original sketch.

**Fixtures:** Add a hole and fillet, change the base dimension, and inspect regenerated faces, hole depth, and any failed references.

**Hidden checks:** Add a hole and fillet, change the base dimension, and inspect regenerated faces, hole depth, and any failed references. Final exercise: Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — the dependent fillet is identified, the pocket dependency stays visible, and the fillet resolves against its original edge.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Let me roll back to before the fillet. | Inspect the intermediate edge count. |
| If a fillet attaches to a different edge | Help me identify the lost edge reference before rebuilding. | Change one base dimension and inspect the feature target and radius. |
| The intermediate geometry is visible | Reorder two independent features. | Compare resulting dimensions and reference validity. |
| Independent features reorder cleanly | Help me repair a face reference after a split. | Split the supporting face and inspect the affected attachment. |
| A lost reference can be repaired | Undo a failed rebuild. | Recheck the last good hole and fillet geometry. |
| The turn-five check passes | Can I suppress an early feature? | Suppress a pocket used by a fillet. The dependent fillet is identified. |
| The dependent fillet is identified | What happens if we suppress an independent chamfer? | Suppress an independent chamfer. The pocket dependency stays visible. |
| If the turn-six result differs | Can we trace what happens when we suppress a pocket used by a fillet? I expected this result — the dependent fillet is identified. | Keep the original input and rerun the smallest failing step after the repair. Confirm that the dependent fillet is identified. |
| The pocket dependency stays visible | Can we restore the pocket? | Restore the pocket. The fillet resolves against its original edge. |
| The fillet resolves against its original edge | Let’s keep a regression for the turn-four change alongside this case. It should catch a change where we restore the pocket and lose the expected result. | On the earlier fixture, repeat the turn-four check. Split the supporting face and inspect the affected attachment. Then use the newer fixture to restore the pocket and confirm that the fillet resolves against its original edge. |
| Both the earlier workflow and the turn-eight case pass | Show a rebuild with the pocket both suppressed and restored. | Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — the dependent fillet is identified, the pocket dependency stays visible, and the fillet resolves against its original edge. |

### S4 — Repeated components (add)

**Turn-1 intent:** I want to try the same bracket in several positions.

**Fixtures:** Place two instances and distinguish shared geometry from placement.

**Hidden checks:** Move the second instance and verify the first bracket keeps its world pose. Final exercise: Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — the other centers stay fixed, the suppressed position remains empty, and its center falls on the new pitch.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Rotate one instance about its own mounting hole. | Check the hole center before and after. |
| If rotating one bracket moves both | Separate its placement from the shared part geometry. | Rotate one and compare both instances’ world transforms. |
| Instance placement is independent | Change the master thickness once. | Inspect both instances and their transforms. |
| Shared geometry updates both brackets | Let me make one bracket independent. | Edit its copy and measure the original. |
| The detached copy can change alone | Reopen the assembly in its saved pose. | Compare instance count and world-space mounting points. |
| The turn-five check passes | I want one exception in a pattern. | Suppress the middle instance. The other centers stay fixed. |
| The other centers stay fixed | Help me increase spacing. | Increase spacing. The suppressed position remains empty. |
| If the turn-six result differs | Can we trace what happens when we suppress the middle instance? I expected this result — the other centers stay fixed. | Record the discrepancy and retry the same steps after the fix. Confirm that the other centers stay fixed. |
| The suppressed position remains empty | Next I want to restore the instance. | Restore the instance. Its center falls on the new pitch. |
| Its center falls on the new pitch | Can we compare the turn-five example with what happens when we restore the instance? I want to be able to repeat both on the next build. | On the earlier fixture, repeat the turn-five check. Compare instance count and world-space mounting points. Then use the newer fixture to restore the instance and confirm that its center falls on the new pitch. |
| Both the earlier workflow and the turn-eight case pass | Prepare a pattern drawing with the missing instance numbered. | Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — the other centers stay fixed, the suppressed position remains empty, and its center falls on the new pitch. |

### S5 — Interchange (support)

**Turn-1 intent:** Send this part to another CAD tool at the exact size I designed.

**Fixtures:** Export a known solid and reimport independently.

**Hidden checks:** Compare units, hole centers, watertightness, and volume within a stated tolerance. Final exercise: Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — the receiving view measures one inch, the physical volume stays fixed, and its edge measures 25.4 mm on return.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Show the export’s length unit. | Measure a known 25 mm edge externally. |
| If the external part is the wrong size | Trace units from the sketch through the exported file. | Measure a known edge and hole diameter in an independent reader. |
| External dimensions are correct | Preserve a circular hole through interchange. | Check the reimported radius and axis. |
| The circular hole survives interchange | Let me export one instance from the assembly. | Verify its local or world transform under the chosen setting. |
| The chosen instance exports in the intended frame | Compare the exported revision to yesterday’s. | Check volume and dimensions for the intended change only. |
| The turn-five check passes | Let me check imported units. | Export a 25.4 mm cube. The receiving view measures one inch. |
| The receiving view measures one inch | Can we change only display units? | Change only display units. The physical volume stays fixed. |
| If the turn-six result differs | Can we trace what happens when we export a 25.4 mm cube? I expected this result — the receiving view measures one inch. | Repeat the turn-six test from its starting state. Confirm that the receiving view measures one inch. |
| The physical volume stays fixed | I’d also like to re-export the imported cube. | Re-export the imported cube. Its edge measures 25.4 mm on return. |
| Its edge measures 25.4 mm on return | Can we keep a regression case for what happens when we re-export the imported cube? I’d like it exercised alongside the opening example. | On the earlier fixture, repeat the turn-one check. Export a known solid and reimport independently. Compare units, hole centers, watertightness, and volume within a stated tolerance. Then use the newer fixture to re-export the imported cube and confirm that its edge measures 25.4 mm on return. |
| Both the earlier workflow and the turn-eight case pass | Give the recipient a solid with one known calibration dimension. | Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — the receiving view measures one inch, the physical volume stays fixed, and its edge measures 25.4 mm on return. |

### S6 — Revolve and sweep (add)

**Turn-1 intent:** Help me model a turned handle and a bent tube.

**Fixtures:** Revolve a rectangular profile.

**Hidden checks:** Volume matches its annular cross-section times height. Final exercise: Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — the seam closes, the seam mismatch is visible if present, and matching corners meet at the seam.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Volume matches its annular cross-section times height | Sweep along an elbow. | Measure end sections. Both retain the designed area. |
| If the revolve fills the bore | Identify the profile side used as the axis. | Section the handle through its center. |
| Both retain the designed area | Control twist along the bend. | Follow a marked profile corner. Orientation is continuous. |
| Orientation is continuous | Flag an impossible bend. | Tighten its radius. The failing segment is identified. |
| The failing segment is identified | Rebuild from altered dimensions. | Compare length, bore and end orientation. |
| The turn-five check passes | Can a sweep follow a closed path? | Sweep a small circle around a loop. The seam closes. |
| The seam closes | Now I’d like to twist a marked asymmetric profile. | Twist a marked asymmetric profile. The seam mismatch is visible if present. |
| If the turn-six result differs | Can we trace what happens when we sweep a small circle around a loop? I expected this result — the seam closes. | Capture the failing case, then repeat it once after the change. Confirm that the seam closes. |
| The seam mismatch is visible if present | Now help me align its final orientation. | Align its final orientation. Matching corners meet at the seam. |
| Matching corners meet at the seam | Can we keep the turn-three example working when we align its final orientation? Give me a repeatable check for both. | On the earlier fixture, repeat the turn-three check. Follow a marked profile corner. Orientation is continuous. Then use the newer fixture to align its final orientation and confirm that matching corners meet at the seam. |
| Both the earlier workflow and the turn-eight case pass | Save a swept seam that another designer can measure for closure. | Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — the seam closes, the seam mismatch is visible if present, and matching corners meet at the seam. |

### S7 — Boolean features (add)

**Turn-1 intent:** Let me combine reusable solids into a housing.

**Fixtures:** Subtract a central box.

**Hidden checks:** The calculated volume loses exactly the overlap. Final exercise: Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — the overlap has measurable positive volume, the intersection becomes empty, and solid overlap remains zero.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| The calculated volume loses exactly the overlap | Intersect two offset blocks. | Measure the overlap. Its dimensions match the offsets. |
| If a subtraction adds material | Inspect operand order. | Repeat with unequal box sizes. |
| Its dimensions match the offsets | Move a cutter outside the part. | Rebuild. The remaining solid is unchanged. |
| The remaining solid is unchanged | Diagnose coplanar faces. | Compare touching and overlapping blocks. The two cases are distinguishable. |
| The two cases are distinguishable | Reorder two cuts. | Compare external surfaces and enclosed volume. |
| The turn-five check passes | Can I inspect the common volume? | Intersect two overlapping unit cubes. The overlap has measurable positive volume. |
| The overlap has measurable positive volume | What happens if we separate the cubes? | Separate the cubes. The intersection becomes empty. |
| If the turn-six result differs | Can we trace what happens when we intersect two overlapping unit cubes? I expected this result — the overlap has measurable positive volume. | Keep the original input and rerun the smallest failing step after the repair. Confirm that the overlap has measurable positive volume. |
| The intersection becomes empty | Can we bring faces into contact only? | Bring faces into contact only. Solid overlap remains zero. |
| Solid overlap remains zero | Let’s keep a regression for the turn-four change alongside this case. It should catch a change where we bring faces into contact only and lose the expected result. | On the earlier fixture, repeat the turn-four check. Compare touching and overlapping blocks. The two cases are distinguishable. Then use the newer fixture to bring faces into contact only and confirm that solid overlap remains zero. |
| Both the earlier workflow and the turn-eight case pass | Give me three solids demonstrating overlap, contact and separation. | Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — the overlap has measurable positive volume, the intersection becomes empty, and solid overlap remains zero. |

### S8 — Assembly mates (add)

**Turn-1 intent:** I want a hinge to move while its mounting plate stays fixed.

**Fixtures:** Mate a shaft to a bore.

**Hidden checks:** Their axes coincide. Final exercise: Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — motion stays on its axis, the block stops at the marked distance, and the permitted travel remains relative to the rail.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Their axes coincide | Leave rotation free. | Drag the arm. Translation remains constrained. |
| If the parts jump on mating | Show the chosen reference frames. | Compare both axes and their directions. |
| Translation remains constrained | Limit angular travel. | Drag to both stops. Measured angles match the specified range. |
| Measured angles match the specified range | Flag conflicting mates. | Fix both ends incompatibly. The conflicting relations are identified. |
| The conflicting relations are identified | Restore the assembly position. | Reopen at a midrange pose and verify freedoms. |
| The turn-five check passes | Let one slider reach a hard stop. | Mate a block to a rail. Motion stays on its axis. |
| Motion stays on its axis | Help me set a travel limit. | Set a travel limit. The block stops at the marked distance. |
| If the turn-six result differs | Can we trace what happens when we mate a block to a rail? I expected this result — motion stays on its axis. | Record the discrepancy and retry the same steps after the fix. Confirm that motion stays on its axis. |
| The block stops at the marked distance | Next I want to move the rail assembly. | Move the rail assembly. The permitted travel remains relative to the rail. |
| The permitted travel remains relative to the rail | Can we compare the turn-five example with what happens when we move the rail assembly? I want to be able to repeat both on the next build. | On the earlier fixture, repeat the turn-five check. Reopen at a midrange pose and verify freedoms. Then use the newer fixture to move the rail assembly and confirm that the permitted travel remains relative to the rail. |
| Both the earlier workflow and the turn-eight case pass | Can I hand off a slider with its two travel stops labeled? | Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — motion stays on its axis, the block stops at the marked distance, and the permitted travel remains relative to the rail. |

### S9 — Dimensioned drawings (add)

**Turn-1 intent:** Help me produce a drawing someone can measure from.

**Fixtures:** Project a known part.

**Hidden checks:** Front and top views share the correct scale. Final exercise: Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — the detail shows its parent label, the detail dimension updates, and the detail reference follows the parent.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Front and top views share the correct scale | Add a section through the bore. | Inspect hatching. The hole remains empty. |
| If a view is mirrored | Show the projection convention. | Compare an asymmetric hole pattern across both views. |
| The hole remains empty | Dimension a feature by reference. | Resize the solid. The dimension updates. |
| The dimension updates | Keep annotations readable after a scale change. | Inspect crowded leaders. Their targets remain unambiguous. |
| Their targets remain unambiguous | Export a print proof. | Measure a scale bar and verify units and revision. |
| The turn-five check passes | Can I place a detail view on another sheet? | Enlarge a drilled corner. The detail shows its parent label. |
| The detail shows its parent label | Can we move the hole center? | Move the hole center. The detail dimension updates. |
| If the turn-six result differs | Can we trace what happens when we enlarge a drilled corner? I expected this result — the detail shows its parent label. | Repeat the turn-six test from its starting state. Confirm that the detail shows its parent label. |
| The detail dimension updates | I’d also like to rename the parent view. | Rename the parent view. The detail reference follows the parent. |
| The detail reference follows the parent | Can we keep a regression case for what happens when we rename the parent view? I’d like it exercised alongside the opening example. | On the earlier fixture, repeat the turn-one check. Project a known part. Front and top views share the correct scale. Then use the newer fixture to rename the parent view and confirm that the detail reference follows the parent. |
| Both the earlier workflow and the turn-eight case pass | Prepare a sheet where I can follow the parent view into the detail. | Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — the detail shows its parent label, the detail dimension updates, and the detail reference follows the parent. |

### S10 — Configuration families (add)

**Turn-1 intent:** I want several sizes of the same bracket without forking the design.

**Fixtures:** Create two named width configurations.

**Hidden checks:** Each rebuilds to its specified dimension. Final exercise: Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — the long configuration still has its hole, each hole state remains independent, and the outputs have the intended hole counts.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Each rebuilds to its specified dimension | Suppress a hole in one variant. | Compare face sets. Only that variant loses the hole. |
| If both sizes change together | Separate configuration values from shared expressions. | Change only the smaller width and measure both. |
| Only that variant loses the hole | Reference a configuration in an assembly. | Switch the part default. The placed variant remains pinned. |
| The placed variant remains pinned | Report an invalid parameter row. | Supply excessive thickness. The affected row is identified. |
| The affected row is identified | Export the family. | Match filenames, dimensions and suppressed features to the configuration table. |
| The turn-five check passes | Let one family member omit a hole. | Suppress it in the short configuration. The long configuration still has its hole. |
| The long configuration still has its hole | Now I’d like to switch lengths twice. | Switch lengths twice. Each hole state remains independent. |
| If the turn-six result differs | Can we trace what happens when we suppress it in the short configuration? I expected this result — the long configuration still has its hole. | Capture the failing case, then repeat it once after the change. Confirm that the long configuration still has its hole. |
| Each hole state remains independent | Now help me export both configurations. | Export both configurations. The outputs have the intended hole counts. |
| The outputs have the intended hole counts | Can we keep the turn-three example working when we export both configurations? Give me a repeatable check for both. | On the earlier fixture, repeat the turn-three check. Switch the part default. The placed variant remains pinned. Then use the newer fixture to export both configurations and confirm that the outputs have the intended hole counts. |
| Both the earlier workflow and the turn-eight case pass | Give manufacturing a pair of labeled family members to compare. | Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — the long configuration still has its hole, each hole state remains independent, and the outputs have the intended hole counts. |

[Source idea](https://github.com/ParichayMago/ink-project-ideas/blob/main/large-projects/design-engineering.md#11-parametric-solid-modeler)
