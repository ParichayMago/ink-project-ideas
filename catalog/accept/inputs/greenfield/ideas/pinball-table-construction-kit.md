# pinball-table-construction-kit — Pinball table construction kit

## Persona

Original pinball table designer who tests changes on a small, repeatable example before asking for more.

## Stack

- Language: C++
- Build: cmake -S . -B build && cmake --build build
- Test: ctest --test-dir build --output-on-failure
- Marker: CMakeLists.txt
- Starter: Start with a CMake C++ executable and a CTest smoke test that prints the project name and a local smoke check.

## Product thinking

I work as a original pinball table designer and need this tool for my local workflow. A designer builds desktop pinball tables and tunes shots through repeatable playbacks. Fast collision detection, moving flippers, gameplay events, and deterministic replay meet at millisecond boundaries.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **First table** (add) | Let me build a table where the ball rolls, hits a bumper, and returns predictably. | Compare mirrored trajectories and check collisions at low and high speed. Final exercise: Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — its path can be replayed from the same state, lateral drift follows the slope, and the reference drop returns within simulation tolerance. | Drop a ball onto a symmetric fixture. | See S1 | None new |
| 2 | **Playfield editor** (add) | I want to sketch a table, try a shot, and get straight back to shaping it. | Move one rail, play-test its new boundary, and verify the editor camera and selection survive the round trip. Final exercise: Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — moving the group preserves their offset, the copy has a distinct bumper identity, and only the original bumper scores. | Draw two rails and a bumper, enter play, and return to the same editor view. | See S2 | None new |
| 3 | **Flipper feel** (add) | Let me tune a shot without launching the ball from scratch every time. | Compare apex, contact count and whether a fast shot tunnels through a thin wall. Final exercise: Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — contact occurs on its collision surface, the rebound difference is observable, and its contact and rebound repeat. | Replay identical launch and flipper timings. | See S3 | None new |
| 4 | **Targets and multiball** (add) | I want a bank of targets to earn a second ball and make the table feel like a game. | Complete the bank once and confirm exactly one additional ball appears. Final exercise: Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — play continues with the survivor, its score counts once, and the ball-end event fires once. | Hit three targets in order and count balls released. | See S4 | None new |
| 5 | **Rules and sharing** (add) | I want someone else to play the same table and chase the same objectives. | Check scoring events, reset behavior and final ball state. Final exercise: Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — each table uses its own score, rules stay unchanged, and its award matches its own rule sheet. | Package a table with a three-target sequence and replay it elsewhere. | See S5 | None new |
| 6 | **Plunger and skill shot** (add) | Give the table an opening shot I can learn by feel. | Measured launch speed follows the chosen pullback curve. Final exercise: Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — travel distances differ on the same launch lane, launch follows the defined hold rule, and its ball reaches the same reference area. | Launch the same ball at three marked pullback distances. | See S6 | None new |
| 7 | **Nudging and tilt** (add) | Let a player save a ball with a nudge, but make repeated hard nudges matter. | Its motion follows the selected direction. Final exercise: Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — play continues, the meter reflects decay, and scoring follows the tilted rule. | Apply one recorded nudge to a resting ball. | See S7 | None new |
| 8 | **Mechanical toys and ramps** (add) | Help me build an elevated ramp that feeds a moving toy. | The ball enters and exits at the marked positions. Final exercise: Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — their distinct heights prevent a false collision, same-surface contacts still occur, and the blocked ball remains on its intended surface. | Shoot a controlled feed up a ramp. | See S8 | None new |
| 9 | **Multiplayer and tournament rules** (add) | Let friends share the table and keep a fair record of their game. | Turns, scores and remaining balls match the selected rules. Final exercise: Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — only that player’s counter increments, turn order follows the selected rules, and extra-ball counters return to their initial state. | Two players finish their first balls. | See S9 | None new |
| 10 | **Tournament replay verification** (add) | Help a tournament director verify a submitted score on the released table. | Scores and target events agree at every checkpoint. Final exercise: Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — the scoring event sequence matches its reference, simulation events remain the same, and the first changed event or state is identifiable. | Replay a known challenge recording. | See S10 | None new |

## Session plans

### S1 — First table (add)

**Turn-1 intent:** Let me build a table where the ball rolls, hits a bumper, and returns predictably.

**Fixtures:** Drop a ball onto a symmetric fixture.

**Hidden checks:** Compare mirrored trajectories and check collisions at low and high speed. Final exercise: Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — its path can be replayed from the same state, lateral drift follows the slope, and the reference drop returns within simulation tolerance.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Show me where the first bumper contact occurs. | Drop the ball at a marked offset and compare the contact point with the visible edge. |
| If the mirrored drop veers to one side | Help me see the contact normal on each bumper hit. | Mirror the launch and compare first-contact position and outgoing velocity. |
| The two drops give comparable contacts | Let me change the table slope and try the same drop. | Compare time to a downstream gate with both slopes. |
| The slope changes travel time predictably | Help me hear one hit per real impact. | Separate a resting contact from three distinct bounces and count sound events. |
| One impact produces one hit event | Save this little test table. | Reopen, drop from the same point and compare the ball’s first three rebounds. |
| The turn-five check passes | Can I repeat a drop from a marked point? | Release the ball above a flat test lane. Its path can be replayed from the same state. |
| Its path can be replayed from the same state | What happens if we rotate the lane slightly? | Rotate the lane slightly. Lateral drift follows the slope. |
| If the turn-six result differs | Can we trace what happens when we release the ball above a flat test lane? I expected this result — its path can be replayed from the same state. | Keep the original input and rerun the smallest failing step after the repair. Confirm that its path can be replayed from the same state. |
| Lateral drift follows the slope | Can we restore the old angle? | Restore the old angle. The reference drop returns within simulation tolerance. |
| The reference drop returns within simulation tolerance | Let’s keep a regression for the turn-four change alongside this case. It should catch a change where we restore the old angle and lose the expected result. | On the earlier fixture, repeat the turn-four check. Separate a resting contact from three distinct bounces and count sound events. Then use the newer fixture to restore the old angle and confirm that the reference drop returns within simulation tolerance. |
| Both the earlier workflow and the turn-eight case pass | Give me the marked release point and both replayed ball paths. | Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — its path can be replayed from the same state, lateral drift follows the slope, and the reference drop returns within simulation tolerance. |

### S2 — Playfield editor (add)

**Turn-1 intent:** I want to sketch a table, try a shot, and get straight back to shaping it.

**Fixtures:** Draw two rails and a bumper, enter play, and return to the same editor view.

**Hidden checks:** Move one rail, play-test its new boundary, and verify the editor camera and selection survive the round trip. Final exercise: Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — moving the group preserves their offset, the copy has a distinct bumper identity, and only the original bumper scores.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Move a rail without a hidden collision edge staying behind. | Roll a ball through the old position and into the new one. |
| If the drawing and collision rail disagree | Show the playable outline over the editor geometry. | Roll a slow ball along both the old and new positions of a moved rail. |
| The visible rail matches its collision surface | Let me mirror a lane around the centerline. | Compare rail endpoints and travel paths for symmetric launches. |
| Mirrored lanes give symmetric paths | Snap close endpoints while leaving an intentional gap open. | Test a joined corner and a ball-width passage. |
| Snapped joints and intentional gaps behave differently | Undo an edit after a test shot. | Compare geometry before the edit and after undo and replay the original drop. |
| The turn-five check passes | Can I move a bumper without its label drifting? | Group a bumper with its score label. Moving the group preserves their offset. |
| Moving the group preserves their offset | Help me duplicate the group. | Duplicate the group. The copy has a distinct bumper identity. |
| If the turn-six result differs | Can we trace what happens when we group a bumper with its score label? I expected this result — moving the group preserves their offset. | Record the discrepancy and retry the same steps after the fix. Confirm that moving the group preserves their offset. |
| The copy has a distinct bumper identity | Next I want to undo the duplication. | Undo the duplication. Only the original bumper scores. |
| Only the original bumper scores | Can we compare the turn-five example with what happens when we undo the duplication? I want to be able to repeat both on the next build. | On the earlier fixture, repeat the turn-five check. Compare geometry before the edit and after undo and replay the original drop. Then use the newer fixture to undo the duplication and confirm that only the original bumper scores. |
| Both the earlier workflow and the turn-eight case pass | Give me a table edit showing the bumper still owns its score trigger. | Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — moving the group preserves their offset, the copy has a distinct bumper identity, and only the original bumper scores. |

### S3 — Flipper feel (add)

**Turn-1 intent:** Let me tune a shot without launching the ball from scratch every time.

**Fixtures:** Replay identical launch and flipper timings.

**Hidden checks:** Compare apex, contact count and whether a fast shot tunnels through a thin wall. Final exercise: Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — contact occurs on its collision surface, the rebound difference is observable, and its contact and rebound repeat.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Let me replay the same feed into the flipper. | Check the incoming position and velocity match before each attempt. |
| If identical flipper inputs produce different shots | Pin the input to the same physics tick on both replays. | Compare incoming velocity, flipper angle at contact and shot apex. |
| Identical feeds reach the same contact state | Give me a slow-motion view of the instant the bat catches the ball. | Inspect contact frames and outgoing angle at the normal physics tick rate. |
| Slow motion reveals the impact clearly | I’d like a gentle tap to feel different from holding the button. | Compare timed input traces, flipper motion and shot apex. |
| Tap and hold produce distinguishable shots | Keep the tuned shot reproducible at different display refresh rates. | Replay at two render rates and compare physics events at the same ticks. |
| The turn-five check passes | Let me test a live catch. | Drop a ball onto a held flipper. Contact occurs on its collision surface. |
| Contact occurs on its collision surface | Can we vary the release tick by one? | Vary the release tick by one. The rebound difference is observable. |
| If the turn-six result differs | Can we trace what happens when we drop a ball onto a held flipper? I expected this result — contact occurs on its collision surface. | Repeat the turn-six test from its starting state. Confirm that contact occurs on its collision surface. |
| The rebound difference is observable | I’d also like to repeat the earlier release tick. | Repeat the earlier release tick. Its contact and rebound repeat. |
| Its contact and rebound repeat | Can we keep a regression case for what happens when we repeat the earlier release tick? I’d like it exercised alongside the opening example. | On the earlier fixture, repeat the turn-one check. Replay identical launch and flipper timings. Compare apex, contact count and whether a fast shot tunnels through a thin wall. Then use the newer fixture to repeat the earlier release tick and confirm that its contact and rebound repeat. |
| Both the earlier workflow and the turn-eight case pass | Show me the contact ticks for the two flipper release timings. | Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — contact occurs on its collision surface, the rebound difference is observable, and its contact and rebound repeat. |

### S4 — Targets and multiball (add)

**Turn-1 intent:** I want a bank of targets to earn a second ball and make the table feel like a game.

**Fixtures:** Hit three targets in order and count balls released.

**Hidden checks:** Complete the bank once and confirm exactly one additional ball appears. Final exercise: Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — play continues with the survivor, its score counts once, and the ball-end event fires once.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Show which target in the sequence is still missing. | Hit the first two out of order and inspect the rule and lights. |
| If the target bank releases an extra ball | Show the switch events behind each release. | Hold the final switch down and count rule completions and live balls. |
| The partial target sequence is visible | Make a held switch count once. | Hold then release and reenter a target and compare events. |
| A held switch advances the rule only once | Drain one of two balls without ending the whole turn. | Inspect live-ball count, player state and retained score. |
| One drained ball leaves the other in play | Reset a new game cleanly. | Check ball count, targets, lamps and score after a multiball round. |
| The turn-five check passes | Can a drained multiball leave the table live? | Release two balls and drain one. Play continues with the survivor. |
| Play continues with the survivor | Now I’d like to hit a target with the surviving ball. | Hit a target with the surviving ball. Its score counts once. |
| If the turn-six result differs | Can we trace what happens when we release two balls and drain one? I expected this result — play continues with the survivor. | Capture the failing case, then repeat it once after the change. Confirm that play continues with the survivor. |
| Its score counts once | Now help me drain the final ball. | Drain the final ball. The ball-end event fires once. |
| The ball-end event fires once | Can we keep the turn-three example working when we drain the final ball? Give me a repeatable check for both. | On the earlier fixture, repeat the turn-three check. Hold then release and reenter a target and compare events. Then use the newer fixture to drain the final ball and confirm that the ball-end event fires once. |
| Both the earlier workflow and the turn-eight case pass | Give me an event log with both drains and the single ball-end event. | Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — play continues with the survivor, its score counts once, and the ball-end event fires once. |

### S5 — Rules and sharing (add)

**Turn-1 intent:** I want someone else to play the same table and chase the same objectives.

**Fixtures:** Package a table with a three-target sequence and replay it elsewhere.

**Hidden checks:** Check scoring events, reset behavior and final ball state. Final exercise: Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — each table uses its own score, rules stay unchanged, and its award matches its own rule sheet.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Bundle the table’s lights and sounds with its geometry. | Open the package from another directory and trigger each asset. |
| If the shared table scores differently | Tell me which rule or table revision the replay used. | Compare event order and score at the first differing target hit. |
| A relocated package finds its assets | Keep high scores scoped to a table revision. | Edit a rule and inspect how records from the earlier revision are labeled. |
| Scores are associated with the correct rules | Tell me when a replay belongs to a different layout. | Move a bumper and load the old replay against both revisions. |
| A mismatched table is identified on replay | Give someone a playable build and a reproducible challenge. | Replay a fixed launch in a clean profile and compare target events, score and final drain. |
| The turn-five check passes | Can two tables share art and keep separate rules? | Duplicate a table and change one target award. Each table uses its own score. |
| Each table uses its own score | What happens if we update a shared image asset? | Update a shared image asset. Rules stay unchanged. |
| If the turn-six result differs | Can we trace what happens when we duplicate a table and change one target award? I expected this result — each table uses its own score. | Keep the original input and rerun the smallest failing step after the repair. Confirm that each table uses its own score. |
| Rules stay unchanged | Can we reopen the distributed copy? | Reopen the distributed copy. Its award matches its own rule sheet. |
| Its award matches its own rule sheet | Let’s keep a regression for the turn-four change alongside this case. It should catch a change where we reopen the distributed copy and lose the expected result. | On the earlier fixture, repeat the turn-four check. Move a bumper and load the old replay against both revisions. Then use the newer fixture to reopen the distributed copy and confirm that its award matches its own rule sheet. |
| Both the earlier workflow and the turn-eight case pass | Give me a shareable table copy with its own target award. | Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — each table uses its own score, rules stay unchanged, and its award matches its own rule sheet. |

### S6 — Plunger and skill shot (add)

**Turn-1 intent:** Give the table an opening shot I can learn by feel.

**Fixtures:** Launch the same ball at three marked pullback distances.

**Hidden checks:** Measured launch speed follows the chosen pullback curve. Final exercise: Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — travel distances differ on the same launch lane, launch follows the defined hold rule, and its ball reaches the same reference area.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Measured launch speed follows the chosen pullback curve | Add a skill-shot lane. | Aim two repeatable launch strengths. Only the one reaching the marked lane earns the award. |
| If identical releases give different speeds | Record pullback at the physics tick that accepted release. | Replay the same release against a stationary ball. |
| Only the one reaching the marked lane earns the award | Let a weak plunge roll back. | Launch below the gate threshold. The ball returns to the shooter lane. |
| The ball returns to the shooter lane | Tune the playable window. | Move one guide rail. The range of scoring pullbacks changes measurably. |
| The range of scoring pullbacks changes measurably | Save the challenge with the table. | Replay low, middle and high reference launches after reopening. |
| The turn-five check passes | Let me compare two marked plunger pulls. | Release from two marked strengths. Travel distances differ on the same launch lane. |
| Travel distances differ on the same launch lane | Help me hold before releasing the same pull. | Hold before releasing the same pull. Launch follows the defined hold rule. |
| If the turn-six result differs | Can we trace what happens when we release from two marked strengths? I expected this result — travel distances differ on the same launch lane. | Record the discrepancy and retry the same steps after the fix. Confirm that travel distances differ on the same launch lane. |
| Launch follows the defined hold rule | Next I want to retry the weaker pull. | Retry the weaker pull. Its ball reaches the same reference area. |
| Its ball reaches the same reference area | Can we compare the turn-five example with what happens when we retry the weaker pull? I want to be able to repeat both on the next build. | On the earlier fixture, repeat the turn-five check. Replay low, middle and high reference launches after reopening. Then use the newer fixture to retry the weaker pull and confirm that its ball reaches the same reference area. |
| Both the earlier workflow and the turn-eight case pass | Mark the plunger pull and the ball’s farthest point on the launch lane. | Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — travel distances differ on the same launch lane, launch follows the defined hold rule, and its ball reaches the same reference area. |

### S7 — Nudging and tilt (add)

**Turn-1 intent:** Let a player save a ball with a nudge, but make repeated hard nudges matter.

**Fixtures:** Apply one recorded nudge to a resting ball.

**Hidden checks:** Its motion follows the selected direction. Final exercise: Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — play continues, the meter reflects decay, and scoring follows the tilted rule.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Its motion follows the selected direction | Accumulate tilt warnings. | Send a known series of nudges. Warnings occur at the chosen thresholds. |
| If the nudge changes with rendering rate | Apply the impulse at a fixed simulation tick. | Replay at two display rates and compare velocity immediately after impact. |
| Warnings occur at the chosen thresholds | Let the tilt meter settle. | Pause nudging for a fixed interval. The meter decays predictably. |
| The meter decays predictably | Disable scoring for a tilted ball. | Hit a target after tilt. The event registers without adding points. |
| The event registers without adding points | Reset correctly between balls. | Drain the tilted ball and verify the next player’s allowed controls and score. |
| The turn-five check passes | Can a warning expire before the next nudge? | Issue a nudge below the tilt threshold. Play continues. |
| Play continues | Can we apply another after the configured decay interval? | Apply another after the configured decay interval. The meter reflects decay. |
| If the turn-six result differs | Can we trace what happens when we issue a nudge below the tilt threshold? I expected this result — play continues. | Repeat the turn-six test from its starting state. Confirm that play continues. |
| The meter reflects decay | I’d also like to cross the tilt threshold during a ball. | Cross the tilt threshold during a ball. Scoring follows the tilted rule. |
| Scoring follows the tilted rule | Can we keep a regression case for what happens when we cross the tilt threshold during a ball? I’d like it exercised alongside the opening example. | On the earlier fixture, repeat the turn-one check. Apply one recorded nudge to a resting ball. Its motion follows the selected direction. Then use the newer fixture to cross the tilt threshold during a ball and confirm that scoring follows the tilted rule. |
| Both the earlier workflow and the turn-eight case pass | Show warnings, decay and the eventual tilt on the same timeline. | Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — play continues, the meter reflects decay, and scoring follows the tilted rule. |

### S8 — Mechanical toys and ramps (add)

**Turn-1 intent:** Help me build an elevated ramp that feeds a moving toy.

**Fixtures:** Shoot a controlled feed up a ramp.

**Hidden checks:** The ball enters and exits at the marked positions. Final exercise: Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — their distinct heights prevent a false collision, same-surface contacts still occur, and the blocked ball remains on its intended surface.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| The ball enters and exits at the marked positions | Add a diverter gate. | Toggle at a known tick. Each position routes the ball to its intended lane. |
| If the ball hits a rail below the ramp | Show collision layers by height. | Compare a ground-level shot with the elevated return. |
| Each position routes the ball to its intended lane | Drive a rotating target. | Compare two phases. Contact uses the toy’s current pose. |
| Contact uses the toy’s current pose | Recover a ball trapped on the toy. | Run the search sequence. The ball returns without being duplicated. |
| The ball returns without being duplicated | Package the mechanism as a reusable assembly. | Place it on another table and replay its reference shot. |
| The turn-five check passes | Can a ramp carry a ball over a lower lane? | Roll one ball above another at the crossing. Their distinct heights prevent a false collision. |
| Their distinct heights prevent a false collision | Now I’d like to send two balls down the same ramp. | Send two balls down the same ramp. Same-surface contacts still occur. |
| If the turn-six result differs | Can we trace what happens when we roll one ball above another at the crossing? I expected this result — their distinct heights prevent a false collision. | Capture the failing case, then repeat it once after the change. Confirm that their distinct heights prevent a false collision. |
| Same-surface contacts still occur | Now help me block the ramp exit. | Block the ramp exit. The blocked ball remains on its intended surface. |
| The blocked ball remains on its intended surface | Can we keep the turn-three example working when we block the ramp exit? Give me a repeatable check for both. | On the earlier fixture, repeat the turn-three check. Compare two phases. Contact uses the toy’s current pose. Then use the newer fixture to block the ramp exit and confirm that the blocked ball remains on its intended surface. |
| Both the earlier workflow and the turn-eight case pass | Give me a side view proving the two balls crossed at different heights. | Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — their distinct heights prevent a false collision, same-surface contacts still occur, and the blocked ball remains on its intended surface. |

### S9 — Multiplayer and tournament rules (add)

**Turn-1 intent:** Let friends share the table and keep a fair record of their game.

**Fixtures:** Two players finish their first balls.

**Hidden checks:** Turns, scores and remaining balls match the selected rules. Final exercise: Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — only that player’s counter increments, turn order follows the selected rules, and extra-ball counters return to their initial state.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Turns, scores and remaining balls match the selected rules | Award an extra ball mid-turn. | Trigger the award once. The correct player gets the extra ball. |
| If one player inherits another’s bonus | Trace bonus ownership through the drain. | Give each player different lit targets and inspect the switch. |
| The correct player gets the extra ball | Support a tournament setup. | Enable fixed settings. Random or configurable awards follow the declared rules. |
| Random or configurable awards follow the declared rules | Handle a last-ball tie. | Run a tied fixture. The selected tie policy is explicit. |
| The selected tie policy is explicit | Reopen an interrupted multiplayer game. | Verify active player, bonus state, remaining balls and score. |
| The turn-five check passes | Can an extra ball belong to the right player? | Award player two an extra ball. Only that player’s counter increments. |
| Only that player’s counter increments | What happens if we finish the extra ball? | Finish the extra ball. Turn order follows the selected rules. |
| If the turn-six result differs | Can we trace what happens when we award player two an extra ball? I expected this result — only that player’s counter increments. | Keep the original input and rerun the smallest failing step after the repair. Confirm that only that player’s counter increments. |
| Turn order follows the selected rules | Can we start a fresh match? | Start a fresh match. Extra-ball counters return to their initial state. |
| Extra-ball counters return to their initial state | Let’s keep a regression for the turn-four change alongside this case. It should catch a change where we start a fresh match and lose the expected result. | On the earlier fixture, repeat the turn-four check. Run a tied fixture. The selected tie policy is explicit. Then use the newer fixture to start a fresh match and confirm that extra-ball counters return to their initial state. |
| Both the earlier workflow and the turn-eight case pass | Prepare a two-player score sheet showing who received the extra ball. | Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — only that player’s counter increments, turn order follows the selected rules, and extra-ball counters return to their initial state. |

### S10 — Tournament replay verification (add)

**Turn-1 intent:** Help a tournament director verify a submitted score on the released table.

**Fixtures:** Replay a known challenge recording.

**Hidden checks:** Scores and target events agree at every checkpoint. Final exercise: Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — the scoring event sequence matches its reference, simulation events remain the same, and the first changed event or state is identifiable.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Scores and target events agree at every checkpoint | Identify incompatible builds before replay. | Change the physics revision. Compatibility is reported before judging the score. |
| If the first score mismatch is hard to explain | Align the input tick, contact and rule event. | Compare the disputed shot against its reference checkpoint. |
| Compatibility is reported before judging the score | Locate a changed input. | Modify one flipper press. The first divergent event is identified. |
| The first divergent event is identified | Inspect the disputed sequence slowly. | Replay at half display speed. Simulation checkpoints stay identical. |
| Simulation checkpoints stay identical | Issue an auditable result. | Match table revision, rules, input recording and final score to the verification record. |
| The turn-five check passes | Can I check a replay after changing display settings? | Replay a fixed table run. The scoring event sequence matches its reference. |
| The scoring event sequence matches its reference | Help me change camera zoom only. | Change camera zoom only. Simulation events remain the same. |
| If the turn-six result differs | Can we trace what happens when we replay a fixed table run? I expected this result — the scoring event sequence matches its reference. | Record the discrepancy and retry the same steps after the fix. Confirm that the scoring event sequence matches its reference. |
| Simulation events remain the same | Next I want to alter one input tick. | Alter one input tick. The first changed event or state is identifiable. |
| The first changed event or state is identifiable | Can we compare the turn-five example with what happens when we alter one input tick? I want to be able to repeat both on the next build. | On the earlier fixture, repeat the turn-five check. Match table revision, rules, input recording and final score to the verification record. Then use the newer fixture to alter one input tick and confirm that the first changed event or state is identifiable. |
| Both the earlier workflow and the turn-eight case pass | Give me a replay comparison marking the first event changed by the input edit. | Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — the scoring event sequence matches its reference, simulation events remain the same, and the first changed event or state is identifiable. |

[Source idea](https://github.com/ParichayMago/ink-project-ideas/blob/main/large-projects/simulation.md#45-pinball-table-construction-kit)
