# robot-simulation-and-replay-workbench — Robot simulation and replay workbench

## Persona

Robotics simulation engineer who tests changes on a small, repeatable example before asking for more.

## Stack

- Language: Python
- Build: python3 -m compileall -q src
- Test: python3 -m unittest discover -s tests
- Marker: pyproject.toml
- Starter: Start with a pyproject.toml, src/main.py, and a unittest folder that prints the project name and a local smoke check.

## Product thinking

I work as a robotics simulation engineer and need this tool for my local workflow. A robotics developer tests a simulated warehouse rover and inspects the moment a controller makes a wrong turn. Sensor models, wheel dynamics, coordinate frames, asynchronous clocks, and replay determinism shape the result.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Motion and sensors** (add) | Let me drive a virtual two-wheel rover past a wall and see what its sensors think happened. | Compare ideal pose, wheel distances and simulated range with known scene geometry. Final exercise: Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — ground-truth pose approaches its start, the final displacement changes in its expected direction, and the same commanded path repeats. | Drive a straight segment then rotate in place. | See S1 | None new |
| 2 | **Maps and coordinate frames** (add) | Help me tell whether a strange reading comes from the map or the sensor placement. | Compare the ray origin and wall intersection with a hand-calculated pose and mounting offset. Final exercise: Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — its obstacle distance reflects that offset, the sensor origin moves around the base, and a centered sensor stays at the rotation center. | Mount a range sensor at a known offset on a simulated rover. | See S2 | None new |
| 3 | **Different clocks** (add) | My controller and sensor tick at different rates. Help me understand the lag. | Inspect timestamps, sample age and behavior when one sample arrives late. Final exercise: Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — both timestamps remain visible, recorded observation times remain attached to the correct readings, and simulated time offsets stay equivalent. | Simulate a 20 Hz sensor and 50 Hz controller. | See S3 | None new |
| 4 | **Scenario authoring** (add) | I want to rehearse a repeatable obstacle encounter in a virtual warehouse. | Replay twice and compare box and rover poses at the specified crossing time. Final exercise: Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — the fixture reloads at that pose, the rover start stays fixed, and the original obstacle pose returns. | Place a moving box on a timed path across the rover’s route. | See S4 | None new |
| 5 | **Repeat a failure** (add) | I want to replay the same wrong turn after I change the controller. | Repeat the original controller run, compare state checkpoints, then run the revision and locate the first divergence. Final exercise: Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — the state includes pose and input history, the miss occurs at the same simulation tick, and the first divergent pose is identifiable. | Save a seeded scenario and input log. | See S5 | None new |
| 6 | **Odometry estimation** (add) | Help me estimate where the rover thinks it is using only wheel readings. | Estimated pose and ground truth can be compared at every corner. Final exercise: Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — estimated distance shifts relative to ground truth, signed odometry reverses, and straight-line error returns to its baseline. | Drive a known square path. | See S6 | None new |
| 7 | **Range-based mapping** (add) | Let the rover build a map of its simulated surroundings. | Occupied boundaries appear at the known walls. Final exercise: Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — cells before the hit gain free evidence, unseen cells retain their prior state, and previously occluded cells receive new evidence. | Scan a rectangular room. | See S7 | None new |
| 8 | **Local navigation** (add) | Help the simulated rover reach a goal without clipping the shelves. | The route stays inside free space under the rover footprint. Final exercise: Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — the planner marks that path unusable, a valid path uses the opening, and the original doorway becomes traversable again. | Plan between two clear waypoints. | See S8 | None new |
| 9 | **Sensor fault experiments** (add) | Help me understand how a controller reacts when a simulated sensor becomes unreliable. | The controller’s response aligns with the fault window. Final exercise: Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — the fault trace shows motion alongside constant range, a constant reading is physically consistent, and readings respond to the moving rover again. | Inject a timed range dropout. | See S9 | None new |
| 10 | **Fleet coordination** (add) | Help two simulated warehouse rovers share a narrow crossing. | Only one rover occupies the conflict area at a time. Final exercise: Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — the reservation policy grants compatible occupancy, the waiting rover keeps a valid state, and both eventually reach their assigned goals in the test scenario. | Send two routes through one intersection. | See S10 | None new |

## Session plans

### S1 — Motion and sensors (add)

**Turn-1 intent:** Let me drive a virtual two-wheel rover past a wall and see what its sensors think happened.

**Fixtures:** Drive a straight segment then rotate in place.

**Hidden checks:** Compare ideal pose, wheel distances and simulated range with known scene geometry. Final exercise: Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — ground-truth pose approaches its start, the final displacement changes in its expected direction, and the same commanded path repeats.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Let me drive one repeatable straight segment. | Compare ideal displacement to wheel travel. |
| If a straight command rotates the rover | Show each wheel’s sign, travel and unit conversion. | Run equal wheel distances and compare heading and center displacement. |
| Straight travel matches wheel distances | Turn in place and inspect both wheel signs. | Verify heading change and near-zero center translation. |
| Turning in place leaves the center fixed | Show the range ray that produced a reading. | Compare its endpoint with a wall at a known pose. |
| The range endpoint matches scene geometry | Reset and replay the same command sequence. | Compare pose and ideal sensor samples at fixed ticks. |
| The turn-five check passes | Can a simulated rover drive a square? | Command four equal legs and quarter turns. Ground-truth pose approaches its start. |
| Ground-truth pose approaches its start | Help me double one leg. | Double one leg. The final displacement changes in its expected direction. |
| If the turn-six result differs | Can we trace what happens when we command four equal legs and quarter turns? I expected this result — ground-truth pose approaches its start. | Record the discrepancy and retry the same steps after the fix. Confirm that ground-truth pose approaches its start. |
| The final displacement changes in its expected direction | Next I want to reset the world and replay. | Reset the world and replay. The same commanded path repeats. |
| The same commanded path repeats | Can we compare the turn-five example with what happens when we reset the world and replay? I want to be able to repeat both on the next build. | On the earlier fixture, repeat the turn-five check. Compare pose and ideal sensor samples at fixed ticks. Then use the newer fixture to reset the world and replay and confirm that the same commanded path repeats. |
| Both the earlier workflow and the turn-eight case pass | Give me a ground-truth overlay of the two square-route runs. | Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — ground-truth pose approaches its start, the final displacement changes in its expected direction, and the same commanded path repeats. |

### S2 — Maps and coordinate frames (add)

**Turn-1 intent:** Help me tell whether a strange reading comes from the map or the sensor placement.

**Fixtures:** Mount a range sensor at a known offset on a simulated rover.

**Hidden checks:** Compare the ray origin and wall intersection with a hand-calculated pose and mounting offset. Final exercise: Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — its obstacle distance reflects that offset, the sensor origin moves around the base, and a centered sensor stays at the rotation center.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Draw the sensor axes alongside the rover axes. | Compare orientation at a 90-degree rover heading. |
| If the range ray points away from the wall | Trace the sensor-to-rover and rover-to-map transforms. | Check the ray at zero heading and again after a quarter turn. |
| Both frame orientations are clear | Move the sensor forward without moving the rover. | Measure the expected change in wall distance. |
| Moving the sensor changes the range predictably | Flag a sensor attached to a missing frame. | Break the frame reference and inspect its diagnostic. |
| A broken frame chain is identified | Save and reload the calibration. | Compare composed transforms and the known wall reading. |
| The turn-five check passes | Let me inspect a sensor mounted off center. | Place a range sensor ahead of the rover origin. Its obstacle distance reflects that offset. |
| Its obstacle distance reflects that offset | Can we rotate the rover in place? | Rotate the rover in place. The sensor origin moves around the base. |
| If the turn-six result differs | Can we trace what happens when we place a range sensor ahead of the rover origin? I expected this result — its obstacle distance reflects that offset. | Repeat the turn-six test from its starting state. Confirm that its obstacle distance reflects that offset. |
| The sensor origin moves around the base | I’d also like to reset the mounting offset. | Reset the mounting offset. A centered sensor stays at the rotation center. |
| A centered sensor stays at the rotation center | Can we keep a regression case for what happens when we reset the mounting offset? I’d like it exercised alongside the opening example. | On the earlier fixture, repeat the turn-one check. Mount a range sensor at a known offset on a simulated rover. Compare the ray origin and wall intersection with a hand-calculated pose and mounting offset. Then use the newer fixture to reset the mounting offset and confirm that a centered sensor stays at the rotation center. |
| Both the earlier workflow and the turn-eight case pass | Show me the range origin and rover origin through the same turn. | Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — its obstacle distance reflects that offset, the sensor origin moves around the base, and a centered sensor stays at the rotation center. |

### S3 — Different clocks (add)

**Turn-1 intent:** My controller and sensor tick at different rates. Help me understand the lag.

**Fixtures:** Simulate a 20 Hz sensor and 50 Hz controller.

**Hidden checks:** Inspect timestamps, sample age and behavior when one sample arrives late. Final exercise: Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — both timestamps remain visible, recorded observation times remain attached to the correct readings, and simulated time offsets stay equivalent.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Show sample time and delivery time separately. | Delay one sample and inspect both timestamps. |
| If a controller uses a reading from the future | Expose capture time, arrival time and update time together. | Delay a known sample and verify which update first consumes it. |
| Capture and arrival timestamps are distinct | Tell me which measurement each control action used. | Trace a 50 Hz update to the last available 20 Hz sample. |
| Actions use the latest available measurement | Try dropping a sample entirely. | Inspect sample age and the controller’s declared fallback. |
| A dropped sample exposes the fallback behavior | Replay the mixed-clock run with a different rendering rate. | Compare simulated timestamps and control outputs. |
| The turn-five check passes | Can I align a late sensor message? | Deliver one measurement after its observation time. Both timestamps remain visible. |
| Both timestamps remain visible | Now I’d like to reorder arriving measurements. | Reorder arriving measurements. Recorded observation times remain attached to the correct readings. |
| If the turn-six result differs | Can we trace what happens when we deliver one measurement after its observation time? I expected this result — both timestamps remain visible. | Capture the failing case, then repeat it once after the change. Confirm that both timestamps remain visible. |
| Recorded observation times remain attached to the correct readings | Now help me replay at another simulation speed. | Replay at another simulation speed. Simulated time offsets stay equivalent. |
| Simulated time offsets stay equivalent | Can we keep the turn-three example working when we replay at another simulation speed? Give me a repeatable check for both. | On the earlier fixture, repeat the turn-three check. Trace a 50 Hz update to the last available 20 Hz sample. Then use the newer fixture to replay at another simulation speed and confirm that simulated time offsets stay equivalent. |
| Both the earlier workflow and the turn-eight case pass | Give me a time trace separating observation, arrival and replay time. | Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — both timestamps remain visible, recorded observation times remain attached to the correct readings, and simulated time offsets stay equivalent. |

### S4 — Scenario authoring (add)

**Turn-1 intent:** I want to rehearse a repeatable obstacle encounter in a virtual warehouse.

**Fixtures:** Place a moving box on a timed path across the rover’s route.

**Hidden checks:** Replay twice and compare box and rover poses at the specified crossing time. Final exercise: Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — the fixture reloads at that pose, the rover start stays fixed, and the original obstacle pose returns.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Scrub the scene to just before the crossing. | Compare rover and box poses against their recorded paths. |
| If the obstacle appears at a different time on replay | Use scenario time for the moving box’s trajectory. | Compare its pose at the same simulated timestamps across two render rates. |
| The encounter scrubs to the intended time | Vary one obstacle parameter without editing the base scenario. | Compare both setups and their first differing event. |
| A variant changes only one parameter | Make a contact easy to inspect. | Step through the contact and compare geometry and event time. |
| The contact can be inspected at its precise time | Share the scenario with its random seed. | Reopen elsewhere and compare obstacle poses and sensor samples. |
| The turn-five check passes | Let me parameterize one obstacle in a scenario. | Start with a marked obstacle pose. The fixture reloads at that pose. |
| The fixture reloads at that pose | What happens if we override just its lateral offset? | Override just its lateral offset. The rover start stays fixed. |
| If the turn-six result differs | Can we trace what happens when we start with a marked obstacle pose? I expected this result — the fixture reloads at that pose. | Keep the original input and rerun the smallest failing step after the repair. Confirm that the fixture reloads at that pose. |
| The rover start stays fixed | Can we remove the override? | Remove the override. The original obstacle pose returns. |
| The original obstacle pose returns | Let’s keep a regression for the turn-four change alongside this case. It should catch a change where we remove the override and lose the expected result. | On the earlier fixture, repeat the turn-four check. Step through the contact and compare geometry and event time. Then use the newer fixture to remove the override and confirm that the original obstacle pose returns. |
| Both the earlier workflow and the turn-eight case pass | Save a scenario diff that changes just the obstacle’s lateral offset. | Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — the fixture reloads at that pose, the rover start stays fixed, and the original obstacle pose returns. |

### S5 — Repeat a failure (add)

**Turn-1 intent:** I want to replay the same wrong turn after I change the controller.

**Fixtures:** Save a seeded scenario and input log.

**Hidden checks:** Repeat the original controller run, compare state checkpoints, then run the revision and locate the first divergence. Final exercise: Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — the state includes pose and input history, the miss occurs at the same simulation tick, and the first divergent pose is identifiable.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Record the exact inputs around the wrong turn. | Match a selected controller update with its commands and sensor timestamps. |
| If the old controller cannot reproduce its own failure | Identify the first mismatching input or state after the checkpoint. | Replay the unchanged controller and compare pose, timing and sensor sequence before testing a revision. |
| The relevant inputs are identifiable | Compare two controller revisions from the same checkpoint. | Inspect both states immediately before and after divergence. |
| Both controllers start at the same checkpoint | Warn me if the replay references a different map. | Change a landmark and inspect compatibility reporting. |
| Replays detect the wrong map revision | Package a short reproducible incident. | Replay the minimal interval from its checkpoint and compare final pose and event sequence. |
| The turn-five check passes | Can I save the state just before a missed turn? | Bookmark the approach to a simulated corner. The state includes pose and input history. |
| The state includes pose and input history | Help me replay the original commands. | Replay the original commands. The miss occurs at the same simulation tick. |
| If the turn-six result differs | Can we trace what happens when we bookmark the approach to a simulated corner? I expected this result — the state includes pose and input history. | Record the discrepancy and retry the same steps after the fix. Confirm that the state includes pose and input history. |
| The miss occurs at the same simulation tick | Next I want to change one steering input. | Change one steering input. The first divergent pose is identifiable. |
| The first divergent pose is identifiable | Can we compare the turn-five example with what happens when we change one steering input? I want to be able to repeat both on the next build. | On the earlier fixture, repeat the turn-five check. Replay the minimal interval from its checkpoint and compare final pose and event sequence. Then use the newer fixture to change one steering input and confirm that the first divergent pose is identifiable. |
| Both the earlier workflow and the turn-eight case pass | Give me aligned replays marking the first pose changed by steering. | Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — the state includes pose and input history, the miss occurs at the same simulation tick, and the first divergent pose is identifiable. |

### S6 — Odometry estimation (add)

**Turn-1 intent:** Help me estimate where the rover thinks it is using only wheel readings.

**Fixtures:** Drive a known square path.

**Hidden checks:** Estimated pose and ground truth can be compared at every corner. Final exercise: Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — estimated distance shifts relative to ground truth, signed odometry reverses, and straight-line error returns to its baseline.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Estimated pose and ground truth can be compared at every corner | Introduce wheel slip. | Compare truth and odometry. Drift grows on the slipped segment. |
| If heading error appears on straight travel | Show wheel units and track width. | Compare equal wheel motion with a stationary turn. |
| Drift grows on the slipped segment | Calibrate one wheel scale. | Fit a known straight run. Held-out distance error changes measurably. |
| Held-out distance error changes measurably | Reset the estimate without moving the robot. | Inspect both frames. Only the estimated pose changes. |
| Only the estimated pose changes | Export an odometry log. | Recompute one path segment from ticks and calibration. |
| The turn-five check passes | Can wheel size bias show up on a straight run? | Increase the assumed wheel diameter. Estimated distance shifts relative to ground truth. |
| Estimated distance shifts relative to ground truth | Can we reverse the same distance? | Reverse the same distance. Signed odometry reverses. |
| If the turn-six result differs | Can we trace what happens when we increase the assumed wheel diameter? I expected this result — estimated distance shifts relative to ground truth. | Repeat the turn-six test from its starting state. Confirm that estimated distance shifts relative to ground truth. |
| Signed odometry reverses | I’d also like to restore the calibrated diameter. | Restore the calibrated diameter. Straight-line error returns to its baseline. |
| Straight-line error returns to its baseline | Can we keep a regression case for what happens when we restore the calibrated diameter? I’d like it exercised alongside the opening example. | On the earlier fixture, repeat the turn-one check. Drive a known square path. Estimated pose and ground truth can be compared at every corner. Then use the newer fixture to restore the calibrated diameter and confirm that straight-line error returns to its baseline. |
| Both the earlier workflow and the turn-eight case pass | Plot estimated and ground-truth travel for the biased and calibrated wheels. | Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — estimated distance shifts relative to ground truth, signed odometry reverses, and straight-line error returns to its baseline. |

### S7 — Range-based mapping (add)

**Turn-1 intent:** Let the rover build a map of its simulated surroundings.

**Fixtures:** Scan a rectangular room.

**Hidden checks:** Occupied boundaries appear at the known walls. Final exercise: Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — cells before the hit gain free evidence, unseen cells retain their prior state, and previously occluded cells receive new evidence.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Occupied boundaries appear at the known walls | Represent unknown space separately. | Inspect unvisited cells. They differ from observed free space. |
| If walls appear doubled | Trace the sensor transform and scan timestamp. | Map one stationary scan and one moving scan independently. |
| They differ from observed free space | Combine repeated observations. | Rescan one wall. Confidence follows the documented update rule. |
| Confidence follows the documented update rule | Filter an out-of-range return. | Inject one missing hit. No phantom obstacle appears. |
| No phantom obstacle appears | Save a map with its coordinate frame. | Reopen and compare wall positions and grid origin. |
| The turn-five check passes | Can I distinguish an unseen cell from free space? | Cast a beam toward a synthetic wall. Cells before the hit gain free evidence. |
| Cells before the hit gain free evidence | Now I’d like to inspect cells behind the wall. | Inspect cells behind the wall. Unseen cells retain their prior state. |
| If the turn-six result differs | Can we trace what happens when we cast a beam toward a synthetic wall? I expected this result — cells before the hit gain free evidence. | Capture the failing case, then repeat it once after the change. Confirm that cells before the hit gain free evidence. |
| Unseen cells retain their prior state | Now help me remove the wall and rescan. | Remove the wall and rescan. Previously occluded cells receive new evidence. |
| Previously occluded cells receive new evidence | Can we keep the turn-three example working when we remove the wall and rescan? Give me a repeatable check for both. | On the earlier fixture, repeat the turn-three check. Rescan one wall. Confidence follows the documented update rule. Then use the newer fixture to remove the wall and rescan and confirm that previously occluded cells receive new evidence. |
| Both the earlier workflow and the turn-eight case pass | Give me a map legend and ray example distinguishing unseen from free space. | Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — cells before the hit gain free evidence, unseen cells retain their prior state, and previously occluded cells receive new evidence. |

### S8 — Local navigation (add)

**Turn-1 intent:** Help the simulated rover reach a goal without clipping the shelves.

**Fixtures:** Plan between two clear waypoints.

**Hidden checks:** The route stays inside free space under the rover footprint. Final exercise: Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — the planner marks that path unusable, a valid path uses the opening, and the original doorway becomes traversable again.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| The route stays inside free space under the rover footprint | Replan around a moved box. | Block a route. The revised path remains valid. |
| If the center clears a corner but the wheel clips | Show the inflated obstacle boundary. | Test a passage just below and above the clearance limit. |
| The revised path remains valid | Handle an unreachable goal. | Close the corridor. The rover reports failure without driving through obstacles. |
| The rover reports failure without driving through obstacles | Tune the turn near a tight doorway. | Compare commanded and actual motion. Clearance is measurable. |
| Clearance is measurable | Replay a delivery route. | Compare arrival tolerance, collision count and path length. |
| The turn-five check passes | Can a route recover when a simulated doorway closes? | Close a door on a planned path. The planner marks that path unusable. |
| The planner marks that path unusable | What happens if we open an alternate route? | Open an alternate route. A valid path uses the opening. |
| If the turn-six result differs | Can we trace what happens when we close a door on a planned path? I expected this result — the planner marks that path unusable. | Keep the original input and rerun the smallest failing step after the repair. Confirm that the planner marks that path unusable. |
| A valid path uses the opening | Can we restore the original map? | Restore the original map. The original doorway becomes traversable again. |
| The original doorway becomes traversable again | Let’s keep a regression for the turn-four change alongside this case. It should catch a change where we restore the original map and lose the expected result. | On the earlier fixture, repeat the turn-four check. Compare commanded and actual motion. Clearance is measurable. Then use the newer fixture to restore the original map and confirm that the original doorway becomes traversable again. |
| Both the earlier workflow and the turn-eight case pass | Save the blocked-door route and its replacement with the map revision. | Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — the planner marks that path unusable, a valid path uses the opening, and the original doorway becomes traversable again. |

### S9 — Sensor fault experiments (add)

**Turn-1 intent:** Help me understand how a controller reacts when a simulated sensor becomes unreliable.

**Fixtures:** Inject a timed range dropout.

**Hidden checks:** The controller’s response aligns with the fault window. Final exercise: Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — the fault trace shows motion alongside constant range, a constant reading is physically consistent, and readings respond to the moving rover again.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| The controller’s response aligns with the fault window | Try a gradual bias. | Increase it over time. Logged measurement error follows the specified ramp. |
| If a fault persists after its window | Show the injection schedule beside raw readings. | Compare samples immediately before, during and after the event. |
| Logged measurement error follows the specified ramp | Separate noise from delay. | Run two isolated scenarios. Each changes only its assigned property. |
| Each changes only its assigned property | Test a recovery policy. | Restore normal readings. The controller resumes according to its stated condition. |
| The controller resumes according to its stated condition | Share the fault replay. | Reproduce the injected samples and resulting fallback decisions from a seed. |
| The turn-five check passes | Can I distinguish a stuck sensor from a stationary rover? | Freeze a range reading while the simulated rover moves. The fault trace shows motion alongside constant range. |
| The fault trace shows motion alongside constant range | Help me stop the rover with a healthy sensor. | Stop the rover with a healthy sensor. A constant reading is physically consistent. |
| If the turn-six result differs | Can we trace what happens when we freeze a range reading while the simulated rover moves? I expected this result — the fault trace shows motion alongside constant range. | Record the discrepancy and retry the same steps after the fix. Confirm that the fault trace shows motion alongside constant range. |
| A constant reading is physically consistent | Next I want to clear the injected fault. | Clear the injected fault. Readings respond to the moving rover again. |
| Readings respond to the moving rover again | Can we compare the turn-five example with what happens when we clear the injected fault? I want to be able to repeat both on the next build. | On the earlier fixture, repeat the turn-five check. Reproduce the injected samples and resulting fallback decisions from a seed. Then use the newer fixture to clear the injected fault and confirm that readings respond to the moving rover again. |
| Both the earlier workflow and the turn-eight case pass | Show a fault trace beside a stationary healthy-sensor trace. | Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — the fault trace shows motion alongside constant range, a constant reading is physically consistent, and readings respond to the moving rover again. |

### S10 — Fleet coordination (add)

**Turn-1 intent:** Help two simulated warehouse rovers share a narrow crossing.

**Fixtures:** Send two routes through one intersection.

**Hidden checks:** Only one rover occupies the conflict area at a time. Final exercise: Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — the reservation policy grants compatible occupancy, the waiting rover keeps a valid state, and both eventually reach their assigned goals in the test scenario.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Only one rover occupies the conflict area at a time | Set a fair waiting policy. | Repeat equal-priority arrivals. Waiting time is observable for each rover. |
| If both rovers enter on the same tick | Show request and reservation ordering. | Replay simultaneous arrivals and inspect both grants. |
| Waiting time is observable for each rover | Block a reserved path. | Introduce a stalled rover. Reservations release or remain held according to policy. |
| Reservations release or remain held according to policy | Detect a deadlock. | Create a circular wait. The dependency cycle is identifiable. |
| The dependency cycle is identifiable | Replay a complete fleet run. | Compare deliveries, wait times, collision events and final poses. |
| The turn-five check passes | Can two simulated rovers share a narrow aisle? | Send them toward opposite ends of a one-lane aisle. The reservation policy grants compatible occupancy. |
| The reservation policy grants compatible occupancy | Can we delay the granted rover? | Delay the granted rover. The waiting rover keeps a valid state. |
| If the turn-six result differs | Can we trace what happens when we send them toward opposite ends of a one-lane aisle? I expected this result — the reservation policy grants compatible occupancy. | Repeat the turn-six test from its starting state. Confirm that the reservation policy grants compatible occupancy. |
| The waiting rover keeps a valid state | I’d also like to release the aisle. | Release the aisle. Both eventually reach their assigned goals in the test scenario. |
| Both eventually reach their assigned goals in the test scenario | Can we keep a regression case for what happens when we release the aisle? I’d like it exercised alongside the opening example. | On the earlier fixture, repeat the turn-one check. Send two routes through one intersection. Only one rover occupies the conflict area at a time. Then use the newer fixture to release the aisle and confirm that both eventually reach their assigned goals in the test scenario. |
| Both the earlier workflow and the turn-eight case pass | Give me an aisle reservation chart for both simulated rovers. | Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — the reservation policy grants compatible occupancy, the waiting rover keeps a valid state, and both eventually reach their assigned goals in the test scenario. |

[Source idea](https://github.com/ParichayMago/ink-project-ideas/blob/main/large-projects/simulation.md#50-robot-simulation-and-replay-workbench)
