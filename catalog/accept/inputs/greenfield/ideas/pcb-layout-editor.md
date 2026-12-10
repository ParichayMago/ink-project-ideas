# pcb-layout-editor — PCB layout editor

## Persona

Pcb layout engineer who tests changes on a small, repeatable example before asking for more.

## Stack

- Language: C++
- Build: cmake -S . -B build && cmake --build build
- Test: ctest --test-dir build --output-on-failure
- Marker: CMakeLists.txt
- Starter: Start with a CMake C++ executable and a CTest smoke test that prints the project name and a local smoke check.

## Product thinking

I work as a PCB layout engineer and need this tool for my local workflow. An electronics designer places parts, routes nets, and hands off manufacturing files. Geometric clearance, connectivity, copper pours, layer changes, and manufacturing interchange must agree.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Board and netlist** (add) | Place these connectors on a small board and show what still needs wiring. | Verify net identity survives rotation and a save/reopen. Final exercise: Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — the same pins remain connected, selection distinguishes its reference, and the original net keeps both original pins. | Give two footprints identically numbered pins on different components. | See S1 | None new |
| 2 | **Footprints and libraries** (add) | I need a reusable part that matches my connector drawing. | Compare first-to-last pad distance with the number of pitch intervals in the drawing. Final exercise: Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — preview highlights only the changed pad, the other keeps its old land pattern, and its numbered pads stay on their assigned nets. | Enter a small numbered pad array and measure its pitch. | See S2 | None new |
| 3 | **Routing and rules** (add) | Help me route a pair of nets through a crowded corner. | Check the reported locations against the fixture. Final exercise: Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — the closest gap is measurable, a below-limit gap raises a violation, and the reported result follows the stated inclusive limit. | Introduce one disconnect, one clearance violation, and a valid via to a second layer. | See S3 | None new |
| 4 | **Board outline and keepouts** (add) | Help me fit this board into its enclosure. | Check rectangle dimensions, slot clearance and keepout center against the mechanical sketch. Final exercise: Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — a crossing top track is flagged, the bottom crossing stays clear of that rule, and both crossings are flagged. | Draw a rectangular board with a slot and one mounting keepout. | See S4 | None new |
| 5 | **Fabrication output** (add) | I need to inspect what the board house will actually receive. | Check a known hole offset, layer mirroring, board outline, and units. Final exercise: Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — the drill table lists both tools, drills and copper shift together, and drill centers coincide with their intended pads. | Open copper and drill exports in an independent viewer. | See S5 | None new |
| 6 | **Differential-pair routing** (add) | Help me route a matched pair across this board. | Their measured gap matches the pair rule. Final exercise: Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — both member lengths are visible, skew decreases, and lengths stay attached to the correct nets. | Route two parallel tracks. | See S6 | None new |
| 7 | **Copper zones** (add) | Let me give the board a ground plane I can inspect. | Only the ground pad connects. Final exercise: Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — its island status is visible, the pocket becomes connected, and the pocket returns to island status. | Fill around one ground pad and one signal pad. | See S7 | None new |
| 8 | **Schematic reconciliation** (add) | Help me carry a schematic revision into a partly routed board. | The physical footprint keeps its nets and placement. Final exercise: Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — the preview names both affected nets, existing board assignments remain, and unrelated nets keep their assignments. | Rename a reference designator. | See S8 | None new |
| 9 | **Panelization** (add) | Help me lay out several copies for a production panel. | Copy origins and rotations match the layout. Final exercise: Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — both outlines stay inside the panel, their positions ignore board rotation, and its drill centers coincide with its rotated pads. | Repeat an asymmetric board in a grid. | See S9 | None new |
| 10 | **Assembly verification** (add) | I want a placement list and a visual way to catch wrong orientations. | Asymmetric pin-one marks match the board. Final exercise: Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — the assembly drawing identifies that end, the cathode mark follows it, and the bottom drawing and placement rotation agree. | Generate a top/bottom placement proof. | See S10 | None new |

## Session plans

### S1 — Board and netlist (add)

**Turn-1 intent:** Place these connectors on a small board and show what still needs wiring.

**Fixtures:** Give two footprints identically numbered pins on different components.

**Hidden checks:** Verify net identity survives rotation and a save/reopen. Final exercise: Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — the same pins remain connected, selection distinguishes its reference, and the original net keeps both original pins.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Highlight every pad on one net. | Two same-numbered pads on different parts must stay distinguishable. |
| If a wire points to the wrong connector | Identify this pad by component and pin together. | Compare two connectors sharing pin number one after rotation. |
| Each highlighted pad belongs to the right net | Move a connector without losing its connections. | Inspect remaining unrouted links. |
| Moving a connector preserves its links | Help me place a footprint on the back. | Verify pad labels and mirrored orientation. |
| Bottom-side orientation is clear | Undo one placement change. | Compare footprint pose and net assignments. |
| The turn-five check passes | Can I inspect a net across renamed parts? | Rename a resistor on a two-pin net. The same pins remain connected. |
| The same pins remain connected | What happens if we add a second resistor of the same value? | Add a second resistor of the same value. Selection distinguishes its reference. |
| If the turn-six result differs | Can we trace what happens when we rename a resistor on a two-pin net? I expected this result — the same pins remain connected. | Keep the original input and rerun the smallest failing step after the repair. Confirm that the same pins remain connected. |
| Selection distinguishes its reference | Can we remove just that resistor? | Remove just that resistor. The original net keeps both original pins. |
| The original net keeps both original pins | Let’s keep a regression for the turn-four change alongside this case. It should catch a change where we remove just that resistor and lose the expected result. | On the earlier fixture, repeat the turn-four check. Verify pad labels and mirrored orientation. Then use the newer fixture to remove just that resistor and confirm that the original net keeps both original pins. |
| Both the earlier workflow and the turn-eight case pass | Give a reviewer a pin-to-pin list for the renamed net. | Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — the same pins remain connected, selection distinguishes its reference, and the original net keeps both original pins. |

### S2 — Footprints and libraries (add)

**Turn-1 intent:** I need a reusable part that matches my connector drawing.

**Fixtures:** Enter a small numbered pad array and measure its pitch.

**Hidden checks:** Compare first-to-last pad distance with the number of pitch intervals in the drawing. Final exercise: Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — preview highlights only the changed pad, the other keeps its old land pattern, and its numbered pads stay on their assigned nets.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Let me move the footprint origin. | Verify physical pad-to-pad distances. |
| If a library edit scrambles pad numbers | Preserve the electrical pin mapping during the footprint edit. | Compare net-to-pad pairs for both instances before and after. |
| Pad pitch survives an origin change | Show the difference between plated and mechanical holes. | Inspect drill classes on one of each. |
| Hole classes are distinguishable | Revise a library part already used twice. | Check both instance rotations and affected pad IDs. |
| The library revision maps correctly to its instances | Package the design with its footprint revision. | Reopen without the original library and compare pads. |
| The turn-five check passes | Can I preview a footprint revision on a populated board? | Widen one pad in a library copy. Preview highlights only the changed pad. |
| Preview highlights only the changed pad | Help me update one of two placed instances. | Update one of two placed instances. The other keeps its old land pattern. |
| If the turn-six result differs | Can we trace what happens when we widen one pad in a library copy? I expected this result — preview highlights only the changed pad. | Record the discrepancy and retry the same steps after the fix. Confirm that preview highlights only the changed pad. |
| The other keeps its old land pattern | Next I want to rotate the updated instance. | Rotate the updated instance. Its numbered pads stay on their assigned nets. |
| Its numbered pads stay on their assigned nets | Can we compare the turn-five example with what happens when we rotate the updated instance? I want to be able to repeat both on the next build. | On the earlier fixture, repeat the turn-five check. Reopen without the original library and compare pads. Then use the newer fixture to rotate the updated instance and confirm that its numbered pads stay on their assigned nets. |
| Both the earlier workflow and the turn-eight case pass | Show the assembler both footprint revisions with pin one aligned. | Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — preview highlights only the changed pad, the other keeps its old land pattern, and its numbered pads stay on their assigned nets. |

### S3 — Routing and rules (add)

**Turn-1 intent:** Help me route a pair of nets through a crowded corner.

**Fixtures:** Introduce one disconnect, one clearance violation, and a valid via to a second layer.

**Hidden checks:** Check the reported locations against the fixture. Final exercise: Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — the closest gap is measurable, a below-limit gap raises a violation, and the reported result follows the stated inclusive limit.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Let me inspect clearance at the narrowest point. | Measure a known track-to-pad gap. |
| If a valid via looks disconnected | Follow the net through its layer transition. | Inspect continuity on both layers and the via’s assigned net. |
| Clearance is measurable | Route to the other side through a via. | Check layer connectivity on both ends. |
| The layer transition is electrically continuous | Can a copper pour respect an isolated net? | Refill around a marked pad and inspect the clearance boundary. |
| A refill respects the intended isolation | Undo a short and rerun the rules. | Verify exactly that violation clears. |
| The turn-five check passes | Let me inspect a clearance corner. | Route beside a rectangular pad. The closest gap is measurable. |
| The closest gap is measurable | Can we move the track one grid unit inward? | Move the track one grid unit inward. A below-limit gap raises a violation. |
| If the turn-six result differs | Can we trace what happens when we route beside a rectangular pad? I expected this result — the closest gap is measurable. | Repeat the turn-six test from its starting state. Confirm that the closest gap is measurable. |
| A below-limit gap raises a violation | I’d also like to move it exactly to the permitted clearance. | Move it exactly to the permitted clearance. The reported result follows the stated inclusive limit. |
| The reported result follows the stated inclusive limit | Can we keep a regression case for what happens when we move it exactly to the permitted clearance? I’d like it exercised alongside the opening example. | On the earlier fixture, repeat the turn-one check. Introduce one disconnect, one clearance violation, and a valid via to a second layer. Check the reported locations against the fixture. Then use the newer fixture to move it exactly to the permitted clearance and confirm that the reported result follows the stated inclusive limit. |
| Both the earlier workflow and the turn-eight case pass | Make a clearance proof at one grid unit below and exactly on the limit. | Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — the closest gap is measurable, a below-limit gap raises a violation, and the reported result follows the stated inclusive limit. |

### S4 — Board outline and keepouts (add)

**Turn-1 intent:** Help me fit this board into its enclosure.

**Fixtures:** Draw a rectangular board with a slot and one mounting keepout.

**Hidden checks:** Check rectangle dimensions, slot clearance and keepout center against the mechanical sketch. Final exercise: Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — a crossing top track is flagged, the bottom crossing stays clear of that rule, and both crossings are flagged.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Move the slot relative to a fixed mounting hole. | Compare their center distance. |
| If the keepout moves when I move the slot | Keep each mechanical constraint attached to its own geometry. | Compare slot-to-hole distance and keepout center independently. |
| The slot location is measurable | Warn when a component crosses the edge. | Nudge a footprint across and back. |
| The edge check catches one crossing | Keep routing away from the mounting screw. | Place a track inside and outside the designated clearance. |
| The screw keepout covers its intended region | Send a dimensioned mechanical proof. | Inspect overall size, hole pitch and slot position in the proof. |
| The turn-five check passes | Can a keepout apply to just one layer? | Place a top-layer keepout. A crossing top track is flagged. |
| A crossing top track is flagged | Now I’d like to route through the same area on the bottom. | Route through the same area on the bottom. The bottom crossing stays clear of that rule. |
| If the turn-six result differs | Can we trace what happens when we place a top-layer keepout? I expected this result — a crossing top track is flagged. | Capture the failing case, then repeat it once after the change. Confirm that a crossing top track is flagged. |
| The bottom crossing stays clear of that rule | Now help me extend the keepout to both layers. | Extend the keepout to both layers. Both crossings are flagged. |
| Both crossings are flagged | Can we keep the turn-three example working when we extend the keepout to both layers? Give me a repeatable check for both. | On the earlier fixture, repeat the turn-three check. Nudge a footprint across and back. Then use the newer fixture to extend the keepout to both layers and confirm that both crossings are flagged. |
| Both the earlier workflow and the turn-eight case pass | Give me a layer-by-layer view of the keepout crossings. | Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — a crossing top track is flagged, the bottom crossing stays clear of that rule, and both crossings are flagged. |

### S5 — Fabrication output (add)

**Turn-1 intent:** I need to inspect what the board house will actually receive.

**Fixtures:** Open copper and drill exports in an independent viewer.

**Hidden checks:** Check a known hole offset, layer mirroring, board outline, and units. Final exercise: Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — the drill table lists both tools, drills and copper shift together, and drill centers coincide with their intended pads.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Keep top and bottom legends oriented correctly. | Read asymmetric labels in another viewer. |
| If bottom artwork is mirrored twice | Show me the orientation convention used for this layer. | Compare an asymmetric bottom-side label in the fabrication viewer. |
| Bottom labels read correctly | Distinguish plated and unplated drill files. | Count both classes against the board. |
| Both drill classes are present | Keep assembly coordinates tied to the chosen origin. | Check one off-center rotated part in the placement list. |
| Placement coordinates agree with the drawing | Rebuild the fabrication bundle after one hole moves. | Diff drill coordinates and inspect unaffected copper. |
| The turn-five check passes | Let me verify the drill handoff. | Export two hole diameters. The drill table lists both tools. |
| The drill table lists both tools | What happens if we shift the fabrication origin? | Shift the fabrication origin. Drills and copper shift together. |
| If the turn-six result differs | Can we trace what happens when we export two hole diameters? I expected this result — the drill table lists both tools. | Keep the original input and rerun the smallest failing step after the repair. Confirm that the drill table lists both tools. |
| Drills and copper shift together | Can we reload the fabrication set? | Reload the fabrication set. Drill centers coincide with their intended pads. |
| Drill centers coincide with their intended pads | Let’s keep a regression for the turn-four change alongside this case. It should catch a change where we reload the fabrication set and lose the expected result. | On the earlier fixture, repeat the turn-four check. Check one off-center rotated part in the placement list. Then use the newer fixture to reload the fabrication set and confirm that drill centers coincide with their intended pads. |
| Both the earlier workflow and the turn-eight case pass | Prepare an overlay of the exported drills on the copper pads. | Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — the drill table lists both tools, drills and copper shift together, and drill centers coincide with their intended pads. |

### S6 — Differential-pair routing (add)

**Turn-1 intent:** Help me route a matched pair across this board.

**Fixtures:** Route two parallel tracks.

**Hidden checks:** Their measured gap matches the pair rule. Final exercise: Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — both member lengths are visible, skew decreases, and lengths stay attached to the correct nets.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Their measured gap matches the pair rule | Preserve spacing at a corner. | Inspect inside and outside corners. The minimum gap holds. |
| If pair members cross unexpectedly | Show polarity along the route. | Trace each named pin end to end. |
| The minimum gap holds | Match the pair lengths. | Add a tuning section. Skew decreases measurably. |
| Skew decreases measurably | Transition through paired vias. | Inspect layer changes. Both nets remain continuous. |
| Both nets remain continuous | Export and remeasure the pair. | Compare endpoints, minimum gap and lengths against the design. |
| The turn-five check passes | Can the pair stay matched through a bend? | Route a pair around a corner. Both member lengths are visible. |
| Both member lengths are visible | Help me add compensation only to the shorter member. | Add compensation only to the shorter member. Skew decreases. |
| If the turn-six result differs | Can we trace what happens when we route a pair around a corner? I expected this result — both member lengths are visible. | Record the discrepancy and retry the same steps after the fix. Confirm that both member lengths are visible. |
| Skew decreases | Next I want to swap the display order of members. | Swap the display order of members. Lengths stay attached to the correct nets. |
| Lengths stay attached to the correct nets | Can we compare the turn-five example with what happens when we swap the display order of members? I want to be able to repeat both on the next build. | On the earlier fixture, repeat the turn-five check. Compare endpoints, minimum gap and lengths against the design. Then use the newer fixture to swap the display order of members and confirm that lengths stay attached to the correct nets. |
| Both the earlier workflow and the turn-eight case pass | Give me a length report showing where the pair gained and lost skew. | Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — both member lengths are visible, skew decreases, and lengths stay attached to the correct nets. |

### S7 — Copper zones (add)

**Turn-1 intent:** Let me give the board a ground plane I can inspect.

**Fixtures:** Fill around one ground pad and one signal pad.

**Hidden checks:** Only the ground pad connects. Final exercise: Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — its island status is visible, the pocket becomes connected, and the pocket returns to island status.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Only the ground pad connects | Set thermal relief geometry. | Count spokes. Widths and count match the setting. |
| If a signal pad is swallowed | Trace the zone’s net and clearance rule. | Inspect copper around both labeled pads. |
| Widths and count match the setting | Detect isolated copper islands. | Block a narrow neck. The disconnected region is identified. |
| The disconnected region is identified | Set priority for overlapping zones. | Refill twice. Ownership at the overlap is stable. |
| Ownership at the overlap is stable | Compare plot to preview. | Check spokes, voids and islands in an independent viewer. |
| The turn-five check passes | Let me inspect an isolated copper island. | Pour around an unconnected pocket. Its island status is visible. |
| Its island status is visible | Can we add a same-net neck? | Add a same-net neck. The pocket becomes connected. |
| If the turn-six result differs | Can we trace what happens when we pour around an unconnected pocket? I expected this result — its island status is visible. | Repeat the turn-six test from its starting state. Confirm that its island status is visible. |
| The pocket becomes connected | I’d also like to cut the neck using a keepout. | Cut the neck using a keepout. The pocket returns to island status. |
| The pocket returns to island status | Can we keep a regression case for what happens when we cut the neck using a keepout? I’d like it exercised alongside the opening example. | On the earlier fixture, repeat the turn-one check. Fill around one ground pad and one signal pad. Only the ground pad connects. Then use the newer fixture to cut the neck using a keepout and confirm that the pocket returns to island status. |
| Both the earlier workflow and the turn-eight case pass | Give me a pour comparison showing the island with and without its neck. | Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — its island status is visible, the pocket becomes connected, and the pocket returns to island status. |

### S8 — Schematic reconciliation (add)

**Turn-1 intent:** Help me carry a schematic revision into a partly routed board.

**Fixtures:** Rename a reference designator.

**Hidden checks:** The physical footprint keeps its nets and placement. Final exercise: Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — the preview names both affected nets, existing board assignments remain, and unrelated nets keep their assignments.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| The physical footprint keeps its nets and placement | Add one new part. | Inspect the change preview. The existing layout stays in place. |
| If a rename creates a duplicate | Match symbols to footprints by identity. | Compare the instance count before and after reconciliation. |
| The existing layout stays in place | Swap two schematic connections. | Recheck ratsnest. Both affected pads update. |
| Both affected pads update | Keep a board-only mounting hole. | Apply the update. The mechanical item survives. |
| The mechanical item survives | Reimport the same revision. | Verify the second change set is empty. |
| The turn-five check passes | Can I preview a pin swap before applying it? | Swap two pins in the source. The preview names both affected nets. |
| The preview names both affected nets | Now I’d like to reject the swap. | Reject the swap. Existing board assignments remain. |
| If the turn-six result differs | Can we trace what happens when we swap two pins in the source? I expected this result — the preview names both affected nets. | Capture the failing case, then repeat it once after the change. Confirm that the preview names both affected nets. |
| Existing board assignments remain | Now help me accept only that swap on a fresh preview. | Accept only that swap on a fresh preview. Unrelated nets keep their assignments. |
| Unrelated nets keep their assignments | Can we keep the turn-three example working when we accept only that swap on a fresh preview? Give me a repeatable check for both. | On the earlier fixture, repeat the turn-three check. Recheck ratsnest. Both affected pads update. Then use the newer fixture to accept only that swap on a fresh preview and confirm that unrelated nets keep their assignments. |
| Both the earlier workflow and the turn-eight case pass | Make a before-and-after pin-to-net report for just the accepted swap. | Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — the preview names both affected nets, existing board assignments remain, and unrelated nets keep their assignments. |

### S9 — Panelization (add)

**Turn-1 intent:** Help me lay out several copies for a production panel.

**Fixtures:** Repeat an asymmetric board in a grid.

**Hidden checks:** Copy origins and rotations match the layout. Final exercise: Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — both outlines stay inside the panel, their positions ignore board rotation, and its drill centers coincide with its rotated pads.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Copy origins and rotations match the layout | Add rails and tooling holes. | Measure their positions. Product copper stays intact. |
| If a rotated copy is wrong | Inspect one corner landmark per instance. | Compare the panel transforms with the source board. |
| Product copper stays intact | Distinguish repeated reference labels. | Inspect the assembly map. Each placed item is unambiguous. |
| Each placed item is unambiguous | Preserve intentional cutouts. | Compare the repeated outlines. Each source slot appears once per copy. |
| Each source slot appears once per copy | Hand off the panel files. | Reopen drill and outline exports and count copies and holes. |
| The turn-five check passes | Can a panel include one rotated copy? | Arrange two boards with one rotated. Both outlines stay inside the panel. |
| Both outlines stay inside the panel | What happens if we add tooling holes at panel coordinates? | Add tooling holes at panel coordinates. Their positions ignore board rotation. |
| If the turn-six result differs | Can we trace what happens when we arrange two boards with one rotated? I expected this result — both outlines stay inside the panel. | Keep the original input and rerun the smallest failing step after the repair. Confirm that both outlines stay inside the panel. |
| Their positions ignore board rotation | Can we inspect the second board’s drill layer? | Inspect the second board’s drill layer. Its drill centers coincide with its rotated pads. |
| Its drill centers coincide with its rotated pads | Let’s keep a regression for the turn-four change alongside this case. It should catch a change where we inspect the second board’s drill layer and lose the expected result. | On the earlier fixture, repeat the turn-four check. Compare the repeated outlines. Each source slot appears once per copy. Then use the newer fixture to inspect the second board’s drill layer and confirm that its drill centers coincide with its rotated pads. |
| Both the earlier workflow and the turn-eight case pass | Give the fabricator a panel drawing with one rotated drill target marked. | Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — both outlines stay inside the panel, their positions ignore board rotation, and its drill centers coincide with its rotated pads. |

### S10 — Assembly verification (add)

**Turn-1 intent:** I want a placement list and a visual way to catch wrong orientations.

**Fixtures:** Generate a top/bottom placement proof.

**Hidden checks:** Asymmetric pin-one marks match the board. Final exercise: Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — the assembly drawing identifies that end, the cathode mark follows it, and the bottom drawing and placement rotation agree.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Asymmetric pin-one marks match the board | Group equivalent BOM items. | Compare quantities. Each fitted component appears once. |
| If bottom parts face the wrong way | Show the viewing convention. | Compare one labeled bottom footprint against its pads. |
| Each fitted component appears once | Mark an optional part unfitted. | Inspect the chosen variant. It is omitted from the placement list. |
| It is omitted from the placement list | Rotate a component in the design. | Update the proof. Only that instance’s pose changes. |
| Only that instance’s pose changes | Deliver the assembly package. | Cross-check reference IDs across BOM, placement list and drawing. |
| The turn-five check passes | Can I catch a reversed diode in the handoff? | Mark a diode’s cathode in the footprint. The assembly drawing identifies that end. |
| The assembly drawing identifies that end | Help me rotate the placed diode 180 degrees. | Rotate the placed diode 180 degrees. The cathode mark follows it. |
| If the turn-six result differs | Can we trace what happens when we mark a diode’s cathode in the footprint? I expected this result — the assembly drawing identifies that end. | Record the discrepancy and retry the same steps after the fix. Confirm that the assembly drawing identifies that end. |
| The cathode mark follows it | Next I want to flip the part to the bottom. | Flip the part to the bottom. The bottom drawing and placement rotation agree. |
| The bottom drawing and placement rotation agree | Can we compare the turn-five example with what happens when we flip the part to the bottom? I want to be able to repeat both on the next build. | On the earlier fixture, repeat the turn-five check. Cross-check reference IDs across BOM, placement list and drawing. Then use the newer fixture to flip the part to the bottom and confirm that the bottom drawing and placement rotation agree. |
| Both the earlier workflow and the turn-eight case pass | Give assembly a bottom-side diode detail with its cathode clearly marked. | Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — the assembly drawing identifies that end, the cathode mark follows it, and the bottom drawing and placement rotation agree. |

[Source idea](https://github.com/ParichayMago/ink-project-ideas/blob/main/large-projects/design-engineering.md#13-pcb-layout-editor)
