# railway-timetable-simulator — Railway timetable simulator

## Persona

Railway timetable planner who tests changes on a small, repeatable example before asking for more.

## Stack

- Language: Rust
- Build: cargo build --offline
- Test: cargo test --offline
- Marker: Cargo.toml
- Starter: Start with a Cargo binary with src/main.rs that prints the project name and a local smoke check.

## Product thinking

I work as a railway timetable planner and need this tool for my local workflow. A timetable designer explores how a small delay spreads through a network of trains and platforms. Track occupancy, scheduling constraints, event ordering, and competing recovery choices interact across a whole service day.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Single line** (add) | Let me schedule two trains over a line with one passing loop. | Verify each run time from the fixture and check that two opposing trains never occupy the same exclusive block. Final exercise: Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — both complete the route without sharing an occupied single-track block, the meet time changes, and the resulting conflict or wait is visible. | Verify each run time from the fixture and check that two opposing trains never occupy the same exclusive block. | See S1 | None new |
| 2 | **Platforms and dwell** (add) | I want station stops to matter to the service plan. | Delay the first departure and verify the second train enters only after the platform is released. Final exercise: Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — dwell follows the boarding model, boarding capacity changes as specified, and an empty train still observes the minimum. | Schedule two trains calling at a station with one available platform. | See S2 | None new |
| 3 | **Junction conflicts** (reliability) | Show me where a delayed train makes another service wait. | Identify the first conflict, the affected connection, and the priority rule that resolved it. Final exercise: Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — the dispatch rule identifies the winner, priority follows the declared rule, and the waiting route becomes available. | Add a junction and a five-minute delay. | See S3 | None new |
| 4 | **Rolling-stock diagrams** (add) | Help me keep a vehicle’s next trip consistent with where its last trip ended. | Delay the first service and check that the return cannot use the same vehicle before turnaround completes. Final exercise: Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — the planned unit link is visible, the infeasible turn is flagged, and the next service has one valid assignment. | Link two services with a minimum turnaround time. | See S4 | None new |
| 5 | **Compare recovery plans** (reliability) | I want to try holding a connection and see who gains or loses. | Check passenger connections, platform conflicts and reproducibility for each timeline. Final exercise: Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — both start from the same state, missed connections enter the comparison, and its reported delay totals repeat. | Replay the same initial delay under two policies. | See S5 | None new |
| 6 | **Passenger demand** (add) | Help me see which passengers a timetable serves poorly. | Boarded, waiting and arrived counts reconcile. Final exercise: Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — the first train leaves a residual queue, it boards from the remaining queue, and boarded plus waiting passengers equals the original queue. | Load a small origin-destination matrix. | See S6 | None new |
| 7 | **Engineering possessions** (add) | Help me run a modified timetable around a temporary track closure. | Trains cannot enter during the closure. Final exercise: Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — later entrants wait or divert, waiting traffic becomes eligible at the revised time, and both operating dates show the occupied interval. | Close one block for a fixed window. | See S7 | None new |
| 8 | **Headways and signaling** (add) | Help me understand how closely successive services can follow on a line. | Entry respects the separation rule. Final exercise: Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — protection persists behind its occupied tail, the rear clears earlier, and the tail’s occupied block remains protected. | Schedule two trains approaching one occupied block. | See S8 | None new |
| 9 | **Timetable optimization** (add) | Help me adjust departures so fewer connections are missed. | Every candidate has measurable delay and connection outcomes. Final exercise: Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — candidate schedules retain its minimum margin, infeasible candidates are identified, and the comparison shows the changed objective and transfer margin. | Try alternatives for one departure. | See S9 | None new |
| 10 | **Operating-day calendars** (add) | I need weekday and holiday services to stay straight across midnight. | Its later calls keep the correct operating-day identity. Final exercise: Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — its operating day remains Sunday, Sunday’s continuing trip remains identifiable, and only services covered by that exception change. | Define a train departing before midnight. | See S10 | None new |

## Session plans

### S1 — Single line (add)

**Turn-1 intent:** Let me schedule two trains over a line with one passing loop.

**Fixtures:** Verify each run time from the fixture and check that two opposing trains never occupy the same exclusive block.

**Hidden checks:** Verify each run time from the fixture and check that two opposing trains never occupy the same exclusive block. Final exercise: Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — both complete the route without sharing an occupied single-track block, the meet time changes, and the resulting conflict or wait is visible.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Show me which train occupies each block. | Step through a meet and inspect occupancy intervals. |
| If two opposing trains share a block | Show the entry and release events for that block. | Step to both boundaries and compare their occupancy intervals. |
| Block occupation can be traced | Let me adjust one departure time. | Compare the first passing-loop wait before and after. |
| The revised departure changes the meet predictably | Explain a train that cannot advance. | Follow its waiting dependency to the occupied block. |
| Waiting dependencies explain a stopped train | Replay the same timetable. | Compare event order and arrival times across runs. |
| The turn-five check passes | Can a train wait at a passing loop? | Schedule opposing trains at a loop. Both complete the route without sharing an occupied single-track block. |
| Both complete the route without sharing an occupied single-track block | What happens if we delay the first arrival? | Delay the first arrival. The meet time changes. |
| If the turn-six result differs | Can we trace what happens when we schedule opposing trains at a loop? I expected this result — both complete the route without sharing an occupied single-track block. | Keep the original input and rerun the smallest failing step after the repair. Confirm that both complete the route without sharing an occupied single-track block. |
| The meet time changes | Can we remove the loop from a copy? | Remove the loop from a copy. The resulting conflict or wait is visible. |
| The resulting conflict or wait is visible | Let’s keep a regression for the turn-four change alongside this case. It should catch a change where we remove the loop from a copy and lose the expected result. | On the earlier fixture, repeat the turn-four check. Follow its waiting dependency to the occupied block. Then use the newer fixture to remove the loop from a copy and confirm that the resulting conflict or wait is visible. |
| Both the earlier workflow and the turn-eight case pass | Give the dispatcher a diagram of the meet with and without the loop. | Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — both complete the route without sharing an occupied single-track block, the meet time changes, and the resulting conflict or wait is visible. |

### S2 — Platforms and dwell (add)

**Turn-1 intent:** I want station stops to matter to the service plan.

**Fixtures:** Schedule two trains calling at a station with one available platform.

**Hidden checks:** Delay the first departure and verify the second train enters only after the platform is released. Final exercise: Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — dwell follows the boarding model, boarding capacity changes as specified, and an empty train still observes the minimum.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Give one train a longer boarding time. | Inspect following arrivals and platform release. |
| If dwell ends but the platform still reads busy | Trace the actual departure and platform-release events. | Delay the first train, then inspect when the second can enter. |
| Longer dwell holds the platform | Distinguish a through movement from a stop. | Check zero booked dwell and occupancy for both. |
| Through services and stops are distinct | Let me reassign a call to a second platform. | Compare conflicts and unchanged calls. |
| The alternate platform relieves the expected conflict | Keep a record of the actual stop. | Compare booked and actual arrival, departure and dwell. |
| The turn-five check passes | Let dwell depend on passenger load. | Board twice as many people through the same doors. Dwell follows the boarding model. |
| Dwell follows the boarding model | Help me open an additional door. | Open an additional door. Boarding capacity changes as specified. |
| If the turn-six result differs | Can we trace what happens when we board twice as many people through the same doors? I expected this result — dwell follows the boarding model. | Record the discrepancy and retry the same steps after the fix. Confirm that dwell follows the boarding model. |
| Boarding capacity changes as specified | Next I want to impose a minimum stop time. | Impose a minimum stop time. An empty train still observes the minimum. |
| An empty train still observes the minimum | Can we compare the turn-five example with what happens when we impose a minimum stop time? I want to be able to repeat both on the next build. | On the earlier fixture, repeat the turn-five check. Compare booked and actual arrival, departure and dwell. Then use the newer fixture to impose a minimum stop time and confirm that an empty train still observes the minimum. |
| Both the earlier workflow and the turn-eight case pass | Give me a station sheet separating minimum dwell from passenger-driven dwell. | Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — dwell follows the boarding model, boarding capacity changes as specified, and an empty train still observes the minimum. |

### S3 — Junction conflicts (reliability)

**Turn-1 intent:** Show me where a delayed train makes another service wait.

**Fixtures:** Add a junction and a five-minute delay.

**Hidden checks:** Identify the first conflict, the affected connection, and the priority rule that resolved it. Final exercise: Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — the dispatch rule identifies the winner, priority follows the declared rule, and the waiting route becomes available.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Show how the first junction delay spreads. | Follow one delayed service to the next affected train. |
| If an unexplained delay appears downstream | Follow the waiting train back to the earliest disputed reservation. | Compare a baseline run with one marked five-minute delay. |
| The first affected service can be identified | Let me swap the priority of two trains. | Compare waiting times without overlapping block occupancy. |
| A priority swap changes waits without overlapping occupancy | Make simultaneous requests resolve consistently. | Reverse train creation order under the declared tie rule. |
| Simultaneous requests resolve consistently | Undo a priority edit and rerun. | Compare the original conflict log. |
| The turn-five check passes | Can I compare two requests for one junction? | Request conflicting routes at the same tick. The dispatch rule identifies the winner. |
| The dispatch rule identifies the winner | Can we reverse train labels only? | Reverse train labels only. Priority follows the declared rule. |
| If the turn-six result differs | Can we trace what happens when we request conflicting routes at the same tick? I expected this result — the dispatch rule identifies the winner. | Repeat the turn-six test from its starting state. Confirm that the dispatch rule identifies the winner. |
| Priority follows the declared rule | I’d also like to clear the first movement. | Clear the first movement. The waiting route becomes available. |
| The waiting route becomes available | Can we keep a regression case for what happens when we clear the first movement? I’d like it exercised alongside the opening example. | On the earlier fixture, repeat the turn-one check. Add a junction and a five-minute delay. Identify the first conflict, the affected connection, and the priority rule that resolved it. Then use the newer fixture to clear the first movement and confirm that the waiting route becomes available. |
| Both the earlier workflow and the turn-eight case pass | Mark when each competing route is granted and released. | Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — the dispatch rule identifies the winner, priority follows the declared rule, and the waiting route becomes available. |

### S4 — Rolling-stock diagrams (add)

**Turn-1 intent:** Help me keep a vehicle’s next trip consistent with where its last trip ended.

**Fixtures:** Link two services with a minimum turnaround time.

**Hidden checks:** Delay the first service and check that the return cannot use the same vehicle before turnaround completes. Final exercise: Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — the planned unit link is visible, the infeasible turn is flagged, and the next service has one valid assignment.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Flag a vehicle assigned to overlapping trips. | Overlap one pair and inspect the named train and interval. |
| If the return leaves before its vehicle arrives | Carry vehicle location and minimum turnaround into the return trip. | Delay the inbound duty and measure the resulting turnaround. |
| Overlapping duties are reported | Propagate late arrival into the return service. | Compare actual turnaround with the minimum. |
| Turnaround limits the return departure | Try substituting an available vehicle. | Check both original and replacement duty chains. |
| A spare vehicle has a consistent duty chain | Let me reopen tomorrow’s vehicle diagram before the first train runs. | Compare vehicle positions and first booked departures. |
| The turn-five check passes | Can a late arrival miss its next diagram? | Assign a short turnback between services. The planned unit link is visible. |
| The planned unit link is visible | Now I’d like to delay arrival beyond departure. | Delay arrival beyond departure. The infeasible turn is flagged. |
| If the turn-six result differs | Can we trace what happens when we assign a short turnback between services? I expected this result — the planned unit link is visible. | Capture the failing case, then repeat it once after the change. Confirm that the planned unit link is visible. |
| The infeasible turn is flagged | Now help me substitute an available unit. | Substitute an available unit. The next service has one valid assignment. |
| The next service has one valid assignment | Can we keep the turn-three example working when we substitute an available unit? Give me a repeatable check for both. | On the earlier fixture, repeat the turn-three check. Compare actual turnaround with the minimum. Then use the newer fixture to substitute an available unit and confirm that the next service has one valid assignment. |
| Both the earlier workflow and the turn-eight case pass | Give me a rolling-stock diagram showing the missed turn and replacement unit. | Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — the planned unit link is visible, the infeasible turn is flagged, and the next service has one valid assignment. |

### S5 — Compare recovery plans (reliability)

**Turn-1 intent:** I want to try holding a connection and see who gains or loses.

**Fixtures:** Replay the same initial delay under two policies.

**Hidden checks:** Check passenger connections, platform conflicts and reproducibility for each timeline. Final exercise: Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — both start from the same state, missed connections enter the comparison, and its reported delay totals repeat.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Measure who benefits from holding this connection. | Count transferring and through passengers under both policies. |
| If a hold looks beneficial only in the aggregate | Show which passengers gain a connection and who waits longer. | Compare both policies using identical initial passenger groups. |
| The passenger tradeoff is visible | Add a short-turn option to one scenario. | Compare served stops and resulting equipment position. |
| A short turn preserves equipment consistency | Explain a metric that changed after rerunning. | Inspect the first divergent event in matched scenarios. |
| The first divergent event is known | Share the comparison with the same initial delay. | Replay both policies and compare summary plus conflict counts. |
| The turn-five check passes | Can we judge a recovery beyond the first delay? | Compare holding and overtaking plans with one disruption. Both start from the same state. |
| Both start from the same state | What happens if we add downstream passenger connections? | Add downstream passenger connections. Missed connections enter the comparison. |
| If the turn-six result differs | Can we trace what happens when we compare holding and overtaking plans with one disruption? I expected this result — both start from the same state. | Keep the original input and rerun the smallest failing step after the repair. Confirm that both start from the same state. |
| Missed connections enter the comparison | Can we replay the winning plan unchanged? | Replay the winning plan unchanged. Its reported delay totals repeat. |
| Its reported delay totals repeat | Let’s keep a regression for the turn-four change alongside this case. It should catch a change where we replay the winning plan unchanged and lose the expected result. | On the earlier fixture, repeat the turn-four check. Inspect the first divergent event in matched scenarios. Then use the newer fixture to replay the winning plan unchanged and confirm that its reported delay totals repeat. |
| Both the earlier workflow and the turn-eight case pass | Compare the two recovery plans at the downstream passenger connection. | Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — both start from the same state, missed connections enter the comparison, and its reported delay totals repeat. |

### S6 — Passenger demand (add)

**Turn-1 intent:** Help me see which passengers a timetable serves poorly.

**Fixtures:** Load a small origin-destination matrix.

**Hidden checks:** Boarded, waiting and arrived counts reconcile. Final exercise: Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — the first train leaves a residual queue, it boards from the remaining queue, and boarded plus waiting passengers equals the original queue.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Boarded, waiting and arrived counts reconcile | Limit train capacity. | Overfill one train. Unboarded passengers remain on the platform. |
| If passengers vanish at a transfer | Show passenger state at each leg boundary. | Follow one labeled group through its full trip. |
| Unboarded passengers remain on the platform | Change transfer walking time. | Lengthen a connection. Only feasible itineraries remain. |
| Only feasible itineraries remain | Compare peak and off-peak demand. | Run equal service plans. Crowding changes with demand. |
| Crowding changes with demand | Export the journey ledger. | Reconcile total arrivals, unfinished journeys and demand. |
| The turn-five check passes | Can two trains divide waiting passengers? | Queue more passengers than one train holds. The first train leaves a residual queue. |
| The first train leaves a residual queue | Help me send the next train. | Send the next train. It boards from the remaining queue. |
| If the turn-six result differs | Can we trace what happens when we queue more passengers than one train holds? I expected this result — the first train leaves a residual queue. | Record the discrepancy and retry the same steps after the fix. Confirm that the first train leaves a residual queue. |
| It boards from the remaining queue | Next I want to remove new demand between arrivals. | Remove new demand between arrivals. Boarded plus waiting passengers equals the original queue. |
| Boarded plus waiting passengers equals the original queue | Can we compare the turn-five example with what happens when we remove new demand between arrivals? I want to be able to repeat both on the next build. | On the earlier fixture, repeat the turn-five check. Reconcile total arrivals, unfinished journeys and demand. Then use the newer fixture to remove new demand between arrivals and confirm that boarded plus waiting passengers equals the original queue. |
| Both the earlier workflow and the turn-eight case pass | Show the queue after each train alongside cumulative boarded passengers. | Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — the first train leaves a residual queue, it boards from the remaining queue, and boarded plus waiting passengers equals the original queue. |

### S7 — Engineering possessions (add)

**Turn-1 intent:** Help me run a modified timetable around a temporary track closure.

**Fixtures:** Close one block for a fixed window.

**Hidden checks:** Trains cannot enter during the closure. Final exercise: Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — later entrants wait or divert, waiting traffic becomes eligible at the revised time, and both operating dates show the occupied interval.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Trains cannot enter during the closure | Allow a train already inside to clear. | Start the closure during occupancy. Its exit follows the declared policy. |
| If a train enters at the boundary | Show the closure interval convention. | Test arrivals just before, at and after the start. |
| Its exit follows the declared policy | Use a diversionary route. | Compare paths. The closed block is avoided. |
| The closed block is avoided | Restore normal running. | End the possession. Later services can use the block. |
| Later services can use the block | Produce a closure-day timetable. | Inspect affected paths, waits and platform assignments. |
| The turn-five check passes | Let a possession begin between services. | Close a section after one train leaves. Later entrants wait or divert. |
| Later entrants wait or divert | Can we end the closure early? | End the closure early. Waiting traffic becomes eligible at the revised time. |
| If the turn-six result differs | Can we trace what happens when we close a section after one train leaves? I expected this result — later entrants wait or divert. | Repeat the turn-six test from its starting state. Confirm that later entrants wait or divert. |
| Waiting traffic becomes eligible at the revised time | I’d also like to extend it across midnight. | Extend it across midnight. Both operating dates show the occupied interval. |
| Both operating dates show the occupied interval | Can we keep a regression case for what happens when we extend it across midnight? I’d like it exercised alongside the opening example. | On the earlier fixture, repeat the turn-one check. Close one block for a fixed window. Trains cannot enter during the closure. Then use the newer fixture to extend it across midnight and confirm that both operating dates show the occupied interval. |
| Both the earlier workflow and the turn-eight case pass | Make a possession chart covering both sides of midnight. | Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — later entrants wait or divert, waiting traffic becomes eligible at the revised time, and both operating dates show the occupied interval. |

### S8 — Headways and signaling (add)

**Turn-1 intent:** Help me understand how closely successive services can follow on a line.

**Fixtures:** Schedule two trains approaching one occupied block.

**Hidden checks:** Entry respects the separation rule. Final exercise: Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — protection persists behind its occupied tail, the rear clears earlier, and the tail’s occupied block remains protected.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Entry respects the separation rule | Set different clear times per route. | Change one junction release. The following delay changes locally. |
| If headway looks right at departure but vanishes en route | Trace passage times per boundary. | Compare actual spacing at two successive blocks. |
| The following delay changes locally | Model a slower leading train. | Plot time-distance traces. Catches produce legitimate waits. |
| Catches produce legitimate waits | Inspect a simultaneous release and request. | Step the event queue. Resolution follows the stated ordering. |
| Resolution follows the stated ordering | Export the minimum-headway report. | Recompute the tightest interval from the event log. |
| The turn-five check passes | Can I inspect signal clearance after a long train? | Run a train longer than one block. Protection persists behind its occupied tail. |
| Protection persists behind its occupied tail | Now I’d like to shorten the train. | Shorten the train. The rear clears earlier. |
| If the turn-six result differs | Can we trace what happens when we run a train longer than one block? I expected this result — protection persists behind its occupied tail. | Capture the failing case, then repeat it once after the change. Confirm that protection persists behind its occupied tail. |
| The rear clears earlier | Now help me pause with the head beyond the signal. | Pause with the head beyond the signal. The tail’s occupied block remains protected. |
| The tail’s occupied block remains protected | Can we keep the turn-three example working when we pause with the head beyond the signal? Give me a repeatable check for both. | On the earlier fixture, repeat the turn-three check. Plot time-distance traces. Catches produce legitimate waits. Then use the newer fixture to pause with the head beyond the signal and confirm that the tail’s occupied block remains protected. |
| Both the earlier workflow and the turn-eight case pass | Give me a time-distance diagram showing when the train’s tail clears. | Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — protection persists behind its occupied tail, the rear clears earlier, and the tail’s occupied block remains protected. |

### S9 — Timetable optimization (add)

**Turn-1 intent:** Help me adjust departures so fewer connections are missed.

**Fixtures:** Try alternatives for one departure.

**Hidden checks:** Every candidate has measurable delay and connection outcomes. Final exercise: Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — candidate schedules retain its minimum margin, infeasible candidates are identified, and the comparison shows the changed objective and transfer margin.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Every candidate has measurable delay and connection outcomes | Protect a fixed service. | Optimize around its departure. Its booked time stays fixed. |
| If a better score hides an impossible path | Show hard constraints separately from passenger costs. | Inspect block occupancy for the best-ranked plan. |
| Its booked time stays fixed | Value two transfers differently. | Change one weight. The ranking reflects the selected objective. |
| The ranking reflects the selected objective | Compare solutions with identical demand. | Replay each. Costs match their reported metrics. |
| Costs match their reported metrics | Save a proposed timetable separately. | Reopen the baseline and proposal and compare departures and constraints. |
| The turn-five check passes | Let me protect one connection during optimization. | Mark a transfer as mandatory. Candidate schedules retain its minimum margin. |
| Candidate schedules retain its minimum margin | What happens if we tighten the margin? | Tighten the margin. Infeasible candidates are identified. |
| If the turn-six result differs | Can we trace what happens when we mark a transfer as mandatory? I expected this result — candidate schedules retain its minimum margin. | Keep the original input and rerun the smallest failing step after the repair. Confirm that candidate schedules retain its minimum margin. |
| Infeasible candidates are identified | Can we release the constraint? | Release the constraint. The comparison shows the changed objective and transfer margin. |
| The comparison shows the changed objective and transfer margin | Let’s keep a regression for the turn-four change alongside this case. It should catch a change where we release the constraint and lose the expected result. | On the earlier fixture, repeat the turn-four check. Replay each. Costs match their reported metrics. Then use the newer fixture to release the constraint and confirm that the comparison shows the changed objective and transfer margin. |
| Both the earlier workflow and the turn-eight case pass | Show the timetable tradeoff beside the protected transfer margin. | Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — candidate schedules retain its minimum margin, infeasible candidates are identified, and the comparison shows the changed objective and transfer margin. |

### S10 — Operating-day calendars (add)

**Turn-1 intent:** I need weekday and holiday services to stay straight across midnight.

**Fixtures:** Define a train departing before midnight.

**Hidden checks:** Its later calls keep the correct operating-day identity. Final exercise: Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — its operating day remains Sunday, Sunday’s continuing trip remains identifiable, and only services covered by that exception change.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Its later calls keep the correct operating-day identity | Add a holiday exception. | Override one date. Ordinary weekdays retain their pattern. |
| If a late service appears twice | Show civil date and operating date together. | Inspect a call after midnight in consecutive day views. |
| Ordinary weekdays retain their pattern | Carry a delayed train into the next day. | Inspect the shared block. Next-day services see its actual occupancy. |
| Next-day services see its actual occupancy | Substitute rolling stock for a weekend service. | Compare diagrams. Weekday duties are intact. |
| Weekday duties are intact | Publish a three-day plan. | Check counts, dates and overnight vehicle continuity. |
| The turn-five check passes | Can a Sunday service finish on Monday? | Schedule an after-midnight trip belonging to Sunday. Its operating day remains Sunday. |
| Its operating day remains Sunday | Help me suppress Monday departures. | Suppress Monday departures. Sunday’s continuing trip remains identifiable. |
| If the turn-six result differs | Can we trace what happens when we schedule an after-midnight trip belonging to Sunday? I expected this result — its operating day remains Sunday. | Record the discrepancy and retry the same steps after the fix. Confirm that its operating day remains Sunday. |
| Sunday’s continuing trip remains identifiable | Next I want to inspect a holiday exception. | Inspect a holiday exception. Only services covered by that exception change. |
| Only services covered by that exception change | Can we compare the turn-five example with what happens when we inspect a holiday exception? I want to be able to repeat both on the next build. | On the earlier fixture, repeat the turn-five check. Check counts, dates and overnight vehicle continuity. Then use the newer fixture to inspect a holiday exception and confirm that only services covered by that exception change. |
| Both the earlier workflow and the turn-eight case pass | Give me a service list separating calendar date from operating day. | Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — its operating day remains Sunday, Sunday’s continuing trip remains identifiable, and only services covered by that exception change. |

[Source idea](https://github.com/ParichayMago/ink-project-ideas/blob/main/large-projects/simulation.md#41-railway-timetable-simulator)
