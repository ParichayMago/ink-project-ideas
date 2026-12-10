# heap-profiler-and-memory-explorer — Heap profiler and memory explorer

## Persona

Application performance engineer who tests changes on a small, repeatable example before asking for more.

## Stack

- Language: Rust
- Build: cargo build --offline
- Test: cargo test --offline
- Marker: Cargo.toml
- Starter: Start with a Cargo binary with src/main.rs that prints the project name and a local smoke check.

## Product thinking

I work as an application performance engineer and need this tool for my local workflow. A developer wants to distinguish memory retained by a cache from objects accidentally kept alive. Allocation lifetimes, stack aggregation, snapshot differencing, and shared references can distort attribution.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Allocation timeline** (add) | Show me what my sample program allocated during one operation. | Compare peak live bytes, total allocated bytes, and bytes after releases. Final exercise: Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — the timeline contains three lifetimes, counts still reconcile, and the reported peak matches the known overlap. | Use a fixture with known allocation sizes and call sites. | See S1 | None new |
| 2 | **Capture overhead and sampling** (add) | I want useful profiles without drowning my program in recorded events. | Compare reported live totals and elapsed time against the known fixture and full capture. Final exercise: Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — recorded sampling settings are visible, sample counts respond to the interval, and counts match the ground truth. | Compare a short deterministic workload with full and sampled capture. | See S2 | None new |
| 3 | **Snapshot comparison** (add) | Two runs have the same peak but very different memory left at the end. Help me see why. | Check the growing call path across three equal workloads. Final exercise: Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — total size stays level, old and new blocks are distinguishable, and replaced blocks drop out. | Compare a bounded cache with a deliberately retained list. | See S3 | None new |
| 4 | **Flame graph navigation** (add) | Help me move from a broad memory hotspot to the specific call responsible. | Compare the root and child widths with their known inclusive allocation totals. Final exercise: Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — both parent paths appear, unrelated samples disappear, and the original combined total returns. | Generate two paths sharing a caller and inspect their combined width. | See S4 | None new |
| 5 | **Object retention** (add) | I need to know what is keeping this object reachable. | Remove each owner in turn and verify the retention path and deduplicated retained-size totals. Final exercise: Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — both paths are discoverable, the object remains retained, and the object disappears from the next appropriate live snapshot. | Load a fixture graph with two owners and a cycle. | See S5 | None new |
| 6 | **Lifetime cohorts** (add) | Help me distinguish expensive churn from objects that live too long. | Known objects land in their expected groups. Final exercise: Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — they land in the documented buckets, it belongs to one bucket, and total cohort membership remains constant. | Group a fixture into short and long lifetimes. | See S6 | None new |
| 7 | **Allocator arenas** (add) | Help me understand why resident memory stays high after my app frees objects. | Live objects and reserved pages are distinct. Final exercise: Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — both byte totals are visible, live bytes fall while reserved capacity follows allocator behavior, and its reserved bytes clear. | Model a fixture with retained allocator pages. | See S7 | None new |
| 8 | **Native symbol resolution** (add) | I want useful allocation stacks from a stripped application I built. | Known call sites resolve to their source functions. Final exercise: Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — stacks identify each module, only that module gains verified names, and both resolve to their respective modules. | Load a fixture with separate debug symbols. | See S8 | None new |
| 9 | **Memory budgets** (add) | Help me set useful limits for different phases of my application. | Each phase has an independent peak. Final exercise: Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — the spike is recorded, it stays untriggered, and the sustained threshold now fires. | Mark startup and steady state. | See S9 | None new |
| 10 | **Remote capture handoff** (add) | I want to collect a bounded profile on my own test machine and inspect it elsewhere. | The viewer reproduces its peak and event count. Final exercise: Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — complete data remains identifiable, retained frames resolve correctly, and the final report covers the full interval. | Capture a fixed workload into a bundle. | See S10 | None new |

## Session plans

### S1 — Allocation timeline (add)

**Turn-1 intent:** Show me what my sample program allocated during one operation.

**Fixtures:** Use a fixture with known allocation sizes and call sites.

**Hidden checks:** Compare peak live bytes, total allocated bytes, and bytes after releases. Final exercise: Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — the timeline contains three lifetimes, counts still reconcile, and the reported peak matches the known overlap.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Separate allocation volume from current live memory. | Allocate and free the same block size repeatedly. |
| If repeated allocations inflate the live total | Separate cumulative traffic from bytes still allocated. | Allocate and release a known block repeatedly and check the ending total. |
| Live and cumulative bytes are distinct | Identify the stack for one large allocation. | Compare the reported call chain with the fixture. |
| A large allocation maps to the correct stack | Deal with a reused address correctly. | Allocate, free and reallocate there and inspect distinct lifetimes. |
| Reused addresses represent separate lifetimes | Export one short timeline. | Compare event counts and peak bytes with a hand-counted log. |
| The turn-five check passes | Can a burst of short allocations stay visible? | Allocate and free three known blocks. The timeline contains three lifetimes. |
| The timeline contains three lifetimes | Can we align two frees on one timestamp? | Align two frees on one timestamp. Counts still reconcile. |
| If the turn-six result differs | Can we trace what happens when we allocate and free three known blocks? I expected this result — the timeline contains three lifetimes. | Repeat the turn-six test from its starting state. Confirm that the timeline contains three lifetimes. |
| Counts still reconcile | I’d also like to select only the burst interval. | Select only the burst interval. The reported peak matches the known overlap. |
| The reported peak matches the known overlap | Can we keep a regression case for what happens when we select only the burst interval? I’d like it exercised alongside the opening example. | On the earlier fixture, repeat the turn-one check. Use a fixture with known allocation sizes and call sites. Compare peak live bytes, total allocated bytes, and bytes after releases. Then use the newer fixture to select only the burst interval and confirm that the reported peak matches the known overlap. |
| Both the earlier workflow and the turn-eight case pass | Give me a burst timeline with the three allocations and their overlap marked. | Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — the timeline contains three lifetimes, counts still reconcile, and the reported peak matches the known overlap. |

### S2 — Capture overhead and sampling (add)

**Turn-1 intent:** I want useful profiles without drowning my program in recorded events.

**Fixtures:** Compare a short deterministic workload with full and sampled capture.

**Hidden checks:** Compare reported live totals and elapsed time against the known fixture and full capture. Final exercise: Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — recorded sampling settings are visible, sample counts respond to the interval, and counts match the ground truth.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Show what the sampling estimate represents. | Inspect observed sample count and estimated bytes separately. |
| If dropped events look like a smaller heap | Show when the capture could no longer keep up. | Throttle a known workload and inspect the gap counter alongside the estimate. |
| Observed and estimated totals are distinguishable | Attribute allocations from two threads. | Tag two known call sites and compare their totals. |
| Thread attribution is correct | Report dropped events rather than hiding them. | Throttle the collector and inspect gaps or counters. |
| Dropped events are disclosed | Repeat a capture at two sampling rates. | Compare overhead and error against the fully recorded fixture. |
| The turn-five check passes | Can I calibrate a sampled capture? | Run a workload with known allocation counts. Recorded sampling settings are visible. |
| Recorded sampling settings are visible | Now I’d like to change only the sampling interval. | Change only the sampling interval. Sample counts respond to the interval. |
| If the turn-six result differs | Can we trace what happens when we run a workload with known allocation counts? I expected this result — recorded sampling settings are visible. | Capture the failing case, then repeat it once after the change. Confirm that recorded sampling settings are visible. |
| Sample counts respond to the interval | Now help me turn on exhaustive capture for the small fixture. | Turn on exhaustive capture for the small fixture. Counts match the ground truth. |
| Counts match the ground truth | Can we keep the turn-three example working when we turn on exhaustive capture for the small fixture? Give me a repeatable check for both. | On the earlier fixture, repeat the turn-three check. Tag two known call sites and compare their totals. Then use the newer fixture to turn on exhaustive capture for the small fixture and confirm that counts match the ground truth. |
| Both the earlier workflow and the turn-eight case pass | Show observed sample counts beside the ground-truth exhaustive run. | Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — recorded sampling settings are visible, sample counts respond to the interval, and counts match the ground truth. |

### S3 — Snapshot comparison (add)

**Turn-1 intent:** Two runs have the same peak but very different memory left at the end. Help me see why.

**Fixtures:** Compare a bounded cache with a deliberately retained list.

**Hidden checks:** Check the growing call path across three equal workloads. Final exercise: Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — total size stays level, old and new blocks are distinguishable, and replaced blocks drop out.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Group growing allocations by call path. | Inspect a bounded cache alongside the retained list. |
| If a bounded cache looks like a leak | Compare growth after equal amounts of completed work. | Contrast warmup and steady-state intervals at matching workload counts. |
| The growing call path can be isolated | Normalize two captures to equal work done. | Compare per-operation growth after different batch sizes. |
| Workload-normalized comparisons agree | Ignore allocations that existed before my selected interval. | Mark startup and compare baseline-adjusted totals. |
| Startup allocations are excluded as intended | Save the comparison settings. | Reopen both snapshots and verify the same ranked growth sites. |
| The turn-five check passes | Let me compare snapshots after object churn. | Replace ten blocks with ten equal-sized blocks. Total size stays level. |
| Total size stays level | What happens if we compare by allocation identity? | Compare by allocation identity. Old and new blocks are distinguishable. |
| If the turn-six result differs | Can we trace what happens when we replace ten blocks with ten equal-sized blocks? I expected this result — total size stays level. | Keep the original input and rerun the smallest failing step after the repair. Confirm that total size stays level. |
| Old and new blocks are distinguishable | Can we restrict the comparison to surviving identities? | Restrict the comparison to surviving identities. Replaced blocks drop out. |
| Replaced blocks drop out | Let’s keep a regression for the turn-four change alongside this case. It should catch a change where we restrict the comparison to surviving identities and lose the expected result. | On the earlier fixture, repeat the turn-four check. Mark startup and compare baseline-adjusted totals. Then use the newer fixture to restrict the comparison to surviving identities and confirm that replaced blocks drop out. |
| Both the earlier workflow and the turn-eight case pass | Give me a snapshot diff separating churn from net growth. | Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — total size stays level, old and new blocks are distinguishable, and replaced blocks drop out. |

### S4 — Flame graph navigation (add)

**Turn-1 intent:** Help me move from a broad memory hotspot to the specific call responsible.

**Fixtures:** Generate two paths sharing a caller and inspect their combined width.

**Hidden checks:** Compare the root and child widths with their known inclusive allocation totals. Final exercise: Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — both parent paths appear, unrelated samples disappear, and the original combined total returns.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Expand recursion without double-counting live bytes. | Compare a recursive fixture with its known allocations. |
| If a caller appears larger than the whole capture | Show how inclusive bytes treat shared or recursive paths. | Compare the root total with a tiny hand-counted allocation tree. |
| Recursive paths keep their correct totals | Switch between inclusive and self bytes. | Verify child totals on a tiny call tree. |
| Inclusive and self views make sense | Hide runtime frames while retaining attribution. | Compare aggregate totals before and after filtering. |
| Filtering frames preserves the aggregate | Bookmark one hot path across snapshots. | Reopen the bookmark and inspect how its retained bytes changed. |
| The turn-five check passes | Can identical frame names appear in different stacks? | Allocate at two call paths with the same leaf name. Both parent paths appear. |
| Both parent paths appear | Help me focus one parent. | Focus one parent. Unrelated samples disappear. |
| If the turn-six result differs | Can we trace what happens when we allocate at two call paths with the same leaf name? I expected this result — both parent paths appear. | Record the discrepancy and retry the same steps after the fix. Confirm that both parent paths appear. |
| Unrelated samples disappear | Next I want to reset the focus. | Reset the focus. The original combined total returns. |
| The original combined total returns | Can we compare the turn-five example with what happens when we reset the focus? I want to be able to repeat both on the next build. | On the earlier fixture, repeat the turn-five check. Reopen the bookmark and inspect how its retained bytes changed. Then use the newer fixture to reset the focus and confirm that the original combined total returns. |
| Both the earlier workflow and the turn-eight case pass | Show both full call paths leading to the same leaf name. | Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — both parent paths appear, unrelated samples disappear, and the original combined total returns. |

### S5 — Object retention (add)

**Turn-1 intent:** I need to know what is keeping this object reachable.

**Fixtures:** Load a fixture graph with two owners and a cycle.

**Hidden checks:** Remove each owner in turn and verify the retention path and deduplicated retained-size totals. Final exercise: Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — both paths are discoverable, the object remains retained, and the object disappears from the next appropriate live snapshot.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Show both owners of a shared object. | Verify freeing one leaves the other path visible. |
| If two owners double the apparent retained size | Count the shared object once when evaluating their union. | Remove each owner separately and inspect the reachable object set. |
| Both owners are visible | Explain what makes a cycle reachable. | Remove the external root and recompute the reachable set. |
| Removing the root changes reachability correctly | Keep shared subgraphs out of double-counted retained totals. | Compare the union of known object sizes with the report. |
| Shared objects are counted once in the union | Save a minimal retention example for a teammate. | Open the graph separately and reproduce the root-to-object path. |
| The turn-five check passes | Can I explain two roots retaining one object? | Hold one object from two roots. Both paths are discoverable. |
| Both paths are discoverable | Can we remove one root? | Remove one root. The object remains retained. |
| If the turn-six result differs | Can we trace what happens when we hold one object from two roots? I expected this result — both paths are discoverable. | Repeat the turn-six test from its starting state. Confirm that both paths are discoverable. |
| The object remains retained | I’d also like to release the second root. | Release the second root. The object disappears from the next appropriate live snapshot. |
| The object disappears from the next appropriate live snapshot | Can we keep a regression case for what happens when we release the second root? I’d like it exercised alongside the opening example. | On the earlier fixture, repeat the turn-one check. Load a fixture graph with two owners and a cycle. Remove each owner in turn and verify the retention path and deduplicated retained-size totals. Then use the newer fixture to release the second root and confirm that the object disappears from the next appropriate live snapshot. |
| Both the earlier workflow and the turn-eight case pass | Give me the two root paths and the snapshot after both releases. | Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — both paths are discoverable, the object remains retained, and the object disappears from the next appropriate live snapshot. |

### S6 — Lifetime cohorts (add)

**Turn-1 intent:** Help me distinguish expensive churn from objects that live too long.

**Fixtures:** Group a fixture into short and long lifetimes.

**Hidden checks:** Known objects land in their expected groups. Final exercise: Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — they land in the documented buckets, it belongs to one bucket, and total cohort membership remains constant.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Known objects land in their expected groups | Change cohort boundaries. | Rebucket the fixture. The total allocated bytes stays fixed. |
| If reused addresses collapse separate allocations | Show allocation generation IDs. | Allocate and free two lifetimes at one address. |
| The total allocated bytes stays fixed | Compare lifetimes by call site. | Inspect two allocators. Their survival curves differ. |
| Their survival curves differ | Mark incomplete lifetimes at capture end. | Leave one object live. Its lifetime is shown as censored. |
| Its lifetime is shown as censored | Export the cohort data. | Recompute one bucket from the recorded events. |
| The turn-five check passes | Can lifetime buckets handle a boundary exactly? | Generate objects just below and above a cutoff. They land in the documented buckets. |
| They land in the documented buckets | Now I’d like to generate one exactly at cutoff. | Generate one exactly at cutoff. It belongs to one bucket. |
| If the turn-six result differs | Can we trace what happens when we generate objects just below and above a cutoff? I expected this result — they land in the documented buckets. | Capture the failing case, then repeat it once after the change. Confirm that they land in the documented buckets. |
| It belongs to one bucket | Now help me rebin the capture. | Rebin the capture. Total cohort membership remains constant. |
| Total cohort membership remains constant | Can we keep the turn-three example working when we rebin the capture? Give me a repeatable check for both. | On the earlier fixture, repeat the turn-three check. Inspect two allocators. Their survival curves differ. Then use the newer fixture to rebin the capture and confirm that total cohort membership remains constant. |
| Both the earlier workflow and the turn-eight case pass | Make a cohort table that reconciles counts at the exact cutoff. | Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — they land in the documented buckets, it belongs to one bucket, and total cohort membership remains constant. |

### S7 — Allocator arenas (add)

**Turn-1 intent:** Help me understand why resident memory stays high after my app frees objects.

**Fixtures:** Model a fixture with retained allocator pages.

**Hidden checks:** Live objects and reserved pages are distinct. Final exercise: Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — both byte totals are visible, live bytes fall while reserved capacity follows allocator behavior, and its reserved bytes clear.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Live objects and reserved pages are distinct | Track fragmentation by size class. | Free alternating blocks. Internal free capacity is visible. |
| If freed bytes still count as live | Separate free-list capacity from object allocations. | Release a known block and inspect both totals. |
| Internal free capacity is visible | Compare two arena policies. | Run identical allocations. Peak reservation can be compared. |
| Peak reservation can be compared | Show which thread owns an arena. | Allocate across workers. Per-arena totals reconcile. |
| Per-arena totals reconcile | Save an allocator summary. | Cross-check reserved, used and free figures with fixture counters. |
| The turn-five check passes | Let me separate reserved and live arena bytes. | Reserve an arena and allocate a smaller block. Both byte totals are visible. |
| Both byte totals are visible | What happens if we free the live block? | Free the live block. Live bytes fall while reserved capacity follows allocator behavior. |
| If the turn-six result differs | Can we trace what happens when we reserve an arena and allocate a smaller block? I expected this result — both byte totals are visible. | Keep the original input and rerun the smallest failing step after the repair. Confirm that both byte totals are visible. |
| Live bytes fall while reserved capacity follows allocator behavior | Can we release the arena? | Release the arena. Its reserved bytes clear. |
| Its reserved bytes clear | Let’s keep a regression for the turn-four change alongside this case. It should catch a change where we release the arena and lose the expected result. | On the earlier fixture, repeat the turn-four check. Allocate across workers. Per-arena totals reconcile. Then use the newer fixture to release the arena and confirm that its reserved bytes clear. |
| Both the earlier workflow and the turn-eight case pass | Give me a timeline separating live, reserved and released arena bytes. | Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — both byte totals are visible, live bytes fall while reserved capacity follows allocator behavior, and its reserved bytes clear. |

### S8 — Native symbol resolution (add)

**Turn-1 intent:** I want useful allocation stacks from a stripped application I built.

**Fixtures:** Load a fixture with separate debug symbols.

**Hidden checks:** Known call sites resolve to their source functions. Final exercise: Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — stacks identify each module, only that module gains verified names, and both resolve to their respective modules.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Known call sites resolve to their source functions | Represent inline frames. | Inspect a known inlined function. Logical call order is visible. |
| If same-named builds resolve incorrectly | Match symbol files by build identity. | Swap symbol packs between two builds. |
| Logical call order is visible | Leave unknown addresses searchable. | Omit one module’s symbols. Known frames still resolve. |
| Known frames still resolve | Re-symbolize an existing capture. | Add the correct symbols. Allocation events remain unchanged. |
| Allocation events remain unchanged | Package an offline symbol manifest. | Compare frame names and build IDs in a fresh profile. |
| The turn-five check passes | Can two modules export the same function name? | Capture two labeled test modules. Stacks identify each module. |
| Stacks identify each module | Help me symbolize with only one matching symbol file. | Symbolize with only one matching symbol file. Only that module gains verified names. |
| If the turn-six result differs | Can we trace what happens when we capture two labeled test modules? I expected this result — stacks identify each module. | Record the discrepancy and retry the same steps after the fix. Confirm that stacks identify each module. |
| Only that module gains verified names | Next I want to attach the other correct symbols. | Attach the other correct symbols. Both resolve to their respective modules. |
| Both resolve to their respective modules | Can we compare the turn-five example with what happens when we attach the other correct symbols? I want to be able to repeat both on the next build. | On the earlier fixture, repeat the turn-five check. Compare frame names and build IDs in a fresh profile. Then use the newer fixture to attach the other correct symbols and confirm that both resolve to their respective modules. |
| Both the earlier workflow and the turn-eight case pass | Show both modules’ symbol identities beside their resolved frames. | Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — stacks identify each module, only that module gains verified names, and both resolve to their respective modules. |

### S9 — Memory budgets (add)

**Turn-1 intent:** Help me set useful limits for different phases of my application.

**Fixtures:** Mark startup and steady state.

**Hidden checks:** Each phase has an independent peak. Final exercise: Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — the spike is recorded, it stays untriggered, and the sustained threshold now fires.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Each phase has an independent peak | Set a budget per subsystem. | Allocate in two subsystems. Only the exceeding one is flagged. |
| If a startup spike fails a steady-state rule | Show the exact measurement interval. | Move the boundary across a known allocation. |
| Only the exceeding one is flagged | Add a tolerance for ordinary fluctuations. | Compare below and above threshold fixtures. Warnings follow the rule. |
| Warnings follow the rule | Track a budget across releases. | Normalize by equal workload. The comparison identifies changed phases. |
| The comparison identifies changed phases | Export the budget result. | Recompute peak and pass/fail from the recorded intervals. |
| The turn-five check passes | Can a temporary spike trigger the right budget? | Exceed a peak threshold briefly. The spike is recorded. |
| The spike is recorded | Can we set a sustained threshold longer than the spike? | Set a sustained threshold longer than the spike. It stays untriggered. |
| If the turn-six result differs | Can we trace what happens when we exceed a peak threshold briefly? I expected this result — the spike is recorded. | Repeat the turn-six test from its starting state. Confirm that the spike is recorded. |
| It stays untriggered | I’d also like to prolong the spike. | Prolong the spike. The sustained threshold now fires. |
| The sustained threshold now fires | Can we keep a regression case for what happens when we prolong the spike? I’d like it exercised alongside the opening example. | On the earlier fixture, repeat the turn-one check. Mark startup and steady state. Each phase has an independent peak. Then use the newer fixture to prolong the spike and confirm that the sustained threshold now fires. |
| Both the earlier workflow and the turn-eight case pass | Prepare a budget comparison for the short and sustained spikes. | Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — the spike is recorded, it stays untriggered, and the sustained threshold now fires. |

### S10 — Remote capture handoff (add)

**Turn-1 intent:** I want to collect a bounded profile on my own test machine and inspect it elsewhere.

**Fixtures:** Capture a fixed workload into a bundle.

**Hidden checks:** The viewer reproduces its peak and event count. Final exercise: Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — complete data remains identifiable, retained frames resolve correctly, and the final report covers the full interval.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| The viewer reproduces its peak and event count | Set an event or size limit. | Exceed the limit. Collection stops with a clear boundary. |
| If a partial bundle appears complete | Mark finished chunks and completeness. | Stop a disposable capture before the final chunk. |
| Collection stops with a clear boundary | Tag the workload and build. | Open two captures. They can be identified independently. |
| They can be identified independently | Omit local source path prefixes. | Inspect the shared bundle. Stack identities remain usable. |
| Stack identities remain usable | Resume interrupted delivery. | Compare the received bundle checksum and capture summary. |
| The turn-five check passes | Can a partial remote capture be reviewed? | Truncate a copy after a complete capture block. Complete data remains identifiable. |
| Complete data remains identifiable | Now I’d like to attach its matching symbol bundle. | Attach its matching symbol bundle. Retained frames resolve correctly. |
| If the turn-six result differs | Can we trace what happens when we truncate a copy after a complete capture block? I expected this result — complete data remains identifiable. | Capture the failing case, then repeat it once after the change. Confirm that complete data remains identifiable. |
| Retained frames resolve correctly | Now help me retry delivery of the complete capture. | Retry delivery of the complete capture. The final report covers the full interval. |
| The final report covers the full interval | Can we keep the turn-three example working when we retry delivery of the complete capture? Give me a repeatable check for both. | On the earlier fixture, repeat the turn-three check. Open two captures. They can be identified independently. Then use the newer fixture to retry delivery of the complete capture and confirm that the final report covers the full interval. |
| Both the earlier workflow and the turn-eight case pass | Give me a capture handoff naming the complete blocks and matching symbols. | Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — complete data remains identifiable, retained frames resolve correctly, and the final report covers the full interval. |

[Source idea](https://github.com/ParichayMago/ink-project-ideas/blob/main/large-projects/systems.md#39-heap-profiler-and-memory-explorer)
