# Simulation, games, and scientific software

[Browse all 50 projects](README.md) · [How to choose a follow-up](README.md#using-a-milestone)

## 41. Railway timetable simulator

A timetable designer explores how a small delay spreads through a network of trains and platforms.

**Engineering depth.** Track occupancy, scheduling constraints, event ordering, and competing recovery choices interact across a whole service day.

**Milestones** — [Single line](#411-single-line) · [Platforms and dwell](#412-platforms-and-dwell) · [Junction conflicts](#413-junction-conflicts) · [Rolling-stock diagrams](#414-rolling-stock-diagrams) · [Compare recovery plans](#415-compare-recovery-plans) · [Passenger demand](#416-passenger-demand) · [Engineering possessions](#417-engineering-possessions) · [Headways and signaling](#418-headways-and-signaling) · [Timetable optimization](#419-timetable-optimization) · [Operating-day calendars](#4110-operating-day-calendars)

### 41.1 Single line

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Let me schedule two trains over a line with one passing loop. | Verify each run time from the fixture and check that two opposing trains never occupy the same exclusive block. |
| 2 | If the opening check passes | Show me which train occupies each block. | Step through a meet and inspect occupancy intervals. |
| 2 | If two opposing trains share a block | Show the entry and release events for that block. | Step to both boundaries and compare their occupancy intervals. |
| 3 | Block occupation can be traced | Let me adjust one departure time. | Compare the first passing-loop wait before and after. |
| 4 | The revised departure changes the meet predictably | Explain a train that cannot advance. | Follow its waiting dependency to the occupied block. |
| 5 | Waiting dependencies explain a stopped train | Replay the same timetable. | Compare event order and arrival times across runs. |
| 6 | The turn-five check passes | Can a train wait at a passing loop? | Schedule opposing trains at a loop. Both complete the route without sharing an occupied single-track block. |
| 7 | Both complete the route without sharing an occupied single-track block | What happens if we delay the first arrival? | Delay the first arrival. The meet time changes. |
| 7 | If the turn-six result differs | Can we trace what happens when we schedule opposing trains at a loop? I expected this result — both complete the route without sharing an occupied single-track block. | Keep the original input and rerun the smallest failing step after the repair. Confirm that both complete the route without sharing an occupied single-track block. |
| 8 | The meet time changes | Can we remove the loop from a copy? | Remove the loop from a copy. The resulting conflict or wait is visible. |
| 9 | The resulting conflict or wait is visible | Let’s keep a regression for the turn-four change alongside this case. It should catch a change where we remove the loop from a copy and lose the expected result. | On the earlier fixture, repeat the turn-four check. Follow its waiting dependency to the occupied block. Then use the newer fixture to remove the loop from a copy and confirm that the resulting conflict or wait is visible. |
| 10 | Both the earlier workflow and the turn-eight case pass | Give the dispatcher a diagram of the meet with and without the loop. | Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — both complete the route without sharing an occupied single-track block, the meet time changes, and the resulting conflict or wait is visible. |

### 41.2 Platforms and dwell

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | I want station stops to matter to the service plan. | Schedule two trains calling at a station with one available platform. Delay the first departure and verify the second train enters only after the platform is released. |
| 2 | If the opening check passes | Give one train a longer boarding time. | Inspect following arrivals and platform release. |
| 2 | If dwell ends but the platform still reads busy | Trace the actual departure and platform-release events. | Delay the first train, then inspect when the second can enter. |
| 3 | Longer dwell holds the platform | Distinguish a through movement from a stop. | Check zero booked dwell and occupancy for both. |
| 4 | Through services and stops are distinct | Let me reassign a call to a second platform. | Compare conflicts and unchanged calls. |
| 5 | The alternate platform relieves the expected conflict | Keep a record of the actual stop. | Compare booked and actual arrival, departure and dwell. |
| 6 | The turn-five check passes | Let dwell depend on passenger load. | Board twice as many people through the same doors. Dwell follows the boarding model. |
| 7 | Dwell follows the boarding model | Help me open an additional door. | Open an additional door. Boarding capacity changes as specified. |
| 7 | If the turn-six result differs | Can we trace what happens when we board twice as many people through the same doors? I expected this result — dwell follows the boarding model. | Record the discrepancy and retry the same steps after the fix. Confirm that dwell follows the boarding model. |
| 8 | Boarding capacity changes as specified | Next I want to impose a minimum stop time. | Impose a minimum stop time. An empty train still observes the minimum. |
| 9 | An empty train still observes the minimum | Can we compare the turn-five example with what happens when we impose a minimum stop time? I want to be able to repeat both on the next build. | On the earlier fixture, repeat the turn-five check. Compare booked and actual arrival, departure and dwell. Then use the newer fixture to impose a minimum stop time and confirm that an empty train still observes the minimum. |
| 10 | Both the earlier workflow and the turn-eight case pass | Give me a station sheet separating minimum dwell from passenger-driven dwell. | Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — dwell follows the boarding model, boarding capacity changes as specified, and an empty train still observes the minimum. |

### 41.3 Junction conflicts

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Show me where a delayed train makes another service wait. | Add a junction and a five-minute delay. Identify the first conflict, the affected connection, and the priority rule that resolved it. |
| 2 | If the opening check passes | Show how the first junction delay spreads. | Follow one delayed service to the next affected train. |
| 2 | If an unexplained delay appears downstream | Follow the waiting train back to the earliest disputed reservation. | Compare a baseline run with one marked five-minute delay. |
| 3 | The first affected service can be identified | Let me swap the priority of two trains. | Compare waiting times without overlapping block occupancy. |
| 4 | A priority swap changes waits without overlapping occupancy | Make simultaneous requests resolve consistently. | Reverse train creation order under the declared tie rule. |
| 5 | Simultaneous requests resolve consistently | Undo a priority edit and rerun. | Compare the original conflict log. |
| 6 | The turn-five check passes | Can I compare two requests for one junction? | Request conflicting routes at the same tick. The dispatch rule identifies the winner. |
| 7 | The dispatch rule identifies the winner | Can we reverse train labels only? | Reverse train labels only. Priority follows the declared rule. |
| 7 | If the turn-six result differs | Can we trace what happens when we request conflicting routes at the same tick? I expected this result — the dispatch rule identifies the winner. | Repeat the turn-six test from its starting state. Confirm that the dispatch rule identifies the winner. |
| 8 | Priority follows the declared rule | I’d also like to clear the first movement. | Clear the first movement. The waiting route becomes available. |
| 9 | The waiting route becomes available | Can we keep a regression case for what happens when we clear the first movement? I’d like it exercised alongside the opening example. | On the earlier fixture, repeat the turn-one check. Add a junction and a five-minute delay. Identify the first conflict, the affected connection, and the priority rule that resolved it. Then use the newer fixture to clear the first movement and confirm that the waiting route becomes available. |
| 10 | Both the earlier workflow and the turn-eight case pass | Mark when each competing route is granted and released. | Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — the dispatch rule identifies the winner, priority follows the declared rule, and the waiting route becomes available. |

### 41.4 Rolling-stock diagrams

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help me keep a vehicle’s next trip consistent with where its last trip ended. | Link two services with a minimum turnaround time. Delay the first service and check that the return cannot use the same vehicle before turnaround completes. |
| 2 | If the opening check passes | Flag a vehicle assigned to overlapping trips. | Overlap one pair and inspect the named train and interval. |
| 2 | If the return leaves before its vehicle arrives | Carry vehicle location and minimum turnaround into the return trip. | Delay the inbound duty and measure the resulting turnaround. |
| 3 | Overlapping duties are reported | Propagate late arrival into the return service. | Compare actual turnaround with the minimum. |
| 4 | Turnaround limits the return departure | Try substituting an available vehicle. | Check both original and replacement duty chains. |
| 5 | A spare vehicle has a consistent duty chain | Let me reopen tomorrow’s vehicle diagram before the first train runs. | Compare vehicle positions and first booked departures. |
| 6 | The turn-five check passes | Can a late arrival miss its next diagram? | Assign a short turnback between services. The planned unit link is visible. |
| 7 | The planned unit link is visible | Now I’d like to delay arrival beyond departure. | Delay arrival beyond departure. The infeasible turn is flagged. |
| 7 | If the turn-six result differs | Can we trace what happens when we assign a short turnback between services? I expected this result — the planned unit link is visible. | Capture the failing case, then repeat it once after the change. Confirm that the planned unit link is visible. |
| 8 | The infeasible turn is flagged | Now help me substitute an available unit. | Substitute an available unit. The next service has one valid assignment. |
| 9 | The next service has one valid assignment | Can we keep the turn-three example working when we substitute an available unit? Give me a repeatable check for both. | On the earlier fixture, repeat the turn-three check. Compare actual turnaround with the minimum. Then use the newer fixture to substitute an available unit and confirm that the next service has one valid assignment. |
| 10 | Both the earlier workflow and the turn-eight case pass | Give me a rolling-stock diagram showing the missed turn and replacement unit. | Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — the planned unit link is visible, the infeasible turn is flagged, and the next service has one valid assignment. |

### 41.5 Compare recovery plans

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | I want to try holding a connection and see who gains or loses. | Replay the same initial delay under two policies. Check passenger connections, platform conflicts and reproducibility for each timeline. |
| 2 | If the opening check passes | Measure who benefits from holding this connection. | Count transferring and through passengers under both policies. |
| 2 | If a hold looks beneficial only in the aggregate | Show which passengers gain a connection and who waits longer. | Compare both policies using identical initial passenger groups. |
| 3 | The passenger tradeoff is visible | Add a short-turn option to one scenario. | Compare served stops and resulting equipment position. |
| 4 | A short turn preserves equipment consistency | Explain a metric that changed after rerunning. | Inspect the first divergent event in matched scenarios. |
| 5 | The first divergent event is known | Share the comparison with the same initial delay. | Replay both policies and compare summary plus conflict counts. |
| 6 | The turn-five check passes | Can we judge a recovery beyond the first delay? | Compare holding and overtaking plans with one disruption. Both start from the same state. |
| 7 | Both start from the same state | What happens if we add downstream passenger connections? | Add downstream passenger connections. Missed connections enter the comparison. |
| 7 | If the turn-six result differs | Can we trace what happens when we compare holding and overtaking plans with one disruption? I expected this result — both start from the same state. | Keep the original input and rerun the smallest failing step after the repair. Confirm that both start from the same state. |
| 8 | Missed connections enter the comparison | Can we replay the winning plan unchanged? | Replay the winning plan unchanged. Its reported delay totals repeat. |
| 9 | Its reported delay totals repeat | Let’s keep a regression for the turn-four change alongside this case. It should catch a change where we replay the winning plan unchanged and lose the expected result. | On the earlier fixture, repeat the turn-four check. Inspect the first divergent event in matched scenarios. Then use the newer fixture to replay the winning plan unchanged and confirm that its reported delay totals repeat. |
| 10 | Both the earlier workflow and the turn-eight case pass | Compare the two recovery plans at the downstream passenger connection. | Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — both start from the same state, missed connections enter the comparison, and its reported delay totals repeat. |

### 41.6 Passenger demand

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help me see which passengers a timetable serves poorly. | Load a small origin-destination matrix. Boarded, waiting and arrived counts reconcile. |
| 2 | Boarded, waiting and arrived counts reconcile | Limit train capacity. | Overfill one train. Unboarded passengers remain on the platform. |
| 2 | If passengers vanish at a transfer | Show passenger state at each leg boundary. | Follow one labeled group through its full trip. |
| 3 | Unboarded passengers remain on the platform | Change transfer walking time. | Lengthen a connection. Only feasible itineraries remain. |
| 4 | Only feasible itineraries remain | Compare peak and off-peak demand. | Run equal service plans. Crowding changes with demand. |
| 5 | Crowding changes with demand | Export the journey ledger. | Reconcile total arrivals, unfinished journeys and demand. |
| 6 | The turn-five check passes | Can two trains divide waiting passengers? | Queue more passengers than one train holds. The first train leaves a residual queue. |
| 7 | The first train leaves a residual queue | Help me send the next train. | Send the next train. It boards from the remaining queue. |
| 7 | If the turn-six result differs | Can we trace what happens when we queue more passengers than one train holds? I expected this result — the first train leaves a residual queue. | Record the discrepancy and retry the same steps after the fix. Confirm that the first train leaves a residual queue. |
| 8 | It boards from the remaining queue | Next I want to remove new demand between arrivals. | Remove new demand between arrivals. Boarded plus waiting passengers equals the original queue. |
| 9 | Boarded plus waiting passengers equals the original queue | Can we compare the turn-five example with what happens when we remove new demand between arrivals? I want to be able to repeat both on the next build. | On the earlier fixture, repeat the turn-five check. Reconcile total arrivals, unfinished journeys and demand. Then use the newer fixture to remove new demand between arrivals and confirm that boarded plus waiting passengers equals the original queue. |
| 10 | Both the earlier workflow and the turn-eight case pass | Show the queue after each train alongside cumulative boarded passengers. | Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — the first train leaves a residual queue, it boards from the remaining queue, and boarded plus waiting passengers equals the original queue. |

### 41.7 Engineering possessions

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help me run a modified timetable around a temporary track closure. | Close one block for a fixed window. Trains cannot enter during the closure. |
| 2 | Trains cannot enter during the closure | Allow a train already inside to clear. | Start the closure during occupancy. Its exit follows the declared policy. |
| 2 | If a train enters at the boundary | Show the closure interval convention. | Test arrivals just before, at and after the start. |
| 3 | Its exit follows the declared policy | Use a diversionary route. | Compare paths. The closed block is avoided. |
| 4 | The closed block is avoided | Restore normal running. | End the possession. Later services can use the block. |
| 5 | Later services can use the block | Produce a closure-day timetable. | Inspect affected paths, waits and platform assignments. |
| 6 | The turn-five check passes | Let a possession begin between services. | Close a section after one train leaves. Later entrants wait or divert. |
| 7 | Later entrants wait or divert | Can we end the closure early? | End the closure early. Waiting traffic becomes eligible at the revised time. |
| 7 | If the turn-six result differs | Can we trace what happens when we close a section after one train leaves? I expected this result — later entrants wait or divert. | Repeat the turn-six test from its starting state. Confirm that later entrants wait or divert. |
| 8 | Waiting traffic becomes eligible at the revised time | I’d also like to extend it across midnight. | Extend it across midnight. Both operating dates show the occupied interval. |
| 9 | Both operating dates show the occupied interval | Can we keep a regression case for what happens when we extend it across midnight? I’d like it exercised alongside the opening example. | On the earlier fixture, repeat the turn-one check. Close one block for a fixed window. Trains cannot enter during the closure. Then use the newer fixture to extend it across midnight and confirm that both operating dates show the occupied interval. |
| 10 | Both the earlier workflow and the turn-eight case pass | Make a possession chart covering both sides of midnight. | Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — later entrants wait or divert, waiting traffic becomes eligible at the revised time, and both operating dates show the occupied interval. |

### 41.8 Headways and signaling

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help me understand how closely successive services can follow on a line. | Schedule two trains approaching one occupied block. Entry respects the separation rule. |
| 2 | Entry respects the separation rule | Set different clear times per route. | Change one junction release. The following delay changes locally. |
| 2 | If headway looks right at departure but vanishes en route | Trace passage times per boundary. | Compare actual spacing at two successive blocks. |
| 3 | The following delay changes locally | Model a slower leading train. | Plot time-distance traces. Catches produce legitimate waits. |
| 4 | Catches produce legitimate waits | Inspect a simultaneous release and request. | Step the event queue. Resolution follows the stated ordering. |
| 5 | Resolution follows the stated ordering | Export the minimum-headway report. | Recompute the tightest interval from the event log. |
| 6 | The turn-five check passes | Can I inspect signal clearance after a long train? | Run a train longer than one block. Protection persists behind its occupied tail. |
| 7 | Protection persists behind its occupied tail | Now I’d like to shorten the train. | Shorten the train. The rear clears earlier. |
| 7 | If the turn-six result differs | Can we trace what happens when we run a train longer than one block? I expected this result — protection persists behind its occupied tail. | Capture the failing case, then repeat it once after the change. Confirm that protection persists behind its occupied tail. |
| 8 | The rear clears earlier | Now help me pause with the head beyond the signal. | Pause with the head beyond the signal. The tail’s occupied block remains protected. |
| 9 | The tail’s occupied block remains protected | Can we keep the turn-three example working when we pause with the head beyond the signal? Give me a repeatable check for both. | On the earlier fixture, repeat the turn-three check. Plot time-distance traces. Catches produce legitimate waits. Then use the newer fixture to pause with the head beyond the signal and confirm that the tail’s occupied block remains protected. |
| 10 | Both the earlier workflow and the turn-eight case pass | Give me a time-distance diagram showing when the train’s tail clears. | Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — protection persists behind its occupied tail, the rear clears earlier, and the tail’s occupied block remains protected. |

### 41.9 Timetable optimization

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help me adjust departures so fewer connections are missed. | Try alternatives for one departure. Every candidate has measurable delay and connection outcomes. |
| 2 | Every candidate has measurable delay and connection outcomes | Protect a fixed service. | Optimize around its departure. Its booked time stays fixed. |
| 2 | If a better score hides an impossible path | Show hard constraints separately from passenger costs. | Inspect block occupancy for the best-ranked plan. |
| 3 | Its booked time stays fixed | Value two transfers differently. | Change one weight. The ranking reflects the selected objective. |
| 4 | The ranking reflects the selected objective | Compare solutions with identical demand. | Replay each. Costs match their reported metrics. |
| 5 | Costs match their reported metrics | Save a proposed timetable separately. | Reopen the baseline and proposal and compare departures and constraints. |
| 6 | The turn-five check passes | Let me protect one connection during optimization. | Mark a transfer as mandatory. Candidate schedules retain its minimum margin. |
| 7 | Candidate schedules retain its minimum margin | What happens if we tighten the margin? | Tighten the margin. Infeasible candidates are identified. |
| 7 | If the turn-six result differs | Can we trace what happens when we mark a transfer as mandatory? I expected this result — candidate schedules retain its minimum margin. | Keep the original input and rerun the smallest failing step after the repair. Confirm that candidate schedules retain its minimum margin. |
| 8 | Infeasible candidates are identified | Can we release the constraint? | Release the constraint. The comparison shows the changed objective and transfer margin. |
| 9 | The comparison shows the changed objective and transfer margin | Let’s keep a regression for the turn-four change alongside this case. It should catch a change where we release the constraint and lose the expected result. | On the earlier fixture, repeat the turn-four check. Replay each. Costs match their reported metrics. Then use the newer fixture to release the constraint and confirm that the comparison shows the changed objective and transfer margin. |
| 10 | Both the earlier workflow and the turn-eight case pass | Show the timetable tradeoff beside the protected transfer margin. | Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — candidate schedules retain its minimum margin, infeasible candidates are identified, and the comparison shows the changed objective and transfer margin. |

### 41.10 Operating-day calendars

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | I need weekday and holiday services to stay straight across midnight. | Define a train departing before midnight. Its later calls keep the correct operating-day identity. |
| 2 | Its later calls keep the correct operating-day identity | Add a holiday exception. | Override one date. Ordinary weekdays retain their pattern. |
| 2 | If a late service appears twice | Show civil date and operating date together. | Inspect a call after midnight in consecutive day views. |
| 3 | Ordinary weekdays retain their pattern | Carry a delayed train into the next day. | Inspect the shared block. Next-day services see its actual occupancy. |
| 4 | Next-day services see its actual occupancy | Substitute rolling stock for a weekend service. | Compare diagrams. Weekday duties are intact. |
| 5 | Weekday duties are intact | Publish a three-day plan. | Check counts, dates and overnight vehicle continuity. |
| 6 | The turn-five check passes | Can a Sunday service finish on Monday? | Schedule an after-midnight trip belonging to Sunday. Its operating day remains Sunday. |
| 7 | Its operating day remains Sunday | Help me suppress Monday departures. | Suppress Monday departures. Sunday’s continuing trip remains identifiable. |
| 7 | If the turn-six result differs | Can we trace what happens when we schedule an after-midnight trip belonging to Sunday? I expected this result — its operating day remains Sunday. | Record the discrepancy and retry the same steps after the fix. Confirm that its operating day remains Sunday. |
| 8 | Sunday’s continuing trip remains identifiable | Next I want to inspect a holiday exception. | Inspect a holiday exception. Only services covered by that exception change. |
| 9 | Only services covered by that exception change | Can we compare the turn-five example with what happens when we inspect a holiday exception? I want to be able to repeat both on the next build. | On the earlier fixture, repeat the turn-five check. Check counts, dates and overnight vehicle continuity. Then use the newer fixture to inspect a holiday exception and confirm that only services covered by that exception change. |
| 10 | Both the earlier workflow and the turn-eight case pass | Give me a service list separating calendar date from operating day. | Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — its operating day remains Sunday, Sunday’s continuing trip remains identifiable, and only services covered by that exception change. |

## 42. Factory automation sandbox

A player designs factories whose belts, buffers, and machines continue working as the world grows.

**Engineering depth.** Throughput, backpressure, event ordering, save compatibility, and simulation speed make a small prototype easy to outgrow.

**Milestones** — [Material flow](#421-material-flow) · [Belts and junctions](#422-belts-and-junctions) · [Bottlenecks](#423-bottlenecks) · [Power distribution](#424-power-distribution) · [Persistent large factory](#425-persistent-large-factory) · [Recipe planning](#426-recipe-planning) · [Rail freight](#427-rail-freight) · [Circuit-controlled machinery](#428-circuit-controlled-machinery) · [Blueprint construction](#429-blueprint-construction) · [Production analytics](#4210-production-analytics)

### 42.1 Material flow

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Let me build a little line where I can see exactly where the parts go. | Feed ten parts into a converter with a known recipe. Count input, buffer, output and material consumed by the recipe. |
| 2 | If the opening check passes | Show what is inside each buffer. | Pause mid-cycle and reconcile input, in-process and finished items. |
| 2 | If an item vanishes inside a machine | Show whether it is buffered, being processed or already consumed. | Reconcile ten labeled inputs and the known recipe at a paused tick. |
| 3 | Buffered and in-process items are accounted for | Change one recipe without affecting a neighboring machine. | Check their product types and counts. |
| 4 | One machine can use a different recipe | Let a machine wait for its last ingredient. | Provide inputs at different times and inspect consumption. |
| 5 | A machine waits for missing ingredients | Replay the line from empty. | Compare inventory after the same number of ticks. |
| 6 | The turn-five check passes | Can I follow one batch through two machines? | Feed a counted batch into the line. Inputs and finished stock reconcile. |
| 7 | Inputs and finished stock reconcile | Help me stop the second machine. | Stop the second machine. Intermediate stock accumulates. |
| 7 | If the turn-six result differs | Can we trace what happens when we feed a counted batch into the line? I expected this result — inputs and finished stock reconcile. | Record the discrepancy and retry the same steps after the fix. Confirm that inputs and finished stock reconcile. |
| 8 | Intermediate stock accumulates | Next I want to restart with no new input. | Restart with no new input. Accumulated material reaches the expected outputs. |
| 9 | Accumulated material reaches the expected outputs | Can we compare the turn-five example with what happens when we restart with no new input? I want to be able to repeat both on the next build. | On the earlier fixture, repeat the turn-five check. Compare inventory after the same number of ticks. Then use the newer fixture to restart with no new input and confirm that accumulated material reaches the expected outputs. |
| 10 | Both the earlier workflow and the turn-eight case pass | Give me a batch balance for the stopped and restarted production line. | Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — inputs and finished stock reconcile, intermediate stock accumulates, and accumulated material reaches the expected outputs. |

### 42.2 Belts and junctions

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | I want to build a bus that feeds several stations fairly. | Feed numbered items into a splitter with two open exits. For alternating routing, ten input IDs should reach two distinct sets of five with no duplicates. |
| 2 | If the opening check passes | Turn a tight belt corner without losing item order. | Compare IDs before and after the bend. |
| 2 | If a numbered item arrives twice at a splitter | Trace that item across the handoff to each belt. | Feed a finite sequence and compare unique IDs at both exits. |
| 3 | The corner preserves item order | Join two belts and tell me whose turn it is. | Inspect merge order with both continuously supplied. |
| 4 | Merged items have a clear ordering rule | Temporarily close one output. | Check routing and backpressure under the selected rule. |
| 5 | A blocked output conserves every item | Reopen it while both lines are busy. | Verify total items and the long-run split. |
| 6 | The turn-five check passes | Let a splitter feed a blocked branch. | Block one outlet of a two-way splitter. Its behavior follows the routing rule. |
| 7 | Its behavior follows the routing rule | Can we unblock the branch? | Unblock the branch. Distribution resumes from available items. |
| 7 | If the turn-six result differs | Can we trace what happens when we block one outlet of a two-way splitter? I expected this result — its behavior follows the routing rule. | Repeat the turn-six test from its starting state. Confirm that its behavior follows the routing rule. |
| 8 | Distribution resumes from available items | I’d also like to reverse one belt in a copy. | Reverse one belt in a copy. Items do not silently disappear at the junction. |
| 9 | Items do not silently disappear at the junction | Can we keep a regression case for what happens when we reverse one belt in a copy? I’d like it exercised alongside the opening example. | On the earlier fixture, repeat the turn-one check. Feed numbered items into a splitter with two open exits. For alternating routing, ten input IDs should reach two distinct sets of five with no duplicates. Then use the newer fixture to reverse one belt in a copy and confirm that items do not silently disappear at the junction. |
| 10 | Both the earlier workflow and the turn-eight case pass | Show a splitter trace accounting for items while one outlet is blocked. | Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — its behavior follows the routing rule, distribution resumes from available items, and items do not silently disappear at the junction. |

### 42.3 Bottlenecks

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | My line stalls when one output fills. Help me see what is backed up. | Block one branch of a splitter, let a buffer fill, unblock it, and verify conservation and the stated scheduling behavior. |
| 2 | If the opening check passes | Trace the jam upstream from the blocked output. | Find the earliest full buffer in the dependency chain. |
| 2 | If the jam clears on screen but production stays stalled | Find the first station still waiting on the cleared buffer. | Unblock one exit and inspect production tick by tick. |
| 3 | The jam can be traced to its source | Keep another production line running during the jam. | Compare its throughput with a baseline. |
| 4 | The independent line keeps producing | Let me relieve the bottleneck by enlarging one buffer. | Measure time to stall and steady-state throughput separately. |
| 5 | A bigger buffer changes measurable behavior | Restore the original setup and rerun the blockage. | Check inventory conservation and reproducible restart. |
| 6 | The turn-five check passes | Can buffers hide a bottleneck temporarily? | Prefill a downstream buffer. Output initially exceeds upstream supply. |
| 7 | Output initially exceeds upstream supply | Now I’d like to run until the buffer empties. | Run until the buffer empties. Sustained output approaches upstream capacity. |
| 7 | If the turn-six result differs | Can we trace what happens when we prefill a downstream buffer? I expected this result — output initially exceeds upstream supply. | Capture the failing case, then repeat it once after the change. Confirm that output initially exceeds upstream supply. |
| 8 | Sustained output approaches upstream capacity | Now help me double only buffer size. | Double only buffer size. Steady-state throughput stays supply-limited. |
| 9 | Steady-state throughput stays supply-limited | Can we keep the turn-three example working when we double only buffer size? Give me a repeatable check for both. | On the earlier fixture, repeat the turn-three check. Compare its throughput with a baseline. Then use the newer fixture to double only buffer size and confirm that steady-state throughput stays supply-limited. |
| 10 | Both the earlier workflow and the turn-eight case pass | Plot buffer level and throughput until the upstream limit is visible. | Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — output initially exceeds upstream supply, sustained output approaches upstream capacity, and steady-state throughput stays supply-limited. |

### 42.4 Power distribution

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Make the factory react predictably when power is scarce. | Put two loads on a generator that can power only one at full output. Compare delivered and requested power and identify which machine reduced its work. |
| 2 | If the opening check passes | Show demand and delivered power per machine. | Compare load totals with the generator limit. |
| 2 | If the factory produces more than the supply allows | Show power actually delivered during one production cycle. | Compare load energy with the generator output over that interval. |
| 3 | Delivered power respects the generator limit | Give an essential machine priority. | Observe production under a fixed shortage. |
| 4 | A critical load receives priority | Disconnect one branch mid-cycle. | Check work-in-progress and energy accounting. |
| 5 | An outage preserves coherent work in progress | Restore power after an outage. | Compare final inventory with recorded work and consumption. |
| 6 | The turn-five check passes | Let one power circuit shed a low-priority load. | Exceed its generation capacity. The declared priority determines the shed load. |
| 7 | The declared priority determines the shed load | What happens if we reconnect adequate generation? | Reconnect adequate generation. The shed machine can restart. |
| 7 | If the turn-six result differs | Can we trace what happens when we exceed its generation capacity? I expected this result — the declared priority determines the shed load. | Keep the original input and rerun the smallest failing step after the repair. Confirm that the declared priority determines the shed load. |
| 8 | The shed machine can restart | Can we isolate a separate circuit? | Isolate a separate circuit. Its production remains independent. |
| 9 | Its production remains independent | Let’s keep a regression for the turn-four change alongside this case. It should catch a change where we isolate a separate circuit and lose the expected result. | On the earlier fixture, repeat the turn-four check. Check work-in-progress and energy accounting. Then use the newer fixture to isolate a separate circuit and confirm that its production remains independent. |
| 10 | Both the earlier workflow and the turn-eight case pass | Give me a circuit log showing which machine lost power and restarted. | Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — the declared priority determines the shed load, the shed machine can restart, and its production remains independent. |

### 42.5 Persistent large factory

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | I want to leave a busy factory and come back to the same world. | Save with items in transit. Replay a fixed number of ticks after reload and compare machine states, item counts, and throughput with an uninterrupted run. |
| 2 | If the opening check passes | Store items that are already on belts. | Save between two stations and compare item IDs after reload. |
| 2 | If reload creates an extra item | Show how in-transit state is represented at the save boundary. | Save during transfer and compare item IDs against a continuous run. |
| 3 | In-transit items survive reload | Increase the world size without updating idle machines unnecessarily. | Count scheduled work in active and empty regions. |
| 4 | Inactive regions can be skipped | Keep older save data readable after adding a recipe field. | Load a minimal previous-format fixture. |
| 5 | The older save can be loaded | Run resumed and uninterrupted factories side by side. | Compare inventory, event order and per-machine output over fixed ticks. |
| 6 | The turn-five check passes | Can I resume a factory mid-recipe? | Save a machine halfway through its cycle. Remaining work is recorded. |
| 7 | Remaining work is recorded | Help me advance a fixed number of ticks after reload. | Advance a fixed number of ticks after reload. Its output tick matches uninterrupted simulation. |
| 7 | If the turn-six result differs | Can we trace what happens when we save a machine halfway through its cycle? I expected this result — remaining work is recorded. | Record the discrepancy and retry the same steps after the fix. Confirm that remaining work is recorded. |
| 8 | Its output tick matches uninterrupted simulation | Next I want to reload with blocked output. | Reload with blocked output. The completed item remains accounted for. |
| 9 | The completed item remains accounted for | Can we compare the turn-five example with what happens when we reload with blocked output? I want to be able to repeat both on the next build. | On the earlier fixture, repeat the turn-five check. Compare inventory, event order and per-machine output over fixed ticks. Then use the newer fixture to reload with blocked output and confirm that the completed item remains accounted for. |
| 10 | Both the earlier workflow and the turn-eight case pass | Give me a checkpoint comparison at the machine’s exact completion tick. | Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — remaining work is recorded, its output tick matches uninterrupted simulation, and the completed item remains accounted for. |

### 42.6 Recipe planning

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help me work backward from a desired factory output. | Plan a two-step recipe chain. Required raw quantities match hand calculations. |
| 2 | Required raw quantities match hand calculations | Allow a by-product to satisfy another line. | Compare fresh input demand. Recovered material reduces it. |
| 2 | If shared ingredients get counted twice | Show demand and production at each recipe node. | Compare a diamond recipe graph with a handwritten ledger. |
| 3 | Recovered material reduces it | Choose between alternate recipes. | Change one preference. Quantities update downstream. |
| 4 | Quantities update downstream | Respect integer batch sizes. | Request an odd output count. Expected surplus is visible. |
| 5 | Expected surplus is visible | Build the plan in the simulation. | Compare predicted and observed output after complete batches. |
| 6 | The turn-five check passes | Can a planner account for by-products? | Plan a recipe producing two products. Both appear in material totals. |
| 7 | Both appear in material totals | Can we add demand for its by-product? | Add demand for its by-product. The required extra production adjusts. |
| 7 | If the turn-six result differs | Can we trace what happens when we plan a recipe producing two products? I expected this result — both appear in material totals. | Repeat the turn-six test from its starting state. Confirm that both appear in material totals. |
| 8 | The required extra production adjusts | I’d also like to remove that demand. | Remove that demand. The surplus appears explicitly. |
| 9 | The surplus appears explicitly | Can we keep a regression case for what happens when we remove that demand? I’d like it exercised alongside the opening example. | On the earlier fixture, repeat the turn-one check. Plan a two-step recipe chain. Required raw quantities match hand calculations. Then use the newer fixture to remove that demand and confirm that the surplus appears explicitly. |
| 10 | Both the earlier workflow and the turn-eight case pass | Show the by-product balance before and after adding demand. | Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — both appear in material totals, the required extra production adjusts, and the surplus appears explicitly. |

### 42.7 Rail freight

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help me move materials between distant parts of the factory. | Shuttle one labeled load between stations. Items leave the source and arrive once at the destination. |
| 2 | Items leave the source and arrive once at the destination | Wait for a minimum load. | Partially fill the train. Departure follows the configured condition. |
| 2 | If a train unloads the wrong item | Trace cargo slots and station filters. | Load two item types and inspect both destination buffers. |
| 3 | Departure follows the configured condition | Share a single-track section. | Run opposing trains. Only one holds the exclusive section. |
| 4 | Only one holds the exclusive section | Change a route mid-service. | Inspect the loaded train. Its cargo remains accounted for. |
| 5 | Its cargo remains accounted for | Save in transit and reload. | Compare cargo, position and next station against continuous play. |
| 6 | The turn-five check passes | Let a freight train leave partly loaded. | Set a timed departure on a slow loader. The consist leaves at the allowed time. |
| 7 | The consist leaves at the allowed time | Now I’d like to cap one wagon’s accepted item. | Cap one wagon’s accepted item. Rejected stock stays at the station. |
| 7 | If the turn-six result differs | Can we trace what happens when we set a timed departure on a slow loader? I expected this result — the consist leaves at the allowed time. | Capture the failing case, then repeat it once after the change. Confirm that the consist leaves at the allowed time. |
| 8 | Rejected stock stays at the station | Now help me unload at the destination. | Unload at the destination. Shipped and received counts reconcile. |
| 9 | Shipped and received counts reconcile | Can we keep the turn-three example working when we unload at the destination? Give me a repeatable check for both. | On the earlier fixture, repeat the turn-three check. Run opposing trains. Only one holds the exclusive section. Then use the newer fixture to unload at the destination and confirm that shipped and received counts reconcile. |
| 10 | Both the earlier workflow and the turn-eight case pass | Give me a freight manifest reconciling loaded and unloaded quantities. | Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — the consist leaves at the allowed time, rejected stock stays at the station, and shipped and received counts reconcile. |

### 42.8 Circuit-controlled machinery

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Let me switch production on and off from signals inside the factory. | Wire a stock sensor to a machine. Production stops at the chosen threshold. |
| 2 | Production stops at the chosen threshold | Keep the machine from chattering around its stock threshold. | Compare on and off thresholds. One fluctuation does not cause repeated toggles. |
| 2 | If the signal oscillates around the threshold | Show sampled value and update order. | Replay a small inventory crossing from both directions. |
| 3 | One fluctuation does not cause repeated toggles | Combine two conditions. | Change stocks independently. Truth values follow the selected rule. |
| 4 | Truth values follow the selected rule | Delay a signal by one tick. | Step the circuit. Downstream state changes at the intended time. |
| 5 | Downstream state changes at the intended time | Share a controller blueprint. | Place a copy and compare its response to the same input sequence. |
| 6 | The turn-five check passes | Can I see a control circuit’s one-tick delay? | Toggle an input on a marked tick. The machine follows the declared evaluation order. |
| 7 | The machine follows the declared evaluation order | What happens if we feed its output back through a latch? | Feed its output back through a latch. States are observable per tick. |
| 7 | If the turn-six result differs | Can we trace what happens when we toggle an input on a marked tick? I expected this result — the machine follows the declared evaluation order. | Keep the original input and rerun the smallest failing step after the repair. Confirm that the machine follows the declared evaluation order. |
| 8 | States are observable per tick | Can we reset the latch? | Reset the latch. The next run starts from the documented state. |
| 9 | The next run starts from the documented state | Let’s keep a regression for the turn-four change alongside this case. It should catch a change where we reset the latch and lose the expected result. | On the earlier fixture, repeat the turn-four check. Step the circuit. Downstream state changes at the intended time. Then use the newer fixture to reset the latch and confirm that the next run starts from the documented state. |
| 10 | Both the earlier workflow and the turn-eight case pass | Mark input, latch and machine state on adjacent simulation ticks. | Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — the machine follows the declared evaluation order, states are observable per tick, and the next run starts from the documented state. |

### 42.9 Blueprint construction

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | I want to stamp out a proven line without placing every machine again. | Copy a small line and place it elsewhere. Relative positions and connections match. |
| 2 | Relative positions and connections match | Customize one recipe on placement. | Edit a parameter. The template remains reusable. |
| 2 | If a copied belt sends items backward | Show template coordinates and orientation. | Rotate the same asymmetric blueprint through four placements. |
| 3 | The template remains reusable | Handle collisions with existing machinery. | Preview a blocked placement. Nothing changes until accepted. |
| 4 | Nothing changes until accepted | Track missing construction items. | Build with limited stock. Partial progress is explicit. |
| 5 | Partial progress is explicit | Export and reimport the blueprint. | Compare machine settings, routing and input/output rates. |
| 6 | The turn-five check passes | Can I rotate an asymmetric blueprint? | Place an L-shaped layout with one input. The input faces its expected direction. |
| 7 | The input faces its expected direction | Help me rotate it a quarter turn. | Rotate it a quarter turn. Belt directions rotate with the footprint. |
| 7 | If the turn-six result differs | Can we trace what happens when we place an L-shaped layout with one input? I expected this result — the input faces its expected direction. | Record the discrepancy and retry the same steps after the fix. Confirm that the input faces its expected direction. |
| 8 | Belt directions rotate with the footprint | Next I want to overlap an existing machine. | Overlap an existing machine. The preview identifies the conflicting cells. |
| 9 | The preview identifies the conflicting cells | Can we compare the turn-five example with what happens when we overlap an existing machine? I want to be able to repeat both on the next build. | On the earlier fixture, repeat the turn-five check. Compare machine settings, routing and input/output rates. Then use the newer fixture to overlap an existing machine and confirm that the preview identifies the conflicting cells. |
| 10 | Both the earlier workflow and the turn-eight case pass | Give me a rotated blueprint proof showing the input direction and colliding cell. | Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — the input faces its expected direction, belt directions rotate with the footprint, and the preview identifies the conflicting cells. |

### 42.10 Production analytics

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help me tell whether a factory improvement really raised sustained output. | Measure a steady fixture over a fixed interval. Counted products match the output buffer change. |
| 2 | Counted products match the output buffer change | Compare two time windows. | Include a warmup interval. The selected interval is labeled. |
| 2 | If a graph confuses backlog with new production | Separate completed, delivered and stored items. | Drain an old buffer with production stopped. |
| 3 | The selected interval is labeled | Find the slowest stage by throughput. | Inspect a marked fixture. Its known limiting station is identified. |
| 4 | Its known limiting station is identified | Overlay an upgrade event. | Change one machine speed. The effect begins at the recorded tick. |
| 5 | The effect begins at the recorded tick | Export a reproducible comparison. | Check seed, measurement window and totals for both runs. |
| 6 | The turn-five check passes | Let me compare rates across a recipe change. | Mark the tick a machine changes recipe. The chart separates both product streams. |
| 7 | The chart separates both product streams | Can we expand the averaging window? | Expand the averaging window. Reported rates follow its longer interval. |
| 7 | If the turn-six result differs | Can we trace what happens when we mark the tick a machine changes recipe? I expected this result — the chart separates both product streams. | Repeat the turn-six test from its starting state. Confirm that the chart separates both product streams. |
| 8 | Reported rates follow its longer interval | I’d also like to reconcile the full run. | Reconcile the full run. Chart totals equal inventory changes plus recorded consumption. |
| 9 | Chart totals equal inventory changes plus recorded consumption | Can we keep a regression case for what happens when we reconcile the full run? I’d like it exercised alongside the opening example. | On the earlier fixture, repeat the turn-one check. Measure a steady fixture over a fixed interval. Counted products match the output buffer change. Then use the newer fixture to reconcile the full run and confirm that chart totals equal inventory changes plus recorded consumption. |
| 10 | Both the earlier workflow and the turn-eight case pass | Show how the recipe-change tick divides the two product totals. | Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — the chart separates both product streams, reported rates follow its longer interval, and chart totals equal inventory changes plus recorded consumption. |

## 43. Desktop planetarium

An observer explores the sky from a selected place and time and plans a night of viewing.

**Engineering depth.** Coordinate transforms, time standards, star catalogs, projection distortion, and moving objects all affect pointing accuracy.

**Milestones** — [Local sky](#431-local-sky) · [Catalog and identification](#432-catalog-and-identification) · [Time and motion](#433-time-and-motion) · [Optics and framing](#434-optics-and-framing) · [Finder charts](#435-finder-charts) · [Planetary ephemerides](#436-planetary-ephemerides) · [Atmosphere and refraction](#437-atmosphere-and-refraction) · [Observation planner](#438-observation-planner) · [Sky mosaics](#439-sky-mosaics) · [Observation log](#4310-observation-log)

### 43.1 Local sky

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Show me what is above the horizon from my observing spot. | Use a synthetic object on the celestial equator viewed from the equator at transit. Verify it reaches the zenith and follows the expected orientation around transit. |
| 2 | If the opening check passes | Show altitude and azimuth for one bright object. | Compare a known meridian transit against the fixture. |
| 2 | If a star appears on the wrong side of the sky | Trace the observer coordinates and sidereal instant used for this view. | Compare the meridian fixture just before, at and after transit. |
| 3 | The meridian reference checks out | Let me change latitude without changing the instant. | Check pole altitude against the observer latitude. |
| 4 | Observer latitude changes the sky as expected | Keep north recognizable as I pan across the zenith. | Trace a small triangle around transit and inspect orientation. |
| 5 | Orientation remains understandable near zenith | Save the observing location. | Reopen and compare coordinates and the computed local sky. |
| 6 | The turn-five check passes | Can I orient the sky at opposite latitudes? | Place the observer at a known northern latitude. The celestial pole altitude matches the latitude in the geometric view. |
| 7 | The celestial pole altitude matches the latitude in the geometric view | Can we move to the equator? | Move to the equator. The pole lies on the horizon. |
| 7 | If the turn-six result differs | Can we trace what happens when we place the observer at a known northern latitude? I expected this result — the celestial pole altitude matches the latitude in the geometric view. | Repeat the turn-six test from its starting state. Confirm that the celestial pole altitude matches the latitude in the geometric view. |
| 8 | The pole lies on the horizon | I’d also like to cross into the south. | Cross into the south. The southern pole rises above the horizon. |
| 9 | The southern pole rises above the horizon | Can we keep a regression case for what happens when we cross into the south? I’d like it exercised alongside the opening example. | On the earlier fixture, repeat the turn-one check. Use a synthetic object on the celestial equator viewed from the equator at transit. Verify it reaches the zenith and follows the expected orientation around transit. Then use the newer fixture to cross into the south and confirm that the southern pole rises above the horizon. |
| 10 | Both the earlier workflow and the turn-eight case pass | Give me three horizon charts marked with site latitude and visible pole. | Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — the celestial pole altitude matches the latitude in the geometric view, the pole lies on the horizon, and the southern pole rises above the horizon. |

### 43.2 Catalog and identification

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | I want to identify what I’m pointing at in a crowded patch of sky. | Load a small catalog with coordinates, magnitudes and two close neighbors. Pick each neighbor at high zoom and verify its identity and angular position. |
| 2 | If the opening check passes | Select the nearest star at different zoom levels. | Compare angular distance with the chosen star. |
| 2 | If clicking the close pair chooses the distant star | Use sky angle when resolving the pick. | Click between two known positions at two zoom levels. |
| 3 | Close stars can be selected reliably | Hide faint stars without losing a selected object silently. | Raise the visibility threshold and inspect selection status. |
| 4 | The selection survives a visibility change predictably | Search by either catalog ID or common name. | Verify both take you to the same sky position. |
| 5 | Alternate catalog names resolve correctly | Keep catalogs with duplicate names distinguishable. | Inspect catalog and source identifier for each match. |
| 6 | The turn-five check passes | Can duplicate star names coexist? | Load two catalog entries sharing a display name. Both identifiers remain searchable. |
| 7 | Both identifiers remain searchable | Now I’d like to select the fainter one. | Select the fainter one. Its own coordinates are displayed. |
| 7 | If the turn-six result differs | Can we trace what happens when we load two catalog entries sharing a display name? I expected this result — both identifiers remain searchable. | Capture the failing case, then repeat it once after the change. Confirm that both identifiers remain searchable. |
| 8 | Its own coordinates are displayed | Now help me move the pointing center. | Move the pointing center. Selection still identifies the same catalog object. |
| 9 | Selection still identifies the same catalog object | Can we keep the turn-three example working when we move the pointing center? Give me a repeatable check for both. | On the earlier fixture, repeat the turn-three check. Raise the visibility threshold and inspect selection status. Then use the newer fixture to move the pointing center and confirm that selection still identifies the same catalog object. |
| 10 | Both the earlier workflow and the turn-eight case pass | Give me a finder note distinguishing the two same-named catalog entries. | Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — both identifiers remain searchable, its own coordinates are displayed, and selection still identifies the same catalog object. |

### 43.3 Time and motion

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Let me scrub a night and see when a target clears a hill. | Use a fixed artificial horizon profile. Compare the crossing time with a finer-step calculation and verify changing display timezone leaves the physical instant unchanged. |
| 2 | If the opening check passes | Let me step to the next horizon crossing. | Check rising versus setting around the event. |
| 2 | If a timezone change moves the target | Keep the physical observing instant separate from its displayed time. | Compare coordinates at the same UTC timestamp in both displays. |
| 3 | The crossing direction and time make sense | Show when the clock display crossed midnight locally. | Keep UTC fixed and compare the physical coordinates. |
| 4 | Local midnight preserves the physical instant | Explain why a target never rises at this latitude. | Use a circumpolar or permanently hidden fixture. |
| 5 | Always-hidden or circumpolar cases are explained | Save an observing window through a timezone change. | Reopen and compare absolute start and end instants. |
| 6 | The turn-five check passes | Let me advance by a sidereal day. | Step a fixed site by one sidereal day. A fixed star returns near its original apparent direction. |
| 7 | A fixed star returns near its original apparent direction | What happens if we step by a solar day instead? | Step by a solar day instead. The small offset is visible. |
| 7 | If the turn-six result differs | Can we trace what happens when we step a fixed site by one sidereal day? I expected this result — a fixed star returns near its original apparent direction. | Keep the original input and rerun the smallest failing step after the repair. Confirm that a fixed star returns near its original apparent direction. |
| 8 | The small offset is visible | Can we return to the recorded instant? | Return to the recorded instant. The original altitude and azimuth return. |
| 9 | The original altitude and azimuth return | Let’s keep a regression for the turn-four change alongside this case. It should catch a change where we return to the recorded instant and lose the expected result. | On the earlier fixture, repeat the turn-four check. Use a circumpolar or permanently hidden fixture. Then use the newer fixture to return to the recorded instant and confirm that the original altitude and azimuth return. |
| 10 | Both the earlier workflow and the turn-eight case pass | Show the marked star after one solar day and one sidereal day. | Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — a fixed star returns near its original apparent direction, the small offset is visible, and the original altitude and azimuth return. |

### 43.4 Optics and framing

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help me decide what fits in the eyepiece before I go outside. | Place a known star pair inside a specified angular field. Compare the angular separation of the pair with the stated field diameter. |
| 2 | If the opening check passes | Compare two eyepiece fields on the same object. | Check the ratio of angular diameters. |
| 2 | If the eyepiece overlays disagree on orientation | Show which transform belongs to the optical view. | Follow one asymmetric star triangle while rotating and mirroring. |
| 3 | Fields of view scale consistently | Rotate the finder view without rotating the sky itself. | Inspect position angle versus celestial coordinates. |
| 4 | Optical orientation is distinguishable from sky motion | Show whether a target fits in a rectangular sensor. | Move a corner star just across its footprint. |
| 5 | A rectangular sensor’s limits are clear | Reopen the planned framing later. | Check center, orientation, field size and observing instant. |
| 6 | The turn-five check passes | Can I rotate a rectangular detector around a target? | Center a star in a narrow frame. It lies at the frame center. |
| 7 | It lies at the frame center | Help me rotate the detector ninety degrees. | Rotate the detector ninety degrees. The center stays fixed as corners rotate. |
| 7 | If the turn-six result differs | Can we trace what happens when we center a star in a narrow frame? I expected this result — it lies at the frame center. | Record the discrepancy and retry the same steps after the fix. Confirm that it lies at the frame center. |
| 8 | The center stays fixed as corners rotate | Next I want to double the focal length. | Double the focal length. The displayed angular field narrows. |
| 9 | The displayed angular field narrows | Can we compare the turn-five example with what happens when we double the focal length? I want to be able to repeat both on the next build. | On the earlier fixture, repeat the turn-five check. Check center, orientation, field size and observing instant. Then use the newer fixture to double the focal length and confirm that the displayed angular field narrows. |
| 10 | Both the earlier workflow and the turn-eight case pass | Give me a detector overlay before and after rotating around its target. | Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — it lies at the frame center, the center stays fixed as corners rotate, and the displayed angular field narrows. |

### 43.5 Finder charts

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Give me printable charts I can match to what I see through the eyepiece. | Check a known star triangle under mirrored and upright orientations. Compare field angle, angular separations, and chart orientation after reopening. |
| 2 | If the opening check passes | Print a chart I can read under dim light. | Inspect magnitude ordering and labels in a grayscale proof. |
| 2 | If the printed chart has its east and west reversed | Make the chosen viewing convention travel with the export. | Compare a marked asymmetric triangle on screen and on the chart. |
| 3 | The dark-adapted chart reads well | Make east and west unambiguous on a mirrored chart. | Compare an asymmetric star triangle under each orientation. |
| 4 | Mirrored orientation is explicit | Keep scale consistent when changing paper size. | Measure a known angular separation against the chart grid. |
| 5 | The printed field scale checks out | Rebuild the chart from a saved observation. | Compare center, time, field angle and label identities. |
| 6 | The turn-five check passes | Can a field chart work under red light? | Render a chart with labeled comparison stars. Their magnitude order is legible. |
| 7 | Their magnitude order is legible | Can we switch to monochrome night printing? | Switch to monochrome night printing. Symbols remain distinguishable. |
| 7 | If the turn-six result differs | Can we trace what happens when we render a chart with labeled comparison stars? I expected this result — their magnitude order is legible. | Repeat the turn-six test from its starting state. Confirm that their magnitude order is legible. |
| 8 | Symbols remain distinguishable | I’d also like to rotate the chart to match the eyepiece. | Rotate the chart to match the eyepiece. Guide stars keep their relative pattern. |
| 9 | Guide stars keep their relative pattern | Can we keep a regression case for what happens when we rotate the chart to match the eyepiece? I’d like it exercised alongside the opening example. | On the earlier fixture, repeat the turn-one check. Check a known star triangle under mirrored and upright orientations. Compare field angle, angular separations, and chart orientation after reopening. Then use the newer fixture to rotate the chart to match the eyepiece and confirm that guide stars keep their relative pattern. |
| 10 | Both the earlier workflow and the turn-eight case pass | Prepare a monochrome finder sheet with orientation and comparison stars. | Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — their magnitude order is legible, symbols remain distinguishable, and guide stars keep their relative pattern. |

### 43.6 Planetary ephemerides

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help me follow a moving object against the star background. | Load a small dated reference table. Computed positions agree at its supplied epochs within tolerance. |
| 2 | Computed positions agree at its supplied epochs within tolerance | Interpolate between stored epochs. | Test a withheld reference position. Error is measurable. |
| 2 | If the object is consistently offset | Show epoch, reference frame and time scale. | Compare all three metadata values with the reference table. |
| 3 | Error is measurable | Compare geocentric and observer-relative views. | Use a nearby fixture. The expected parallax is visible. |
| 4 | The expected parallax is visible | Find closest approach to a selected star. | Refine the search interval. The estimated minimum stabilizes. |
| 5 | The estimated minimum stabilizes | Save an observation list. | Recompute dates, coordinates and declared model on reopen. |
| 6 | The turn-five check passes | Let me inspect a planet near a date boundary. | Compare positions immediately before and after UTC midnight. Motion remains continuous. |
| 7 | Motion remains continuous | Now I’d like to change the displayed time zone. | Change the displayed time zone. The same instant gives the same position. |
| 7 | If the turn-six result differs | Can we trace what happens when we compare positions immediately before and after UTC midnight? I expected this result — motion remains continuous. | Capture the failing case, then repeat it once after the change. Confirm that motion remains continuous. |
| 8 | The same instant gives the same position | Now help me compare a second tabulated instant. | Compare a second tabulated instant. The angular difference stays within the selected reference tolerance. |
| 9 | The angular difference stays within the selected reference tolerance | Can we keep the turn-three example working when we compare a second tabulated instant? Give me a repeatable check for both. | On the earlier fixture, repeat the turn-three check. Use a nearby fixture. The expected parallax is visible. Then use the newer fixture to compare a second tabulated instant and confirm that the angular difference stays within the selected reference tolerance. |
| 10 | Both the earlier workflow and the turn-eight case pass | Give me a position comparison across midnight using explicit UTC instants. | Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — motion remains continuous, the same instant gives the same position, and the angular difference stays within the selected reference tolerance. |

### 43.7 Atmosphere and refraction

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help me understand why an object near the horizon appears higher than its geometric position. | Compare geometric and refracted altitudes. Both values are explicit at the same instant. |
| 2 | Both values are explicit at the same instant | Change pressure in the model. | Compare the corrected altitude. The change follows the documented model. |
| 2 | If refraction is applied twice | Trace the altitude shown by the renderer and readout. | Toggle the model on a horizon reference. |
| 3 | The change follows the documented model | Compare low and high targets. | Inspect the correction. The near-horizon correction is larger in the valid range. |
| 4 | The near-horizon correction is larger in the valid range | Show where the model ceases to apply. | Move below its valid range. Uncertainty or fallback is identified. |
| 5 | Uncertainty or fallback is identified | Export a comparison table. | Match time, site and atmosphere settings across rows. |
| 6 | The turn-five check passes | Can I switch refraction off at the horizon? | Compare a low star with refraction enabled and disabled. Its apparent altitude changes. |
| 7 | Its apparent altitude changes | What happens if we repeat near zenith? | Repeat near zenith. The correction is smaller. |
| 7 | If the turn-six result differs | Can we trace what happens when we compare a low star with refraction enabled and disabled? I expected this result — its apparent altitude changes. | Keep the original input and rerun the smallest failing step after the repair. Confirm that its apparent altitude changes. |
| 8 | The correction is smaller | Can we change pressure at fixed pointing? | Change pressure at fixed pointing. The low-altitude correction follows the selected model. |
| 9 | The low-altitude correction follows the selected model | Let’s keep a regression for the turn-four change alongside this case. It should catch a change where we change pressure at fixed pointing and lose the expected result. | On the earlier fixture, repeat the turn-four check. Move below its valid range. Uncertainty or fallback is identified. Then use the newer fixture to change pressure at fixed pointing and confirm that the low-altitude correction follows the selected model. |
| 10 | Both the earlier workflow and the turn-eight case pass | Plot the low-altitude correction beside its near-zenith counterpart. | Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — its apparent altitude changes, the correction is smaller, and the low-altitude correction follows the selected model. |

### 43.8 Observation planner

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | I want a shortlist of targets I can actually see tonight. | Select targets with known altitude tracks. The plan keeps those above the chosen limit. |
| 2 | The plan keeps those above the chosen limit | Limit observing windows. | Add a short availability window. Every scheduled observation fits. |
| 2 | If a target is scheduled below the hill | Show which horizon profile the planner used. | Compare its scheduled altitude against the obstruction at that azimuth. |
| 3 | Every scheduled observation fits | Prioritize one faint target. | Change its priority. Conflicts and tradeoffs are visible. |
| 4 | Conflicts and tradeoffs are visible | Reserve time to move between targets. | Add a fixed slew overhead. Infeasible adjacent slots disappear. |
| 5 | Infeasible adjacent slots disappear | Print the night’s sequence. | Compare local times, UTC and target identifiers. |
| 6 | The turn-five check passes | Let me plan around a blocked horizon. | Add a tall obstruction to the east. Visibility starts later on that bearing. |
| 7 | Visibility starts later on that bearing | Help me move the target to an unobstructed azimuth. | Move the target to an unobstructed azimuth. The horizon mask there is unchanged. |
| 7 | If the turn-six result differs | Can we trace what happens when we add a tall obstruction to the east? I expected this result — visibility starts later on that bearing. | Record the discrepancy and retry the same steps after the fix. Confirm that visibility starts later on that bearing. |
| 8 | The horizon mask there is unchanged | Next I want to remove the obstruction. | Remove the obstruction. The original observing window returns. |
| 9 | The original observing window returns | Can we compare the turn-five example with what happens when we remove the obstruction? I want to be able to repeat both on the next build. | On the earlier fixture, repeat the turn-five check. Compare local times, UTC and target identifiers. Then use the newer fixture to remove the obstruction and confirm that the original observing window returns. |
| 10 | Both the earlier workflow and the turn-eight case pass | Give me an observing window with the obstructed bearing marked. | Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — visibility starts later on that bearing, the horizon mask there is unchanged, and the original observing window returns. |

### 43.9 Sky mosaics

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help me cover a wide object with a camera that captures only a small field. | Tile a known angular rectangle. The planned frames cover it at the selected overlap. |
| 2 | The planned frames cover it at the selected overlap | Rotate the camera grid. | Inspect corner coverage. The target remains covered. |
| 2 | If tiles leave gaps at high latitude | Measure overlap on the celestial sphere. | Compare equivalent fields near the equator and near a pole. |
| 3 | The target remains covered | Skip one obstructed panel. | Mark its status. Neighboring panels retain their centers. |
| 4 | Neighboring panels retain their centers | Plan a second night for missing panels. | Load completed pointings. Only outstanding tiles are selected. |
| 5 | Only outstanding tiles are selected | Export panel coordinates. | Reimport them and verify footprint and overlap. |
| 6 | The turn-five check passes | Can a mosaic cross the zero-hour meridian? | Tile a field straddling right ascension zero. Neighboring tiles stay adjacent. |
| 7 | Neighboring tiles stay adjacent | Can we rotate the mosaic? | Rotate the mosaic. Overlap is maintained in sky coordinates. |
| 7 | If the turn-six result differs | Can we trace what happens when we tile a field straddling right ascension zero? I expected this result — neighboring tiles stay adjacent. | Repeat the turn-six test from its starting state. Confirm that neighboring tiles stay adjacent. |
| 8 | Overlap is maintained in sky coordinates | I’d also like to export centers in pointing order. | Export centers in pointing order. Consecutive centers stay within the planned step. |
| 9 | Consecutive centers stay within the planned step | Can we keep a regression case for what happens when we export centers in pointing order? I’d like it exercised alongside the opening example. | On the earlier fixture, repeat the turn-one check. Tile a known angular rectangle. The planned frames cover it at the selected overlap. Then use the newer fixture to export centers in pointing order and confirm that consecutive centers stay within the planned step. |
| 10 | Both the earlier workflow and the turn-eight case pass | Export a pointing list and tile plot spanning zero hours of right ascension. | Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — neighboring tiles stay adjacent, overlap is maintained in sky coordinates, and consecutive centers stay within the planned step. |

### 43.10 Observation log

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Let me record what I actually saw and revisit it a season later. | Log two observations of one target. Each retains its time, site and instrument. |
| 2 | Each retains its time, site and instrument | Record an unsuccessful sighting. | Search the log. A non-detection stays distinguishable from an observation. |
| 2 | If notes attach to the wrong catalog object | Show resolved catalog identity. | Compare two objects sharing a display alias. |
| 3 | A non-detection stays distinguishable from an observation | Attach a sketch at the observed rotation. | Reopen the field. The sketch orientation is reproducible. |
| 4 | The sketch orientation is reproducible | Compare sessions by instrument. | Filter the two entries. Metadata and notes stay together. |
| 5 | Metadata and notes stay together | Export a portable observing journal. | Reopen and recreate the sky at both logged instants. |
| 6 | The turn-five check passes | Can I log two looks at one object overnight? | Record two visits on either side of midnight. Both attach to the same target. |
| 7 | Both attach to the same target | Now I’d like to change the site time zone. | Change the site time zone. Stored observation instants stay fixed. |
| 7 | If the turn-six result differs | Can we trace what happens when we record two visits on either side of midnight? I expected this result — both attach to the same target. | Capture the failing case, then repeat it once after the change. Confirm that both attach to the same target. |
| 8 | Stored observation instants stay fixed | Now help me export the night’s log. | Export the night’s log. Both visits appear at their intended times. |
| 9 | Both visits appear at their intended times | Can we keep the turn-three example working when we export the night’s log? Give me a repeatable check for both. | On the earlier fixture, repeat the turn-three check. Reopen the field. The sketch orientation is reproducible. Then use the newer fixture to export the night’s log and confirm that both visits appear at their intended times. |
| 10 | Both the earlier workflow and the turn-eight case pass | Give me one observing log showing both visits and their original instants. | Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — both attach to the same target, stored observation instants stay fixed, and both visits appear at their intended times. |

## 44. Chess engine and analysis board

A club player can explore variations, analyze a position, and return to any branch of a game.

**Engineering depth.** Legal move generation, repetition state, search, transposition caching, and variation navigation build separate layers of correctness.

**Milestones** — [Rules and history](#441-rules-and-history) · [Game import and notation](#442-game-import-and-notation) · [Search and analysis](#443-search-and-analysis) · [Endgame practice](#444-endgame-practice) · [Variation workspace](#445-variation-workspace) · [Opening repertoire](#446-opening-repertoire) · [Tournament clocks](#447-tournament-clocks) · [Endgame table lookup](#448-endgame-table-lookup) · [Engine match arena](#449-engine-match-arena) · [Analysis annotations](#4410-analysis-annotations)

### 44.1 Rules and history

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Let me play and rewind a game where special moves actually matter. | From the initial position count 20 legal moves and 400 two-ply continuations. Add castling-through-check, en passant and promotion fixtures. |
| 2 | If the opening check passes | Show legal moves for the pinned piece. | Try leaving the king exposed and inspect the rejected move. |
| 2 | If rewinding changes the legal moves | Restore the hidden move rights along with the pieces. | Undo castling and an en passant sequence and compare legal move lists. |
| 3 | Pinned-piece moves are legal | Undo castling and en passant correctly. | Compare piece placement, rights and en passant state. |
| 4 | Undo restores special-move state | Distinguish positions that look alike but have different move rights. | Compare legal moves in paired board fixtures. |
| 5 | Different rights produce different move lists | Reopen a promoted position and rewind it. | Verify the restored pawn and complete game state. |
| 6 | The turn-five check passes | Can a pinned pawn capture en passant? | Load a position where the capture exposes its own king. The illegal capture is excluded. |
| 7 | The illegal capture is excluded | Now I’d like to move the pinning piece away. | Move the pinning piece away. The otherwise legal capture becomes available. |
| 7 | If the turn-six result differs | Can we trace what happens when we load a position where the capture exposes its own king? I expected this result — the illegal capture is excluded. | Capture the failing case, then repeat it once after the change. Confirm that the illegal capture is excluded. |
| 8 | The otherwise legal capture becomes available | Now help me take back the preceding double move. | Take back the preceding double move. The en-passant right disappears. |
| 9 | The en-passant right disappears | Can we keep the turn-three example working when we take back the preceding double move? Give me a repeatable check for both. | On the earlier fixture, repeat the turn-three check. Compare piece placement, rights and en passant state. Then use the newer fixture to take back the preceding double move and confirm that the en-passant right disappears. |
| 10 | Both the earlier workflow and the turn-eight case pass | Give me the two board positions that make the en-passant capture illegal and legal. | Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — the illegal capture is excluded, the otherwise legal capture becomes available, and the en-passant right disappears. |

### 44.2 Game import and notation

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | I want to open a game somebody wrote down and replay it at the board. | Load a short game with castling, a check and two pieces able to target one square. Step through the moves and check board positions against a hand-replayed reference. |
| 2 | If the opening check passes | Explain an ambiguous move in the score. | Remove disambiguation in a copy and inspect the indicated ply. |
| 2 | If the imported game diverges at one move | Explain which legal pieces could produce that notation. | Inspect the first divergent half-move in a game with ambiguous origins. |
| 3 | Ambiguous notation is explained | Start from a position other than the usual opening. | Load a FEN setup and compare side to move and rights. |
| 4 | A nonstandard starting position loads correctly | Let me navigate by move number. | Check white and black half-moves around a capture. |
| 5 | Move-number navigation lands at the right half-move | Export the main line and replay it from scratch. | Compare positions at each ply and the declared result. |
| 6 | The turn-five check passes | Can I import two games with the same players? | Load a two-game notation file. Both games have separate histories. |
| 7 | Both games have separate histories | What happens if we select the second game’s variation? | Select the second game’s variation. It opens at its own position. |
| 7 | If the turn-six result differs | Can we trace what happens when we load a two-game notation file? I expected this result — both games have separate histories. | Keep the original input and rerun the smallest failing step after the repair. Confirm that both games have separate histories. |
| 8 | It opens at its own position | Can we export it alone? | Export it alone. Reimport yields exactly that game and its moves. |
| 9 | Reimport yields exactly that game and its moves | Let’s keep a regression for the turn-four change alongside this case. It should catch a change where we export it alone and lose the expected result. | On the earlier fixture, repeat the turn-four check. Check white and black half-moves around a capture. Then use the newer fixture to export it alone and confirm that reimport yields exactly that game and its moves. |
| 10 | Both the earlier workflow and the turn-eight case pass | Give me a standalone game file containing just the intended variation. | Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — both games have separate histories, it opens at its own position, and reimport yields exactly that game and its moves. |

### 44.3 Search and analysis

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Explain a promising line and keep the board responsive while thinking. | Use a forced mate-in-one and a stalemate. Check the score and line, then cancel analysis and verify the board’s move history stays intact. |
| 2 | If the opening check passes | Show why the top move is legal in the displayed position. | Step through the principal variation and validate each move. |
| 2 | If analysis suggests an illegal move | Trace the displayed variation from its actual root position. | Validate every move up to the first invalid one and compare root identity. |
| 3 | The suggested line is legal | Limit thinking time without freezing the board. | Cancel a search and check the current best completed result. |
| 4 | Cancellation leaves board state intact | Handle repetition during search. | Compare repeated positions with and without a claimable draw under the chosen rules. |
| 5 | The search accounts for claimable repetition | Analyze a different branch without stale results. | Switch positions mid-search and check reported root and move list. |
| 6 | The turn-five check passes | Can I compare analysis with colors reversed? | Evaluate a small mirrored test position. The score perspective is identifiable. |
| 7 | The score perspective is identifiable | Help me switch side to move. | Switch side to move. The engine reports the new root side. |
| 7 | If the turn-six result differs | Can we trace what happens when we evaluate a small mirrored test position? I expected this result — the score perspective is identifiable. | Record the discrepancy and retry the same steps after the fix. Confirm that the score perspective is identifiable. |
| 8 | The engine reports the new root side | Next I want to replay the principal variation. | Replay the principal variation. Every suggested move is legal from its predecessor. |
| 9 | Every suggested move is legal from its predecessor | Can we compare the turn-five example with what happens when we replay the principal variation? I want to be able to repeat both on the next build. | On the earlier fixture, repeat the turn-five check. Switch positions mid-search and check reported root and move list. Then use the newer fixture to replay the principal variation and confirm that every suggested move is legal from its predecessor. |
| 10 | Both the earlier workflow and the turn-eight case pass | Save the evaluated position with a principal variation I can replay. | Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — the score perspective is identifiable, the engine reports the new root side, and every suggested move is legal from its predecessor. |

### 44.4 Endgame practice

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help me rehearse winning or drawing a position instead of memorizing a move list. | Load a known mate-in-one and a drawn stalemate exercise. Verify the mate has a legal winning move and the stalemate ends with no legal moves and no check. |
| 2 | If the opening check passes | Offer a hint without making the move. | Check the board and history before and after revealing it. |
| 2 | If a hint silently advances the puzzle | Keep the suggested move separate from played history. | Request two hints and compare board, move count and side to move. |
| 3 | Hints leave the game state unchanged | Explain when my attempt changes the outcome. | Compare two labeled solution branches in a small puzzle. |
| 4 | The outcome of each move is understandable | Restart an exercise from its original side to move. | Check castling rights, clocks and setup as applicable. |
| 5 | Restart returns to the intended exercise | Save progress without revealing unused solutions. | Reopen a practice session and confirm the current attempt and remaining hints. |
| 6 | The turn-five check passes | Let me practice defending a drawn ending. | Load a verified drawn position. The starting classification is visible. |
| 7 | The starting classification is visible | Can we play a known losing defense? | Play a known losing defense. The outcome classification changes. |
| 7 | If the turn-six result differs | Can we trace what happens when we load a verified drawn position? I expected this result — the starting classification is visible. | Repeat the turn-six test from its starting state. Confirm that the starting classification is visible. |
| 8 | The outcome classification changes | I’d also like to undo the defense. | Undo the defense. The original drawn position returns. |
| 9 | The original drawn position returns | Can we keep a regression case for what happens when we undo the defense? I’d like it exercised alongside the opening example. | On the earlier fixture, repeat the turn-one check. Load a known mate-in-one and a drawn stalemate exercise. Verify the mate has a legal winning move and the stalemate ends with no legal moves and no check. Then use the newer fixture to undo the defense and confirm that the original drawn position returns. |
| 10 | Both the earlier workflow and the turn-eight case pass | Give me a practice position with the drawing and losing defenses marked. | Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — the starting classification is visible, the outcome classification changes, and the original drawn position returns. |

### 44.5 Variation workspace

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | I want to compare two sidelines and send the annotated game to my coach. | Create a nested variation, annotate both branches, export PGN and reopen. Match positions, branch structure, comments and game result. |
| 2 | If the opening check passes | Give two variations at the same move different comments. | Reopen and verify each annotation stays on its branch. |
| 2 | If comments follow the wrong variation | Keep each annotation tied to its branch position. | Export two sibling moves with distinct comments and reopen the game. |
| 3 | Sibling comments stay with their variations | Promote a sideline to the main continuation. | Compare the branch structure without losing its sibling. |
| 4 | A promoted line retains its alternatives | Keep evaluation marks distinct from move text. | Export and parse notation independently. |
| 5 | Evaluation marks survive interchange | Round-trip a nested study from a nonstandard start. | Compare FEN, positions, comments and variation order. |
| 6 | The turn-five check passes | Can two sidelines start with the same check? | Create two branches with a shared first move. The common position is identifiable. |
| 7 | The common position is identifiable | Now I’d like to annotate only a later move in one line. | Annotate only a later move in one line. The sibling stays unchanged. |
| 7 | If the turn-six result differs | Can we trace what happens when we create two branches with a shared first move? I expected this result — the common position is identifiable. | Capture the failing case, then repeat it once after the change. Confirm that the common position is identifiable. |
| 8 | The sibling stays unchanged | Now help me promote that line to main. | Promote that line to main. Both lines keep their individual annotations. |
| 9 | Both lines keep their individual annotations | Can we keep the turn-three example working when we promote that line to main? Give me a repeatable check for both. | On the earlier fixture, repeat the turn-three check. Compare the branch structure without losing its sibling. Then use the newer fixture to promote that line to main and confirm that both lines keep their individual annotations. |
| 10 | Both the earlier workflow and the turn-eight case pass | Export the promoted chess line together with its annotated sibling. | Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — the common position is identifiable, the sibling stays unchanged, and both lines keep their individual annotations. |

### 44.6 Opening repertoire

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help me practice the openings I actually play. | Record two branches from one position. Both continuations are reachable in the repertoire. |
| 2 | Both continuations are reachable in the repertoire | Train one color’s choices. | Choose the opposite side. The expected training moves change. |
| 2 | If a transposition duplicates a position incorrectly | Show position identity including move rights. | Compare two move orders ending with equivalent boards. |
| 3 | The expected training moves change | Record an alternative response. | Revisit the branch. Both accepted replies remain available. |
| 4 | Both accepted replies remain available | Flag a line with a missing reply. | Stop at its frontier. The incomplete branch is identifiable. |
| 5 | The incomplete branch is identifiable | Export and reimport the repertoire. | Compare positions, labels and continuation counts. |
| 6 | The turn-five check passes | Can a repertoire spot transpositions? | Reach the same position by two move orders. Both paths reach the same study position under the chosen identity rule. |
| 7 | Both paths reach the same study position under the chosen identity rule | What happens if we remove one move order? | Remove one move order. The other remains usable. |
| 7 | If the turn-six result differs | Can we trace what happens when we reach the same position by two move orders? I expected this result — both paths reach the same study position under the chosen identity rule. | Keep the original input and rerun the smallest failing step after the repair. Confirm that both paths reach the same study position under the chosen identity rule. |
| 8 | The other remains usable | Can we test a position with different castling rights? | Test a position with different castling rights. It remains distinguishable. |
| 9 | It remains distinguishable | Let’s keep a regression for the turn-four change alongside this case. It should catch a change where we test a position with different castling rights and lose the expected result. | On the earlier fixture, repeat the turn-four check. Stop at its frontier. The incomplete branch is identifiable. Then use the newer fixture to test a position with different castling rights and confirm that it remains distinguishable. |
| 10 | Both the earlier workflow and the turn-eight case pass | Give me a repertoire diagram showing where both move orders meet. | Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — both paths reach the same study position under the chosen identity rule, the other remains usable, and it remains distinguishable. |

### 44.7 Tournament clocks

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Let me play a timed game with a clock I can trust. | Run a synthetic clock through three moves. Elapsed and increment totals match the time-control rule. |
| 2 | Elapsed and increment totals match the time-control rule | Support delay separately from increment. | Use a short and a long turn. The two modes give their expected totals. |
| 2 | If a move adds time twice | Show clock transitions around a single legal move. | Compare a successful move with an illegal attempt. |
| 3 | The two modes give their expected totals | Pause for an interruption. | Advance wall time while paused. Remaining game time stays fixed. |
| 4 | Remaining game time stays fixed | Cross a time-control boundary. | Make the required move count. The second-period bonus applies once. |
| 5 | The second-period bonus applies once | Save a timed game. | Reopen and inspect both clocks, move count and active side. |
| 6 | The turn-five check passes | Can I pause a clock during a ruling? | Pause halfway through a player’s turn. Both clocks stop. |
| 7 | Both clocks stop | Help me resume for the same player. | Resume for the same player. Only that clock runs. |
| 7 | If the turn-six result differs | Can we trace what happens when we pause halfway through a player’s turn? I expected this result — both clocks stop. | Record the discrepancy and retry the same steps after the fix. Confirm that both clocks stop. |
| 8 | Only that clock runs | Next I want to finish the move. | Finish the move. The configured increment is awarded exactly once. |
| 9 | The configured increment is awarded exactly once | Can we compare the turn-five example with what happens when we finish the move? I want to be able to repeat both on the next build. | On the earlier fixture, repeat the turn-five check. Reopen and inspect both clocks, move count and active side. Then use the newer fixture to finish the move and confirm that the configured increment is awarded exactly once. |
| 10 | Both the earlier workflow and the turn-eight case pass | Give me a clock log showing one increment across the pause and resume. | Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — both clocks stop, only that clock runs, and the configured increment is awarded exactly once. |

### 44.8 Endgame table lookup

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help me study small endings where exact outcomes are available offline. | Load a tiny labeled lookup fixture. Known win, draw and loss cases match the reference. |
| 2 | Known win, draw and loss cases match the reference | Explain the reported distance measure. | Compare a mate-distance and a zeroing-distance example. Units and meaning are explicit. |
| 2 | If the outcome flips with color | Show side-to-move perspective. | Inspect the same piece placement with the other side to move. |
| 3 | Units and meaning are explicit | Ignore positions outside installed coverage. | Add an extra piece. The engine falls back visibly. |
| 4 | The engine falls back visibly | Rank legal moves by the lookup. | Play an optimal fixture move. The promised outcome is preserved. |
| 5 | The promised outcome is preserved | Verify an offline study session. | Compare queried keys, results and selected moves after restart. |
| 6 | The turn-five check passes | Can I tell an unknown ending from a draw? | Query an unsupported material set. The lookup reports unavailable. |
| 7 | The lookup reports unavailable | Can we query a known local drawn fixture? | Query a known local drawn fixture. The result explicitly reports a draw. |
| 7 | If the turn-six result differs | Can we trace what happens when we query an unsupported material set? I expected this result — the lookup reports unavailable. | Repeat the turn-six test from its starting state. Confirm that the lookup reports unavailable. |
| 8 | The result explicitly reports a draw | I’d also like to remove its table file in a test copy. | Remove its table file in a test copy. The same position now reports unavailable. |
| 9 | The same position now reports unavailable | Can we keep a regression case for what happens when we remove its table file in a test copy? I’d like it exercised alongside the opening example. | On the earlier fixture, repeat the turn-one check. Load a tiny labeled lookup fixture. Known win, draw and loss cases match the reference. Then use the newer fixture to remove its table file in a test copy and confirm that the same position now reports unavailable. |
| 10 | Both the earlier workflow and the turn-eight case pass | Show the drawn and unavailable endgame results beside their material sets. | Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — the lookup reports unavailable, the result explicitly reports a draw, and the same position now reports unavailable. |

### 44.9 Engine match arena

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | I want to compare two local engine builds under the same conditions. | Play paired games from one opening. Each build gets each color once. |
| 2 | Each build gets each color once | Rotate an opening suite. | Count starting positions. Each pairing gets equal coverage. |
| 2 | If one engine receives more thinking time | Show clock accounting per move. | Run two deterministic fixture engines with identical delays. |
| 3 | Each pairing gets equal coverage | Record an illegal move or timeout. | Trigger one fixture fault. The reason is included in the game result. |
| 4 | The reason is included in the game result | Resume an interrupted match. | Restart after a completed game. Completed pairings are not repeated. |
| 5 | Completed pairings are not repeated | Export the match archive. | Recompute scores from the games and inspect build identities. |
| 6 | The turn-five check passes | Can I replay both sides from one opening? | Schedule two games with colors swapped. Both start from identical opening moves. |
| 7 | Both start from identical opening moves | Now I’d like to stop one game by timeout. | Stop one game by timeout. Its recorded result names the flagging side. |
| 7 | If the turn-six result differs | Can we trace what happens when we schedule two games with colors swapped? I expected this result — both start from identical opening moves. | Capture the failing case, then repeat it once after the change. Confirm that both start from identical opening moves. |
| 8 | Its recorded result names the flagging side | Now help me total the pair. | Total the pair. Standings match the two individual results. |
| 9 | Standings match the two individual results | Can we keep the turn-three example working when we total the pair? Give me a repeatable check for both. | On the earlier fixture, repeat the turn-three check. Trigger one fixture fault. The reason is included in the game result. Then use the newer fixture to total the pair and confirm that standings match the two individual results. |
| 10 | Both the earlier workflow and the turn-eight case pass | Give me a match sheet reconciling the color-swapped games with the standings. | Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — both start from identical opening moves, its recorded result names the flagging side, and standings match the two individual results. |

### 44.10 Analysis annotations

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help me turn machine analysis into notes a student can follow. | Annotate a known tactical position. The explanation points to a legal line and its decisive event. |
| 2 | The explanation points to a legal line and its decisive event | Pin a human comment beside the analysis. | Reanalyze with a different depth. The human note remains intact. |
| 2 | If a note cites an impossible line | Replay each candidate from the tagged position. | Find the first illegal half-move. |
| 3 | The human note remains intact | Compare two plans at the same root. | Show both lines. Their evaluations use the same perspective. |
| 4 | Their evaluations use the same perspective | Flag only large evaluation swings. | Set a threshold. Quiet moves stay unmarked. |
| 5 | Quiet moves stay unmarked | Publish the annotated study. | Open it in another viewer and compare notes, branches and moves. |
| 6 | The turn-five check passes | Can I attach a comment to the position before a move? | Mark a pre-move position. The note belongs to that board state. |
| 7 | The note belongs to that board state | What happens if we add a different note after the move? | Add a different note after the move. The two comments stay distinct. |
| 7 | If the turn-six result differs | Can we trace what happens when we mark a pre-move position? I expected this result — the note belongs to that board state. | Keep the original input and rerun the smallest failing step after the repair. Confirm that the note belongs to that board state. |
| 8 | The two comments stay distinct | Can we round-trip the annotated line? | Round-trip the annotated line. Both notes reopen at their intended positions. |
| 9 | Both notes reopen at their intended positions | Let’s keep a regression for the turn-four change alongside this case. It should catch a change where we round-trip the annotated line and lose the expected result. | On the earlier fixture, repeat the turn-four check. Set a threshold. Quiet moves stay unmarked. Then use the newer fixture to round-trip the annotated line and confirm that both notes reopen at their intended positions. |
| 10 | Both the earlier workflow and the turn-eight case pass | Show me the two annotations on their respective pre-move and post-move positions. | Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — the note belongs to that board state, the two comments stay distinct, and both notes reopen at their intended positions. |

## 45. Pinball table construction kit

A designer builds desktop pinball tables and tunes shots through repeatable playbacks.

**Engineering depth.** Fast collision detection, moving flippers, gameplay events, and deterministic replay meet at millisecond boundaries.

**Milestones** — [First table](#451-first-table) · [Playfield editor](#452-playfield-editor) · [Flipper feel](#453-flipper-feel) · [Targets and multiball](#454-targets-and-multiball) · [Rules and sharing](#455-rules-and-sharing) · [Plunger and skill shot](#456-plunger-and-skill-shot) · [Nudging and tilt](#457-nudging-and-tilt) · [Mechanical toys and ramps](#458-mechanical-toys-and-ramps) · [Multiplayer and tournament rules](#459-multiplayer-and-tournament-rules) · [Tournament replay verification](#4510-tournament-replay-verification)

### 45.1 First table

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Let me build a table where the ball rolls, hits a bumper, and returns predictably. | Drop a ball onto a symmetric fixture. Compare mirrored trajectories and check collisions at low and high speed. |
| 2 | If the opening check passes | Show me where the first bumper contact occurs. | Drop the ball at a marked offset and compare the contact point with the visible edge. |
| 2 | If the mirrored drop veers to one side | Help me see the contact normal on each bumper hit. | Mirror the launch and compare first-contact position and outgoing velocity. |
| 3 | The two drops give comparable contacts | Let me change the table slope and try the same drop. | Compare time to a downstream gate with both slopes. |
| 4 | The slope changes travel time predictably | Help me hear one hit per real impact. | Separate a resting contact from three distinct bounces and count sound events. |
| 5 | One impact produces one hit event | Save this little test table. | Reopen, drop from the same point and compare the ball’s first three rebounds. |
| 6 | The turn-five check passes | Can I repeat a drop from a marked point? | Release the ball above a flat test lane. Its path can be replayed from the same state. |
| 7 | Its path can be replayed from the same state | What happens if we rotate the lane slightly? | Rotate the lane slightly. Lateral drift follows the slope. |
| 7 | If the turn-six result differs | Can we trace what happens when we release the ball above a flat test lane? I expected this result — its path can be replayed from the same state. | Keep the original input and rerun the smallest failing step after the repair. Confirm that its path can be replayed from the same state. |
| 8 | Lateral drift follows the slope | Can we restore the old angle? | Restore the old angle. The reference drop returns within simulation tolerance. |
| 9 | The reference drop returns within simulation tolerance | Let’s keep a regression for the turn-four change alongside this case. It should catch a change where we restore the old angle and lose the expected result. | On the earlier fixture, repeat the turn-four check. Separate a resting contact from three distinct bounces and count sound events. Then use the newer fixture to restore the old angle and confirm that the reference drop returns within simulation tolerance. |
| 10 | Both the earlier workflow and the turn-eight case pass | Give me the marked release point and both replayed ball paths. | Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — its path can be replayed from the same state, lateral drift follows the slope, and the reference drop returns within simulation tolerance. |

### 45.2 Playfield editor

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | I want to sketch a table, try a shot, and get straight back to shaping it. | Draw two rails and a bumper, enter play, and return to the same editor view. Move one rail, play-test its new boundary, and verify the editor camera and selection survive the round trip. |
| 2 | If the opening check passes | Move a rail without a hidden collision edge staying behind. | Roll a ball through the old position and into the new one. |
| 2 | If the drawing and collision rail disagree | Show the playable outline over the editor geometry. | Roll a slow ball along both the old and new positions of a moved rail. |
| 3 | The visible rail matches its collision surface | Let me mirror a lane around the centerline. | Compare rail endpoints and travel paths for symmetric launches. |
| 4 | Mirrored lanes give symmetric paths | Snap close endpoints while leaving an intentional gap open. | Test a joined corner and a ball-width passage. |
| 5 | Snapped joints and intentional gaps behave differently | Undo an edit after a test shot. | Compare geometry before the edit and after undo and replay the original drop. |
| 6 | The turn-five check passes | Can I move a bumper without its label drifting? | Group a bumper with its score label. Moving the group preserves their offset. |
| 7 | Moving the group preserves their offset | Help me duplicate the group. | Duplicate the group. The copy has a distinct bumper identity. |
| 7 | If the turn-six result differs | Can we trace what happens when we group a bumper with its score label? I expected this result — moving the group preserves their offset. | Record the discrepancy and retry the same steps after the fix. Confirm that moving the group preserves their offset. |
| 8 | The copy has a distinct bumper identity | Next I want to undo the duplication. | Undo the duplication. Only the original bumper scores. |
| 9 | Only the original bumper scores | Can we compare the turn-five example with what happens when we undo the duplication? I want to be able to repeat both on the next build. | On the earlier fixture, repeat the turn-five check. Compare geometry before the edit and after undo and replay the original drop. Then use the newer fixture to undo the duplication and confirm that only the original bumper scores. |
| 10 | Both the earlier workflow and the turn-eight case pass | Give me a table edit showing the bumper still owns its score trigger. | Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — moving the group preserves their offset, the copy has a distinct bumper identity, and only the original bumper scores. |

### 45.3 Flipper feel

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Let me tune a shot without launching the ball from scratch every time. | Replay identical launch and flipper timings. Compare apex, contact count and whether a fast shot tunnels through a thin wall. |
| 2 | If the opening check passes | Let me replay the same feed into the flipper. | Check the incoming position and velocity match before each attempt. |
| 2 | If identical flipper inputs produce different shots | Pin the input to the same physics tick on both replays. | Compare incoming velocity, flipper angle at contact and shot apex. |
| 3 | Identical feeds reach the same contact state | Give me a slow-motion view of the instant the bat catches the ball. | Inspect contact frames and outgoing angle at the normal physics tick rate. |
| 4 | Slow motion reveals the impact clearly | I’d like a gentle tap to feel different from holding the button. | Compare timed input traces, flipper motion and shot apex. |
| 5 | Tap and hold produce distinguishable shots | Keep the tuned shot reproducible at different display refresh rates. | Replay at two render rates and compare physics events at the same ticks. |
| 6 | The turn-five check passes | Let me test a live catch. | Drop a ball onto a held flipper. Contact occurs on its collision surface. |
| 7 | Contact occurs on its collision surface | Can we vary the release tick by one? | Vary the release tick by one. The rebound difference is observable. |
| 7 | If the turn-six result differs | Can we trace what happens when we drop a ball onto a held flipper? I expected this result — contact occurs on its collision surface. | Repeat the turn-six test from its starting state. Confirm that contact occurs on its collision surface. |
| 8 | The rebound difference is observable | I’d also like to repeat the earlier release tick. | Repeat the earlier release tick. Its contact and rebound repeat. |
| 9 | Its contact and rebound repeat | Can we keep a regression case for what happens when we repeat the earlier release tick? I’d like it exercised alongside the opening example. | On the earlier fixture, repeat the turn-one check. Replay identical launch and flipper timings. Compare apex, contact count and whether a fast shot tunnels through a thin wall. Then use the newer fixture to repeat the earlier release tick and confirm that its contact and rebound repeat. |
| 10 | Both the earlier workflow and the turn-eight case pass | Show me the contact ticks for the two flipper release timings. | Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — contact occurs on its collision surface, the rebound difference is observable, and its contact and rebound repeat. |

### 45.4 Targets and multiball

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | I want a bank of targets to earn a second ball and make the table feel like a game. | Hit three targets in order and count balls released. Complete the bank once and confirm exactly one additional ball appears. |
| 2 | If the opening check passes | Show which target in the sequence is still missing. | Hit the first two out of order and inspect the rule and lights. |
| 2 | If the target bank releases an extra ball | Show the switch events behind each release. | Hold the final switch down and count rule completions and live balls. |
| 3 | The partial target sequence is visible | Make a held switch count once. | Hold then release and reenter a target and compare events. |
| 4 | A held switch advances the rule only once | Drain one of two balls without ending the whole turn. | Inspect live-ball count, player state and retained score. |
| 5 | One drained ball leaves the other in play | Reset a new game cleanly. | Check ball count, targets, lamps and score after a multiball round. |
| 6 | The turn-five check passes | Can a drained multiball leave the table live? | Release two balls and drain one. Play continues with the survivor. |
| 7 | Play continues with the survivor | Now I’d like to hit a target with the surviving ball. | Hit a target with the surviving ball. Its score counts once. |
| 7 | If the turn-six result differs | Can we trace what happens when we release two balls and drain one? I expected this result — play continues with the survivor. | Capture the failing case, then repeat it once after the change. Confirm that play continues with the survivor. |
| 8 | Its score counts once | Now help me drain the final ball. | Drain the final ball. The ball-end event fires once. |
| 9 | The ball-end event fires once | Can we keep the turn-three example working when we drain the final ball? Give me a repeatable check for both. | On the earlier fixture, repeat the turn-three check. Hold then release and reenter a target and compare events. Then use the newer fixture to drain the final ball and confirm that the ball-end event fires once. |
| 10 | Both the earlier workflow and the turn-eight case pass | Give me an event log with both drains and the single ball-end event. | Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — play continues with the survivor, its score counts once, and the ball-end event fires once. |

### 45.5 Rules and sharing

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | I want someone else to play the same table and chase the same objectives. | Package a table with a three-target sequence and replay it elsewhere. Check scoring events, reset behavior and final ball state. |
| 2 | If the opening check passes | Bundle the table’s lights and sounds with its geometry. | Open the package from another directory and trigger each asset. |
| 2 | If the shared table scores differently | Tell me which rule or table revision the replay used. | Compare event order and score at the first differing target hit. |
| 3 | A relocated package finds its assets | Keep high scores scoped to a table revision. | Edit a rule and inspect how records from the earlier revision are labeled. |
| 4 | Scores are associated with the correct rules | Tell me when a replay belongs to a different layout. | Move a bumper and load the old replay against both revisions. |
| 5 | A mismatched table is identified on replay | Give someone a playable build and a reproducible challenge. | Replay a fixed launch in a clean profile and compare target events, score and final drain. |
| 6 | The turn-five check passes | Can two tables share art and keep separate rules? | Duplicate a table and change one target award. Each table uses its own score. |
| 7 | Each table uses its own score | What happens if we update a shared image asset? | Update a shared image asset. Rules stay unchanged. |
| 7 | If the turn-six result differs | Can we trace what happens when we duplicate a table and change one target award? I expected this result — each table uses its own score. | Keep the original input and rerun the smallest failing step after the repair. Confirm that each table uses its own score. |
| 8 | Rules stay unchanged | Can we reopen the distributed copy? | Reopen the distributed copy. Its award matches its own rule sheet. |
| 9 | Its award matches its own rule sheet | Let’s keep a regression for the turn-four change alongside this case. It should catch a change where we reopen the distributed copy and lose the expected result. | On the earlier fixture, repeat the turn-four check. Move a bumper and load the old replay against both revisions. Then use the newer fixture to reopen the distributed copy and confirm that its award matches its own rule sheet. |
| 10 | Both the earlier workflow and the turn-eight case pass | Give me a shareable table copy with its own target award. | Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — each table uses its own score, rules stay unchanged, and its award matches its own rule sheet. |

### 45.6 Plunger and skill shot

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Give the table an opening shot I can learn by feel. | Launch the same ball at three marked pullback distances. Measured launch speed follows the chosen pullback curve. |
| 2 | Measured launch speed follows the chosen pullback curve | Add a skill-shot lane. | Aim two repeatable launch strengths. Only the one reaching the marked lane earns the award. |
| 2 | If identical releases give different speeds | Record pullback at the physics tick that accepted release. | Replay the same release against a stationary ball. |
| 3 | Only the one reaching the marked lane earns the award | Let a weak plunge roll back. | Launch below the gate threshold. The ball returns to the shooter lane. |
| 4 | The ball returns to the shooter lane | Tune the playable window. | Move one guide rail. The range of scoring pullbacks changes measurably. |
| 5 | The range of scoring pullbacks changes measurably | Save the challenge with the table. | Replay low, middle and high reference launches after reopening. |
| 6 | The turn-five check passes | Let me compare two marked plunger pulls. | Release from two marked strengths. Travel distances differ on the same launch lane. |
| 7 | Travel distances differ on the same launch lane | Help me hold before releasing the same pull. | Hold before releasing the same pull. Launch follows the defined hold rule. |
| 7 | If the turn-six result differs | Can we trace what happens when we release from two marked strengths? I expected this result — travel distances differ on the same launch lane. | Record the discrepancy and retry the same steps after the fix. Confirm that travel distances differ on the same launch lane. |
| 8 | Launch follows the defined hold rule | Next I want to retry the weaker pull. | Retry the weaker pull. Its ball reaches the same reference area. |
| 9 | Its ball reaches the same reference area | Can we compare the turn-five example with what happens when we retry the weaker pull? I want to be able to repeat both on the next build. | On the earlier fixture, repeat the turn-five check. Replay low, middle and high reference launches after reopening. Then use the newer fixture to retry the weaker pull and confirm that its ball reaches the same reference area. |
| 10 | Both the earlier workflow and the turn-eight case pass | Mark the plunger pull and the ball’s farthest point on the launch lane. | Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — travel distances differ on the same launch lane, launch follows the defined hold rule, and its ball reaches the same reference area. |

### 45.7 Nudging and tilt

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Let a player save a ball with a nudge, but make repeated hard nudges matter. | Apply one recorded nudge to a resting ball. Its motion follows the selected direction. |
| 2 | Its motion follows the selected direction | Accumulate tilt warnings. | Send a known series of nudges. Warnings occur at the chosen thresholds. |
| 2 | If the nudge changes with rendering rate | Apply the impulse at a fixed simulation tick. | Replay at two display rates and compare velocity immediately after impact. |
| 3 | Warnings occur at the chosen thresholds | Let the tilt meter settle. | Pause nudging for a fixed interval. The meter decays predictably. |
| 4 | The meter decays predictably | Disable scoring for a tilted ball. | Hit a target after tilt. The event registers without adding points. |
| 5 | The event registers without adding points | Reset correctly between balls. | Drain the tilted ball and verify the next player’s allowed controls and score. |
| 6 | The turn-five check passes | Can a warning expire before the next nudge? | Issue a nudge below the tilt threshold. Play continues. |
| 7 | Play continues | Can we apply another after the configured decay interval? | Apply another after the configured decay interval. The meter reflects decay. |
| 7 | If the turn-six result differs | Can we trace what happens when we issue a nudge below the tilt threshold? I expected this result — play continues. | Repeat the turn-six test from its starting state. Confirm that play continues. |
| 8 | The meter reflects decay | I’d also like to cross the tilt threshold during a ball. | Cross the tilt threshold during a ball. Scoring follows the tilted rule. |
| 9 | Scoring follows the tilted rule | Can we keep a regression case for what happens when we cross the tilt threshold during a ball? I’d like it exercised alongside the opening example. | On the earlier fixture, repeat the turn-one check. Apply one recorded nudge to a resting ball. Its motion follows the selected direction. Then use the newer fixture to cross the tilt threshold during a ball and confirm that scoring follows the tilted rule. |
| 10 | Both the earlier workflow and the turn-eight case pass | Show warnings, decay and the eventual tilt on the same timeline. | Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — play continues, the meter reflects decay, and scoring follows the tilted rule. |

### 45.8 Mechanical toys and ramps

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help me build an elevated ramp that feeds a moving toy. | Shoot a controlled feed up a ramp. The ball enters and exits at the marked positions. |
| 2 | The ball enters and exits at the marked positions | Add a diverter gate. | Toggle at a known tick. Each position routes the ball to its intended lane. |
| 2 | If the ball hits a rail below the ramp | Show collision layers by height. | Compare a ground-level shot with the elevated return. |
| 3 | Each position routes the ball to its intended lane | Drive a rotating target. | Compare two phases. Contact uses the toy’s current pose. |
| 4 | Contact uses the toy’s current pose | Recover a ball trapped on the toy. | Run the search sequence. The ball returns without being duplicated. |
| 5 | The ball returns without being duplicated | Package the mechanism as a reusable assembly. | Place it on another table and replay its reference shot. |
| 6 | The turn-five check passes | Can a ramp carry a ball over a lower lane? | Roll one ball above another at the crossing. Their distinct heights prevent a false collision. |
| 7 | Their distinct heights prevent a false collision | Now I’d like to send two balls down the same ramp. | Send two balls down the same ramp. Same-surface contacts still occur. |
| 7 | If the turn-six result differs | Can we trace what happens when we roll one ball above another at the crossing? I expected this result — their distinct heights prevent a false collision. | Capture the failing case, then repeat it once after the change. Confirm that their distinct heights prevent a false collision. |
| 8 | Same-surface contacts still occur | Now help me block the ramp exit. | Block the ramp exit. The blocked ball remains on its intended surface. |
| 9 | The blocked ball remains on its intended surface | Can we keep the turn-three example working when we block the ramp exit? Give me a repeatable check for both. | On the earlier fixture, repeat the turn-three check. Compare two phases. Contact uses the toy’s current pose. Then use the newer fixture to block the ramp exit and confirm that the blocked ball remains on its intended surface. |
| 10 | Both the earlier workflow and the turn-eight case pass | Give me a side view proving the two balls crossed at different heights. | Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — their distinct heights prevent a false collision, same-surface contacts still occur, and the blocked ball remains on its intended surface. |

### 45.9 Multiplayer and tournament rules

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Let friends share the table and keep a fair record of their game. | Two players finish their first balls. Turns, scores and remaining balls match the selected rules. |
| 2 | Turns, scores and remaining balls match the selected rules | Award an extra ball mid-turn. | Trigger the award once. The correct player gets the extra ball. |
| 2 | If one player inherits another’s bonus | Trace bonus ownership through the drain. | Give each player different lit targets and inspect the switch. |
| 3 | The correct player gets the extra ball | Support a tournament setup. | Enable fixed settings. Random or configurable awards follow the declared rules. |
| 4 | Random or configurable awards follow the declared rules | Handle a last-ball tie. | Run a tied fixture. The selected tie policy is explicit. |
| 5 | The selected tie policy is explicit | Reopen an interrupted multiplayer game. | Verify active player, bonus state, remaining balls and score. |
| 6 | The turn-five check passes | Can an extra ball belong to the right player? | Award player two an extra ball. Only that player’s counter increments. |
| 7 | Only that player’s counter increments | What happens if we finish the extra ball? | Finish the extra ball. Turn order follows the selected rules. |
| 7 | If the turn-six result differs | Can we trace what happens when we award player two an extra ball? I expected this result — only that player’s counter increments. | Keep the original input and rerun the smallest failing step after the repair. Confirm that only that player’s counter increments. |
| 8 | Turn order follows the selected rules | Can we start a fresh match? | Start a fresh match. Extra-ball counters return to their initial state. |
| 9 | Extra-ball counters return to their initial state | Let’s keep a regression for the turn-four change alongside this case. It should catch a change where we start a fresh match and lose the expected result. | On the earlier fixture, repeat the turn-four check. Run a tied fixture. The selected tie policy is explicit. Then use the newer fixture to start a fresh match and confirm that extra-ball counters return to their initial state. |
| 10 | Both the earlier workflow and the turn-eight case pass | Prepare a two-player score sheet showing who received the extra ball. | Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — only that player’s counter increments, turn order follows the selected rules, and extra-ball counters return to their initial state. |

### 45.10 Tournament replay verification

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help a tournament director verify a submitted score on the released table. | Replay a known challenge recording. Scores and target events agree at every checkpoint. |
| 2 | Scores and target events agree at every checkpoint | Identify incompatible builds before replay. | Change the physics revision. Compatibility is reported before judging the score. |
| 2 | If the first score mismatch is hard to explain | Align the input tick, contact and rule event. | Compare the disputed shot against its reference checkpoint. |
| 3 | Compatibility is reported before judging the score | Locate a changed input. | Modify one flipper press. The first divergent event is identified. |
| 4 | The first divergent event is identified | Inspect the disputed sequence slowly. | Replay at half display speed. Simulation checkpoints stay identical. |
| 5 | Simulation checkpoints stay identical | Issue an auditable result. | Match table revision, rules, input recording and final score to the verification record. |
| 6 | The turn-five check passes | Can I check a replay after changing display settings? | Replay a fixed table run. The scoring event sequence matches its reference. |
| 7 | The scoring event sequence matches its reference | Help me change camera zoom only. | Change camera zoom only. Simulation events remain the same. |
| 7 | If the turn-six result differs | Can we trace what happens when we replay a fixed table run? I expected this result — the scoring event sequence matches its reference. | Record the discrepancy and retry the same steps after the fix. Confirm that the scoring event sequence matches its reference. |
| 8 | Simulation events remain the same | Next I want to alter one input tick. | Alter one input tick. The first changed event or state is identifiable. |
| 9 | The first changed event or state is identifiable | Can we compare the turn-five example with what happens when we alter one input tick? I want to be able to repeat both on the next build. | On the earlier fixture, repeat the turn-five check. Match table revision, rules, input recording and final score to the verification record. Then use the newer fixture to alter one input tick and confirm that the first changed event or state is identifiable. |
| 10 | Both the earlier workflow and the turn-eight case pass | Give me a replay comparison marking the first event changed by the input edit. | Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — the scoring event sequence matches its reference, simulation events remain the same, and the first changed event or state is identifiable. |

## 46. Streamed voxel world engine

A player explores and edits a world larger than memory while changes survive unloading.

**Engineering depth.** Generation, meshing, lighting, collision, streaming, and persistence can disagree around chunk boundaries.

**Milestones** — [First landscape](#461-first-landscape) · [Tools and building](#462-tools-and-building) · [Streaming and light](#463-streaming-and-light) · [Fluids and block updates](#464-fluids-and-block-updates) · [Persistent edits](#465-persistent-edits) · [Biome generation](#466-biome-generation) · [Navigation and pathfinding](#467-navigation-and-pathfinding) · [Crafting and inventories](#468-crafting-and-inventories) · [Distance rendering](#469-distance-rendering) · [Shared-world editing](#4610-shared-world-editing)

### 46.1 First landscape

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Give me a world I can walk through and carve a tunnel into. | Carve across a chunk edge. Inspect both chunk meshes, collision inside the tunnel, and the view from each side. |
| 2 | If the opening check passes | Break and replace a block at a chunk corner. | Inspect all adjoining meshes and collision faces. |
| 2 | If a tunnel wall remains at the seam | Refresh the neighbor mesh as well as the edited chunk. | Cross the edited boundary both ways and compare visible and collision faces. |
| 3 | Editing a seam updates both sides | Keep the player above solid ground after an edit. | Remove support while stationary and inspect the next physics tick. |
| 4 | Removing support updates player collision | Make world coordinates visible when I cross zero. | Compare adjacent block IDs across positive and negative chunk indices. |
| 5 | Chunk positions remain clear across zero | Revisit a distant copy of the same terrain seed. | Compare untouched block samples with a fresh world. |
| 6 | The turn-five check passes | Can a seeded landscape cross negative coordinates? | Inspect neighboring chunks around zero. Their shared border aligns. |
| 7 | Their shared border aligns | Help me return after visiting distant chunks. | Return after visiting distant chunks. The original terrain recurs. |
| 7 | If the turn-six result differs | Can we trace what happens when we inspect neighboring chunks around zero? I expected this result — their shared border aligns. | Record the discrepancy and retry the same steps after the fix. Confirm that their shared border aligns. |
| 8 | The original terrain recurs | Next I want to change the seed. | Change the seed. The world changes reproducibly at the marked coordinate. |
| 9 | The world changes reproducibly at the marked coordinate | Can we compare the turn-five example with what happens when we change the seed? I want to be able to repeat both on the next build. | On the earlier fixture, repeat the turn-five check. Compare untouched block samples with a fresh world. Then use the newer fixture to change the seed and confirm that the world changes reproducibly at the marked coordinate. |
| 10 | Both the earlier workflow and the turn-eight case pass | Save the seed and coordinates of the two matching border chunks. | Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — their shared border aligns, the original terrain recurs, and the world changes reproducibly at the marked coordinate. |

### 46.2 Tools and building

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | I want to shape a small shelter without changing the wrong side of a wall. | Aim at each face of a marked block and place an adjacent block. Check that placement changes only the cell adjacent to the selected face. |
| 2 | If the opening check passes | Make a reach limit predictable. | Attempt placements just inside and outside the configured range. |
| 2 | If a block lands behind the wall | Show the selected face normal and intended adjacent cell. | Place against each marked face and compare actual coordinates. |
| 3 | Reach matches the target distance | Fill a rectangular patch across chunks. | Compare expected volume and edited block count. |
| 4 | Filling across a seam edits the expected cells | Preview a large edit before I commit it. | Cancel and compare the affected chunks with their original hashes. |
| 5 | A cancelled preview leaves the world intact | Undo the shelter change while keeping an earlier tunnel. | Inspect both locations and their collision surfaces. |
| 6 | The turn-five check passes | Can I undo a brush crossing a chunk edge? | Paint one stroke across two chunks. Both sides change. |
| 7 | Both sides change | Can we undo once? | Undo once. Both sides restore their prior blocks. |
| 7 | If the turn-six result differs | Can we trace what happens when we paint one stroke across two chunks? I expected this result — both sides change. | Repeat the turn-six test from its starting state. Confirm that both sides change. |
| 8 | Both sides restore their prior blocks | I’d also like to redo after leaving the area. | Redo after leaving the area. The stroke returns at its original coordinates. |
| 9 | The stroke returns at its original coordinates | Can we keep a regression case for what happens when we redo after leaving the area? I’d like it exercised alongside the opening example. | On the earlier fixture, repeat the turn-one check. Aim at each face of a marked block and place an adjacent block. Check that placement changes only the cell adjacent to the selected face. Then use the newer fixture to redo after leaving the area and confirm that the stroke returns at its original coordinates. |
| 10 | Both the earlier workflow and the turn-eight case pass | Give me a two-chunk edit I can undo and redo as one stroke. | Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — both sides change, both sides restore their prior blocks, and the stroke returns at its original coordinates. |

### 46.3 Streaming and light

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Let me travel fast and come back without holes in the world or light leaking underground. | Cross the same boundary at two speeds and approach it from the opposite direction. Compare terrain, light and collisions after loading settles. |
| 2 | If the opening check passes | Show which chunks are still loading. | Move rapidly and compare the queue with actual visible holes. |
| 2 | If daylight persists after resealing a cave | Trace the light update across the chunk boundary. | Compare settled values before opening, while open and after resealing. |
| 3 | Near and far requests are distinguishable | Update light on both sides of a new opening. | Open and reseal a cross-chunk cave and inspect interior values. |
| 4 | Cross-chunk lighting settles correctly | Keep distant terrain from blocking nearby requests. | Teleport and observe near-chunk readiness. |
| 5 | Teleporting prioritizes the nearby terrain | Travel the same route twice. | Compare terrain and final light values after work settles. |
| 6 | The turn-five check passes | Can light update after a distant chunk reloads? | Place a light beside a chunk boundary. Both sides show propagated light. |
| 7 | Both sides show propagated light | Now I’d like to unload the neighboring chunk and remove the light. | Unload the neighboring chunk and remove the light. The source side darkens. |
| 7 | If the turn-six result differs | Can we trace what happens when we place a light beside a chunk boundary? I expected this result — both sides show propagated light. | Capture the failing case, then repeat it once after the change. Confirm that both sides show propagated light. |
| 8 | The source side darkens | Now help me reload the neighbor. | Reload the neighbor. Obsolete light disappears there too. |
| 9 | Obsolete light disappears there too | Can we keep the turn-three example working when we reload the neighbor? Give me a repeatable check for both. | On the earlier fixture, repeat the turn-three check. Open and reseal a cross-chunk cave and inspect interior values. Then use the newer fixture to reload the neighbor and confirm that obsolete light disappears there too. |
| 10 | Both the earlier workflow and the turn-eight case pass | Show the boundary lighting before removal and after the neighbor reloads. | Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — both sides show propagated light, the source side darkens, and obsolete light disappears there too. |

### 46.4 Fluids and block updates

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Make a small stream respond when I dig a channel. | Open a barrier between a contained pool and a lower chamber. Compare levels on both sides before opening the barrier and after the simulated flow settles. |
| 2 | If the opening check passes | Show where the next fluid update will go. | Step across a slope and inspect the propagation order. |
| 2 | If a stream stops at a chunk edge | Carry the pending fluid update into the neighboring chunk. | Compare a seam-spanning channel with an identical interior channel. |
| 3 | Fluid advances in the expected order | Keep fluid from crossing a sealed diagonal corner. | Inspect both cells after settling. |
| 4 | Sealed corners contain it | Continue updates across a chunk boundary. | Compare a seam-spanning channel with the same shape inside one chunk. |
| 5 | Cross-chunk flow matches the interior case | Pause and resume a flowing world. | Compare settled levels and pending updates with an uninterrupted run. |
| 6 | The turn-five check passes | Can a fluid settle in a closed basin? | Pour a finite fixture volume into a stepped basin. Stored fluid is accounted for. |
| 7 | Stored fluid is accounted for | What happens if we open a side outlet? | Open a side outlet. Fluid reaches the lower channel. |
| 7 | If the turn-six result differs | Can we trace what happens when we pour a finite fixture volume into a stepped basin? I expected this result — stored fluid is accounted for. | Keep the original input and rerun the smallest failing step after the repair. Confirm that stored fluid is accounted for. |
| 8 | Fluid reaches the lower channel | Can we close it and advance fixed ticks? | Close it and advance fixed ticks. The remaining distribution follows the stated flow model. |
| 9 | The remaining distribution follows the stated flow model | Let’s keep a regression for the turn-four change alongside this case. It should catch a change where we close it and advance fixed ticks and lose the expected result. | On the earlier fixture, repeat the turn-four check. Compare a seam-spanning channel with the same shape inside one chunk. Then use the newer fixture to close it and advance fixed ticks and confirm that the remaining distribution follows the stated flow model. |
| 10 | Both the earlier workflow and the turn-eight case pass | Give me a basin balance for the open and closed outlet states. | Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — stored fluid is accounted for, fluid reaches the lower channel, and the remaining distribution follows the stated flow model. |

### 46.5 Persistent edits

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | I want today’s excavation to survive a long trip and a restart. | Unload edited chunks, restart and revisit with the same seed. Verify saved edits, untouched terrain, and recovery from an interrupted save. |
| 2 | If the opening check passes | Store just the edits needed to reconstruct my world. | Compare a newly generated chunk and an edited neighbor after reload. |
| 2 | If an excavation resets after unloading | Show which edited chunks were actually written. | Reload from the same seed and compare changed and untouched sample blocks. |
| 3 | Generated and edited blocks reload correctly | Handle an older world-generator version explicitly. | Open a saved fixture with a changed generation rule and inspect its policy. |
| 4 | Generator version changes are handled explicitly | Protect the last complete state when saving is interrupted. | Stop a disposable save and verify coherent chunk contents. |
| 5 | An interrupted save remains recoverable | Revisit the shelter and stream after a restart. | Compare edited blocks, collision, lighting and pending fluid state. |
| 6 | The turn-five check passes | Can an edited block survive a generator change? | Mark one manual edit before changing generator settings. Its override remains identifiable. |
| 7 | Its override remains identifiable | Help me reload an untouched neighboring chunk. | Reload an untouched neighboring chunk. It follows the active generation policy. |
| 7 | If the turn-six result differs | Can we trace what happens when we mark one manual edit before changing generator settings? I expected this result — its override remains identifiable. | Record the discrepancy and retry the same steps after the fix. Confirm that its override remains identifiable. |
| 8 | It follows the active generation policy | Next I want to restore the old generator. | Restore the old generator. The manual block still represents the edit. |
| 9 | The manual block still represents the edit | Can we compare the turn-five example with what happens when we restore the old generator? I want to be able to repeat both on the next build. | On the earlier fixture, repeat the turn-five check. Compare edited blocks, collision, lighting and pending fluid state. Then use the newer fixture to restore the old generator and confirm that the manual block still represents the edit. |
| 10 | Both the earlier workflow and the turn-eight case pass | Show me which reloaded blocks came from generation and which from edits. | Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — its override remains identifiable, it follows the active generation policy, and the manual block still represents the edit. |

### 46.6 Biome generation

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Give neighboring regions distinct identities while keeping a coherent landscape. | Generate adjacent moisture and temperature zones. Biome assignments follow their configured ranges. |
| 2 | Biome assignments follow their configured ranges | Blend terrain at a boundary. | Inspect a cross-section. Heights transition without an artificial seam. |
| 2 | If biomes split at chunk edges | Sample global coordinates along both sides. | Compare neighboring values in independently generated chunks. |
| 3 | Heights transition without an artificial seam | Add rare landmarks deterministically. | Regenerate in reverse chunk order. Landmark locations match. |
| 4 | Landmark locations match | Change the generator version. | Open an older world. Version handling is explicit. |
| 5 | Version handling is explicit | Export a seed atlas. | Compare sampled biomes and landmarks with in-world coordinates. |
| 6 | The turn-five check passes | Can neighboring biomes share a riverbank? | Inspect a fixed boundary transect. Terrain transitions continuously under the selected rule. |
| 7 | Terrain transitions continuously under the selected rule | Can we widen the transition band? | Widen the transition band. More samples receive blended attributes. |
| 7 | If the turn-six result differs | Can we trace what happens when we inspect a fixed boundary transect? I expected this result — terrain transitions continuously under the selected rule. | Repeat the turn-six test from its starting state. Confirm that terrain transitions continuously under the selected rule. |
| 8 | More samples receive blended attributes | I’d also like to shrink it back. | Shrink it back. The original boundary samples return. |
| 9 | The original boundary samples return | Can we keep a regression case for what happens when we shrink it back? I’d like it exercised alongside the opening example. | On the earlier fixture, repeat the turn-one check. Generate adjacent moisture and temperature zones. Biome assignments follow their configured ranges. Then use the newer fixture to shrink it back and confirm that the original boundary samples return. |
| 10 | Both the earlier workflow and the turn-eight case pass | Give me a repeatable terrain transect across the biome blend. | Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — terrain transitions continuously under the selected rule, more samples receive blended attributes, and the original boundary samples return. |

### 46.7 Navigation and pathfinding

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help a creature find its way through a changing voxel landscape. | Place a walker in a small maze. Its route reaches the exit through traversable cells. |
| 2 | Its route reaches the exit through traversable cells | Climb steps within a chosen limit. | Raise one step. The route changes at the limit. |
| 2 | If the walker clips a low ceiling | Show clearance considered during the search. | Compare corridors one and two blocks tall. |
| 3 | The route changes at the limit | React to a blocked tunnel. | Place a block ahead. The path is repaired or reported unreachable. |
| 4 | The path is repaired or reported unreachable | Cross a streaming boundary. | Load a neighboring chunk. Navigation connects matching portals. |
| 5 | Navigation connects matching portals | Replay a recorded walk. | Compare chosen path, movement constraints and final position. |
| 6 | The turn-five check passes | Can a route adapt after a bridge is removed? | Find a path across a one-block bridge. The route uses traversable blocks. |
| 7 | The route uses traversable blocks | Now I’d like to remove one bridge block. | Remove one bridge block. A new route avoids the gap or reports no path. |
| 7 | If the turn-six result differs | Can we trace what happens when we find a path across a one-block bridge? I expected this result — the route uses traversable blocks. | Capture the failing case, then repeat it once after the change. Confirm that the route uses traversable blocks. |
| 8 | A new route avoids the gap or reports no path | Now help me rebuild the bridge. | Rebuild the bridge. The direct route becomes available. |
| 9 | The direct route becomes available | Can we keep the turn-three example working when we rebuild the bridge? Give me a repeatable check for both. | On the earlier fixture, repeat the turn-three check. Place a block ahead. The path is repaired or reported unreachable. Then use the newer fixture to rebuild the bridge and confirm that the direct route becomes available. |
| 10 | Both the earlier workflow and the turn-eight case pass | Save a route comparison with the bridge intact, removed and rebuilt. | Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — the route uses traversable blocks, a new route avoids the gap or reports no path, and the direct route becomes available. |

### 46.8 Crafting and inventories

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Give gathered materials a consistent path from the world to a crafted object. | Mine a marked block and craft a recipe. Item quantities balance across world and inventory. |
| 2 | Item quantities balance across world and inventory | Handle a full inventory. | Pick up an item. Leftovers remain accounted for. |
| 2 | If a move creates a second stack | Trace the source and destination transaction. | Move a partial stack into an almost-full slot. |
| 3 | Leftovers remain accounted for | Combine alternative ingredients. | Try two valid recipes. Exactly the selected items are consumed. |
| 4 | Exactly the selected items are consumed | Craft a batch near a resource limit. | Inspect actual output. No negative stacks occur. |
| 5 | No negative stacks occur | Save during an inventory operation. | Reopen and reconcile all items against the last completed transaction. |
| 6 | The turn-five check passes | Can a full inventory cancel a craft safely? | Fill all slots before crafting. The preview identifies output capacity. |
| 7 | The preview identifies output capacity | What happens if we free a suitable slot? | Free a suitable slot. One craft consumes the recipe quantities. |
| 7 | If the turn-six result differs | Can we trace what happens when we fill all slots before crafting? I expected this result — the preview identifies output capacity. | Keep the original input and rerun the smallest failing step after the repair. Confirm that the preview identifies output capacity. |
| 8 | One craft consumes the recipe quantities | Can we undo or reverse in a test copy? | Undo or reverse in a test copy. Ingredient and output counts reconcile. |
| 9 | Ingredient and output counts reconcile | Let’s keep a regression for the turn-four change alongside this case. It should catch a change where we undo or reverse in a test copy and lose the expected result. | On the earlier fixture, repeat the turn-four check. Inspect actual output. No negative stacks occur. Then use the newer fixture to undo or reverse in a test copy and confirm that ingredient and output counts reconcile. |
| 10 | Both the earlier workflow and the turn-eight case pass | Give me inventory counts before and after the once-blocked craft. | Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — the preview identifies output capacity, one craft consumes the recipe quantities, and ingredient and output counts reconcile. |

### 46.9 Distance rendering

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help me see distant terrain without loading its full detail. | View a marked ridge through two detail levels. The ridge stays aligned as detail changes. |
| 2 | The ridge stays aligned as detail changes | Blend detail transitions. | Cross a threshold slowly. Abrupt changes can be measured or reduced. |
| 2 | If cracks appear between levels | Show neighboring mesh edge resolutions. | Move the camera along one coarse-to-fine seam. |
| 3 | Abrupt changes can be measured or reduced | Prioritize the direction of travel. | Turn rapidly. Nearby visible chunks become ready first. |
| 4 | Nearby visible chunks become ready first | Respect a geometry budget. | Increase viewing distance. Measured mesh use stays bounded. |
| 5 | Measured mesh use stays bounded | Revisit altered distant terrain. | Confirm the far representation reflects an edited near chunk. |
| 6 | The turn-five check passes | Can far terrain agree with nearby silhouettes? | Mark a ridge visible at two detail levels. Its major outline aligns. |
| 7 | Its major outline aligns | Help me cross the detail transition slowly. | Cross the detail transition slowly. No persistent hole opens between meshes. |
| 7 | If the turn-six result differs | Can we trace what happens when we mark a ridge visible at two detail levels? I expected this result — its major outline aligns. | Record the discrepancy and retry the same steps after the fix. Confirm that its major outline aligns. |
| 8 | No persistent hole opens between meshes | Next I want to return from the opposite direction. | Return from the opposite direction. The same ridge remains visible. |
| 9 | The same ridge remains visible | Can we compare the turn-five example with what happens when we return from the opposite direction? I want to be able to repeat both on the next build. | On the earlier fixture, repeat the turn-five check. Confirm the far representation reflects an edited near chunk. Then use the newer fixture to return from the opposite direction and confirm that the same ridge remains visible. |
| 10 | Both the earlier workflow and the turn-eight case pass | Show me the ridge silhouette on both sides of the detail transition. | Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — its major outline aligns, no persistent hole opens between meshes, and the same ridge remains visible. |

### 46.10 Shared-world editing

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Let two local clients build in one world and agree on what exists. | Edit different cells from two clients. Both see the same final blocks. |
| 2 | Both see the same final blocks | Handle a late edit. | Delay one client message. The conflict policy chooses a coherent result. |
| 2 | If simultaneous edits duplicate a drop | Trace accepted edit IDs. | Submit two edits to one block and reconcile item and world state. |
| 3 | The conflict policy chooses a coherent result | Reconnect after missing chunk updates. | Compare hashes. The returning client catches up. |
| 4 | The returning client catches up | Undo an edit with another player nearby. | Inspect surrounding edits. Unrelated work is retained. |
| 5 | Unrelated work is retained | Replay a shared build session. | Compare world snapshots and item counts across both clients. |
| 6 | The turn-five check passes | Can two builders edit adjoining chunks? | Place blocks on opposite sides of a shared border. Both edits appear for both peers. |
| 7 | Both edits appear for both peers | Can we edit the same block concurrently? | Edit the same block concurrently. The chosen resolution is observable. |
| 7 | If the turn-six result differs | Can we trace what happens when we place blocks on opposite sides of a shared border? I expected this result — both edits appear for both peers. | Repeat the turn-six test from its starting state. Confirm that both edits appear for both peers. |
| 8 | The chosen resolution is observable | I’d also like to reconnect the delayed peer. | Reconnect the delayed peer. Both clients converge on the same block state. |
| 9 | Both clients converge on the same block state | Can we keep a regression case for what happens when we reconnect the delayed peer? I’d like it exercised alongside the opening example. | On the earlier fixture, repeat the turn-one check. Edit different cells from two clients. Both see the same final blocks. Then use the newer fixture to reconnect the delayed peer and confirm that both clients converge on the same block state. |
| 10 | Both the earlier workflow and the turn-eight case pass | Give me both clients’ final chunk views after the contested edit. | Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — both edits appear for both peers, the chosen resolution is observable, and both clients converge on the same block state. |

## 47. Watershed landscape simulator

A world builder sculpts terrain and explores where rainfall pools, spills, and cuts channels.

**Engineering depth.** Flow routing, numerical stability, erosion, boundary conditions, and conservation interact over many simulation steps.

**Milestones** — [Route a rainfall](#471-route-a-rainfall) · [Storm inputs and soils](#472-storm-inputs-and-soils) · [Basins and erosion](#473-basins-and-erosion) · [Gauges and catchments](#474-gauges-and-catchments) · [Compare landscapes](#475-compare-landscapes) · [Snow storage and melt](#476-snow-storage-and-melt) · [Groundwater and baseflow](#477-groundwater-and-baseflow) · [River cross-sections](#478-river-cross-sections) · [Calibration and holdout](#479-calibration-and-holdout) · [Ensemble uncertainty](#4710-ensemble-uncertainty)

### 47.1 Route a rainfall

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Show me where a storm goes on a terrain I can edit. | Rain on an impermeable tilted plane. Check downhill flow and compare input volume with stored water plus outlet discharge. |
| 2 | If the opening check passes | Show me which edge drains each cell. | Use a uniform tilted plane and inspect flow direction. |
| 2 | If water disappears off the slope | Account for storage and discharge on each boundary. | Compare cumulative rainfall with stored and discharged volume on a closed/open edge pair. |
| 3 | Water flows downhill on the reference plane | Let me change one boundary from sealed to open. | Compare water retained and discharged. |
| 4 | The outlet follows its boundary condition | Track water that remains after the rain stops. | Reconcile input, storage and outflow. |
| 5 | The water budget closes after rainfall ends | Repeat a storm on the same initial terrain. | Compare the final depth map and outlet volume. |
| 6 | The turn-five check passes | Can I balance rainfall on a tiny basin? | Rain uniformly on four equal cells. Input volume equals depth times total area. |
| 7 | Input volume equals depth times total area | Can we seal the outlet? | Seal the outlet. Water remains in modeled storage or declared losses. |
| 7 | If the turn-six result differs | Can we trace what happens when we rain uniformly on four equal cells? I expected this result — input volume equals depth times total area. | Repeat the turn-six test from its starting state. Confirm that input volume equals depth times total area. |
| 8 | Water remains in modeled storage or declared losses | I’d also like to reopen the outlet. | Reopen the outlet. Discharged volume is accounted for in the balance. |
| 9 | Discharged volume is accounted for in the balance | Can we keep a regression case for what happens when we reopen the outlet? I’d like it exercised alongside the opening example. | On the earlier fixture, repeat the turn-one check. Rain on an impermeable tilted plane. Check downhill flow and compare input volume with stored water plus outlet discharge. Then use the newer fixture to reopen the outlet and confirm that discharged volume is accounted for in the balance. |
| 10 | Both the earlier workflow and the turn-eight case pass | Give me a water budget for the four-cell basin. | Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — input volume equals depth times total area, water remains in modeled storage or declared losses, and discharged volume is accounted for in the balance. |

### 47.2 Storm inputs and soils

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | I want a short cloudburst and a long drizzle to produce meaningfully different runs. | Compare two equal-volume rain schedules on a small basin. Check integrated rain volume agrees before comparing the runoff curves. |
| 2 | If the opening check passes | Paint rain onto just one patch. | Integrate input volume over the marked area. |
| 2 | If two equal-volume storms yield unexplained totals | Show how forcing was integrated over area and time. | Sum applied rainfall before comparing runoff and absorption. |
| 3 | Applied water matches the selected area | Give one soil a bounded infiltration rate. | Compare expected absorbed volume during a uniform shower. |
| 4 | Soil absorbs the intended amount | Show when saturated ground starts shedding water. | Fill the storage then inspect runoff onset. |
| 5 | Saturation produces measurable runoff | Replay a saved storm without repainting it. | Compare the time series and integrated input. |
| 6 | The turn-five check passes | Can a dry interval separate two storms? | Apply two pulses separated by zero rain. Rainfall totals equal the two pulse depths. |
| 7 | Rainfall totals equal the two pulse depths | Now I’d like to lengthen only the dry interval. | Lengthen only the dry interval. Input rainfall total stays fixed. |
| 7 | If the turn-six result differs | Can we trace what happens when we apply two pulses separated by zero rain? I expected this result — rainfall totals equal the two pulse depths. | Capture the failing case, then repeat it once after the change. Confirm that rainfall totals equal the two pulse depths. |
| 8 | Input rainfall total stays fixed | Now help me increase soil storage. | Increase soil storage. Runoff responds while the water balance closes. |
| 9 | Runoff responds while the water balance closes | Can we keep the turn-three example working when we increase soil storage? Give me a repeatable check for both. | On the earlier fixture, repeat the turn-three check. Compare expected absorbed volume during a uniform shower. Then use the newer fixture to increase soil storage and confirm that runoff responds while the water balance closes. |
| 10 | Both the earlier workflow and the turn-eight case pass | Put both storm pulses and the intervening soil storage on one chart. | Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — rainfall totals equal the two pulse depths, input rainfall total stays fixed, and runoff responds while the water balance closes. |

### 47.3 Basins and erosion

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Let a pond fill and spill over its lowest rim, then show what changes downstream. | Use a bowl with a known notch and turn off erosion first. Verify the spill threshold, then enable erosion and track transported sediment. |
| 2 | If the opening check passes | Show the first spill at the notch. | Locate initial outlet flow relative to rim height. |
| 2 | If a pond spills below the notch | Trace the first connected path to the outlet. | Start below the known rim and inspect the first overflowing cell and water elevation. |
| 3 | Spilling starts at the notch | Keep a sediment budget alongside the water budget. | Compare eroded material, deposits and exported sediment. |
| 4 | Sediment is accounted for | Let me lock a patch of bedrock. | Erode around it and measure change inside and outside. |
| 5 | Protected bedrock resists erosion | Halve the time step and replay the basin. | Compare spill onset and total transported sediment. |
| 6 | The turn-five check passes | Can I isolate an eroding slope. | Apply the same storm to bare and protected slopes. Sediment yields are distinguishable. |
| 7 | Sediment yields are distinguishable | What happens if we reduce slope on the bare case? | Reduce slope on the bare case. The modeled erosion response is traceable. |
| 7 | If the turn-six result differs | Can we trace what happens when we apply the same storm to bare and protected slopes? I expected this result — sediment yields are distinguishable. | Keep the original input and rerun the smallest failing step after the repair. Confirm that sediment yields are distinguishable. |
| 8 | The modeled erosion response is traceable | Can we compare downstream deposits? | Compare downstream deposits. Their sediment mass reconciles with sources and export. |
| 9 | Their sediment mass reconciles with sources and export | Let’s keep a regression for the turn-four change alongside this case. It should catch a change where we compare downstream deposits and lose the expected result. | On the earlier fixture, repeat the turn-four check. Erode around it and measure change inside and outside. Then use the newer fixture to compare downstream deposits and confirm that their sediment mass reconciles with sources and export. |
| 10 | Both the earlier workflow and the turn-eight case pass | Show me sediment sources, downstream deposits and outlet export together. | Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — sediment yields are distinguishable, the modeled erosion response is traceable, and their sediment mass reconciles with sources and export. |

### 47.4 Gauges and catchments

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help me understand which part of a landscape feeds an outlet. | Place a gauge on each branch above their confluence. Send a distinct rainfall pulse into one branch and verify it reaches the expected gauge. |
| 2 | If the opening check passes | Plot both hydrographs on the same clock. | Compare a marked pulse arrival on each branch. |
| 2 | If two gauges disagree on elapsed time | Keep station metadata separate from the common simulation clock. | Track one marked pulse past both gauges and compare timestamps. |
| 3 | Both gauges use the same clock | Move a gauge downstream without losing its earlier readings. | Inspect location history and timestamp range. |
| 4 | A moved gauge retains its location history | Outline the contributing cells on a simple ridge. | Compare the selected catchment with a hand-labeled grid. |
| 5 | The catchment matches the simple ridge | Export readings for independent analysis. | Integrate discharge from the file and compare it with reported volume. |
| 6 | The turn-five check passes | Can nested gauges avoid double counting? | Place one gauge upstream of another. The downstream catchment includes the upstream one. |
| 7 | The downstream catchment includes the upstream one | Help me add local inflow between them. | Add local inflow between them. The downstream series reflects it after routing. |
| 7 | If the turn-six result differs | Can we trace what happens when we place one gauge upstream of another? I expected this result — the downstream catchment includes the upstream one. | Record the discrepancy and retry the same steps after the fix. Confirm that the downstream catchment includes the upstream one. |
| 8 | The downstream series reflects it after routing | Next I want to compare incremental contributing areas. | Compare incremental contributing areas. Nested area differences match the intervening cells. |
| 9 | Nested area differences match the intervening cells | Can we compare the turn-five example with what happens when we compare incremental contributing areas? I want to be able to repeat both on the next build. | On the earlier fixture, repeat the turn-five check. Integrate discharge from the file and compare it with reported volume. Then use the newer fixture to compare incremental contributing areas and confirm that nested area differences match the intervening cells. |
| 10 | Both the earlier workflow and the turn-eight case pass | Give me a nested-gauge report separating total from incremental catchment area. | Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — the downstream catchment includes the upstream one, the downstream series reflects it after routing, and nested area differences match the intervening cells. |

### 47.5 Compare landscapes

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Let me replay the same storm before and after moving an embankment. | Run both scenarios from saved inputs. Compare outlet hydrographs, mass-balance error and repeatability at a smaller time step. |
| 2 | If the opening check passes | Clone the exact starting state before moving the embankment. | Check terrain and water fields agree outside the edited cells. |
| 2 | If rerunning the unchanged baseline gives another curve | Include its starting water field and rainfall schedule in the scenario. | Compare two untouched baseline hydrographs before testing the edit. |
| 3 | Both scenarios share an initial state | Show the first moment two scenarios diverge. | Compare runoff and storage at successive times. |
| 4 | The first divergence is identifiable | Separate numerical drift from a changed outlet response. | Repeat both scenarios at finer resolution. |
| 5 | A resolution check separates solver error from the intervention | Package the comparison for another user. | Reopen and compare forcing, boundary settings and outlet curves. |
| 6 | The turn-five check passes | Can I compare land cover at fixed rainfall? | Duplicate a basin and change cover on one patch. The same storm drives both runs. |
| 7 | The same storm drives both runs | Can we swap plot colors? | Swap plot colors. Plotted series retain their scenario identities. |
| 7 | If the turn-six result differs | Can we trace what happens when we duplicate a basin and change cover on one patch? I expected this result — the same storm drives both runs. | Repeat the turn-six test from its starting state. Confirm that the same storm drives both runs. |
| 8 | Plotted series retain their scenario identities | I’d also like to undo only the cover edit. | Undo only the cover edit. Matched inputs reproduce the baseline within tolerance. |
| 9 | Matched inputs reproduce the baseline within tolerance | Can we keep a regression case for what happens when we undo only the cover edit? I’d like it exercised alongside the opening example. | On the earlier fixture, repeat the turn-one check. Run both scenarios from saved inputs. Compare outlet hydrographs, mass-balance error and repeatability at a smaller time step. Then use the newer fixture to undo only the cover edit and confirm that matched inputs reproduce the baseline within tolerance. |
| 10 | Both the earlier workflow and the turn-eight case pass | Give me a scenario comparison keyed to the same rainfall series. | Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — the same storm drives both runs, plotted series retain their scenario identities, and matched inputs reproduce the baseline within tolerance. |

### 47.6 Snow storage and melt

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | I want to follow water that arrives as snow and reaches the stream later. | Apply cold precipitation to a simple basin. The water budget gains snow storage before runoff. |
| 2 | The water budget gains snow storage before runoff | Vary temperature across elevations. | Compare bands. Melt begins according to the chosen temperature model. |
| 2 | If snow creates water on melting | Show snow-water equivalent before and after melt. | Warm an isolated snowpack without adding precipitation. |
| 3 | Melt begins according to the chosen temperature model | Add rain on existing snow. | Inspect inputs. Rain and released melt are recorded separately. |
| 4 | Rain and released melt are recorded separately | Refreeze part of the meltwater. | Compare stores. Total water remains accounted for. |
| 5 | Total water remains accounted for | Export a seasonal run. | Reconcile snowfall, snow storage, melt and outlet discharge. |
| 6 | The turn-five check passes | Can snow survive a brief thaw? | Warm a snowpack for one interval. Melt reduces stored snow. |
| 7 | Melt reduces stored snow | Now I’d like to refreeze before complete melt. | Refreeze before complete melt. The remaining pack persists under the model. |
| 7 | If the turn-six result differs | Can we trace what happens when we warm a snowpack for one interval? I expected this result — melt reduces stored snow. | Capture the failing case, then repeat it once after the change. Confirm that melt reduces stored snow. |
| 8 | The remaining pack persists under the model | Now help me warm until the pack empties. | Warm until the pack empties. Melt never exceeds available snow water. |
| 9 | Melt never exceeds available snow water | Can we keep the turn-three example working when we warm until the pack empties? Give me a repeatable check for both. | On the earlier fixture, repeat the turn-three check. Inspect inputs. Rain and released melt are recorded separately. Then use the newer fixture to warm until the pack empties and confirm that melt never exceeds available snow water. |
| 10 | Both the earlier workflow and the turn-eight case pass | Prepare a snow water balance through thaw, refreeze and final melt. | Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — melt reduces stored snow, the remaining pack persists under the model, and melt never exceeds available snow water. |

### 47.7 Groundwater and baseflow

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help me model a stream that keeps flowing after rain stops. | Feed a simple underground reservoir. Discharge persists after rainfall ends. |
| 2 | Discharge persists after rainfall ends | Separate fast and slow pathways. | Compare pulse responses. The slow branch peaks later. |
| 2 | If baseflow exceeds stored water | Show reservoir inflow, storage and outflow per step. | Drain one isolated known volume. |
| 3 | The slow branch peaks later | Vary permeability by region. | Inspect recharge. The intended region receives the changed flux. |
| 4 | The intended region receives the changed flux | Start from a wet initial condition. | Rerun the same storm. Baseflow differences follow initial storage. |
| 5 | Baseflow differences follow initial storage | Report the coupled water balance. | Compare surface, subsurface and outlet totals. |
| 6 | The turn-five check passes | Let me inspect recession after rain stops. | Feed a linear groundwater store once. Discharge continues during dry ticks. |
| 7 | Discharge continues during dry ticks | What happens if we halve the recession coefficient? | Halve the recession coefficient. The drain-down follows the revised model. |
| 7 | If the turn-six result differs | Can we trace what happens when we feed a linear groundwater store once? I expected this result — discharge continues during dry ticks. | Keep the original input and rerun the smallest failing step after the repair. Confirm that discharge continues during dry ticks. |
| 8 | The drain-down follows the revised model | Can we integrate the outflow? | Integrate the outflow. Released water plus remaining storage matches the input. |
| 9 | Released water plus remaining storage matches the input | Let’s keep a regression for the turn-four change alongside this case. It should catch a change where we integrate the outflow and lose the expected result. | On the earlier fixture, repeat the turn-four check. Rerun the same storm. Baseflow differences follow initial storage. Then use the newer fixture to integrate the outflow and confirm that released water plus remaining storage matches the input. |
| 10 | Both the earlier workflow and the turn-eight case pass | Plot the dry recession and its cumulative released volume. | Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — discharge continues during dry ticks, the drain-down follows the revised model, and released water plus remaining storage matches the input. |

### 47.8 River cross-sections

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help me inspect how a channel’s shape affects modeled water levels. | Use a rectangular cross-section. Wetted area follows width times depth. |
| 2 | Wetted area follows width times depth | Add a compound floodplain section. | Raise the level. Area increases after the bank threshold. |
| 2 | If depth is measured from the wrong datum | Show bed and water elevations together. | Check three known water heights. |
| 3 | Area increases after the bank threshold | Interpolate two surveyed sections. | Inspect intermediate geometry. Elevations use a common datum. |
| 4 | Elevations use a common datum | Track a chosen cross-section over time. | Compare stage and flow. Both use the same sampling clock. |
| 5 | Both use the same sampling clock | Export a channel profile. | Recompute area and wetted perimeter for selected sections. |
| 6 | The turn-five check passes | Can two channels carry the same stage differently? | Compare a narrow and wide section. Wetted areas differ at the same depth. |
| 7 | Wetted areas differ at the same depth | Help me raise stage above a floodplain bench. | Raise stage above a floodplain bench. Wetted width changes at the bench. |
| 7 | If the turn-six result differs | Can we trace what happens when we compare a narrow and wide section? I expected this result — wetted areas differ at the same depth. | Record the discrepancy and retry the same steps after the fix. Confirm that wetted areas differ at the same depth. |
| 8 | Wetted width changes at the bench | Next I want to lower stage again. | Lower stage again. Geometry returns to its earlier area. |
| 9 | Geometry returns to its earlier area | Can we compare the turn-five example with what happens when we lower stage again? I want to be able to repeat both on the next build. | On the earlier fixture, repeat the turn-five check. Recompute area and wetted perimeter for selected sections. Then use the newer fixture to lower stage again and confirm that geometry returns to its earlier area. |
| 10 | Both the earlier workflow and the turn-eight case pass | Give me a stage-area plot with the floodplain bench labeled. | Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — wetted areas differ at the same depth, wetted width changes at the bench, and geometry returns to its earlier area. |

### 47.9 Calibration and holdout

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help me tune this educational basin model against a supplied synthetic gauge record. | Fit one parameter to a generated reference hydrograph. Error decreases from the initial guess. |
| 2 | Error decreases from the initial guess | Choose a calibration interval. | Hold out the final storm. It contributes no fitting samples. |
| 2 | If the fit improves only by changing storm volume | Separate forcing inputs from adjustable parameters. | Recheck input volume and fitted values. |
| 3 | It contributes no fitting samples | Compare timing and volume error separately. | Shift a reference curve. The two metrics distinguish the change. |
| 4 | The two metrics distinguish the change | Bound a physically meaningful parameter. | Fit a difficult case. The reported value stays in range. |
| 5 | The reported value stays in range | Reopen the experiment. | Reproduce calibration and holdout results from saved inputs. |
| 6 | The turn-five check passes | Can calibration respect an unseen storm? | Fit parameters using only two training events. Held-out observations stay outside the fit. |
| 7 | Held-out observations stay outside the fit | Can we alter only the holdout observations? | Alter only the holdout observations. Fitted parameters stay fixed. |
| 7 | If the turn-six result differs | Can we trace what happens when we fit parameters using only two training events? I expected this result — held-out observations stay outside the fit. | Repeat the turn-six test from its starting state. Confirm that held-out observations stay outside the fit. |
| 8 | Fitted parameters stay fixed | I’d also like to score the changed holdout. | Score the changed holdout. Its evaluation changes independently. |
| 9 | Its evaluation changes independently | Can we keep a regression case for what happens when we score the changed holdout? I’d like it exercised alongside the opening example. | On the earlier fixture, repeat the turn-one check. Fit one parameter to a generated reference hydrograph. Error decreases from the initial guess. Then use the newer fixture to score the changed holdout and confirm that its evaluation changes independently. |
| 10 | Both the earlier workflow and the turn-eight case pass | Give me fit and holdout results with their event identities visible. | Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — held-out observations stay outside the fit, fitted parameters stay fixed, and its evaluation changes independently. |

### 47.10 Ensemble uncertainty

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Show me how much the predicted flood outline depends on uncertain inputs. | Run a small seeded ensemble. Identical seeds reproduce the same member inputs. |
| 2 | Identical seeds reproduce the same member inputs | Map inundation frequency. | Inspect one known cell. Its frequency matches the fraction of wet members. |
| 2 | If members all produce identical inputs | Show sampled values per member. | Compare a fixed input with a deliberately varied one. |
| 3 | Its frequency matches the fraction of wet members | Separate input groups. | Vary rainfall only. Soil values stay fixed across that ensemble. |
| 4 | Soil values stay fixed across that ensemble | Compare two interventions on paired samples. | Match member IDs. Weather draws are shared between scenarios. |
| 5 | Weather draws are shared between scenarios | Export uncertainty summaries. | Recompute selected quantiles and cell frequencies from member results. |
| 6 | The turn-five check passes | Can I reproduce one ensemble member? | Store the seed and parameter draw. One member can be rerun. |
| 7 | One member can be rerun | Now I’d like to rerun the ensemble in a different execution order. | Rerun the ensemble in a different execution order. Results match by member identity. |
| 7 | If the turn-six result differs | Can we trace what happens when we store the seed and parameter draw? I expected this result — one member can be rerun. | Capture the failing case, then repeat it once after the change. Confirm that one member can be rerun. |
| 8 | Results match by member identity | Now help me remove one extreme member. | Remove one extreme member. Summary quantiles update against the remaining members. |
| 9 | Summary quantiles update against the remaining members | Can we keep the turn-three example working when we remove one extreme member? Give me a repeatable check for both. | On the earlier fixture, repeat the turn-three check. Vary rainfall only. Soil values stay fixed across that ensemble. Then use the newer fixture to remove one extreme member and confirm that summary quantiles update against the remaining members. |
| 10 | Both the earlier workflow and the turn-eight case pass | Give me one reproducible member and the ensemble range without its extreme. | Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — one member can be rerun, results match by member identity, and summary quantiles update against the remaining members. |

## 48. Scientific volume viewer

A researcher explores large 3D image stacks, measures structures, and revisits annotated regions.

**Engineering depth.** Out-of-core data, anisotropic spacing, reslicing, level of detail, and annotation coordinates require one physical reference frame.

**Milestones** — [Orthogonal slices](#481-orthogonal-slices) · [Intensity and channels](#482-intensity-and-channels) · [Large-volume navigation](#483-large-volume-navigation) · [Region labeling](#484-region-labeling) · [Measured annotations](#485-measured-annotations) · [Oblique reslicing](#486-oblique-reslicing) · [Volume rendering](#487-volume-rendering) · [Time-series volumes](#488-time-series-volumes) · [Volume registration](#489-volume-registration) · [Surface extraction](#4810-surface-extraction)

### 48.1 Orthogonal slices

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help me locate the same feature in three views of a volume. | Load a synthetic sphere with known center and unequal voxel spacing. Crosshair the center and measure its physical diameter on each axis. |
| 2 | If the opening check passes | Link the three crosshairs to one physical location. | Inspect center coordinates after changing each view. |
| 2 | If the three crosshairs disagree | Show the physical coordinate behind each displayed slice. | Center on a known voxel in an anisotropic volume and compare all three planes. |
| 3 | The crosshairs agree in physical space | Handle unequal voxel spacing on the ruler. | Measure a known physical length along all axes. |
| 4 | The ruler accounts for anisotropy | Tell me which way each slice is facing. | Inspect asymmetric left/right markers after reorientation. |
| 5 | Orientation labels identify the asymmetric landmarks | Reopen the same spot in the volume. | Compare world coordinates and orientation. |
| 6 | The turn-five check passes | Can slices share a cursor in physical space? | Click a bright voxel in an anisotropic phantom. All three views mark that voxel. |
| 7 | All three views mark that voxel | Now I’d like to reverse one displayed axis. | Reverse one displayed axis. The physical cursor stays on target. |
| 7 | If the turn-six result differs | Can we trace what happens when we click a bright voxel in an anisotropic phantom? I expected this result — all three views mark that voxel. | Capture the failing case, then repeat it once after the change. Confirm that all three views mark that voxel. |
| 8 | The physical cursor stays on target | Now help me step one thick slice. | Step one thick slice. The reported distance equals its spacing. |
| 9 | The reported distance equals its spacing | Can we keep the turn-three example working when we step one thick slice? Give me a repeatable check for both. | On the earlier fixture, repeat the turn-three check. Measure a known physical length along all axes. Then use the newer fixture to step one thick slice and confirm that the reported distance equals its spacing. |
| 10 | Both the earlier workflow and the turn-eight case pass | Give me a phantom landmark visible in all three physical slice planes. | Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — all three views mark that voxel, the physical cursor stays on target, and the reported distance equals its spacing. |

### 48.2 Intensity and channels

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | I want to see weak structures without losing track of what the underlying voxels contain. | Load a synthetic two-channel volume with overlapping bright cubes. Sample overlap and single-channel regions and verify channel intensities stay independently identifiable. |
| 2 | If the opening check passes | Adjust the window on one channel only. | Compare numeric samples and display values in both. |
| 2 | If changing one channel alters another’s measurement | Keep display mapping separate from raw voxel values. | Inspect both channels at an overlap voxel before and after adjustment. |
| 3 | Windowing affects only the selected channel | Change the blend order at a known overlap. | Inspect the composite pixel under the selected blending rule. |
| 4 | Blend order gives a predictable pixel | Display clipped intensities explicitly. | Use a known ramp and identify values above the viewing window. |
| 5 | Display clipping is visible separately from the stored values | Save the channel view as a preset. | Apply to a second matching volume and inspect window and color assignments. |
| 6 | The turn-five check passes | Can channels keep independent display windows? | Assign different windows to two channels. Each channel uses its own mapping. |
| 7 | Each channel uses its own mapping | What happens if we disable the brighter channel? | Disable the brighter channel. The other retains its contrast. |
| 7 | If the turn-six result differs | Can we trace what happens when we assign different windows to two channels? I expected this result — each channel uses its own mapping. | Keep the original input and rerun the smallest failing step after the repair. Confirm that each channel uses its own mapping. |
| 8 | The other retains its contrast | Can we restore both after reopening? | Restore both after reopening. Both saved windows return. |
| 9 | Both saved windows return | Let’s keep a regression for the turn-four change alongside this case. It should catch a change where we restore both after reopening and lose the expected result. | On the earlier fixture, repeat the turn-four check. Use a known ramp and identify values above the viewing window. Then use the newer fixture to restore both after reopening and confirm that both saved windows return. |
| 10 | Both the earlier workflow and the turn-eight case pass | Show the two channel windows on the saved composite. | Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — each channel uses its own mapping, the other retains its contrast, and both saved windows return. |

### 48.3 Large-volume navigation

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | I want to zoom from the full specimen into a tiny region without losing my place. | Load a tiled pyramid larger than the configured memory budget. Compare landmarks between levels and inspect cache behavior on a repeat visit. |
| 2 | If the opening check passes | Show when a coarse tile is standing in for detail. | Pause zoom at a landmark and inspect the loaded resolution. |
| 2 | If a landmark jumps while detail loads | Align both pyramid levels to the same physical origin. | Pause at a marked corner and compare its position across the tile swap. |
| 3 | Preview resolution is explicit | Keep the crosshair steady when finer tiles arrive. | Compare physical coordinates before and after replacement. |
| 4 | Landmarks stay fixed when fine tiles arrive | Recover from a missing tile without showing old data. | Remove one tile in a fixture and revisit the region. |
| 5 | Missing tiles are recognizable | Repeat a navigation path under a tight cache limit. | Measure peak cache use and compare final landmark positions. |
| 6 | The turn-five check passes | Can I navigate across a missing volume chunk? | Remove one chunk from a test copy. Missing data is distinguishable from zero intensity. |
| 7 | Missing data is distinguishable from zero intensity | Help me move to an adjacent intact chunk. | Move to an adjacent intact chunk. Its data still displays. |
| 7 | If the turn-six result differs | Can we trace what happens when we remove one chunk from a test copy? I expected this result — missing data is distinguishable from zero intensity. | Record the discrepancy and retry the same steps after the fix. Confirm that missing data is distinguishable from zero intensity. |
| 8 | Its data still displays | Next I want to restore the missing chunk. | Restore the missing chunk. Its marked voxel becomes visible. |
| 9 | Its marked voxel becomes visible | Can we compare the turn-five example with what happens when we restore the missing chunk? I want to be able to repeat both on the next build. | On the earlier fixture, repeat the turn-five check. Measure peak cache use and compare final landmark positions. Then use the newer fixture to restore the missing chunk and confirm that its marked voxel becomes visible. |
| 10 | Both the earlier workflow and the turn-eight case pass | Give me a chunk-status view distinguishing absent data from a zero voxel. | Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — missing data is distinguishable from zero intensity, its data still displays, and its marked voxel becomes visible. |

### 48.4 Region labeling

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help me outline two nearby structures and keep the labels separate. | Paint two disjoint objects in a known binary phantom. Compare each label’s voxel count with its known object and inspect the gap between them. |
| 2 | If the opening check passes | Brush through multiple slices in physical units. | Compare the footprint on anisotropic axes. |
| 2 | If painted volume changes with the viewing axis | Define the brush footprint in physical coordinates. | Paint a known region on unequal-spacing axes and compare its physical dimensions. |
| 3 | The brush has the intended physical footprint | Undo a stroke that touches both labels. | Count labeled voxels before and after undo. |
| 4 | Undo restores both labels | Report label volumes with spacing accounted for. | Multiply voxel counts by physical voxel volume and compare. |
| 5 | Volume agrees with voxel count and spacing | Export the label map against the original grid. | Reopen both and inspect corner and center alignment. |
| 6 | The turn-five check passes | Can labels stay separate when they touch? | Paint two neighboring labels. Their identities remain distinct. |
| 7 | Their identities remain distinct | Can we erase one boundary voxel? | Erase one boundary voxel. Only the active label changes as specified. |
| 7 | If the turn-six result differs | Can we trace what happens when we paint two neighboring labels? I expected this result — their identities remain distinct. | Repeat the turn-six test from its starting state. Confirm that their identities remain distinct. |
| 8 | Only the active label changes as specified | I’d also like to reload the segmentation. | Reload the segmentation. Voxel counts agree with the edited masks. |
| 9 | Voxel counts agree with the edited masks | Can we keep a regression case for what happens when we reload the segmentation? I’d like it exercised alongside the opening example. | On the earlier fixture, repeat the turn-one check. Paint two disjoint objects in a known binary phantom. Compare each label’s voxel count with its known object and inspect the gap between them. Then use the newer fixture to reload the segmentation and confirm that voxel counts agree with the edited masks. |
| 10 | Both the earlier workflow and the turn-eight case pass | Give me both label masks and their post-edit voxel counts. | Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — their identities remain distinct, only the active label changes as specified, and voxel counts agree with the edited masks. |

### 48.5 Measured annotations

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Let me save a region and hand its measurements to another researcher. | Annotate a synthetic cuboid, crop the dataset and reopen annotations in the registered frame. Compare physical bounds and volume with analytical values. |
| 2 | If the opening check passes | Give each measurement its coordinate frame. | Reopen a rotated copy and check a known landmark. |
| 2 | If a crop shifts saved measurements | Carry the crop’s physical offset into the annotation frame. | Compare the cuboid’s world bounds before and after cropping. |
| 3 | Measurement frames are explicit | Keep an annotation linked after changing display resolution. | Switch pyramid levels and compare physical bounds. |
| 4 | Changing zoom leaves physical bounds fixed | Surface a mismatch when a teammate opens the wrong dataset. | Try the same filename with different dimensions and origin. |
| 5 | A mismatched dataset is identified | Round-trip a cuboid and its units. | Compare bounds, volume and labeled axes in an independent reader. |
| 6 | The turn-five check passes | Can annotations report real distance on a diagonal? | Measure a known diagonal in a calibrated phantom. The reading matches physical spacing. |
| 7 | The reading matches physical spacing | Now I’d like to rotate the view. | Rotate the view. Measured length stays fixed. |
| 7 | If the turn-six result differs | Can we trace what happens when we measure a known diagonal in a calibrated phantom? I expected this result — the reading matches physical spacing. | Capture the failing case, then repeat it once after the change. Confirm that the reading matches physical spacing. |
| 8 | Measured length stays fixed | Now help me move one endpoint one voxel. | Move one endpoint one voxel. The new length matches the revised coordinates. |
| 9 | The new length matches the revised coordinates | Can we keep the turn-three example working when we move one endpoint one voxel? Give me a repeatable check for both. | On the earlier fixture, repeat the turn-three check. Switch pyramid levels and compare physical bounds. Then use the newer fixture to move one endpoint one voxel and confirm that the new length matches the revised coordinates. |
| 10 | Both the earlier workflow and the turn-eight case pass | Save the phantom diagonal with its endpoints and physical length. | Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — the reading matches physical spacing, measured length stays fixed, and the new length matches the revised coordinates. |

### 48.6 Oblique reslicing

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Let me follow a structure that runs diagonally through the volume. | Cut a synthetic diagonal tube. Its centerline remains visible along the chosen plane. |
| 2 | Its centerline remains visible along the chosen plane | Rotate around a fixed point. | Inspect its screen position. The pivot stays anchored. |
| 2 | If the slice tilts differently along unequal axes | Construct the plane in physical coordinates. | Compare known landmarks in an anisotropic phantom. |
| 3 | The pivot stays anchored | Compare interpolation choices. | Reslice a sharp labeled edge. Nearest and linear behavior are distinguishable. |
| 4 | Nearest and linear behavior are distinguishable | Set a slab thickness. | Increase thickness. The sampled physical range matches the setting. |
| 5 | The sampled physical range matches the setting | Export a reslice with calibration. | Reopen and measure the phantom’s known diameter. |
| 6 | The turn-five check passes | Can an oblique slice hit three known points? | Set a plane through three phantom markers. All three centers appear on it. |
| 7 | All three centers appear on it | What happens if we offset the plane by one physical unit? | Offset the plane by one physical unit. Marker intensities change as expected. |
| 7 | If the turn-six result differs | Can we trace what happens when we set a plane through three phantom markers? I expected this result — all three centers appear on it. | Keep the original input and rerun the smallest failing step after the repair. Confirm that all three centers appear on it. |
| 8 | Marker intensities change as expected | Can we restore the original plane? | Restore the original plane. The three centers coincide again. |
| 9 | The three centers coincide again | Let’s keep a regression for the turn-four change alongside this case. It should catch a change where we restore the original plane and lose the expected result. | On the earlier fixture, repeat the turn-four check. Increase thickness. The sampled physical range matches the setting. Then use the newer fixture to restore the original plane and confirm that the three centers coincide again. |
| 10 | Both the earlier workflow and the turn-eight case pass | Give me the oblique plane definition and the marker residuals. | Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — all three centers appear on it, marker intensities change as expected, and the three centers coincide again. |

### 48.7 Volume rendering

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help me see the shape inside the stack without losing quantitative context. | Render concentric synthetic objects. Changing opacity reveals their expected nesting. |
| 2 | Changing opacity reveals their expected nesting | Build a transfer function from the histogram. | Move one control. The targeted intensity band changes. |
| 2 | If an inner object disappears unexpectedly | Show the sampled intensity-to-opacity mapping. | Inspect rays through a known nested fixture. |
| 3 | The targeted intensity band changes | Clip the volume spatially. | Sweep through its center. The expected cut surface is revealed. |
| 4 | The expected cut surface is revealed | Compare sampling resolutions. | Reduce the step. Image differences converge on a reference. |
| 5 | Image differences converge on a reference | Save a rendering preset. | Reopen with the same camera, transfer function and voxel spacing. |
| 6 | The turn-five check passes | Can a transfer function hide one material? | Assign zero opacity to a known intensity band. Only that material disappears. |
| 7 | Only that material disappears | Help me rotate the volume. | Rotate the volume. The hidden material remains absent. |
| 7 | If the turn-six result differs | Can we trace what happens when we assign zero opacity to a known intensity band? I expected this result — only that material disappears. | Record the discrepancy and retry the same steps after the fix. Confirm that only that material disappears. |
| 8 | The hidden material remains absent | Next I want to restore its opacity. | Restore its opacity. The same structures reappear at their original locations. |
| 9 | The same structures reappear at their original locations | Can we compare the turn-five example with what happens when we restore its opacity? I want to be able to repeat both on the next build. | On the earlier fixture, repeat the turn-five check. Reopen with the same camera, transfer function and voxel spacing. Then use the newer fixture to restore its opacity and confirm that the same structures reappear at their original locations. |
| 10 | Both the earlier workflow and the turn-eight case pass | Give me before-and-after renders with the hidden intensity band labeled. | Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — only that material disappears, the hidden material remains absent, and the same structures reappear at their original locations. |

### 48.8 Time-series volumes

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help me follow a known object through a sequence of 3D frames. | Load a moving synthetic sphere. Its measured center follows the supplied trajectory. |
| 2 | Its measured center follows the supplied trajectory | Link playback with orthogonal views. | Scrub one time point. All views show the same instant. |
| 2 | If the time axis is treated as depth | Show the axis labels and units. | Compare the same spatial slice at two times. |
| 3 | All views show the same instant | Compare two time points. | Overlay registered frames. Motion is distinguishable from intensity change. |
| 4 | Motion is distinguishable from intensity change | Track a missing observation explicitly. | Remove one frame. Interpolation or a gap is labeled. |
| 5 | Interpolation or a gap is labeled | Export a trajectory table. | Compare physical positions and timestamps with the generated truth. |
| 6 | The turn-five check passes | Let me follow one voxel through time. | Select a blinking point in a time phantom. Its trace peaks on the marked frames. |
| 7 | Its trace peaks on the marked frames | Can we reverse playback? | Reverse playback. The same peaks appear in reverse order. |
| 7 | If the turn-six result differs | Can we trace what happens when we select a blinking point in a time phantom? I expected this result — its trace peaks on the marked frames. | Repeat the turn-six test from its starting state. Confirm that its trace peaks on the marked frames. |
| 8 | The same peaks appear in reverse order | I’d also like to change the viewing plane. | Change the viewing plane. The trace remains tied to the selected physical point. |
| 9 | The trace remains tied to the selected physical point | Can we keep a regression case for what happens when we change the viewing plane? I’d like it exercised alongside the opening example. | On the earlier fixture, repeat the turn-one check. Load a moving synthetic sphere. Its measured center follows the supplied trajectory. Then use the newer fixture to change the viewing plane and confirm that the trace remains tied to the selected physical point. |
| 10 | Both the earlier workflow and the turn-eight case pass | Plot the blinking voxel at its physical coordinate across all frames. | Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — its trace peaks on the marked frames, the same peaks appear in reverse order, and the trace remains tied to the selected physical point. |

### 48.9 Volume registration

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help me align two scans of the same phantom. | Move a copy by a known rigid transform. Corresponding landmarks align after registration. |
| 2 | Corresponding landmarks align after registration | Use manually chosen landmarks. | Inspect residuals. One misplaced point is identifiable. |
| 2 | If the transform runs backward | Show moving and fixed frames. | Apply the estimated transform and its inverse to a labeled corner. |
| 3 | One misplaced point is identifiable | Refine against image content. | Compare pre/post alignment. The selected metric improves on a held-out landmark. |
| 4 | The selected metric improves on a held-out landmark | Keep original voxel values intact. | Toggle the registered view. The source volume is unchanged. |
| 5 | The source volume is unchanged | Save the transform separately. | Apply it in a clean project and compare landmark positions. |
| 6 | The turn-five check passes | Can I validate registration on unused markers? | Align two synthetic volumes using three markers. The aligned landmarks coincide. |
| 7 | The aligned landmarks coincide | Now I’d like to measure a fourth independent marker. | Measure a fourth independent marker. Its residual is recorded separately. |
| 7 | If the turn-six result differs | Can we trace what happens when we align two synthetic volumes using three markers? I expected this result — the aligned landmarks coincide. | Capture the failing case, then repeat it once after the change. Confirm that the aligned landmarks coincide. |
| 8 | Its residual is recorded separately | Now help me add a known translation to the moving volume. | Add a known translation to the moving volume. The recovered transform changes accordingly. |
| 9 | The recovered transform changes accordingly | Can we keep the turn-three example working when we add a known translation to the moving volume? Give me a repeatable check for both. | On the earlier fixture, repeat the turn-three check. Compare pre/post alignment. The selected metric improves on a held-out landmark. Then use the newer fixture to add a known translation to the moving volume and confirm that the recovered transform changes accordingly. |
| 10 | Both the earlier workflow and the turn-eight case pass | Give me a registration report separating fitted and held-out landmarks. | Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — the aligned landmarks coincide, its residual is recorded separately, and the recovered transform changes accordingly. |

### 48.10 Surface extraction

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help me turn a labeled region into a measurable surface model. | Extract a synthetic cube’s boundary. Extent and orientation agree with voxel calibration. |
| 2 | Extent and orientation agree with voxel calibration | Handle disconnected regions. | Extract two components. Each has an independent identity. |
| 2 | If the surface comes out inside-out | Display normals against the labeled interior. | Check six cube faces from known directions. |
| 3 | Each has an independent identity | Smooth without erasing small parts. | Compare before and after. Component loss is reported. |
| 4 | Component loss is reported | Reduce polygon count. | Inspect geometry error. Deviation stays within the chosen tolerance. |
| 5 | Deviation stays within the chosen tolerance | Export and remeasure the surface. | Check units, bounding box and component count independently. |
| 6 | The turn-five check passes | Can a surface preserve a known cavity? | Extract an isosurface from a hollow phantom. The interior boundary is identifiable. |
| 7 | The interior boundary is identifiable | What happens if we change the threshold within the shell band? | Change the threshold within the shell band. The surface responds while the cavity remains. |
| 7 | If the turn-six result differs | Can we trace what happens when we extract an isosurface from a hollow phantom? I expected this result — the interior boundary is identifiable. | Keep the original input and rerun the smallest failing step after the repair. Confirm that the interior boundary is identifiable. |
| 8 | The surface responds while the cavity remains | Can we sample a section through the exported mesh? | Sample a section through the exported mesh. Its two wall intersections match the source mask. |
| 9 | Its two wall intersections match the source mask | Let’s keep a regression for the turn-four change alongside this case. It should catch a change where we sample a section through the exported mesh and lose the expected result. | On the earlier fixture, repeat the turn-four check. Inspect geometry error. Deviation stays within the chosen tolerance. Then use the newer fixture to sample a section through the exported mesh and confirm that its two wall intersections match the source mask. |
| 10 | Both the earlier workflow and the turn-eight case pass | Overlay one exported mesh section on the original hollow mask. | Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — the interior boundary is identifiable, the surface responds while the cavity remains, and its two wall intersections match the source mask. |

## 49. Finite-element heat solver

An engineer explores heat transfer in solids and checks whether a finer mesh changes the answer.

**Engineering depth.** Assembly, sparse solvers, boundary conditions, transient integration, and convergence analysis must work together.

**Milestones** — [Steady conduction](#491-steady-conduction) · [Mesh and boundaries](#492-mesh-and-boundaries) · [Transient response](#493-transient-response) · [Flux and solver diagnostics](#494-flux-and-solver-diagnostics) · [Materials and mesh](#495-materials-and-mesh) · [Convection boundaries](#496-convection-boundaries) · [Anisotropic materials](#497-anisotropic-materials) · [Internal heat sources](#498-internal-heat-sources) · [Adaptive meshing](#499-adaptive-meshing) · [Inverse heat estimation](#4910-inverse-heat-estimation)

### 49.1 Steady conduction

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Show me the temperature through a bar held at two different end temperatures. | Solve a homogeneous 1D bar with fixed ends and no internal heating. Compare its midpoint and full profile with the exact linear solution. |
| 2 | If the opening check passes | Show temperature along a line rather than just a color map. | Compare probe values at quarter, half and three-quarter bar length. |
| 2 | If the steady bar’s midpoint is wrong | Trace the two fixed boundaries and the units used in the solve. | Compare the full nodal profile with linear interpolation between the end values. |
| 3 | The steady line profile matches the reference | Let me swap the hot and cold ends. | Check the reflected profile and unchanged gradient magnitude. |
| 4 | Reversing the ends reverses the profile | Report a missing boundary condition clearly. | Remove the reference conditions and inspect the diagnostic. |
| 5 | Missing boundary conditions are diagnosed | Recreate the calculation from its input file. | Compare nodal values and units. |
| 6 | The turn-five check passes | Can I check a linear temperature profile? | Set opposite faces of a uniform insulated-sided bar to fixed temperatures. Center temperature is their mean. |
| 7 | Center temperature is their mean | What happens if we double the bar length? | Double the bar length. The gradient magnitude halves. |
| 7 | If the turn-six result differs | Can we trace what happens when we set opposite faces of a uniform insulated-sided bar to fixed temperatures? I expected this result — center temperature is their mean. | Keep the original input and rerun the smallest failing step after the repair. Confirm that center temperature is their mean. |
| 8 | The gradient magnitude halves | Can we reverse the end temperatures? | Reverse the end temperatures. The gradient changes sign. |
| 9 | The gradient changes sign | Let’s keep a regression for the turn-four change alongside this case. It should catch a change where we reverse the end temperatures and lose the expected result. | On the earlier fixture, repeat the turn-four check. Remove the reference conditions and inspect the diagnostic. Then use the newer fixture to reverse the end temperatures and confirm that the gradient changes sign. |
| 10 | Both the earlier workflow and the turn-eight case pass | Show me measured and analytic temperatures at three positions along the bar. | Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — center temperature is their mean, the gradient magnitude halves, and the gradient changes sign. |

### 49.2 Mesh and boundaries

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | I want to know exactly where my material and boundary conditions have been applied. | Mesh a rectangle with named hot, cold and insulated edges. Check assigned edge lengths and temperatures and confirm the fourth edge’s intended condition. |
| 2 | If the opening check passes | Inspect which nodes belong to one boundary. | Compare corner membership and named edge lengths. |
| 2 | If refinement drops a hot boundary | Transfer boundary tags to the new boundary elements. | Compare tagged lengths and constrained node coordinates before and after refinement. |
| 3 | Tagged nodes match the named edge | Refine just one side of the mesh. | Check boundary coverage and element quality after refinement. |
| 4 | Refinement preserves the boundary | Catch contradictory fixed temperatures. | Assign two values at the same constrained node and inspect the message. |
| 5 | Conflicting constraints are identifiable | Reopen the tagged mesh. | Compare node groups, units and material regions. |
| 6 | The turn-five check passes | Can a boundary label survive remeshing? | Tag the hot face of a plate. Only that face receives the hot condition. |
| 7 | Only that face receives the hot condition | Help me refine its boundary edges. | Refine its boundary edges. All derived edges retain the condition. |
| 7 | If the turn-six result differs | Can we trace what happens when we tag the hot face of a plate? I expected this result — only that face receives the hot condition. | Record the discrepancy and retry the same steps after the fix. Confirm that only that face receives the hot condition. |
| 8 | All derived edges retain the condition | Next I want to rotate the mesh with its labels. | Rotate the mesh with its labels. The condition stays on the intended physical face. |
| 9 | The condition stays on the intended physical face | Can we compare the turn-five example with what happens when we rotate the mesh with its labels? I want to be able to repeat both on the next build. | On the earlier fixture, repeat the turn-five check. Compare node groups, units and material regions. Then use the newer fixture to rotate the mesh with its labels and confirm that the condition stays on the intended physical face. |
| 10 | Both the earlier workflow and the turn-eight case pass | Give me a mesh view identifying every refined edge on the hot boundary. | Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — only that face receives the hot condition, all derived edges retain the condition, and the condition stays on the intended physical face. |

### 49.3 Transient response

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | I want to see what happens just after one end heats up. | Step the boundary temperature, record interior probes and repeat at half the time step. Check convergence and energy balance under the chosen model. |
| 2 | If the opening check passes | Plot temperatures at two interior probes. | Compare the order and timing of their responses. |
| 2 | If a finer time step changes the curve drastically | Compare solutions at identical physical times. | Sample the same probes at matched times over successive step halvings. |
| 3 | The two probes respond as expected | Refine the time step around a boundary change. | Inspect convergence at matched physical times. |
| 4 | Estimates settle at matched physical times | Let me use a heat pulse rather than a permanent step. | Compare energy added during and after the pulse. |
| 5 | The heat pulse has the intended duration | Resume a transient run at a saved time. | Compare the subsequent probe curves with continuous integration. |
| 6 | The turn-five check passes | Can I compare cooling at two time steps? | Cool a uniform body under identical boundary conditions. Temperature decreases toward ambient. |
| 7 | Temperature decreases toward ambient | Can we halve the time step? | Halve the time step. The measured curve approaches a consistent result. |
| 7 | If the turn-six result differs | Can we trace what happens when we cool a uniform body under identical boundary conditions? I expected this result — temperature decreases toward ambient. | Repeat the turn-six test from its starting state. Confirm that temperature decreases toward ambient. |
| 8 | The measured curve approaches a consistent result | I’d also like to compare at equal physical times. | Compare at equal physical times. Differences shrink with refinement for the test problem. |
| 9 | Differences shrink with refinement for the test problem | Can we keep a regression case for what happens when we compare at equal physical times? I’d like it exercised alongside the opening example. | On the earlier fixture, repeat the turn-one check. Step the boundary temperature, record interior probes and repeat at half the time step. Check convergence and energy balance under the chosen model. Then use the newer fixture to compare at equal physical times and confirm that differences shrink with refinement for the test problem. |
| 10 | Both the earlier workflow and the turn-eight case pass | Plot the two time-step solutions at the same physical sample times. | Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — temperature decreases toward ambient, the measured curve approaches a consistent result, and differences shrink with refinement for the test problem. |

### 49.4 Flux and solver diagnostics

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help me distinguish a meaningful heat flow from a bad solve. | Inspect flux through the ends of a uniform steady bar. Compare integrated end fluxes on a steady bar against each other with outward normals. |
| 2 | If the opening check passes | Integrate heat flow across an entire named edge. | Compare with conductivity times area times gradient. |
| 2 | If heat flow appears to leave both ends of a steady bar | Show the normal direction and sign at each edge. | Verify the two signed integrated end fluxes cancel within tolerance. |
| 3 | Integrated edge flux matches the reference | Reverse the boundary normals in the display. | Verify reported sign changes while magnitudes agree. |
| 4 | The sign convention is clear | Show a residual that tells me when iteration stalled. | Limit solver iterations and inspect residual history. |
| 5 | A stalled solve exposes its residual | Compare two solver tolerances. | Check temperature and flux differences against the recorded residuals. |
| 6 | The turn-five check passes | Can we balance input and output heat? | Solve a source-free insulated-sided bar. Signed end fluxes sum near zero. |
| 7 | Signed end fluxes sum near zero | Now I’d like to add a uniform internal source. | Add a uniform internal source. Net outward heat matches generated power. |
| 7 | If the turn-six result differs | Can we trace what happens when we solve a source-free insulated-sided bar? I expected this result — signed end fluxes sum near zero. | Capture the failing case, then repeat it once after the change. Confirm that signed end fluxes sum near zero. |
| 8 | Net outward heat matches generated power | Now help me tighten solver tolerance. | Tighten solver tolerance. Residuals and imbalance can be compared. |
| 9 | Residuals and imbalance can be compared | Can we keep the turn-three example working when we tighten solver tolerance? Give me a repeatable check for both. | On the earlier fixture, repeat the turn-three check. Verify reported sign changes while magnitudes agree. Then use the newer fixture to tighten solver tolerance and confirm that residuals and imbalance can be compared. |
| 10 | Both the earlier workflow and the turn-eight case pass | Give me a signed flux budget alongside generated power. | Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — signed end fluxes sum near zero, net outward heat matches generated power, and residuals and imbalance can be compared. |

### 49.5 Materials and mesh

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help me decide whether this apparent hot spot is real or a coarse-mesh artifact. | Join two materials with known conductivities. Compare interface temperature, continuity of heat flux, and convergence under mesh refinement. |
| 2 | If the opening check passes | Refine near the material interface only. | Compare interface temperature across successive meshes. |
| 2 | If interface flux changes sign unexpectedly | Inspect the material assignment and normal on both sides. | Compare signed flux using a common direction with the two-material reference. |
| 3 | The interface estimate converges | Keep conductivity labels attached when remeshing. | Inspect both sides of the interface after refinement. |
| 4 | Material tags stay on the right side | Show a convergence table at the same physical probe. | Compare samples at matched coordinates, independent of node IDs. |
| 5 | Probe measurements use identical physical positions | Export an independently checkable result. | Recompute the two-material steady flux from lengths and conductivities. |
| 6 | The turn-five check passes | Can a material interface change gradient? | Join two conductivities in series. Steady flux is continuous across their shared face. |
| 7 | Steady flux is continuous across their shared face | What happens if we swap their conductivities? | Swap their conductivities. The steeper gradient moves to the lower conductivity region. |
| 7 | If the turn-six result differs | Can we trace what happens when we join two conductivities in series? I expected this result — steady flux is continuous across their shared face. | Keep the original input and rerun the smallest failing step after the repair. Confirm that steady flux is continuous across their shared face. |
| 8 | The steeper gradient moves to the lower conductivity region | Can we refine around the interface? | Refine around the interface. Temperature remains continuous under ideal contact. |
| 9 | Temperature remains continuous under ideal contact | Let’s keep a regression for the turn-four change alongside this case. It should catch a change where we refine around the interface and lose the expected result. | On the earlier fixture, repeat the turn-four check. Compare samples at matched coordinates, independent of node IDs. Then use the newer fixture to refine around the interface and confirm that temperature remains continuous under ideal contact. |
| 10 | Both the earlier workflow and the turn-eight case pass | Show the matched interface flux and the two material gradients. | Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — steady flux is continuous across their shared face, the steeper gradient moves to the lower conductivity region, and temperature remains continuous under ideal contact. |

### 49.6 Convection boundaries

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help me model a warm solid losing heat to its surroundings. | Apply convection to a uniform test surface. Integrated flux follows the stated coefficient and temperature difference. |
| 2 | Integrated flux follows the stated coefficient and temperature difference | Vary the ambient temperature. | Cross the surface temperature. Heat-flow direction reverses. |
| 2 | If cooling heats the bar | Show outward normal and temperature difference. | Check the sign on a surface above ambient. |
| 3 | Heat-flow direction reverses | Combine fixed and convective boundaries. | Inspect the steady bar. Its analytical end balance closes. |
| 4 | Its analytical end balance closes | Allow time-varying ambient conditions. | Step the ambient value. The applied change occurs at its recorded time. |
| 5 | The applied change occurs at its recorded time | Export boundary balances. | Recalculate representative convection terms from the report. |
| 6 | The turn-five check passes | Can convection approach an insulated limit? | Set a positive convection coefficient. Surface heat transfer follows its temperature difference. |
| 7 | Surface heat transfer follows its temperature difference | Help me reduce the coefficient toward zero. | Reduce the coefficient toward zero. Convective flux approaches zero. |
| 7 | If the turn-six result differs | Can we trace what happens when we set a positive convection coefficient? I expected this result — surface heat transfer follows its temperature difference. | Record the discrepancy and retry the same steps after the fix. Confirm that surface heat transfer follows its temperature difference. |
| 8 | Convective flux approaches zero | Next I want to reverse the ambient temperature difference. | Reverse the ambient temperature difference. Convective heat-flow direction reverses. |
| 9 | Convective heat-flow direction reverses | Can we compare the turn-five example with what happens when we reverse the ambient temperature difference? I want to be able to repeat both on the next build. | On the earlier fixture, repeat the turn-five check. Recalculate representative convection terms from the report. Then use the newer fixture to reverse the ambient temperature difference and confirm that convective heat-flow direction reverses. |
| 10 | Both the earlier workflow and the turn-eight case pass | Give me a convection plot approaching the insulated case. | Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — surface heat transfer follows its temperature difference, convective flux approaches zero, and convective heat-flow direction reverses. |

### 49.7 Anisotropic materials

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help me compare heat flow along and across a material’s grain. | Solve two aligned bar tests. Conductance follows the selected principal direction. |
| 2 | Conductance follows the selected principal direction | Rotate the material through an intermediate angle. | Inspect flux components. They match the transformed tensor. |
| 2 | If rotating the material has no effect | Show the conductivity tensor in world axes. | Compare 0-degree and 90-degree orientations. |
| 3 | They match the transformed tensor | Assign separate local axes by region. | Compare neighboring elements. Each uses its own orientation. |
| 4 | Each uses its own orientation | Reject an invalid conductivity tensor. | Supply an unsuitable test tensor. The diagnostic identifies the material. |
| 5 | The diagnostic identifies the material | Reopen the material model. | Verify principal values, orientation and computed directional flux. |
| 6 | The turn-five check passes | Can I rotate only the material axes? | Apply an off-axis gradient to an anisotropic plate. Heat flux follows the tensor model. |
| 7 | Heat flux follows the tensor model | Can we rotate the principal axes ninety degrees? | Rotate the principal axes ninety degrees. The directional response changes. |
| 7 | If the turn-six result differs | Can we trace what happens when we apply an off-axis gradient to an anisotropic plate? I expected this result — heat flux follows the tensor model. | Repeat the turn-six test from its starting state. Confirm that heat flux follows the tensor model. |
| 8 | The directional response changes | I’d also like to make conductivity isotropic. | Make conductivity isotropic. Rotating the axes leaves flux unchanged. |
| 9 | Rotating the axes leaves flux unchanged | Can we keep a regression case for what happens when we make conductivity isotropic? I’d like it exercised alongside the opening example. | On the earlier fixture, repeat the turn-one check. Solve two aligned bar tests. Conductance follows the selected principal direction. Then use the newer fixture to make conductivity isotropic and confirm that rotating the axes leaves flux unchanged. |
| 10 | Both the earlier workflow and the turn-eight case pass | Give me flux arrows before and after rotating the material axes. | Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — heat flux follows the tensor model, the directional response changes, and rotating the axes leaves flux unchanged. |

### 49.8 Internal heat sources

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help me study temperature rise from heat generated inside a part. | Heat an insulated transient bar uniformly. Its mean temperature rise follows the supplied energy and heat capacity. |
| 2 | Its mean temperature rise follows the supplied energy and heat capacity | Heat a selected region only. | Probe inside and outside. The initial local response differs. |
| 2 | If energy rises with mesh density | Integrate heating over element volumes. | Compare total input for coarse and fine meshes. |
| 3 | The initial local response differs | Switch the source off halfway. | Compare total injected energy. It stops increasing at the cutoff. |
| 4 | It stops increasing at the cutoff | Add a temperature-dependent source. | Inspect iteration residuals. Convergence or failure is visible. |
| 5 | Convergence or failure is visible | Export an energy account. | Reconcile source input, boundary losses and stored energy. |
| 6 | The turn-five check passes | Let me conserve power when the heater size changes. | Apply a fixed total power to a small patch. Integrated source equals the specified watts. |
| 7 | Integrated source equals the specified watts | Now I’d like to double the patch area at fixed total power. | Double the patch area at fixed total power. Source density halves. |
| 7 | If the turn-six result differs | Can we trace what happens when we apply a fixed total power to a small patch? I expected this result — integrated source equals the specified watts. | Capture the failing case, then repeat it once after the change. Confirm that integrated source equals the specified watts. |
| 8 | Source density halves | Now help me disable the source. | Disable the source. The added generation term falls to zero. |
| 9 | The added generation term falls to zero | Can we keep the turn-three example working when we disable the source? Give me a repeatable check for both. | On the earlier fixture, repeat the turn-three check. Compare total injected energy. It stops increasing at the cutoff. Then use the newer fixture to disable the source and confirm that the added generation term falls to zero. |
| 10 | Both the earlier workflow and the turn-eight case pass | Show the integrated heater power beside the two source densities. | Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — integrated source equals the specified watts, source density halves, and the added generation term falls to zero. |

### 49.9 Adaptive meshing

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help me spend resolution where the heat solution changes most sharply. | Solve a corner-gradient fixture. Refinement concentrates near the high-error region. |
| 2 | Refinement concentrates near the high-error region | Set a global error target. | Refine through several rounds. Estimator and true reference error are visible. |
| 2 | If the mesh refines nearly uniform areas | Show the error indicator by element. | Compare a constant-gradient bar with a steep-gradient fixture. |
| 3 | Estimator and true reference error are visible | Preserve named boundaries during refinement. | Inspect tags. Boundary lengths and conditions survive. |
| 4 | Boundary lengths and conditions survive | Limit element growth. | Set a cell budget. The stop reason distinguishes budget from convergence. |
| 5 | The stop reason distinguishes budget from convergence | Compare with uniform refinement. | Match budgets and measure probe error against a fine reference. |
| 6 | The turn-five check passes | Can refinement focus on a hot corner? | Solve a plate with a localized gradient. Refinement identifies the affected region. |
| 7 | Refinement identifies the affected region | What happens if we limit the refinement budget? | Limit the refinement budget. Added cells stay within the budget. |
| 7 | If the turn-six result differs | Can we trace what happens when we solve a plate with a localized gradient? I expected this result — refinement identifies the affected region. | Keep the original input and rerun the smallest failing step after the repair. Confirm that refinement identifies the affected region. |
| 8 | Added cells stay within the budget | Can we compare a remote smooth probe? | Compare a remote smooth probe. Its temperature stays consistent across refinements within the chosen tolerance. |
| 9 | Its temperature stays consistent across refinements within the chosen tolerance | Let’s keep a regression for the turn-four change alongside this case. It should catch a change where we compare a remote smooth probe and lose the expected result. | On the earlier fixture, repeat the turn-four check. Set a cell budget. The stop reason distinguishes budget from convergence. Then use the newer fixture to compare a remote smooth probe and confirm that its temperature stays consistent across refinements within the chosen tolerance. |
| 10 | Both the earlier workflow and the turn-eight case pass | Give me refinement maps and the remote probe error at each budget. | Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — refinement identifies the affected region, added cells stay within the budget, and its temperature stays consistent across refinements within the chosen tolerance. |

### 49.10 Inverse heat estimation

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help me infer a material parameter from a synthetic temperature experiment. | Generate observations with a known conductivity. Fitting from a nearby guess approaches the reference. |
| 2 | Fitting from a nearby guess approaches the reference | Weight sensors by uncertainty. | Increase one sensor’s variance. Its influence decreases. |
| 2 | If different units yield implausible estimates | Show observation units and parameter scaling. | Repeat the same fixture in equivalent units. |
| 3 | Its influence decreases | Hold back one probe. | Fit with the remaining sensors. The held-out error is reported separately. |
| 4 | The held-out error is reported separately | Inspect weak identifiability. | Fit two correlated parameters. Ambiguity is visible in sensitivity or residual maps. |
| 5 | Ambiguity is visible in sensitivity or residual maps | Reproduce the estimate. | Reload observations, mesh, bounds and initial guess and compare fitted values. |
| 6 | The turn-five check passes | Can I tell weakly determined parameters apart? | Fit two parameters to one steady temperature. The fit exposes ambiguous sensitivity. |
| 7 | The fit exposes ambiguous sensitivity | Help me add an independent transient measurement. | Add an independent transient measurement. The sensitivity information changes. |
| 7 | If the turn-six result differs | Can we trace what happens when we fit two parameters to one steady temperature? I expected this result — the fit exposes ambiguous sensitivity. | Record the discrepancy and retry the same steps after the fix. Confirm that the fit exposes ambiguous sensitivity. |
| 8 | The sensitivity information changes | Next I want to remove the second measurement. | Remove the second measurement. The original ambiguity is visible again. |
| 9 | The original ambiguity is visible again | Can we compare the turn-five example with what happens when we remove the second measurement? I want to be able to repeat both on the next build. | On the earlier fixture, repeat the turn-five check. Reload observations, mesh, bounds and initial guess and compare fitted values. Then use the newer fixture to remove the second measurement and confirm that the original ambiguity is visible again. |
| 10 | Both the earlier workflow and the turn-eight case pass | Plot the parameter ambiguity with one measurement and with two. | Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — the fit exposes ambiguous sensitivity, the sensitivity information changes, and the original ambiguity is visible again. |

## 50. Robot simulation and replay workbench

A robotics developer tests a simulated warehouse rover and inspects the moment a controller makes a wrong turn.

**Engineering depth.** Sensor models, wheel dynamics, coordinate frames, asynchronous clocks, and replay determinism shape the result.

**Milestones** — [Motion and sensors](#501-motion-and-sensors) · [Maps and coordinate frames](#502-maps-and-coordinate-frames) · [Different clocks](#503-different-clocks) · [Scenario authoring](#504-scenario-authoring) · [Repeat a failure](#505-repeat-a-failure) · [Odometry estimation](#506-odometry-estimation) · [Range-based mapping](#507-range-based-mapping) · [Local navigation](#508-local-navigation) · [Sensor fault experiments](#509-sensor-fault-experiments) · [Fleet coordination](#5010-fleet-coordination)

### 50.1 Motion and sensors

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Let me drive a virtual two-wheel rover past a wall and see what its sensors think happened. | Drive a straight segment then rotate in place. Compare ideal pose, wheel distances and simulated range with known scene geometry. |
| 2 | If the opening check passes | Let me drive one repeatable straight segment. | Compare ideal displacement to wheel travel. |
| 2 | If a straight command rotates the rover | Show each wheel’s sign, travel and unit conversion. | Run equal wheel distances and compare heading and center displacement. |
| 3 | Straight travel matches wheel distances | Turn in place and inspect both wheel signs. | Verify heading change and near-zero center translation. |
| 4 | Turning in place leaves the center fixed | Show the range ray that produced a reading. | Compare its endpoint with a wall at a known pose. |
| 5 | The range endpoint matches scene geometry | Reset and replay the same command sequence. | Compare pose and ideal sensor samples at fixed ticks. |
| 6 | The turn-five check passes | Can a simulated rover drive a square? | Command four equal legs and quarter turns. Ground-truth pose approaches its start. |
| 7 | Ground-truth pose approaches its start | Help me double one leg. | Double one leg. The final displacement changes in its expected direction. |
| 7 | If the turn-six result differs | Can we trace what happens when we command four equal legs and quarter turns? I expected this result — ground-truth pose approaches its start. | Record the discrepancy and retry the same steps after the fix. Confirm that ground-truth pose approaches its start. |
| 8 | The final displacement changes in its expected direction | Next I want to reset the world and replay. | Reset the world and replay. The same commanded path repeats. |
| 9 | The same commanded path repeats | Can we compare the turn-five example with what happens when we reset the world and replay? I want to be able to repeat both on the next build. | On the earlier fixture, repeat the turn-five check. Compare pose and ideal sensor samples at fixed ticks. Then use the newer fixture to reset the world and replay and confirm that the same commanded path repeats. |
| 10 | Both the earlier workflow and the turn-eight case pass | Give me a ground-truth overlay of the two square-route runs. | Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — ground-truth pose approaches its start, the final displacement changes in its expected direction, and the same commanded path repeats. |

### 50.2 Maps and coordinate frames

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help me tell whether a strange reading comes from the map or the sensor placement. | Mount a range sensor at a known offset on a simulated rover. Compare the ray origin and wall intersection with a hand-calculated pose and mounting offset. |
| 2 | If the opening check passes | Draw the sensor axes alongside the rover axes. | Compare orientation at a 90-degree rover heading. |
| 2 | If the range ray points away from the wall | Trace the sensor-to-rover and rover-to-map transforms. | Check the ray at zero heading and again after a quarter turn. |
| 3 | Both frame orientations are clear | Move the sensor forward without moving the rover. | Measure the expected change in wall distance. |
| 4 | Moving the sensor changes the range predictably | Flag a sensor attached to a missing frame. | Break the frame reference and inspect its diagnostic. |
| 5 | A broken frame chain is identified | Save and reload the calibration. | Compare composed transforms and the known wall reading. |
| 6 | The turn-five check passes | Let me inspect a sensor mounted off center. | Place a range sensor ahead of the rover origin. Its obstacle distance reflects that offset. |
| 7 | Its obstacle distance reflects that offset | Can we rotate the rover in place? | Rotate the rover in place. The sensor origin moves around the base. |
| 7 | If the turn-six result differs | Can we trace what happens when we place a range sensor ahead of the rover origin? I expected this result — its obstacle distance reflects that offset. | Repeat the turn-six test from its starting state. Confirm that its obstacle distance reflects that offset. |
| 8 | The sensor origin moves around the base | I’d also like to reset the mounting offset. | Reset the mounting offset. A centered sensor stays at the rotation center. |
| 9 | A centered sensor stays at the rotation center | Can we keep a regression case for what happens when we reset the mounting offset? I’d like it exercised alongside the opening example. | On the earlier fixture, repeat the turn-one check. Mount a range sensor at a known offset on a simulated rover. Compare the ray origin and wall intersection with a hand-calculated pose and mounting offset. Then use the newer fixture to reset the mounting offset and confirm that a centered sensor stays at the rotation center. |
| 10 | Both the earlier workflow and the turn-eight case pass | Show me the range origin and rover origin through the same turn. | Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — its obstacle distance reflects that offset, the sensor origin moves around the base, and a centered sensor stays at the rotation center. |

### 50.3 Different clocks

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | My controller and sensor tick at different rates. Help me understand the lag. | Simulate a 20 Hz sensor and 50 Hz controller. Inspect timestamps, sample age and behavior when one sample arrives late. |
| 2 | If the opening check passes | Show sample time and delivery time separately. | Delay one sample and inspect both timestamps. |
| 2 | If a controller uses a reading from the future | Expose capture time, arrival time and update time together. | Delay a known sample and verify which update first consumes it. |
| 3 | Capture and arrival timestamps are distinct | Tell me which measurement each control action used. | Trace a 50 Hz update to the last available 20 Hz sample. |
| 4 | Actions use the latest available measurement | Try dropping a sample entirely. | Inspect sample age and the controller’s declared fallback. |
| 5 | A dropped sample exposes the fallback behavior | Replay the mixed-clock run with a different rendering rate. | Compare simulated timestamps and control outputs. |
| 6 | The turn-five check passes | Can I align a late sensor message? | Deliver one measurement after its observation time. Both timestamps remain visible. |
| 7 | Both timestamps remain visible | Now I’d like to reorder arriving measurements. | Reorder arriving measurements. Recorded observation times remain attached to the correct readings. |
| 7 | If the turn-six result differs | Can we trace what happens when we deliver one measurement after its observation time? I expected this result — both timestamps remain visible. | Capture the failing case, then repeat it once after the change. Confirm that both timestamps remain visible. |
| 8 | Recorded observation times remain attached to the correct readings | Now help me replay at another simulation speed. | Replay at another simulation speed. Simulated time offsets stay equivalent. |
| 9 | Simulated time offsets stay equivalent | Can we keep the turn-three example working when we replay at another simulation speed? Give me a repeatable check for both. | On the earlier fixture, repeat the turn-three check. Trace a 50 Hz update to the last available 20 Hz sample. Then use the newer fixture to replay at another simulation speed and confirm that simulated time offsets stay equivalent. |
| 10 | Both the earlier workflow and the turn-eight case pass | Give me a time trace separating observation, arrival and replay time. | Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — both timestamps remain visible, recorded observation times remain attached to the correct readings, and simulated time offsets stay equivalent. |

### 50.4 Scenario authoring

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | I want to rehearse a repeatable obstacle encounter in a virtual warehouse. | Place a moving box on a timed path across the rover’s route. Replay twice and compare box and rover poses at the specified crossing time. |
| 2 | If the opening check passes | Scrub the scene to just before the crossing. | Compare rover and box poses against their recorded paths. |
| 2 | If the obstacle appears at a different time on replay | Use scenario time for the moving box’s trajectory. | Compare its pose at the same simulated timestamps across two render rates. |
| 3 | The encounter scrubs to the intended time | Vary one obstacle parameter without editing the base scenario. | Compare both setups and their first differing event. |
| 4 | A variant changes only one parameter | Make a contact easy to inspect. | Step through the contact and compare geometry and event time. |
| 5 | The contact can be inspected at its precise time | Share the scenario with its random seed. | Reopen elsewhere and compare obstacle poses and sensor samples. |
| 6 | The turn-five check passes | Let me parameterize one obstacle in a scenario. | Start with a marked obstacle pose. The fixture reloads at that pose. |
| 7 | The fixture reloads at that pose | What happens if we override just its lateral offset? | Override just its lateral offset. The rover start stays fixed. |
| 7 | If the turn-six result differs | Can we trace what happens when we start with a marked obstacle pose? I expected this result — the fixture reloads at that pose. | Keep the original input and rerun the smallest failing step after the repair. Confirm that the fixture reloads at that pose. |
| 8 | The rover start stays fixed | Can we remove the override? | Remove the override. The original obstacle pose returns. |
| 9 | The original obstacle pose returns | Let’s keep a regression for the turn-four change alongside this case. It should catch a change where we remove the override and lose the expected result. | On the earlier fixture, repeat the turn-four check. Step through the contact and compare geometry and event time. Then use the newer fixture to remove the override and confirm that the original obstacle pose returns. |
| 10 | Both the earlier workflow and the turn-eight case pass | Save a scenario diff that changes just the obstacle’s lateral offset. | Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — the fixture reloads at that pose, the rover start stays fixed, and the original obstacle pose returns. |

### 50.5 Repeat a failure

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | I want to replay the same wrong turn after I change the controller. | Save a seeded scenario and input log. Repeat the original controller run, compare state checkpoints, then run the revision and locate the first divergence. |
| 2 | If the opening check passes | Record the exact inputs around the wrong turn. | Match a selected controller update with its commands and sensor timestamps. |
| 2 | If the old controller cannot reproduce its own failure | Identify the first mismatching input or state after the checkpoint. | Replay the unchanged controller and compare pose, timing and sensor sequence before testing a revision. |
| 3 | The relevant inputs are identifiable | Compare two controller revisions from the same checkpoint. | Inspect both states immediately before and after divergence. |
| 4 | Both controllers start at the same checkpoint | Warn me if the replay references a different map. | Change a landmark and inspect compatibility reporting. |
| 5 | Replays detect the wrong map revision | Package a short reproducible incident. | Replay the minimal interval from its checkpoint and compare final pose and event sequence. |
| 6 | The turn-five check passes | Can I save the state just before a missed turn? | Bookmark the approach to a simulated corner. The state includes pose and input history. |
| 7 | The state includes pose and input history | Help me replay the original commands. | Replay the original commands. The miss occurs at the same simulation tick. |
| 7 | If the turn-six result differs | Can we trace what happens when we bookmark the approach to a simulated corner? I expected this result — the state includes pose and input history. | Record the discrepancy and retry the same steps after the fix. Confirm that the state includes pose and input history. |
| 8 | The miss occurs at the same simulation tick | Next I want to change one steering input. | Change one steering input. The first divergent pose is identifiable. |
| 9 | The first divergent pose is identifiable | Can we compare the turn-five example with what happens when we change one steering input? I want to be able to repeat both on the next build. | On the earlier fixture, repeat the turn-five check. Replay the minimal interval from its checkpoint and compare final pose and event sequence. Then use the newer fixture to change one steering input and confirm that the first divergent pose is identifiable. |
| 10 | Both the earlier workflow and the turn-eight case pass | Give me aligned replays marking the first pose changed by steering. | Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — the state includes pose and input history, the miss occurs at the same simulation tick, and the first divergent pose is identifiable. |

### 50.6 Odometry estimation

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help me estimate where the rover thinks it is using only wheel readings. | Drive a known square path. Estimated pose and ground truth can be compared at every corner. |
| 2 | Estimated pose and ground truth can be compared at every corner | Introduce wheel slip. | Compare truth and odometry. Drift grows on the slipped segment. |
| 2 | If heading error appears on straight travel | Show wheel units and track width. | Compare equal wheel motion with a stationary turn. |
| 3 | Drift grows on the slipped segment | Calibrate one wheel scale. | Fit a known straight run. Held-out distance error changes measurably. |
| 4 | Held-out distance error changes measurably | Reset the estimate without moving the robot. | Inspect both frames. Only the estimated pose changes. |
| 5 | Only the estimated pose changes | Export an odometry log. | Recompute one path segment from ticks and calibration. |
| 6 | The turn-five check passes | Can wheel size bias show up on a straight run? | Increase the assumed wheel diameter. Estimated distance shifts relative to ground truth. |
| 7 | Estimated distance shifts relative to ground truth | Can we reverse the same distance? | Reverse the same distance. Signed odometry reverses. |
| 7 | If the turn-six result differs | Can we trace what happens when we increase the assumed wheel diameter? I expected this result — estimated distance shifts relative to ground truth. | Repeat the turn-six test from its starting state. Confirm that estimated distance shifts relative to ground truth. |
| 8 | Signed odometry reverses | I’d also like to restore the calibrated diameter. | Restore the calibrated diameter. Straight-line error returns to its baseline. |
| 9 | Straight-line error returns to its baseline | Can we keep a regression case for what happens when we restore the calibrated diameter? I’d like it exercised alongside the opening example. | On the earlier fixture, repeat the turn-one check. Drive a known square path. Estimated pose and ground truth can be compared at every corner. Then use the newer fixture to restore the calibrated diameter and confirm that straight-line error returns to its baseline. |
| 10 | Both the earlier workflow and the turn-eight case pass | Plot estimated and ground-truth travel for the biased and calibrated wheels. | Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — estimated distance shifts relative to ground truth, signed odometry reverses, and straight-line error returns to its baseline. |

### 50.7 Range-based mapping

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Let the rover build a map of its simulated surroundings. | Scan a rectangular room. Occupied boundaries appear at the known walls. |
| 2 | Occupied boundaries appear at the known walls | Represent unknown space separately. | Inspect unvisited cells. They differ from observed free space. |
| 2 | If walls appear doubled | Trace the sensor transform and scan timestamp. | Map one stationary scan and one moving scan independently. |
| 3 | They differ from observed free space | Combine repeated observations. | Rescan one wall. Confidence follows the documented update rule. |
| 4 | Confidence follows the documented update rule | Filter an out-of-range return. | Inject one missing hit. No phantom obstacle appears. |
| 5 | No phantom obstacle appears | Save a map with its coordinate frame. | Reopen and compare wall positions and grid origin. |
| 6 | The turn-five check passes | Can I distinguish an unseen cell from free space? | Cast a beam toward a synthetic wall. Cells before the hit gain free evidence. |
| 7 | Cells before the hit gain free evidence | Now I’d like to inspect cells behind the wall. | Inspect cells behind the wall. Unseen cells retain their prior state. |
| 7 | If the turn-six result differs | Can we trace what happens when we cast a beam toward a synthetic wall? I expected this result — cells before the hit gain free evidence. | Capture the failing case, then repeat it once after the change. Confirm that cells before the hit gain free evidence. |
| 8 | Unseen cells retain their prior state | Now help me remove the wall and rescan. | Remove the wall and rescan. Previously occluded cells receive new evidence. |
| 9 | Previously occluded cells receive new evidence | Can we keep the turn-three example working when we remove the wall and rescan? Give me a repeatable check for both. | On the earlier fixture, repeat the turn-three check. Rescan one wall. Confidence follows the documented update rule. Then use the newer fixture to remove the wall and rescan and confirm that previously occluded cells receive new evidence. |
| 10 | Both the earlier workflow and the turn-eight case pass | Give me a map legend and ray example distinguishing unseen from free space. | Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — cells before the hit gain free evidence, unseen cells retain their prior state, and previously occluded cells receive new evidence. |

### 50.8 Local navigation

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help the simulated rover reach a goal without clipping the shelves. | Plan between two clear waypoints. The route stays inside free space under the rover footprint. |
| 2 | The route stays inside free space under the rover footprint | Replan around a moved box. | Block a route. The revised path remains valid. |
| 2 | If the center clears a corner but the wheel clips | Show the inflated obstacle boundary. | Test a passage just below and above the clearance limit. |
| 3 | The revised path remains valid | Handle an unreachable goal. | Close the corridor. The rover reports failure without driving through obstacles. |
| 4 | The rover reports failure without driving through obstacles | Tune the turn near a tight doorway. | Compare commanded and actual motion. Clearance is measurable. |
| 5 | Clearance is measurable | Replay a delivery route. | Compare arrival tolerance, collision count and path length. |
| 6 | The turn-five check passes | Can a route recover when a simulated doorway closes? | Close a door on a planned path. The planner marks that path unusable. |
| 7 | The planner marks that path unusable | What happens if we open an alternate route? | Open an alternate route. A valid path uses the opening. |
| 7 | If the turn-six result differs | Can we trace what happens when we close a door on a planned path? I expected this result — the planner marks that path unusable. | Keep the original input and rerun the smallest failing step after the repair. Confirm that the planner marks that path unusable. |
| 8 | A valid path uses the opening | Can we restore the original map? | Restore the original map. The original doorway becomes traversable again. |
| 9 | The original doorway becomes traversable again | Let’s keep a regression for the turn-four change alongside this case. It should catch a change where we restore the original map and lose the expected result. | On the earlier fixture, repeat the turn-four check. Compare commanded and actual motion. Clearance is measurable. Then use the newer fixture to restore the original map and confirm that the original doorway becomes traversable again. |
| 10 | Both the earlier workflow and the turn-eight case pass | Save the blocked-door route and its replacement with the map revision. | Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — the planner marks that path unusable, a valid path uses the opening, and the original doorway becomes traversable again. |

### 50.9 Sensor fault experiments

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help me understand how a controller reacts when a simulated sensor becomes unreliable. | Inject a timed range dropout. The controller’s response aligns with the fault window. |
| 2 | The controller’s response aligns with the fault window | Try a gradual bias. | Increase it over time. Logged measurement error follows the specified ramp. |
| 2 | If a fault persists after its window | Show the injection schedule beside raw readings. | Compare samples immediately before, during and after the event. |
| 3 | Logged measurement error follows the specified ramp | Separate noise from delay. | Run two isolated scenarios. Each changes only its assigned property. |
| 4 | Each changes only its assigned property | Test a recovery policy. | Restore normal readings. The controller resumes according to its stated condition. |
| 5 | The controller resumes according to its stated condition | Share the fault replay. | Reproduce the injected samples and resulting fallback decisions from a seed. |
| 6 | The turn-five check passes | Can I distinguish a stuck sensor from a stationary rover? | Freeze a range reading while the simulated rover moves. The fault trace shows motion alongside constant range. |
| 7 | The fault trace shows motion alongside constant range | Help me stop the rover with a healthy sensor. | Stop the rover with a healthy sensor. A constant reading is physically consistent. |
| 7 | If the turn-six result differs | Can we trace what happens when we freeze a range reading while the simulated rover moves? I expected this result — the fault trace shows motion alongside constant range. | Record the discrepancy and retry the same steps after the fix. Confirm that the fault trace shows motion alongside constant range. |
| 8 | A constant reading is physically consistent | Next I want to clear the injected fault. | Clear the injected fault. Readings respond to the moving rover again. |
| 9 | Readings respond to the moving rover again | Can we compare the turn-five example with what happens when we clear the injected fault? I want to be able to repeat both on the next build. | On the earlier fixture, repeat the turn-five check. Reproduce the injected samples and resulting fallback decisions from a seed. Then use the newer fixture to clear the injected fault and confirm that readings respond to the moving rover again. |
| 10 | Both the earlier workflow and the turn-eight case pass | Show a fault trace beside a stationary healthy-sensor trace. | Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — the fault trace shows motion alongside constant range, a constant reading is physically consistent, and readings respond to the moving rover again. |

### 50.10 Fleet coordination

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help two simulated warehouse rovers share a narrow crossing. | Send two routes through one intersection. Only one rover occupies the conflict area at a time. |
| 2 | Only one rover occupies the conflict area at a time | Set a fair waiting policy. | Repeat equal-priority arrivals. Waiting time is observable for each rover. |
| 2 | If both rovers enter on the same tick | Show request and reservation ordering. | Replay simultaneous arrivals and inspect both grants. |
| 3 | Waiting time is observable for each rover | Block a reserved path. | Introduce a stalled rover. Reservations release or remain held according to policy. |
| 4 | Reservations release or remain held according to policy | Detect a deadlock. | Create a circular wait. The dependency cycle is identifiable. |
| 5 | The dependency cycle is identifiable | Replay a complete fleet run. | Compare deliveries, wait times, collision events and final poses. |
| 6 | The turn-five check passes | Can two simulated rovers share a narrow aisle? | Send them toward opposite ends of a one-lane aisle. The reservation policy grants compatible occupancy. |
| 7 | The reservation policy grants compatible occupancy | Can we delay the granted rover? | Delay the granted rover. The waiting rover keeps a valid state. |
| 7 | If the turn-six result differs | Can we trace what happens when we send them toward opposite ends of a one-lane aisle? I expected this result — the reservation policy grants compatible occupancy. | Repeat the turn-six test from its starting state. Confirm that the reservation policy grants compatible occupancy. |
| 8 | The waiting rover keeps a valid state | I’d also like to release the aisle. | Release the aisle. Both eventually reach their assigned goals in the test scenario. |
| 9 | Both eventually reach their assigned goals in the test scenario | Can we keep a regression case for what happens when we release the aisle? I’d like it exercised alongside the opening example. | On the earlier fixture, repeat the turn-one check. Send two routes through one intersection. Only one rover occupies the conflict area at a time. Then use the newer fixture to release the aisle and confirm that both eventually reach their assigned goals in the test scenario. |
| 10 | Both the earlier workflow and the turn-eight case pass | Give me an aisle reservation chart for both simulated rovers. | Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — the reservation policy grants compatible occupancy, the waiting rover keeps a valid state, and both eventually reach their assigned goals in the test scenario. |
