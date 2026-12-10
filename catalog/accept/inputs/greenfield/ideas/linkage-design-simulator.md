# linkage-design-simulator — Linkage design simulator

## Persona

Mechanism designer who tests changes on a small, repeatable example before asking for more.

## Stack

- Language: C++
- Build: cmake -S . -B build && cmake --build build
- Test: ctest --test-dir build --output-on-failure
- Marker: CMakeLists.txt
- Starter: Start with a CMake C++ executable and a CTest smoke test that prints the project name and a local smoke check.

## Product thinking

I work as a mechanism designer and need this tool for my local workflow. A mechanism designer explores how planar linkages move, lock, and trace paths. Closed-chain constraints, multiple assembly configurations, singularities, and continuous motion resist simple animation.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Assemble a linkage** (add) | Let me pin a four-bar together and drag it around. | Attempt an impossible configuration and inspect the last valid state. Final exercise: Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — distance to the pivot stays constant, the rotation center follows, and its pose can change independently. | Measure link lengths throughout a drag. | See S1 | None new |
| 2 | **Assembly configurations** (add) | Help me compare the two ways this linkage can fold together. | Measure all four bars in both configurations and check which side the elbow occupies. Final exercise: Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — the coupler lies on opposite sides, each branch stays identifiable, and it returns on the same side. | Use the same four lengths to assemble a crossed and an open configuration. | See S2 | None new |
| 3 | **Drive and trace** (add) | Turn the input crank and show where a point on the coupler goes. | Compare start/end positions, fixed pivots, and traversal continuity. Final exercise: Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — its trace follows that marker, trace order reverses, and the plotted trace covers only the traveled arc. | Run one revolution on a crank-rocker fixture. | See S3 | None new |
| 4 | **Motion measurements** (add) | I want to know where the output arm slows down or changes direction. | Compare successive positions around a reversal with the displayed direction change. Final exercise: Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — magnitude reads one revolution per second, the sign reverses, and magnitude reads 360. | Plot output angle over a full crank revolution. | See S4 | None new |
| 5 | **Explore near lockup** (add) | I want to know why a small dimension edit makes the motion jump. | Inspect the warning and assembly configuration, then undo the edit and replay. Final exercise: Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — the warning appears near alignment, the branch remains continuous, and the estimated lock angle converges. | Approach a known toggle configuration from both sides. | See S5 | None new |
| 6 | **Cam and follower** (add) | Help me design a cam that raises a follower through a given motion. | Follower height stays constant. Final exercise: Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — clearance is reported relative to the cam, any loss of contact is identified, and the contact trace returns to its reference. | Turn a circular centered cam. | See S6 | None new |
| 7 | **Gear trains** (add) | Let me explore how a train of gears changes speed and direction. | The driven gear turns half as fast in reverse. Final exercise: Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — their directions oppose, end gears now rotate in the same direction, and the magnitude of the end ratio stays fixed. | Mesh external gears of 20 and 40 teeth. | See S7 | None new |
| 8 | **Workspace envelopes** (add) | Help me find everywhere this mechanism can reach. | Reachable points stay inside computed bounds. Final exercise: Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — points outside that sector disappear, newly reachable points appear, and the original envelope returns. | Sweep a marked tip through its allowed travel. | See S8 | None new |
| 9 | **Force transmission** (add) | Help me understand where a quiet, slow linkage has poor mechanical advantage. | Predicted input/output force ratio matches lever arms. Final exercise: Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — moment equals force times perpendicular distance, moment halves, and its moment about the pivot vanishes. | Apply a known static lever load. | See S9 | None new |
| 10 | **Dimension fitting** (add) | I want a linkage tip to pass close to a handful of design points. | Fitting reduces error from a perturbed starting set. Final exercise: Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — residuals are reported per target, the largest residual is identifiable, and the fit preserves its exact value. | Fit dimensions to a known curve sample. | See S10 | None new |

## Session plans

### S1 — Assemble a linkage (add)

**Turn-1 intent:** Let me pin a four-bar together and drag it around.

**Fixtures:** Measure link lengths throughout a drag.

**Hidden checks:** Attempt an impossible configuration and inspect the last valid state. Final exercise: Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — distance to the pivot stays constant, the rotation center follows, and its pose can change independently.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Show which pivots are fixed. | Drag fixed and free pivots and measure their movement. |
| If a bar stretches during dragging | Identify which closure constraint has the largest error. | Drag through a short arc and measure every link between pivots. |
| The fixed pivots stay fixed | Let me enter an exact bar length. | Verify all constraints after the change. |
| The driven length stays exact | Explain why this assembly cannot close. | Try an impossible length set and inspect the highlighted loop. |
| The impossible configuration is explained | Undo the impossible edit. | Compare the restored pose and link lengths. |
| The turn-five check passes | Can one link pivot around a fixed point? | Lock a pivot and rotate a bar. Distance to the pivot stays constant. |
| Distance to the pivot stays constant | Help me move the ground point. | Move the ground point. The rotation center follows. |
| If the turn-six result differs | Can we trace what happens when we lock a pivot and rotate a bar? I expected this result — distance to the pivot stays constant. | Record the discrepancy and retry the same steps after the fix. Confirm that distance to the pivot stays constant. |
| The rotation center follows | Next I want to duplicate the bar as an independent link. | Duplicate the bar as an independent link. Its pose can change independently. |
| Its pose can change independently | Can we compare the turn-five example with what happens when we duplicate the bar as an independent link? I want to be able to repeat both on the next build. | On the earlier fixture, repeat the turn-five check. Compare the restored pose and link lengths. Then use the newer fixture to duplicate the bar as an independent link and confirm that its pose can change independently. |
| Both the earlier workflow and the turn-eight case pass | Give me a plot showing the bar’s distance from its fixed pivot. | Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — distance to the pivot stays constant, the rotation center follows, and its pose can change independently. |

### S2 — Assembly configurations (add)

**Turn-1 intent:** Help me compare the two ways this linkage can fold together.

**Fixtures:** Use the same four lengths to assemble a crossed and an open configuration.

**Hidden checks:** Measure all four bars in both configurations and check which side the elbow occupies. Final exercise: Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — the coupler lies on opposite sides, each branch stays identifiable, and it returns on the same side.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Let me switch between the crossed and open configurations deliberately. | Compare pivot locations and unchanged lengths. |
| If switching arrangements changes a length | Reuse the same link dimensions when choosing the other assembly. | Compare four lengths and the signed elbow orientation. |
| Both branches use the intended dimensions | Keep the selected branch during a small drag. | Move the crank through neighboring angles and inspect continuity. |
| A small drag preserves the branch | Let me mark a reference pose. | Return to it after switching configurations. |
| The reference pose can be recovered | Save both arrangements separately. | Reopen and compare their signed orientations. |
| The turn-five check passes | Can I choose the crossed assembly branch? | Solve a four-bar in both branches. The coupler lies on opposite sides. |
| The coupler lies on opposite sides | Can we move a pivot slightly? | Move a pivot slightly. Each branch stays identifiable. |
| If the turn-six result differs | Can we trace what happens when we solve a four-bar in both branches? I expected this result — the coupler lies on opposite sides. | Repeat the turn-six test from its starting state. Confirm that the coupler lies on opposite sides. |
| Each branch stays identifiable | I’d also like to reopen the crossed pose. | Reopen the crossed pose. It returns on the same side. |
| It returns on the same side | Can we keep a regression case for what happens when we reopen the crossed pose? I’d like it exercised alongside the opening example. | On the earlier fixture, repeat the turn-one check. Use the same four lengths to assemble a crossed and an open configuration. Measure all four bars in both configurations and check which side the elbow occupies. Then use the newer fixture to reopen the crossed pose and confirm that it returns on the same side. |
| Both the earlier workflow and the turn-eight case pass | Save both assembly branches at an identical input angle. | Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — the coupler lies on opposite sides, each branch stays identifiable, and it returns on the same side. |

### S3 — Drive and trace (add)

**Turn-1 intent:** Turn the input crank and show where a point on the coupler goes.

**Fixtures:** Run one revolution on a crank-rocker fixture.

**Hidden checks:** Compare start/end positions, fixed pivots, and traversal continuity. Final exercise: Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — its trace follows that marker, trace order reverses, and the plotted trace covers only the traveled arc.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Mark one coupler point away from its center. | Check its path relative to both endpoints. |
| If the trace fails to close | Compare the initial and final crank angle and assembly configuration. | Measure coupler displacement after exactly one revolution. |
| An offset point stays on its coupler | Play at different speeds without changing the curve. | Compare traces by crank angle. |
| Playback speed leaves the curve unchanged | Let me inspect the curve at a specific input angle. | Compare the plotted and measured point positions. |
| A point can be read at a chosen angle | Export one full revolution. | Check closure, angular ordering and unit labels. |
| The turn-five check passes | Let me trace a point off the centerline. | Offset a marker on a rotating link. Its trace follows that marker. |
| Its trace follows that marker | Now I’d like to reverse the drive. | Reverse the drive. Trace order reverses. |
| If the turn-six result differs | Can we trace what happens when we offset a marker on a rotating link? I expected this result — its trace follows that marker. | Capture the failing case, then repeat it once after the change. Confirm that its trace follows that marker. |
| Trace order reverses | Now help me stop after half a turn. | Stop after half a turn. The plotted trace covers only the traveled arc. |
| The plotted trace covers only the traveled arc | Can we keep the turn-three example working when we stop after half a turn? Give me a repeatable check for both. | On the earlier fixture, repeat the turn-three check. Compare traces by crank angle. Then use the newer fixture to stop after half a turn and confirm that the plotted trace covers only the traveled arc. |
| Both the earlier workflow and the turn-eight case pass | Give me the offset-point trace with travel direction marked. | Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — its trace follows that marker, trace order reverses, and the plotted trace covers only the traveled arc. |

### S4 — Motion measurements (add)

**Turn-1 intent:** I want to know where the output arm slows down or changes direction.

**Fixtures:** Plot output angle over a full crank revolution.

**Hidden checks:** Compare successive positions around a reversal with the displayed direction change. Final exercise: Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — magnitude reads one revolution per second, the sign reverses, and magnitude reads 360.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Read the angle between two chosen links. | Compare the result at an easy right-angle pose. |
| If angles jump at a full rotation | Show continuous motion without introducing a false velocity spike. | Pass through the angle wrap and compare neighboring samples. |
| The angle agrees at a known pose | Smooth the velocity estimate without hiding reversals. | Compare zero crossings at two sample resolutions. |
| A reversal survives velocity smoothing | Display angular units consistently. | Switch degrees and radians at the same pose. |
| The units are clear | Share measurements for three marked poses. | Check exported angle and velocity labels and pose IDs. |
| The turn-five check passes | Can I measure signed angular speed? | Rotate one turn per second. Magnitude reads one revolution per second. |
| Magnitude reads one revolution per second | What happens if we reverse direction? | Reverse direction. The sign reverses. |
| If the turn-six result differs | Can we trace what happens when we rotate one turn per second? I expected this result — magnitude reads one revolution per second. | Keep the original input and rerun the smallest failing step after the repair. Confirm that magnitude reads one revolution per second. |
| The sign reverses | Can we change displayed units to degrees per second? | Change displayed units to degrees per second. Magnitude reads 360. |
| Magnitude reads 360 | Let’s keep a regression for the turn-four change alongside this case. It should catch a change where we change displayed units to degrees per second and lose the expected result. | On the earlier fixture, repeat the turn-four check. Switch degrees and radians at the same pose. Then use the newer fixture to change displayed units to degrees per second and confirm that magnitude reads 360. |
| Both the earlier workflow and the turn-eight case pass | Put the signed angular speed in both units on one measurement sheet. | Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — magnitude reads one revolution per second, the sign reverses, and magnitude reads 360. |

### S5 — Explore near lockup (add)

**Turn-1 intent:** I want to know why a small dimension edit makes the motion jump.

**Fixtures:** Approach a known toggle configuration from both sides.

**Hidden checks:** Inspect the warning and assembly configuration, then undo the edit and replay. Final exercise: Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — the warning appears near alignment, the branch remains continuous, and the estimated lock angle converges.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Warn before a continuous drag crosses a toggle. | Approach it from both sides and inspect warning onset. |
| If the mechanism flips near the toggle | Let me see the last continuous pose before the branch changes. | Approach from both sides with smaller angular increments. |
| The approaching toggle is visible | Keep the branch choice visible while exploring. | Trace signed elbow orientation near the limit. |
| The branch orientation can be followed | Let me compare two neighboring dimensions. | Inspect reachable angle ranges for both variants. |
| The two dimension variants can be distinguished | Replay the edited linkage after undo. | Compare continuity and link-length errors with the original run. |
| The turn-five check passes | Let me approach lockup from both directions. | Drive slowly toward a toggle. The warning appears near alignment. |
| The warning appears near alignment | Help me reverse just before alignment. | Reverse just before alignment. The branch remains continuous. |
| If the turn-six result differs | Can we trace what happens when we drive slowly toward a toggle? I expected this result — the warning appears near alignment. | Record the discrepancy and retry the same steps after the fix. Confirm that the warning appears near alignment. |
| The branch remains continuous | Next I want to reduce the step size. | Reduce the step size. The estimated lock angle converges. |
| The estimated lock angle converges | Can we compare the turn-five example with what happens when we reduce the step size? I want to be able to repeat both on the next build. | On the earlier fixture, repeat the turn-five check. Compare continuity and link-length errors with the original run. Then use the newer fixture to reduce the step size and confirm that the estimated lock angle converges. |
| Both the earlier workflow and the turn-eight case pass | Mark the closest stable poses on both approaches to lockup. | Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — the warning appears near alignment, the branch remains continuous, and the estimated lock angle converges. |

### S6 — Cam and follower (add)

**Turn-1 intent:** Help me design a cam that raises a follower through a given motion.

**Fixtures:** Turn a circular centered cam.

**Hidden checks:** Follower height stays constant. Final exercise: Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — clearance is reported relative to the cam, any loss of contact is identified, and the contact trace returns to its reference.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Follower height stays constant | Offset the rotating disk. | Measure follower travel. Displacement becomes periodic. |
| If a concentric cam oscillates | Trace the contact point and axis. | Compare radius at four quarter turns. |
| Displacement becomes periodic | Define a dwell interval. | Inspect the height curve. It stays flat over the chosen angles. |
| It stays flat over the chosen angles | Flag loss of contact. | Create a steep profile. The questionable interval is marked. |
| The questionable interval is marked | Export the motion table. | Compare angles, displacements and cycle closure. |
| The turn-five check passes | Can a follower lose contact? | Run a prescribed cam with a return spring. Clearance is reported relative to the cam. |
| Clearance is reported relative to the cam | Can we reduce spring force at speed? | Reduce spring force at speed. Any loss of contact is identified. |
| If the turn-six result differs | Can we trace what happens when we run a prescribed cam with a return spring? I expected this result — clearance is reported relative to the cam. | Repeat the turn-six test from its starting state. Confirm that clearance is reported relative to the cam. |
| Any loss of contact is identified | I’d also like to run at low speed again. | Run at low speed again. The contact trace returns to its reference. |
| The contact trace returns to its reference | Can we keep a regression case for what happens when we run at low speed again? I’d like it exercised alongside the opening example. | On the earlier fixture, repeat the turn-one check. Turn a circular centered cam. Follower height stays constant. Then use the newer fixture to run at low speed again and confirm that the contact trace returns to its reference. |
| Both the earlier workflow and the turn-eight case pass | Show me the first cam angle where the follower loses contact. | Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — clearance is reported relative to the cam, any loss of contact is identified, and the contact trace returns to its reference. |

### S7 — Gear trains (add)

**Turn-1 intent:** Let me explore how a train of gears changes speed and direction.

**Fixtures:** Mesh external gears of 20 and 40 teeth.

**Hidden checks:** The driven gear turns half as fast in reverse. Final exercise: Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — their directions oppose, end gears now rotate in the same direction, and the magnitude of the end ratio stays fixed.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| The driven gear turns half as fast in reverse | Add an idler. | Compare final motion. Ratio magnitude stays fixed while direction reverses. |
| If the ratio is inverted | Trace driver and driven tooth counts. | Mark one revolution on the smaller gear. |
| Ratio magnitude stays fixed while direction reverses | Put two gears on one shaft. | Rotate either. Their angular increments agree. |
| Their angular increments agree | Detect an impossible closed train. | Introduce inconsistent ratios. The responsible loop is shown. |
| The responsible loop is shown | Save the train and replay. | Compare shaft angles after a whole number of input revolutions. |
| The turn-five check passes | Can an idler preserve the end ratio? | Drive two external gears. Their directions oppose. |
| Their directions oppose | Now I’d like to insert an idler. | Insert an idler. End gears now rotate in the same direction. |
| If the turn-six result differs | Can we trace what happens when we drive two external gears? I expected this result — their directions oppose. | Capture the failing case, then repeat it once after the change. Confirm that their directions oppose. |
| End gears now rotate in the same direction | Now help me change only the idler tooth count. | Change only the idler tooth count. The magnitude of the end ratio stays fixed. |
| The magnitude of the end ratio stays fixed | Can we keep the turn-three example working when we change only the idler tooth count? Give me a repeatable check for both. | On the earlier fixture, repeat the turn-three check. Rotate either. Their angular increments agree. Then use the newer fixture to change only the idler tooth count and confirm that the magnitude of the end ratio stays fixed. |
| Both the earlier workflow and the turn-eight case pass | Give me an annotated end-ratio calculation with the idler present. | Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — their directions oppose, end gears now rotate in the same direction, and the magnitude of the end ratio stays fixed. |

### S8 — Workspace envelopes (add)

**Turn-1 intent:** Help me find everywhere this mechanism can reach.

**Fixtures:** Sweep a marked tip through its allowed travel.

**Hidden checks:** Reachable points stay inside computed bounds. Final exercise: Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — points outside that sector disappear, newly reachable points appear, and the original envelope returns.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Reachable points stay inside computed bounds | Add an obstacle. | Sweep around it. Configurations in contact are distinguished. |
| If valid positions are missing | Show the sampling intervals. | Compare a coarse sweep with a finer check. |
| Configurations in contact are distinguished | Compare two linkage lengths. | Overlay envelopes. Regions gained and lost are visible. |
| Regions gained and lost are visible | Inspect a point near the boundary. | Query attainable poses. Returned tips fall within tolerance. |
| Returned tips fall within tolerance | Export the envelope with settings. | Reopen and compare units, bounds and sampling resolution. |
| The turn-five check passes | Let me exclude a forbidden sector. | Trace endpoint reach with a joint limit. Points outside that sector disappear. |
| Points outside that sector disappear | What happens if we widen the limit? | Widen the limit. Newly reachable points appear. |
| If the turn-six result differs | Can we trace what happens when we trace endpoint reach with a joint limit? I expected this result — points outside that sector disappear. | Keep the original input and rerun the smallest failing step after the repair. Confirm that points outside that sector disappear. |
| Newly reachable points appear | Can we restore the old limit? | Restore the old limit. The original envelope returns. |
| The original envelope returns | Let’s keep a regression for the turn-four change alongside this case. It should catch a change where we restore the old limit and lose the expected result. | On the earlier fixture, repeat the turn-four check. Query attainable poses. Returned tips fall within tolerance. Then use the newer fixture to restore the old limit and confirm that the original envelope returns. |
| Both the earlier workflow and the turn-eight case pass | Overlay the endpoint envelopes before and after widening the limit. | Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — points outside that sector disappear, newly reachable points appear, and the original envelope returns. |

### S9 — Force transmission (add)

**Turn-1 intent:** Help me understand where a quiet, slow linkage has poor mechanical advantage.

**Fixtures:** Apply a known static lever load.

**Hidden checks:** Predicted input/output force ratio matches lever arms. Final exercise: Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — moment equals force times perpendicular distance, moment halves, and its moment about the pivot vanishes.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Predicted input/output force ratio matches lever arms | Vary input angle. | Plot required effort. Its extreme aligns with the unfavorable geometry. |
| If effort grows on the wrong side | Show moment arms about the pivot. | Reverse the load direction and inspect signs. |
| Its extreme aligns with the unfavorable geometry | Add a spring load. | Compare two extensions. Force follows the stated spring model. |
| Force follows the stated spring model | Flag an undefined value at exact lockup. | Evaluate nearby poses. The singular case is identified. |
| The singular case is identified | Export a quasistatic comparison. | Check assumptions, units and selected poses. |
| The turn-five check passes | Help me check static leverage. | Apply a known load to a horizontal arm. Moment equals force times perpendicular distance. |
| Moment equals force times perpendicular distance | Help me move the load halfway inward. | Move the load halfway inward. Moment halves. |
| If the turn-six result differs | Can we trace what happens when we apply a known load to a horizontal arm? I expected this result — moment equals force times perpendicular distance. | Record the discrepancy and retry the same steps after the fix. Confirm that moment equals force times perpendicular distance. |
| Moment halves | Next I want to align force with the arm. | Align force with the arm. Its moment about the pivot vanishes. |
| Its moment about the pivot vanishes | Can we compare the turn-five example with what happens when we align force with the arm? I want to be able to repeat both on the next build. | On the earlier fixture, repeat the turn-five check. Check assumptions, units and selected poses. Then use the newer fixture to align force with the arm and confirm that its moment about the pivot vanishes. |
| Both the earlier workflow and the turn-eight case pass | Show the force line, pivot and moment arm on the same pose. | Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — moment equals force times perpendicular distance, moment halves, and its moment about the pivot vanishes. |

### S10 — Dimension fitting (add)

**Turn-1 intent:** I want a linkage tip to pass close to a handful of design points.

**Fixtures:** Fit dimensions to a known curve sample.

**Hidden checks:** Fitting reduces error from a perturbed starting set. Final exercise: Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — residuals are reported per target, the largest residual is identifiable, and the fit preserves its exact value.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Fitting reduces error from a perturbed starting set | Weight one critical point. | Increase its weight. Its residual contribution changes visibly. |
| If the fit improves by changing scale | Show target units and fixed pivots. | Refit with reference distances locked. |
| Its residual contribution changes visibly | Put limits on link lengths. | Request an infeasible point. Bounds are respected. |
| Bounds are respected | Compare two candidate mechanisms. | Overlay residuals. Branch changes remain apparent. |
| Branch changes remain apparent | Reopen the chosen solution. | Recompute target distances from its saved dimensions. |
| The turn-five check passes | Can I fit lengths against noisy targets? | Fit a link to three measured positions. Residuals are reported per target. |
| Residuals are reported per target | Can we perturb one target? | Perturb one target. The largest residual is identifiable. |
| If the turn-six result differs | Can we trace what happens when we fit a link to three measured positions? I expected this result — residuals are reported per target. | Repeat the turn-six test from its starting state. Confirm that residuals are reported per target. |
| The largest residual is identifiable | I’d also like to hold one link length fixed. | Hold one link length fixed. The fit preserves its exact value. |
| The fit preserves its exact value | Can we keep a regression case for what happens when we hold one link length fixed? I’d like it exercised alongside the opening example. | On the earlier fixture, repeat the turn-one check. Fit dimensions to a known curve sample. Fitting reduces error from a perturbed starting set. Then use the newer fixture to hold one link length fixed and confirm that the fit preserves its exact value. |
| Both the earlier workflow and the turn-eight case pass | Give me per-target residuals alongside the locked link dimension. | Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — residuals are reported per target, the largest residual is identifiable, and the fit preserves its exact value. |

[Source idea](https://github.com/ParichayMago/ink-project-ideas/blob/main/large-projects/design-engineering.md#18-linkage-design-simulator)
