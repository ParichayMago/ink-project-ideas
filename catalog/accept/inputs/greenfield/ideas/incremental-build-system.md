# incremental-build-system — Incremental build system

## Persona

Build engineer who tests changes on a small, repeatable example before asking for more.

## Stack

- Language: Rust
- Build: cargo build --offline
- Test: cargo test --offline
- Marker: Cargo.toml
- Starter: Start with a Cargo binary with src/main.rs that prints the project name and a local smoke check.

## Product thinking

I work as a build engineer and need this tool for my local workflow. A developer rebuilds just the outputs affected by an edit and can explain each rebuild decision. Discovered dependencies, parallel scheduling, cache keys, and interrupted builds threaten correctness.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Build graph** (add) | Build this little mixed-language project and tell me what depends on what. | Build twice and inspect which commands ran each time and the resulting artifact hashes. Final exercise: Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — the generator runs once, the first leaf stays idle, and both requested descendants become stale. | Use a diamond dependency. | See S1 | None new |
| 2 | **Generated files** (add) | Help me build a project whose input files are themselves produced by other tools. | Confirm the generator finishes before either consumer and runs only once. Final exercise: Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — both headers are tracked, the obsolete header is identified, and the missing input is reported at that edge. | Generate a header and consume it from two sources on a clean tree. | See S2 | None new |
| 3 | **Precise invalidation** (add) | Editing one generated header sometimes leaves stale output. Help me catch it. | Compare outputs with a clean build and inspect the reasons for each rebuild. Final exercise: Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — A is reconsidered, neither independent target runs, and reused output matches that configuration. | Change an indirectly included header and a build flag separately. | See S3 | None new |
| 4 | **Parallel scheduling** (add) | I want the build to finish quickly and still tell me where it failed. | Measure overlap between producers and confirm the consumer starts after both finish. Final exercise: Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — they never overlap, it can fill the spare slot, and its reserved capacity is released. | Run two independent slow tasks feeding one final consumer. | See S4 | None new |
| 5 | **Parallel cached builds** (add) | I want repeated builds to stay reliable across workers and cancellations. | Verify the partial artifact misses the cache and the final result matches a clean build. Final exercise: Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — resulting bytes agree, no partial entry becomes a hit, and the verified complete output is reused. | Interrupt a job while writing output, then rebuild concurrently. | See S5 | None new |
| 6 | **File watching** (add) | Help me stay in a fast edit-build loop. | The final artifact reflects the latest bytes. Final exercise: Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — the final path is rebuilt, content-based dependents remain current, and the watch reports or follows the new location. | Save a source file twice quickly. | See S6 | None new |
| 7 | **Toolchain profiles** (add) | Help me build the same source with two different local toolchains. | Each output records its chosen compiler. Final exercise: Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — outputs have distinct identities, the release artifact remains current, and output matches the original debug profile. | Select two labeled compiler profiles. | See S7 | None new |
| 8 | **Build graph queries** (add) | I want to know what I can change without rebuilding the world. | Both known downstream branches are listed. Final exercise: Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — both dependency paths appear, one valid path remains, and the result respects edge direction. | Query reverse dependencies of one header. | See S8 | None new |
| 9 | **Test scheduling** (add) | Help me run the smallest meaningful set of tests after an edit. | Both affected tests are scheduled. Final exercise: Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — both tests are selected, its status stays distinct from selected results, and its new result retains the original test identity. | Change a library used by two tests. | See S9 | None new |
| 10 | **Build provenance** (add) | Help me explain exactly how this binary was produced. | Its source, tool and declared inputs are identifiable. Final exercise: Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — its provenance names the version, recorded input identity changes, and the artifact record can be compared to the original. | Trace one artifact. | See S10 | None new |

## Session plans

### S1 — Build graph (add)

**Turn-1 intent:** Build this little mixed-language project and tell me what depends on what.

**Fixtures:** Use a diamond dependency.

**Hidden checks:** Build twice and inspect which commands ran each time and the resulting artifact hashes. Final exercise: Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — the generator runs once, the first leaf stays idle, and both requested descendants become stale.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Show how this target reached the shared dependency. | Trace both arms of the diamond to one build action. |
| If the same producer launches twice | Treat the shared dependency as one piece of work. | Count its invocations under a parallel diamond build. |
| The shared dependency runs once | Build just the small target I changed. | Count executed commands and compare unrelated artifacts. |
| An isolated rebuild touches the intended targets | Catch a dependency cycle before starting work. | Add a cycle and inspect the reported path. |
| A cycle is reported before work starts | Explain why the second unchanged build did nothing. | Compare graph, output hashes and command count. |
| The turn-five check passes | Let me request two targets sharing one input. | Build two leaves with a shared generator. The generator runs once. |
| The generator runs once | Can we request only the second leaf? | Request only the second leaf. The first leaf stays idle. |
| If the turn-six result differs | Can we trace what happens when we build two leaves with a shared generator? I expected this result — the generator runs once. | Repeat the turn-six test from its starting state. Confirm that the generator runs once. |
| The first leaf stays idle | I’d also like to change the shared input. | Change the shared input. Both requested descendants become stale. |
| Both requested descendants become stale | Can we keep a regression case for what happens when we change the shared input? I’d like it exercised alongside the opening example. | On the earlier fixture, repeat the turn-one check. Use a diamond dependency. Build twice and inspect which commands ran each time and the resulting artifact hashes. Then use the newer fixture to change the shared input and confirm that both requested descendants become stale. |
| Both the earlier workflow and the turn-eight case pass | Give me a minimal build showing the shared generator runs once. | Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — the generator runs once, the first leaf stays idle, and both requested descendants become stale. |

### S2 — Generated files (add)

**Turn-1 intent:** Help me build a project whose input files are themselves produced by other tools.

**Fixtures:** Generate a header and consume it from two sources on a clean tree.

**Hidden checks:** Confirm the generator finishes before either consumer and runs only once. Final exercise: Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — both headers are tracked, the obsolete header is identified, and the missing input is reported at that edge.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Order consumers behind their generator. | Run with parallel workers and inspect start times. |
| If the first clean build races a generator | Make its consumers wait for the generated file. | Repeat from an empty output tree and inspect ordering and hashes. |
| The generator completes before its consumers | Make a removed generated output rebuild itself. | Delete only the header and compare final artifacts. |
| Deleting its product triggers a rebuild | Show me which action claims an output twice. | Add a second producer and inspect the conflict. |
| Duplicate producers are diagnosed | Move the generated directory. | Rebuild cleanly and inspect recorded dependencies for old paths. |
| The turn-five check passes | Can a generator stop producing a former output? | Generate two headers from a manifest. Both headers are tracked. |
| Both headers are tracked | Now I’d like to remove one manifest entry. | Remove one manifest entry. The obsolete header is identified. |
| If the turn-six result differs | Can we trace what happens when we generate two headers from a manifest? I expected this result — both headers are tracked. | Capture the failing case, then repeat it once after the change. Confirm that both headers are tracked. |
| The obsolete header is identified | Now help me rebuild its previous consumer. | Rebuild its previous consumer. The missing input is reported at that edge. |
| The missing input is reported at that edge | Can we keep the turn-three example working when we rebuild its previous consumer? Give me a repeatable check for both. | On the earlier fixture, repeat the turn-three check. Delete only the header and compare final artifacts. Then use the newer fixture to rebuild its previous consumer and confirm that the missing input is reported at that edge. |
| Both the earlier workflow and the turn-eight case pass | Show me which consumer still needs the obsolete generated header. | Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — both headers are tracked, the obsolete header is identified, and the missing input is reported at that edge. |

### S3 — Precise invalidation (add)

**Turn-1 intent:** Editing one generated header sometimes leaves stale output. Help me catch it.

**Fixtures:** Change an indirectly included header and a build flag separately.

**Hidden checks:** Compare outputs with a clean build and inspect the reasons for each rebuild. Final exercise: Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — A is reconsidered, neither independent target runs, and reused output matches that configuration.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Distinguish command-line changes from input edits. | Change a flag and inspect the rebuild explanation. |
| If an indirectly included header stays stale | Trace how that header entered the action’s dependencies. | Edit it alone and compare incremental output with a clean build. |
| Edited flags change the expected keys | Track an include discovered only during compilation. | Edit an indirect header and compare with a clean build. |
| Indirect headers invalidate their consumers | Ignore an output timestamp touch when the bytes agree under content tracking. | Compare command counts before and after touching it. |
| Content tracking distinguishes a touch from an edit | Diagnose an unnecessary rebuild. | Repeat the same build environment and inspect the first differing key component. |
| The turn-five check passes | Can a config edit invalidate only its readers? | Change one option used by target A. A is reconsidered. |
| A is reconsidered | What happens if we change an unused option? | Change an unused option. Neither independent target runs. |
| If the turn-six result differs | Can we trace what happens when we change one option used by target A? I expected this result — A is reconsidered. | Keep the original input and rerun the smallest failing step after the repair. Confirm that A is reconsidered. |
| Neither independent target runs | Can we restore the first value? | Restore the first value. Reused output matches that configuration. |
| Reused output matches that configuration | Let’s keep a regression for the turn-four change alongside this case. It should catch a change where we restore the first value and lose the expected result. | On the earlier fixture, repeat the turn-four check. Compare command counts before and after touching it. Then use the newer fixture to restore the first value and confirm that reused output matches that configuration. |
| Both the earlier workflow and the turn-eight case pass | Give me an invalidation trace for the changed option and the unused one. | Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — A is reconsidered, neither independent target runs, and reused output matches that configuration. |

### S4 — Parallel scheduling (add)

**Turn-1 intent:** I want the build to finish quickly and still tell me where it failed.

**Fixtures:** Run two independent slow tasks feeding one final consumer.

**Hidden checks:** Measure overlap between producers and confirm the consumer starts after both finish. Final exercise: Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — they never overlap, it can fill the spare slot, and its reserved capacity is released.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Show what is waiting on the critical path. | Compare displayed dependencies with actual job start and end times. |
| If a consumer starts after its producer failed | Follow the failure down the dependency chain. | Fail one producer and compare blocked versus independent actions. |
| The critical path is explainable | Keep worker limits predictable. | Run with one and four slots and inspect peak concurrency. |
| Worker concurrency obeys the limit | Stop downstream work after one producer fails. | Introduce a controlled compile error and inspect which tasks still finish. |
| Dependent tasks stop on failure | Retry after correcting that source. | Compare executed jobs and final bytes against a clean build. |
| The turn-five check passes | Can a resource-heavy task reserve two slots? | Give a three-slot pool two two-slot jobs. They never overlap. |
| They never overlap | Help me add a one-slot job. | Add a one-slot job. It can fill the spare slot. |
| If the turn-six result differs | Can we trace what happens when we give a three-slot pool two two-slot jobs? I expected this result — they never overlap. | Record the discrepancy and retry the same steps after the fix. Confirm that they never overlap. |
| It can fill the spare slot | Next I want to cancel the running heavy job. | Cancel the running heavy job. Its reserved capacity is released. |
| Its reserved capacity is released | Can we compare the turn-five example with what happens when we cancel the running heavy job? I want to be able to repeat both on the next build. | On the earlier fixture, repeat the turn-five check. Compare executed jobs and final bytes against a clean build. Then use the newer fixture to cancel the running heavy job and confirm that its reserved capacity is released. |
| Both the earlier workflow and the turn-eight case pass | Make a timeline showing pool occupancy around the cancelled job. | Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — they never overlap, it can fill the spare slot, and its reserved capacity is released. |

### S5 — Parallel cached builds (add)

**Turn-1 intent:** I want repeated builds to stay reliable across workers and cancellations.

**Fixtures:** Interrupt a job while writing output, then rebuild concurrently.

**Hidden checks:** Verify the partial artifact misses the cache and the final result matches a clean build. Final exercise: Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — resulting bytes agree, no partial entry becomes a hit, and the verified complete output is reused.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Share one cached result between two clean workspaces. | Compare retrieved outputs and normalized keys. |
| If an interrupted result looks like a cache hit | Publish only completed, verified outputs. | Cancel during a staged write and compare retry output with a clean build. |
| Both workspaces retrieve the right artifact | Reject an incomplete cache entry. | Truncate a disposable cached object and inspect the recovery. |
| Damaged cache entries are rejected | Avoid publishing partial output after cancellation. | Interrupt a producer while it writes and rerun. |
| A cancelled producer leaves no valid cache hit | Compare a parallel cached build to a serial clean build. | Check artifact hashes and a small executable’s observed result. |
| The turn-five check passes | Can identical workers publish one cache key? | Request the same output on two workers. Resulting bytes agree. |
| Resulting bytes agree | Can we interrupt one publisher before completion? | Interrupt one publisher before completion. No partial entry becomes a hit. |
| If the turn-six result differs | Can we trace what happens when we request the same output on two workers? I expected this result — resulting bytes agree. | Repeat the turn-six test from its starting state. Confirm that resulting bytes agree. |
| No partial entry becomes a hit | I’d also like to rebuild on a clean third worker. | Rebuild on a clean third worker. The verified complete output is reused. |
| The verified complete output is reused | Can we keep a regression case for what happens when we rebuild on a clean third worker? I’d like it exercised alongside the opening example. | On the earlier fixture, repeat the turn-one check. Interrupt a job while writing output, then rebuild concurrently. Verify the partial artifact misses the cache and the final result matches a clean build. Then use the newer fixture to rebuild on a clean third worker and confirm that the verified complete output is reused. |
| Both the earlier workflow and the turn-eight case pass | Show a clean worker accepting the complete artifact after an interrupted publication. | Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — resulting bytes agree, no partial entry becomes a hit, and the verified complete output is reused. |

### S6 — File watching (add)

**Turn-1 intent:** Help me stay in a fast edit-build loop.

**Fixtures:** Save a source file twice quickly.

**Hidden checks:** The final artifact reflects the latest bytes. Final exercise: Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — the final path is rebuilt, content-based dependents remain current, and the watch reports or follows the new location.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| The final artifact reflects the latest bytes | Coalesce a burst of changes. | Edit three inputs together. The consumer sees a consistent final set. |
| If a save is missed | Compare filesystem events with content snapshots. | Test direct write and editor-style atomic replacement. |
| The consumer sees a consistent final set | Queue changes during compilation. | Save while a slow job runs. A follow-up build includes that revision. |
| A follow-up build includes that revision | Ignore the build’s own outputs. | Watch a generated directory. The build reaches idle. |
| The build reaches idle | Recover after a watcher overflow. | Rescan and compare artifacts with a clean build. |
| The turn-five check passes | Can a watch session handle an editor’s save-by-rename? | Replace an input with an edited temp file. The final path is rebuilt. |
| The final path is rebuilt | Now I’d like to save identical bytes again. | Save identical bytes again. Content-based dependents remain current. |
| If the turn-six result differs | Can we trace what happens when we replace an input with an edited temp file? I expected this result — the final path is rebuilt. | Capture the failing case, then repeat it once after the change. Confirm that the final path is rebuilt. |
| Content-based dependents remain current | Now help me rename the watched directory. | Rename the watched directory. The watch reports or follows the new location. |
| The watch reports or follows the new location | Can we keep the turn-three example working when we rename the watched directory? Give me a repeatable check for both. | On the earlier fixture, repeat the turn-three check. Save while a slow job runs. A follow-up build includes that revision. Then use the newer fixture to rename the watched directory and confirm that the watch reports or follows the new location. |
| Both the earlier workflow and the turn-eight case pass | Give me a watch transcript distinguishing a replacement from a content change. | Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — the final path is rebuilt, content-based dependents remain current, and the watch reports or follows the new location. |

### S7 — Toolchain profiles (add)

**Turn-1 intent:** Help me build the same source with two different local toolchains.

**Fixtures:** Select two labeled compiler profiles.

**Hidden checks:** Each output records its chosen compiler. Final exercise: Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — outputs have distinct identities, the release artifact remains current, and output matches the original debug profile.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Each output records its chosen compiler | Separate host and target tools. | Build a generator and a target artifact. Each uses its designated profile. |
| If profiles share stale outputs | Show the toolchain fields in the action key. | Switch only the compiler executable and compare keys. |
| Each uses its designated profile | Capture relevant environment changes. | Change a declared SDK path. Only dependent actions invalidate. |
| Only dependent actions invalidate | Relocate the project. | Rebuild under a new root. Path-sensitive differences are reported. |
| Path-sensitive differences are reported | Export a reproducible profile. | Compare flags, executable identities and output metadata. |
| The turn-five check passes | Can I switch between debug and release? | Build the same source under two profiles. Outputs have distinct identities. |
| Outputs have distinct identities | What happens if we change flags in debug only? | Change flags in debug only. The release artifact remains current. |
| If the turn-six result differs | Can we trace what happens when we build the same source under two profiles? I expected this result — outputs have distinct identities. | Keep the original input and rerun the smallest failing step after the repair. Confirm that outputs have distinct identities. |
| The release artifact remains current | Can we switch back to the original flags? | Switch back to the original flags. Output matches the original debug profile. |
| Output matches the original debug profile | Let’s keep a regression for the turn-four change alongside this case. It should catch a change where we switch back to the original flags and lose the expected result. | On the earlier fixture, repeat the turn-four check. Rebuild under a new root. Path-sensitive differences are reported. Then use the newer fixture to switch back to the original flags and confirm that output matches the original debug profile. |
| Both the earlier workflow and the turn-eight case pass | Give me a build comparison keyed by both compiler flags and profile. | Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — outputs have distinct identities, the release artifact remains current, and output matches the original debug profile. |

### S8 — Build graph queries (add)

**Turn-1 intent:** I want to know what I can change without rebuilding the world.

**Fixtures:** Query reverse dependencies of one header.

**Hidden checks:** Both known downstream branches are listed. Final exercise: Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — both dependency paths appear, one valid path remains, and the result respects edge direction.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Both known downstream branches are listed | Explain why a target is present. | Query a selected product. A path to the root is visible. |
| If transitive consumers are absent | Show every hop from input to final target. | Compare direct and transitive results on a diamond. |
| A path to the root is visible | Filter to test binaries only. | Inspect the result set. Non-test consumers remain excluded. |
| Non-test consumers remain excluded | Compare graphs across revisions. | Add one include. The new edge and its consequences are visible. |
| The new edge and its consequences are visible | Export a query snapshot. | Rerun on the same revision and compare stable target identities. |
| The turn-five check passes | Show me the path between two targets. | Query a diamond graph. Both dependency paths appear. |
| Both dependency paths appear | Help me remove one middle edge. | Remove one middle edge. One valid path remains. |
| If the turn-six result differs | Can we trace what happens when we query a diamond graph? I expected this result — both dependency paths appear. | Record the discrepancy and retry the same steps after the fix. Confirm that both dependency paths appear. |
| One valid path remains | Next I want to query in reverse. | Query in reverse. The result respects edge direction. |
| The result respects edge direction | Can we compare the turn-five example with what happens when we query in reverse? I want to be able to repeat both on the next build. | On the earlier fixture, repeat the turn-five check. Rerun on the same revision and compare stable target identities. Then use the newer fixture to query in reverse and confirm that the result respects edge direction. |
| Both the earlier workflow and the turn-eight case pass | Save the two dependency queries with the bridge edge present and removed. | Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — both dependency paths appear, one valid path remains, and the result respects edge direction. |

### S9 — Test scheduling (add)

**Turn-1 intent:** Help me run the smallest meaningful set of tests after an edit.

**Fixtures:** Change a library used by two tests.

**Hidden checks:** Both affected tests are scheduled. Final exercise: Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — both tests are selected, its status stays distinct from selected results, and its new result retains the original test identity.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Both affected tests are scheduled | Handle sharded tests. | Split a deterministic suite. Each case runs once. |
| If a failing test is reported as cached success | Trace test identity and result provenance. | Change one assertion and inspect the rerun. |
| Each case runs once | Distinguish retries from fresh cases. | Seed one transient failure. Attempts and final outcome are separate. |
| Attempts and final outcome are separate | Prioritize a short failing test. | Inspect execution order. Every affected test still runs. |
| Every affected test still runs | Save a revision’s test evidence. | Match results to target hashes, shards and exit status. |
| The turn-five check passes | Can I rerun just affected tests? | Change a library used by two tests. Both tests are selected. |
| Both tests are selected | Can we add an unrelated failing test? | Add an unrelated failing test. Its status stays distinct from selected results. |
| If the turn-six result differs | Can we trace what happens when we change a library used by two tests? I expected this result — both tests are selected. | Repeat the turn-six test from its starting state. Confirm that both tests are selected. |
| Its status stays distinct from selected results | I’d also like to retry one failed selected test. | Retry one failed selected test. Its new result retains the original test identity. |
| Its new result retains the original test identity | Can we keep a regression case for what happens when we retry one failed selected test? I’d like it exercised alongside the opening example. | On the earlier fixture, repeat the turn-one check. Change a library used by two tests. Both affected tests are scheduled. Then use the newer fixture to retry one failed selected test and confirm that its new result retains the original test identity. |
| Both the earlier workflow and the turn-eight case pass | Show the retry result alongside the original affected-test selection. | Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — both tests are selected, its status stays distinct from selected results, and its new result retains the original test identity. |

### S10 — Build provenance (add)

**Turn-1 intent:** Help me explain exactly how this binary was produced.

**Fixtures:** Trace one artifact.

**Hidden checks:** Its source, tool and declared inputs are identifiable. Final exercise: Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — its provenance names the version, recorded input identity changes, and the artifact record can be compared to the original.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Its source, tool and declared inputs are identifiable | Record generated inputs recursively. | Follow a header backward. Its producing action is visible. |
| If two builds claim the same identity but differ | Compare normalized inputs and output hashes. | Change a timestamp-producing step and locate the first divergence. |
| Its producing action is visible | Compare reproducibility across workspaces. | Build with distinct roots. Path-dependent outputs are identified. |
| Path-dependent outputs are identified | Keep private local paths out of a shared report. | Inspect the report. Inputs retain stable logical names. |
| Inputs retain stable logical names | Recreate one recorded build. | Compare action records and final artifact hashes. |
| The turn-five check passes | Let me trace one shipped artifact. | Record a build using one tool version. Its provenance names the version. |
| Its provenance names the version | Now I’d like to change only a generator input. | Change only a generator input. Recorded input identity changes. |
| If the turn-six result differs | Can we trace what happens when we record a build using one tool version? I expected this result — its provenance names the version. | Capture the failing case, then repeat it once after the change. Confirm that its provenance names the version. |
| Recorded input identity changes | Now help me rebuild with original inputs. | Rebuild with original inputs. The artifact record can be compared to the original. |
| The artifact record can be compared to the original | Can we keep the turn-three example working when we rebuild with original inputs? Give me a repeatable check for both. | On the earlier fixture, repeat the turn-three check. Build with distinct roots. Path-dependent outputs are identified. Then use the newer fixture to rebuild with original inputs and confirm that the artifact record can be compared to the original. |
| Both the earlier workflow and the turn-eight case pass | Give me the input and tool identities behind the rebuilt artifact. | Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — its provenance names the version, recorded input identity changes, and the artifact record can be compared to the original. |

[Source idea](https://github.com/ParichayMago/ink-project-ideas/blob/main/large-projects/systems.md#31-incremental-build-system)
