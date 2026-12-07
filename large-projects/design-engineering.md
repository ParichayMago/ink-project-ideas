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

### 11.2 Profiles and extrusions

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help me turn this flat outline into a part I can hold. | Extrude a rectangle with an interior circle and examine a section. The section should contain the rectangular exterior and circular void at both ends. |
| 2 | If the opening check passes | Show which loops make solid material. | Reverse the circle winding and inspect the void. |
| 2 | If the through-hole fills in | Show how the inner loop was classified. | Section the extrusion halfway through and compare its area with the sketch. |
| 3 | The inner loop stays hollow | Let the extrusion grow symmetrically. | Measure both faces relative to the sketch plane. |
| 4 | The extrusion is centered as intended | Help me close a tiny outline gap. | Introduce one gap, locate it and repair only that endpoint. |
| 5 | The outline gap can be fixed locally | Change the depth after reopening. | Compare section area and volume against area times depth. |

### 11.3 Feature history

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Punch two holes through the bracket and let me revise the original sketch. | Add a hole and fillet, change the base dimension, and inspect regenerated faces, hole depth, and any failed references. |
| 2 | If the opening check passes | Let me roll back to before the fillet. | Inspect the intermediate edge count. |
| 2 | If a fillet attaches to a different edge | Help me identify the lost edge reference before rebuilding. | Change one base dimension and inspect the feature target and radius. |
| 3 | The intermediate geometry is visible | Reorder two independent features. | Compare resulting dimensions and reference validity. |
| 4 | Independent features reorder cleanly | Help me repair a face reference after a split. | Split the supporting face and inspect the affected attachment. |
| 5 | A lost reference can be repaired | Undo a failed rebuild. | Recheck the last good hole and fillet geometry. |

### 11.4 Repeated components

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | I want to try the same bracket in several positions. | Place two instances and distinguish shared geometry from placement. Move the second instance and verify the first bracket keeps its world pose. |
| 2 | If the opening check passes | Rotate one instance about its own mounting hole. | Check the hole center before and after. |
| 2 | If rotating one bracket moves both | Separate its placement from the shared part geometry. | Rotate one and compare both instances’ world transforms. |
| 3 | Instance placement is independent | Change the master thickness once. | Inspect both instances and their transforms. |
| 4 | Shared geometry updates both brackets | Let me make one bracket independent. | Edit its copy and measure the original. |
| 5 | The detached copy can change alone | Reopen the assembly in its saved pose. | Compare instance count and world-space mounting points. |

### 11.5 Interchange

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Send this part to another CAD tool at the exact size I designed. | Export a known solid and reimport independently. Compare units, hole centers, watertightness, and volume within a stated tolerance. |
| 2 | If the opening check passes | Show the export’s length unit. | Measure a known 25 mm edge externally. |
| 2 | If the external part is the wrong size | Trace units from the sketch through the exported file. | Measure a known edge and hole diameter in an independent reader. |
| 3 | External dimensions are correct | Preserve a circular hole through interchange. | Check the reimported radius and axis. |
| 4 | The circular hole survives interchange | Let me export one instance from the assembly. | Verify its local or world transform under the chosen setting. |
| 5 | The chosen instance exports in the intended frame | Compare the exported revision to yesterday’s. | Check volume and dimensions for the intended change only. |

### 11.6 Revolve and sweep

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help me model a turned handle and a bent tube. | Revolve a rectangular profile. Volume matches its annular cross-section times height. |
| 2 | Volume matches its annular cross-section times height | Sweep along an elbow. | Measure end sections. Both retain the designed area. |
| 2 | If the revolve fills the bore | Identify the profile side used as the axis. | Section the handle through its center. |
| 3 | Both retain the designed area | Control twist along the bend. | Follow a marked profile corner. Orientation is continuous. |
| 4 | Orientation is continuous | Flag an impossible bend. | Tighten its radius. The failing segment is identified. |
| 5 | The failing segment is identified | Rebuild from altered dimensions. | Compare length, bore and end orientation. |

### 11.7 Boolean features

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Let me combine reusable solids into a housing. | Subtract a central box. The calculated volume loses exactly the overlap. |
| 2 | The calculated volume loses exactly the overlap | Intersect two offset blocks. | Measure the overlap. Its dimensions match the offsets. |
| 2 | If a subtraction adds material | Inspect operand order. | Repeat with unequal box sizes. |
| 3 | Its dimensions match the offsets | Move a cutter outside the part. | Rebuild. The remaining solid is unchanged. |
| 4 | The remaining solid is unchanged | Diagnose coplanar faces. | Compare touching and overlapping blocks. The two cases are distinguishable. |
| 5 | The two cases are distinguishable | Reorder two cuts. | Compare external surfaces and enclosed volume. |

### 11.8 Assembly mates

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | I want a hinge to move while its mounting plate stays fixed. | Mate a shaft to a bore. Their axes coincide. |
| 2 | Their axes coincide | Leave rotation free. | Drag the arm. Translation remains constrained. |
| 2 | If the parts jump on mating | Show the chosen reference frames. | Compare both axes and their directions. |
| 3 | Translation remains constrained | Limit angular travel. | Drag to both stops. Measured angles match the specified range. |
| 4 | Measured angles match the specified range | Flag conflicting mates. | Fix both ends incompatibly. The conflicting relations are identified. |
| 5 | The conflicting relations are identified | Restore the assembly position. | Reopen at a midrange pose and verify freedoms. |

### 11.9 Dimensioned drawings

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help me produce a drawing someone can measure from. | Project a known part. Front and top views share the correct scale. |
| 2 | Front and top views share the correct scale | Add a section through the bore. | Inspect hatching. The hole remains empty. |
| 2 | If a view is mirrored | Show the projection convention. | Compare an asymmetric hole pattern across both views. |
| 3 | The hole remains empty | Dimension a feature by reference. | Resize the solid. The dimension updates. |
| 4 | The dimension updates | Keep annotations readable after a scale change. | Inspect crowded leaders. Their targets remain unambiguous. |
| 5 | Their targets remain unambiguous | Export a print proof. | Measure a scale bar and verify units and revision. |

### 11.10 Configuration families

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | I want several sizes of the same bracket without forking the design. | Create two named width configurations. Each rebuilds to its specified dimension. |
| 2 | Each rebuilds to its specified dimension | Suppress a hole in one variant. | Compare face sets. Only that variant loses the hole. |
| 2 | If both sizes change together | Separate configuration values from shared expressions. | Change only the smaller width and measure both. |
| 3 | Only that variant loses the hole | Reference a configuration in an assembly. | Switch the part default. The placed variant remains pinned. |
| 4 | The placed variant remains pinned | Report an invalid parameter row. | Supply excessive thickness. The affected row is identified. |
| 5 | The affected row is identified | Export the family. | Match filenames, dimensions and suppressed features to the configuration table. |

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

### 12.2 Shells and bridges

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | I want to know where a new layer starts hanging over empty space. | Slice a stepped ledge and a simple bridge over two posts. Inspect the overhanging span and both supported ends on the first layer above the gap. |
| 2 | If the opening check passes | Highlight the unsupported underside. | Inspect the ledge edge against the preceding contour. |
| 2 | If a bridge is marked supported in midair | Show which part of the previous slice supports it. | Inspect the bridge span and each post separately. |
| 3 | The overhang highlight follows the prior layer | Show where the bridge can anchor. | Count supported regions on the first bridge layer. |
| 4 | The bridge anchors are identifiable | Let me compare two layer heights. | Compare overhang classification at the same physical Z. |
| 5 | You need local control of supports | Keep support away from a chosen face. | Mark one exclusion and inspect that area and its neighbor. |

### 12.3 Deposition paths

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | I want to see what actually gets filled around thin walls and holes. | Slice a thin-wall coupon. Inspect perimeter and infill coverage and verify no extrusion crosses the through-hole. |
| 2 | If the opening check passes | Let me compare one and two perimeters. | Count loops at the same height. |
| 2 | If a path crosses the through-hole | Separate travel from actual extrusion on that move. | Inspect extrusion change on every crossing of the empty contour. |
| 3 | Perimeters match the selected count | What happens where a wall narrows below a line width? | Use a tapered coupon and locate the transition. |
| 4 | Thin-wall behavior is visible | Show the start and end of each extrusion. | Inspect travel into the hole and count extrusion there. |
| 5 | Travel can be separated from extrusion | Rotate the same infill on the next layer. | Compare path angle and hollow-region coverage. |

### 12.4 Layer inspection

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help me explain an odd patch in the planned print before exporting it. | Pick a visible segment and identify its layer and role. Cross-check the segment’s physical height and extrusion role in the path list. |
| 2 | If the opening check passes | Separate travel from deposited material. | Hide travel and inspect a crossing over the void. |
| 2 | If picking a segment selects a different layer | Show its physical Z and index under the cursor. | Pick similar paths on adjacent slices and compare heights. |
| 3 | Travel and material are distinguishable | Let me measure the gap between neighboring passes. | Compare spacing on a straight stretch with the profile. |
| 4 | Spacing matches the profile | Find the first layer a small feature disappears. | Step across a known height and record the transition. |
| 5 | The feature disappearance has a known height | Bookmark the suspicious layer for review. | Reopen and confirm height, camera and segment selection. |

### 12.5 Toolpath export

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Let me compare two slicing profiles before using a printer. | Render both exports in an independent toolpath viewer. Check travel versus extrusion, the bounding box, and material estimates using the same filament diameter. |
| 2 | If the opening check passes | Include the actual motion units in the output. | Verify a known 20 mm path in another reader. |
| 2 | If the viewer scales the paths incorrectly | Trace a known move from model units to output units. | Measure the same 20 mm move in both readers. |
| 3 | The external viewer reads the units | Keep profile A and profile B distinguishable. | Compare embedded settings and path totals. |
| 4 | Profile outputs are distinguishable | Tell me when generated moves exceed the chosen envelope. | Place a model partly outside and inspect the preflight. |
| 5 | Preflight identifies out-of-bounds paths | Re-export the original profile after switching back. | Compare normalized moves and total extrusion. |

### 12.6 Adaptive layer heights

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help me spend fine layers on curves and coarse layers on flat walls. | Slice a dome over a straight base. The curved region uses the selected finer spacing. |
| 2 | The curved region uses the selected finer spacing | Set a minimum layer height. | Inspect the smallest interval. The configured limit holds. |
| 2 | If layers overlap or leave a gap | Show cumulative physical Z. | Compare adjacent layer bounds from bed to top. |
| 3 | The configured limit holds | Smooth abrupt height changes. | Plot adjacent thicknesses. Jumps obey the transition rule. |
| 4 | Jumps obey the transition rule | Keep a critical height exact. | Mark a shoulder. A boundary lands on it within tolerance. |
| 5 | A boundary lands on it within tolerance | Export and reread the varying layers. | Compare layer count, heights and top surface. |

### 12.7 Support structures

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | I want supports that hold an overhang and can actually be removed. | Slice a shelf above a base. Support reaches the designated contact region. |
| 2 | Support reaches the designated contact region | Try support from the bed only. | Inspect isolated islands. The policy explains unsupported regions. |
| 2 | If support misses the shelf | Compare classified overhang and contact area. | Inspect the first supported layer from below. |
| 3 | The policy explains unsupported regions | Give support a separation gap. | Measure Z clearance. It matches the profile. |
| 4 | It matches the profile | Paint a support blocker. | Reslice. Only the blocked footprint changes. |
| 5 | Only the blocked footprint changes | Compare materials and removal access. | Inspect contact coverage and total support length in two profiles. |

### 12.8 Multi-material slicing

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help me print a part with two distinguishable materials. | Assign materials to two touching volumes. Paths carry the intended tool IDs. |
| 2 | Paths carry the intended tool IDs | Limit tool changes within a layer. | Count changes. Geometry coverage remains intact. |
| 2 | If a region uses the wrong tool | Trace mesh ownership at the boundary. | Compare tool IDs on either side of a known seam. |
| 3 | Geometry coverage remains intact | Allocate purge material. | Inspect a transition. Purge is assigned before the next part segment. |
| 4 | Purge is assigned before the next part segment | Keep registration between tools. | Apply a known offset. Alignment marks coincide. |
| 5 | Alignment marks coincide | Export the tool sequence. | Compare external preview, switch count and material totals. |

### 12.9 Seam placement

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help me hide start marks on the back of a curved part. | Slice a marked cylinder. Perimeter starts can be located by angle. |
| 2 | Perimeter starts can be located by angle | Paint a preferred seam region. | Inspect all layers. Starts concentrate in the selected region. |
| 2 | If seams wander randomly | Show candidate starts and the active rule. | Repeat the same slice twice and compare layer start angles. |
| 3 | Starts concentrate in the selected region | Handle a layer lacking that region. | Examine the fallback. The reason is visible. |
| 4 | The reason is visible | Stagger seams on a second shell. | Compare inner and outer starts. Their relationship follows the profile. |
| 5 | Their relationship follows the profile | Reopen the orientation and paint settings. | Compare exported start coordinates against the saved preview. |

### 12.10 Print-time estimation

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | I want realistic comparisons of two jobs before occupying a printer. | Estimate a straight segment under known speed limits. Predicted time includes acceleration. |
| 2 | Predicted time includes acceleration | Include travel time. | Compare separated objects. Non-extrusion moves contribute to the estimate. |
| 2 | If short moves look impossibly fast | Expose the speed profile for one move. | Compare a long straight and equal-length short segments. |
| 3 | Non-extrusion moves contribute to the estimate | Model corner slowdowns. | Compare a square with a straight line. Turn penalties are visible. |
| 4 | Turn penalties are visible | Isolate warmup from motion. | Inspect the timeline. Fixed overhead is counted once. |
| 5 | Fixed overhead is counted once | Compare to a supplied machine log. | Report per-phase error and units. |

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

### 13.2 Footprints and libraries

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | I need a reusable part that matches my connector drawing. | Enter a small numbered pad array and measure its pitch. Compare first-to-last pad distance with the number of pitch intervals in the drawing. |
| 2 | If the opening check passes | Let me move the footprint origin. | Verify physical pad-to-pad distances. |
| 2 | If a library edit scrambles pad numbers | Preserve the electrical pin mapping during the footprint edit. | Compare net-to-pad pairs for both instances before and after. |
| 3 | Pad pitch survives an origin change | Show the difference between plated and mechanical holes. | Inspect drill classes on one of each. |
| 4 | Hole classes are distinguishable | Revise a library part already used twice. | Check both instance rotations and affected pad IDs. |
| 5 | The library revision maps correctly to its instances | Package the design with its footprint revision. | Reopen without the original library and compare pads. |

### 13.3 Routing and rules

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help me route a pair of nets through a crowded corner. | Introduce one disconnect, one clearance violation, and a valid via to a second layer. Check the reported locations against the fixture. |
| 2 | If the opening check passes | Let me inspect clearance at the narrowest point. | Measure a known track-to-pad gap. |
| 2 | If a valid via looks disconnected | Follow the net through its layer transition. | Inspect continuity on both layers and the via’s assigned net. |
| 3 | Clearance is measurable | Route to the other side through a via. | Check layer connectivity on both ends. |
| 4 | The layer transition is electrically continuous | Can a copper pour respect an isolated net? | Refill around a marked pad and inspect the clearance boundary. |
| 5 | A refill respects the intended isolation | Undo a short and rerun the rules. | Verify exactly that violation clears. |

### 13.4 Board outline and keepouts

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help me fit this board into its enclosure. | Draw a rectangular board with a slot and one mounting keepout. Check rectangle dimensions, slot clearance and keepout center against the mechanical sketch. |
| 2 | If the opening check passes | Move the slot relative to a fixed mounting hole. | Compare their center distance. |
| 2 | If the keepout moves when I move the slot | Keep each mechanical constraint attached to its own geometry. | Compare slot-to-hole distance and keepout center independently. |
| 3 | The slot location is measurable | Warn when a component crosses the edge. | Nudge a footprint across and back. |
| 4 | The edge check catches one crossing | Keep routing away from the mounting screw. | Place a track inside and outside the designated clearance. |
| 5 | The screw keepout covers its intended region | Send a dimensioned mechanical proof. | Inspect overall size, hole pitch and slot position in the proof. |

### 13.5 Fabrication output

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | I need to inspect what the board house will actually receive. | Open copper and drill exports in an independent viewer. Check a known hole offset, layer mirroring, board outline, and units. |
| 2 | If the opening check passes | Keep top and bottom legends oriented correctly. | Read asymmetric labels in another viewer. |
| 2 | If bottom artwork is mirrored twice | Show me the orientation convention used for this layer. | Compare an asymmetric bottom-side label in the fabrication viewer. |
| 3 | Bottom labels read correctly | Distinguish plated and unplated drill files. | Count both classes against the board. |
| 4 | Both drill classes are present | Keep assembly coordinates tied to the chosen origin. | Check one off-center rotated part in the placement list. |
| 5 | Placement coordinates agree with the drawing | Rebuild the fabrication bundle after one hole moves. | Diff drill coordinates and inspect unaffected copper. |

### 13.6 Differential-pair routing

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help me route a matched pair across this board. | Route two parallel tracks. Their measured gap matches the pair rule. |
| 2 | Their measured gap matches the pair rule | Preserve spacing at a corner. | Inspect inside and outside corners. The minimum gap holds. |
| 2 | If pair members cross unexpectedly | Show polarity along the route. | Trace each named pin end to end. |
| 3 | The minimum gap holds | Match the pair lengths. | Add a tuning section. Skew decreases measurably. |
| 4 | Skew decreases measurably | Transition through paired vias. | Inspect layer changes. Both nets remain continuous. |
| 5 | Both nets remain continuous | Export and remeasure the pair. | Compare endpoints, minimum gap and lengths against the design. |

### 13.7 Copper zones

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Let me give the board a ground plane I can inspect. | Fill around one ground pad and one signal pad. Only the ground pad connects. |
| 2 | Only the ground pad connects | Set thermal relief geometry. | Count spokes. Widths and count match the setting. |
| 2 | If a signal pad is swallowed | Trace the zone’s net and clearance rule. | Inspect copper around both labeled pads. |
| 3 | Widths and count match the setting | Detect isolated copper islands. | Block a narrow neck. The disconnected region is identified. |
| 4 | The disconnected region is identified | Set priority for overlapping zones. | Refill twice. Ownership at the overlap is stable. |
| 5 | Ownership at the overlap is stable | Compare plot to preview. | Check spokes, voids and islands in an independent viewer. |

### 13.8 Schematic reconciliation

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help me carry a schematic revision into a partly routed board. | Rename a reference designator. The physical footprint keeps its nets and placement. |
| 2 | The physical footprint keeps its nets and placement | Add one new part. | Inspect the change preview. The existing layout stays in place. |
| 2 | If a rename creates a duplicate | Match symbols to footprints by identity. | Compare the instance count before and after reconciliation. |
| 3 | The existing layout stays in place | Swap two schematic connections. | Recheck ratsnest. Both affected pads update. |
| 4 | Both affected pads update | Keep a board-only mounting hole. | Apply the update. The mechanical item survives. |
| 5 | The mechanical item survives | Reimport the same revision. | Verify the second change set is empty. |

### 13.9 Panelization

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help me lay out several copies for a production panel. | Repeat an asymmetric board in a grid. Copy origins and rotations match the layout. |
| 2 | Copy origins and rotations match the layout | Add rails and tooling holes. | Measure their positions. Product copper stays intact. |
| 2 | If a rotated copy is wrong | Inspect one corner landmark per instance. | Compare the panel transforms with the source board. |
| 3 | Product copper stays intact | Distinguish repeated reference labels. | Inspect the assembly map. Each placed item is unambiguous. |
| 4 | Each placed item is unambiguous | Preserve intentional cutouts. | Compare the repeated outlines. Each source slot appears once per copy. |
| 5 | Each source slot appears once per copy | Hand off the panel files. | Reopen drill and outline exports and count copies and holes. |

### 13.10 Assembly verification

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | I want a placement list and a visual way to catch wrong orientations. | Generate a top/bottom placement proof. Asymmetric pin-one marks match the board. |
| 2 | Asymmetric pin-one marks match the board | Group equivalent BOM items. | Compare quantities. Each fitted component appears once. |
| 2 | If bottom parts face the wrong way | Show the viewing convention. | Compare one labeled bottom footprint against its pads. |
| 3 | Each fitted component appears once | Mark an optional part unfitted. | Inspect the chosen variant. It is omitted from the placement list. |
| 4 | It is omitted from the placement list | Rotate a component in the design. | Update the proof. Only that instance’s pose changes. |
| 5 | Only that instance’s pose changes | Deliver the assembly package. | Cross-check reference IDs across BOM, placement list and drawing. |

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

### 14.2 Model library

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help me compare simple component models in the same circuit. | Swap two resistor models in the divider and inspect the calculated current. Use unequal known values and compare each current against the same circuit calculation. |
| 2 | If the opening check passes | Show me which parameter belongs to this instance. | Change one of two identical components and compare values. |
| 2 | If editing one resistor changes both | Distinguish model defaults from instance overrides. | Set unequal values and recompute the divider. |
| 3 | Instance overrides stay independent | Let a parameter reference another value. | Double a reference resistance and check dependent values. |
| 4 | Parameter references evaluate | Catch a circular parameter definition. | Make a two-name cycle and inspect its diagnostic. |
| 5 | A parameter cycle gives a useful diagnostic | Save a model with the circuit. | Reload without a user library and repeat the divider calculation. |

### 14.3 Transient solver

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Show me how a capacitor charges after I flip the input. | For an ideal RC step, inspect voltage at one time constant, about 63.2% of the step. Halve the maximum step and compare convergence. |
| 2 | If the opening check passes | Let me zoom into the first part of the charge. | Check initial voltage and the one-time-constant marker. |
| 2 | If the charging curve depends strongly on step size | Help me find a time step where the result settles. | Compare voltage at one time constant over three successively smaller steps. |
| 3 | The charge curve reaches the expected marker | Compare charge and discharge from the same state. | Inspect opposite slopes for equal step magnitudes. |
| 4 | Opposite steps behave symmetrically | Help me tell a coarse time step from a circuit effect. | Halve the maximum step until sampled voltages stabilize. |
| 5 | The sampled curve has converged | Save the run with its initial conditions. | Reopen and overlay the original and repeated traces. |

### 14.4 Nonlinear operating points

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | I want to see how a diode behaves as I turn up a small source. | Sweep a diode and series resistor over a bounded low-voltage range. At one converged point, add the reported diode and resistor drops and compare with the supply. |
| 2 | If the opening check passes | Show voltage and current on the same sweep. | Check resistor drop equals current times resistance. |
| 2 | If a sweep point looks suspicious | Show its convergence status alongside the reported current. | Limit iterations at one point and inspect residual and status. |
| 3 | Voltage and current satisfy the resistor relation | Let me compare warm and cold starting guesses. | Compare converged solutions for the same circuit. |
| 4 | Different starting guesses converge | Explain when a point failed to converge. | Limit solver iterations and inspect residual reporting. |
| 5 | Failed points are distinguishable from valid points | Repeat the sweep in reverse. | Compare matching operating points within the stated solver tolerance. |

### 14.5 AC analysis

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | I want to compare the measured and predicted cutoff across component changes. | Sweep a first-order RC low-pass. Check the approximately −3 dB point against 1/(2πRC) before and after doubling C. |
| 2 | If the opening check passes | Read gain and phase at my cursor. | Check the first-order filter phase near cutoff. |
| 2 | If the cutoff marker is misplaced | Find the frequency where gain drops relative to the actual passband. | Compare the reference RC cutoff before and after doubling capacitance. |
| 3 | Gain and phase can be measured | Sweep two capacitor values together. | Doubling C should halve the cutoff. |
| 4 | Doubling capacitance shifts cutoff as expected | Let me see linear and logarithmic frequency axes. | Switch axes and compare values at identical frequencies. |
| 5 | The same frequency reads correctly on both axes | Export the sweep for independent plotting. | Parse frequency, magnitude, phase and units from the file. |

### 14.6 Parameter sweeps

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help me see which resistor matters most to this output. | Sweep one divider resistor. The voltage follows the analytic divider curve. |
| 2 | The voltage follows the analytic divider curve | Sweep two parameters together. | Inspect table dimensions. Every requested combination occurs once. |
| 2 | If the sweep appears flat | Show the resolved instance parameter per point. | Compare the first and last circuit values. |
| 3 | Every requested combination occurs once | Select an operating constraint. | Filter by voltage. Boundary points follow the stated inequality. |
| 4 | Boundary points follow the stated inequality | Reuse a sweep with another source. | Compare configurations. Component values stay fixed. |
| 5 | Component values stay fixed | Export the sweep table. | Recalculate three points independently. |

### 14.7 Controlled sources

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Let me model a small amplifier as a behavioral block. | Drive an ideal voltage-controlled source. Output equals gain times control voltage. |
| 2 | Output equals gain times control voltage | Give the output finite resistance. | Add a load. The measured drop matches the equivalent circuit. |
| 2 | If the gain sign reverses | Label the controlling and output polarities. | Reverse one probe and inspect the sign. |
| 3 | The measured drop matches the equivalent circuit | Use a current-controlled source. | Compare branch currents. Gain uses the correct dimensions. |
| 4 | Gain uses the correct dimensions | Diagnose an undefined control branch. | Remove its reference. The diagnostic names the affected source. |
| 5 | The diagnostic names the affected source | Package the block for reuse. | Simulate two independent instances at different inputs. |

### 14.8 Frequency-domain noise

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | I want to compare noise at two points in a quiet circuit. | Analyze a resistor at a stated temperature. Its reported voltage-noise density matches the reference model. |
| 2 | Its reported voltage-noise density matches the reference model | Combine independent sources. | Double equal independent contributions. Powers add as expected. |
| 2 | If density and integrated noise disagree | Show spectral units and bandwidth. | Integrate a flat reference spectrum over a known band. |
| 3 | Powers add as expected | Inspect one source at a time. | Compare the listed contributions. Their sum recovers total noise power. |
| 4 | Their sum recovers total noise power | Apply a low-pass filter. | Narrow bandwidth. Integrated output noise falls. |
| 5 | Integrated output noise falls | Export a labeled spectrum. | Reintegrate the sampled curve under the stated convention. |

### 14.9 Tolerance analysis

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help me estimate how part tolerances affect a batch of circuits. | Vary two divider resistors over bounded ranges. Results stay inside analytic extremes. |
| 2 | Results stay inside analytic extremes | Use a repeatable seed. | Repeat the experiment. Sampled values match. |
| 2 | If samples exceed the bounds | Show sampled parameters for the extreme run. | Recalculate that divider point directly. |
| 3 | Sampled values match | Compare random variation with worst corners. | Evaluate all corners. The reference extrema are visible. |
| 4 | The reference extrema are visible | Relate drift to one component. | Plot output versus that value. Sensitivity direction matches a manual perturbation. |
| 5 | Sensitivity direction matches a manual perturbation | Share the experiment. | Reopen with the distribution, seed, units and sample count intact. |

### 14.10 Subcircuits and hierarchy

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | I want to probe a reusable amplifier inside a bigger schematic. | Instantiate two identical divider subcircuits. Internal nodes have independent values. |
| 2 | Internal nodes have independent values | Expose a gain parameter. | Override one instance. The sibling remains at default. |
| 2 | If instances share a hidden node | Show qualified node names. | Drive the instances with different sources and compare probes. |
| 3 | The sibling remains at default | Nest one module inside another. | Probe its internal node. The complete path identifies the signal. |
| 4 | The complete path identifies the signal | Catch recursive definitions. | Create a cycle. The module chain is reported. |
| 5 | The module chain is reported | Flatten and compare. | Run flat and hierarchical versions and compare named boundary voltages. |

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

### 15.2 Reusable circuit blocks

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | I want to build a larger circuit out of parts I already understand. | Place two instances of a one-bit adder and check carry propagation. Try a carry from the low bit into the high bit and inspect the two instances separately. |
| 2 | If the opening check passes | Rename an internal wire in just the block definition. | Verify both instances retain distinct signal paths. |
| 2 | If two block instances share a signal unexpectedly | Trace the hierarchy for that one internal wire. | Drive different input patterns and inspect both instance paths. |
| 3 | The renamed wire is visible through its hierarchy | Let me look inside one instance while it runs. | Feed different operands and inspect each local signal. |
| 4 | The instances have distinct states | Catch a port-width mismatch during wiring. | Connect a two-bit source to a one-bit port and inspect the indicated range. |
| 5 | A port-width error is localized | Reopen a nested circuit. | Compare instance hierarchy and adder truth table. |

### 15.3 Clocked logic

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | I need to see what registers sampled on the same edge. | Connect two registers in series. Verify a value takes two active edges to traverse them regardless of component construction order. |
| 2 | If the opening check passes | Let me single-step clock edges. | Compare both register values around one edge. |
| 2 | If register order changes the answer | Show what both registers sampled before any outputs updated. | Reverse construction order and compare state at each rising edge. |
| 3 | Each clock edge samples the expected values | Make reset timing explicit. | Assert reset between edges and observe the declared reset behavior. |
| 4 | The reset semantics are visible | Help me inspect two simultaneous updates. | Reverse construction order and compare their timestamps and state. |
| 5 | Event ordering is reproducible | Repeat the clocked run from reset. | Compare traces across ten edges. |

### 15.4 Testbench stimuli

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | I need a short repeatable test for this counter. | Drive reset and a known number of clock pulses from a saved sequence. Compare the last count and the number of clock edges with the scripted values. |
| 2 | If the opening check passes | Let me hold a signal for several cycles. | Count sampled edges during the hold. |
| 2 | If a testbench transition lands on the wrong tick | Expose its scheduled time and actual sampling edge. | Use one transition midway between edges and inspect both times. |
| 3 | The hold lasts the right cycle count | Compare expected output at a chosen edge. | Introduce one wrong expected bit and locate it. |
| 4 | The first wrong bit can be found | Keep asynchronous events between ticks. | Schedule an input halfway through a period and inspect its timestamp. |
| 5 | Between-edge events retain their times | Rerun after editing just one stimulus. | Diff signal changes before and after that edit. |

### 15.5 Trace debugging

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help me find the first cycle where this counter diverges. | Reset on a known edge, compare against an expected trace, and export/reopen the waveform. Check the first mismatching timestamp and hierarchical signal name. |
| 2 | If the opening check passes | Jump straight to the first differing cycle. | Seed one mismatch and verify the cursor time. |
| 2 | If the debugger jumps one edge late | Line up the expected and captured counter traces at reset. | Locate the earliest timestamp at which the compared values differ. |
| 3 | The cursor reaches the first mismatch | Group buses without hiding individual bits. | Compare a grouped value with its expanded signals. |
| 4 | Bus expansion agrees with grouped values | Explain the previous driver of a bad signal. | Follow a register output back through one active edge. |
| 5 | The driver can be traced across an edge | Share a portable waveform with a teammate. | Open externally and compare clock, hierarchy and first mismatch. |

### 15.6 Propagation delays

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help me see whether a short pulse actually reaches the output. | Drive a gate with a known delay. Output transitions appear at the specified times. |
| 2 | Output transitions appear at the specified times | Compare inertial and transport behavior. | Inject a narrow pulse. Each mode follows its documented rule. |
| 2 | If a pulse arrives immediately | Show scheduled and committed transitions. | Compare an isolated edge with the gate delay. |
| 3 | Each mode follows its documented rule | Use different rise and fall delays. | Measure edge lags. Each has the configured value. |
| 4 | Each has the configured value | Trace a glitch through a reconvergent path. | Inspect both path delays. The hazard duration is measurable. |
| 5 | The hazard duration is measurable | Export a timing diagram. | Compare its timestamps to the simulator event list. |

### 15.7 Shared buses

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help several simulated devices take turns on one bus. | Enable one tri-state driver. Its value appears on the wire. |
| 2 | Its value appears on the wire | Drive the same value twice. | Enable equal drivers. The resolved bit remains known. |
| 2 | If a released driver still dominates | Show each driver’s contribution. | Disable all drivers and inspect the high-impedance state. |
| 3 | The resolved bit remains known | Create a contention deliberately. | Enable opposite drivers. The conflicted bit is marked unknown. |
| 4 | The conflicted bit is marked unknown | Inspect a partly driven word. | Mix driven and floating bits. The display preserves each bit’s state. |
| 5 | The display preserves each bit’s state | Save a bus handover test. | Replay driver-enable order and check the resolved waveform. |

### 15.8 Memory components

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Let me build and inspect a tiny working memory. | Write two different addresses. Subsequent reads return their corresponding values. |
| 2 | Subsequent reads return their corresponding values | Mask a byte on write. | Update half a word. Untouched bytes retain their values. |
| 2 | If writes leak into adjacent cells | Trace decoded address and byte enables. | Write a single cell between two sentinels. |
| 3 | Untouched bytes retain their values | Define same-edge read/write behavior. | Exercise one address. The observed value matches the declared policy. |
| 4 | The observed value matches the declared policy | Initialize from a file. | Load a known pattern. Address order and width match. |
| 5 | Address order and width match | Dump the final memory. | Reload and compare every cell and unknown bit. |

### 15.9 Multiple clock domains

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help me reason about a request crossing two simulated clock domains. | Run unrelated periodic clocks. Their edge times follow independent sequences. |
| 2 | Their edge times follow independent sequences | Inspect a synchronizer model. | Toggle an input near an edge. The sampled sequence is visible. |
| 2 | If edges slide onto the same tick | Show scheduling precision. | Compare repeated timestamps with exact rational periods. |
| 3 | The sampled sequence is visible | Flag setup-window ambiguity. | Sweep transitions across the edge. The model flags only the configured interval. |
| 4 | The model flags only the configured interval | Follow a request and acknowledgement. | Vary clock phase. Requests can be counted end to end. |
| 5 | Requests can be counted end to end | Replay a phase-sensitive case. | Compare event order and sampling diagnostics under the same seed. |

### 15.10 Assertions and coverage

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help me see what my digital design’s tests have missed. | Assert that grants are mutually exclusive. A seeded double grant gives one counterexample. |
| 2 | A seeded double grant gives one counterexample | Check a bounded response property. | Delay an acknowledgement. The exact missed deadline is reported. |
| 2 | If a valid cycle trips the assertion | Show sampling edge and evaluated bits. | Compare just-before and just-after-edge states. |
| 3 | The exact missed deadline is reported | Measure case coverage. | Omit one input combination. It appears as uncovered. |
| 4 | It appears as uncovered | Minimize a failing sequence. | Remove irrelevant stimulus. The same assertion still fails. |
| 5 | The same assertion still fails | Package a regression test. | Replay the minimal test against a corrected and original circuit. |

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

### 16.2 Brush behavior

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | I want clay and smoothing brushes that feel different under the same hand motion. | Replay one stroke on identical sphere copies. Compare displacement and roughness in the marked area before and after each brush. |
| 2 | If the opening check passes | Change radius without changing peak strength. | Compare center displacement and affected area. |
| 2 | If brush size changes depth unexpectedly | Separate the radius adjustment from the peak displacement. | Measure the center and footprint of two strokes at equal pressure. |
| 3 | Radius and strength can be varied independently | Smooth a noisy ridge without flattening the whole surface. | Measure roughness on and outside the ridge. |
| 4 | Smoothing stays within the ridge | Let me invert a brush temporarily. | Reverse a short displacement and inspect the direction. |
| 5 | The inverse brush pushes the other way | Save a brush preset and try it again. | Compare footprint and strength on an untouched sphere. |

### 16.3 Local detail

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | I want a sharp crease on one cheek without making the whole model heavier. | Refine under the brush, inspect triangle density inside and outside it, and check open boundaries or seams after undo. |
| 2 | If the opening check passes | Keep triangles dense only around the crease. | Compare local and remote edge lengths. |
| 2 | If detail refinement opens a seam | Show the boundary where old faces meet the refined patch. | Count boundary edges before and after one local refinement. |
| 3 | Refinement stays local | Refine a stroke near an open boundary. | Count boundary loops before and after. |
| 4 | The nearby boundary is intact | Help me notice accidental self-overlap. | Inspect a folded fixture under the sculpting preview. |
| 5 | Any folded-over area can be inspected | Undo the refinement itself. | Compare face count and connectivity with the starting mesh. |

### 16.4 Masks and layers

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | I want to try a bolder expression and dial it back later. | Record one deformation separately on a marked region. Mute the deformation and compare the marked vertices with their original positions. |
| 2 | If the opening check passes | Fade the expression halfway. | Measure a known vertex displacement at weights 0, 0.5 and 1. |
| 2 | If fading the layer distorts unrelated areas | Limit the layer’s influence to its recorded displacement. | Compare inside and outside vertices at weights zero and one. |
| 3 | Layer weight interpolates the displacement | Protect the eyelids while editing the cheek. | Compare protected vertices before and after. |
| 4 | The eyelid stays protected | Combine two layers in a different order. | Inspect the stated combination rule on overlapping strokes. |
| 5 | Overlapping layers have a predictable result | Reopen with one layer muted. | Check visibility, weight and resulting surface. |

### 16.5 Multiresolution work

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Let me reshape the silhouette and keep the pores I sculpted earlier. | Change a coarse shape, return to the fine level, save/reopen, and compare local detail placement and silhouette with a reference. |
| 2 | If the opening check passes | Keep the low-resolution silhouette editable. | Move the coarse cheek and inspect the fine outline. |
| 2 | If returning to high detail shifts the pores | Track the fine features against a coarse reference point. | Move the coarse cheek, return to the fine level and compare local offsets. |
| 3 | The coarse edit carries fine detail | Show what detail belongs to each level. | Toggle adjacent levels and compare local features. |
| 4 | Each level’s contribution is visible | Warn before changing topology would orphan a detail level. | Try a local remesh on a copy and inspect the recovery choice. |
| 5 | Topology changes are handled deliberately | Export the chosen subdivision level. | Compare face count, units and silhouette in a separate viewer. |

### 16.6 Retopology

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help me build a clean low-density surface over a detailed sculpt. | Draw a quad patch on a sphere. Its vertices stay on the reference surface. |
| 2 | Its vertices stay on the reference surface | Guide loops around an opening. | Inspect neighboring quads. The loop follows its marked rim. |
| 2 | If vertices jump to the far side | Show projection direction and hit distance. | Compare near and far surfaces on a thin shell. |
| 3 | The loop follows its marked rim | Relax spacing without shrinking the outline. | Measure boundary vertices. The outline remains fixed. |
| 4 | The outline remains fixed | Mirror and join the seam. | Count seam vertices. Duplicates are merged as intended. |
| 5 | Duplicates are merged as intended | Export the base mesh. | Check normals, open boundaries and reference deviation. |

### 16.7 Surface detail baking

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | I want a lighter model that still shows the fine sculpted detail. | Bake a marked bump onto a flat low-poly patch. Lighting reveals it at the expected UV position. |
| 2 | Lighting reveals it at the expected UV position | Adjust the projection cage. | Inspect missed rays. The target region is covered. |
| 2 | If the bump looks like a dent | Show the normal-map convention. | Compare lighting under two known light directions. |
| 3 | The target region is covered | Control padding near UV borders. | Downsample the map. Neighboring islands do not bleed together. |
| 4 | Neighboring islands do not bleed together | Compare tangent orientations. | Rotate one island. The world-space shading stays consistent. |
| 5 | The world-space shading stays consistent | Reopen the baked asset externally. | Compare landmarks, shading and map orientation. |

### 16.8 Surface painting

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Let me add color and roughness directly onto the sculpt. | Paint a colored stroke across a marked patch. Its color sticks to the surface while rotating. |
| 2 | Its color sticks to the surface while rotating | Paint across a UV seam. | Inspect both islands. The visible stroke stays continuous. |
| 2 | If paint slides with the camera | Show the stored surface coordinates. | Orbit and reselect the original painted point. |
| 3 | The visible stroke stays continuous | Keep roughness separate from color. | Change one channel. The other map is numerically unchanged. |
| 4 | The other map is numerically unchanged | Mask a material region. | Brush over its border. Protected texels retain their values. |
| 5 | Protected texels retain their values | Export the material maps. | Reapply them to the same mesh in a clean scene. |

### 16.9 Pose tools

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help me try a new pose without losing this sculpture’s proportions. | Bend a marked limb. The intended joint moves and the torso stays fixed. |
| 2 | The intended joint moves and the torso stays fixed | Taper influence near the joint. | Inspect a ring of vertices. The bend has no abrupt seam. |
| 2 | If unrelated parts deform | Display the influence region. | Compare two nearby but disconnected surfaces. |
| 3 | The bend has no abrupt seam | Pin a second landmark. | Drag the limb. The pin remains in place. |
| 4 | The pin remains in place | Compare two pose variants. | Toggle variants. The neutral sculpt stays recoverable. |
| 5 | The neutral sculpt stays recoverable | Restore the chosen pose later. | Compare joint angles and selected landmark distances. |

### 16.10 Scan cleanup

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help me turn a rough scan into a usable sculpt base. | Open a scan with a small hole and detached speck. Both can be located separately. |
| 2 | Both can be located separately | Remove just the confirmed debris. | Count components. The intentional part remains. |
| 2 | If a real component is flagged as debris | Show connected components by size. | Compare a loose speck and an intentional small part. |
| 3 | The intentional part remains | Fill one selected hole. | Inspect the boundary. A neighboring opening stays open. |
| 4 | A neighboring opening stays open | Smooth scan noise while retaining a sharp ridge. | Compare cross-sections. The ridge location is stable. |
| 5 | The ridge location is stable | Produce a cleanup report. | Compare component count, open edges and size before and after. |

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

### 17.2 Darts and allowances

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help me turn the fitted shape into pieces someone can cut. | Open and close one dart and inspect the sewn edge. Compare closed seam shape and dart intake against the marked original. |
| 2 | If the opening check passes | Rotate the dart to a different seam. | Compare intake and closed outline. |
| 2 | If closing the dart changes its intake | Trace the rotated dart legs on the closed outline. | Measure both legs and the sewn outline before and after rotating. |
| 3 | The rotated dart closes cleanly | Widen the allowance along only one edge. | Measure offsets on that edge and its neighbors. |
| 4 | Different edges have different allowances | Make tight concave corners cuttable. | Zoom in and inspect offset intersections. |
| 5 | Concave offsets form printable corners | Print a scaled sample of the dart. | Measure leg lengths and match the intended notch pair. |

### 17.3 Grade and true

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Add another size and help me find seams that will no longer match. | Set a known grading rule and intentionally mismatch a side seam. Compare sewn lengths with any specified ease and check notch placement. |
| 2 | If the opening check passes | Grade only the chosen size. | Check the base outline stays fixed. |
| 2 | If grading shifts the base size | Keep the measurement rule separate from its result on each size. | Grade one size and overlay the original base outline. |
| 3 | Base and graded sizes stay distinct | Show excess length between consecutive notches. | Compare each interval on the paired seams. |
| 4 | The mismatched seam interval is located | Keep intended ease when I true a seam. | Measure the requested difference after correction. |
| 5 | Intended ease is preserved | Undo the grading change across related pieces. | Compare outlines and seam-length report. |

### 17.4 Fabric layout

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | I want to estimate fabric before I commit to cutting. | Arrange two labeled pieces on a roll of known width. Measure the occupied width and inspect any piece that protrudes beyond the roll. |
| 2 | If the opening check passes | Keep the grainline parallel to the selvage. | Rotate a piece and inspect its permitted angles. |
| 2 | If pieces appear to fit only on screen | Check the layout in physical roll units. | Compare true roll width and the widest crosswise span including allowances. |
| 3 | Grain constraints are visible | Let me work with a folded piece. | Place its fold edge and check projected fabric width. |
| 4 | The folded piece fits its usable width | Flag an overlap hidden by matching outlines. | Stack two pieces and inspect the conflict region. |
| 5 | Overlaps can be detected | Save two arrangements for comparison. | Compare used length and verify both contain all required pieces. |

### 17.5 Tile a pattern

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | I need to tape this together from ordinary paper at the right scale. | Reconstruct a two-page seam on a printed or measured PDF proof. Verify the scale square, registration marks, and curve continuity. |
| 2 | If the opening check passes | Choose a page size without changing pattern scale. | Compare the scale square on A4 and Letter proofs. |
| 2 | If the taped pages do not line up | Show where page scaling or overlap entered the tiled output. | Measure the scale square and align a curve crossing two sheets. |
| 3 | Pattern scale holds on two paper sizes | Show which neighboring pages meet. | Reassemble a four-page corner from registration marks. |
| 4 | Adjacent sheets register | Keep size labels legible where outlines overlap. | Inspect a nested-size junction at print scale. |
| 5 | Size labels remain readable at print scale | Reprint only one damaged sheet. | Compare its marks and geometry against the original sheet. |

### 17.6 Measurement sets

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | I want to fit the same pattern to several people. | Apply two labeled measurement sets. Each drafted outline reflects its own measurements. |
| 2 | Each drafted outline reflects its own measurements | Record units per import. | Import inch and centimeter equivalents. Resulting lengths agree. |
| 2 | If one profile changes another | Show which values are shared. | Edit one waist measurement and reopen both profiles. |
| 3 | Resulting lengths agree | Flag a missing required measurement. | Remove one value. The dependent pieces are identified. |
| 4 | The dependent pieces are identified | Keep a deliberate ease override. | Update body dimensions. The override remains visible. |
| 5 | The override remains visible | Compare the fitted sets. | Export a table of body, ease and finished dimensions. |

### 17.7 Sleeves and armholes

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help me fit a sleeve into an armhole without guessing where to ease it. | Pair a sleeve cap with an armhole. Measured lengths and ease difference are visible. |
| 2 | Measured lengths and ease difference are visible | Divide ease between notches. | Measure each interval. Segment allowances add to the total. |
| 2 | If the cap is measured along the cut edge | Highlight the sewing paths. | Compare both seam lines with offsets hidden. |
| 3 | Segment allowances add to the total | Adjust cap height. | Recalculate. Cuff length stays fixed. |
| 4 | Cuff length stays fixed | Distinguish front and back. | Mirror the piece. Notch identity remains clear. |
| 5 | Notch identity remains clear | Print a matched proof. | Walk the printed seam between marked notches. |

### 17.8 Pleats and folds

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help me design a pleat and see the finished width before cutting. | Fold one marked pleat. Its modeled intake matches the reduction in width. |
| 2 | Its modeled intake matches the reduction in width | Repeat the pleat across a panel. | Count repetitions. Finished width matches the sum of intakes. |
| 2 | If the fold opens the wrong way | Show mountain and valley directions. | Check the visible face on a paper mock-up. |
| 3 | Finished width matches the sum of intakes | Try an inverted pleat. | Compare edge positions. The center stays marked. |
| 4 | The center stays marked | Add an allowance after folding. | Reopen the pattern. Fold lines and cut lines remain distinct. |
| 5 | Fold lines and cut lines remain distinct | Export cutting and pressing marks. | Compare the two outputs against the unfolded piece. |

### 17.9 Plaid matching

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | I want checks to meet across a seam when I lay pieces on patterned fabric. | Lay two pieces against a striped repeat. Marked seam points meet the same stripe. |
| 2 | Marked seam points meet the same stripe | Set unequal horizontal and vertical repeats. | Inspect the layout. Each axis uses its own interval. |
| 2 | If marks match at cut edges only | Align using the sewn seam. | Compare stripe phase at paired stitch notches. |
| 3 | Each axis uses its own interval | Lock one visible seam match. | Nudge the second piece. The conflict is detectable. |
| 4 | The conflict is detectable | Compare fabric usage with matches enabled. | Inspect two layouts. Length and unresolved matches are reported. |
| 5 | Length and unresolved matches are reported | Make a cutter’s placement sheet. | Measure repeat offsets on both pieces. |

### 17.10 Pattern revision handoff

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help a sample maker tell exactly what changed after a fitting. | Compare two revisions differing at one side seam. The altered outline is visible. |
| 2 | The altered outline is visible | Explain which measurements changed. | Alter ease only. Body measurements remain distinct. |
| 2 | If the whole pattern looks shifted | Align revisions by a fixed construction point. | Compare a translated but otherwise identical piece. |
| 3 | Body measurements remain distinct | Carry feedback on a notch forward. | Move that notch. The note follows its identity. |
| 4 | The note follows its identity | Mark a superseded piece. | Assemble a revision packet. The replacement is unambiguous. |
| 5 | The replacement is unambiguous | Verify the packet in a fresh workspace. | Compare size, revision, seam lengths and included piece IDs. |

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

### 18.2 Assembly configurations

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help me compare the two ways this linkage can fold together. | Use the same four lengths to assemble a crossed and an open configuration. Measure all four bars in both configurations and check which side the elbow occupies. |
| 2 | If the opening check passes | Let me switch between the crossed and open configurations deliberately. | Compare pivot locations and unchanged lengths. |
| 2 | If switching arrangements changes a length | Reuse the same link dimensions when choosing the other assembly. | Compare four lengths and the signed elbow orientation. |
| 3 | Both branches use the intended dimensions | Keep the selected branch during a small drag. | Move the crank through neighboring angles and inspect continuity. |
| 4 | A small drag preserves the branch | Let me mark a reference pose. | Return to it after switching configurations. |
| 5 | The reference pose can be recovered | Save both arrangements separately. | Reopen and compare their signed orientations. |

### 18.3 Drive and trace

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Turn the input crank and show where a point on the coupler goes. | Run one revolution on a crank-rocker fixture. Compare start/end positions, fixed pivots, and traversal continuity. |
| 2 | If the opening check passes | Mark one coupler point away from its center. | Check its path relative to both endpoints. |
| 2 | If the trace fails to close | Compare the initial and final crank angle and assembly configuration. | Measure coupler displacement after exactly one revolution. |
| 3 | An offset point stays on its coupler | Play at different speeds without changing the curve. | Compare traces by crank angle. |
| 4 | Playback speed leaves the curve unchanged | Let me inspect the curve at a specific input angle. | Compare the plotted and measured point positions. |
| 5 | A point can be read at a chosen angle | Export one full revolution. | Check closure, angular ordering and unit labels. |

### 18.4 Motion measurements

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | I want to know where the output arm slows down or changes direction. | Plot output angle over a full crank revolution. Compare successive positions around a reversal with the displayed direction change. |
| 2 | If the opening check passes | Read the angle between two chosen links. | Compare the result at an easy right-angle pose. |
| 2 | If angles jump at a full rotation | Show continuous motion without introducing a false velocity spike. | Pass through the angle wrap and compare neighboring samples. |
| 3 | The angle agrees at a known pose | Smooth the velocity estimate without hiding reversals. | Compare zero crossings at two sample resolutions. |
| 4 | A reversal survives velocity smoothing | Display angular units consistently. | Switch degrees and radians at the same pose. |
| 5 | The units are clear | Share measurements for three marked poses. | Check exported angle and velocity labels and pose IDs. |

### 18.5 Explore near lockup

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | I want to know why a small dimension edit makes the motion jump. | Approach a known toggle configuration from both sides. Inspect the warning and assembly configuration, then undo the edit and replay. |
| 2 | If the opening check passes | Warn before a continuous drag crosses a toggle. | Approach it from both sides and inspect warning onset. |
| 2 | If the mechanism flips near the toggle | Let me see the last continuous pose before the branch changes. | Approach from both sides with smaller angular increments. |
| 3 | The approaching toggle is visible | Keep the branch choice visible while exploring. | Trace signed elbow orientation near the limit. |
| 4 | The branch orientation can be followed | Let me compare two neighboring dimensions. | Inspect reachable angle ranges for both variants. |
| 5 | The two dimension variants can be distinguished | Replay the edited linkage after undo. | Compare continuity and link-length errors with the original run. |

### 18.6 Cam and follower

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help me design a cam that raises a follower through a given motion. | Turn a circular centered cam. Follower height stays constant. |
| 2 | Follower height stays constant | Offset the rotating disk. | Measure follower travel. Displacement becomes periodic. |
| 2 | If a concentric cam oscillates | Trace the contact point and axis. | Compare radius at four quarter turns. |
| 3 | Displacement becomes periodic | Define a dwell interval. | Inspect the height curve. It stays flat over the chosen angles. |
| 4 | It stays flat over the chosen angles | Flag loss of contact. | Create a steep profile. The questionable interval is marked. |
| 5 | The questionable interval is marked | Export the motion table. | Compare angles, displacements and cycle closure. |

### 18.7 Gear trains

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Let me explore how a train of gears changes speed and direction. | Mesh external gears of 20 and 40 teeth. The driven gear turns half as fast in reverse. |
| 2 | The driven gear turns half as fast in reverse | Add an idler. | Compare final motion. Ratio magnitude stays fixed while direction reverses. |
| 2 | If the ratio is inverted | Trace driver and driven tooth counts. | Mark one revolution on the smaller gear. |
| 3 | Ratio magnitude stays fixed while direction reverses | Put two gears on one shaft. | Rotate either. Their angular increments agree. |
| 4 | Their angular increments agree | Detect an impossible closed train. | Introduce inconsistent ratios. The responsible loop is shown. |
| 5 | The responsible loop is shown | Save the train and replay. | Compare shaft angles after a whole number of input revolutions. |

### 18.8 Workspace envelopes

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help me find everywhere this mechanism can reach. | Sweep a marked tip through its allowed travel. Reachable points stay inside computed bounds. |
| 2 | Reachable points stay inside computed bounds | Add an obstacle. | Sweep around it. Configurations in contact are distinguished. |
| 2 | If valid positions are missing | Show the sampling intervals. | Compare a coarse sweep with a finer check. |
| 3 | Configurations in contact are distinguished | Compare two linkage lengths. | Overlay envelopes. Regions gained and lost are visible. |
| 4 | Regions gained and lost are visible | Inspect a point near the boundary. | Query attainable poses. Returned tips fall within tolerance. |
| 5 | Returned tips fall within tolerance | Export the envelope with settings. | Reopen and compare units, bounds and sampling resolution. |

### 18.9 Force transmission

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help me understand where a quiet, slow linkage has poor mechanical advantage. | Apply a known static lever load. Predicted input/output force ratio matches lever arms. |
| 2 | Predicted input/output force ratio matches lever arms | Vary input angle. | Plot required effort. Its extreme aligns with the unfavorable geometry. |
| 2 | If effort grows on the wrong side | Show moment arms about the pivot. | Reverse the load direction and inspect signs. |
| 3 | Its extreme aligns with the unfavorable geometry | Add a spring load. | Compare two extensions. Force follows the stated spring model. |
| 4 | Force follows the stated spring model | Flag an undefined value at exact lockup. | Evaluate nearby poses. The singular case is identified. |
| 5 | The singular case is identified | Export a quasistatic comparison. | Check assumptions, units and selected poses. |

### 18.10 Dimension fitting

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | I want a linkage tip to pass close to a handful of design points. | Fit dimensions to a known curve sample. Fitting reduces error from a perturbed starting set. |
| 2 | Fitting reduces error from a perturbed starting set | Weight one critical point. | Increase its weight. Its residual contribution changes visibly. |
| 2 | If the fit improves by changing scale | Show target units and fixed pivots. | Refit with reference distances locked. |
| 3 | Its residual contribution changes visibly | Put limits on link lengths. | Request an infeasible point. Bounds are respected. |
| 4 | Bounds are respected | Compare two candidate mechanisms. | Overlay residuals. Branch changes remain apparent. |
| 5 | Branch changes remain apparent | Reopen the chosen solution. | Recompute target distances from its saved dimensions. |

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

### 19.2 Editing survey features

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | I want to correct the survey geometry without losing its attributes. | Move a vertex on one named parcel and inspect its boundary. Verify the changed parcel’s ID and attributes, and check the neighbor’s boundary. |
| 2 | If the opening check passes | Snap a new corner to a neighboring feature. | Measure the gap between the two coordinates. |
| 2 | If moving a corner disconnects its neighbor | Show the snapped and stored coordinates separately. | Reopen and measure the shared boundary gap. |
| 3 | The shared corner snaps precisely | Keep polygon holes intact when I edit. | Move the outer ring and inspect the inner ring. |
| 4 | The feature’s hole remains intact | Catch a self-crossing boundary. | Drag a vertex across the opposite edge and inspect the validation. |
| 5 | A self-intersection can be identified | Undo a geometry edit after updating an attribute. | Verify both operations follow the recorded edit order. |

### 19.3 Spatial queries

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Let me count sites inside a district and inspect the boundary cases. | Include a point in a polygon hole and one on an edge. Check the counts against the displayed boundary convention. |
| 2 | If the opening check passes | Let me inspect the sites included in a count. | Match each returned ID to its location. |
| 2 | If the boundary point is counted twice | Make the edge-inclusion rule visible for this query. | Evaluate interior, exterior, hole and boundary points individually. |
| 3 | Returned IDs match the map | Make boundary inclusion an explicit choice. | Compare counts for edge, interior and exterior points. |
| 4 | Boundary membership is explicit | Re-run the query after moving a site. | Compare an indexed lookup with a direct scan. |
| 5 | An edited feature updates the query | Export the selected features with their source IDs. | Reopen and count unique IDs and preserved geometry. |

### 19.4 Labels and styling

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help me make this map readable at two very different scales. | Style roads and sites and compare a dense and sparse area. Compare a road and a point with their legends at both scales. |
| 2 | If the opening check passes | Prioritize town labels over minor landmarks. | Inspect a deliberate label collision. |
| 2 | If the legend disagrees with the map | Show which rule generated this sample symbol. | Compare the symbol on the map and legend at the same scale. |
| 3 | Priority labels win the intended collision | Change line widths as I zoom. | Compare apparent widths and their legend symbols. |
| 4 | Line widths work at both scales | Keep missing attribute values recognizable. | Add an unclassified feature and inspect its symbol. |
| 5 | Unknown classes remain recognizable | Save a style for the next survey. | Apply it to a second dataset and inspect known and missing classes. |

### 19.5 Print composition

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Give me a map sheet I can hand to a field team offline. | Export at two scales and inspect a known reference distance, legend, label collisions, and clipping at the page edge. |
| 2 | If the opening check passes | Place a scale bar where it remains true. | Compare its distance against a reference at the map location. |
| 2 | If the printed scale is wrong | Check ground scale at the map location and intended paper size. | Measure one known span on the exported proof. |
| 3 | The scale bar checks out | Fit a second inset without changing the main extent. | Compare landmark positions in both frames. |
| 4 | The inset leaves the main map fixed | Help me catch clipped labels before printing. | Inspect labels crossing each page margin. |
| 5 | Edge labels fit the sheet | Export a second page size with the same ground scale. | Measure a reference span in both proofs. |

### 19.6 Raster terrain analysis

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help me read terrain from a local elevation grid. | Load an inclined plane. The computed slope is spatially uniform away from edges. |
| 2 | The computed slope is spatially uniform away from edges | Show aspect as well as slope. | Rotate the ramp. Downhill direction rotates correspondingly. |
| 2 | If slopes vary with display zoom | Compute from physical grid spacing. | Compare two zoom levels over the same cells. |
| 3 | Downhill direction rotates correspondingly | Keep missing elevations unknown. | Punch a hole. The void is distinguished from sea level. |
| 4 | The void is distinguished from sea level | Derive contours at fixed intervals. | Intersect the plane. Contour spacing is uniform. |
| 5 | Contour spacing is uniform | Export the analysis grid. | Compare georeferencing, units and sampled values. |

### 19.7 Network routing

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help me plan a path along a surveyed trail network. | Build a diamond with known edge lengths. The lower-cost route is selected. |
| 2 | The lower-cost route is selected | Respect one-way sections. | Reverse the request. The return route follows valid directions. |
| 2 | If the route jumps between nearby paths | Show actual connected nodes. | Cross two unsplit edges and test reachability. |
| 3 | The return route follows valid directions | Close a trail temporarily. | Recalculate. The closed edge is excluded. |
| 4 | The closed edge is excluded | Price steep climbs differently. | Raise uphill cost. The alternative route becomes competitive. |
| 5 | The alternative route becomes competitive | Save the route sheet. | Sum segment distances and compare with the route total. |

### 19.8 Field data reconciliation

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help me bring two offline survey edits back to the master map. | Edit different features in two copies. Both changes appear on merge. |
| 2 | Both changes appear on merge | Resolve a conflicting vertex move. | Compare both geometries. The selected one is explicit. |
| 2 | If a feature gets duplicated | Show the source feature IDs. | Merge a geometry move against a name edit. |
| 3 | The selected one is explicit | Keep survey accuracy per observation. | Combine two readings. Neither provenance record disappears. |
| 4 | Neither provenance record disappears | Accept only reviewed edits. | Reject a change. The master remains as before for that feature. |
| 5 | The master remains as before for that feature | Reimport the same field package. | Confirm idempotence and audit the decision log. |

### 19.9 Tile package generation

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | I need a navigable offline map for an area with poor connectivity. | Package a small extent at two zooms. Both levels display without network access. |
| 2 | Both levels display without network access | Control label density by zoom. | Inspect a town at both levels. The chosen classes change as specified. |
| 2 | If a border tile is blank | Show its extent and row convention. | Compare adjacent tiles across the seam. |
| 3 | The chosen classes change as specified | Limit the package footprint. | Apply a boundary polygon. Unnecessary tiles are identifiable. |
| 4 | Unnecessary tiles are identifiable | Update a changed road. | Compare tile hashes. Affected tiles refresh. |
| 5 | Affected tiles refresh | Open the bundle on a clean device. | Verify metadata, bounds and cross-tile navigation. |

### 19.10 Temporal mapping

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help me see how a district changed over time. | Load three dated boundaries. Moving the time cursor selects the intended version. |
| 2 | Moving the time cursor selects the intended version | Animate observations with irregular dates. | Step between events. Order follows absolute time. |
| 2 | If two revisions show at the handover | Show interval endpoint rules. | Test exactly before, at and after the transition. |
| 3 | Order follows absolute time | Compare two dates side by side. | Lock extent. A landmark occupies matching screen positions. |
| 4 | A landmark occupies matching screen positions | Include undated records deliberately. | Toggle their visibility. Dated counts stay stable. |
| 5 | Dated counts stay stable | Export a time series of map sheets. | Compare labels, dates and extents on the first and final sheets. |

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

### 20.2 Rooms and quantities

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | I want to know how much usable space the plan contains. | Enclose a rectangular room of known internal dimensions and check its area. Compare reported square units with inside length times inside width. |
| 2 | If the opening check passes | Split the room with a partition. | Compare the two inner areas with measured geometry. |
| 2 | If one closed room reports no area | Show me the first open segment in its boundary. | Close one deliberate gap and compare area with the rectangle dimensions. |
| 3 | Both resulting areas agree with their geometry | Help me find a tiny opening that prevents a room closing. | Introduce one gap and locate its boundary. |
| 4 | Small enclosure gaps are identifiable | Keep the room name when a wall moves. | Resize and check ID, label and recalculated area. |
| 5 | The room retains its identity | Export a room schedule. | Match each ID and area to the plan. |

### 20.3 Levels and sections

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | I want to raise the second floor and see what follows it. | Attach one opening to a level and another to an absolute height. Raise the level and inspect both in plan and section. |
| 2 | If the opening check passes | Tie a wall top to the level above. | Raise the level and measure wall height. |
| 2 | If raising a level moves a fixed-height opening | Show whether that opening follows a level or an absolute elevation. | Compare a relative and absolute fixture after the same level edit. |
| 3 | The wall follows its upper level | Let me offset one opening from its level. | Change the level and inspect its relative and absolute heights. |
| 4 | The opening offset behaves correctly | Move a section line past a window. | Compare the cut and projected geometry. |
| 5 | The section changes at the right location | Reopen at the same section position. | Verify section plane, visible levels and hosted openings. |

### 20.4 Revisions and design options

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | I want to compare two layouts before committing to either. | Branch a floor layout and move one wall in the alternate. Switch between options and verify only the alternate contains the moved wall. |
| 2 | If the opening check passes | Distinguish added and removed openings. | Make one substitution and inspect the comparison. |
| 2 | If an alternate changes the base layout | Show which objects are shared and which are option-specific. | Move an alternate-only wall and compare both plan outlines. |
| 3 | Each option shows the intended changes | Keep shared type definitions deliberate. | Change a door type and check both options’ resulting instances. |
| 4 | Shared type changes are understood | Let me promote just the alternate layout. | Verify active rooms, walls and schedules agree. |
| 5 | The preferred layout has been chosen | Save a revision snapshot for discussion. | Reopen it after another edit and compare the prior option. |

### 20.5 Schedules and exchange

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | I need drawings and a door list that tell the same story. | Duplicate a type, rename an instance, and export plans and schedules. Match counts, IDs, dimensions, and unit conversions. |
| 2 | If the opening check passes | List each physical door exactly once. | Count mirrored or copied instances by ID. |
| 2 | If the schedule double-counts a door | Trace the two rows back to their physical instances. | Compare IDs and counts against a marked plan. |
| 3 | Each physical door appears once | Change units for the handoff. | Compare a known opening across metric and imperial exports. |
| 4 | Unit conversion is correct | Flag a scheduled item missing from its plan view. | Hide one instance and inspect the discrepancy explanation. |
| 5 | Plan and schedule discrepancies can be inspected | Deliver a revised sheet and schedule together. | Match revision IDs, door counts and opening dimensions. |

### 20.6 Stairs and ramps

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help me connect two floors with a stair that fits its opening. | Span a known floor height. The sum of risers reaches the landing. |
| 2 | The sum of risers reaches the landing | Try an intermediate landing. | Measure both flights. Their rises add to the level difference. |
| 2 | If the final riser is different unexpectedly | Show rounding across the full flight. | Compare every riser and total rise. |
| 3 | Their rises add to the level difference | Move the upper floor. | Rebuild the stair. The top remains attached. |
| 4 | The top remains attached | Inspect head clearance in section. | Lower an obstacle. The reduced clearance is visible. |
| 5 | The reduced clearance is visible | Print plan and section together. | Match tread count, direction arrow and top elevation. |

### 20.7 Structural grids

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help me coordinate columns on a shared set of building axes. | Place a column at a grid crossing. Its location follows both axes. |
| 2 | Its location follows both axes | Create a nonuniform bay. | Measure adjacent grid spacings. Only the intended bay changes. |
| 2 | If columns move with only one axis | Show the two grid references. | Shift each axis independently. |
| 3 | Only the intended bay changes | Repeat a column between levels. | Inspect references. Each instance has an identifiable level. |
| 4 | Each instance has an identifiable level | Rename a grid globally. | Compare plan and section tags. They show the same new label. |
| 5 | They show the same new label | Export the grid schedule. | Check axis locations and column IDs against the model. |

### 20.8 Linked models and clashes

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help an architect review a services model against the building. | Link a marked duct through a wall. The crossing is located in model space. |
| 2 | The crossing is located in model space | Distinguish touching from penetration. | Offset the duct slightly. Clash status follows tolerance. |
| 2 | If everything clashes after linking | Show the coordination transform. | Align three shared reference points before testing. |
| 3 | Clash status follows tolerance | Group repeated instances of one issue. | Inspect grouped reports. No physical intersection is lost. |
| 4 | No physical intersection is lost | Track an issue after the link is revised. | Move the duct clear. Its old issue becomes resolved. |
| 5 | Its old issue becomes resolved | Send a viewpoint for review. | Reopen it and locate the same geometry and model revisions. |

### 20.9 Construction phases

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | I want demolition and new work to read clearly on drawings. | Mark one wall existing and one demolished. Their visibility follows the selected phase. |
| 2 | Their visibility follows the selected phase | Add a replacement opening. | Inspect both phases. The new cut begins at its assigned phase. |
| 2 | If demolition removes the wall from all drawings | Preserve its earlier lifecycle state. | Compare before and after phases. |
| 3 | The new cut begins at its assigned phase | Schedule work by phase. | Compare totals. Objects count once under the chosen rule. |
| 4 | Objects count once under the chosen rule | Show temporary construction. | Set start and end phases. It appears only during that interval. |
| 5 | It appears only during that interval | Export phased sheets. | Compare line styles, legend and quantities against the model. |

### 20.10 Model issue exchange

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help two reviewers discuss changes at the same location in a building. | Attach an issue to a door and camera view. Reopening points to the right door. |
| 2 | Reopening points to the right door | Assign and resolve an issue. | Inspect history. Author and decision are preserved. |
| 2 | If an issue follows the wrong door | Show instance and model revision IDs. | Swap identical-looking instances and revisit both. |
| 3 | Author and decision are preserved | Carry an issue through a model move. | Reopen the viewpoint. Its referenced element is identifiable. |
| 4 | Its referenced element is identifiable | Merge independent review notes. | Import both packets. Neither note overwrites its sibling. |
| 5 | Neither note overwrites its sibling | Deliver a revision register. | Compare issue state, linked objects and referenced drawing revisions. |
