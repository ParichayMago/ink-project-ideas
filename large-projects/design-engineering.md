# Design, CAD, and fabrication

[Browse all 50 projects](README.md)

## 11. Parametric solid modeler

A designer edits dimensions and rebuilds a part with its feature history intact.

**Engineering depth.** Sketch solving, geometric tolerances, topology changes, and downstream references must survive edits.

| Milestone | Example opening prompt | What to check after the response |
| --- | --- | --- |
| 1. Constrained sketch | Let me draw a bracket profile and change its width by typing a dimension. | Constrain parallel sides and a hole center. Vary the width and inspect which freedoms remain and which dimensions stay fixed. |
| 2. Feature history | Punch two holes through the bracket and let me revise the original sketch. | Add a hole and fillet, change the base dimension, and inspect regenerated faces, hole depth, and any failed references. |
| 3. Interchange | Send this part to another CAD tool at the exact size I designed. | Export a known solid and reimport independently. Compare units, hole centers, watertightness, and volume within a stated tolerance. |

## 12. Filament 3D-print slicer

A maker turns solid models into inspectable, layer-by-layer toolpaths.

**Engineering depth.** Robust polygon operations, thin walls, variable layers, support generation, and motion planning interact.

| Milestone | Example opening prompt | What to check after the response |
| --- | --- | --- |
| 1. Layer geometry | Show me what this hollow part looks like one slice at a time. | Slice a box with a through-hole. At several heights count contour loops and compare dimensions with the input. |
| 2. Deposition paths | I want to see what actually gets filled around thin walls and holes. | Slice a thin-wall coupon. Inspect perimeter and infill coverage and verify no extrusion crosses the through-hole. |
| 3. Toolpath export | Let me compare two slicing profiles before using a printer. | Render both exports in an independent toolpath viewer. Check travel versus extrusion, the bounding box, and material estimates using the same filament diameter. |

## 13. PCB layout editor

An electronics designer places parts, routes nets, and hands off manufacturing files.

**Engineering depth.** Geometric clearance, connectivity, copper pours, layer changes, and manufacturing interchange must agree.

| Milestone | Example opening prompt | What to check after the response |
| --- | --- | --- |
| 1. Board and netlist | Place these connectors on a small board and show what still needs wiring. | Give two footprints identically numbered pins on different components. Verify net identity survives rotation and a save/reopen. |
| 2. Routing and rules | Help me route a pair of nets through a crowded corner. | Introduce one disconnect, one clearance violation, and a valid via to a second layer. Check the reported locations against the fixture. |
| 3. Fabrication output | I need to inspect what the board house will actually receive. | Open copper and drill exports in an independent viewer. Check a known hole offset, layer mirroring, board outline, and units. |

## 14. Analog circuit simulator

A student draws low-voltage circuits and compares their behavior over time and frequency.

**Engineering depth.** Matrix conditioning, nonlinear device models, adaptive stepping, and convergence diagnostics make numerical behavior visible.

| Milestone | Example opening prompt | What to check after the response |
| --- | --- | --- |
| 1. DC operating point | Let me draw a little divider and probe any node. | Drive two equal resistors in series from 1 V. Expect 0.5 V at the midpoint. Disconnect the reference and inspect the diagnostic. |
| 2. Transient solver | Show me how a capacitor charges after I flip the input. | For an ideal RC step, inspect voltage at one time constant, about 63.2% of the step. Halve the maximum step and compare convergence. |
| 3. AC analysis | I want to compare the measured and predicted cutoff across component changes. | Sweep a first-order RC low-pass. Check the approximately −3 dB point against 1/(2πRC) before and after doubling C. |

## 15. Digital logic simulator and waveform viewer

A student builds clocked circuits and traces a wrong output back through logic.

**Engineering depth.** Event scheduling, four-state values, simultaneous updates, and hierarchical tracing demand precise semantics.

| Milestone | Example opening prompt | What to check after the response |
| --- | --- | --- |
| 1. Combinational logic | Let me wire up a small adder and inspect its signals. | Enumerate every pair of two-bit inputs against integer addition. Leave an input undriven and inspect the documented unknown state. |
| 2. Clocked logic | I need to see what registers sampled on the same edge. | Connect two registers in series. Verify a value takes two active edges to traverse them regardless of component construction order. |
| 3. Trace debugging | Help me find the first cycle where this counter diverges. | Reset on a known edge, compare against an expected trace, and export/reopen the waveform. Check the first mismatching timestamp and hierarchical signal name. |

## 16. Digital sculpting studio

A sculptor shapes dense meshes using pressure-sensitive brushes and local refinements.

**Engineering depth.** Dynamic topology, surface sampling, symmetry, undo memory, and multiresolution detail can conflict.

| Milestone | Example opening prompt | What to check after the response |
| --- | --- | --- |
| 1. Brush a surface | Give me clay I can push and smooth with a stylus. | Replay a recorded stroke with varying pressure twice. Compare the affected region and verify zero pressure leaves vertices unmoved. |
| 2. Local detail | I want a sharp crease on one cheek without making the whole model heavier. | Refine under the brush, inspect triangle density inside and outside it, and check open boundaries or seams after undo. |
| 3. Multiresolution work | Let me reshape the silhouette and keep the pores I sculpted earlier. | Change a coarse shape, return to the fine level, save/reopen, and compare local detail placement and silhouette with a reference. |

## 17. Garment pattern CAD

A pattern maker drafts, grades, and tiles sewing patterns for different sizes.

**Engineering depth.** Curve offsets, sewn-edge matching, grading rules, and physical print scale make edits interdependent.

| Milestone | Example opening prompt | What to check after the response |
| --- | --- | --- |
| 1. Draft a block | Let me draft a bodice from measurements and inspect the sewn edges. | Draft a simple measured outline. Change one width and check edge lengths, mirrored pieces, and a fixed reference point. |
| 2. Grade and true | Add another size and help me find seams that will no longer match. | Set a known grading rule and intentionally mismatch a side seam. Compare sewn lengths with any specified ease and check notch placement. |
| 3. Tile a pattern | I need to tape this together from ordinary paper at the right scale. | Reconstruct a two-page seam on a printed or measured PDF proof. Verify the scale square, registration marks, and curve continuity. |

## 18. Linkage design simulator

A mechanism designer explores how planar linkages move, lock, and trace paths.

**Engineering depth.** Closed-chain constraints, multiple assembly configurations, singularities, and continuous motion resist simple animation.

| Milestone | Example opening prompt | What to check after the response |
| --- | --- | --- |
| 1. Assemble a linkage | Let me pin a four-bar together and drag it around. | Measure link lengths throughout a drag. Attempt an impossible configuration and inspect the last valid state. |
| 2. Drive and trace | Turn the input crank and show where a point on the coupler goes. | Run one revolution on a crank-rocker fixture. Compare start/end positions, fixed pivots, and traversal continuity. |
| 3. Explore near lockup | I want to know why a small dimension edit makes the motion jump. | Approach a known toggle configuration from both sides. Inspect the warning and assembly configuration, then undo the edit and replay. |

## 19. Offline GIS and map composer

A cartographer combines local datasets into maps with defensible distances and print layouts.

**Engineering depth.** Coordinate transforms, dateline crossings, spatial indexing, generalization, and labels introduce subtle errors.

| Milestone | Example opening prompt | What to check after the response |
| --- | --- | --- |
| 1. Layer alignment | These two surveys use different coordinate systems. Help me put them on one map. | Load two representations of the same three landmarks. Check coincidence against a stated tolerance and inspect units. |
| 2. Spatial queries | Let me count sites inside a district and inspect the boundary cases. | Include a point in a polygon hole and one on an edge. Check the counts against the displayed boundary convention. |
| 3. Print composition | Give me a map sheet I can hand to a field team offline. | Export at two scales and inspect a known reference distance, legend, label collisions, and clipping at the page edge. |

## 20. Building information modeler

An architect maintains a small building model whose plans, sections, and schedules update together.

**Engineering depth.** Parametric joins, level-relative objects, section geometry, and stable quantities must survive remodeling.

| Milestone | Example opening prompt | What to check after the response |
| --- | --- | --- |
| 1. Walls and openings | Let me lay out two rooms and cut a shared doorway. | Move the door along the wall. Check both room views and confirm the cut is present in a section through the new position. |
| 2. Levels and sections | I want to raise the second floor and see what follows it. | Attach one opening to a level and another to an absolute height. Raise the level and inspect both in plan and section. |
| 3. Schedules and exchange | I need drawings and a door list that tell the same story. | Duplicate a type, rename an instance, and export plans and schedules. Match counts, IDs, dimensions, and unit conversions. |
