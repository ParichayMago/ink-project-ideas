# Design, CAD, and fabrication

[Browse all 50 projects](README.md) · [How to choose a follow-up](README.md#using-a-milestone)

## 11. Parametric solid modeler

A designer edits dimensions and rebuilds a part with its feature history intact.

**Engineering depth.** Sketch solving, geometric tolerances, topology changes, and downstream references must survive edits.

**Milestones** — [Constrained sketch](#111-constrained-sketch) · [Profiles and extrusions](#112-profiles-and-extrusions) · [Feature history](#113-feature-history) · [Repeated components](#114-repeated-components) · [Interchange](#115-interchange)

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

## 12. Filament 3D-print slicer

A maker turns solid models into inspectable, layer-by-layer toolpaths.

**Engineering depth.** Robust polygon operations, thin walls, variable layers, support generation, and motion planning interact.

**Milestones** — [Layer geometry](#121-layer-geometry) · [Shells and bridges](#122-shells-and-bridges) · [Deposition paths](#123-deposition-paths) · [Layer inspection](#124-layer-inspection) · [Toolpath export](#125-toolpath-export)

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

## 13. PCB layout editor

An electronics designer places parts, routes nets, and hands off manufacturing files.

**Engineering depth.** Geometric clearance, connectivity, copper pours, layer changes, and manufacturing interchange must agree.

**Milestones** — [Board and netlist](#131-board-and-netlist) · [Footprints and libraries](#132-footprints-and-libraries) · [Routing and rules](#133-routing-and-rules) · [Board outline and keepouts](#134-board-outline-and-keepouts) · [Fabrication output](#135-fabrication-output)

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

## 14. Analog circuit simulator

A student draws low-voltage circuits and compares their behavior over time and frequency.

**Engineering depth.** Matrix conditioning, nonlinear device models, adaptive stepping, and convergence diagnostics make numerical behavior visible.

**Milestones** — [DC operating point](#141-dc-operating-point) · [Model library](#142-model-library) · [Transient solver](#143-transient-solver) · [Nonlinear operating points](#144-nonlinear-operating-points) · [AC analysis](#145-ac-analysis)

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

## 15. Digital logic simulator and waveform viewer

A student builds clocked circuits and traces a wrong output back through logic.

**Engineering depth.** Event scheduling, four-state values, simultaneous updates, and hierarchical tracing demand precise semantics.

**Milestones** — [Combinational logic](#151-combinational-logic) · [Reusable circuit blocks](#152-reusable-circuit-blocks) · [Clocked logic](#153-clocked-logic) · [Testbench stimuli](#154-testbench-stimuli) · [Trace debugging](#155-trace-debugging)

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

## 16. Digital sculpting studio

A sculptor shapes dense meshes using pressure-sensitive brushes and local refinements.

**Engineering depth.** Dynamic topology, surface sampling, symmetry, undo memory, and multiresolution detail can conflict.

**Milestones** — [Brush a surface](#161-brush-a-surface) · [Brush behavior](#162-brush-behavior) · [Local detail](#163-local-detail) · [Masks and layers](#164-masks-and-layers) · [Multiresolution work](#165-multiresolution-work)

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

## 17. Garment pattern CAD

A pattern maker drafts, grades, and tiles sewing patterns for different sizes.

**Engineering depth.** Curve offsets, sewn-edge matching, grading rules, and physical print scale make edits interdependent.

**Milestones** — [Draft a block](#171-draft-a-block) · [Darts and allowances](#172-darts-and-allowances) · [Grade and true](#173-grade-and-true) · [Fabric layout](#174-fabric-layout) · [Tile a pattern](#175-tile-a-pattern)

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

## 18. Linkage design simulator

A mechanism designer explores how planar linkages move, lock, and trace paths.

**Engineering depth.** Closed-chain constraints, multiple assembly configurations, singularities, and continuous motion resist simple animation.

**Milestones** — [Assemble a linkage](#181-assemble-a-linkage) · [Assembly configurations](#182-assembly-configurations) · [Drive and trace](#183-drive-and-trace) · [Motion measurements](#184-motion-measurements) · [Explore near lockup](#185-explore-near-lockup)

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

## 19. Offline GIS and map composer

A cartographer combines local datasets into maps with defensible distances and print layouts.

**Engineering depth.** Coordinate transforms, dateline crossings, spatial indexing, generalization, and labels introduce subtle errors.

**Milestones** — [Layer alignment](#191-layer-alignment) · [Editing survey features](#192-editing-survey-features) · [Spatial queries](#193-spatial-queries) · [Labels and styling](#194-labels-and-styling) · [Print composition](#195-print-composition)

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

## 20. Building information modeler

An architect maintains a small building model whose plans, sections, and schedules update together.

**Engineering depth.** Parametric joins, level-relative objects, section geometry, and stable quantities must survive remodeling.

**Milestones** — [Walls and openings](#201-walls-and-openings) · [Rooms and quantities](#202-rooms-and-quantities) · [Levels and sections](#203-levels-and-sections) · [Revisions and design options](#204-revisions-and-design-options) · [Schedules and exchange](#205-schedules-and-exchange)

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
