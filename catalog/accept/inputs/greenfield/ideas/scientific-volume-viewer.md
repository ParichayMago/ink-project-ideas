# scientific-volume-viewer — Scientific volume viewer

## Persona

Scientific imaging researcher who tests changes on a small, repeatable example before asking for more.

## Stack

- Language: C++
- Build: cmake -S . -B build && cmake --build build
- Test: ctest --test-dir build --output-on-failure
- Marker: CMakeLists.txt
- Starter: Start with a CMake C++ executable and a CTest smoke test that prints the project name and a local smoke check.

## Product thinking

I work as a scientific imaging researcher and need this tool for my local workflow. A researcher explores large 3D image stacks, measures structures, and revisits annotated regions. Out-of-core data, anisotropic spacing, reslicing, level of detail, and annotation coordinates require one physical reference frame.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Orthogonal slices** (add) | Help me locate the same feature in three views of a volume. | Crosshair the center and measure its physical diameter on each axis. Final exercise: Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — all three views mark that voxel, the physical cursor stays on target, and the reported distance equals its spacing. | Load a synthetic sphere with known center and unequal voxel spacing. | See S1 | None new |
| 2 | **Intensity and channels** (add) | I want to see weak structures without losing track of what the underlying voxels contain. | Sample overlap and single-channel regions and verify channel intensities stay independently identifiable. Final exercise: Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — each channel uses its own mapping, the other retains its contrast, and both saved windows return. | Load a synthetic two-channel volume with overlapping bright cubes. | See S2 | None new |
| 3 | **Large-volume navigation** (optimise) | I want to zoom from the full specimen into a tiny region without losing my place. | Compare landmarks between levels and inspect cache behavior on a repeat visit. Final exercise: Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — missing data is distinguishable from zero intensity, its data still displays, and its marked voxel becomes visible. | Load a tiled pyramid larger than the configured memory budget. | See S3 | None new |
| 4 | **Region labeling** (add) | Help me outline two nearby structures and keep the labels separate. | Compare each label’s voxel count with its known object and inspect the gap between them. Final exercise: Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — their identities remain distinct, only the active label changes as specified, and voxel counts agree with the edited masks. | Paint two disjoint objects in a known binary phantom. | See S4 | None new |
| 5 | **Measured annotations** (add) | Let me save a region and hand its measurements to another researcher. | Compare physical bounds and volume with analytical values. Final exercise: Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — the reading matches physical spacing, measured length stays fixed, and the new length matches the revised coordinates. | Annotate a synthetic cuboid, crop the dataset and reopen annotations in the registered frame. | See S5 | None new |
| 6 | **Oblique reslicing** (add) | Let me follow a structure that runs diagonally through the volume. | Its centerline remains visible along the chosen plane. Final exercise: Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — all three centers appear on it, marker intensities change as expected, and the three centers coincide again. | Cut a synthetic diagonal tube. | See S6 | None new |
| 7 | **Volume rendering** (add) | Help me see the shape inside the stack without losing quantitative context. | Changing opacity reveals their expected nesting. Final exercise: Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — only that material disappears, the hidden material remains absent, and the same structures reappear at their original locations. | Render concentric synthetic objects. | See S7 | None new |
| 8 | **Time-series volumes** (add) | Help me follow a known object through a sequence of 3D frames. | Its measured center follows the supplied trajectory. Final exercise: Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — its trace peaks on the marked frames, the same peaks appear in reverse order, and the trace remains tied to the selected physical point. | Load a moving synthetic sphere. | See S8 | None new |
| 9 | **Volume registration** (add) | Help me align two scans of the same phantom. | Corresponding landmarks align after registration. Final exercise: Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — the aligned landmarks coincide, its residual is recorded separately, and the recovered transform changes accordingly. | Move a copy by a known rigid transform. | See S9 | None new |
| 10 | **Surface extraction** (add) | Help me turn a labeled region into a measurable surface model. | Extent and orientation agree with voxel calibration. Final exercise: Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — the interior boundary is identifiable, the surface responds while the cavity remains, and its two wall intersections match the source mask. | Extract a synthetic cube’s boundary. | See S10 | None new |

## Session plans

### S1 — Orthogonal slices (add)

**Turn-1 intent:** Help me locate the same feature in three views of a volume.

**Fixtures:** Load a synthetic sphere with known center and unequal voxel spacing.

**Hidden checks:** Crosshair the center and measure its physical diameter on each axis. Final exercise: Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — all three views mark that voxel, the physical cursor stays on target, and the reported distance equals its spacing.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Link the three crosshairs to one physical location. | Inspect center coordinates after changing each view. |
| If the three crosshairs disagree | Show the physical coordinate behind each displayed slice. | Center on a known voxel in an anisotropic volume and compare all three planes. |
| The crosshairs agree in physical space | Handle unequal voxel spacing on the ruler. | Measure a known physical length along all axes. |
| The ruler accounts for anisotropy | Tell me which way each slice is facing. | Inspect asymmetric left/right markers after reorientation. |
| Orientation labels identify the asymmetric landmarks | Reopen the same spot in the volume. | Compare world coordinates and orientation. |
| The turn-five check passes | Can slices share a cursor in physical space? | Click a bright voxel in an anisotropic phantom. All three views mark that voxel. |
| All three views mark that voxel | Now I’d like to reverse one displayed axis. | Reverse one displayed axis. The physical cursor stays on target. |
| If the turn-six result differs | Can we trace what happens when we click a bright voxel in an anisotropic phantom? I expected this result — all three views mark that voxel. | Capture the failing case, then repeat it once after the change. Confirm that all three views mark that voxel. |
| The physical cursor stays on target | Now help me step one thick slice. | Step one thick slice. The reported distance equals its spacing. |
| The reported distance equals its spacing | Can we keep the turn-three example working when we step one thick slice? Give me a repeatable check for both. | On the earlier fixture, repeat the turn-three check. Measure a known physical length along all axes. Then use the newer fixture to step one thick slice and confirm that the reported distance equals its spacing. |
| Both the earlier workflow and the turn-eight case pass | Give me a phantom landmark visible in all three physical slice planes. | Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — all three views mark that voxel, the physical cursor stays on target, and the reported distance equals its spacing. |

### S2 — Intensity and channels (add)

**Turn-1 intent:** I want to see weak structures without losing track of what the underlying voxels contain.

**Fixtures:** Load a synthetic two-channel volume with overlapping bright cubes.

**Hidden checks:** Sample overlap and single-channel regions and verify channel intensities stay independently identifiable. Final exercise: Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — each channel uses its own mapping, the other retains its contrast, and both saved windows return.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Adjust the window on one channel only. | Compare numeric samples and display values in both. |
| If changing one channel alters another’s measurement | Keep display mapping separate from raw voxel values. | Inspect both channels at an overlap voxel before and after adjustment. |
| Windowing affects only the selected channel | Change the blend order at a known overlap. | Inspect the composite pixel under the selected blending rule. |
| Blend order gives a predictable pixel | Display clipped intensities explicitly. | Use a known ramp and identify values above the viewing window. |
| Display clipping is visible separately from the stored values | Save the channel view as a preset. | Apply to a second matching volume and inspect window and color assignments. |
| The turn-five check passes | Can channels keep independent display windows? | Assign different windows to two channels. Each channel uses its own mapping. |
| Each channel uses its own mapping | What happens if we disable the brighter channel? | Disable the brighter channel. The other retains its contrast. |
| If the turn-six result differs | Can we trace what happens when we assign different windows to two channels? I expected this result — each channel uses its own mapping. | Keep the original input and rerun the smallest failing step after the repair. Confirm that each channel uses its own mapping. |
| The other retains its contrast | Can we restore both after reopening? | Restore both after reopening. Both saved windows return. |
| Both saved windows return | Let’s keep a regression for the turn-four change alongside this case. It should catch a change where we restore both after reopening and lose the expected result. | On the earlier fixture, repeat the turn-four check. Use a known ramp and identify values above the viewing window. Then use the newer fixture to restore both after reopening and confirm that both saved windows return. |
| Both the earlier workflow and the turn-eight case pass | Show the two channel windows on the saved composite. | Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — each channel uses its own mapping, the other retains its contrast, and both saved windows return. |

### S3 — Large-volume navigation (optimise)

**Turn-1 intent:** I want to zoom from the full specimen into a tiny region without losing my place.

**Fixtures:** Load a tiled pyramid larger than the configured memory budget.

**Hidden checks:** Compare landmarks between levels and inspect cache behavior on a repeat visit. Final exercise: Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — missing data is distinguishable from zero intensity, its data still displays, and its marked voxel becomes visible.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Show when a coarse tile is standing in for detail. | Pause zoom at a landmark and inspect the loaded resolution. |
| If a landmark jumps while detail loads | Align both pyramid levels to the same physical origin. | Pause at a marked corner and compare its position across the tile swap. |
| Preview resolution is explicit | Keep the crosshair steady when finer tiles arrive. | Compare physical coordinates before and after replacement. |
| Landmarks stay fixed when fine tiles arrive | Recover from a missing tile without showing old data. | Remove one tile in a fixture and revisit the region. |
| Missing tiles are recognizable | Repeat a navigation path under a tight cache limit. | Measure peak cache use and compare final landmark positions. |
| The turn-five check passes | Can I navigate across a missing volume chunk? | Remove one chunk from a test copy. Missing data is distinguishable from zero intensity. |
| Missing data is distinguishable from zero intensity | Help me move to an adjacent intact chunk. | Move to an adjacent intact chunk. Its data still displays. |
| If the turn-six result differs | Can we trace what happens when we remove one chunk from a test copy? I expected this result — missing data is distinguishable from zero intensity. | Record the discrepancy and retry the same steps after the fix. Confirm that missing data is distinguishable from zero intensity. |
| Its data still displays | Next I want to restore the missing chunk. | Restore the missing chunk. Its marked voxel becomes visible. |
| Its marked voxel becomes visible | Can we compare the turn-five example with what happens when we restore the missing chunk? I want to be able to repeat both on the next build. | On the earlier fixture, repeat the turn-five check. Measure peak cache use and compare final landmark positions. Then use the newer fixture to restore the missing chunk and confirm that its marked voxel becomes visible. |
| Both the earlier workflow and the turn-eight case pass | Give me a chunk-status view distinguishing absent data from a zero voxel. | Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — missing data is distinguishable from zero intensity, its data still displays, and its marked voxel becomes visible. |

### S4 — Region labeling (add)

**Turn-1 intent:** Help me outline two nearby structures and keep the labels separate.

**Fixtures:** Paint two disjoint objects in a known binary phantom.

**Hidden checks:** Compare each label’s voxel count with its known object and inspect the gap between them. Final exercise: Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — their identities remain distinct, only the active label changes as specified, and voxel counts agree with the edited masks.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Brush through multiple slices in physical units. | Compare the footprint on anisotropic axes. |
| If painted volume changes with the viewing axis | Define the brush footprint in physical coordinates. | Paint a known region on unequal-spacing axes and compare its physical dimensions. |
| The brush has the intended physical footprint | Undo a stroke that touches both labels. | Count labeled voxels before and after undo. |
| Undo restores both labels | Report label volumes with spacing accounted for. | Multiply voxel counts by physical voxel volume and compare. |
| Volume agrees with voxel count and spacing | Export the label map against the original grid. | Reopen both and inspect corner and center alignment. |
| The turn-five check passes | Can labels stay separate when they touch? | Paint two neighboring labels. Their identities remain distinct. |
| Their identities remain distinct | Can we erase one boundary voxel? | Erase one boundary voxel. Only the active label changes as specified. |
| If the turn-six result differs | Can we trace what happens when we paint two neighboring labels? I expected this result — their identities remain distinct. | Repeat the turn-six test from its starting state. Confirm that their identities remain distinct. |
| Only the active label changes as specified | I’d also like to reload the segmentation. | Reload the segmentation. Voxel counts agree with the edited masks. |
| Voxel counts agree with the edited masks | Can we keep a regression case for what happens when we reload the segmentation? I’d like it exercised alongside the opening example. | On the earlier fixture, repeat the turn-one check. Paint two disjoint objects in a known binary phantom. Compare each label’s voxel count with its known object and inspect the gap between them. Then use the newer fixture to reload the segmentation and confirm that voxel counts agree with the edited masks. |
| Both the earlier workflow and the turn-eight case pass | Give me both label masks and their post-edit voxel counts. | Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — their identities remain distinct, only the active label changes as specified, and voxel counts agree with the edited masks. |

### S5 — Measured annotations (add)

**Turn-1 intent:** Let me save a region and hand its measurements to another researcher.

**Fixtures:** Annotate a synthetic cuboid, crop the dataset and reopen annotations in the registered frame.

**Hidden checks:** Compare physical bounds and volume with analytical values. Final exercise: Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — the reading matches physical spacing, measured length stays fixed, and the new length matches the revised coordinates.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Give each measurement its coordinate frame. | Reopen a rotated copy and check a known landmark. |
| If a crop shifts saved measurements | Carry the crop’s physical offset into the annotation frame. | Compare the cuboid’s world bounds before and after cropping. |
| Measurement frames are explicit | Keep an annotation linked after changing display resolution. | Switch pyramid levels and compare physical bounds. |
| Changing zoom leaves physical bounds fixed | Surface a mismatch when a teammate opens the wrong dataset. | Try the same filename with different dimensions and origin. |
| A mismatched dataset is identified | Round-trip a cuboid and its units. | Compare bounds, volume and labeled axes in an independent reader. |
| The turn-five check passes | Can annotations report real distance on a diagonal? | Measure a known diagonal in a calibrated phantom. The reading matches physical spacing. |
| The reading matches physical spacing | Now I’d like to rotate the view. | Rotate the view. Measured length stays fixed. |
| If the turn-six result differs | Can we trace what happens when we measure a known diagonal in a calibrated phantom? I expected this result — the reading matches physical spacing. | Capture the failing case, then repeat it once after the change. Confirm that the reading matches physical spacing. |
| Measured length stays fixed | Now help me move one endpoint one voxel. | Move one endpoint one voxel. The new length matches the revised coordinates. |
| The new length matches the revised coordinates | Can we keep the turn-three example working when we move one endpoint one voxel? Give me a repeatable check for both. | On the earlier fixture, repeat the turn-three check. Switch pyramid levels and compare physical bounds. Then use the newer fixture to move one endpoint one voxel and confirm that the new length matches the revised coordinates. |
| Both the earlier workflow and the turn-eight case pass | Save the phantom diagonal with its endpoints and physical length. | Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — the reading matches physical spacing, measured length stays fixed, and the new length matches the revised coordinates. |

### S6 — Oblique reslicing (add)

**Turn-1 intent:** Let me follow a structure that runs diagonally through the volume.

**Fixtures:** Cut a synthetic diagonal tube.

**Hidden checks:** Its centerline remains visible along the chosen plane. Final exercise: Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — all three centers appear on it, marker intensities change as expected, and the three centers coincide again.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Its centerline remains visible along the chosen plane | Rotate around a fixed point. | Inspect its screen position. The pivot stays anchored. |
| If the slice tilts differently along unequal axes | Construct the plane in physical coordinates. | Compare known landmarks in an anisotropic phantom. |
| The pivot stays anchored | Compare interpolation choices. | Reslice a sharp labeled edge. Nearest and linear behavior are distinguishable. |
| Nearest and linear behavior are distinguishable | Set a slab thickness. | Increase thickness. The sampled physical range matches the setting. |
| The sampled physical range matches the setting | Export a reslice with calibration. | Reopen and measure the phantom’s known diameter. |
| The turn-five check passes | Can an oblique slice hit three known points? | Set a plane through three phantom markers. All three centers appear on it. |
| All three centers appear on it | What happens if we offset the plane by one physical unit? | Offset the plane by one physical unit. Marker intensities change as expected. |
| If the turn-six result differs | Can we trace what happens when we set a plane through three phantom markers? I expected this result — all three centers appear on it. | Keep the original input and rerun the smallest failing step after the repair. Confirm that all three centers appear on it. |
| Marker intensities change as expected | Can we restore the original plane? | Restore the original plane. The three centers coincide again. |
| The three centers coincide again | Let’s keep a regression for the turn-four change alongside this case. It should catch a change where we restore the original plane and lose the expected result. | On the earlier fixture, repeat the turn-four check. Increase thickness. The sampled physical range matches the setting. Then use the newer fixture to restore the original plane and confirm that the three centers coincide again. |
| Both the earlier workflow and the turn-eight case pass | Give me the oblique plane definition and the marker residuals. | Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — all three centers appear on it, marker intensities change as expected, and the three centers coincide again. |

### S7 — Volume rendering (add)

**Turn-1 intent:** Help me see the shape inside the stack without losing quantitative context.

**Fixtures:** Render concentric synthetic objects.

**Hidden checks:** Changing opacity reveals their expected nesting. Final exercise: Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — only that material disappears, the hidden material remains absent, and the same structures reappear at their original locations.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Changing opacity reveals their expected nesting | Build a transfer function from the histogram. | Move one control. The targeted intensity band changes. |
| If an inner object disappears unexpectedly | Show the sampled intensity-to-opacity mapping. | Inspect rays through a known nested fixture. |
| The targeted intensity band changes | Clip the volume spatially. | Sweep through its center. The expected cut surface is revealed. |
| The expected cut surface is revealed | Compare sampling resolutions. | Reduce the step. Image differences converge on a reference. |
| Image differences converge on a reference | Save a rendering preset. | Reopen with the same camera, transfer function and voxel spacing. |
| The turn-five check passes | Can a transfer function hide one material? | Assign zero opacity to a known intensity band. Only that material disappears. |
| Only that material disappears | Help me rotate the volume. | Rotate the volume. The hidden material remains absent. |
| If the turn-six result differs | Can we trace what happens when we assign zero opacity to a known intensity band? I expected this result — only that material disappears. | Record the discrepancy and retry the same steps after the fix. Confirm that only that material disappears. |
| The hidden material remains absent | Next I want to restore its opacity. | Restore its opacity. The same structures reappear at their original locations. |
| The same structures reappear at their original locations | Can we compare the turn-five example with what happens when we restore its opacity? I want to be able to repeat both on the next build. | On the earlier fixture, repeat the turn-five check. Reopen with the same camera, transfer function and voxel spacing. Then use the newer fixture to restore its opacity and confirm that the same structures reappear at their original locations. |
| Both the earlier workflow and the turn-eight case pass | Give me before-and-after renders with the hidden intensity band labeled. | Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — only that material disappears, the hidden material remains absent, and the same structures reappear at their original locations. |

### S8 — Time-series volumes (add)

**Turn-1 intent:** Help me follow a known object through a sequence of 3D frames.

**Fixtures:** Load a moving synthetic sphere.

**Hidden checks:** Its measured center follows the supplied trajectory. Final exercise: Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — its trace peaks on the marked frames, the same peaks appear in reverse order, and the trace remains tied to the selected physical point.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Its measured center follows the supplied trajectory | Link playback with orthogonal views. | Scrub one time point. All views show the same instant. |
| If the time axis is treated as depth | Show the axis labels and units. | Compare the same spatial slice at two times. |
| All views show the same instant | Compare two time points. | Overlay registered frames. Motion is distinguishable from intensity change. |
| Motion is distinguishable from intensity change | Track a missing observation explicitly. | Remove one frame. Interpolation or a gap is labeled. |
| Interpolation or a gap is labeled | Export a trajectory table. | Compare physical positions and timestamps with the generated truth. |
| The turn-five check passes | Let me follow one voxel through time. | Select a blinking point in a time phantom. Its trace peaks on the marked frames. |
| Its trace peaks on the marked frames | Can we reverse playback? | Reverse playback. The same peaks appear in reverse order. |
| If the turn-six result differs | Can we trace what happens when we select a blinking point in a time phantom? I expected this result — its trace peaks on the marked frames. | Repeat the turn-six test from its starting state. Confirm that its trace peaks on the marked frames. |
| The same peaks appear in reverse order | I’d also like to change the viewing plane. | Change the viewing plane. The trace remains tied to the selected physical point. |
| The trace remains tied to the selected physical point | Can we keep a regression case for what happens when we change the viewing plane? I’d like it exercised alongside the opening example. | On the earlier fixture, repeat the turn-one check. Load a moving synthetic sphere. Its measured center follows the supplied trajectory. Then use the newer fixture to change the viewing plane and confirm that the trace remains tied to the selected physical point. |
| Both the earlier workflow and the turn-eight case pass | Plot the blinking voxel at its physical coordinate across all frames. | Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — its trace peaks on the marked frames, the same peaks appear in reverse order, and the trace remains tied to the selected physical point. |

### S9 — Volume registration (add)

**Turn-1 intent:** Help me align two scans of the same phantom.

**Fixtures:** Move a copy by a known rigid transform.

**Hidden checks:** Corresponding landmarks align after registration. Final exercise: Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — the aligned landmarks coincide, its residual is recorded separately, and the recovered transform changes accordingly.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Corresponding landmarks align after registration | Use manually chosen landmarks. | Inspect residuals. One misplaced point is identifiable. |
| If the transform runs backward | Show moving and fixed frames. | Apply the estimated transform and its inverse to a labeled corner. |
| One misplaced point is identifiable | Refine against image content. | Compare pre/post alignment. The selected metric improves on a held-out landmark. |
| The selected metric improves on a held-out landmark | Keep original voxel values intact. | Toggle the registered view. The source volume is unchanged. |
| The source volume is unchanged | Save the transform separately. | Apply it in a clean project and compare landmark positions. |
| The turn-five check passes | Can I validate registration on unused markers? | Align two synthetic volumes using three markers. The aligned landmarks coincide. |
| The aligned landmarks coincide | Now I’d like to measure a fourth independent marker. | Measure a fourth independent marker. Its residual is recorded separately. |
| If the turn-six result differs | Can we trace what happens when we align two synthetic volumes using three markers? I expected this result — the aligned landmarks coincide. | Capture the failing case, then repeat it once after the change. Confirm that the aligned landmarks coincide. |
| Its residual is recorded separately | Now help me add a known translation to the moving volume. | Add a known translation to the moving volume. The recovered transform changes accordingly. |
| The recovered transform changes accordingly | Can we keep the turn-three example working when we add a known translation to the moving volume? Give me a repeatable check for both. | On the earlier fixture, repeat the turn-three check. Compare pre/post alignment. The selected metric improves on a held-out landmark. Then use the newer fixture to add a known translation to the moving volume and confirm that the recovered transform changes accordingly. |
| Both the earlier workflow and the turn-eight case pass | Give me a registration report separating fitted and held-out landmarks. | Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — the aligned landmarks coincide, its residual is recorded separately, and the recovered transform changes accordingly. |

### S10 — Surface extraction (add)

**Turn-1 intent:** Help me turn a labeled region into a measurable surface model.

**Fixtures:** Extract a synthetic cube’s boundary.

**Hidden checks:** Extent and orientation agree with voxel calibration. Final exercise: Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — the interior boundary is identifiable, the surface responds while the cavity remains, and its two wall intersections match the source mask.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Extent and orientation agree with voxel calibration | Handle disconnected regions. | Extract two components. Each has an independent identity. |
| If the surface comes out inside-out | Display normals against the labeled interior. | Check six cube faces from known directions. |
| Each has an independent identity | Smooth without erasing small parts. | Compare before and after. Component loss is reported. |
| Component loss is reported | Reduce polygon count. | Inspect geometry error. Deviation stays within the chosen tolerance. |
| Deviation stays within the chosen tolerance | Export and remeasure the surface. | Check units, bounding box and component count independently. |
| The turn-five check passes | Can a surface preserve a known cavity? | Extract an isosurface from a hollow phantom. The interior boundary is identifiable. |
| The interior boundary is identifiable | What happens if we change the threshold within the shell band? | Change the threshold within the shell band. The surface responds while the cavity remains. |
| If the turn-six result differs | Can we trace what happens when we extract an isosurface from a hollow phantom? I expected this result — the interior boundary is identifiable. | Keep the original input and rerun the smallest failing step after the repair. Confirm that the interior boundary is identifiable. |
| The surface responds while the cavity remains | Can we sample a section through the exported mesh? | Sample a section through the exported mesh. Its two wall intersections match the source mask. |
| Its two wall intersections match the source mask | Let’s keep a regression for the turn-four change alongside this case. It should catch a change where we sample a section through the exported mesh and lose the expected result. | On the earlier fixture, repeat the turn-four check. Inspect geometry error. Deviation stays within the chosen tolerance. Then use the newer fixture to sample a section through the exported mesh and confirm that its two wall intersections match the source mask. |
| Both the earlier workflow and the turn-eight case pass | Overlay one exported mesh section on the original hollow mask. | Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — the interior boundary is identifiable, the surface responds while the cavity remains, and its two wall intersections match the source mask. |

[Source idea](https://github.com/ParichayMago/ink-project-ideas/blob/main/large-projects/simulation.md#48-scientific-volume-viewer)
