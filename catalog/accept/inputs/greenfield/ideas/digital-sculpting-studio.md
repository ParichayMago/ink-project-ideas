# digital-sculpting-studio — Digital sculpting studio

## Persona

Digital sculptor who tests changes on a small, repeatable example before asking for more.

## Stack

- Language: C++
- Build: cmake -S . -B build && cmake --build build
- Test: ctest --test-dir build --output-on-failure
- Marker: CMakeLists.txt
- Starter: Start with a CMake C++ executable and a CTest smoke test that prints the project name and a local smoke check.

## Product thinking

I work as a digital sculptor and need this tool for my local workflow. A sculptor shapes dense meshes using pressure-sensitive brushes and local refinements. Dynamic topology, surface sampling, symmetry, undo memory, and multiresolution detail can conflict.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Brush a surface** (add) | Give me clay I can push and smooth with a stylus. | Compare the affected region and verify zero pressure leaves vertices unmoved. Final exercise: Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — the rim remains identifiable, pinned vertices stay fixed, and only released vertices can follow the stroke. | Replay a recorded stroke with varying pressure twice. | See S1 | None new |
| 2 | **Brush behavior** (add) | I want clay and smoothing brushes that feel different under the same hand motion. | Compare displacement and roughness in the marked area before and after each brush. Final exercise: Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — its depth increases, depth tapers in the opposite direction, and variation stays within the brush’s documented spacing behavior. | Replay one stroke on identical sphere copies. | See S2 | None new |
| 3 | **Local detail** (add) | I want a sharp crease on one cheek without making the whole model heavier. | Refine under the brush, inspect triangle density inside and outside it, and check open boundaries or seams after undo. Final exercise: Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — neighboring density stays stable outside the transition, no crack appears at the join, and the original patch topology returns. | Refine under the brush, inspect triangle density inside and outside it, and check open boundaries or seams after undo. | See S3 | None new |
| 4 | **Masks and layers** (add) | I want to try a bolder expression and dial it back later. | Mute the deformation and compare the marked vertices with their original positions. Final exercise: Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — both offsets appear at full weight, its displacement halves, and the other layer keeps its affected vertices. | Record one deformation separately on a marked region. | See S4 | None new |
| 5 | **Multiresolution work** (add) | Let me reshape the silhouette and keep the pores I sculpted earlier. | Change a coarse shape, return to the fine level, save/reopen, and compare local detail placement and silhouette with a reference. Final exercise: Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — its detail is visible, the crease follows the displaced surface, and the fine relief remains visible. | Change a coarse shape, return to the fine level, save/reopen, and compare local detail placement and silhouette with a reference. | See S5 | None new |
| 6 | **Retopology** (add) | Help me build a clean low-density surface over a detailed sculpt. | Its vertices stay on the reference surface. Final exercise: Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — the hole stays open, neighboring faces retain their winding, and vertices land on the intended side. | Draw a quad patch on a sphere. | See S6 | None new |
| 7 | **Surface detail baking** (add) | I want a lighter model that still shows the fine sculpted detail. | Lighting reveals it at the expected UV position. Final exercise: Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — lighting follows the ridge on both sides, its handedness is accounted for, and the seam does not reverse the apparent relief. | Bake a marked bump onto a flat low-poly patch. | See S7 | None new |
| 8 | **Surface painting** (add) | Let me add color and roughness directly onto the sculpt. | Its color sticks to the surface while rotating. Final exercise: Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — the line meets across the seam, matching stroke centers give matching colors, and earlier paint survives on both islands. | Paint a colored stroke across a marked patch. | See S8 | None new |
| 9 | **Pose tools** (add) | Help me try a new pose without losing this sculpture’s proportions. | The intended joint moves and the torso stays fixed. Final exercise: Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — anchored vertices stay fixed, the transition spans more vertices, and the unposed silhouette matches its reference. | Bend a marked limb. | See S9 | None new |
| 10 | **Scan cleanup** (add) | Help me turn a rough scan into a usable sculpt base. | Both can be located separately. Final exercise: Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — the speck is identifiable separately, the ring opening remains, and its opening stays connected through the mesh. | Open a scan with a small hole and detached speck. | See S10 | None new |

## Session plans

### S1 — Brush a surface (add)

**Turn-1 intent:** Give me clay I can push and smooth with a stylus.

**Fixtures:** Replay a recorded stroke with varying pressure twice.

**Hidden checks:** Compare the affected region and verify zero pressure leaves vertices unmoved. Final exercise: Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — the rim remains identifiable, pinned vertices stay fixed, and only released vertices can follow the stroke.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Show how pressure changes the stroke. | Replay half and full pressure along the same path. |
| If repeating a stroke gives a different footprint | Show me the sampled pressure and surface points. | Replay the same stroke against two identical sphere copies. |
| Pressure changes the stroke predictably | Mirror a stroke through the center plane. | Compare vertex displacements on paired vertices. |
| Mirrored displacements agree | Keep a masked patch untouched. | Draw across the mask edge and inspect protected vertices. |
| Masked vertices stay protected | Undo the complete stroke in one action. | Compare vertex positions with the original mesh. |
| The turn-five check passes | Can the brush respect a mesh boundary? | Stroke across an open rim. The rim remains identifiable. |
| The rim remains identifiable | Now I’d like to pin the rim. | Pin the rim. Pinned vertices stay fixed. |
| If the turn-six result differs | Can we trace what happens when we stroke across an open rim? I expected this result — the rim remains identifiable. | Capture the failing case, then repeat it once after the change. Confirm that the rim remains identifiable. |
| Pinned vertices stay fixed | Now help me release one rim vertex. | Release one rim vertex. Only released vertices can follow the stroke. |
| Only released vertices can follow the stroke | Can we keep the turn-three example working when we release one rim vertex? Give me a repeatable check for both. | On the earlier fixture, repeat the turn-three check. Compare vertex displacements on paired vertices. Then use the newer fixture to release one rim vertex and confirm that only released vertices can follow the stroke. |
| Both the earlier workflow and the turn-eight case pass | Give me a mesh patch showing which rim vertices were pinned. | Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — the rim remains identifiable, pinned vertices stay fixed, and only released vertices can follow the stroke. |

### S2 — Brush behavior (add)

**Turn-1 intent:** I want clay and smoothing brushes that feel different under the same hand motion.

**Fixtures:** Replay one stroke on identical sphere copies.

**Hidden checks:** Compare displacement and roughness in the marked area before and after each brush. Final exercise: Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — its depth increases, depth tapers in the opposite direction, and variation stays within the brush’s documented spacing behavior.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Change radius without changing peak strength. | Compare center displacement and affected area. |
| If brush size changes depth unexpectedly | Separate the radius adjustment from the peak displacement. | Measure the center and footprint of two strokes at equal pressure. |
| Radius and strength can be varied independently | Smooth a noisy ridge without flattening the whole surface. | Measure roughness on and outside the ridge. |
| Smoothing stays within the ridge | Let me invert a brush temporarily. | Reverse a short displacement and inspect the direction. |
| The inverse brush pushes the other way | Save a brush preset and try it again. | Compare footprint and strength on an untouched sphere. |
| The turn-five check passes | Let me taper a stroke by pressure. | Draw a rising-pressure line. Its depth increases. |
| Its depth increases | What happens if we reverse the pressure ramp? | Reverse the pressure ramp. Depth tapers in the opposite direction. |
| If the turn-six result differs | Can we trace what happens when we draw a rising-pressure line? I expected this result — its depth increases. | Keep the original input and rerun the smallest failing step after the repair. Confirm that its depth increases. |
| Depth tapers in the opposite direction | Can we use constant pressure? | Use constant pressure. Variation stays within the brush’s documented spacing behavior. |
| Variation stays within the brush’s documented spacing behavior | Let’s keep a regression for the turn-four change alongside this case. It should catch a change where we use constant pressure and lose the expected result. | On the earlier fixture, repeat the turn-four check. Reverse a short displacement and inspect the direction. Then use the newer fixture to use constant pressure and confirm that variation stays within the brush’s documented spacing behavior. |
| Both the earlier workflow and the turn-eight case pass | Save three pressure strokes under the same brush settings. | Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — its depth increases, depth tapers in the opposite direction, and variation stays within the brush’s documented spacing behavior. |

### S3 — Local detail (add)

**Turn-1 intent:** I want a sharp crease on one cheek without making the whole model heavier.

**Fixtures:** Refine under the brush, inspect triangle density inside and outside it, and check open boundaries or seams after undo.

**Hidden checks:** Refine under the brush, inspect triangle density inside and outside it, and check open boundaries or seams after undo. Final exercise: Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — neighboring density stays stable outside the transition, no crack appears at the join, and the original patch topology returns.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Keep triangles dense only around the crease. | Compare local and remote edge lengths. |
| If detail refinement opens a seam | Show the boundary where old faces meet the refined patch. | Count boundary edges before and after one local refinement. |
| Refinement stays local | Refine a stroke near an open boundary. | Count boundary loops before and after. |
| The nearby boundary is intact | Help me notice accidental self-overlap. | Inspect a folded fixture under the sculpting preview. |
| Any folded-over area can be inspected | Undo the refinement itself. | Compare face count and connectivity with the starting mesh. |
| The turn-five check passes | Can I refine one eyelid locally? | Subdivide a marked patch. Neighboring density stays stable outside the transition. |
| Neighboring density stays stable outside the transition | Help me brush near the border. | Brush near the border. No crack appears at the join. |
| If the turn-six result differs | Can we trace what happens when we subdivide a marked patch? I expected this result — neighboring density stays stable outside the transition. | Record the discrepancy and retry the same steps after the fix. Confirm that neighboring density stays stable outside the transition. |
| No crack appears at the join | Next I want to undo the refinement. | Undo the refinement. The original patch topology returns. |
| The original patch topology returns | Can we compare the turn-five example with what happens when we undo the refinement? I want to be able to repeat both on the next build. | On the earlier fixture, repeat the turn-five check. Compare face count and connectivity with the starting mesh. Then use the newer fixture to undo the refinement and confirm that the original patch topology returns. |
| Both the earlier workflow and the turn-eight case pass | Show the refined eyelid beside its original topology. | Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — neighboring density stays stable outside the transition, no crack appears at the join, and the original patch topology returns. |

### S4 — Masks and layers (add)

**Turn-1 intent:** I want to try a bolder expression and dial it back later.

**Fixtures:** Record one deformation separately on a marked region.

**Hidden checks:** Mute the deformation and compare the marked vertices with their original positions. Final exercise: Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — both offsets appear at full weight, its displacement halves, and the other layer keeps its affected vertices.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Fade the expression halfway. | Measure a known vertex displacement at weights 0, 0.5 and 1. |
| If fading the layer distorts unrelated areas | Limit the layer’s influence to its recorded displacement. | Compare inside and outside vertices at weights zero and one. |
| Layer weight interpolates the displacement | Protect the eyelids while editing the cheek. | Compare protected vertices before and after. |
| The eyelid stays protected | Combine two layers in a different order. | Inspect the stated combination rule on overlapping strokes. |
| Overlapping layers have a predictable result | Reopen with one layer muted. | Check visibility, weight and resulting surface. |
| The turn-five check passes | Let me blend two sculpt layers. | Offset one patch on each layer. Both offsets appear at full weight. |
| Both offsets appear at full weight | Can we halve one layer? | Halve one layer. Its displacement halves. |
| If the turn-six result differs | Can we trace what happens when we offset one patch on each layer? I expected this result — both offsets appear at full weight. | Repeat the turn-six test from its starting state. Confirm that both offsets appear at full weight. |
| Its displacement halves | I’d also like to invert the mask on that layer. | Invert the mask on that layer. The other layer keeps its affected vertices. |
| The other layer keeps its affected vertices | Can we keep a regression case for what happens when we invert the mask on that layer? I’d like it exercised alongside the opening example. | On the earlier fixture, repeat the turn-one check. Record one deformation separately on a marked region. Mute the deformation and compare the marked vertices with their original positions. Then use the newer fixture to invert the mask on that layer and confirm that the other layer keeps its affected vertices. |
| Both the earlier workflow and the turn-eight case pass | Give me a layer comparison with both masks visible. | Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — both offsets appear at full weight, its displacement halves, and the other layer keeps its affected vertices. |

### S5 — Multiresolution work (add)

**Turn-1 intent:** Let me reshape the silhouette and keep the pores I sculpted earlier.

**Fixtures:** Change a coarse shape, return to the fine level, save/reopen, and compare local detail placement and silhouette with a reference.

**Hidden checks:** Change a coarse shape, return to the fine level, save/reopen, and compare local detail placement and silhouette with a reference. Final exercise: Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — its detail is visible, the crease follows the displaced surface, and the fine relief remains visible.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Keep the low-resolution silhouette editable. | Move the coarse cheek and inspect the fine outline. |
| If returning to high detail shifts the pores | Track the fine features against a coarse reference point. | Move the coarse cheek, return to the fine level and compare local offsets. |
| The coarse edit carries fine detail | Show what detail belongs to each level. | Toggle adjacent levels and compare local features. |
| Each level’s contribution is visible | Warn before changing topology would orphan a detail level. | Try a local remesh on a copy and inspect the recovery choice. |
| Topology changes are handled deliberately | Export the chosen subdivision level. | Compare face count, units and silhouette in a separate viewer. |
| The turn-five check passes | Can coarse edits carry detailed pores? | Crease a high-resolution patch. Its detail is visible. |
| Its detail is visible | Now I’d like to move the coarse silhouette. | Move the coarse silhouette. The crease follows the displaced surface. |
| If the turn-six result differs | Can we trace what happens when we crease a high-resolution patch? I expected this result — its detail is visible. | Capture the failing case, then repeat it once after the change. Confirm that its detail is visible. |
| The crease follows the displaced surface | Now help me return to full resolution. | Return to full resolution. The fine relief remains visible. |
| The fine relief remains visible | Can we keep the turn-three example working when we return to full resolution? Give me a repeatable check for both. | On the earlier fixture, repeat the turn-three check. Toggle adjacent levels and compare local features. Then use the newer fixture to return to full resolution and confirm that the fine relief remains visible. |
| Both the earlier workflow and the turn-eight case pass | Make a coarse-to-fine comparison of the moved crease. | Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — its detail is visible, the crease follows the displaced surface, and the fine relief remains visible. |

### S6 — Retopology (add)

**Turn-1 intent:** Help me build a clean low-density surface over a detailed sculpt.

**Fixtures:** Draw a quad patch on a sphere.

**Hidden checks:** Its vertices stay on the reference surface. Final exercise: Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — the hole stays open, neighboring faces retain their winding, and vertices land on the intended side.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Its vertices stay on the reference surface | Guide loops around an opening. | Inspect neighboring quads. The loop follows its marked rim. |
| If vertices jump to the far side | Show projection direction and hit distance. | Compare near and far surfaces on a thin shell. |
| The loop follows its marked rim | Relax spacing without shrinking the outline. | Measure boundary vertices. The outline remains fixed. |
| The outline remains fixed | Mirror and join the seam. | Count seam vertices. Duplicates are merged as intended. |
| Duplicates are merged as intended | Export the base mesh. | Check normals, open boundaries and reference deviation. |
| The turn-five check passes | Let me trace loops around an opening. | Retopologize a mesh with one hole. The hole stays open. |
| The hole stays open | What happens if we move one loop toward the rim? | Move one loop toward the rim. Neighboring faces retain their winding. |
| If the turn-six result differs | Can we trace what happens when we retopologize a mesh with one hole? I expected this result — the hole stays open. | Keep the original input and rerun the smallest failing step after the repair. Confirm that the hole stays open. |
| Neighboring faces retain their winding | Can we project the loop back to the source? | Project the loop back to the source. Vertices land on the intended side. |
| Vertices land on the intended side | Let’s keep a regression for the turn-four change alongside this case. It should catch a change where we project the loop back to the source and lose the expected result. | On the earlier fixture, repeat the turn-four check. Count seam vertices. Duplicates are merged as intended. Then use the newer fixture to project the loop back to the source and confirm that vertices land on the intended side. |
| Both the earlier workflow and the turn-eight case pass | Give me a topology view I can use to trace the rim loop. | Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — the hole stays open, neighboring faces retain their winding, and vertices land on the intended side. |

### S7 — Surface detail baking (add)

**Turn-1 intent:** I want a lighter model that still shows the fine sculpted detail.

**Fixtures:** Bake a marked bump onto a flat low-poly patch.

**Hidden checks:** Lighting reveals it at the expected UV position. Final exercise: Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — lighting follows the ridge on both sides, its handedness is accounted for, and the seam does not reverse the apparent relief.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Lighting reveals it at the expected UV position | Adjust the projection cage. | Inspect missed rays. The target region is covered. |
| If the bump looks like a dent | Show the normal-map convention. | Compare lighting under two known light directions. |
| The target region is covered | Control padding near UV borders. | Downsample the map. Neighboring islands do not bleed together. |
| Neighboring islands do not bleed together | Compare tangent orientations. | Rotate one island. The world-space shading stays consistent. |
| The world-space shading stays consistent | Reopen the baked asset externally. | Compare landmarks, shading and map orientation. |
| The turn-five check passes | Can I catch a flipped tangent seam? | Bake a slanted ridge across a UV seam. Lighting follows the ridge on both sides. |
| Lighting follows the ridge on both sides | Help me mirror one island. | Mirror one island. Its handedness is accounted for. |
| If the turn-six result differs | Can we trace what happens when we bake a slanted ridge across a UV seam? I expected this result — lighting follows the ridge on both sides. | Record the discrepancy and retry the same steps after the fix. Confirm that lighting follows the ridge on both sides. |
| Its handedness is accounted for | Next I want to rotate the light. | Rotate the light. The seam does not reverse the apparent relief. |
| The seam does not reverse the apparent relief | Can we compare the turn-five example with what happens when we rotate the light? I want to be able to repeat both on the next build. | On the earlier fixture, repeat the turn-five check. Compare landmarks, shading and map orientation. Then use the newer fixture to rotate the light and confirm that the seam does not reverse the apparent relief. |
| Both the earlier workflow and the turn-eight case pass | Give the painter a seam proof under a moving light. | Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — lighting follows the ridge on both sides, its handedness is accounted for, and the seam does not reverse the apparent relief. |

### S8 — Surface painting (add)

**Turn-1 intent:** Let me add color and roughness directly onto the sculpt.

**Fixtures:** Paint a colored stroke across a marked patch.

**Hidden checks:** Its color sticks to the surface while rotating. Final exercise: Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — the line meets across the seam, matching stroke centers give matching colors, and earlier paint survives on both islands.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Its color sticks to the surface while rotating | Paint across a UV seam. | Inspect both islands. The visible stroke stays continuous. |
| If paint slides with the camera | Show the stored surface coordinates. | Orbit and reselect the original painted point. |
| The visible stroke stays continuous | Keep roughness separate from color. | Change one channel. The other map is numerically unchanged. |
| The other map is numerically unchanged | Mask a material region. | Brush over its border. Protected texels retain their values. |
| Protected texels retain their values | Export the material maps. | Reapply them to the same mesh in a clean scene. |
| The turn-five check passes | Let me paint through a UV seam. | Draw across adjacent surface patches. The line meets across the seam. |
| The line meets across the seam | Can we sample color on both sides? | Sample color on both sides. Matching stroke centers give matching colors. |
| If the turn-six result differs | Can we trace what happens when we draw across adjacent surface patches? I expected this result — the line meets across the seam. | Repeat the turn-six test from its starting state. Confirm that the line meets across the seam. |
| Matching stroke centers give matching colors | I’d also like to undo just that stroke. | Undo just that stroke. Earlier paint survives on both islands. |
| Earlier paint survives on both islands | Can we keep a regression case for what happens when we undo just that stroke? I’d like it exercised alongside the opening example. | On the earlier fixture, repeat the turn-one check. Paint a colored stroke across a marked patch. Its color sticks to the surface while rotating. Then use the newer fixture to undo just that stroke and confirm that earlier paint survives on both islands. |
| Both the earlier workflow and the turn-eight case pass | Save a seam-crossing stroke with sample points on both islands. | Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — the line meets across the seam, matching stroke centers give matching colors, and earlier paint survives on both islands. |

### S9 — Pose tools (add)

**Turn-1 intent:** Help me try a new pose without losing this sculpture’s proportions.

**Fixtures:** Bend a marked limb.

**Hidden checks:** The intended joint moves and the torso stays fixed. Final exercise: Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — anchored vertices stay fixed, the transition spans more vertices, and the unposed silhouette matches its reference.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| The intended joint moves and the torso stays fixed | Taper influence near the joint. | Inspect a ring of vertices. The bend has no abrupt seam. |
| If unrelated parts deform | Display the influence region. | Compare two nearby but disconnected surfaces. |
| The bend has no abrupt seam | Pin a second landmark. | Drag the limb. The pin remains in place. |
| The pin remains in place | Compare two pose variants. | Toggle variants. The neutral sculpt stays recoverable. |
| The neutral sculpt stays recoverable | Restore the chosen pose later. | Compare joint angles and selected landmark distances. |
| The turn-five check passes | Can I pose only the hand? | Anchor the forearm before bending a wrist. Anchored vertices stay fixed. |
| Anchored vertices stay fixed | Now I’d like to soften the wrist falloff. | Soften the wrist falloff. The transition spans more vertices. |
| If the turn-six result differs | Can we trace what happens when we anchor the forearm before bending a wrist? I expected this result — anchored vertices stay fixed. | Capture the failing case, then repeat it once after the change. Confirm that anchored vertices stay fixed. |
| The transition spans more vertices | Now help me return the joint to rest. | Return the joint to rest. The unposed silhouette matches its reference. |
| The unposed silhouette matches its reference | Can we keep the turn-three example working when we return the joint to rest? Give me a repeatable check for both. | On the earlier fixture, repeat the turn-three check. Drag the limb. The pin remains in place. Then use the newer fixture to return the joint to rest and confirm that the unposed silhouette matches its reference. |
| Both the earlier workflow and the turn-eight case pass | Give the rigger a rest-pose overlay after the wrist test. | Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — anchored vertices stay fixed, the transition spans more vertices, and the unposed silhouette matches its reference. |

### S10 — Scan cleanup (add)

**Turn-1 intent:** Help me turn a rough scan into a usable sculpt base.

**Fixtures:** Open a scan with a small hole and detached speck.

**Hidden checks:** Both can be located separately. Final exercise: Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — the speck is identifiable separately, the ring opening remains, and its opening stays connected through the mesh.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Both can be located separately | Remove just the confirmed debris. | Count components. The intentional part remains. |
| If a real component is flagged as debris | Show connected components by size. | Compare a loose speck and an intentional small part. |
| The intentional part remains | Fill one selected hole. | Inspect the boundary. A neighboring opening stays open. |
| A neighboring opening stays open | Smooth scan noise while retaining a sharp ridge. | Compare cross-sections. The ridge location is stable. |
| The ridge location is stable | Produce a cleanup report. | Compare component count, open edges and size before and after. |
| The turn-five check passes | Let me distinguish holes from scan noise. | Import a ring with one isolated speck. The speck is identifiable separately. |
| The speck is identifiable separately | What happens if we remove only small disconnected components? | Remove only small disconnected components. The ring opening remains. |
| If the turn-six result differs | Can we trace what happens when we import a ring with one isolated speck? I expected this result — the speck is identifiable separately. | Keep the original input and rerun the smallest failing step after the repair. Confirm that the speck is identifiable separately. |
| The ring opening remains | Can we smooth the ring edge? | Smooth the ring edge. Its opening stays connected through the mesh. |
| Its opening stays connected through the mesh | Let’s keep a regression for the turn-four change alongside this case. It should catch a change where we smooth the ring edge and lose the expected result. | On the earlier fixture, repeat the turn-four check. Compare cross-sections. The ridge location is stable. Then use the newer fixture to smooth the ring edge and confirm that its opening stays connected through the mesh. |
| Both the earlier workflow and the turn-eight case pass | Show which disconnected components disappeared from the cleaned scan. | Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — the speck is identifiable separately, the ring opening remains, and its opening stays connected through the mesh. |

[Source idea](https://github.com/ParichayMago/ink-project-ideas/blob/main/large-projects/design-engineering.md#16-digital-sculpting-studio)
