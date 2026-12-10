# factory-automation-sandbox — Factory automation sandbox

## Persona

Factory simulation trainer who tests changes on a small, repeatable example before asking for more.

## Stack

- Language: Rust
- Build: cargo build --offline
- Test: cargo test --offline
- Marker: Cargo.toml
- Starter: Start with a Cargo binary with src/main.rs that prints the project name and a local smoke check.

## Product thinking

I work as a factory simulation trainer and need this tool for my local workflow. A player designs factories whose belts, buffers, and machines continue working as the world grows. Throughput, backpressure, event ordering, save compatibility, and simulation speed make a small prototype easy to outgrow.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Material flow** (add) | Let me build a little line where I can see exactly where the parts go. | Count input, buffer, output and material consumed by the recipe. Final exercise: Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — inputs and finished stock reconcile, intermediate stock accumulates, and accumulated material reaches the expected outputs. | Feed ten parts into a converter with a known recipe. | See S1 | None new |
| 2 | **Belts and junctions** (add) | I want to build a bus that feeds several stations fairly. | For alternating routing, ten input IDs should reach two distinct sets of five with no duplicates. Final exercise: Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — its behavior follows the routing rule, distribution resumes from available items, and items do not silently disappear at the junction. | Feed numbered items into a splitter with two open exits. | See S2 | None new |
| 3 | **Bottlenecks** (add) | My line stalls when one output fills. Help me see what is backed up. | Block one branch of a splitter, let a buffer fill, unblock it, and verify conservation and the stated scheduling behavior. Final exercise: Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — output initially exceeds upstream supply, sustained output approaches upstream capacity, and steady-state throughput stays supply-limited. | Block one branch of a splitter, let a buffer fill, unblock it, and verify conservation and the stated scheduling behavior. | See S3 | None new |
| 4 | **Power distribution** (add) | Make the factory react predictably when power is scarce. | Compare delivered and requested power and identify which machine reduced its work. Final exercise: Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — the declared priority determines the shed load, the shed machine can restart, and its production remains independent. | Put two loads on a generator that can power only one at full output. | See S4 | None new |
| 5 | **Persistent large factory** (optimise) | I want to leave a busy factory and come back to the same world. | Replay a fixed number of ticks after reload and compare machine states, item counts, and throughput with an uninterrupted run. Final exercise: Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — remaining work is recorded, its output tick matches uninterrupted simulation, and the completed item remains accounted for. | Save with items in transit. | See S5 | None new |
| 6 | **Recipe planning** (add) | Help me work backward from a desired factory output. | Required raw quantities match hand calculations. Final exercise: Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — both appear in material totals, the required extra production adjusts, and the surplus appears explicitly. | Plan a two-step recipe chain. | See S6 | None new |
| 7 | **Rail freight** (add) | Help me move materials between distant parts of the factory. | Items leave the source and arrive once at the destination. Final exercise: Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — the consist leaves at the allowed time, rejected stock stays at the station, and shipped and received counts reconcile. | Shuttle one labeled load between stations. | See S7 | None new |
| 8 | **Circuit-controlled machinery** (add) | Let me switch production on and off from signals inside the factory. | Production stops at the chosen threshold. Final exercise: Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — the machine follows the declared evaluation order, states are observable per tick, and the next run starts from the documented state. | Wire a stock sensor to a machine. | See S8 | None new |
| 9 | **Blueprint construction** (add) | I want to stamp out a proven line without placing every machine again. | Relative positions and connections match. Final exercise: Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — the input faces its expected direction, belt directions rotate with the footprint, and the preview identifies the conflicting cells. | Copy a small line and place it elsewhere. | See S9 | None new |
| 10 | **Production analytics** (add) | Help me tell whether a factory improvement really raised sustained output. | Counted products match the output buffer change. Final exercise: Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — the chart separates both product streams, reported rates follow its longer interval, and chart totals equal inventory changes plus recorded consumption. | Measure a steady fixture over a fixed interval. | See S10 | None new |

## Session plans

### S1 — Material flow (add)

**Turn-1 intent:** Let me build a little line where I can see exactly where the parts go.

**Fixtures:** Feed ten parts into a converter with a known recipe.

**Hidden checks:** Count input, buffer, output and material consumed by the recipe. Final exercise: Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — inputs and finished stock reconcile, intermediate stock accumulates, and accumulated material reaches the expected outputs.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Show what is inside each buffer. | Pause mid-cycle and reconcile input, in-process and finished items. |
| If an item vanishes inside a machine | Show whether it is buffered, being processed or already consumed. | Reconcile ten labeled inputs and the known recipe at a paused tick. |
| Buffered and in-process items are accounted for | Change one recipe without affecting a neighboring machine. | Check their product types and counts. |
| One machine can use a different recipe | Let a machine wait for its last ingredient. | Provide inputs at different times and inspect consumption. |
| A machine waits for missing ingredients | Replay the line from empty. | Compare inventory after the same number of ticks. |
| The turn-five check passes | Can I follow one batch through two machines? | Feed a counted batch into the line. Inputs and finished stock reconcile. |
| Inputs and finished stock reconcile | Help me stop the second machine. | Stop the second machine. Intermediate stock accumulates. |
| If the turn-six result differs | Can we trace what happens when we feed a counted batch into the line? I expected this result — inputs and finished stock reconcile. | Record the discrepancy and retry the same steps after the fix. Confirm that inputs and finished stock reconcile. |
| Intermediate stock accumulates | Next I want to restart with no new input. | Restart with no new input. Accumulated material reaches the expected outputs. |
| Accumulated material reaches the expected outputs | Can we compare the turn-five example with what happens when we restart with no new input? I want to be able to repeat both on the next build. | On the earlier fixture, repeat the turn-five check. Compare inventory after the same number of ticks. Then use the newer fixture to restart with no new input and confirm that accumulated material reaches the expected outputs. |
| Both the earlier workflow and the turn-eight case pass | Give me a batch balance for the stopped and restarted production line. | Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — inputs and finished stock reconcile, intermediate stock accumulates, and accumulated material reaches the expected outputs. |

### S2 — Belts and junctions (add)

**Turn-1 intent:** I want to build a bus that feeds several stations fairly.

**Fixtures:** Feed numbered items into a splitter with two open exits.

**Hidden checks:** For alternating routing, ten input IDs should reach two distinct sets of five with no duplicates. Final exercise: Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — its behavior follows the routing rule, distribution resumes from available items, and items do not silently disappear at the junction.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Turn a tight belt corner without losing item order. | Compare IDs before and after the bend. |
| If a numbered item arrives twice at a splitter | Trace that item across the handoff to each belt. | Feed a finite sequence and compare unique IDs at both exits. |
| The corner preserves item order | Join two belts and tell me whose turn it is. | Inspect merge order with both continuously supplied. |
| Merged items have a clear ordering rule | Temporarily close one output. | Check routing and backpressure under the selected rule. |
| A blocked output conserves every item | Reopen it while both lines are busy. | Verify total items and the long-run split. |
| The turn-five check passes | Let a splitter feed a blocked branch. | Block one outlet of a two-way splitter. Its behavior follows the routing rule. |
| Its behavior follows the routing rule | Can we unblock the branch? | Unblock the branch. Distribution resumes from available items. |
| If the turn-six result differs | Can we trace what happens when we block one outlet of a two-way splitter? I expected this result — its behavior follows the routing rule. | Repeat the turn-six test from its starting state. Confirm that its behavior follows the routing rule. |
| Distribution resumes from available items | I’d also like to reverse one belt in a copy. | Reverse one belt in a copy. Items do not silently disappear at the junction. |
| Items do not silently disappear at the junction | Can we keep a regression case for what happens when we reverse one belt in a copy? I’d like it exercised alongside the opening example. | On the earlier fixture, repeat the turn-one check. Feed numbered items into a splitter with two open exits. For alternating routing, ten input IDs should reach two distinct sets of five with no duplicates. Then use the newer fixture to reverse one belt in a copy and confirm that items do not silently disappear at the junction. |
| Both the earlier workflow and the turn-eight case pass | Show a splitter trace accounting for items while one outlet is blocked. | Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — its behavior follows the routing rule, distribution resumes from available items, and items do not silently disappear at the junction. |

### S3 — Bottlenecks (add)

**Turn-1 intent:** My line stalls when one output fills. Help me see what is backed up.

**Fixtures:** Block one branch of a splitter, let a buffer fill, unblock it, and verify conservation and the stated scheduling behavior.

**Hidden checks:** Block one branch of a splitter, let a buffer fill, unblock it, and verify conservation and the stated scheduling behavior. Final exercise: Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — output initially exceeds upstream supply, sustained output approaches upstream capacity, and steady-state throughput stays supply-limited.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Trace the jam upstream from the blocked output. | Find the earliest full buffer in the dependency chain. |
| If the jam clears on screen but production stays stalled | Find the first station still waiting on the cleared buffer. | Unblock one exit and inspect production tick by tick. |
| The jam can be traced to its source | Keep another production line running during the jam. | Compare its throughput with a baseline. |
| The independent line keeps producing | Let me relieve the bottleneck by enlarging one buffer. | Measure time to stall and steady-state throughput separately. |
| A bigger buffer changes measurable behavior | Restore the original setup and rerun the blockage. | Check inventory conservation and reproducible restart. |
| The turn-five check passes | Can buffers hide a bottleneck temporarily? | Prefill a downstream buffer. Output initially exceeds upstream supply. |
| Output initially exceeds upstream supply | Now I’d like to run until the buffer empties. | Run until the buffer empties. Sustained output approaches upstream capacity. |
| If the turn-six result differs | Can we trace what happens when we prefill a downstream buffer? I expected this result — output initially exceeds upstream supply. | Capture the failing case, then repeat it once after the change. Confirm that output initially exceeds upstream supply. |
| Sustained output approaches upstream capacity | Now help me double only buffer size. | Double only buffer size. Steady-state throughput stays supply-limited. |
| Steady-state throughput stays supply-limited | Can we keep the turn-three example working when we double only buffer size? Give me a repeatable check for both. | On the earlier fixture, repeat the turn-three check. Compare its throughput with a baseline. Then use the newer fixture to double only buffer size and confirm that steady-state throughput stays supply-limited. |
| Both the earlier workflow and the turn-eight case pass | Plot buffer level and throughput until the upstream limit is visible. | Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — output initially exceeds upstream supply, sustained output approaches upstream capacity, and steady-state throughput stays supply-limited. |

### S4 — Power distribution (add)

**Turn-1 intent:** Make the factory react predictably when power is scarce.

**Fixtures:** Put two loads on a generator that can power only one at full output.

**Hidden checks:** Compare delivered and requested power and identify which machine reduced its work. Final exercise: Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — the declared priority determines the shed load, the shed machine can restart, and its production remains independent.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Show demand and delivered power per machine. | Compare load totals with the generator limit. |
| If the factory produces more than the supply allows | Show power actually delivered during one production cycle. | Compare load energy with the generator output over that interval. |
| Delivered power respects the generator limit | Give an essential machine priority. | Observe production under a fixed shortage. |
| A critical load receives priority | Disconnect one branch mid-cycle. | Check work-in-progress and energy accounting. |
| An outage preserves coherent work in progress | Restore power after an outage. | Compare final inventory with recorded work and consumption. |
| The turn-five check passes | Let one power circuit shed a low-priority load. | Exceed its generation capacity. The declared priority determines the shed load. |
| The declared priority determines the shed load | What happens if we reconnect adequate generation? | Reconnect adequate generation. The shed machine can restart. |
| If the turn-six result differs | Can we trace what happens when we exceed its generation capacity? I expected this result — the declared priority determines the shed load. | Keep the original input and rerun the smallest failing step after the repair. Confirm that the declared priority determines the shed load. |
| The shed machine can restart | Can we isolate a separate circuit? | Isolate a separate circuit. Its production remains independent. |
| Its production remains independent | Let’s keep a regression for the turn-four change alongside this case. It should catch a change where we isolate a separate circuit and lose the expected result. | On the earlier fixture, repeat the turn-four check. Check work-in-progress and energy accounting. Then use the newer fixture to isolate a separate circuit and confirm that its production remains independent. |
| Both the earlier workflow and the turn-eight case pass | Give me a circuit log showing which machine lost power and restarted. | Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — the declared priority determines the shed load, the shed machine can restart, and its production remains independent. |

### S5 — Persistent large factory (optimise)

**Turn-1 intent:** I want to leave a busy factory and come back to the same world.

**Fixtures:** Save with items in transit.

**Hidden checks:** Replay a fixed number of ticks after reload and compare machine states, item counts, and throughput with an uninterrupted run. Final exercise: Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — remaining work is recorded, its output tick matches uninterrupted simulation, and the completed item remains accounted for.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Store items that are already on belts. | Save between two stations and compare item IDs after reload. |
| If reload creates an extra item | Show how in-transit state is represented at the save boundary. | Save during transfer and compare item IDs against a continuous run. |
| In-transit items survive reload | Increase the world size without updating idle machines unnecessarily. | Count scheduled work in active and empty regions. |
| Inactive regions can be skipped | Keep older save data readable after adding a recipe field. | Load a minimal previous-format fixture. |
| The older save can be loaded | Run resumed and uninterrupted factories side by side. | Compare inventory, event order and per-machine output over fixed ticks. |
| The turn-five check passes | Can I resume a factory mid-recipe? | Save a machine halfway through its cycle. Remaining work is recorded. |
| Remaining work is recorded | Help me advance a fixed number of ticks after reload. | Advance a fixed number of ticks after reload. Its output tick matches uninterrupted simulation. |
| If the turn-six result differs | Can we trace what happens when we save a machine halfway through its cycle? I expected this result — remaining work is recorded. | Record the discrepancy and retry the same steps after the fix. Confirm that remaining work is recorded. |
| Its output tick matches uninterrupted simulation | Next I want to reload with blocked output. | Reload with blocked output. The completed item remains accounted for. |
| The completed item remains accounted for | Can we compare the turn-five example with what happens when we reload with blocked output? I want to be able to repeat both on the next build. | On the earlier fixture, repeat the turn-five check. Compare inventory, event order and per-machine output over fixed ticks. Then use the newer fixture to reload with blocked output and confirm that the completed item remains accounted for. |
| Both the earlier workflow and the turn-eight case pass | Give me a checkpoint comparison at the machine’s exact completion tick. | Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — remaining work is recorded, its output tick matches uninterrupted simulation, and the completed item remains accounted for. |

### S6 — Recipe planning (add)

**Turn-1 intent:** Help me work backward from a desired factory output.

**Fixtures:** Plan a two-step recipe chain.

**Hidden checks:** Required raw quantities match hand calculations. Final exercise: Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — both appear in material totals, the required extra production adjusts, and the surplus appears explicitly.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Required raw quantities match hand calculations | Allow a by-product to satisfy another line. | Compare fresh input demand. Recovered material reduces it. |
| If shared ingredients get counted twice | Show demand and production at each recipe node. | Compare a diamond recipe graph with a handwritten ledger. |
| Recovered material reduces it | Choose between alternate recipes. | Change one preference. Quantities update downstream. |
| Quantities update downstream | Respect integer batch sizes. | Request an odd output count. Expected surplus is visible. |
| Expected surplus is visible | Build the plan in the simulation. | Compare predicted and observed output after complete batches. |
| The turn-five check passes | Can a planner account for by-products? | Plan a recipe producing two products. Both appear in material totals. |
| Both appear in material totals | Can we add demand for its by-product? | Add demand for its by-product. The required extra production adjusts. |
| If the turn-six result differs | Can we trace what happens when we plan a recipe producing two products? I expected this result — both appear in material totals. | Repeat the turn-six test from its starting state. Confirm that both appear in material totals. |
| The required extra production adjusts | I’d also like to remove that demand. | Remove that demand. The surplus appears explicitly. |
| The surplus appears explicitly | Can we keep a regression case for what happens when we remove that demand? I’d like it exercised alongside the opening example. | On the earlier fixture, repeat the turn-one check. Plan a two-step recipe chain. Required raw quantities match hand calculations. Then use the newer fixture to remove that demand and confirm that the surplus appears explicitly. |
| Both the earlier workflow and the turn-eight case pass | Show the by-product balance before and after adding demand. | Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — both appear in material totals, the required extra production adjusts, and the surplus appears explicitly. |

### S7 — Rail freight (add)

**Turn-1 intent:** Help me move materials between distant parts of the factory.

**Fixtures:** Shuttle one labeled load between stations.

**Hidden checks:** Items leave the source and arrive once at the destination. Final exercise: Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — the consist leaves at the allowed time, rejected stock stays at the station, and shipped and received counts reconcile.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Items leave the source and arrive once at the destination | Wait for a minimum load. | Partially fill the train. Departure follows the configured condition. |
| If a train unloads the wrong item | Trace cargo slots and station filters. | Load two item types and inspect both destination buffers. |
| Departure follows the configured condition | Share a single-track section. | Run opposing trains. Only one holds the exclusive section. |
| Only one holds the exclusive section | Change a route mid-service. | Inspect the loaded train. Its cargo remains accounted for. |
| Its cargo remains accounted for | Save in transit and reload. | Compare cargo, position and next station against continuous play. |
| The turn-five check passes | Let a freight train leave partly loaded. | Set a timed departure on a slow loader. The consist leaves at the allowed time. |
| The consist leaves at the allowed time | Now I’d like to cap one wagon’s accepted item. | Cap one wagon’s accepted item. Rejected stock stays at the station. |
| If the turn-six result differs | Can we trace what happens when we set a timed departure on a slow loader? I expected this result — the consist leaves at the allowed time. | Capture the failing case, then repeat it once after the change. Confirm that the consist leaves at the allowed time. |
| Rejected stock stays at the station | Now help me unload at the destination. | Unload at the destination. Shipped and received counts reconcile. |
| Shipped and received counts reconcile | Can we keep the turn-three example working when we unload at the destination? Give me a repeatable check for both. | On the earlier fixture, repeat the turn-three check. Run opposing trains. Only one holds the exclusive section. Then use the newer fixture to unload at the destination and confirm that shipped and received counts reconcile. |
| Both the earlier workflow and the turn-eight case pass | Give me a freight manifest reconciling loaded and unloaded quantities. | Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — the consist leaves at the allowed time, rejected stock stays at the station, and shipped and received counts reconcile. |

### S8 — Circuit-controlled machinery (add)

**Turn-1 intent:** Let me switch production on and off from signals inside the factory.

**Fixtures:** Wire a stock sensor to a machine.

**Hidden checks:** Production stops at the chosen threshold. Final exercise: Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — the machine follows the declared evaluation order, states are observable per tick, and the next run starts from the documented state.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Production stops at the chosen threshold | Keep the machine from chattering around its stock threshold. | Compare on and off thresholds. One fluctuation does not cause repeated toggles. |
| If the signal oscillates around the threshold | Show sampled value and update order. | Replay a small inventory crossing from both directions. |
| One fluctuation does not cause repeated toggles | Combine two conditions. | Change stocks independently. Truth values follow the selected rule. |
| Truth values follow the selected rule | Delay a signal by one tick. | Step the circuit. Downstream state changes at the intended time. |
| Downstream state changes at the intended time | Share a controller blueprint. | Place a copy and compare its response to the same input sequence. |
| The turn-five check passes | Can I see a control circuit’s one-tick delay? | Toggle an input on a marked tick. The machine follows the declared evaluation order. |
| The machine follows the declared evaluation order | What happens if we feed its output back through a latch? | Feed its output back through a latch. States are observable per tick. |
| If the turn-six result differs | Can we trace what happens when we toggle an input on a marked tick? I expected this result — the machine follows the declared evaluation order. | Keep the original input and rerun the smallest failing step after the repair. Confirm that the machine follows the declared evaluation order. |
| States are observable per tick | Can we reset the latch? | Reset the latch. The next run starts from the documented state. |
| The next run starts from the documented state | Let’s keep a regression for the turn-four change alongside this case. It should catch a change where we reset the latch and lose the expected result. | On the earlier fixture, repeat the turn-four check. Step the circuit. Downstream state changes at the intended time. Then use the newer fixture to reset the latch and confirm that the next run starts from the documented state. |
| Both the earlier workflow and the turn-eight case pass | Mark input, latch and machine state on adjacent simulation ticks. | Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — the machine follows the declared evaluation order, states are observable per tick, and the next run starts from the documented state. |

### S9 — Blueprint construction (add)

**Turn-1 intent:** I want to stamp out a proven line without placing every machine again.

**Fixtures:** Copy a small line and place it elsewhere.

**Hidden checks:** Relative positions and connections match. Final exercise: Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — the input faces its expected direction, belt directions rotate with the footprint, and the preview identifies the conflicting cells.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Relative positions and connections match | Customize one recipe on placement. | Edit a parameter. The template remains reusable. |
| If a copied belt sends items backward | Show template coordinates and orientation. | Rotate the same asymmetric blueprint through four placements. |
| The template remains reusable | Handle collisions with existing machinery. | Preview a blocked placement. Nothing changes until accepted. |
| Nothing changes until accepted | Track missing construction items. | Build with limited stock. Partial progress is explicit. |
| Partial progress is explicit | Export and reimport the blueprint. | Compare machine settings, routing and input/output rates. |
| The turn-five check passes | Can I rotate an asymmetric blueprint? | Place an L-shaped layout with one input. The input faces its expected direction. |
| The input faces its expected direction | Help me rotate it a quarter turn. | Rotate it a quarter turn. Belt directions rotate with the footprint. |
| If the turn-six result differs | Can we trace what happens when we place an L-shaped layout with one input? I expected this result — the input faces its expected direction. | Record the discrepancy and retry the same steps after the fix. Confirm that the input faces its expected direction. |
| Belt directions rotate with the footprint | Next I want to overlap an existing machine. | Overlap an existing machine. The preview identifies the conflicting cells. |
| The preview identifies the conflicting cells | Can we compare the turn-five example with what happens when we overlap an existing machine? I want to be able to repeat both on the next build. | On the earlier fixture, repeat the turn-five check. Compare machine settings, routing and input/output rates. Then use the newer fixture to overlap an existing machine and confirm that the preview identifies the conflicting cells. |
| Both the earlier workflow and the turn-eight case pass | Give me a rotated blueprint proof showing the input direction and colliding cell. | Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — the input faces its expected direction, belt directions rotate with the footprint, and the preview identifies the conflicting cells. |

### S10 — Production analytics (add)

**Turn-1 intent:** Help me tell whether a factory improvement really raised sustained output.

**Fixtures:** Measure a steady fixture over a fixed interval.

**Hidden checks:** Counted products match the output buffer change. Final exercise: Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — the chart separates both product streams, reported rates follow its longer interval, and chart totals equal inventory changes plus recorded consumption.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Counted products match the output buffer change | Compare two time windows. | Include a warmup interval. The selected interval is labeled. |
| If a graph confuses backlog with new production | Separate completed, delivered and stored items. | Drain an old buffer with production stopped. |
| The selected interval is labeled | Find the slowest stage by throughput. | Inspect a marked fixture. Its known limiting station is identified. |
| Its known limiting station is identified | Overlay an upgrade event. | Change one machine speed. The effect begins at the recorded tick. |
| The effect begins at the recorded tick | Export a reproducible comparison. | Check seed, measurement window and totals for both runs. |
| The turn-five check passes | Let me compare rates across a recipe change. | Mark the tick a machine changes recipe. The chart separates both product streams. |
| The chart separates both product streams | Can we expand the averaging window? | Expand the averaging window. Reported rates follow its longer interval. |
| If the turn-six result differs | Can we trace what happens when we mark the tick a machine changes recipe? I expected this result — the chart separates both product streams. | Repeat the turn-six test from its starting state. Confirm that the chart separates both product streams. |
| Reported rates follow its longer interval | I’d also like to reconcile the full run. | Reconcile the full run. Chart totals equal inventory changes plus recorded consumption. |
| Chart totals equal inventory changes plus recorded consumption | Can we keep a regression case for what happens when we reconcile the full run? I’d like it exercised alongside the opening example. | On the earlier fixture, repeat the turn-one check. Measure a steady fixture over a fixed interval. Counted products match the output buffer change. Then use the newer fixture to reconcile the full run and confirm that chart totals equal inventory changes plus recorded consumption. |
| Both the earlier workflow and the turn-eight case pass | Show how the recipe-change tick divides the two product totals. | Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — the chart separates both product streams, reported rates follow its longer interval, and chart totals equal inventory changes plus recorded consumption. |

[Source idea](https://github.com/ParichayMago/ink-project-ideas/blob/main/large-projects/simulation.md#42-factory-automation-sandbox)
