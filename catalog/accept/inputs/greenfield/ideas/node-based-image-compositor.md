# node-based-image-compositor — Node-based image compositor

## Persona

Compositing artist who tests changes on a small, repeatable example before asking for more.

## Stack

- Language: C++
- Build: cmake -S . -B build && cmake --build build
- Test: ctest --test-dir build --output-on-failure
- Marker: CMakeLists.txt
- Starter: Start with a CMake C++ executable and a CTest smoke test that prints the project name and a local smoke check.

## Product thinking

I work as a compositing artist and need this tool for my local workflow. A compositor builds reusable shot graphs for keys, masks, color transforms, and animation. Alpha conventions, color spaces, tiled execution, temporal dependencies, and cache invalidation affect the final pixels.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Composite a shot** (add) | Put this translucent subject over two backgrounds so I can inspect its edges. | Compare numeric samples under the declared color-space convention. Final exercise: Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — the fringe stays soft, the fringe retains its hue, and background shows through the opaque center. | Composite a known half-alpha red patch over black and white. | See S1 | None new |
| 2 | **Color workflow** (add) | I’d like shots from different sources to look consistent in the same composite. | After conversion into the same working space, equivalent neutral patches should read the same within the chosen tolerance. Final exercise: Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — its sampled working values increase monotonically, working values stay fixed, and the midgray sample agrees within rounding. | Compare two labeled gray patches encoded in different declared spaces. | See S2 | None new |
| 3 | **Reusable graph** (add) | I want the same mask to drive several branches, and scrubbing should stay responsive. | Verify both dependent outputs refresh and an independent branch stays cached. Final exercise: Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — the child blur follows it, both radii start equal, and only its output softens. | Share a mask between two branches, then change one upstream keyframe. | See S3 | None new |
| 4 | **Tracked motion** (add) | Help a graphic follow a moving landmark in this shot. | Compare the offset from graphic to marker on the first, middle and last frames. Final exercise: Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — the gap is visible on the track, the overlay meets that anchor, and the same anchors hold. | Use a synthetic translating marker with known coordinates. | See S4 | None new |
| 5 | **Render a sequence** (add) | Let me render the same shot on another machine overnight. | Compare decoded pixels with a sequential render, including motion across tile boundaries. Final exercise: Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — the queue identifies both gaps, only one remains queued, and existing neighboring frames retain their checksums. | Reopen a portable graph and render frames out of order. | See S5 | None new |
| 6 | **Keying and spill removal** (add) | Help me separate a subject filmed against a colored screen. | Background alpha falls while the edge remains graded. Final exercise: Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — the matte contains intermediate alpha, edge pixels mix with red, and matte coverage stays fixed. | Key a synthetic patch behind a soft edge. | See S6 | None new |
| 7 | **Rotoscoping** (add) | Let me isolate a moving object where no clean key exists. | The interpolated mask covers its midpoint. Final exercise: Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — the opposite edge stays sharp, its feather follows the contour, and the inside remains filled. | Outline a moving polygon at two times. | See S7 | None new |
| 8 | **Deep compositing** (add) | Help me combine image layers that pass in front of and behind one another. | The nearest opaque sample wins. Final exercise: Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — nearer color contributes first, the front color changes, and both rear colors disappear. | Stack known depth samples. | See S8 | None new |
| 9 | **Lens distortion workflow** (add) | Help me composite into a plate shot through a visibly curved lens. | A registered insert follows its landmarks. Final exercise: Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — the valid footprint is visible, more labeled corners survive, and center intersections return to their reference positions. | Use a marked distorted grid. | See S9 | None new |
| 10 | **Render diagnostics** (add) | Help me find why one shot renders differently on another machine. | The first differing node or frame is identifiable. Final exercise: Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — the diagnostic names its frame and node, the healthy branch renders, and the same frame renders with finite channel values. | Compare two deterministic render runs. | See S10 | None new |

## Session plans

### S1 — Composite a shot (add)

**Turn-1 intent:** Put this translucent subject over two backgrounds so I can inspect its edges.

**Fixtures:** Composite a known half-alpha red patch over black and white.

**Hidden checks:** Compare numeric samples under the declared color-space convention. Final exercise: Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — the fringe stays soft, the fringe retains its hue, and background shows through the opaque center.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Let me inspect the alpha at one edge pixel. | Compare source and composite samples at known opacity. |
| If edges turn dark on white | Show me where this half-transparent pixel changes representation. | Compare source alpha and composite RGB over white and black. |
| Alpha samples match the reference | Put the same foreground over a checkerboard. | Inspect fringe behavior on light and dark squares. |
| The foreground is composited correctly | Make a soft mask editable without changing the source. | Feather a hard edge and recheck the original alpha plane. |
| The editable mask gives the intended edge | Export one reference frame with transparency. | Reopen and compare transparent, half-alpha and opaque samples. |
| The turn-five check passes | Can a foreground keep its soft edges? | Composite a translucent feather on black. The fringe stays soft. |
| The fringe stays soft | Help me switch the background to white. | Switch the background to white. The fringe retains its hue. |
| If the turn-six result differs | Can we trace what happens when we composite a translucent feather on black? I expected this result — the fringe stays soft. | Record the discrepancy and retry the same steps after the fix. Confirm that the fringe stays soft. |
| The fringe retains its hue | Next I want to halve foreground opacity. | Halve foreground opacity. Background shows through the opaque center. |
| Background shows through the opaque center | Can we compare the turn-five example with what happens when we halve foreground opacity? I want to be able to repeat both on the next build. | On the earlier fixture, repeat the turn-five check. Reopen and compare transparent, half-alpha and opaque samples. Then use the newer fixture to halve foreground opacity and confirm that background shows through the opaque center. |
| Both the earlier workflow and the turn-eight case pass | Give the colorist a feather-edge comparison on black and white. | Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — the fringe stays soft, the fringe retains its hue, and background shows through the opaque center. |

### S2 — Color workflow (add)

**Turn-1 intent:** I’d like shots from different sources to look consistent in the same composite.

**Fixtures:** Compare two labeled gray patches encoded in different declared spaces.

**Hidden checks:** After conversion into the same working space, equivalent neutral patches should read the same within the chosen tolerance. Final exercise: Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — its sampled working values increase monotonically, working values stay fixed, and the midgray sample agrees within rounding.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Show where the input transform happens. | Inspect a known sample before and after conversion. |
| If two gray patches look different | Identify the input and viewing transforms applied to each patch. | Compare working values after decoding both declared source spaces. |
| Input transforms agree on gray | Let me bypass only the viewing transform. | Check the numeric working-space sample while toggling the display. |
| A source arrives with no profile | Help me identify a clip with missing color metadata. | Import a stripped copy and explicitly assign the intended space. |
| The assignments are explicit | Take this composite through an export and back. | Compare decoded reference patches under the same viewing transform. |
| The turn-five check passes | Let me separate input and viewing transforms. | Import a neutral ramp. Its sampled working values increase monotonically. |
| Its sampled working values increase monotonically | Can we switch only the viewing transform? | Switch only the viewing transform. Working values stay fixed. |
| If the turn-six result differs | Can we trace what happens when we import a neutral ramp? I expected this result — its sampled working values increase monotonically. | Repeat the turn-six test from its starting state. Confirm that its sampled working values increase monotonically. |
| Working values stay fixed | I’d also like to export and reopen in the declared space. | Export and reopen in the declared space. The midgray sample agrees within rounding. |
| The midgray sample agrees within rounding | Can we keep a regression case for what happens when we export and reopen in the declared space? I’d like it exercised alongside the opening example. | On the earlier fixture, repeat the turn-one check. Compare two labeled gray patches encoded in different declared spaces. After conversion into the same working space, equivalent neutral patches should read the same within the chosen tolerance. Then use the newer fixture to export and reopen in the declared space and confirm that the midgray sample agrees within rounding. |
| Both the earlier workflow and the turn-eight case pass | Package a ramp proving which transform changes the file. | Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — its sampled working values increase monotonically, working values stay fixed, and the midgray sample agrees within rounding. |

### S3 — Reusable graph (add)

**Turn-1 intent:** I want the same mask to drive several branches, and scrubbing should stay responsive.

**Fixtures:** Share a mask between two branches, then change one upstream keyframe.

**Hidden checks:** Verify both dependent outputs refresh and an independent branch stays cached. Final exercise: Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — the child blur follows it, both radii start equal, and only its output softens.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Let me reuse the mask with different opacity on each branch. | Edit one branch amount and compare both outputs. |
| If the mask goes stale in one branch | Trace what was invalidated when I changed this one key. | Compare cached and freshly rendered pixels in both branches. |
| The two opacity settings are independent | Show me which nodes changed on this frame. | Move one mask key and inspect evaluated nodes. |
| Dependency refresh works after an edit | Can I disconnect a branch and reconnect it cleanly? | Compare its output with the pre-disconnect reference. |
| The branch can be reconnected cleanly | Freeze the mask while I try a foreground change. | Verify the foreground refreshes and the frozen mask stays at the chosen frame. |
| The turn-five check passes | Let me publish one control from a nested graph. | Expose blur radius on a group. The child blur follows it. |
| The child blur follows it | Now I’d like to duplicate the group. | Duplicate the group. Both radii start equal. |
| If the turn-six result differs | Can we trace what happens when we expose blur radius on a group? I expected this result — the child blur follows it. | Capture the failing case, then repeat it once after the change. Confirm that the child blur follows it. |
| Both radii start equal | Now help me adjust one copy. | Adjust one copy. Only its output softens. |
| Only its output softens | Can we keep the turn-three example working when we adjust one copy? Give me a repeatable check for both. | On the earlier fixture, repeat the turn-three check. Move one mask key and inspect evaluated nodes. Then use the newer fixture to adjust one copy and confirm that only its output softens. |
| Both the earlier workflow and the turn-eight case pass | Give a teammate two independent blurs to try. | Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — the child blur follows it, both radii start equal, and only its output softens. |

### S4 — Tracked motion (add)

**Turn-1 intent:** Help a graphic follow a moving landmark in this shot.

**Fixtures:** Use a synthetic translating marker with known coordinates.

**Hidden checks:** Compare the offset from graphic to marker on the first, middle and last frames. Final exercise: Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — the gap is visible on the track, the overlay meets that anchor, and the same anchors hold.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Let me correct a single bad tracking point. | Inspect the points on adjacent frames. |
| If the graphic drifts | Show the tracked point separately from the graphic’s own offset. | Compare both positions against the known marker on three frames. |
| The correction stays local to its frame | What happens when the landmark disappears briefly? | Hide it for three frames and check confidence and reacquisition. |
| Tracking resumes after an occlusion | I want the graphic offset from the marker. | Apply a constant offset and compare three frame positions. |
| The offset stays attached across the shot | Export just the movement for another shot. | Reload the track and compare frame times and positions. |
| The turn-five check passes | Can a track survive a brief occlusion? | Hide the marker for three frames. The gap is visible on the track. |
| The gap is visible on the track | What happens if we add a manual anchor after the gap? | Add a manual anchor after the gap. The overlay meets that anchor. |
| If the turn-six result differs | Can we trace what happens when we hide the marker for three frames? I expected this result — the gap is visible on the track. | Keep the original input and rerun the smallest failing step after the repair. Confirm that the gap is visible on the track. |
| The overlay meets that anchor | Can we play backward through the gap? | Play backward through the gap. The same anchors hold. |
| The same anchors hold | Let’s keep a regression for the turn-four change alongside this case. It should catch a change where we play backward through the gap and lose the expected result. | On the earlier fixture, repeat the turn-four check. Apply a constant offset and compare three frame positions. Then use the newer fixture to play backward through the gap and confirm that the same anchors hold. |
| Both the earlier workflow and the turn-eight case pass | Make a short overlay showing how the tracker handles the occlusion. | Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — the gap is visible on the track, the overlay meets that anchor, and the same anchors hold. |

### S5 — Render a sequence (add)

**Turn-1 intent:** Let me render the same shot on another machine overnight.

**Fixtures:** Reopen a portable graph and render frames out of order.

**Hidden checks:** Compare decoded pixels with a sequential render, including motion across tile boundaries. Final exercise: Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — the queue identifies both gaps, only one remains queued, and existing neighboring frames retain their checksums.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Show me which frames are actually finished. | Stop midway and compare completed frames with decodable files. |
| If a tiled render has a seam | Narrow this down to a crop crossing one tile edge. | Compare that crop pixel by pixel with a full-frame render. |
| Completed outputs are distinguishable | Resume without overwriting my approved frame. | Preserve one existing output and verify its hash. |
| Approved frames survive resume | Let me crop a render that crosses a tile edge. | Compare the crop with the matching pixels in a full-frame render. |
| The crop agrees with the full-frame reference | Hand the job to another machine with relative assets. | Render boundary frames from a relocated bundle and compare pixels. |
| The turn-five check passes | Can I resume just the missing frames? | Skip two output frame numbers. The queue identifies both gaps. |
| The queue identifies both gaps | Help me replace one missing frame manually. | Replace one missing frame manually. Only one remains queued. |
| If the turn-six result differs | Can we trace what happens when we skip two output frame numbers? I expected this result — the queue identifies both gaps. | Record the discrepancy and retry the same steps after the fix. Confirm that the queue identifies both gaps. |
| Only one remains queued | Next I want to render the gap with handles. | Render the gap with handles. Existing neighboring frames retain their checksums. |
| Existing neighboring frames retain their checksums | Can we compare the turn-five example with what happens when we render the gap with handles? I want to be able to repeat both on the next build. | On the earlier fixture, repeat the turn-five check. Render boundary frames from a relocated bundle and compare pixels. Then use the newer fixture to render the gap with handles and confirm that existing neighboring frames retain their checksums. |
| Both the earlier workflow and the turn-eight case pass | Show which rendered frames I can safely reuse. | Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — the queue identifies both gaps, only one remains queued, and existing neighboring frames retain their checksums. |

### S6 — Keying and spill removal (add)

**Turn-1 intent:** Help me separate a subject filmed against a colored screen.

**Fixtures:** Key a synthetic patch behind a soft edge.

**Hidden checks:** Background alpha falls while the edge remains graded. Final exercise: Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — the matte contains intermediate alpha, edge pixels mix with red, and matte coverage stays fixed.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Background alpha falls while the edge remains graded | Remove spill from the retained foreground. | Compare neutral patches. Their color stays stable. |
| If hair edges disappear | Show the matte before despill. | Inspect three transparency levels at the boundary. |
| Their color stays stable | Protect a similarly colored prop. | Add a holdout mask. The prop remains opaque. |
| The prop remains opaque | Follow the matte through motion. | Scrub a moving soft edge. Transparency stays attached. |
| Transparency stays attached | Hand off foreground and matte separately. | Recombine externally and inspect the same edge pixels. |
| The turn-five check passes | Help me keep translucent hair in the key. | Key fine hair over green. The matte contains intermediate alpha. |
| The matte contains intermediate alpha | Can we place saturated red behind the hair? | Place saturated red behind the hair. Edge pixels mix with red. |
| If the turn-six result differs | Can we trace what happens when we key fine hair over green? I expected this result — the matte contains intermediate alpha. | Repeat the turn-six test from its starting state. Confirm that the matte contains intermediate alpha. |
| Edge pixels mix with red | I’d also like to bypass spill suppression. | Bypass spill suppression. Matte coverage stays fixed. |
| Matte coverage stays fixed | Can we keep a regression case for what happens when we bypass spill suppression? I’d like it exercised alongside the opening example. | On the earlier fixture, repeat the turn-one check. Key a synthetic patch behind a soft edge. Background alpha falls while the edge remains graded. Then use the newer fixture to bypass spill suppression and confirm that matte coverage stays fixed. |
| Both the earlier workflow and the turn-eight case pass | Give me a hair-matte proof on two contrasting plates. | Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — the matte contains intermediate alpha, edge pixels mix with red, and matte coverage stays fixed. |

### S7 — Rotoscoping (add)

**Turn-1 intent:** Let me isolate a moving object where no clean key exists.

**Fixtures:** Outline a moving polygon at two times.

**Hidden checks:** The interpolated mask covers its midpoint. Final exercise: Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — the opposite edge stays sharp, its feather follows the contour, and the inside remains filled.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| The interpolated mask covers its midpoint | Refine a corner on just one frame. | Inspect neighboring keys. Their shapes remain intact. |
| If the shape twists | Show correspondence between contour points. | Compare point order at both keyframes. |
| Their shapes remain intact | Add a hole for a moving handle. | Composite over a checkerboard. The handle opening stays transparent. |
| The handle opening stays transparent | Give a fast edge directional softness. | Compare feather widths. Softness follows the selected edge. |
| Softness follows the selected edge | Export the animated matte. | Compare mask area and centroid at three marked frames. |
| The turn-five check passes | Can I feather only one side of the mask? | Feather the cheek edge. The opposite edge stays sharp. |
| The opposite edge stays sharp | Now I’d like to move one cheek control point. | Move one cheek control point. Its feather follows the contour. |
| If the turn-six result differs | Can we trace what happens when we feather the cheek edge? I expected this result — the opposite edge stays sharp. | Capture the failing case, then repeat it once after the change. Confirm that the opposite edge stays sharp. |
| Its feather follows the contour | Now help me reverse the spline winding. | Reverse the spline winding. The inside remains filled. |
| The inside remains filled | Can we keep the turn-three example working when we reverse the spline winding? Give me a repeatable check for both. | On the earlier fixture, repeat the turn-three check. Composite over a checkerboard. The handle opening stays transparent. Then use the newer fixture to reverse the spline winding and confirm that the inside remains filled. |
| Both the earlier workflow and the turn-eight case pass | Save a cheek-mask example with the feather boundary visible. | Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — the opposite edge stays sharp, its feather follows the contour, and the inside remains filled. |

### S8 — Deep compositing (add)

**Turn-1 intent:** Help me combine image layers that pass in front of and behind one another.

**Fixtures:** Stack known depth samples.

**Hidden checks:** The nearest opaque sample wins. Final exercise: Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — nearer color contributes first, the front color changes, and both rear colors disappear.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| The nearest opaque sample wins | Handle partial transmission. | Combine two translucent samples. Accumulated alpha matches the reference. |
| If depth order flips | Show the samples sorted at one pixel. | Reverse input order and compare the result. |
| Accumulated alpha matches the reference | Insert an object between two depths. | Compare adjacent pixels. Only the occluded layers change. |
| Only the occluded layers change | Explain the memory cost of dense pixels. | Increase sample count. The reported storage follows the actual records. |
| The reported storage follows the actual records | Flatten the result for delivery. | Compare flattened colors against a direct reference sum. |
| The turn-five check passes | Can two deep samples share a pixel? | Combine two half-transparent layers at different depths. Nearer color contributes first. |
| Nearer color contributes first | What happens if we swap their depths? | Swap their depths. The front color changes. |
| If the turn-six result differs | Can we trace what happens when we combine two half-transparent layers at different depths? I expected this result — nearer color contributes first. | Keep the original input and rerun the smallest failing step after the repair. Confirm that nearer color contributes first. |
| The front color changes | Can we insert an opaque front sample? | Insert an opaque front sample. Both rear colors disappear. |
| Both rear colors disappear | Let’s keep a regression for the turn-four change alongside this case. It should catch a change where we insert an opaque front sample and lose the expected result. | On the earlier fixture, repeat the turn-four check. Increase sample count. The reported storage follows the actual records. Then use the newer fixture to insert an opaque front sample and confirm that both rear colors disappear. |
| Both the earlier workflow and the turn-eight case pass | Can the next compositor reconstruct the front-to-back sample order? | Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — nearer color contributes first, the front color changes, and both rear colors disappear. |

### S9 — Lens distortion workflow (add)

**Turn-1 intent:** Help me composite into a plate shot through a visibly curved lens.

**Fixtures:** Use a marked distorted grid.

**Hidden checks:** A registered insert follows its landmarks. Final exercise: Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — the valid footprint is visible, more labeled corners survive, and center intersections return to their reference positions.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| A registered insert follows its landmarks | Keep overscan available. | Undistort the grid. Edge content remains reachable. |
| If the insert bows the wrong way | Show which transform removes and reapplies distortion. | Check corner displacements in each direction. |
| Edge content remains reachable | Insert a straight graphic in working space. | Redistort the shot. It follows the plate’s curvature. |
| It follows the plate’s curvature | Compare two lens profiles. | Switch profiles. Tracked reference points reveal the difference. |
| Tracked reference points reveal the difference | Render with saved calibration. | Reopen and measure errors at center and corners. |
| The turn-five check passes | Let me see the missing border after undistortion. | Undistort a checkerboard with edge labels. The valid footprint is visible. |
| The valid footprint is visible | Help me add overscan. | Add overscan. More labeled corners survive. |
| If the turn-six result differs | Can we trace what happens when we undistort a checkerboard with edge labels? I expected this result — the valid footprint is visible. | Record the discrepancy and retry the same steps after the fix. Confirm that the valid footprint is visible. |
| More labeled corners survive | Next I want to redistort the center crop. | Redistort the center crop. Center intersections return to their reference positions. |
| Center intersections return to their reference positions | Can we compare the turn-five example with what happens when we redistort the center crop? I want to be able to repeat both on the next build. | On the earlier fixture, repeat the turn-five check. Reopen and measure errors at center and corners. Then use the newer fixture to redistort the center crop and confirm that center intersections return to their reference positions. |
| Both the earlier workflow and the turn-eight case pass | Save a distortion round trip with its usable image area marked. | Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — the valid footprint is visible, more labeled corners survive, and center intersections return to their reference positions. |

### S10 — Render diagnostics (add)

**Turn-1 intent:** Help me find why one shot renders differently on another machine.

**Fixtures:** Compare two deterministic render runs.

**Hidden checks:** The first differing node or frame is identifiable. Final exercise: Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — the diagnostic names its frame and node, the healthy branch renders, and the same frame renders with finite channel values.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| The first differing node or frame is identifiable | Record dependency versions. | Change a single asset. Its dependent nodes are identifiable. |
| If everything is marked different | Normalize metadata separately from pixels. | Compare identical pixels with different output timestamps. |
| Its dependent nodes are identifiable | Isolate a failing frame. | Render one frame with dependencies. It matches that frame in sequence. |
| It matches that frame in sequence | Show cache savings per node. | Repeat with one key changed. Reuse counts follow dependency paths. |
| Reuse counts follow dependency paths | Package a minimal diagnostic shot. | Reproduce the reported difference in a fresh directory. |
| The turn-five check passes | Help me locate the first bad node. | Inject a nonfinite test pixel upstream. The diagnostic names its frame and node. |
| The diagnostic names its frame and node | Can we bypass its branch? | Bypass its branch. The healthy branch renders. |
| If the turn-six result differs | Can we trace what happens when we inject a nonfinite test pixel upstream? I expected this result — the diagnostic names its frame and node. | Repeat the turn-six test from its starting state. Confirm that the diagnostic names its frame and node. |
| The healthy branch renders | I’d also like to replace the bad input. | Replace the bad input. The same frame renders with finite channel values. |
| The same frame renders with finite channel values | Can we keep a regression case for what happens when we replace the bad input? I’d like it exercised alongside the opening example. | On the earlier fixture, repeat the turn-one check. Compare two deterministic render runs. The first differing node or frame is identifiable. Then use the newer fixture to replace the bad input and confirm that the same frame renders with finite channel values. |
| Both the earlier workflow and the turn-eight case pass | Put the first failing node and its repaired frame side by side. | Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — the diagnostic names its frame and node, the healthy branch renders, and the same frame renders with finite channel values. |

[Source idea](https://github.com/ParichayMago/ink-project-ideas/blob/main/large-projects/media.md#6-node-based-image-compositor)
