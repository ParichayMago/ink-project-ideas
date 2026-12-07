# Systems and developer tools

[Browse all 50 projects](README.md) · [How to choose a follow-up](README.md#using-a-milestone)

## 31. Incremental build system

A developer rebuilds just the outputs affected by an edit and can explain each rebuild decision.

**Engineering depth.** Discovered dependencies, parallel scheduling, cache keys, and interrupted builds threaten correctness.

**Milestones** — [Build graph](#311-build-graph) · [Generated files](#312-generated-files) · [Precise invalidation](#313-precise-invalidation) · [Parallel scheduling](#314-parallel-scheduling) · [Parallel cached builds](#315-parallel-cached-builds) · [File watching](#316-file-watching) · [Toolchain profiles](#317-toolchain-profiles) · [Build graph queries](#318-build-graph-queries) · [Test scheduling](#319-test-scheduling) · [Build provenance](#3110-build-provenance)

### 31.1 Build graph

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Build this little mixed-language project and tell me what depends on what. | Use a diamond dependency. Build twice and inspect which commands ran each time and the resulting artifact hashes. |
| 2 | If the opening check passes | Show how this target reached the shared dependency. | Trace both arms of the diamond to one build action. |
| 2 | If the same producer launches twice | Treat the shared dependency as one piece of work. | Count its invocations under a parallel diamond build. |
| 3 | The shared dependency runs once | Build just the small target I changed. | Count executed commands and compare unrelated artifacts. |
| 4 | An isolated rebuild touches the intended targets | Catch a dependency cycle before starting work. | Add a cycle and inspect the reported path. |
| 5 | A cycle is reported before work starts | Explain why the second unchanged build did nothing. | Compare graph, output hashes and command count. |
| 6 | The turn-five check passes | Let me request two targets sharing one input. | Build two leaves with a shared generator. The generator runs once. |
| 7 | The generator runs once | Can we request only the second leaf? | Request only the second leaf. The first leaf stays idle. |
| 7 | If the turn-six result differs | Can we trace what happens when we build two leaves with a shared generator? I expected this result — the generator runs once. | Repeat the turn-six test from its starting state. Confirm that the generator runs once. |
| 8 | The first leaf stays idle | I’d also like to change the shared input. | Change the shared input. Both requested descendants become stale. |
| 9 | Both requested descendants become stale | Can we keep a regression case for what happens when we change the shared input? I’d like it exercised alongside the opening example. | On the earlier fixture, repeat the turn-one check. Use a diamond dependency. Build twice and inspect which commands ran each time and the resulting artifact hashes. Then use the newer fixture to change the shared input and confirm that both requested descendants become stale. |
| 10 | Both the earlier workflow and the turn-eight case pass | Give me a minimal build showing the shared generator runs once. | Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — the generator runs once, the first leaf stays idle, and both requested descendants become stale. |

### 31.2 Generated files

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help me build a project whose input files are themselves produced by other tools. | Generate a header and consume it from two sources on a clean tree. Confirm the generator finishes before either consumer and runs only once. |
| 2 | If the opening check passes | Order consumers behind their generator. | Run with parallel workers and inspect start times. |
| 2 | If the first clean build races a generator | Make its consumers wait for the generated file. | Repeat from an empty output tree and inspect ordering and hashes. |
| 3 | The generator completes before its consumers | Make a removed generated output rebuild itself. | Delete only the header and compare final artifacts. |
| 4 | Deleting its product triggers a rebuild | Show me which action claims an output twice. | Add a second producer and inspect the conflict. |
| 5 | Duplicate producers are diagnosed | Move the generated directory. | Rebuild cleanly and inspect recorded dependencies for old paths. |
| 6 | The turn-five check passes | Can a generator stop producing a former output? | Generate two headers from a manifest. Both headers are tracked. |
| 7 | Both headers are tracked | Now I’d like to remove one manifest entry. | Remove one manifest entry. The obsolete header is identified. |
| 7 | If the turn-six result differs | Can we trace what happens when we generate two headers from a manifest? I expected this result — both headers are tracked. | Capture the failing case, then repeat it once after the change. Confirm that both headers are tracked. |
| 8 | The obsolete header is identified | Now help me rebuild its previous consumer. | Rebuild its previous consumer. The missing input is reported at that edge. |
| 9 | The missing input is reported at that edge | Can we keep the turn-three example working when we rebuild its previous consumer? Give me a repeatable check for both. | On the earlier fixture, repeat the turn-three check. Delete only the header and compare final artifacts. Then use the newer fixture to rebuild its previous consumer and confirm that the missing input is reported at that edge. |
| 10 | Both the earlier workflow and the turn-eight case pass | Show me which consumer still needs the obsolete generated header. | Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — both headers are tracked, the obsolete header is identified, and the missing input is reported at that edge. |

### 31.3 Precise invalidation

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Editing one generated header sometimes leaves stale output. Help me catch it. | Change an indirectly included header and a build flag separately. Compare outputs with a clean build and inspect the reasons for each rebuild. |
| 2 | If the opening check passes | Distinguish command-line changes from input edits. | Change a flag and inspect the rebuild explanation. |
| 2 | If an indirectly included header stays stale | Trace how that header entered the action’s dependencies. | Edit it alone and compare incremental output with a clean build. |
| 3 | Edited flags change the expected keys | Track an include discovered only during compilation. | Edit an indirect header and compare with a clean build. |
| 4 | Indirect headers invalidate their consumers | Ignore an output timestamp touch when the bytes agree under content tracking. | Compare command counts before and after touching it. |
| 5 | Content tracking distinguishes a touch from an edit | Diagnose an unnecessary rebuild. | Repeat the same build environment and inspect the first differing key component. |
| 6 | The turn-five check passes | Can a config edit invalidate only its readers? | Change one option used by target A. A is reconsidered. |
| 7 | A is reconsidered | What happens if we change an unused option? | Change an unused option. Neither independent target runs. |
| 7 | If the turn-six result differs | Can we trace what happens when we change one option used by target A? I expected this result — A is reconsidered. | Keep the original input and rerun the smallest failing step after the repair. Confirm that A is reconsidered. |
| 8 | Neither independent target runs | Can we restore the first value? | Restore the first value. Reused output matches that configuration. |
| 9 | Reused output matches that configuration | Let’s keep a regression for the turn-four change alongside this case. It should catch a change where we restore the first value and lose the expected result. | On the earlier fixture, repeat the turn-four check. Compare command counts before and after touching it. Then use the newer fixture to restore the first value and confirm that reused output matches that configuration. |
| 10 | Both the earlier workflow and the turn-eight case pass | Give me an invalidation trace for the changed option and the unused one. | Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — A is reconsidered, neither independent target runs, and reused output matches that configuration. |

### 31.4 Parallel scheduling

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | I want the build to finish quickly and still tell me where it failed. | Run two independent slow tasks feeding one final consumer. Measure overlap between producers and confirm the consumer starts after both finish. |
| 2 | If the opening check passes | Show what is waiting on the critical path. | Compare displayed dependencies with actual job start and end times. |
| 2 | If a consumer starts after its producer failed | Follow the failure down the dependency chain. | Fail one producer and compare blocked versus independent actions. |
| 3 | The critical path is explainable | Keep worker limits predictable. | Run with one and four slots and inspect peak concurrency. |
| 4 | Worker concurrency obeys the limit | Stop downstream work after one producer fails. | Introduce a controlled compile error and inspect which tasks still finish. |
| 5 | Dependent tasks stop on failure | Retry after correcting that source. | Compare executed jobs and final bytes against a clean build. |
| 6 | The turn-five check passes | Can a resource-heavy task reserve two slots? | Give a three-slot pool two two-slot jobs. They never overlap. |
| 7 | They never overlap | Help me add a one-slot job. | Add a one-slot job. It can fill the spare slot. |
| 7 | If the turn-six result differs | Can we trace what happens when we give a three-slot pool two two-slot jobs? I expected this result — they never overlap. | Record the discrepancy and retry the same steps after the fix. Confirm that they never overlap. |
| 8 | It can fill the spare slot | Next I want to cancel the running heavy job. | Cancel the running heavy job. Its reserved capacity is released. |
| 9 | Its reserved capacity is released | Can we compare the turn-five example with what happens when we cancel the running heavy job? I want to be able to repeat both on the next build. | On the earlier fixture, repeat the turn-five check. Compare executed jobs and final bytes against a clean build. Then use the newer fixture to cancel the running heavy job and confirm that its reserved capacity is released. |
| 10 | Both the earlier workflow and the turn-eight case pass | Make a timeline showing pool occupancy around the cancelled job. | Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — they never overlap, it can fill the spare slot, and its reserved capacity is released. |

### 31.5 Parallel cached builds

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | I want repeated builds to stay reliable across workers and cancellations. | Interrupt a job while writing output, then rebuild concurrently. Verify the partial artifact misses the cache and the final result matches a clean build. |
| 2 | If the opening check passes | Share one cached result between two clean workspaces. | Compare retrieved outputs and normalized keys. |
| 2 | If an interrupted result looks like a cache hit | Publish only completed, verified outputs. | Cancel during a staged write and compare retry output with a clean build. |
| 3 | Both workspaces retrieve the right artifact | Reject an incomplete cache entry. | Truncate a disposable cached object and inspect the recovery. |
| 4 | Damaged cache entries are rejected | Avoid publishing partial output after cancellation. | Interrupt a producer while it writes and rerun. |
| 5 | A cancelled producer leaves no valid cache hit | Compare a parallel cached build to a serial clean build. | Check artifact hashes and a small executable’s observed result. |
| 6 | The turn-five check passes | Can identical workers publish one cache key? | Request the same output on two workers. Resulting bytes agree. |
| 7 | Resulting bytes agree | Can we interrupt one publisher before completion? | Interrupt one publisher before completion. No partial entry becomes a hit. |
| 7 | If the turn-six result differs | Can we trace what happens when we request the same output on two workers? I expected this result — resulting bytes agree. | Repeat the turn-six test from its starting state. Confirm that resulting bytes agree. |
| 8 | No partial entry becomes a hit | I’d also like to rebuild on a clean third worker. | Rebuild on a clean third worker. The verified complete output is reused. |
| 9 | The verified complete output is reused | Can we keep a regression case for what happens when we rebuild on a clean third worker? I’d like it exercised alongside the opening example. | On the earlier fixture, repeat the turn-one check. Interrupt a job while writing output, then rebuild concurrently. Verify the partial artifact misses the cache and the final result matches a clean build. Then use the newer fixture to rebuild on a clean third worker and confirm that the verified complete output is reused. |
| 10 | Both the earlier workflow and the turn-eight case pass | Show a clean worker accepting the complete artifact after an interrupted publication. | Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — resulting bytes agree, no partial entry becomes a hit, and the verified complete output is reused. |

### 31.6 File watching

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help me stay in a fast edit-build loop. | Save a source file twice quickly. The final artifact reflects the latest bytes. |
| 2 | The final artifact reflects the latest bytes | Coalesce a burst of changes. | Edit three inputs together. The consumer sees a consistent final set. |
| 2 | If a save is missed | Compare filesystem events with content snapshots. | Test direct write and editor-style atomic replacement. |
| 3 | The consumer sees a consistent final set | Queue changes during compilation. | Save while a slow job runs. A follow-up build includes that revision. |
| 4 | A follow-up build includes that revision | Ignore the build’s own outputs. | Watch a generated directory. The build reaches idle. |
| 5 | The build reaches idle | Recover after a watcher overflow. | Rescan and compare artifacts with a clean build. |
| 6 | The turn-five check passes | Can a watch session handle an editor’s save-by-rename? | Replace an input with an edited temp file. The final path is rebuilt. |
| 7 | The final path is rebuilt | Now I’d like to save identical bytes again. | Save identical bytes again. Content-based dependents remain current. |
| 7 | If the turn-six result differs | Can we trace what happens when we replace an input with an edited temp file? I expected this result — the final path is rebuilt. | Capture the failing case, then repeat it once after the change. Confirm that the final path is rebuilt. |
| 8 | Content-based dependents remain current | Now help me rename the watched directory. | Rename the watched directory. The watch reports or follows the new location. |
| 9 | The watch reports or follows the new location | Can we keep the turn-three example working when we rename the watched directory? Give me a repeatable check for both. | On the earlier fixture, repeat the turn-three check. Save while a slow job runs. A follow-up build includes that revision. Then use the newer fixture to rename the watched directory and confirm that the watch reports or follows the new location. |
| 10 | Both the earlier workflow and the turn-eight case pass | Give me a watch transcript distinguishing a replacement from a content change. | Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — the final path is rebuilt, content-based dependents remain current, and the watch reports or follows the new location. |

### 31.7 Toolchain profiles

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help me build the same source with two different local toolchains. | Select two labeled compiler profiles. Each output records its chosen compiler. |
| 2 | Each output records its chosen compiler | Separate host and target tools. | Build a generator and a target artifact. Each uses its designated profile. |
| 2 | If profiles share stale outputs | Show the toolchain fields in the action key. | Switch only the compiler executable and compare keys. |
| 3 | Each uses its designated profile | Capture relevant environment changes. | Change a declared SDK path. Only dependent actions invalidate. |
| 4 | Only dependent actions invalidate | Relocate the project. | Rebuild under a new root. Path-sensitive differences are reported. |
| 5 | Path-sensitive differences are reported | Export a reproducible profile. | Compare flags, executable identities and output metadata. |
| 6 | The turn-five check passes | Can I switch between debug and release? | Build the same source under two profiles. Outputs have distinct identities. |
| 7 | Outputs have distinct identities | What happens if we change flags in debug only? | Change flags in debug only. The release artifact remains current. |
| 7 | If the turn-six result differs | Can we trace what happens when we build the same source under two profiles? I expected this result — outputs have distinct identities. | Keep the original input and rerun the smallest failing step after the repair. Confirm that outputs have distinct identities. |
| 8 | The release artifact remains current | Can we switch back to the original flags? | Switch back to the original flags. Output matches the original debug profile. |
| 9 | Output matches the original debug profile | Let’s keep a regression for the turn-four change alongside this case. It should catch a change where we switch back to the original flags and lose the expected result. | On the earlier fixture, repeat the turn-four check. Rebuild under a new root. Path-sensitive differences are reported. Then use the newer fixture to switch back to the original flags and confirm that output matches the original debug profile. |
| 10 | Both the earlier workflow and the turn-eight case pass | Give me a build comparison keyed by both compiler flags and profile. | Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — outputs have distinct identities, the release artifact remains current, and output matches the original debug profile. |

### 31.8 Build graph queries

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | I want to know what I can change without rebuilding the world. | Query reverse dependencies of one header. Both known downstream branches are listed. |
| 2 | Both known downstream branches are listed | Explain why a target is present. | Query a selected product. A path to the root is visible. |
| 2 | If transitive consumers are absent | Show every hop from input to final target. | Compare direct and transitive results on a diamond. |
| 3 | A path to the root is visible | Filter to test binaries only. | Inspect the result set. Non-test consumers remain excluded. |
| 4 | Non-test consumers remain excluded | Compare graphs across revisions. | Add one include. The new edge and its consequences are visible. |
| 5 | The new edge and its consequences are visible | Export a query snapshot. | Rerun on the same revision and compare stable target identities. |
| 6 | The turn-five check passes | Show me the path between two targets. | Query a diamond graph. Both dependency paths appear. |
| 7 | Both dependency paths appear | Help me remove one middle edge. | Remove one middle edge. One valid path remains. |
| 7 | If the turn-six result differs | Can we trace what happens when we query a diamond graph? I expected this result — both dependency paths appear. | Record the discrepancy and retry the same steps after the fix. Confirm that both dependency paths appear. |
| 8 | One valid path remains | Next I want to query in reverse. | Query in reverse. The result respects edge direction. |
| 9 | The result respects edge direction | Can we compare the turn-five example with what happens when we query in reverse? I want to be able to repeat both on the next build. | On the earlier fixture, repeat the turn-five check. Rerun on the same revision and compare stable target identities. Then use the newer fixture to query in reverse and confirm that the result respects edge direction. |
| 10 | Both the earlier workflow and the turn-eight case pass | Save the two dependency queries with the bridge edge present and removed. | Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — both dependency paths appear, one valid path remains, and the result respects edge direction. |

### 31.9 Test scheduling

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help me run the smallest meaningful set of tests after an edit. | Change a library used by two tests. Both affected tests are scheduled. |
| 2 | Both affected tests are scheduled | Handle sharded tests. | Split a deterministic suite. Each case runs once. |
| 2 | If a failing test is reported as cached success | Trace test identity and result provenance. | Change one assertion and inspect the rerun. |
| 3 | Each case runs once | Distinguish retries from fresh cases. | Seed one transient failure. Attempts and final outcome are separate. |
| 4 | Attempts and final outcome are separate | Prioritize a short failing test. | Inspect execution order. Every affected test still runs. |
| 5 | Every affected test still runs | Save a revision’s test evidence. | Match results to target hashes, shards and exit status. |
| 6 | The turn-five check passes | Can I rerun just affected tests? | Change a library used by two tests. Both tests are selected. |
| 7 | Both tests are selected | Can we add an unrelated failing test? | Add an unrelated failing test. Its status stays distinct from selected results. |
| 7 | If the turn-six result differs | Can we trace what happens when we change a library used by two tests? I expected this result — both tests are selected. | Repeat the turn-six test from its starting state. Confirm that both tests are selected. |
| 8 | Its status stays distinct from selected results | I’d also like to retry one failed selected test. | Retry one failed selected test. Its new result retains the original test identity. |
| 9 | Its new result retains the original test identity | Can we keep a regression case for what happens when we retry one failed selected test? I’d like it exercised alongside the opening example. | On the earlier fixture, repeat the turn-one check. Change a library used by two tests. Both affected tests are scheduled. Then use the newer fixture to retry one failed selected test and confirm that its new result retains the original test identity. |
| 10 | Both the earlier workflow and the turn-eight case pass | Show the retry result alongside the original affected-test selection. | Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — both tests are selected, its status stays distinct from selected results, and its new result retains the original test identity. |

### 31.10 Build provenance

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help me explain exactly how this binary was produced. | Trace one artifact. Its source, tool and declared inputs are identifiable. |
| 2 | Its source, tool and declared inputs are identifiable | Record generated inputs recursively. | Follow a header backward. Its producing action is visible. |
| 2 | If two builds claim the same identity but differ | Compare normalized inputs and output hashes. | Change a timestamp-producing step and locate the first divergence. |
| 3 | Its producing action is visible | Compare reproducibility across workspaces. | Build with distinct roots. Path-dependent outputs are identified. |
| 4 | Path-dependent outputs are identified | Keep private local paths out of a shared report. | Inspect the report. Inputs retain stable logical names. |
| 5 | Inputs retain stable logical names | Recreate one recorded build. | Compare action records and final artifact hashes. |
| 6 | The turn-five check passes | Let me trace one shipped artifact. | Record a build using one tool version. Its provenance names the version. |
| 7 | Its provenance names the version | Now I’d like to change only a generator input. | Change only a generator input. Recorded input identity changes. |
| 7 | If the turn-six result differs | Can we trace what happens when we record a build using one tool version? I expected this result — its provenance names the version. | Capture the failing case, then repeat it once after the change. Confirm that its provenance names the version. |
| 8 | Recorded input identity changes | Now help me rebuild with original inputs. | Rebuild with original inputs. The artifact record can be compared to the original. |
| 9 | The artifact record can be compared to the original | Can we keep the turn-three example working when we rebuild with original inputs? Give me a repeatable check for both. | On the earlier fixture, repeat the turn-three check. Build with distinct roots. Path-dependent outputs are identified. Then use the newer fixture to rebuild with original inputs and confirm that the artifact record can be compared to the original. |
| 10 | Both the earlier workflow and the turn-eight case pass | Give me the input and tool identities behind the rebuilt artifact. | Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — its provenance names the version, recorded input identity changes, and the artifact record can be compared to the original. |

## 32. Time-travel debugger for a toy runtime

A language developer can move backward through their own programs to find the write that changed a value.

**Engineering depth.** Checkpointing, input capture, state reconstruction, and source mapping become intertwined as executions grow.

**Milestones** — [Step and inspect](#321-step-and-inspect) · [Watches and stop conditions](#322-watches-and-stop-conditions) · [Reverse execution](#323-reverse-execution) · [Branch a debugging experiment](#324-branch-a-debugging-experiment) · [Long recording](#325-long-recording) · [Conditional breakpoints](#326-conditional-breakpoints) · [Source maps](#327-source-maps) · [Timeline queries](#328-timeline-queries) · [Cooperative task debugging](#329-cooperative-task-debugging) · [Trace minimization](#3210-trace-minimization)

### 32.1 Step and inspect

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Let me step through my bytecode program and watch one variable change. | Run a loop with known values. Set a source breakpoint inside a called function and compare stack frames with expected calls. |
| 2 | If the opening check passes | Compare a local with a same-named variable in its caller. | Stop inside the callee and inspect both frames. |
| 2 | If the wrong local appears in the debugger | Identify the frame behind the selected variable. | Pause in nested calls with same-named locals and distinct values. |
| 3 | Locals are attached to the right frames | Step past a call without skipping its result. | Compare source position and return value. |
| 4 | Stepping over a call preserves its return | Keep breakpoints on the intended line after a restart. | Set two breaks and verify stop order. |
| 5 | Breakpoints survive restarting the program | Show the instruction behind an ambiguous source line. | Match instruction offsets to one repeated line number. |
| 6 | The turn-five check passes | Can I inspect two variables with the same name? | Pause inside a nested toy scope. The inner binding is identified. |
| 7 | The inner binding is identified | Now I’d like to step out of the scope. | Step out of the scope. The outer value becomes active. |
| 7 | If the turn-six result differs | Can we trace what happens when we pause inside a nested toy scope? I expected this result — the inner binding is identified. | Capture the failing case, then repeat it once after the change. Confirm that the inner binding is identified. |
| 8 | The outer value becomes active | Now help me revisit the earlier event. | Revisit the earlier event. The inner value returns in its own scope. |
| 9 | The inner value returns in its own scope | Can we keep the turn-three example working when we revisit the earlier event? Give me a repeatable check for both. | On the earlier fixture, repeat the turn-three check. Compare source position and return value. Then use the newer fixture to revisit the earlier event and confirm that the inner value returns in its own scope. |
| 10 | Both the earlier workflow and the turn-eight case pass | Give me a short recording showing both bindings and their scopes. | Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — the inner binding is identified, the outer value becomes active, and the inner value returns in its own scope. |

### 32.2 Watches and stop conditions

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help me catch the moment a program changes state in an unexpected way. | Watch a variable that changes on two iterations of a short loop. Check the stopped frame, old value and new value at each of the two writes. |
| 2 | If the opening check passes | Stop only when its value becomes negative. | Inspect the triggering write and call stack. |
| 2 | If the watch fires in a different invocation | Keep the watched location tied to its intended frame. | Use two recursive frames with different variable histories. |
| 3 | The watched value stops at the intended write | Ignore writes that repeat the current value. | Count stops for a repeated assignment. |
| 4 | Repeat assignments can be ignored | Scope a watch to one invocation. | Use recursion and inspect the frame that fired. |
| 5 | A watch can be scoped to one invocation | Remove a watch while paused. | Continue and compare remaining stops with a reference run. |
| 6 | The turn-five check passes | Can a watch handle a variable before assignment? | Watch a variable before its first write. The value is marked unavailable. |
| 7 | The value is marked unavailable | What happens if we step through assignment? | Step through assignment. The value appears at the write. |
| 7 | If the turn-six result differs | Can we trace what happens when we watch a variable before its first write? I expected this result — the value is marked unavailable. | Keep the original input and rerun the smallest failing step after the repair. Confirm that the value is marked unavailable. |
| 8 | The value appears at the write | Can we leave the owning frame? | Leave the owning frame. The watch reports its scope change. |
| 9 | The watch reports its scope change | Let’s keep a regression for the turn-four change alongside this case. It should catch a change where we leave the owning frame and lose the expected result. | On the earlier fixture, repeat the turn-four check. Use recursion and inspect the frame that fired. Then use the newer fixture to leave the owning frame and confirm that the watch reports its scope change. |
| 10 | Both the earlier workflow and the turn-eight case pass | Show a watch moving from unavailable through assigned to out of scope. | Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — the value is marked unavailable, the value appears at the write, and the watch reports its scope change. |

### 32.3 Reverse execution

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | I know this value is wrong now. Take me back to the write that changed it. | Record a small program with a seeded random input. Step backward across the write and forward. Compare variables and instruction position. |
| 2 | If the opening check passes | Go back across a function return. | Check the caller and callee locals against their recorded values. |
| 2 | If reverse-step changes the next input | Replay the recorded read at that instruction. | Step backward and forward across a read and compare its bytes. |
| 3 | Reverse execution restores the caller | Find the most recent write to one array element. | Modify adjacent elements and inspect the selected writer. |
| 4 | A write to the chosen element can be located | Replay an input read without requesting new input. | Compare recorded bytes and program output. |
| 5 | Forward replay reuses recorded input | Return to the original stop after stepping backward. | Compare instruction position, stack and visible memory. |
| 6 | The turn-five check passes | Can I step back over a toy function call? | Record a function that increments a local. Its return value is visible. |
| 7 | Its return value is visible | Help me step back into the call. | Step back into the call. The original local reappears. |
| 7 | If the turn-six result differs | Can we trace what happens when we record a function that increments a local? I expected this result — its return value is visible. | Record the discrepancy and retry the same steps after the fix. Confirm that its return value is visible. |
| 8 | The original local reappears | Next I want to run forward again. | Run forward again. The same return event is reached. |
| 9 | The same return event is reached | Can we compare the turn-five example with what happens when we run forward again? I want to be able to repeat both on the next build. | On the earlier fixture, repeat the turn-five check. Compare instruction position, stack and visible memory. Then use the newer fixture to run forward again and confirm that the same return event is reached. |
| 10 | Both the earlier workflow and the turn-eight case pass | Make a reverse-step trace with the call and its return labeled. | Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — its return value is visible, the original local reappears, and the same return event is reached. |

### 32.4 Branch a debugging experiment

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | I want to test a hypothesis from a paused point without destroying the original recording. | Fork a paused toy program and change one variable in the fork. Replay both paths and compare the first changed variable and the original path’s output. |
| 2 | If the opening check passes | Keep the original path available. | Alternate histories and compare the variable and output. |
| 2 | If changing the fork changes the original history | Isolate the edited checkpoint from its parent. | Compare both variables and outputs after changing just the fork. |
| 3 | Both histories remain accessible | Mark the first divergent instruction. | Inspect both states immediately before and after it. |
| 4 | The first point of divergence is known | Change a second input only in the experimental path. | Verify the original input log remains byte-identical. |
| 5 | A second input change stays in the fork | Save and reopen both histories. | Compare branch ancestry and terminal values. |
| 6 | The turn-five check passes | Let me compare two experimental branches. | Branch before an integer choice. Both branches share the prefix. |
| 7 | Both branches share the prefix | Can we change only one branch input? | Change only one branch input. Later toy states diverge. |
| 7 | If the turn-six result differs | Can we trace what happens when we branch before an integer choice? I expected this result — both branches share the prefix. | Repeat the turn-six test from its starting state. Confirm that both branches share the prefix. |
| 8 | Later toy states diverge | I’d also like to reopen the untouched branch. | Reopen the untouched branch. It retains its original result. |
| 9 | It retains its original result | Can we keep a regression case for what happens when we reopen the untouched branch? I’d like it exercised alongside the opening example. | On the earlier fixture, repeat the turn-one check. Fork a paused toy program and change one variable in the fork. Replay both paths and compare the first changed variable and the original path’s output. Then use the newer fixture to reopen the untouched branch and confirm that it retains its original result. |
| 10 | Both the earlier workflow and the turn-eight case pass | Give me both branches from their common recorded event. | Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — both branches share the prefix, later toy states diverge, and it retains its original result. |

### 32.5 Long recording

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help me replay yesterday’s run without keeping every machine state in memory. | Save a long trace with checkpoints. Open it in a fresh process and compare reconstructed states at several positions with the original recording. |
| 2 | If the opening check passes | Jump to a checkpoint near the end. | Compare the state with a sequential replay at that position. |
| 2 | If checkpoint replay diverges | Locate the first instruction whose reconstructed state differs. | Compare a checkpoint replay with forward execution around a recorded input. |
| 3 | A late checkpoint reconstructs the reference state | Handle a runtime version mismatch explicitly. | Open a trace under a deliberately incompatible toy instruction set. |
| 4 | Incompatible traces are identifiable | Recover useful evidence from an incomplete recording. | Truncate a copy at a record boundary and inspect the last reachable stop. |
| 5 | A partial recording has a clear last valid stop | Repeat a trace query after a clean restart. | Compare the writer, stack and state checksum across processes. |
| 6 | The turn-five check passes | Can an old bookmark survive trace compaction? | Mark an early event in a long toy loop. The bookmark has a stable event ID. |
| 7 | The bookmark has a stable event ID | Now I’d like to compact the recording. | Compact the recording. The bookmark resolves or reports its retention boundary. |
| 7 | If the turn-six result differs | Can we trace what happens when we mark an early event in a long toy loop? I expected this result — the bookmark has a stable event ID. | Capture the failing case, then repeat it once after the change. Confirm that the bookmark has a stable event ID. |
| 8 | The bookmark resolves or reports its retention boundary | Now help me reopen a retained event. | Reopen a retained event. Its variables match the original snapshot. |
| 9 | Its variables match the original snapshot | Can we keep the turn-three example working when we reopen a retained event? Give me a repeatable check for both. | On the earlier fixture, repeat the turn-three check. Open a trace under a deliberately incompatible toy instruction set. Then use the newer fixture to reopen a retained event and confirm that its variables match the original snapshot. |
| 10 | Both the earlier workflow and the turn-eight case pass | Show a retained bookmark and the boundary of compacted history. | Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — the bookmark has a stable event ID, the bookmark resolves or reports its retention boundary, and its variables match the original snapshot. |

### 32.6 Conditional breakpoints

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help me stop at the interesting iteration in a long-running toy program. | Break when a loop variable equals seven. Execution pauses at that iteration. |
| 2 | Execution pauses at that iteration | Skip the first few hits. | Set a hit count. The stop index matches the setting. |
| 2 | If the stop sees another frame’s variable | Show the scope used in the condition. | Repeat the test inside a same-named nested loop. |
| 3 | The stop index matches the setting | Disable a breakpoint temporarily. | Run past its position. Other breakpoints still fire. |
| 4 | Other breakpoints still fire | Report an invalid expression without resuming. | Enter an unknown variable. Paused program state stays intact. |
| 5 | Paused program state stays intact | Save the breakpoint set. | Reopen and compare conditions, locations and hit settings. |
| 6 | The turn-five check passes | Let me break on the third matching iteration. | Run a toy counter through five matches. The third matching event stops. |
| 7 | The third matching event stops | What happens if we reset the hit counter? | Reset the hit counter. The same match is selected next run. |
| 7 | If the turn-six result differs | Can we trace what happens when we run a toy counter through five matches? I expected this result — the third matching event stops. | Keep the original input and rerun the smallest failing step after the repair. Confirm that the third matching event stops. |
| 8 | The same match is selected next run | Can we disable the breakpoint? | Disable the breakpoint. Execution reaches its normal end. |
| 9 | Execution reaches its normal end | Let’s keep a regression for the turn-four change alongside this case. It should catch a change where we disable the breakpoint and lose the expected result. | On the earlier fixture, repeat the turn-four check. Enter an unknown variable. Paused program state stays intact. Then use the newer fixture to disable the breakpoint and confirm that execution reaches its normal end. |
| 10 | Both the earlier workflow and the turn-eight case pass | Give me a conditional breakpoint fixture showing which hit stopped. | Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — the third matching event stops, the same match is selected next run, and execution reaches its normal end. |

### 32.7 Source maps

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help me debug generated bytecode using the source I recognize. | Map two instructions to one source line. Stepping shows their shared source span. |
| 2 | Stepping shows their shared source span | Step across an inlined expression. | Inspect logical frames. Its origin is visible. |
| 2 | If stops appear one line late | Display instruction offsets beside source spans. | Check the first and last instruction in a multi-instruction statement. |
| 3 | Its origin is visible | Handle an unmapped instruction. | Enter a generated prologue. Raw position remains inspectable. |
| 4 | Raw position remains inspectable | Detect a revised source file. | Open an old trace. Its source mismatch is visible. |
| 5 | Its source mismatch is visible | Export a portable source bundle. | Reopen elsewhere and compare the same recorded stops. |
| 6 | The turn-five check passes | Can several generated instructions map to one line? | Step a toy expression compiled into three operations. All operations identify the same source line. |
| 7 | All operations identify the same source line | Help me step by source line. | Step by source line. The group advances as a unit. |
| 7 | If the turn-six result differs | Can we trace what happens when we step a toy expression compiled into three operations? I expected this result — all operations identify the same source line. | Record the discrepancy and retry the same steps after the fix. Confirm that all operations identify the same source line. |
| 8 | The group advances as a unit | Next I want to select the middle instruction. | Select the middle instruction. Its precise generated location is shown. |
| 9 | Its precise generated location is shown | Can we compare the turn-five example with what happens when we select the middle instruction? I want to be able to repeat both on the next build. | On the earlier fixture, repeat the turn-five check. Reopen elsewhere and compare the same recorded stops. Then use the newer fixture to select the middle instruction and confirm that its precise generated location is shown. |
| 10 | Both the earlier workflow and the turn-eight case pass | Show me the generated instruction offsets for one source expression. | Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — all operations identify the same source line, the group advances as a unit, and its precise generated location is shown. |

### 32.8 Timeline queries

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help me find an event by what happened rather than by its instruction number. | Search for writes to a known variable. Matching event positions are returned in order. |
| 2 | Matching event positions are returned in order | Search only between bookmarks. | Compare results. Outside events are excluded. |
| 2 | If reused locations mix unrelated variables | Include lifetime and frame identity. | Search two invocations sharing local slots. |
| 3 | Outside events are excluded | Let me search for a value written at one particular source line. | Filter writes by value and source line. Results satisfy both. |
| 4 | Results satisfy both | Jump from a hit to the state before it. | Step once. The expected value changes. |
| 5 | The expected value changes | Save a useful query. | Reopen the trace and compare matched event IDs. |
| 6 | The turn-five check passes | Can I find the first write after a bookmark? | Mark a point before two writes. The query returns the earlier later write. |
| 7 | The query returns the earlier later write | Can we move the bookmark between writes? | Move the bookmark between writes. The second write becomes first. |
| 7 | If the turn-six result differs | Can we trace what happens when we mark a point before two writes? I expected this result — the query returns the earlier later write. | Repeat the turn-six test from its starting state. Confirm that the query returns the earlier later write. |
| 8 | The second write becomes first | I’d also like to restrict the query to another variable. | Restrict the query to another variable. Unrelated writes disappear. |
| 9 | Unrelated writes disappear | Can we keep a regression case for what happens when we restrict the query to another variable? I’d like it exercised alongside the opening example. | On the earlier fixture, repeat the turn-one check. Search for writes to a known variable. Matching event positions are returned in order. Then use the newer fixture to restrict the query to another variable and confirm that unrelated writes disappear. |
| 10 | Both the earlier workflow and the turn-eight case pass | Save the two first-write queries with their different bookmark positions. | Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — the query returns the earlier later write, the second write becomes first, and unrelated writes disappear. |

### 32.9 Cooperative task debugging

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help me understand two tasks taking turns in the toy runtime. | Run two labeled yielding tasks. Their scheduled order is visible. |
| 2 | Their scheduled order is visible | Step only the selected task. | Observe intervening scheduler events. The next selected-task stop is identifiable. |
| 2 | If task locals are mixed | Show the active task at each yield. | Pause at the same function in both tasks and compare locals. |
| 3 | The next selected-task stop is identifiable | Inspect a waiting task. | Follow its wait reason. The corresponding wake event is visible. |
| 4 | The corresponding wake event is visible | Reverse across a task switch. | Compare stacks. The earlier active task is restored. |
| 5 | The earlier active task is restored | Replay the same schedule. | Compare task order, outputs and final state. |
| 6 | The turn-five check passes | Let me follow one toy task through yields. | Run two named tasks that alternate. Events retain task identity. |
| 7 | Events retain task identity | Now I’d like to step over a yield for one task. | Step over a yield for one task. Its next selected event belongs to that task. |
| 7 | If the turn-six result differs | Can we trace what happens when we run two named tasks that alternate? I expected this result — events retain task identity. | Capture the failing case, then repeat it once after the change. Confirm that events retain task identity. |
| 8 | Its next selected event belongs to that task | Now help me inspect the other task at that point. | Inspect the other task at that point. Its saved locals match its last event. |
| 9 | Its saved locals match its last event | Can we keep the turn-three example working when we inspect the other task at that point? Give me a repeatable check for both. | On the earlier fixture, repeat the turn-three check. Follow its wait reason. The corresponding wake event is visible. Then use the newer fixture to inspect the other task at that point and confirm that its saved locals match its last event. |
| 10 | Both the earlier workflow and the turn-eight case pass | Give me a toy trace showing both tasks’ locals across one yield. | Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — events retain task identity, its next selected event belongs to that task, and its saved locals match its last event. |

### 32.10 Trace minimization

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help me share the shortest useful recording of a wrong result. | Select a failing interval. Its starting state and dependent inputs can be replayed. |
| 2 | Its starting state and dependent inputs can be replayed | Trim an irrelevant prefix. | Replay the range. The same wrong value appears. |
| 2 | If the shortened trace starts incorrectly | Identify state needed before the first kept event. | Compare the first reconstructed instruction with the full trace. |
| 3 | The same wrong value appears | Preserve a required external input. | Remove an unrelated read. Replay still reaches the target. |
| 4 | Replay still reaches the target | Verify a teammate can inspect it. | Open in a clean profile. Symbols and source positions resolve. |
| 5 | Symbols and source positions resolve | Compare original and minimal recordings. | Match the first failing instruction and its prior state. |
| 6 | The turn-five check passes | Can a minimized trace keep both sides of a change? | Mark a toy transition whose predecessor matters. The reduced trace explains both states. |
| 7 | The reduced trace explains both states | What happens if we remove an unrelated loop? | Remove an unrelated loop. The marked observation persists. |
| 7 | If the turn-six result differs | Can we trace what happens when we mark a toy transition whose predecessor matters? I expected this result — the reduced trace explains both states. | Keep the original input and rerun the smallest failing step after the repair. Confirm that the reduced trace explains both states. |
| 8 | The marked observation persists | Can we replay the reduced trace? | Replay the reduced trace. The same state transition remains inspectable. |
| 9 | The same state transition remains inspectable | Let’s keep a regression for the turn-four change alongside this case. It should catch a change where we replay the reduced trace and lose the expected result. | On the earlier fixture, repeat the turn-four check. Open in a clean profile. Symbols and source positions resolve. Then use the newer fixture to replay the reduced trace and confirm that the same state transition remains inspectable. |
| 10 | Both the earlier workflow and the turn-eight case pass | Package the reduced trace with its necessary predecessor state. | Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — the reduced trace explains both states, the marked observation persists, and the same state transition remains inspectable. |

## 33. Audio DSP language and compiler

An instrument developer writes signal-processing programs and hears changes while notes are playing.

**Engineering depth.** Sample-rate semantics, stateful feedback, code generation, real-time allocation, and hot reload constrain the language.

**Milestones** — [Language and evaluator](#331-language-and-evaluator) · [Signal graphs and modules](#332-signal-graphs-and-modules) · [Compiler backend](#333-compiler-backend) · [Control events](#334-control-events) · [Live replacement](#335-live-replacement) · [Spectral processing](#336-spectral-processing) · [Polyphonic voice allocation](#337-polyphonic-voice-allocation) · [Patch diagnostics](#338-patch-diagnostics) · [Native host integration](#339-native-host-integration) · [Patch library evolution](#3310-patch-library-evolution)

### 33.1 Language and evaluator

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Let me describe a little oscillator and hear what the program means. | Evaluate a known sinusoid and a one-sample delay. Compare frequency and the first output samples against a small numerical reference. |
| 2 | If the opening check passes | Let me hear a parameter change in a running oscillator. | Check measured frequency before and after a pitch change. |
| 2 | If the note changes pitch with block size | Keep oscillator state continuous across block boundaries. | Compare frequency and phase across two block-size choices. |
| 3 | Pitch responds correctly to a parameter edit | Make a feedback path’s delay understandable. | Send an impulse and locate echoes at known sample offsets. |
| 4 | A feedback delay is measurable | Point to the expression that has an invalid channel count. | Connect mono and stereo under an unsupported operation. |
| 5 | Invalid channel counts point to the expression | Reopen a patch with the same starting state. | Compare the first block of a deterministic oscillator. |
| 6 | The turn-five check passes | Can I audition a literal gain change? | Halve a constant-gain patch. Output amplitude halves. |
| 7 | Output amplitude halves | What happens if we set gain to zero? | Set gain to zero. Finite input renders silence. |
| 7 | If the turn-six result differs | Can we trace what happens when we halve a constant-gain patch? I expected this result — output amplitude halves. | Keep the original input and rerun the smallest failing step after the repair. Confirm that output amplitude halves. |
| 8 | Finite input renders silence | Can we restore unity? | Restore unity. Output matches the original sample values. |
| 9 | Output matches the original sample values | Let’s keep a regression for the turn-four change alongside this case. It should catch a change where we restore unity and lose the expected result. | On the earlier fixture, repeat the turn-four check. Connect mono and stereo under an unsupported operation. Then use the newer fixture to restore unity and confirm that output matches the original sample values. |
| 10 | Both the earlier workflow and the turn-eight case pass | Give me a three-level gain patch with known reference samples. | Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — output amplitude halves, finite input renders silence, and output matches the original sample values. |

### 33.2 Signal graphs and modules

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Let me reuse a small filter inside a larger instrument. | Instantiate two copies with independent state and feed an impulse to one. Inspect both output buffers and verify only the excited copy responds. |
| 2 | If the opening check passes | Give each copy its own controls. | Change cutoff in one and compare both outputs. |
| 2 | If one filter hears the other instance’s impulse | Keep module state private to its instance. | Excite one copy and check silence in the other. |
| 3 | Both filter copies have independent state | Explain a feedback loop with no delay. | Form an algebraic cycle and inspect the source locations. |
| 4 | The invalid cycle has a useful explanation | Keep module names clear through nesting. | Inspect a parameter in two identically named child instances. |
| 5 | Nested instance names are distinguishable | Save the graph and render the impulse again. | Compare sample count, channel order and both impulse responses. |
| 6 | The turn-five check passes | Can two patch instances keep independent delay memory? | Feed an impulse to one delay instance. Only its output rings. |
| 7 | Only its output rings | Help me swap input connections. | Swap input connections. Later input excites the other instance. |
| 7 | If the turn-six result differs | Can we trace what happens when we feed an impulse to one delay instance? I expected this result — only its output rings. | Record the discrepancy and retry the same steps after the fix. Confirm that only its output rings. |
| 8 | Later input excites the other instance | Next I want to clear one instance. | Clear one instance. The other retains its pending tail. |
| 9 | The other retains its pending tail | Can we compare the turn-five example with what happens when we clear one instance? I want to be able to repeat both on the next build. | On the earlier fixture, repeat the turn-five check. Compare sample count, channel order and both impulse responses. Then use the newer fixture to clear one instance and confirm that the other retains its pending tail. |
| 10 | Both the earlier workflow and the turn-eight case pass | Show which delay instance owns each impulse tail. | Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — only its output rings, later input excites the other instance, and the other retains its pending tail. |

### 33.3 Compiler backend

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Make a larger patch run efficiently while keeping the sound I designed. | Compile the same stateful filter and compare output with the interpreter on impulses, silence, and several block sizes. |
| 2 | If the opening check passes | Show where interpreted and compiled outputs first disagree. | Compare a fixed input stream sample by sample. |
| 2 | If compiled output has an extra sample of delay | Align the evaluator and compiler on the first impulse. | Compare the first differing sample across several block sizes. |
| 3 | The first differing sample can be localized | Keep state across odd block sizes. | Render the same filter in blocks of 1, 63 and 256. |
| 4 | Different block boundaries preserve state | Make optimizations individually comparable. | Toggle one optimization and inspect timing and numerical tolerance. |
| 5 | One optimization can be measured in isolation | Export a standalone offline render. | Reopen its output and compare rate, duration and waveform with the evaluator. |
| 6 | The turn-five check passes | Can I compare compiler output with the evaluator? | Render a fixed impulse through both paths. Samples agree within stated precision. |
| 7 | Samples agree within stated precision | Can we change block size? | Change block size. Output length and event order stay fixed. |
| 7 | If the turn-six result differs | Can we trace what happens when we render a fixed impulse through both paths? I expected this result — samples agree within stated precision. | Repeat the turn-six test from its starting state. Confirm that samples agree within stated precision. |
| 8 | Output length and event order stay fixed | I’d also like to add a constant-foldable expression. | Add a constant-foldable expression. Evaluated and compiled results still agree. |
| 9 | Evaluated and compiled results still agree | Can we keep a regression case for what happens when we add a constant-foldable expression? I’d like it exercised alongside the opening example. | On the earlier fixture, repeat the turn-one check. Compile the same stateful filter and compare output with the interpreter on impulses, silence, and several block sizes. Then use the newer fixture to add a constant-foldable expression and confirm that evaluated and compiled results still agree. |
| 10 | Both the earlier workflow and the turn-eight case pass | Give me an evaluator and compiler sample comparison at two block sizes. | Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — samples agree within stated precision, output length and event order stay fixed, and evaluated and compiled results still agree. |

### 33.4 Control events

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | I want notes and automation to arrive at the sample where I put them. | Schedule a note and gain event inside the same audio block. Compare the intended event offsets with the first changed samples in the rendered block. |
| 2 | If the opening check passes | Define what happens to equal-time events. | Reverse their insertion order and inspect documented ordering. |
| 2 | If automation moves to a block edge | Honor the scheduled offset inside that block. | Place an event halfway through a block and inspect the actual change sample. |
| 3 | Equal-time event ordering is clear | Let me ramp a parameter instead of stepping it. | Observe adjacent samples through the transition. |
| 4 | Ramps behave differently from steps | Keep late events visible when they miss a deadline. | Inject one late event and inspect the reported timing. |
| 5 | Late events remain observable | Repeat the phrase at another block size. | Compare note onsets and automation boundaries in samples. |
| 6 | The turn-five check passes | Let me place two events inside one audio block. | Schedule two gain steps at distinct offsets. Each starts at its own sample. |
| 7 | Each starts at its own sample | Now I’d like to place both at the same offset. | Place both at the same offset. The declared tie order determines the result. |
| 7 | If the turn-six result differs | Can we trace what happens when we schedule two gain steps at distinct offsets? I expected this result — each starts at its own sample. | Capture the failing case, then repeat it once after the change. Confirm that each starts at its own sample. |
| 8 | The declared tie order determines the result | Now help me split the audio block between events. | Split the audio block between events. Output samples stay equivalent. |
| 9 | Output samples stay equivalent | Can we keep the turn-three example working when we split the audio block between events? Give me a repeatable check for both. | On the earlier fixture, repeat the turn-three check. Observe adjacent samples through the transition. Then use the newer fixture to split the audio block between events and confirm that output samples stay equivalent. |
| 10 | Both the earlier workflow and the turn-eight case pass | Mark the event sample positions before and after splitting the block. | Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — each starts at its own sample, the declared tie order determines the result, and output samples stay equivalent. |

### 33.5 Live replacement

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | I want to edit a filter during a sustained note. | Hot-reload a compatible change while recording output. Inspect continuity, then introduce a compile error and verify the previous patch keeps running. |
| 2 | If the opening check passes | Keep the old patch sounding through a compile error. | Introduce an incomplete expression while recording output. |
| 2 | If a failed edit silences the running patch | Keep the last successfully compiled patch active. | Record through a syntax error and the following corrected edit. |
| 3 | An invalid edit leaves audio running | Tell me which state can carry into a replacement. | Rename or resize a delay and inspect the migration result. |
| 4 | State migration is understandable | Make the transition between two valid patches audible on demand. | Compare hard switch and fade on a sustained tone. |
| 5 | The switch between valid patches sounds intentional | Replay a saved edit sequence offline. | Check continuity, sample count and recovery after the failing edit. |
| 6 | The turn-five check passes | Can a replacement preserve a ringing delay? | Reload a compatible patch during a tail. The tail continues under the stated migration rule. |
| 7 | The tail continues under the stated migration rule | What happens if we change the delay state shape? | Change the delay state shape. The migration decision is reported. |
| 7 | If the turn-six result differs | Can we trace what happens when we reload a compatible patch during a tail? I expected this result — the tail continues under the stated migration rule. | Keep the original input and rerun the smallest failing step after the repair. Confirm that the tail continues under the stated migration rule. |
| 8 | The migration decision is reported | Can we reload the original patch again? | Reload the original patch again. The host remains able to produce valid audio. |
| 9 | The host remains able to produce valid audio | Let’s keep a regression for the turn-four change alongside this case. It should catch a change where we reload the original patch again and lose the expected result. | On the earlier fixture, repeat the turn-four check. Compare hard switch and fade on a sustained tone. Then use the newer fixture to reload the original patch again and confirm that the host remains able to produce valid audio. |
| 10 | Both the earlier workflow and the turn-eight case pass | Give me an audio trace across a compatible and incompatible reload. | Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — the tail continues under the stated migration rule, the migration decision is reported, and the host remains able to produce valid audio. |

### 33.6 Spectral processing

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Let me describe a frequency-domain effect in my patch language. | Pass a tone through an identity spectral patch. The reconstructed tone retains frequency and level. |
| 2 | The reconstructed tone retains frequency and level | Isolate a frequency band. | Mix two known tones. Only the selected band remains. |
| 2 | If the output pulses at frame boundaries | Show window overlap and normalization. | Compare an impulse near two neighboring block boundaries. |
| 3 | Only the selected band remains | Change transform size. | Inspect latency and resolution. Both changes are reported. |
| 4 | Both changes are reported | Process two channels independently. | Use different channel tones. No unintended crossfeed appears. |
| 5 | No unintended crossfeed appears | Render an identity round-trip. | Measure reconstruction error and delay on a deterministic sweep. |
| 6 | The turn-five check passes | Can I inspect spectral leakage. | Analyze a bin-centered sine. Its strongest bin matches the tone. |
| 7 | Its strongest bin matches the tone | Help me shift the tone half a bin. | Shift the tone half a bin. Energy spreads across neighboring bins. |
| 7 | If the turn-six result differs | Can we trace what happens when we analyze a bin-centered sine? I expected this result — its strongest bin matches the tone. | Record the discrepancy and retry the same steps after the fix. Confirm that its strongest bin matches the tone. |
| 8 | Energy spreads across neighboring bins | Next I want to change the window. | Change the window. The measured sidelobes change with the window. |
| 9 | The measured sidelobes change with the window | Can we compare the turn-five example with what happens when we change the window? I want to be able to repeat both on the next build. | On the earlier fixture, repeat the turn-five check. Measure reconstruction error and delay on a deterministic sweep. Then use the newer fixture to change the window and confirm that the measured sidelobes change with the window. |
| 10 | Both the earlier workflow and the turn-eight case pass | Prepare two windowed spectra with the input tone and bin centers marked. | Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — its strongest bin matches the tone, energy spreads across neighboring bins, and the measured sidelobes change with the window. |

### 33.7 Polyphonic voice allocation

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Let me play chords through a patch written for one note. | Trigger three distinct notes. Three independent pitch states sound. |
| 2 | Three independent pitch states sound | Repeat a pitch before releasing it. | Inspect voice assignments. Both note lifetimes follow the declared policy. |
| 2 | If releasing one note silences the whole chord | Trace note identity to voice ownership. | Release the middle pitch and inspect the remaining outputs. |
| 3 | Both note lifetimes follow the declared policy | Give this patch a fixed voice budget. | Exceed the limit. The stolen voice is identifiable. |
| 4 | The stolen voice is identifiable | Keep release tails audible. | Release the chord. Each envelope finishes predictably. |
| 5 | Each envelope finishes predictably | Replay a MIDI fixture. | Compare allocations and rendered onset positions. |
| 6 | The turn-five check passes | Let me reuse a voice after note release. | Fill a two-voice patch. Both note IDs are active. |
| 7 | Both note IDs are active | Can we release one note before playing a third? | Release one note before playing a third. The freed voice serves the third note. |
| 7 | If the turn-six result differs | Can we trace what happens when we fill a two-voice patch? I expected this result — both note IDs are active. | Repeat the turn-six test from its starting state. Confirm that both note IDs are active. |
| 8 | The freed voice serves the third note | I’d also like to send the old note’s final release. | Send the old note’s final release. The newer note keeps sounding. |
| 9 | The newer note keeps sounding | Can we keep a regression case for what happens when we send the old note’s final release? I’d like it exercised alongside the opening example. | On the earlier fixture, repeat the turn-one check. Trigger three distinct notes. Three independent pitch states sound. Then use the newer fixture to send the old note’s final release and confirm that the newer note keeps sounding. |
| 10 | Both the earlier workflow and the turn-eight case pass | Show the note-to-voice assignment as the released voice is reused. | Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — both note IDs are active, the freed voice serves the third note, and the newer note keeps sounding. |

### 33.8 Patch diagnostics

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help me understand a patch that suddenly starts producing unusable output. | Feed a known bad parameter. The first invalid numeric node and time are reported. |
| 2 | The first invalid numeric node and time are reported | Watch a signal without changing its sound. | Add a probe. Output samples remain unchanged. |
| 2 | If every downstream node is blamed | Locate the earliest invalid operation. | Compare a clean oscillator with one invalid control expression. |
| 3 | Output samples remain unchanged | Limit visualization overhead. | Reduce the probe rate. Audio continues with bounded work. |
| 4 | Audio continues with bounded work | Trace clipped peaks to their inputs. | Sum two signals. The first clipped sample is attributable. |
| 5 | The first clipped sample is attributable | Export a short diagnostic trace. | Reproduce the numeric fault from its captured controls. |
| 6 | The turn-five check passes | Can diagnostics identify the bad channel? | Feed a nonfinite value into one channel. The affected node and channel are named. |
| 7 | The affected node and channel are named | Now I’d like to bypass that input. | Bypass that input. The neighboring channel remains healthy. |
| 7 | If the turn-six result differs | Can we trace what happens when we feed a nonfinite value into one channel? I expected this result — the affected node and channel are named. | Capture the failing case, then repeat it once after the change. Confirm that the affected node and channel are named. |
| 8 | The neighboring channel remains healthy | Now help me restore a finite value. | Restore a finite value. The same block renders without the diagnostic. |
| 9 | The same block renders without the diagnostic | Can we keep the turn-three example working when we restore a finite value? Give me a repeatable check for both. | On the earlier fixture, repeat the turn-three check. Reduce the probe rate. Audio continues with bounded work. Then use the newer fixture to restore a finite value and confirm that the same block renders without the diagnostic. |
| 10 | Both the earlier workflow and the turn-eight case pass | Give me the first affected channel and the clean block after repair. | Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — the affected node and channel are named, the neighboring channel remains healthy, and the same block renders without the diagnostic. |

### 33.9 Native host integration

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help a musician use a compiled patch from a desktop audio host. | Load a minimal patch in a test host. Audio passes with declared channels and rate. |
| 2 | Audio passes with declared channels and rate | Expose named parameters. | Automate one control. Its unit and range match the patch. |
| 2 | If the first block is silent unexpectedly | Inspect initialization and latency reporting. | Compare the host’s first impulse with standalone rendering. |
| 3 | Its unit and range match the patch | Save host session state. | Reopen. The patch and settings are restored. |
| 4 | The patch and settings are restored | Change the device sample rate. | Replay a reference tone. Pitch remains correct. |
| 5 | Pitch remains correct | Test two simultaneous instances. | Compare independent states through a saved session. |
| 6 | The turn-five check passes | Can a host process a short final block? | Send fewer frames than the usual block size. Exactly those frames are written. |
| 7 | Exactly those frames are written | What happens if we follow it with a full silent block? | Follow it with a full silent block. No stale tail samples leak from unused storage. |
| 7 | If the turn-six result differs | Can we trace what happens when we send fewer frames than the usual block size? I expected this result — exactly those frames are written. | Keep the original input and rerun the smallest failing step after the repair. Confirm that exactly those frames are written. |
| 8 | No stale tail samples leak from unused storage | Can we change sample rate between sessions? | Change sample rate between sessions. The reported patch rate matches the host. |
| 9 | The reported patch rate matches the host | Let’s keep a regression for the turn-four change alongside this case. It should catch a change where we change sample rate between sessions and lose the expected result. | On the earlier fixture, repeat the turn-four check. Replay a reference tone. Pitch remains correct. Then use the newer fixture to change sample rate between sessions and confirm that the reported patch rate matches the host. |
| 10 | Both the earlier workflow and the turn-eight case pass | Give me a host fixture with a short final block and a following silent block. | Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — exactly those frames are written, no stale tail samples leak from unused storage, and the reported patch rate matches the host. |

### 33.10 Patch library evolution

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help me distribute patches and revise them without breaking older music. | Package a patch with a module dependency. A clean installation renders its reference tone. |
| 2 | A clean installation renders its reference tone | Introduce a compatible control. | Open an older preset. Existing values survive. |
| 2 | If the wrong module revision loads | Show the resolved module identities. | Install two revisions and inspect the recorded dependency. |
| 3 | Existing values survive | Deprecate a parameter visibly. | Load its older name. Migration is reported. |
| 4 | Migration is reported | Compare two library releases. | Render the same fixture. Intentional sound differences are attributable. |
| 5 | Intentional sound differences are attributable | Restore the older release. | Reload its locked dependency set and compare the output. |
| 6 | The turn-five check passes | Can I migrate a renamed patch parameter? | Load a preset using the old parameter name. Its mapped value is visible. |
| 7 | Its mapped value is visible | Help me load a preset missing the field. | Load a preset missing the field. The documented default applies. |
| 7 | If the turn-six result differs | Can we trace what happens when we load a preset using the old parameter name? I expected this result — its mapped value is visible. | Record the discrepancy and retry the same steps after the fix. Confirm that its mapped value is visible. |
| 8 | The documented default applies | Next I want to resave the migrated preset. | Resave the migrated preset. Reopening preserves the mapped value. |
| 9 | Reopening preserves the mapped value | Can we compare the turn-five example with what happens when we resave the migrated preset? I want to be able to repeat both on the next build. | On the earlier fixture, repeat the turn-five check. Reload its locked dependency set and compare the output. Then use the newer fixture to resave the migrated preset and confirm that reopening preserves the mapped value. |
| 10 | Both the earlier workflow and the turn-eight case pass | Prepare a migrated preset with the old and new parameter names identified. | Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — its mapped value is visible, the documented default applies, and reopening preserves the mapped value. |

## 34. Embedded relational database

An app developer embeds a transactional database in a local product and expects writes to survive crashes.

**Engineering depth.** Query planning, indexes, journaling, isolation, and schema evolution must preserve one consistent view.

**Milestones** — [Tables and queries](#341-tables-and-queries) · [Schema evolution](#342-schema-evolution) · [Indexes and plans](#343-indexes-and-plans) · [Concurrent readers and writers](#344-concurrent-readers-and-writers) · [Transactions and recovery](#345-transactions-and-recovery) · [Aggregation and grouping](#346-aggregation-and-grouping) · [Page storage and compaction](#347-page-storage-and-compaction) · [Savepoints](#348-savepoints) · [Backup and restore](#349-backup-and-restore) · [Query execution diagnostics](#3410-query-execution-diagnostics)

### 34.1 Tables and queries

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Let me store orders and ask which customers have unpaid balances. | Join two fixture tables with duplicate keys on the many side and a missing customer. Compare counts, totals, and NULL behavior by hand. |
| 2 | If the opening check passes | Show customers with no matching order as well. | Compare inner and left joins on three hand-counted rows. |
| 2 | If a join silently drops a customer | Show what happens to this unmatched row. | Compare inner and left join results on the same known fixture. |
| 3 | The outer join includes the unmatched customer | Make NULL handling visible in a total. | Compare count of rows with count of non-NULL balances. |
| 4 | NULL handling matches the aggregate rule | Bind values without altering the query text. | Run the same statement with two distinct customer IDs. |
| 5 | Parameters can change independently | Reopen the database and repeat the join. | Compare row values using an explicit sort order. |
| 6 | The turn-five check passes | Can two equal values occupy separate rows? | Insert two equal values under different keys. Both rows appear. |
| 7 | Both rows appear | Help me update one by key. | Update one by key. The other row stays unchanged. |
| 7 | If the turn-six result differs | Can we trace what happens when we insert two equal values under different keys? I expected this result — both rows appear. | Record the discrepancy and retry the same steps after the fix. Confirm that both rows appear. |
| 8 | The other row stays unchanged | Next I want to delete the updated row. | Delete the updated row. The original duplicate remains. |
| 9 | The original duplicate remains | Can we compare the turn-five example with what happens when we delete the updated row? I want to be able to repeat both on the next build. | On the earlier fixture, repeat the turn-five check. Compare row values using an explicit sort order. Then use the newer fixture to delete the updated row and confirm that the original duplicate remains. |
| 10 | Both the earlier workflow and the turn-eight case pass | Give me a tiny table proving only the keyed duplicate changed. | Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — both rows appear, the other row stays unchanged, and the original duplicate remains. |

### 34.2 Schema evolution

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | I need to change the data model without losing an existing customer’s orders. | Add a nullable column to a populated table and read older rows. Confirm pre-existing row IDs and balances survive and the newly nullable field is empty for those rows. |
| 2 | If the opening check passes | Backfill a default deliberately. | Compare existing and newly inserted rows. |
| 2 | If a failed migration leaves a partial schema | Restore the last committed schema and rows together. | Stop before migration commit and reopen from a clean process. |
| 3 | Backfilled and new rows have the intended values | Reject a constraint that old rows violate. | Add a duplicate then inspect the migration failure. |
| 4 | Invalid new constraints are rejected | Keep a failed migration reversible. | Interrupt a test migration before commit and inspect the schema. |
| 5 | Failed migration leaves the prior schema usable | Open the upgraded database from a fresh process. | Check column types, row counts and foreign-key relationships. |
| 6 | The turn-five check passes | Can new rows use a new default? | Add a defaulted column to a populated table. Old rows read the migration’s intended value. |
| 7 | Old rows read the migration’s intended value | Can we insert a row without the column? | Insert a row without the column. It receives the default. |
| 7 | If the turn-six result differs | Can we trace what happens when we add a defaulted column to a populated table? I expected this result — old rows read the migration’s intended value. | Repeat the turn-six test from its starting state. Confirm that old rows read the migration’s intended value. |
| 8 | It receives the default | I’d also like to insert an explicit null. | Insert an explicit null. Null handling follows the declared constraint. |
| 9 | Null handling follows the declared constraint | Can we keep a regression case for what happens when we insert an explicit null? I’d like it exercised alongside the opening example. | On the earlier fixture, repeat the turn-one check. Add a nullable column to a populated table and read older rows. Confirm pre-existing row IDs and balances survive and the newly nullable field is empty for those rows. Then use the newer fixture to insert an explicit null and confirm that null handling follows the declared constraint. |
| 10 | Both the earlier workflow and the turn-eight case pass | Show the migrated, defaulted and explicitly null rows together. | Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — old rows read the migration’s intended value, it receives the default, and null handling follows the declared constraint. |

### 34.3 Indexes and plans

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | The same query has slowed down as the order history grew. Help me understand it. | Build an index, compare plans and returned rows, then update an indexed value and rerun both scan and index paths. |
| 2 | If the opening check passes | Explain why the planner chose a scan. | Compare narrow and broad predicates on known data. |
| 2 | If an indexed lookup disagrees with a scan | Trace the index entry for the updated key. | Change a key, inspect old and new lookups, and compare scan output. |
| 3 | The plan choice is explainable | Keep an index correct after deleting a row. | Compare an indexed lookup and forced scan. |
| 4 | Deleted rows disappear from indexed lookups | Make a composite index useful for a prefix query. | Inspect the plan and compare result rows. |
| 5 | Prefix queries can use the composite index | Rebuild the index without changing query answers. | Run a set of bounded range queries before and after. |
| 6 | The turn-five check passes | Can a range scan handle duplicate keys? | Index repeated values on a range boundary. All matching row IDs are returned once. |
| 7 | All matching row IDs are returned once | Now I’d like to delete one duplicate. | Delete one duplicate. Other matching rows remain. |
| 7 | If the turn-six result differs | Can we trace what happens when we index repeated values on a range boundary? I expected this result — all matching row IDs are returned once. | Capture the failing case, then repeat it once after the change. Confirm that all matching row IDs are returned once. |
| 8 | Other matching rows remain | Now help me run an equivalent full scan. | Run an equivalent full scan. Index and scan return the same ID set. |
| 9 | Index and scan return the same ID set | Can we keep the turn-three example working when we run an equivalent full scan? Give me a repeatable check for both. | On the earlier fixture, repeat the turn-three check. Compare an indexed lookup and forced scan. Then use the newer fixture to run an equivalent full scan and confirm that index and scan return the same ID set. |
| 10 | Both the earlier workflow and the turn-eight case pass | Give me the matching row IDs from the index scan and full scan. | Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — all matching row IDs are returned once, other matching rows remain, and index and scan return the same ID set. |

### 34.4 Concurrent readers and writers

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Two parts of my app need to use the same data without seeing half an edit. | Pause a writer between two updates and query from a reader. Read both balances during the pause and verify their total reflects a consistent snapshot. |
| 2 | If the opening check passes | Show what an existing read transaction sees after commit. | Compare reads before commit and in a new transaction. |
| 2 | If a reader sees half a transfer | Keep its read view coherent across both row updates. | Pause a writer between updates and inspect the sum from the reader. |
| 3 | Read views remain coherent | Handle two writers targeting the same row. | Inspect wait, error or retry behavior and the final row. |
| 4 | Competing writers preserve a valid final row | Let a cancelled writer release its resources. | Cancel a waiting operation and check a subsequent writer proceeds. |
| 5 | Cancellation releases the waiting writer | Repeat the transaction ordering deterministically. | Use barriers and compare visible states to the documented isolation model. |
| 6 | The turn-five check passes | Can a reader keep a consistent snapshot? | Hold a read transaction across a writer commit. The old reader keeps its snapshot. |
| 7 | The old reader keeps its snapshot | What happens if we start another reader? | Start another reader. It sees the committed row. |
| 7 | If the turn-six result differs | Can we trace what happens when we hold a read transaction across a writer commit? I expected this result — the old reader keeps its snapshot. | Keep the original input and rerun the smallest failing step after the repair. Confirm that the old reader keeps its snapshot. |
| 8 | It sees the committed row | Can we close the old reader? | Close the old reader. Later reads see the new value. |
| 9 | Later reads see the new value | Let’s keep a regression for the turn-four change alongside this case. It should catch a change where we close the old reader and lose the expected result. | On the earlier fixture, repeat the turn-four check. Cancel a waiting operation and check a subsequent writer proceeds. Then use the newer fixture to close the old reader and confirm that later reads see the new value. |
| 10 | Both the earlier workflow and the turn-eight case pass | Show the same row from the old reader and the new reader. | Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — the old reader keeps its snapshot, it sees the committed row, and later reads see the new value. |

### 34.5 Transactions and recovery

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | I need balances to stay consistent if the app loses power midway through a transfer. | Interrupt a two-row transfer at controlled write boundaries. Reopen and verify either complete transaction state, total balance, and committed rows. |
| 2 | If the opening check passes | Recover a committed transfer even before cleanup. | Stop after a durable commit and inspect both balances. |
| 2 | If recovery produces a mixed transaction | Show which durable boundary recovery used. | Interrupt before and after commit and compare both balances on each restart. |
| 3 | A committed transfer survives a restart | Discard an unfinished transaction on restart. | Stop before commit and compare the prior account totals. |
| 4 | Uncommitted changes are discarded | Let me reopen the recovered database twice without applying the transfer again. | Reopen twice after the same simulated interruption. |
| 5 | Repeated recovery gives the same balances | Check indexed and scanned balances after recovery. | Compare all accounts, the conserved total and committed transaction IDs. |
| 6 | The turn-five check passes | Can a failed transaction leave an index clean? | Change an indexed key then roll back. The old key finds the row. |
| 7 | The old key finds the row | Help me attempt a conflicting unique insert. | Attempt a conflicting unique insert. The constraint failure leaves counts unchanged. |
| 7 | If the turn-six result differs | Can we trace what happens when we change an indexed key then roll back? I expected this result — the old key finds the row. | Record the discrepancy and retry the same steps after the fix. Confirm that the old key finds the row. |
| 8 | The constraint failure leaves counts unchanged | Next I want to reopen the database. | Reopen the database. Table and index agree on surviving rows. |
| 9 | Table and index agree on surviving rows | Can we compare the turn-five example with what happens when we reopen the database? I want to be able to repeat both on the next build. | On the earlier fixture, repeat the turn-five check. Compare all accounts, the conserved total and committed transaction IDs. Then use the newer fixture to reopen the database and confirm that table and index agree on surviving rows. |
| 10 | Both the earlier workflow and the turn-eight case pass | Give me a rollback fixture I can query through both the table and index. | Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — the old key finds the row, the constraint failure leaves counts unchanged, and table and index agree on surviving rows. |

### 34.6 Aggregation and grouping

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help me summarize a long ledger inside the database. | Group a tiny ledger with duplicate keys. Totals match a handwritten result. |
| 2 | Totals match a handwritten result | Add a filtered aggregate. | Apply a threshold. Only qualifying rows contribute. |
| 2 | If nULL keys disappear | Show how rows form groups. | Compare NULL keys with a literal empty-string key. |
| 3 | Only qualifying rows contribute | Order tied totals deterministically. | Add a secondary key. Repeated runs have the same order. |
| 4 | Repeated runs have the same order | Spill a large grouping to disk. | Lower its memory budget. Results match the in-memory run. |
| 5 | Results match the in-memory run | Compare grouped queries against a reference. | Check counts, sums and empty input cases. |
| 6 | The turn-five check passes | How do nulls affect grouped counts? | Group a mix of null and non-null values. Row count and non-null count differ as expected. |
| 7 | Row count and non-null count differ as expected | Can we filter away the only populated value? | Filter away the only populated value. Non-null count becomes zero. |
| 7 | If the turn-six result differs | Can we trace what happens when we group a mix of null and non-null values? I expected this result — row count and non-null count differ as expected. | Repeat the turn-six test from its starting state. Confirm that row count and non-null count differ as expected. |
| 8 | Non-null count becomes zero | I’d also like to add a second group. | Add a second group. Each aggregate uses only its own rows. |
| 9 | Each aggregate uses only its own rows | Can we keep a regression case for what happens when we add a second group? I’d like it exercised alongside the opening example. | On the earlier fixture, repeat the turn-one check. Group a tiny ledger with duplicate keys. Totals match a handwritten result. Then use the newer fixture to add a second group and confirm that each aggregate uses only its own rows. |
| 10 | Both the earlier workflow and the turn-eight case pass | Make me a grouped result showing the difference between the two count forms. | Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — row count and non-null count differ as expected, non-null count becomes zero, and each aggregate uses only its own rows. |

### 34.7 Page storage and compaction

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help me reclaim space from an aging database. | Delete most records from a large fixture. Live and reclaimable space are reported separately. |
| 2 | Live and reclaimable space are reported separately | Reclaim overflow values. | Delete a large payload. Orphan pages become reusable. |
| 2 | If compaction drops a retained row | Trace live page references. | Compare sorted surviving IDs before and after. |
| 3 | Orphan pages become reusable | Compact while preserving indexes. | Rerun point lookups. Results match scans. |
| 4 | Results match scans | Stop compaction midway. | Reopen a disposable copy. A complete valid version remains. |
| 5 | A complete valid version remains | Measure storage after reuse. | Insert new rows and compare file growth with the initial unused space. |
| 6 | The turn-five check passes | Can compaction reclaim a large deleted row? | Delete a large record then compact a copy. The record remains absent. |
| 7 | The record remains absent | Now I’d like to insert another large record. | Insert another large record. The new payload reads back intact. |
| 7 | If the turn-six result differs | Can we trace what happens when we delete a large record then compact a copy? I expected this result — the record remains absent. | Capture the failing case, then repeat it once after the change. Confirm that the record remains absent. |
| 8 | The new payload reads back intact | Now help me scan the compacted table. | Scan the compacted table. Remaining keys and payloads match the pre-compaction snapshot. |
| 9 | Remaining keys and payloads match the pre-compaction snapshot | Can we keep the turn-three example working when we scan the compacted table? Give me a repeatable check for both. | On the earlier fixture, repeat the turn-three check. Rerun point lookups. Results match scans. Then use the newer fixture to scan the compacted table and confirm that remaining keys and payloads match the pre-compaction snapshot. |
| 10 | Both the earlier workflow and the turn-eight case pass | Give me a compaction comparison keyed by surviving row identity. | Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — the record remains absent, the new payload reads back intact, and remaining keys and payloads match the pre-compaction snapshot. |

### 34.8 Savepoints

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Let an app undo one part of a larger transaction. | Roll back an inner edit. Earlier uncommitted changes remain visible to the writer. |
| 2 | Earlier uncommitted changes remain visible to the writer | Release an inner savepoint. | Roll back its parent. The merged inner changes roll back too. |
| 2 | If rolling back also removes the outer edit | Display nested savepoint boundaries. | Trace three labeled writes across two savepoints. |
| 3 | The merged inner changes roll back too | Include index changes. | Undo a key update. Old and new index lookups match the table. |
| 4 | Old and new index lookups match the table | Handle repeated savepoint names. | Use nested same-named marks. The documented target wins. |
| 5 | The documented target wins | Recover after an outer rollback. | Reopen and compare table and index contents. |
| 6 | The turn-five check passes | Let me roll back an inner savepoint. | Change one row before and after an inner savepoint. Both edits are initially visible. |
| 7 | Both edits are initially visible | What happens if we roll back just the inner edit? | Roll back just the inner edit. The outer value returns. |
| 7 | If the turn-six result differs | Can we trace what happens when we change one row before and after an inner savepoint? I expected this result — both edits are initially visible. | Keep the original input and rerun the smallest failing step after the repair. Confirm that both edits are initially visible. |
| 8 | The outer value returns | Can we commit the outer transaction? | Commit the outer transaction. Reopening shows the outer value. |
| 9 | Reopening shows the outer value | Let’s keep a regression for the turn-four change alongside this case. It should catch a change where we commit the outer transaction and lose the expected result. | On the earlier fixture, repeat the turn-four check. Use nested same-named marks. The documented target wins. Then use the newer fixture to commit the outer transaction and confirm that reopening shows the outer value. |
| 10 | Both the earlier workflow and the turn-eight case pass | Give me an inner rollback followed by a committed outer value. | Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — both edits are initially visible, the outer value returns, and reopening shows the outer value. |

### 34.9 Backup and restore

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help me take a usable copy while the application keeps working. | Back up amid two-row transfers. Restored account totals are consistent. |
| 2 | Restored account totals are consistent | Restore into a different directory. | Start without the original files. The backup is self-contained. |
| 2 | If the backup mixes two commits | Show the read snapshot used for copying. | Compare restored row pairs against committed transaction IDs. |
| 3 | The backup is self-contained | Verify integrity before restore. | Damage a copied page. The diagnostic identifies corruption. |
| 4 | The diagnostic identifies corruption | Keep a series of incremental copies. | Restore the last chain. Row counts match the selected commit. |
| 5 | Row counts match the selected commit | Practice a full restore from scratch. | Compare schema, indexes and query answers. |
| 6 | The turn-five check passes | Can a backup include a consistent point in time? | Back up while a second connection writes. The restored copy has one consistent snapshot. |
| 7 | The restored copy has one consistent snapshot | Help me write more after backup completes. | Write more after backup completes. Restored data excludes later commits. |
| 7 | If the turn-six result differs | Can we trace what happens when we back up while a second connection writes? I expected this result — the restored copy has one consistent snapshot. | Record the discrepancy and retry the same steps after the fix. Confirm that the restored copy has one consistent snapshot. |
| 8 | Restored data excludes later commits | Next I want to restore into a separate directory. | Restore into a separate directory. Source and restored databases can be queried independently. |
| 9 | Source and restored databases can be queried independently | Can we compare the turn-five example with what happens when we restore into a separate directory? I want to be able to repeat both on the next build. | On the earlier fixture, repeat the turn-five check. Compare schema, indexes and query answers. Then use the newer fixture to restore into a separate directory and confirm that source and restored databases can be queried independently. |
| 10 | Both the earlier workflow and the turn-eight case pass | Show me a restored backup beside the source after its later write. | Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — the restored copy has one consistent snapshot, restored data excludes later commits, and source and restored databases can be queried independently. |

### 34.10 Query execution diagnostics

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help me find which part of a query consumed its time. | Run a known join. Measured versus estimated row counts appear per stage. |
| 2 | Measured versus estimated row counts appear per stage | Show temporary storage use. | Force a sort spill. Its stage reports written bytes. |
| 2 | If stage totals double-count work | Separate inclusive and self measurements. | Compare a two-stage plan with known input rows. |
| 3 | Its stage reports written bytes | Identify expensive repeated scans. | Use a correlated query. Invocation counts are visible. |
| 4 | Invocation counts are visible | Cancel one long report cleanly. | Interrupt execution. Subsequent queries still see intact data. |
| 5 | Subsequent queries still see intact data | Save an explain comparison. | Match plan stages across a statistics change. |
| 6 | The turn-five check passes | Show me where a filter discards rows. | Compare a selective predicate with a broad one. Operator row counts differ. |
| 7 | Operator row counts differ | Can we add an index? | Add an index. Changes in access path are visible. |
| 7 | If the turn-six result differs | Can we trace what happens when we compare a selective predicate with a broad one? I expected this result — operator row counts differ. | Repeat the turn-six test from its starting state. Confirm that operator row counts differ. |
| 8 | Changes in access path are visible | I’d also like to compare both result sets again. | Compare both result sets again. Logical rows match their pre-index results. |
| 9 | Logical rows match their pre-index results | Can we keep a regression case for what happens when we compare both result sets again? I’d like it exercised alongside the opening example. | On the earlier fixture, repeat the turn-one check. Run a known join. Measured versus estimated row counts appear per stage. Then use the newer fixture to compare both result sets again and confirm that logical rows match their pre-index results. |
| 10 | Both the earlier workflow and the turn-eight case pass | Give me a plan comparison with operator counts and resulting row IDs. | Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — operator row counts differ, changes in access path are visible, and logical rows match their pre-index results. |

## 35. Homebrew console emulator

A game developer tests cartridges for a documented fictional console on a desktop.

**Engineering depth.** CPU flags, memory mapping, interrupts, video scan timing, audio clocks, and save states all share one timeline.

**Milestones** — [CPU and memory](#351-cpu-and-memory) · [Cartridge and memory mapping](#352-cartridge-and-memory-mapping) · [Video and input timing](#353-video-and-input-timing) · [Debugger for cartridge authors](#354-debugger-for-cartridge-authors) · [Save states and audio](#355-save-states-and-audio) · [Timers and interrupts](#356-timers-and-interrupts) · [Tile and sprite rendering](#357-tile-and-sprite-rendering) · [Audio synthesis](#358-audio-synthesis) · [Controller peripherals](#359-controller-peripherals) · [Compatibility regression runner](#3510-compatibility-regression-runner)

### 35.1 CPU and memory

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Run this tiny homebrew cartridge and let me inspect what the CPU did. | Execute known arithmetic, branch and stack fixtures. Compare registers, flags and selected memory cells after each instruction. |
| 2 | If the opening check passes | Show flags alongside the instruction that changed them. | Step over carry and zero cases. |
| 2 | If arithmetic fails only at a byte boundary | Step through the carry and zero flags on that instruction. | Compare register and flags at the fixture’s wraparound case. |
| 3 | Flags match the arithmetic fixture | Follow a call and return through the stack. | Inspect stack pointer and return address. |
| 4 | Call and return restore the intended address | Make memory-mapped reads visible. | Read a documented register and compare its specified effect. |
| 5 | Register reads follow the documented device behavior | Re-run a cartridge from power-on. | Match register and memory checkpoints across resets. |
| 6 | The turn-five check passes | Can I follow carry across a byte boundary? | Add one to the toy CPU’s largest byte. Accumulator and carry follow its specification. |
| 7 | Accumulator and carry follow its specification | Can we add with carry on the next instruction? | Add with carry on the next instruction. The saved carry affects the result. |
| 7 | If the turn-six result differs | Can we trace what happens when we add one to the toy CPU’s largest byte? I expected this result — accumulator and carry follow its specification. | Repeat the turn-six test from its starting state. Confirm that accumulator and carry follow its specification. |
| 8 | The saved carry affects the result | I’d also like to reset and repeat. | Reset and repeat. Registers reach the same values. |
| 9 | Registers reach the same values | Can we keep a regression case for what happens when we reset and repeat? I’d like it exercised alongside the opening example. | On the earlier fixture, repeat the turn-one check. Execute known arithmetic, branch and stack fixtures. Compare registers, flags and selected memory cells after each instruction. Then use the newer fixture to reset and repeat and confirm that registers reach the same values. |
| 10 | Both the earlier workflow and the turn-eight case pass | Give me a cartridge trace showing the carry bit on both instructions. | Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — accumulator and carry follow its specification, the saved carry affects the result, and registers reach the same values. |

### 35.2 Cartridge and memory mapping

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help me run a homebrew program with more than one bank of data. | Map two distinct bytes at the same address in two banks. Switch banks and compare the observed byte at that address with each cartridge bank. |
| 2 | If the opening check passes | Let me see which bank supplied an instruction. | Switch banks and inspect the fetched byte and address. |
| 2 | If bank switching changes the wrong bytes | Show the mapped bank on the instruction fetch. | Compare two distinct known values at the same guest address. |
| 3 | Instruction fetches reflect the chosen bank | Protect read-only cartridge contents. | Attempt a guest write and compare cartridge bytes. |
| 4 | Read-only bytes survive a guest write | Handle a cartridge with an incomplete header. | Check the loader identifies the field and leaves the running cart intact. |
| 5 | A malformed cartridge can be identified | Reset after changing banks. | Inspect the documented power-on mapping. |
| 6 | The turn-five check passes | Can two cartridge banks share an address? | Put different signatures at one banked address. The selected bank’s signature is read. |
| 7 | The selected bank’s signature is read | Now I’d like to switch banks twice. | Switch banks twice. The original signature returns. |
| 7 | If the turn-six result differs | Can we trace what happens when we put different signatures at one banked address? I expected this result — the selected bank’s signature is read. | Capture the failing case, then repeat it once after the change. Confirm that the selected bank’s signature is read. |
| 8 | The original signature returns | Now help me read a fixed-region byte. | Read a fixed-region byte. It stays unchanged across switches. |
| 9 | It stays unchanged across switches | Can we keep the turn-three example working when we read a fixed-region byte? Give me a repeatable check for both. | On the earlier fixture, repeat the turn-three check. Attempt a guest write and compare cartridge bytes. Then use the newer fixture to read a fixed-region byte and confirm that it stays unchanged across switches. |
| 10 | Both the earlier workflow and the turn-eight case pass | Give me a memory view identifying the same address in both banks. | Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — the selected bank’s signature is read, the original signature returns, and it stays unchanged across switches. |

### 35.3 Video and input timing

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Get this scrolling test scene playing with responsive controls. | Use a screen counter and timestamped button events. Compare the displayed frame and interrupt sequence against the fixture schedule. |
| 2 | If the opening check passes | Show button timing relative to the frame boundary. | Schedule events on either side and compare sampled states. |
| 2 | If a button is seen one frame late | Trace its guest timestamp relative to the frame interrupt. | Schedule inputs just before and just after the same boundary. |
| 3 | Input edges align with the visible frame | Keep interrupts ordered on the same scan line. | Step a documented pair of events and inspect the sequence. |
| 4 | Interrupt order is known | Slow down the view without slowing the emulated clocks relative to each other. | Compare guest cycle counts at equal frame numbers. |
| 5 | Display speed leaves guest timing unchanged | Replay a scrolling scene from reset. | Verify frame counters and selected screen hashes. |
| 6 | The turn-five check passes | Can I sample input at a specific scanline? | Schedule a button on a marked scanline. The cartridge sees it at the specified poll. |
| 7 | The cartridge sees it at the specified poll | What happens if we move the press past the poll? | Move the press past the poll. Visibility moves to the next eligible poll. |
| 7 | If the turn-six result differs | Can we trace what happens when we schedule a button on a marked scanline? I expected this result — the cartridge sees it at the specified poll. | Keep the original input and rerun the smallest failing step after the repair. Confirm that the cartridge sees it at the specified poll. |
| 8 | Visibility moves to the next eligible poll | Can we replay the same event list? | Replay the same event list. The same frames observe the button. |
| 9 | The same frames observe the button | Let’s keep a regression for the turn-four change alongside this case. It should catch a change where we replay the same event list and lose the expected result. | On the earlier fixture, repeat the turn-four check. Compare guest cycle counts at equal frame numbers. Then use the newer fixture to replay the same event list and confirm that the same frames observe the button. |
| 10 | Both the earlier workflow and the turn-eight case pass | Mark the scanline of the input event and the first poll that sees it. | Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — the cartridge sees it at the specified poll, visibility moves to the next eligible poll, and the same frames observe the button. |

### 35.4 Debugger for cartridge authors

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help me catch the line of guest code that wrote a wrong tile. | Run a self-authored test cartridge that writes a known tile address twice. Stop at each intentional write and compare the instruction and changed tile. |
| 2 | If the opening check passes | Break on the second write. | Inspect instruction, bank and old/new byte. |
| 2 | If a watchpoint stops at the wrong tile write | Show address and bank as well as the displayed tile. | Write the same offset in two banks and verify the intended stop. |
| 3 | The selected write stops at the right instruction | Let me follow the tile through video memory. | Change one tile and identify affected screen cells. |
| 4 | Tile changes can be followed onto the grid | Keep single-stepping aligned with hardware events. | Stop near an interrupt and inspect its precise guest cycle. |
| 5 | Stepping is aligned with a hardware event | Save a debugging bookmark. | Reopen and confirm the intended instruction and mapped bank. |
| 6 | The turn-five check passes | Let me label scratch memory for a cartridge. | Assign two symbols in different banks. Each resolves in its own bank. |
| 7 | Each resolves in its own bank | Help me set a watch on one bank. | Set a watch on one bank. Writes to its namesake stay distinct. |
| 7 | If the turn-six result differs | Can we trace what happens when we assign two symbols in different banks? I expected this result — each resolves in its own bank. | Record the discrepancy and retry the same steps after the fix. Confirm that each resolves in its own bank. |
| 8 | Writes to its namesake stay distinct | Next I want to reload symbols after a label move. | Reload symbols after a label move. The new address is displayed. |
| 9 | The new address is displayed | Can we compare the turn-five example with what happens when we reload symbols after a label move? I want to be able to repeat both on the next build. | On the earlier fixture, repeat the turn-five check. Reopen and confirm the intended instruction and mapped bank. Then use the newer fixture to reload symbols after a label move and confirm that the new address is displayed. |
| 10 | Both the earlier workflow and the turn-eight case pass | Give cartridge authors a symbol map distinguishing the banked watchers. | Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — each resolves in its own bank, writes to its namesake stay distinct, and the new address is displayed. |

### 35.5 Save states and audio

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | I want to resume a game mid-frame without changing what happens next. | Save between scan lines during a tone, restore and replay inputs. Compare a run of frame hashes, audio samples and memory states. |
| 2 | If the opening check passes | Restore a sustained tone without a phase jump. | Compare audio samples just after a saved mid-tone position. |
| 2 | If sound jumps after restoring a state | Preserve the audio phase and pending events at the saved cycle. | Compare post-restore samples with uninterrupted playback. |
| 3 | Saved audio phase resumes smoothly | Detect a state made for a different cartridge. | Load a same-named cart with different bytes and inspect the result. |
| 4 | A different cartridge is identified | Include pending input events in the state. | Save before a button transition and compare replayed timing. |
| 5 | Pending inputs survive restoration | Compare resumed and continuous execution over many frames. | Check guest memory, frame hashes and audio sample count. |
| 6 | The turn-five check passes | Can a state preserve the middle of a tone? | Save during a periodic tone. The restored oscillator resumes at the saved phase. |
| 7 | The restored oscillator resumes at the saved phase | Can we replay a fixed sample count? | Replay a fixed sample count. The first post-load block matches its reference. |
| 7 | If the turn-six result differs | Can we trace what happens when we save during a periodic tone? I expected this result — the restored oscillator resumes at the saved phase. | Repeat the turn-six test from its starting state. Confirm that the restored oscillator resumes at the saved phase. |
| 8 | The first post-load block matches its reference | I’d also like to mute only host playback. | Mute only host playback. Emulated audio state advances consistently. |
| 9 | Emulated audio state advances consistently | Can we keep a regression case for what happens when we mute only host playback? I’d like it exercised alongside the opening example. | On the earlier fixture, repeat the turn-one check. Save between scan lines during a tone, restore and replay inputs. Compare a run of frame hashes, audio samples and memory states. Then use the newer fixture to mute only host playback and confirm that emulated audio state advances consistently. |
| 10 | Both the earlier workflow and the turn-eight case pass | Save the first restored audio block beside the uninterrupted reference. | Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — the restored oscillator resumes at the saved phase, the first post-load block matches its reference, and emulated audio state advances consistently. |

### 35.6 Timers and interrupts

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help a cartridge author reason about events between CPU instructions. | Program a period-four timer. Interrupts appear at the documented guest cycles. |
| 2 | Interrupts appear at the documented guest cycles | Mask one interrupt source. | Trigger two sources. The unmasked one remains serviceable. |
| 2 | If the first tick is off by one | Trace reload and decrement order. | Inspect cycles around an explicit reload. |
| 3 | The unmasked one remains serviceable | Resolve simultaneous requests. | Assert two pending flags. Priority matches the fictional spec. |
| 4 | Priority matches the fictional spec | Read and clear timer state. | Repeat register reads. Side effects match the documented semantics. |
| 5 | Side effects match the documented semantics | Save between ticks. | Compare the next interrupt sequence after restoration. |
| 6 | The turn-five check passes | Can simultaneous timer flags stay separate? | Expire two timers on one tick. Both flags become pending. |
| 7 | Both flags become pending | Now I’d like to acknowledge only the first. | Acknowledge only the first. The second stays pending. |
| 7 | If the turn-six result differs | Can we trace what happens when we expire two timers on one tick? I expected this result — both flags become pending. | Capture the failing case, then repeat it once after the change. Confirm that both flags become pending. |
| 8 | The second stays pending | Now help me mask the second before servicing. | Mask the second before servicing. Its behavior matches the console’s interrupt rule. |
| 9 | Its behavior matches the console’s interrupt rule | Can we keep the turn-three example working when we mask the second before servicing? Give me a repeatable check for both. | On the earlier fixture, repeat the turn-three check. Assert two pending flags. Priority matches the fictional spec. Then use the newer fixture to mask the second before servicing and confirm that its behavior matches the console’s interrupt rule. |
| 10 | Both the earlier workflow and the turn-eight case pass | Show both timer flags before and after acknowledging just one. | Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — both flags become pending, the second stays pending, and its behavior matches the console’s interrupt rule. |

### 35.7 Tile and sprite rendering

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help bring a homebrew artist’s layered scene to the screen. | Overlap two colored sprites. The front sprite follows the declared priority. |
| 2 | The front sprite follows the declared priority | Flip a sprite around its anchor. | Inspect corner markers. The anchor remains fixed. |
| 2 | If transparent pixels hide the background | Show indexed color and transparency per pixel. | Compare a transparent and opaque cell in one sprite. |
| 3 | The anchor remains fixed | Enforce a scan-line sprite limit. | Add one excess sprite. Overflow follows the documented order. |
| 4 | Overflow follows the documented order | Scroll the background across a tile boundary. | Compare edge pixels. Adjacent tiles join correctly. |
| 5 | Adjacent tiles join correctly | Export a reference frame. | Match its hash to a hand-constructed test scene. |
| 6 | The turn-five check passes | Let me inspect overlapping sprite priorities. | Overlap two numbered sprites. The documented priority selects the visible pixel. |
| 7 | The documented priority selects the visible pixel | What happens if we make the front pixel transparent? | Make the front pixel transparent. The rear pixel shows. |
| 7 | If the turn-six result differs | Can we trace what happens when we overlap two numbered sprites? I expected this result — the documented priority selects the visible pixel. | Keep the original input and rerun the smallest failing step after the repair. Confirm that the documented priority selects the visible pixel. |
| 8 | The rear pixel shows | Can we flip the front sprite? | Flip the front sprite. Transparency follows its flipped coordinates. |
| 9 | Transparency follows its flipped coordinates | Let’s keep a regression for the turn-four change alongside this case. It should catch a change where we flip the front sprite and lose the expected result. | On the earlier fixture, repeat the turn-four check. Compare edge pixels. Adjacent tiles join correctly. Then use the newer fixture to flip the front sprite and confirm that transparency follows its flipped coordinates. |
| 10 | Both the earlier workflow and the turn-eight case pass | Give me a sprite overlap test with the transparent pixel marked. | Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — the documented priority selects the visible pixel, the rear pixel shows, and transparency follows its flipped coordinates. |

### 35.8 Audio synthesis

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Let me hear the console’s sound channels independently. | Enable one square-wave channel. Measured pitch matches its guest registers. |
| 2 | Measured pitch matches its guest registers | Mix a second voice. | Inspect the spectrum. Both tones are identifiable. |
| 2 | If pitch changes with host output rate | Show guest ticks per waveform period. | Render at two host rates and compare frequency. |
| 3 | Both tones are identifiable | Model envelope steps. | Record amplitude over time. Step positions follow the register settings. |
| 4 | Step positions follow the register settings | Mute a channel for inspection. | Unmute later. Guest phase has continued as documented. |
| 5 | Guest phase has continued as documented | Replay an audio test cartridge. | Compare deterministic guest samples before host conversion. |
| 6 | The turn-five check passes | Can two audio channels keep independent pitch? | Mix two square tones. Both periods are measurable. |
| 7 | Both periods are measurable | Help me mute one channel. | Mute one channel. The other keeps its frequency. |
| 7 | If the turn-six result differs | Can we trace what happens when we mix two square tones? I expected this result — both periods are measurable. | Record the discrepancy and retry the same steps after the fix. Confirm that both periods are measurable. |
| 8 | The other keeps its frequency | Next I want to reset only the muted oscillator. | Reset only the muted oscillator. The active channel keeps its phase. |
| 9 | The active channel keeps its phase | Can we compare the turn-five example with what happens when we reset only the muted oscillator? I want to be able to repeat both on the next build. | On the earlier fixture, repeat the turn-five check. Compare deterministic guest samples before host conversion. Then use the newer fixture to reset only the muted oscillator and confirm that the active channel keeps its phase. |
| 10 | Both the earlier workflow and the turn-eight case pass | Make a two-channel test tone with each oscillator’s measured period. | Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — both periods are measurable, the other keeps its frequency, and the active channel keeps its phase. |

### 35.9 Controller peripherals

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help me test a cartridge that uses more than a single basic controller. | Connect two simulated pads. Each port reports its own buttons. |
| 2 | Each port reports its own buttons | Test simultaneous presses. | Record two buttons at one tick. Both bits reach the cartridge. |
| 2 | If both ports mirror one pad | Trace the input device assigned to each port. | Send opposite directions and compare guest reads. |
| 3 | Both bits reach the cartridge | Add a pointer fixture. | Aim at three screen landmarks. Coordinates follow the displayed orientation. |
| 4 | Coordinates follow the displayed orientation | Disconnect during a read. | Inspect guest values. The documented unplug state appears. |
| 5 | The documented unplug state appears | Save a controller recording. | Replay from reset and compare input latches. |
| 6 | The turn-five check passes | Can the homebrew controller report held buttons? | Hold two buttons across repeated polls. Both bits remain set. |
| 7 | Both bits remain set | Can we release one between polls? | Release one between polls. Only its bit clears. |
| 7 | If the turn-six result differs | Can we trace what happens when we hold two buttons across repeated polls? I expected this result — both bits remain set. | Repeat the turn-six test from its starting state. Confirm that both bits remain set. |
| 8 | Only its bit clears | I’d also like to unplug the simulated controller. | Unplug the simulated controller. The port returns its declared idle state. |
| 9 | The port returns its declared idle state | Can we keep a regression case for what happens when we unplug the simulated controller? I’d like it exercised alongside the opening example. | On the earlier fixture, repeat the turn-one check. Connect two simulated pads. Each port reports its own buttons. Then use the newer fixture to unplug the simulated controller and confirm that the port returns its declared idle state. |
| 10 | Both the earlier workflow and the turn-eight case pass | Give me a poll trace covering hold, release and disconnect. | Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — both bits remain set, only its bit clears, and the port returns its declared idle state. |

### 35.10 Compatibility regression runner

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help me tell which cartridges changed behavior after a core edit. | Run small self-authored test cartridges. Each has an individually attributable result. |
| 2 | Each has an individually attributable result | Group tests by subsystem. | Select graphics only. Unrelated cartridges are excluded. |
| 2 | If failures only show a final hash | Identify the first differing checkpoint. | Compare CPU, memory and frame samples at the earliest mismatch. |
| 3 | Unrelated cartridges are excluded | Pin known spec variants. | Run both modes. Expected differences are recorded separately. |
| 4 | Expected differences are recorded separately | Reproduce a slow failure. | Start at its last valid checkpoint. The mismatch recurs. |
| 5 | The mismatch recurs | Publish a test report with the build. | Match fixture versions, guest cycles and outcome hashes. |
| 6 | The turn-five check passes | Can the suite find the first visibly wrong frame? | Run a reference cartridge with numbered frames. Matching frame hashes are recorded. |
| 7 | Matching frame hashes are recorded | Now I’d like to alter one expected frame in the fixture. | Alter one expected frame in the fixture. The report names that first difference. |
| 7 | If the turn-six result differs | Can we trace what happens when we run a reference cartridge with numbered frames? I expected this result — matching frame hashes are recorded. | Capture the failing case, then repeat it once after the change. Confirm that matching frame hashes are recorded. |
| 8 | The report names that first difference | Now help me rerun just that cartridge. | Rerun just that cartridge. The same frame difference is reported. |
| 9 | The same frame difference is reported | Can we keep the turn-three example working when we rerun just that cartridge? Give me a repeatable check for both. | On the earlier fixture, repeat the turn-three check. Run both modes. Expected differences are recorded separately. Then use the newer fixture to rerun just that cartridge and confirm that the same frame difference is reported. |
| 10 | Both the earlier workflow and the turn-eight case pass | Give me a regression report identifying the first mismatched frame. | Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — matching frame hashes are recorded, the report names that first difference, and the same frame difference is reported. |

## 36. Syntax-aware merge workbench

A maintainer merges two branches even when code moved, symbols changed name, and formatting obscures the diff.

**Engineering depth.** Syntax matching, provenance, ambiguous moves, conflict resolution, and round-tripping demand language-aware behavior.

**Milestones** — [Three-way review](#361-three-way-review) · [Comments and file representation](#362-comments-and-file-representation) · [Moves and renames](#363-moves-and-renames) · [Cross-file review](#364-cross-file-review) · [Reviewable output](#365-reviewable-output) · [Language adapters](#366-language-adapters) · [Directory-level conflicts](#367-directory-level-conflicts) · [Refactoring-aware review](#368-refactoring-aware-review) · [Merge policy profiles](#369-merge-policy-profiles) · [Conflict regression harness](#3610-conflict-regression-harness)

### 36.1 Three-way review

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Show me which parts of these two edits actually conflict. | Use independent changes on two branches plus one overlapping expression. Verify the automatic result and the unresolved range. |
| 2 | If the opening check passes | Show both parents of this resolved line. | Check provenance on a line modified by only one branch. |
| 2 | If an independent edit becomes a conflict | Show the base range shared by the two changes. | Use separate function bodies and compare each parent’s intended result. |
| 3 | Each changed line has visible provenance | Keep an unrelated whitespace change separate. | Compare the parsed result and preserved formatting. |
| 4 | Formatting changes can be isolated | Let me resolve a conflict a piece at a time. | Accept one expression and inspect unresolved neighbors. |
| 5 | Partial resolution leaves the remaining conflict visible | Undo one decision without losing another. | Compare selected hunks and the resulting syntax tree. |
| 6 | The turn-five check passes | Can we combine edits on opposite sides of a blank line? | Change different paragraphs on two branches. Both edits appear in the merge. |
| 7 | Both edits appear in the merge | Now I’d like to change the same word on both branches. | Change the same word on both branches. The overlap is surfaced. |
| 7 | If the turn-six result differs | Can we trace what happens when we change different paragraphs on two branches? I expected this result — both edits appear in the merge. | Capture the failing case, then repeat it once after the change. Confirm that both edits appear in the merge. |
| 8 | The overlap is surfaced | Now help me choose a manual wording. | Choose a manual wording. Unchanged neighboring paragraphs retain their bytes. |
| 9 | Unchanged neighboring paragraphs retain their bytes | Can we keep the turn-three example working when we choose a manual wording? Give me a repeatable check for both. | On the earlier fixture, repeat the turn-three check. Compare the parsed result and preserved formatting. Then use the newer fixture to choose a manual wording and confirm that unchanged neighboring paragraphs retain their bytes. |
| 10 | Both the earlier workflow and the turn-eight case pass | Give me a review patch that preserves the untouched paragraphs exactly. | Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — both edits appear in the merge, the overlap is surfaced, and unchanged neighboring paragraphs retain their bytes. |

### 36.2 Comments and file representation

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | My source has carefully placed comments and mixed editing histories. Help me preserve them. | Merge independent edits around a distinctive comment and inspect the exact bytes. Check the comment still describes the right statement and untouched line endings survive. |
| 2 | If the opening check passes | Keep a trailing comment attached to its statement. | Move the statement on one branch and edit its value on the other. |
| 2 | If a comment moves to the wrong statement | Keep its attachment visible through the merge. | Move one commented statement and edit its neighbor on the other branch. |
| 3 | The comment follows the right statement | Distinguish a final newline change from a substantive edit. | Compare a single-line fixture with and without its newline. |
| 4 | Newline-only changes are recognizable | Preserve the chosen line-ending convention. | Merge edits made with LF and CRLF and inspect output bytes. |
| 5 | The chosen line ending survives the merge | Fall back clearly on a file the parser cannot read. | Give it incomplete syntax and verify all source text remains available. |
| 6 | The turn-five check passes | Can a comment follow a line-ending change? | Attach a review note beside a line in a CRLF file. Its line is identifiable. |
| 7 | Its line is identifiable | What happens if we normalize endings on a review copy? | Normalize endings on a review copy. The note still points to the intended content. |
| 7 | If the turn-six result differs | Can we trace what happens when we attach a review note beside a line in a CRLF file? I expected this result — its line is identifiable. | Keep the original input and rerun the smallest failing step after the repair. Confirm that its line is identifiable. |
| 8 | The note still points to the intended content | Can we restore the original representation? | Restore the original representation. The stored line-ending policy is visible. |
| 9 | The stored line-ending policy is visible | Let’s keep a regression for the turn-four change alongside this case. It should catch a change where we restore the original representation and lose the expected result. | On the earlier fixture, repeat the turn-four check. Merge edits made with LF and CRLF and inspect output bytes. Then use the newer fixture to restore the original representation and confirm that the stored line-ending policy is visible. |
| 10 | Both the earlier workflow and the turn-eight case pass | Show me the anchored comment on both line-ending representations. | Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — its line is identifiable, the note still points to the intended content, and the stored line-ending policy is visible. |

### 36.3 Moves and renames

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | One branch moved a function. The other edited it in place. Help me keep both intentions. | Apply the move/edit fixture and a second ambiguous duplicate. Check the unambiguous result and inspect the surfaced ambiguity. |
| 2 | If the opening check passes | Preview where the moved function came from. | Match origin and destination ranges in both parents. |
| 2 | If two similar functions get combined | Show me the candidate correspondences before matching the move. | Duplicate one body and confirm ambiguous matches remain reviewable. |
| 3 | The moved origin and destination match | Leave ambiguous duplicates open for review. | Duplicate a function then edit just one copy on the other side. |
| 4 | Ambiguous duplicates remain reviewable | Keep a rename from changing unrelated same-named locals. | Use two scopes and inspect both references. |
| 5 | An unrelated local keeps its name | Verify the combined result executes both intended changes. | Run a fixture with an observable moved call and edited return. |
| 6 | The turn-five check passes | Can a rename and a small edit travel together? | Rename one file on the left and edit it on the right. The proposed result includes both. |
| 7 | The proposed result includes both | Help me give a sibling a similar name. | Give a sibling a similar name. The match still identifies the intended source. |
| 7 | If the turn-six result differs | Can we trace what happens when we rename one file on the left and edit it on the right? I expected this result — the proposed result includes both. | Record the discrepancy and retry the same steps after the fix. Confirm that the proposed result includes both. |
| 8 | The match still identifies the intended source | Next I want to reject the rename. | Reject the rename. The independent content decision stays inspectable. |
| 9 | The independent content decision stays inspectable | Can we compare the turn-five example with what happens when we reject the rename? I want to be able to repeat both on the next build. | On the earlier fixture, repeat the turn-five check. Run a fixture with an observable moved call and edited return. Then use the newer fixture to reject the rename and confirm that the independent content decision stays inspectable. |
| 10 | Both the earlier workflow and the turn-eight case pass | Make a resolution preview identifying the rename and separate edit. | Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — the proposed result includes both, the match still identifies the intended source, and the independent content decision stays inspectable. |

### 36.4 Cross-file review

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help me review a change that moves a symbol into another file. | Move a definition while the other branch edits one caller. Follow the edited caller to the moved definition and run the fixture’s example call. |
| 2 | If the opening check passes | Show the matching symbol across paths. | Inspect old/new paths and the resolved body. |
| 2 | If a cross-file move strands a caller | Trace that reference to the definition chosen by the merge. | Exercise the moved symbol from both old and newly edited call sites. |
| 3 | A cross-file definition is matched | Keep the imports that the two branches added independently. | Merge two new imported names without dropping either. |
| 4 | Independent imports survive | Highlight a reference still pointing to the old location. | Run a static check or fixture import on the merged tree. |
| 5 | Any stale reference can be located | Undo a cross-file decision together. | Confirm both definition and caller return to the earlier version. |
| 6 | The turn-five check passes | Can a symbol change span two files? | Rename a definition and one caller. Review groups the linked changes. |
| 7 | Review groups the linked changes | Can we exclude the caller from a test resolution? | Exclude the caller from a test resolution. The incomplete change is identifiable. |
| 7 | If the turn-six result differs | Can we trace what happens when we rename a definition and one caller? I expected this result — review groups the linked changes. | Repeat the turn-six test from its starting state. Confirm that review groups the linked changes. |
| 8 | The incomplete change is identifiable | I’d also like to restore the caller edit. | Restore the caller edit. Both files use the same name. |
| 9 | Both files use the same name | Can we keep a regression case for what happens when we restore the caller edit? I’d like it exercised alongside the opening example. | On the earlier fixture, repeat the turn-one check. Move a definition while the other branch edits one caller. Follow the edited caller to the moved definition and run the fixture’s example call. Then use the newer fixture to restore the caller edit and confirm that both files use the same name. |
| 10 | Both the earlier workflow and the turn-eight case pass | Give me a cross-file review with the definition and caller linked. | Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — review groups the linked changes, the incomplete change is identifiable, and both files use the same name. |

### 36.5 Reviewable output

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Let me revisit my merge decisions and give Git an ordinary file at the end. | Partially resolve, save, reopen, and finish. Parse the output, compare comments and line endings, and run the fixture’s behavior tests. |
| 2 | If the opening check passes | Keep unresolved decisions visible on reopen. | Save midway and count unresolved nodes in a new process. |
| 2 | If reopening loses a conflict decision | Keep each resolution tied to the same base and parent ranges. | Save a partly resolved merge and check accepted and pending choices. |
| 3 | Resolution state survives reopening | Write only the files I accepted. | Check completed and unfinished output paths separately. |
| 4 | Only accepted files are written | Compare the final merged file to both parents. | Inspect syntax, comments and intentional differences. |
| 5 | The merged output reflects the intended changes from both parents | Repeat the review from its saved decisions. | Export to a new directory and compare file bytes. |
| 6 | The turn-five check passes | Let me verify a merge by rebuilding it. | Export an accepted resolution. Applying it to the recorded base yields the reviewed bytes. |
| 7 | Applying it to the recorded base yields the reviewed bytes | Now I’d like to add an untracked file to the destination. | Add an untracked file to the destination. Applying the resolution leaves it untouched. |
| 7 | If the turn-six result differs | Can we trace what happens when we export an accepted resolution? I expected this result — applying it to the recorded base yields the reviewed bytes. | Capture the failing case, then repeat it once after the change. Confirm that applying it to the recorded base yields the reviewed bytes. |
| 8 | Applying the resolution leaves it untouched | Now help me apply to a changed base copy. | Apply to a changed base copy. Any base mismatch is visible. |
| 9 | Any base mismatch is visible | Can we keep the turn-three example working when we apply to a changed base copy? Give me a repeatable check for both. | On the earlier fixture, repeat the turn-three check. Check completed and unfinished output paths separately. Then use the newer fixture to apply to a changed base copy and confirm that any base mismatch is visible. |
| 10 | Both the earlier workflow and the turn-eight case pass | Give me a clean-base replay that reproduces the reviewed bytes. | Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — applying it to the recorded base yields the reviewed bytes, applying the resolution leaves it untouched, and any base mismatch is visible. |

### 36.6 Language adapters

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Let me add a second language without changing the merge decisions that already work. | Merge independent edits in a second grammar. Both intended changes survive. |
| 2 | Both intended changes survive | Keep source trivia. | Move a commented declaration. Comments remain attributable. |
| 2 | If different node kinds match by accident | Show adapter-specific node identities. | Compare similarly shaped declarations of different kinds. |
| 3 | Comments remain attributable | Handle an unsupported language construct. | Inspect its fallback range. Untouched bytes survive. |
| 4 | Untouched bytes survive | Compare adapters on malformed source. | Use one incomplete declaration. Valid neighboring declarations stay reviewable. |
| 5 | Valid neighboring declarations stay reviewable | Run a compatibility suite. | Compare prior language results and round-tripped source bytes. |
| 6 | The turn-five check passes | Can a language adapter handle repeated method names? | Edit two classes with a method named run. Changes identify the correct enclosing classes. |
| 7 | Changes identify the correct enclosing classes | What happens if we reorder the classes? | Reorder the classes. Matching still uses the intended symbols. |
| 7 | If the turn-six result differs | Can we trace what happens when we edit two classes with a method named run? I expected this result — changes identify the correct enclosing classes. | Keep the original input and rerun the smallest failing step after the repair. Confirm that changes identify the correct enclosing classes. |
| 8 | Matching still uses the intended symbols | Can we introduce unsupported syntax in one file? | Introduce unsupported syntax in one file. Fallback is explicit for that file. |
| 9 | Fallback is explicit for that file | Let’s keep a regression for the turn-four change alongside this case. It should catch a change where we introduce unsupported syntax in one file and lose the expected result. | On the earlier fixture, repeat the turn-four check. Use one incomplete declaration. Valid neighboring declarations stay reviewable. Then use the newer fixture to introduce unsupported syntax in one file and confirm that fallback is explicit for that file. |
| 10 | Both the earlier workflow and the turn-eight case pass | Show me which class owns each matching method edit. | Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — changes identify the correct enclosing classes, matching still uses the intended symbols, and fallback is explicit for that file. |

### 36.7 Directory-level conflicts

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help me reconcile two branches that reorganized the same folders. | Move a directory on one side and edit its contents on the other. The edit appears at the resolved path. |
| 2 | The edit appears at the resolved path | Handle a rename versus delete. | Inspect alternatives. Both branch intentions are visible. |
| 2 | If both paths appear as unrelated new files | Show the candidate move relationship. | Compare source identity across the rename. |
| 3 | Both branch intentions are visible | Keep two same-named files distinct. | Merge their parent directories. Contents remain recoverable. |
| 4 | Contents remain recoverable | Preview the planned file operations. | Cancel the merge. The working copy remains untouched. |
| 5 | The working copy remains untouched | Apply the reviewed operation set. | Compare final paths and file hashes with the preview. |
| 6 | The turn-five check passes | Can two directory moves collide? | Move separate directories to one destination name. The path collision is identified. |
| 7 | The path collision is identified | Help me choose a distinct destination for one. | Choose a distinct destination for one. Both trees remain present. |
| 7 | If the turn-six result differs | Can we trace what happens when we move separate directories to one destination name? I expected this result — the path collision is identified. | Record the discrepancy and retry the same steps after the fix. Confirm that the path collision is identified. |
| 8 | Both trees remain present | Next I want to inspect a same-named child in each. | Inspect a same-named child in each. Contents match their respective source trees. |
| 9 | Contents match their respective source trees | Can we compare the turn-five example with what happens when we inspect a same-named child in each? I want to be able to repeat both on the next build. | On the earlier fixture, repeat the turn-five check. Compare final paths and file hashes with the preview. Then use the newer fixture to inspect a same-named child in each and confirm that contents match their respective source trees. |
| 10 | Both the earlier workflow and the turn-eight case pass | Give me the resolved destination tree with both source identities visible. | Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — the path collision is identified, both trees remain present, and contents match their respective source trees. |

### 36.8 Refactoring-aware review

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help me keep a method extraction and a behavioral fix to the original code. | Extract a helper on one branch and edit its former body on the other. The competing intentions are reviewable. |
| 2 | The competing intentions are reviewable | Preserve a changed call argument. | Inspect merged call sites. Arguments reflect the independent edit. |
| 2 | If a fix lands in the wrong duplicate | Show the source span and both candidate helpers. | Compare two near-identical helper bodies. |
| 3 | Arguments reflect the independent edit | Track a signature change across callers. | Run fixture type checks. Remaining inconsistencies are named. |
| 4 | Remaining inconsistencies are named | Keep a rejected mapping rejected. | Reopen the review. The rejected candidate stays distinguishable. |
| 5 | The rejected candidate stays distinguishable | Execute the merged behavior fixture. | Compare outputs for both intended changes. |
| 6 | The turn-five check passes | Can a parameter rename coexist with a body edit? | Rename a parameter on one side and edit a return expression on the other. Both choices remain reviewable. |
| 7 | Both choices remain reviewable | Can we add a nested variable with the old name? | Add a nested variable with the old name. Its scope stays distinct. |
| 7 | If the turn-six result differs | Can we trace what happens when we rename a parameter on one side and edit a return expression on the other? I expected this result — both choices remain reviewable. | Repeat the turn-six test from its starting state. Confirm that both choices remain reviewable. |
| 8 | Its scope stays distinct | I’d also like to accept the combined edit. | Accept the combined edit. References resolve to the intended declaration. |
| 9 | References resolve to the intended declaration | Can we keep a regression case for what happens when we accept the combined edit? I’d like it exercised alongside the opening example. | On the earlier fixture, repeat the turn-one check. Extract a helper on one branch and edit its former body on the other. The competing intentions are reviewable. Then use the newer fixture to accept the combined edit and confirm that references resolve to the intended declaration. |
| 10 | Both the earlier workflow and the turn-eight case pass | Give me a scope-aware comparison of the renamed parameter and nested name. | Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — both choices remain reviewable, its scope stays distinct, and references resolve to the intended declaration. |

### 36.9 Merge policy profiles

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | I want consistent treatment of generated files and human-edited source. | Apply local rules to a mixed tree. Every path shows its chosen strategy. |
| 2 | Every path shows its chosen strategy | Keep generated-file rebuilds explicit. | Inspect a generated conflict. Its regeneration step is identified. |
| 2 | If a broad rule wins unexpectedly | Explain rule precedence for this path. | Compare a directory pattern and a single-file override. |
| 3 | Its regeneration step is identified | Preview policy changes without applying. | Switch profiles. Proposed resolutions differ predictably. |
| 4 | Proposed resolutions differ predictably | Disable a rule for one merge. | Reopen the project. The global policy is intact. |
| 5 | The global policy is intact | Export the active profile. | Repeat the fixture in a clean checkout and compare decisions. |
| 6 | The turn-five check passes | Let one directory use a different merge policy. | Apply a local rule to generated text. Its chosen policy is visible. |
| 7 | Its chosen policy is visible | Now I’d like to place a similar file outside the directory. | Place a similar file outside the directory. The default policy applies there. |
| 7 | If the turn-six result differs | Can we trace what happens when we apply a local rule to generated text? I expected this result — its chosen policy is visible. | Capture the failing case, then repeat it once after the change. Confirm that its chosen policy is visible. |
| 8 | The default policy applies there | Now help me remove the local rule. | Remove the local rule. Both files use the default. |
| 9 | Both files use the default | Can we keep the turn-three example working when we remove the local rule? Give me a repeatable check for both. | On the earlier fixture, repeat the turn-three check. Switch profiles. Proposed resolutions differ predictably. Then use the newer fixture to remove the local rule and confirm that both files use the default. |
| 10 | Both the earlier workflow and the turn-eight case pass | Show which rule selected the merge policy for each of the two files. | Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — its chosen policy is visible, the default policy applies there, and both files use the default. |

### 36.10 Conflict regression harness

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help me keep a difficult merge as a repeatable example. | Capture base, left and right inputs. Rerunning recreates the original dispute. |
| 2 | Rerunning recreates the original dispute | Store allowed alternative resolutions. | Test two equivalent outputs. Each accepted variant is identified. |
| 2 | If saved examples depend on local files | List every required fixture input. | Move the sample and rerun offline. |
| 3 | Each accepted variant is identified | Reduce an oversized example. | Remove unrelated declarations. The same conflict remains. |
| 4 | The same conflict remains | Measure false automatic resolutions. | Include a deliberately ambiguous case. It stays flagged for review. |
| 5 | It stays flagged for review | Compare resolver versions. | Produce per-fixture changes with links to the differing spans. |
| 6 | The turn-five check passes | Can the harness check rejected resolutions too? | Store a fixture with an intentionally unresolved region. The expected conflict is recorded. |
| 7 | The expected conflict is recorded | What happens if we change only the fixture expectation? | Change only the fixture expectation. The runner exposes the discrepancy. |
| 7 | If the turn-six result differs | Can we trace what happens when we store a fixture with an intentionally unresolved region? I expected this result — the expected conflict is recorded. | Keep the original input and rerun the smallest failing step after the repair. Confirm that the expected conflict is recorded. |
| 8 | The runner exposes the discrepancy | Can we restore the expectation? | Restore the expectation. The original conflict fixture passes. |
| 9 | The original conflict fixture passes | Let’s keep a regression for the turn-four change alongside this case. It should catch a change where we restore the expectation and lose the expected result. | On the earlier fixture, repeat the turn-four check. Include a deliberately ambiguous case. It stays flagged for review. Then use the newer fixture to restore the expectation and confirm that the original conflict fixture passes. |
| 10 | Both the earlier workflow and the turn-eight case pass | Give me a regression fixture that passes when the expected conflict is present. | Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — the expected conflict is recorded, the runner exposes the discrepancy, and the original conflict fixture passes. |

## 37. Terminal emulator and multiplexer

A developer runs long terminal sessions and reattaches without losing layout or text semantics.

**Engineering depth.** Escape-sequence parsing, Unicode graphemes, resize reflow, job control, and persistent sessions challenge simple terminal grids.

**Milestones** — [Terminal grid](#371-terminal-grid) · [Keyboard and selection](#372-keyboard-and-selection) · [Resizing and scrollback](#373-resizing-and-scrollback) · [Panes and process lifecycle](#374-panes-and-process-lifecycle) · [Detach and reattach](#375-detach-and-reattach) · [Terminal graphics](#376-terminal-graphics) · [Searchable session history](#377-searchable-session-history) · [Accessible terminal navigation](#378-accessible-terminal-navigation) · [Session recording and playback](#379-session-recording-and-playback) · [Layout profiles](#3710-layout-profiles)

### 37.1 Terminal grid

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Run an interactive text program and show its output faithfully. | Feed recorded cursor moves, erase commands, combining marks and double-width characters. Compare the final cell grid to a known result. |
| 2 | If the opening check passes | Erase just one region of the grid. | Feed a cursor move and erase sequence against marked cells. |
| 2 | If a wide character corrupts the next cell | Keep its continuation cell consistent when overwriting it. | Overwrite each half of a final-column wide glyph and inspect the grid. |
| 3 | Partial erases affect the intended cells | Keep wide characters aligned at the right edge. | Print a double-width glyph in the final two columns. |
| 4 | Wide glyphs survive right-edge placement | Handle an escape sequence arriving in pieces. | Split a recorded stream at each possible byte boundary. |
| 5 | Splitting a control sequence preserves its meaning | Replay the same screen from reset. | Compare cell text, attributes and cursor position. |
| 6 | The turn-five check passes | Can a double-width glyph touch the right edge? | Print one near the final column. Wrapping follows the terminal’s width rule. |
| 7 | Wrapping follows the terminal’s width rule | What happens if we erase its lead cell? | Erase its lead cell. No orphan half remains. |
| 7 | If the turn-six result differs | Can we trace what happens when we print one near the final column? I expected this result — wrapping follows the terminal’s width rule. | Keep the original input and rerun the smallest failing step after the repair. Confirm that wrapping follows the terminal’s width rule. |
| 8 | No orphan half remains | Can we write a narrow glyph over its former position? | Write a narrow glyph over its former position. Adjacent cells remain aligned. |
| 9 | Adjacent cells remain aligned | Let’s keep a regression for the turn-four change alongside this case. It should catch a change where we write a narrow glyph over its former position and lose the expected result. | On the earlier fixture, repeat the turn-four check. Split a recorded stream at each possible byte boundary. Then use the newer fixture to write a narrow glyph over its former position and confirm that adjacent cells remain aligned. |
| 10 | Both the earlier workflow and the turn-eight case pass | Give me a grid transcript around the erased double-width character. | Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — wrapping follows the terminal’s width rule, no orphan half remains, and adjacent cells remain aligned. |

### 37.2 Keyboard and selection

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | I want editing and copying to feel predictable inside a real terminal program. | Type accented and ordinary text into a local key-event viewer. Compare received events and decoded text with the typed keys and Unicode characters. |
| 2 | If the opening check passes | Distinguish literal Escape from modified keys. | Inspect the received encodings under the documented mode. |
| 2 | If a paste behaves like separately typed commands | Preserve paste mode around the whole pasted text. | Use a local byte-reporting client and inspect delimiters and payload. |
| 3 | Key encodings can be inspected | Paste multiple lines into a bracketed-paste client. | Check start/end markers and exact payload. |
| 4 | Pasted payload and markers arrive correctly | Select a wrapped Unicode phrase. | Compare copied text with the original code points. |
| 5 | Unicode selection copies the source characters | Keep mouse reporting separate from local selection. | Toggle the application mode and compare delivered events. |
| 6 | The turn-five check passes | Can I copy wrapped lines as one command? | Print one line that wraps twice. Selection captures the full logical text. |
| 7 | Selection captures the full logical text | Help me add an actual newline. | Add an actual newline. Copying preserves that newline. |
| 7 | If the turn-six result differs | Can we trace what happens when we print one line that wraps twice? I expected this result — selection captures the full logical text. | Record the discrepancy and retry the same steps after the fix. Confirm that selection captures the full logical text. |
| 8 | Copying preserves that newline | Next I want to select backward across both lines. | Select backward across both lines. Copied text stays in reading order. |
| 9 | Copied text stays in reading order | Can we compare the turn-five example with what happens when we select backward across both lines? I want to be able to repeat both on the next build. | On the earlier fixture, repeat the turn-five check. Toggle the application mode and compare delivered events. Then use the newer fixture to select backward across both lines and confirm that copied text stays in reading order. |
| 10 | Both the earlier workflow and the turn-eight case pass | Show me the copied text with real and wrapped line breaks distinguished. | Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — selection captures the full logical text, copying preserves that newline, and copied text stays in reading order. |

### 37.3 Resizing and scrollback

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | I resize panes constantly and still need to copy the original command output. | Reflow a long wrapped line across three widths. Copy it back, comparing spaces and Unicode, and check the alternate screen restores correctly. |
| 2 | If the opening check passes | Keep a prompt anchored while resizing repeatedly. | Cycle three widths and inspect the last command line. |
| 2 | If resize inserts newlines into copied text | Preserve the difference between soft wrap and a hard break. | Copy a known paragraph before and after narrowing the pane. |
| 3 | Repeated resizes preserve the command | Preserve hard newlines during copy. | Compare a wrapped line and two explicitly separated lines. |
| 4 | Soft wraps differ from hard newlines | Restore scroll position after leaving the alternate screen. | Enter and exit a full-screen fixture from scrolled history. |
| 5 | Exiting the alternate screen restores scroll position | Bound memory on a very long output stream. | Set a scrollback limit and inspect oldest surviving lines and usage. |
| 6 | The turn-five check passes | Can a narrow viewport preserve a scrolled anchor? | Mark a word in history and narrow the grid. The word remains locatable. |
| 7 | The word remains locatable | Can we widen again? | Widen again. The logical line content survives reflow. |
| 7 | If the turn-six result differs | Can we trace what happens when we mark a word in history and narrow the grid? I expected this result — the word remains locatable. | Repeat the turn-six test from its starting state. Confirm that the word remains locatable. |
| 8 | The logical line content survives reflow | I’d also like to append output while scrolled up. | Append output while scrolled up. The held position follows the chosen scroll policy. |
| 9 | The held position follows the chosen scroll policy | Can we keep a regression case for what happens when we append output while scrolled up? I’d like it exercised alongside the opening example. | On the earlier fixture, repeat the turn-one check. Reflow a long wrapped line across three widths. Copy it back, comparing spaces and Unicode, and check the alternate screen restores correctly. Then use the newer fixture to append output while scrolled up and confirm that the held position follows the chosen scroll policy. |
| 10 | Both the earlier workflow and the turn-eight case pass | Give me a scrollback fixture I can narrow and widen around one marked word. | Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — the word remains locatable, the logical line content survives reflow, and the held position follows the chosen scroll policy. |

### 37.4 Panes and process lifecycle

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | I need several tasks on one screen and a reliable sense of which one has focus. | Start two labeled shells in adjacent panes. Focus each pane, type a unique marker, and verify each appears in only its intended shell. |
| 2 | If the opening check passes | Send input only to the focused pane. | Type unique markers and inspect both outputs. |
| 2 | If input lands in the wrong pane | Show which process owns keyboard focus after a split. | Type different markers before and after switching panes. |
| 3 | Markers reach the focused pane | Resize a split while both programs run. | Check reported terminal sizes and pane boundaries. |
| 4 | Both programs receive their new sizes | Show that a process exited without disturbing its neighbor. | End one fixture and inspect the other counter. |
| 5 | One process can exit without closing its neighbor | Restore a saved layout. | Compare split geometry, orientation and active pane. |
| 6 | The turn-five check passes | Can an exited pane keep its last output? | Finish a child process with a final marker. The marker and exit status remain visible. |
| 7 | The marker and exit status remain visible | Now I’d like to start another child in a sibling pane. | Start another child in a sibling pane. The exited pane keeps its history. |
| 7 | If the turn-six result differs | Can we trace what happens when we finish a child process with a final marker? I expected this result — the marker and exit status remain visible. | Capture the failing case, then repeat it once after the change. Confirm that the marker and exit status remain visible. |
| 8 | The exited pane keeps its history | Now help me close only the exited pane. | Close only the exited pane. The sibling child continues. |
| 9 | The sibling child continues | Can we keep the turn-three example working when we close only the exited pane? Give me a repeatable check for both. | On the earlier fixture, repeat the turn-three check. Check reported terminal sizes and pane boundaries. Then use the newer fixture to close only the exited pane and confirm that the sibling child continues. |
| 10 | Both the earlier workflow and the turn-eight case pass | Show the sibling pane surviving after I close the exited child. | Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — the marker and exit status remain visible, the exited pane keeps its history, and the sibling child continues. |

### 37.5 Detach and reattach

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Keep a split session alive while I close the front end. | Detach during a counter process, reattach at a new size, and verify process continuity, pane identity, cursor and scrollback. |
| 2 | If the opening check passes | Let me detach during heavy scrollback. | Verify new output is preserved through reattachment within the configured history limit. |
| 2 | If output freezes after detaching | Keep draining the running process while no viewer is attached. | Detach during a bounded counter stream and inspect the tail after reattaching. |
| 3 | The detached stream remains intact | Distinguish two sessions with identical commands. | Reattach to each and check distinct counters. |
| 4 | Identically named sessions are distinguishable | Resolve two clients asking for different sizes. | Observe the size policy and both visible grids. |
| 5 | Competing client sizes have a clear policy | Exit the final process cleanly. | Inspect session listing and confirm no orphaned fixture remains. |
| 6 | The turn-five check passes | Can a detached process finish normally? | Detach a child before its final line. It keeps running. |
| 7 | It keeps running | What happens if we reattach after exit? | Reattach after exit. Final output and exit status are available. |
| 7 | If the turn-six result differs | Can we trace what happens when we detach a child before its final line? I expected this result — it keeps running. | Keep the original input and rerun the smallest failing step after the repair. Confirm that it keeps running. |
| 8 | Final output and exit status are available | Can we attach a second viewer? | Attach a second viewer. Its history agrees on the final line. |
| 9 | Its history agrees on the final line | Let’s keep a regression for the turn-four change alongside this case. It should catch a change where we attach a second viewer and lose the expected result. | On the earlier fixture, repeat the turn-four check. Observe the size policy and both visible grids. Then use the newer fixture to attach a second viewer and confirm that its history agrees on the final line. |
| 10 | Both the earlier workflow and the turn-eight case pass | Give me a replay of the final output and exit status after detach. | Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — it keeps running, final output and exit status are available, and its history agrees on the final line. |

### 37.6 Terminal graphics

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help me display inline images alongside terminal text. | Render a small indexed checkerboard. Numbered corners appear in the expected cells. |
| 2 | Numbered corners appear in the expected cells | Resize a pane under a picture. | Inspect its bounds. The selected scaling rule holds. |
| 2 | If images move independently of their lines | Show the cell anchor for the image. | Scroll exactly one line and compare the anchor. |
| 3 | The selected scaling rule holds | Cover part of an image with text. | Redraw those cells. The intended layering appears. |
| 4 | The intended layering appears | Bound graphics memory. | Send repeated large fixtures. Eviction leaves the text grid usable. |
| 5 | Eviction leaves the text grid usable | Replay a graphics transcript. | Compare final text cells and visible image placements. |
| 6 | The turn-five check passes | Can graphics scroll with their text anchor? | Place a small image beside a labeled line. It aligns with that line. |
| 7 | It aligns with that line | Help me scroll the anchor by two rows. | Scroll the anchor by two rows. The image moves by the same amount. |
| 7 | If the turn-six result differs | Can we trace what happens when we place a small image beside a labeled line? I expected this result — it aligns with that line. | Record the discrepancy and retry the same steps after the fix. Confirm that it aligns with that line. |
| 8 | The image moves by the same amount | Next I want to erase the anchor region. | Erase the anchor region. Image cleanup follows the declared erase rule. |
| 9 | Image cleanup follows the declared erase rule | Can we compare the turn-five example with what happens when we erase the anchor region? I want to be able to repeat both on the next build. | On the earlier fixture, repeat the turn-five check. Compare final text cells and visible image placements. Then use the newer fixture to erase the anchor region and confirm that image cleanup follows the declared erase rule. |
| 10 | Both the earlier workflow and the turn-eight case pass | Save a graphics example with an anchored image I can scroll and erase. | Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — it aligns with that line, the image moves by the same amount, and image cleanup follows the declared erase rule. |

### 37.7 Searchable session history

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help me find a command’s output after it has scrolled away. | Search two occurrences of one phrase. Each opens its own logical line. |
| 2 | Each opens its own logical line | Search backward from the cursor. | Advance through hits. Order follows the scrollback. |
| 2 | If wraps produce duplicate search hits | Search the unwrapped logical line. | Compare hit counts at two pane widths. |
| 3 | Order follows the scrollback | Include literal punctuation. | Search a regex-like string in literal mode. Only exact text matches. |
| 4 | Only exact text matches | Bookmark a result. | Append more output. Its anchor survives within retention. |
| 5 | Its anchor survives within retention | Export selected history. | Compare hard breaks and Unicode text against the original stream. |
| 6 | The turn-five check passes | Can search find adjacent identical results? | Print the same token on consecutive logical lines. Each result has its own location. |
| 7 | Each result has its own location | Can we resize until one result wraps? | Resize until one result wraps. Its logical location remains usable. |
| 7 | If the turn-six result differs | Can we trace what happens when we print the same token on consecutive logical lines? I expected this result — each result has its own location. | Repeat the turn-six test from its starting state. Confirm that each result has its own location. |
| 8 | Its logical location remains usable | I’d also like to search backward from the end. | Search backward from the end. Results appear in reverse document order. |
| 9 | Results appear in reverse document order | Can we keep a regression case for what happens when we search backward from the end? I’d like it exercised alongside the opening example. | On the earlier fixture, repeat the turn-one check. Search two occurrences of one phrase. Each opens its own logical line. Then use the newer fixture to search backward from the end and confirm that results appear in reverse document order. |
| 10 | Both the earlier workflow and the turn-eight case pass | Give me a reverse-search transcript of the repeated token across a resize. | Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — each result has its own location, its logical location remains usable, and results appear in reverse document order. |

### 37.8 Accessible terminal navigation

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Let me navigate a busy terminal without losing track of the cursor. | Read a recorded prompt and output using keyboard navigation. Their order matches logical lines. |
| 2 | Their order matches logical lines | Skip rapidly updating status lines. | Enable quiet review. The reading cursor stays put. |
| 2 | If a screen reader repeats full refreshes | Expose meaningful changed regions. | Update one status cell and inspect announcements. |
| 3 | The reading cursor stays put | Move to the last prompt. | Mark shell prompt boundaries. Navigation reaches each in sequence. |
| 4 | Navigation reaches each in sequence | Announce pane focus changes. | Switch between labeled panes. The destination is clear. |
| 5 | The destination is clear | Restore accessibility preferences. | Restart and verify focus, review mode and announcements. |
| 6 | The turn-five check passes | Let me navigate output without moving the shell cursor. | Browse an earlier command using keyboard review. The shell cursor stays on its input line. |
| 7 | The shell cursor stays on its input line | Now I’d like to receive new output during review. | Receive new output during review. The reviewed text remains identifiable. |
| 7 | If the turn-six result differs | Can we trace what happens when we browse an earlier command using keyboard review? I expected this result — the shell cursor stays on its input line. | Capture the failing case, then repeat it once after the change. Confirm that the shell cursor stays on its input line. |
| 8 | The reviewed text remains identifiable | Now help me return focus to input. | Return focus to input. Typing resumes at the original shell position. |
| 9 | Typing resumes at the original shell position | Can we keep the turn-three example working when we return focus to input? Give me a repeatable check for both. | On the earlier fixture, repeat the turn-three check. Mark shell prompt boundaries. Navigation reaches each in sequence. Then use the newer fixture to return focus to input and confirm that typing resumes at the original shell position. |
| 10 | Both the earlier workflow and the turn-eight case pass | Give me a keyboard review recording that ends at the original input cursor. | Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — the shell cursor stays on its input line, the reviewed text remains identifiable, and typing resumes at the original shell position. |

### 37.9 Session recording and playback

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help me explain a terminal interaction by replaying it later. | Record timed text and resize events. Replay reconstructs the final grid. |
| 2 | Replay reconstructs the final grid | Scrub to a middle timestamp. | Resume playback. Cursor and attributes match real time. |
| 2 | If a resize changes replayed text | Store dimensions at the event boundary. | Compare grids around one resize. |
| 3 | Cursor and attributes match real time | Skip idle time. | Compare event order. Only wall-clock gaps shorten. |
| 4 | Only wall-clock gaps shorten | Exclude a chosen private input interval. | Inspect the exported recording. The omitted payload is absent. |
| 5 | The omitted payload is absent | Replay in a fresh installation. | Compare checkpoints, pane size and final visible state. |
| 6 | The turn-five check passes | Can replay seek across a resize? | Record output before and after a resize. Both grid sizes are captured. |
| 7 | Both grid sizes are captured | What happens if we seek just before the resize? | Seek just before the resize. The old width returns. |
| 7 | If the turn-six result differs | Can we trace what happens when we record output before and after a resize? I expected this result — both grid sizes are captured. | Keep the original input and rerun the smallest failing step after the repair. Confirm that both grid sizes are captured. |
| 8 | The old width returns | Can we advance across the event? | Advance across the event. The replay grid takes the recorded new width. |
| 9 | The replay grid takes the recorded new width | Let’s keep a regression for the turn-four change alongside this case. It should catch a change where we advance across the event and lose the expected result. | On the earlier fixture, repeat the turn-four check. Inspect the exported recording. The omitted payload is absent. Then use the newer fixture to advance across the event and confirm that the replay grid takes the recorded new width. |
| 10 | Both the earlier workflow and the turn-eight case pass | Show one recorded line on both sides of its captured resize event. | Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — both grid sizes are captured, the old width returns, and the replay grid takes the recorded new width. |

### 37.10 Layout profiles

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | I want a repeatable terminal workspace for different projects. | Apply a named layout. The pane arrangement matches the saved profile. |
| 2 | The pane arrangement matches the saved profile | Set per-pane starting directories. | Open two projects. Each starts at the intended path. |
| 2 | If opening a profile duplicates a task | Separate attaching from launching. | Reapply while a labeled process is alive. |
| 3 | Each starts at the intended path | Handle a missing startup command. | Inspect the failed pane. Working siblings remain interactive. |
| 4 | Working siblings remain interactive | Adapt the layout to a small display. | Reduce width. Each retained pane remains reachable. |
| 5 | Each retained pane remains reachable | Export a portable profile. | Relocate the project and verify directory substitutions and focus order. |
| 6 | The turn-five check passes | Can a saved layout adapt to a smaller window? | Restore two panes on a narrow screen. Both panes remain reachable. |
| 7 | Both panes remain reachable | Help me expand the window. | Expand the window. The saved split proportions are recoverable. |
| 7 | If the turn-six result differs | Can we trace what happens when we restore two panes on a narrow screen? I expected this result — both panes remain reachable. | Record the discrepancy and retry the same steps after the fix. Confirm that both panes remain reachable. |
| 8 | The saved split proportions are recoverable | Next I want to restore a profile with a missing working directory. | Restore a profile with a missing working directory. The affected pane identifies its fallback. |
| 9 | The affected pane identifies its fallback | Can we compare the turn-five example with what happens when we restore a profile with a missing working directory? I want to be able to repeat both on the next build. | On the earlier fixture, repeat the turn-five check. Relocate the project and verify directory substitutions and focus order. Then use the newer fixture to restore a profile with a missing working directory and confirm that the affected pane identifies its fallback. |
| 10 | Both the earlier workflow and the turn-eight case pass | Give me a layout profile I can reopen at two widths with a missing directory. | Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — both panes remain reachable, the saved split proportions are recoverable, and the affected pane identifies its fallback. |

## 38. Offline-first folder synchronization

A small team edits local folders independently and reconciles them when devices reconnect.

**Engineering depth.** Concurrent renames, deletions, conflict preservation, partial transfers, and cross-platform filesystem rules have surprising interactions.

**Milestones** — [Two-device sync](#381-two-device-sync) · [Filters and filesystem differences](#382-filters-and-filesystem-differences) · [Disconnected edits](#383-disconnected-edits) · [History and restore](#384-history-and-restore) · [Interrupted transfer](#385-interrupted-transfer) · [Selective synchronization](#386-selective-synchronization) · [Peer discovery and pairing](#387-peer-discovery-and-pairing) · [Bandwidth-aware transfers](#388-bandwidth-aware-transfers) · [Metadata fidelity](#389-metadata-fidelity) · [Status and repair console](#3810-status-and-repair-console)

### 38.1 Two-device sync

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Keep these two working folders in step and show what will change. | Add, edit, rename and delete files on one side. Compare final paths and hashes after two sync runs. |
| 2 | If the opening check passes | Preview which side will change before syncing. | Compare the preview with actual written paths. |
| 2 | If syncing a second time repeats changes | Show which file identity or state changed after the first pass. | Compare plans and hashes across two otherwise idle syncs. |
| 3 | Preview matches the applied transfer | Keep an empty file distinct from a deletion. | Sync both cases and compare directory entries. |
| 4 | Empty and deleted files are distinct | Handle a directory rename as a coherent change. | Check child paths and file hashes. |
| 5 | Whole-directory moves keep valid child paths | Run a second sync without edits. | Compare change count and destination hashes. |
| 6 | The turn-five check passes | Can two peers rename an unchanged file? | Rename a file on one peer. Its content arrives under the new name on the other. |
| 7 | Its content arrives under the new name on the other | Help me edit the renamed copy. | Edit the renamed copy. The original peer receives that change. |
| 7 | If the turn-six result differs | Can we trace what happens when we rename a file on one peer? I expected this result — its content arrives under the new name on the other. | Record the discrepancy and retry the same steps after the fix. Confirm that its content arrives under the new name on the other. |
| 8 | The original peer receives that change | Next I want to sync again with no edits. | Sync again with no edits. Both trees keep one copy. |
| 9 | Both trees keep one copy | Can we compare the turn-five example with what happens when we sync again with no edits? I want to be able to repeat both on the next build. | On the earlier fixture, repeat the turn-five check. Compare change count and destination hashes. Then use the newer fixture to sync again with no edits and confirm that both trees keep one copy. |
| 10 | Both the earlier workflow and the turn-eight case pass | Show me both peer trees after the renamed file is edited and synced. | Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — its content arrives under the new name on the other, the original peer receives that change, and both trees keep one copy. |

### 38.2 Filters and filesystem differences

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | I want to sync a project between two machines with different filesystem rules. | Include a local-only cache and two similarly named files. Inspect the sync plan for excluded files and the reported behavior for any case collision. |
| 2 | If the opening check passes | Exclude generated caches while keeping source files. | Edit both and inspect planned transfers. |
| 2 | If a filtered cache is treated as deleted | Keep exclusion distinct from an explicit deletion. | Narrow a filter and inspect destination files before and after the preview. |
| 3 | Cache changes stay excluded | Show me a case-only naming collision. | Use a case-insensitive test volume or simulated policy. |
| 4 | A case collision is visible | Make symlink treatment explicit. | Sync a relative link and inspect whether its target bytes were copied. |
| 5 | Link handling follows the chosen rule | Change a filter without silently deleting work. | Narrow the rule and inspect preview and existing local files. |
| 6 | The turn-five check passes | Can an excluded directory contain an included exception? | Configure one explicit file exception. The preview shows its inclusion status. |
| 7 | The preview shows its inclusion status | Can we change an excluded sibling? | Change an excluded sibling. The sibling produces no transfer. |
| 7 | If the turn-six result differs | Can we trace what happens when we configure one explicit file exception? I expected this result — the preview shows its inclusion status. | Repeat the turn-six test from its starting state. Confirm that the preview shows its inclusion status. |
| 8 | The sibling produces no transfer | I’d also like to remove the exception. | Remove the exception. Both peers show the new effective rule. |
| 9 | Both peers show the new effective rule | Can we keep a regression case for what happens when we remove the exception? I’d like it exercised alongside the opening example. | On the earlier fixture, repeat the turn-one check. Include a local-only cache and two similarly named files. Inspect the sync plan for excluded files and the reported behavior for any case collision. Then use the newer fixture to remove the exception and confirm that both peers show the new effective rule. |
| 10 | Both the earlier workflow and the turn-eight case pass | Give me a filter preview naming the exception and excluded sibling. | Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — the preview shows its inclusion status, the sibling produces no transfer, and both peers show the new effective rule. |

### 38.3 Disconnected edits

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | We both edited the same file offline. Help us keep both versions. | Edit versus edit, rename versus edit, and delete versus edit on separate peers. Check that each side can recover every conflicting version. |
| 2 | If the opening check passes | Keep both offline revisions identifiable. | Inspect contents and origin of both conflict copies. |
| 2 | If one concurrent edit disappears | Preserve both versions until I resolve this file. | Make conflicting edits on disconnected peers and recover each exact byte sequence. |
| 3 | Both competing byte sequences survive | Show a directory rename racing a child edit. | Compare the resolved tree with both starting histories. |
| 4 | A directory move can be reconciled with child edits | Let me choose a resolution once and propagate it. | Resolve on one peer and repeat sync both ways. |
| 5 | A recorded resolution reaches the second peer | Bring a third offline peer back later. | Verify an old edit cannot silently resurrect a resolved conflict. |
| 6 | The turn-five check passes | Can an offline rename meet an offline edit? | Rename on one peer and edit on another. Reconciliation preserves the edited bytes. |
| 7 | Reconciliation preserves the edited bytes | Now I’d like to add a second file under the old name. | Add a second file under the old name. Its distinct identity is reviewable. |
| 7 | If the turn-six result differs | Can we trace what happens when we rename on one peer and edit on another? I expected this result — reconciliation preserves the edited bytes. | Capture the failing case, then repeat it once after the change. Confirm that reconciliation preserves the edited bytes. |
| 8 | Its distinct identity is reviewable | Now help me repeat the resolved sync. | Repeat the resolved sync. The same conflict does not recur. |
| 9 | The same conflict does not recur | Can we keep the turn-three example working when we repeat the resolved sync? Give me a repeatable check for both. | On the earlier fixture, repeat the turn-three check. Compare the resolved tree with both starting histories. Then use the newer fixture to repeat the resolved sync and confirm that the same conflict does not recur. |
| 10 | Both the earlier workflow and the turn-eight case pass | Give me a conflict record distinguishing the edited file from the reused old name. | Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — reconciliation preserves the edited bytes, its distinct identity is reviewable, and the same conflict does not recur. |

### 38.4 History and restore

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | I want yesterday’s copy of a file after today’s version already synced. | Sync three distinguishable revisions and restore the middle one. Hash the restored bytes and compare them with the saved middle revision. |
| 2 | If the opening check passes | Preview exactly what the restore will replace. | Compare version IDs and hashes before writing. |
| 2 | If restore overwrites the wrong path | Show the historical path and proposed destination separately. | Restore a renamed file beside its current version and verify both. |
| 3 | The proposed destination is unambiguous | Restore a renamed file to a different destination. | Check both current and restored paths. |
| 4 | Restoring a renamed file preserves the current copy | Make retention limits visible. | Expire the oldest revision and inspect which restores are available. |
| 5 | Version expiry is visible | Sync a restored version to another peer. | Check the restored bytes arrive as an intentional new change. |
| 6 | The turn-five check passes | Let me restore one file beside its latest version. | Choose an earlier revision. Its content preview matches the old bytes. |
| 7 | Its content preview matches the old bytes | What happens if we restore under a different name? | Restore under a different name. The current file stays intact. |
| 7 | If the turn-six result differs | Can we trace what happens when we choose an earlier revision? I expected this result — its content preview matches the old bytes. | Keep the original input and rerun the smallest failing step after the repair. Confirm that its content preview matches the old bytes. |
| 8 | The current file stays intact | Can we sync both names? | Sync both names. The second peer receives both intended contents. |
| 9 | The second peer receives both intended contents | Let’s keep a regression for the turn-four change alongside this case. It should catch a change where we sync both names and lose the expected result. | On the earlier fixture, repeat the turn-four check. Expire the oldest revision and inspect which restores are available. Then use the newer fixture to sync both names and confirm that the second peer receives both intended contents. |
| 10 | Both the earlier workflow and the turn-eight case pass | Show the current file and separate restored version on both peers. | Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — its content preview matches the old bytes, the current file stays intact, and the second peer receives both intended contents. |

### 38.5 Interrupted transfer

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | One laptop drops out halfway through syncing a large file. | Stop a transfer mid-file and resume it. Check no partial file replaces the old version, both hashes converge, and retry adds no duplicates. |
| 2 | If the opening check passes | Resume a large transfer after the source was edited. | Verify the old partial content cannot be combined with the new file. |
| 2 | If a resume produces mixed file contents | Restart or verify blocks against the current source revision. | Modify the source during interruption and compare both completed file hashes. |
| 3 | A changed source invalidates stale partial data | Detect a damaged transferred block. | Change a byte in a disposable staging copy and inspect verification. |
| 4 | Corruption is detected before replacement | Make out-of-space recovery understandable. | Use a small test quota and verify the last complete file remains readable. |
| 5 | Space exhaustion leaves the last complete file readable | Retry both peers after reconnecting. | Compare final trees, hashes and a zero-change follow-up sync. |
| 6 | The turn-five check passes | Can a partial transfer resume across a rename? | Interrupt a large test-file transfer. Partial data is distinguishable from complete output. |
| 7 | Partial data is distinguishable from complete output | Help me rename the source before resuming. | Rename the source before resuming. The proposed destination reflects the change or requests review. |
| 7 | If the turn-six result differs | Can we trace what happens when we interrupt a large test-file transfer? I expected this result — partial data is distinguishable from complete output. | Record the discrepancy and retry the same steps after the fix. Confirm that partial data is distinguishable from complete output. |
| 8 | The proposed destination reflects the change or requests review | Next I want to resume against the verified source. | Resume against the verified source. Final bytes match the source hash. |
| 9 | Final bytes match the source hash | Can we compare the turn-five example with what happens when we resume against the verified source? I want to be able to repeat both on the next build. | On the earlier fixture, repeat the turn-five check. Compare final trees, hashes and a zero-change follow-up sync. Then use the newer fixture to resume against the verified source and confirm that final bytes match the source hash. |
| 10 | Both the earlier workflow and the turn-eight case pass | Give me transfer evidence identifying the renamed source and final verified bytes. | Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — partial data is distinguishable from complete output, the proposed destination reflects the change or requests review, and final bytes match the source hash. |

### 38.6 Selective synchronization

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help me keep a small laptop useful without copying an entire archive. | Mark one subtree for local availability. Only selected contents are hydrated. |
| 2 | Only selected contents are hydrated | Fetch one file on demand. | Open a placeholder. Its checksum matches the source. |
| 2 | If an unselected file looks deleted | Distinguish remote-only state from removal. | Compare a remote placeholder with a deleted file. |
| 3 | Its checksum matches the source | Evict a clean local copy. | Reopen the listing. Remote availability remains visible. |
| 4 | Remote availability remains visible | Protect unsynced edits from eviction. | Attempt cleanup after an offline edit. The local change is retained. |
| 5 | The local change is retained | Reconnect after policy changes. | Compare selected paths and unresolved local changes. |
| 6 | The turn-five check passes | Can one peer keep a folder on demand? | Mark a folder metadata-only. Its entries stay discoverable. |
| 7 | Its entries stay discoverable | Can we request one member? | Request one member. Only that file becomes locally available. |
| 7 | If the turn-six result differs | Can we trace what happens when we mark a folder metadata-only? I expected this result — its entries stay discoverable. | Repeat the turn-six test from its starting state. Confirm that its entries stay discoverable. |
| 8 | Only that file becomes locally available | I’d also like to go offline and open it. | Go offline and open it. The downloaded member remains readable. |
| 9 | The downloaded member remains readable | Can we keep a regression case for what happens when we go offline and open it? I’d like it exercised alongside the opening example. | On the earlier fixture, repeat the turn-one check. Mark one subtree for local availability. Only selected contents are hydrated. Then use the newer fixture to go offline and open it and confirm that the downloaded member remains readable. |
| 10 | Both the earlier workflow and the turn-eight case pass | Give me an offline inventory distinguishing the resident and on-demand files. | Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — its entries stay discoverable, only that file becomes locally available, and the downloaded member remains readable. |

### 38.7 Peer discovery and pairing

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help my own devices recognize the same shared workspace on a local network. | Pair two test peers deliberately. Only the selected share is offered. |
| 2 | Only the selected share is offered | Limit a share to one folder. | Advertise a sibling folder. The peer sees only the configured share. |
| 2 | If the wrong same-named share appears | Show peer and workspace identities separately. | Create matching display names with distinct IDs. |
| 3 | The peer sees only the configured share | Revoke an already paired peer. | Attempt a normal sync. The removed peer no longer participates. |
| 4 | The removed peer no longer participates | Reconnect after an address change. | Confirm identity. Existing history remains associated with the same peer. |
| 5 | Existing history remains associated with the same peer | Review the pairing history. | Match device IDs, share scope and revocation status. |
| 6 | The turn-five check passes | Can two test peers use the same display name? | Pair the intended local test peer. Its stable identity is recorded. |
| 7 | Its stable identity is recorded | Now I’d like to introduce another peer under the same display name. | Introduce another peer under the same display name. The two candidates remain distinguishable. |
| 7 | If the turn-six result differs | Can we trace what happens when we pair the intended local test peer? I expected this result — its stable identity is recorded. | Capture the failing case, then repeat it once after the change. Confirm that its stable identity is recorded. |
| 8 | The two candidates remain distinguishable | Now help me remove the original pairing. | Remove the original pairing. The other peer gains no inherited pairing. |
| 9 | The other peer gains no inherited pairing | Can we keep the turn-three example working when we remove the original pairing? Give me a repeatable check for both. | On the earlier fixture, repeat the turn-three check. Attempt a normal sync. The removed peer no longer participates. Then use the newer fixture to remove the original pairing and confirm that the other peer gains no inherited pairing. |
| 10 | Both the earlier workflow and the turn-eight case pass | Give me a pairing view that distinguishes two peers using one display name. | Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — its stable identity is recorded, the two candidates remain distinguishable, and the other peer gains no inherited pairing. |

### 38.8 Bandwidth-aware transfers

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | I want background sync to respect the link while foreground work stays usable. | Cap a transfer of a known file. Sustained rate follows the configured budget. |
| 2 | Sustained rate follows the configured budget | Prioritize a small urgent file. | Queue it behind a large file. Completion order reflects priority. |
| 2 | If bursts consume the whole link | Show the measured window behind the limiter. | Compare short and sustained throughput. |
| 3 | Completion order reflects priority | Pause a metered connection. | Inspect transfers. Staged data remains reusable. |
| 4 | Staged data remains reusable | Allocate bandwidth across two peers. | Measure each stream. The total stays within the shared budget. |
| 5 | The total stays within the shared budget | Resume normal speed. | Verify file hashes and that no duplicate work remains. |
| 6 | The turn-five check passes | Can a short transfer finish beside a long one? | Queue a small file behind a throttled large file. Individual progress is visible. |
| 7 | Individual progress is visible | What happens if we pause the large file? | Pause the large file. The small file can finish. |
| 7 | If the turn-six result differs | Can we trace what happens when we queue a small file behind a throttled large file? I expected this result — individual progress is visible. | Keep the original input and rerun the smallest failing step after the repair. Confirm that individual progress is visible. |
| 8 | The small file can finish | Can we resume the large file? | Resume the large file. Its completed byte count progresses from the valid checkpoint. |
| 9 | Its completed byte count progresses from the valid checkpoint | Let’s keep a regression for the turn-four change alongside this case. It should catch a change where we resume the large file and lose the expected result. | On the earlier fixture, repeat the turn-four check. Measure each stream. The total stays within the shared budget. Then use the newer fixture to resume the large file and confirm that its completed byte count progresses from the valid checkpoint. |
| 10 | Both the earlier workflow and the turn-eight case pass | Show me when the small transfer finished relative to the paused large transfer. | Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — individual progress is visible, the small file can finish, and its completed byte count progresses from the valid checkpoint. |

### 38.9 Metadata fidelity

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help me move creative project folders without losing meaningful file metadata. | Sync timestamps and selected attributes between two test trees. Supported fields match. |
| 2 | Supported fields match | Handle an unsupported attribute. | Inspect the report. The mismatch is explicit. |
| 2 | If a timestamp change never settles | Show timestamp precision on both filesystems. | Round-trip a subsecond value twice. |
| 3 | The mismatch is explicit | Preserve an executable bit where supported. | Compare source and destination modes. Policy is consistent. |
| 4 | Policy is consistent | Treat hard links deliberately. | Sync two names for one file. Their relationship follows the chosen rule. |
| 5 | Their relationship follows the chosen rule | Audit a cross-platform copy. | Compare content hashes and a per-field metadata report. |
| 6 | The turn-five check passes | Can a sync preserve an executable marker? | Copy a marked script between supporting filesystems. Its intended mode arrives. |
| 7 | Its intended mode arrives | Help me change only the mode. | Change only the mode. Metadata differences are tracked. |
| 7 | If the turn-six result differs | Can we trace what happens when we copy a marked script between supporting filesystems? I expected this result — its intended mode arrives. | Record the discrepancy and retry the same steps after the fix. Confirm that its intended mode arrives. |
| 8 | Metadata differences are tracked | Next I want to sync to a fixture lacking that metadata. | Sync to a fixture lacking that metadata. The limitation is reported for that entry. |
| 9 | The limitation is reported for that entry | Can we compare the turn-five example with what happens when we sync to a fixture lacking that metadata? I want to be able to repeat both on the next build. | On the earlier fixture, repeat the turn-five check. Compare content hashes and a per-field metadata report. Then use the newer fixture to sync to a fixture lacking that metadata and confirm that the limitation is reported for that entry. |
| 10 | Both the earlier workflow and the turn-eight case pass | Prepare a metadata comparison for a supporting and a limited filesystem. | Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — its intended mode arrives, metadata differences are tracked, and the limitation is reported for that entry. |

### 38.10 Status and repair console

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help me tell why two replicas say they are finished but still look different. | Compare two deliberately divergent trees. Discrepant paths have an attributable reason. |
| 2 | Discrepant paths have an attributable reason | Separate pending from ignored files. | Apply a filter and pause transfers. Statuses differ. |
| 2 | If counts match while bytes differ | Inspect verified content IDs. | Change a file without changing its length. |
| 3 | Statuses differ | Retry only one failed item. | Introduce an unreadable test file. Successful items stay complete. |
| 4 | Successful items stay complete | Rebuild the local catalog from the filesystem. | Compare proposed actions. Existing conflicts are retained. |
| 5 | Existing conflicts are retained | Export a reconciliation report. | Verify every discrepancy has a path, state and latest decision. |
| 6 | The turn-five check passes | Can I investigate one stuck file without resyncing everything? | Induce a read error on one test file. Its error identifies the path. |
| 7 | Its error identifies the path | Can we repair its availability? | Repair its availability. Retry succeeds for that entry. |
| 7 | If the turn-six result differs | Can we trace what happens when we induce a read error on one test file? I expected this result — its error identifies the path. | Repeat the turn-six test from its starting state. Confirm that its error identifies the path. |
| 8 | Retry succeeds for that entry | I’d also like to inspect an untouched neighboring file. | Inspect an untouched neighboring file. Its content and transfer history stay unchanged. |
| 9 | Its content and transfer history stay unchanged | Can we keep a regression case for what happens when we inspect an untouched neighboring file? I’d like it exercised alongside the opening example. | On the earlier fixture, repeat the turn-one check. Compare two deliberately divergent trees. Discrepant paths have an attributable reason. Then use the newer fixture to inspect an untouched neighboring file and confirm that its content and transfer history stay unchanged. |
| 10 | Both the earlier workflow and the turn-eight case pass | Give me a repair report showing only the affected file was transferred. | Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — its error identifies the path, retry succeeds for that entry, and its content and transfer history stay unchanged. |

## 39. Heap profiler and memory explorer

A developer wants to distinguish memory retained by a cache from objects accidentally kept alive.

**Engineering depth.** Allocation lifetimes, stack aggregation, snapshot differencing, and shared references can distort attribution.

**Milestones** — [Allocation timeline](#391-allocation-timeline) · [Capture overhead and sampling](#392-capture-overhead-and-sampling) · [Snapshot comparison](#393-snapshot-comparison) · [Flame graph navigation](#394-flame-graph-navigation) · [Object retention](#395-object-retention) · [Lifetime cohorts](#396-lifetime-cohorts) · [Allocator arenas](#397-allocator-arenas) · [Native symbol resolution](#398-native-symbol-resolution) · [Memory budgets](#399-memory-budgets) · [Remote capture handoff](#3910-remote-capture-handoff)

### 39.1 Allocation timeline

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Show me what my sample program allocated during one operation. | Use a fixture with known allocation sizes and call sites. Compare peak live bytes, total allocated bytes, and bytes after releases. |
| 2 | If the opening check passes | Separate allocation volume from current live memory. | Allocate and free the same block size repeatedly. |
| 2 | If repeated allocations inflate the live total | Separate cumulative traffic from bytes still allocated. | Allocate and release a known block repeatedly and check the ending total. |
| 3 | Live and cumulative bytes are distinct | Identify the stack for one large allocation. | Compare the reported call chain with the fixture. |
| 4 | A large allocation maps to the correct stack | Deal with a reused address correctly. | Allocate, free and reallocate there and inspect distinct lifetimes. |
| 5 | Reused addresses represent separate lifetimes | Export one short timeline. | Compare event counts and peak bytes with a hand-counted log. |
| 6 | The turn-five check passes | Can a burst of short allocations stay visible? | Allocate and free three known blocks. The timeline contains three lifetimes. |
| 7 | The timeline contains three lifetimes | Can we align two frees on one timestamp? | Align two frees on one timestamp. Counts still reconcile. |
| 7 | If the turn-six result differs | Can we trace what happens when we allocate and free three known blocks? I expected this result — the timeline contains three lifetimes. | Repeat the turn-six test from its starting state. Confirm that the timeline contains three lifetimes. |
| 8 | Counts still reconcile | I’d also like to select only the burst interval. | Select only the burst interval. The reported peak matches the known overlap. |
| 9 | The reported peak matches the known overlap | Can we keep a regression case for what happens when we select only the burst interval? I’d like it exercised alongside the opening example. | On the earlier fixture, repeat the turn-one check. Use a fixture with known allocation sizes and call sites. Compare peak live bytes, total allocated bytes, and bytes after releases. Then use the newer fixture to select only the burst interval and confirm that the reported peak matches the known overlap. |
| 10 | Both the earlier workflow and the turn-eight case pass | Give me a burst timeline with the three allocations and their overlap marked. | Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — the timeline contains three lifetimes, counts still reconcile, and the reported peak matches the known overlap. |

### 39.2 Capture overhead and sampling

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | I want useful profiles without drowning my program in recorded events. | Compare a short deterministic workload with full and sampled capture. Compare reported live totals and elapsed time against the known fixture and full capture. |
| 2 | If the opening check passes | Show what the sampling estimate represents. | Inspect observed sample count and estimated bytes separately. |
| 2 | If dropped events look like a smaller heap | Show when the capture could no longer keep up. | Throttle a known workload and inspect the gap counter alongside the estimate. |
| 3 | Observed and estimated totals are distinguishable | Attribute allocations from two threads. | Tag two known call sites and compare their totals. |
| 4 | Thread attribution is correct | Report dropped events rather than hiding them. | Throttle the collector and inspect gaps or counters. |
| 5 | Dropped events are disclosed | Repeat a capture at two sampling rates. | Compare overhead and error against the fully recorded fixture. |
| 6 | The turn-five check passes | Can I calibrate a sampled capture? | Run a workload with known allocation counts. Recorded sampling settings are visible. |
| 7 | Recorded sampling settings are visible | Now I’d like to change only the sampling interval. | Change only the sampling interval. Sample counts respond to the interval. |
| 7 | If the turn-six result differs | Can we trace what happens when we run a workload with known allocation counts? I expected this result — recorded sampling settings are visible. | Capture the failing case, then repeat it once after the change. Confirm that recorded sampling settings are visible. |
| 8 | Sample counts respond to the interval | Now help me turn on exhaustive capture for the small fixture. | Turn on exhaustive capture for the small fixture. Counts match the ground truth. |
| 9 | Counts match the ground truth | Can we keep the turn-three example working when we turn on exhaustive capture for the small fixture? Give me a repeatable check for both. | On the earlier fixture, repeat the turn-three check. Tag two known call sites and compare their totals. Then use the newer fixture to turn on exhaustive capture for the small fixture and confirm that counts match the ground truth. |
| 10 | Both the earlier workflow and the turn-eight case pass | Show observed sample counts beside the ground-truth exhaustive run. | Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — recorded sampling settings are visible, sample counts respond to the interval, and counts match the ground truth. |

### 39.3 Snapshot comparison

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Two runs have the same peak but very different memory left at the end. Help me see why. | Compare a bounded cache with a deliberately retained list. Check the growing call path across three equal workloads. |
| 2 | If the opening check passes | Group growing allocations by call path. | Inspect a bounded cache alongside the retained list. |
| 2 | If a bounded cache looks like a leak | Compare growth after equal amounts of completed work. | Contrast warmup and steady-state intervals at matching workload counts. |
| 3 | The growing call path can be isolated | Normalize two captures to equal work done. | Compare per-operation growth after different batch sizes. |
| 4 | Workload-normalized comparisons agree | Ignore allocations that existed before my selected interval. | Mark startup and compare baseline-adjusted totals. |
| 5 | Startup allocations are excluded as intended | Save the comparison settings. | Reopen both snapshots and verify the same ranked growth sites. |
| 6 | The turn-five check passes | Let me compare snapshots after object churn. | Replace ten blocks with ten equal-sized blocks. Total size stays level. |
| 7 | Total size stays level | What happens if we compare by allocation identity? | Compare by allocation identity. Old and new blocks are distinguishable. |
| 7 | If the turn-six result differs | Can we trace what happens when we replace ten blocks with ten equal-sized blocks? I expected this result — total size stays level. | Keep the original input and rerun the smallest failing step after the repair. Confirm that total size stays level. |
| 8 | Old and new blocks are distinguishable | Can we restrict the comparison to surviving identities? | Restrict the comparison to surviving identities. Replaced blocks drop out. |
| 9 | Replaced blocks drop out | Let’s keep a regression for the turn-four change alongside this case. It should catch a change where we restrict the comparison to surviving identities and lose the expected result. | On the earlier fixture, repeat the turn-four check. Mark startup and compare baseline-adjusted totals. Then use the newer fixture to restrict the comparison to surviving identities and confirm that replaced blocks drop out. |
| 10 | Both the earlier workflow and the turn-eight case pass | Give me a snapshot diff separating churn from net growth. | Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — total size stays level, old and new blocks are distinguishable, and replaced blocks drop out. |

### 39.4 Flame graph navigation

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help me move from a broad memory hotspot to the specific call responsible. | Generate two paths sharing a caller and inspect their combined width. Compare the root and child widths with their known inclusive allocation totals. |
| 2 | If the opening check passes | Expand recursion without double-counting live bytes. | Compare a recursive fixture with its known allocations. |
| 2 | If a caller appears larger than the whole capture | Show how inclusive bytes treat shared or recursive paths. | Compare the root total with a tiny hand-counted allocation tree. |
| 3 | Recursive paths keep their correct totals | Switch between inclusive and self bytes. | Verify child totals on a tiny call tree. |
| 4 | Inclusive and self views make sense | Hide runtime frames while retaining attribution. | Compare aggregate totals before and after filtering. |
| 5 | Filtering frames preserves the aggregate | Bookmark one hot path across snapshots. | Reopen the bookmark and inspect how its retained bytes changed. |
| 6 | The turn-five check passes | Can identical frame names appear in different stacks? | Allocate at two call paths with the same leaf name. Both parent paths appear. |
| 7 | Both parent paths appear | Help me focus one parent. | Focus one parent. Unrelated samples disappear. |
| 7 | If the turn-six result differs | Can we trace what happens when we allocate at two call paths with the same leaf name? I expected this result — both parent paths appear. | Record the discrepancy and retry the same steps after the fix. Confirm that both parent paths appear. |
| 8 | Unrelated samples disappear | Next I want to reset the focus. | Reset the focus. The original combined total returns. |
| 9 | The original combined total returns | Can we compare the turn-five example with what happens when we reset the focus? I want to be able to repeat both on the next build. | On the earlier fixture, repeat the turn-five check. Reopen the bookmark and inspect how its retained bytes changed. Then use the newer fixture to reset the focus and confirm that the original combined total returns. |
| 10 | Both the earlier workflow and the turn-eight case pass | Show both full call paths leading to the same leaf name. | Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — both parent paths appear, unrelated samples disappear, and the original combined total returns. |

### 39.5 Object retention

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | I need to know what is keeping this object reachable. | Load a fixture graph with two owners and a cycle. Remove each owner in turn and verify the retention path and deduplicated retained-size totals. |
| 2 | If the opening check passes | Show both owners of a shared object. | Verify freeing one leaves the other path visible. |
| 2 | If two owners double the apparent retained size | Count the shared object once when evaluating their union. | Remove each owner separately and inspect the reachable object set. |
| 3 | Both owners are visible | Explain what makes a cycle reachable. | Remove the external root and recompute the reachable set. |
| 4 | Removing the root changes reachability correctly | Keep shared subgraphs out of double-counted retained totals. | Compare the union of known object sizes with the report. |
| 5 | Shared objects are counted once in the union | Save a minimal retention example for a teammate. | Open the graph separately and reproduce the root-to-object path. |
| 6 | The turn-five check passes | Can I explain two roots retaining one object? | Hold one object from two roots. Both paths are discoverable. |
| 7 | Both paths are discoverable | Can we remove one root? | Remove one root. The object remains retained. |
| 7 | If the turn-six result differs | Can we trace what happens when we hold one object from two roots? I expected this result — both paths are discoverable. | Repeat the turn-six test from its starting state. Confirm that both paths are discoverable. |
| 8 | The object remains retained | I’d also like to release the second root. | Release the second root. The object disappears from the next appropriate live snapshot. |
| 9 | The object disappears from the next appropriate live snapshot | Can we keep a regression case for what happens when we release the second root? I’d like it exercised alongside the opening example. | On the earlier fixture, repeat the turn-one check. Load a fixture graph with two owners and a cycle. Remove each owner in turn and verify the retention path and deduplicated retained-size totals. Then use the newer fixture to release the second root and confirm that the object disappears from the next appropriate live snapshot. |
| 10 | Both the earlier workflow and the turn-eight case pass | Give me the two root paths and the snapshot after both releases. | Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — both paths are discoverable, the object remains retained, and the object disappears from the next appropriate live snapshot. |

### 39.6 Lifetime cohorts

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help me distinguish expensive churn from objects that live too long. | Group a fixture into short and long lifetimes. Known objects land in their expected groups. |
| 2 | Known objects land in their expected groups | Change cohort boundaries. | Rebucket the fixture. The total allocated bytes stays fixed. |
| 2 | If reused addresses collapse separate allocations | Show allocation generation IDs. | Allocate and free two lifetimes at one address. |
| 3 | The total allocated bytes stays fixed | Compare lifetimes by call site. | Inspect two allocators. Their survival curves differ. |
| 4 | Their survival curves differ | Mark incomplete lifetimes at capture end. | Leave one object live. Its lifetime is shown as censored. |
| 5 | Its lifetime is shown as censored | Export the cohort data. | Recompute one bucket from the recorded events. |
| 6 | The turn-five check passes | Can lifetime buckets handle a boundary exactly? | Generate objects just below and above a cutoff. They land in the documented buckets. |
| 7 | They land in the documented buckets | Now I’d like to generate one exactly at cutoff. | Generate one exactly at cutoff. It belongs to one bucket. |
| 7 | If the turn-six result differs | Can we trace what happens when we generate objects just below and above a cutoff? I expected this result — they land in the documented buckets. | Capture the failing case, then repeat it once after the change. Confirm that they land in the documented buckets. |
| 8 | It belongs to one bucket | Now help me rebin the capture. | Rebin the capture. Total cohort membership remains constant. |
| 9 | Total cohort membership remains constant | Can we keep the turn-three example working when we rebin the capture? Give me a repeatable check for both. | On the earlier fixture, repeat the turn-three check. Inspect two allocators. Their survival curves differ. Then use the newer fixture to rebin the capture and confirm that total cohort membership remains constant. |
| 10 | Both the earlier workflow and the turn-eight case pass | Make a cohort table that reconciles counts at the exact cutoff. | Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — they land in the documented buckets, it belongs to one bucket, and total cohort membership remains constant. |

### 39.7 Allocator arenas

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help me understand why resident memory stays high after my app frees objects. | Model a fixture with retained allocator pages. Live objects and reserved pages are distinct. |
| 2 | Live objects and reserved pages are distinct | Track fragmentation by size class. | Free alternating blocks. Internal free capacity is visible. |
| 2 | If freed bytes still count as live | Separate free-list capacity from object allocations. | Release a known block and inspect both totals. |
| 3 | Internal free capacity is visible | Compare two arena policies. | Run identical allocations. Peak reservation can be compared. |
| 4 | Peak reservation can be compared | Show which thread owns an arena. | Allocate across workers. Per-arena totals reconcile. |
| 5 | Per-arena totals reconcile | Save an allocator summary. | Cross-check reserved, used and free figures with fixture counters. |
| 6 | The turn-five check passes | Let me separate reserved and live arena bytes. | Reserve an arena and allocate a smaller block. Both byte totals are visible. |
| 7 | Both byte totals are visible | What happens if we free the live block? | Free the live block. Live bytes fall while reserved capacity follows allocator behavior. |
| 7 | If the turn-six result differs | Can we trace what happens when we reserve an arena and allocate a smaller block? I expected this result — both byte totals are visible. | Keep the original input and rerun the smallest failing step after the repair. Confirm that both byte totals are visible. |
| 8 | Live bytes fall while reserved capacity follows allocator behavior | Can we release the arena? | Release the arena. Its reserved bytes clear. |
| 9 | Its reserved bytes clear | Let’s keep a regression for the turn-four change alongside this case. It should catch a change where we release the arena and lose the expected result. | On the earlier fixture, repeat the turn-four check. Allocate across workers. Per-arena totals reconcile. Then use the newer fixture to release the arena and confirm that its reserved bytes clear. |
| 10 | Both the earlier workflow and the turn-eight case pass | Give me a timeline separating live, reserved and released arena bytes. | Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — both byte totals are visible, live bytes fall while reserved capacity follows allocator behavior, and its reserved bytes clear. |

### 39.8 Native symbol resolution

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | I want useful allocation stacks from a stripped application I built. | Load a fixture with separate debug symbols. Known call sites resolve to their source functions. |
| 2 | Known call sites resolve to their source functions | Represent inline frames. | Inspect a known inlined function. Logical call order is visible. |
| 2 | If same-named builds resolve incorrectly | Match symbol files by build identity. | Swap symbol packs between two builds. |
| 3 | Logical call order is visible | Leave unknown addresses searchable. | Omit one module’s symbols. Known frames still resolve. |
| 4 | Known frames still resolve | Re-symbolize an existing capture. | Add the correct symbols. Allocation events remain unchanged. |
| 5 | Allocation events remain unchanged | Package an offline symbol manifest. | Compare frame names and build IDs in a fresh profile. |
| 6 | The turn-five check passes | Can two modules export the same function name? | Capture two labeled test modules. Stacks identify each module. |
| 7 | Stacks identify each module | Help me symbolize with only one matching symbol file. | Symbolize with only one matching symbol file. Only that module gains verified names. |
| 7 | If the turn-six result differs | Can we trace what happens when we capture two labeled test modules? I expected this result — stacks identify each module. | Record the discrepancy and retry the same steps after the fix. Confirm that stacks identify each module. |
| 8 | Only that module gains verified names | Next I want to attach the other correct symbols. | Attach the other correct symbols. Both resolve to their respective modules. |
| 9 | Both resolve to their respective modules | Can we compare the turn-five example with what happens when we attach the other correct symbols? I want to be able to repeat both on the next build. | On the earlier fixture, repeat the turn-five check. Compare frame names and build IDs in a fresh profile. Then use the newer fixture to attach the other correct symbols and confirm that both resolve to their respective modules. |
| 10 | Both the earlier workflow and the turn-eight case pass | Show both modules’ symbol identities beside their resolved frames. | Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — stacks identify each module, only that module gains verified names, and both resolve to their respective modules. |

### 39.9 Memory budgets

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help me set useful limits for different phases of my application. | Mark startup and steady state. Each phase has an independent peak. |
| 2 | Each phase has an independent peak | Set a budget per subsystem. | Allocate in two subsystems. Only the exceeding one is flagged. |
| 2 | If a startup spike fails a steady-state rule | Show the exact measurement interval. | Move the boundary across a known allocation. |
| 3 | Only the exceeding one is flagged | Add a tolerance for ordinary fluctuations. | Compare below and above threshold fixtures. Warnings follow the rule. |
| 4 | Warnings follow the rule | Track a budget across releases. | Normalize by equal workload. The comparison identifies changed phases. |
| 5 | The comparison identifies changed phases | Export the budget result. | Recompute peak and pass/fail from the recorded intervals. |
| 6 | The turn-five check passes | Can a temporary spike trigger the right budget? | Exceed a peak threshold briefly. The spike is recorded. |
| 7 | The spike is recorded | Can we set a sustained threshold longer than the spike? | Set a sustained threshold longer than the spike. It stays untriggered. |
| 7 | If the turn-six result differs | Can we trace what happens when we exceed a peak threshold briefly? I expected this result — the spike is recorded. | Repeat the turn-six test from its starting state. Confirm that the spike is recorded. |
| 8 | It stays untriggered | I’d also like to prolong the spike. | Prolong the spike. The sustained threshold now fires. |
| 9 | The sustained threshold now fires | Can we keep a regression case for what happens when we prolong the spike? I’d like it exercised alongside the opening example. | On the earlier fixture, repeat the turn-one check. Mark startup and steady state. Each phase has an independent peak. Then use the newer fixture to prolong the spike and confirm that the sustained threshold now fires. |
| 10 | Both the earlier workflow and the turn-eight case pass | Prepare a budget comparison for the short and sustained spikes. | Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — the spike is recorded, it stays untriggered, and the sustained threshold now fires. |

### 39.10 Remote capture handoff

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | I want to collect a bounded profile on my own test machine and inspect it elsewhere. | Capture a fixed workload into a bundle. The viewer reproduces its peak and event count. |
| 2 | The viewer reproduces its peak and event count | Set an event or size limit. | Exceed the limit. Collection stops with a clear boundary. |
| 2 | If a partial bundle appears complete | Mark finished chunks and completeness. | Stop a disposable capture before the final chunk. |
| 3 | Collection stops with a clear boundary | Tag the workload and build. | Open two captures. They can be identified independently. |
| 4 | They can be identified independently | Omit local source path prefixes. | Inspect the shared bundle. Stack identities remain usable. |
| 5 | Stack identities remain usable | Resume interrupted delivery. | Compare the received bundle checksum and capture summary. |
| 6 | The turn-five check passes | Can a partial remote capture be reviewed? | Truncate a copy after a complete capture block. Complete data remains identifiable. |
| 7 | Complete data remains identifiable | Now I’d like to attach its matching symbol bundle. | Attach its matching symbol bundle. Retained frames resolve correctly. |
| 7 | If the turn-six result differs | Can we trace what happens when we truncate a copy after a complete capture block? I expected this result — complete data remains identifiable. | Capture the failing case, then repeat it once after the change. Confirm that complete data remains identifiable. |
| 8 | Retained frames resolve correctly | Now help me retry delivery of the complete capture. | Retry delivery of the complete capture. The final report covers the full interval. |
| 9 | The final report covers the full interval | Can we keep the turn-three example working when we retry delivery of the complete capture? Give me a repeatable check for both. | On the earlier fixture, repeat the turn-three check. Open two captures. They can be identified independently. Then use the newer fixture to retry delivery of the complete capture and confirm that the final report covers the full interval. |
| 10 | Both the earlier workflow and the turn-eight case pass | Give me a capture handoff naming the complete blocks and matching symbols. | Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — complete data remains identifiable, retained frames resolve correctly, and the final report covers the full interval. |

## 40. Package dependency resolver

A language ecosystem maintainer resolves package versions, explains conflicts, and reproduces builds from lockfiles.

**Engineering depth.** Transitive constraints, feature choices, platform conditions, and minimal-change upgrades make solving and explanations hard.

**Milestones** — [Version selection](#401-version-selection) · [Platform-specific dependencies](#402-platform-specific-dependencies) · [Conflict explanation](#403-conflict-explanation) · [Workspace resolution](#404-workspace-resolution) · [Reproducible updates](#405-reproducible-updates) · [Registry metadata indexing](#406-registry-metadata-indexing) · [Feature unification](#407-feature-unification) · [Virtual capabilities](#408-virtual-capabilities) · [Dependency policy audit](#409-dependency-policy-audit) · [Large-graph performance](#4010-large-graph-performance)

### 40.1 Version selection

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Pick a coherent set of packages from this small offline registry. | Build a graph where picking the newest direct dependency first fails. Verify the solver finds the valid older combination. |
| 2 | If the opening check passes | Show why this version was selected. | Trace a transitive bound back to a root dependency. |
| 2 | If the solver gives up after choosing the newest version | Revisit that choice when the second root rules it out. | Compare the result with the known compatible older assignment. |
| 3 | The chosen version has a traceable constraint | Handle a compatible version discovered after backtracking. | Add a newest version that blocks another root and compare the chosen solution. |
| 4 | Backtracking finds the compatible combination | Respect prerelease policy explicitly. | Add a prerelease fixture and inspect default and opt-in choices. |
| 5 | Prerelease policy is visible | Resolve again with shuffled registry order. | Compare the selected package/version set. |
| 6 | The turn-five check passes | Can a locked direct package constrain a transitive choice? | Pin one direct dependency. The chosen graph satisfies that pin. |
| 7 | The chosen graph satisfies that pin | Now I’d like to narrow a transitive range. | Narrow a transitive range. Incompatible versions are excluded. |
| 7 | If the turn-six result differs | Can we trace what happens when we pin one direct dependency? I expected this result — the chosen graph satisfies that pin. | Capture the failing case, then repeat it once after the change. Confirm that the chosen graph satisfies that pin. |
| 8 | Incompatible versions are excluded | Now help me remove the pin. | Remove the pin. The resolver may select any valid version under its stated policy. |
| 9 | The resolver may select any valid version under its stated policy | Can we keep the turn-three example working when we remove the pin? Give me a repeatable check for both. | On the earlier fixture, repeat the turn-three check. Add a newest version that blocks another root and compare the chosen solution. Then use the newer fixture to remove the pin and confirm that the resolver may select any valid version under its stated policy. |
| 10 | Both the earlier workflow and the turn-eight case pass | Give me a graph showing exactly where the direct pin constrains the solve. | Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — the chosen graph satisfies that pin, incompatible versions are excluded, and the resolver may select any valid version under its stated policy. |

### 40.2 Platform-specific dependencies

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | I need a package set that makes sense on each platform I ship. | Add one conditional dependency for each of two synthetic targets. Resolve for both targets and check each includes only its own conditional dependency. |
| 2 | If the opening check passes | Explain why a platform dependency disappeared. | Inspect the evaluated target predicate. |
| 2 | If host packages leak into the target solution | Show which platform predicate selected each dependency. | Resolve the same declared target on two simulated host platforms. |
| 3 | Platform predicates explain missing packages | Keep common dependencies shared across targets. | Compare common versions and platform-only entries. |
| 4 | Shared dependencies remain coherent | Catch impossible target requirements early. | Request incompatible architecture constraints and inspect their sources. |
| 5 | An impossible target has a traceable cause | Save and reproduce a target-specific result. | Resolve offline on a different host using the declared target. |
| 6 | The turn-five check passes | Can two targets select different optional dependencies? | Solve the same manifest for two platform fixtures. Target-specific edges appear only where allowed. |
| 7 | Target-specific edges appear only where allowed | What happens if we disable the optional dependency? | Disable the optional dependency. Its conditional edge disappears. |
| 7 | If the turn-six result differs | Can we trace what happens when we solve the same manifest for two platform fixtures? I expected this result — target-specific edges appear only where allowed. | Keep the original input and rerun the smallest failing step after the repair. Confirm that target-specific edges appear only where allowed. |
| 8 | Its conditional edge disappears | Can we restore it on the original target? | Restore it on the original target. The original resolution returns. |
| 9 | The original resolution returns | Let’s keep a regression for the turn-four change alongside this case. It should catch a change where we restore it on the original target and lose the expected result. | On the earlier fixture, repeat the turn-four check. Request incompatible architecture constraints and inspect their sources. Then use the newer fixture to restore it on the original target and confirm that the original resolution returns. |
| 10 | Both the earlier workflow and the turn-eight case pass | Show me the conditional edges for the two target platforms. | Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — target-specific edges appear only where allowed, its conditional edge disappears, and the original resolution returns. |

### 40.3 Conflict explanation

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Tell me why these two optional features can’t be installed together. | Enable features with incompatible transitive bounds. Trace the conflict to both root requests, then disable one and confirm resolution. |
| 2 | If the opening check passes | Show the smallest useful chain behind this conflict. | Compare the explanation with the two incompatible root paths. |
| 2 | If the explanation names only the final package | Trace both incompatible ranges to the original feature requests. | Disable each root feature separately and inspect the resulting solution. |
| 3 | The conflicting root paths are clear | Keep independent optional features available. | Disable only the conflicting feature and rerun. |
| 4 | Unrelated features remain available | Explain a conflict introduced through a shared transitive package. | Pin two incompatible ranges and inspect the named paths. |
| 5 | Shared transitive conflicts can be explained | Export an explanation another developer can reproduce. | Replay the same manifest and offline registry snapshot. |
| 6 | The turn-five check passes | Can I see the smallest conflicting chain? | Create two branches imposing disjoint ranges. The report names both ranges. |
| 7 | The report names both ranges | Help me widen one range to overlap. | Widen one range to overlap. A solution appears. |
| 7 | If the turn-six result differs | Can we trace what happens when we create two branches imposing disjoint ranges? I expected this result — the report names both ranges. | Record the discrepancy and retry the same steps after the fix. Confirm that the report names both ranges. |
| 8 | A solution appears | Next I want to add an unrelated dependency. | Add an unrelated dependency. It stays out of the original conflict explanation. |
| 9 | It stays out of the original conflict explanation | Can we compare the turn-five example with what happens when we add an unrelated dependency? I want to be able to repeat both on the next build. | On the earlier fixture, repeat the turn-five check. Replay the same manifest and offline registry snapshot. Then use the newer fixture to add an unrelated dependency and confirm that it stays out of the original conflict explanation. |
| 10 | Both the earlier workflow and the turn-eight case pass | Give me the two incompatible chains and the first overlapping range. | Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — the report names both ranges, a solution appears, and it stays out of the original conflict explanation. |

### 40.4 Workspace resolution

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Several local packages share dependencies. Help me upgrade them together. | Make two workspace members depend on compatible ranges of one library. Inspect the chosen common version against both members’ ranges. |
| 2 | If the opening check passes | Prefer a local workspace member when declared. | Compare its source identity with a registry package of the same name. |
| 2 | If local and registry packages are confused | Keep source identity visible even when names and versions match. | Resolve once with each source and inspect selected content. |
| 3 | Workspace and registry sources are distinct | Handle a path dependency that moved. | Relocate the workspace under a new root and rerun. |
| 4 | Relative paths survive relocation | Scope an update to one member deliberately. | Compare shared and private dependencies in the resulting plan. |
| 5 | A scoped update shows its effect on other members | Detect a dependency cycle between members. | Add a loop and inspect the participating member names. |
| 6 | The turn-five check passes | Can workspace siblings have distinct constraints? | Declare two local consumers of one package. Both requirements appear. |
| 7 | Both requirements appear | Can we tighten only one manifest? | Tighten only one manifest. Its new constraint is traceable. |
| 7 | If the turn-six result differs | Can we trace what happens when we declare two local consumers of one package? I expected this result — both requirements appear. | Repeat the turn-six test from its starting state. Confirm that both requirements appear. |
| 8 | Its new constraint is traceable | I’d also like to remove the consuming workspace member. | Remove the consuming workspace member. Its constraint leaves the solve. |
| 9 | Its constraint leaves the solve | Can we keep a regression case for what happens when we remove the consuming workspace member? I’d like it exercised alongside the opening example. | On the earlier fixture, repeat the turn-one check. Make two workspace members depend on compatible ranges of one library. Inspect the chosen common version against both members’ ranges. Then use the newer fixture to remove the consuming workspace member and confirm that its constraint leaves the solve. |
| 10 | Both the earlier workflow and the turn-eight case pass | Show which workspace member contributes each requirement. | Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — both requirements appear, its new constraint is traceable, and its constraint leaves the solve. |

### 40.5 Reproducible updates

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | I want to upgrade one dependency without rewriting my entire lockfile. | Add unrelated newer releases and request a targeted update. Check pinned unaffected packages and reproducible resolution from the saved lockfile. |
| 2 | If the opening check passes | Keep unaffected versions locked during a targeted upgrade. | Compare package IDs before and after one update. |
| 2 | If a targeted update changes unrelated packages | Show the constraint that forced each additional change. | Compare the lockfile diff with the updated root’s dependency closure. |
| 3 | Unrelated lock entries stay stable | Tell me why an extra transitive upgrade was necessary. | Inspect the incompatible old constraint and newly chosen range. |
| 4 | Forced transitive updates are explainable | Verify a registry package whose bytes changed under the same version. | Alter a test artifact and inspect the checksum failure. |
| 5 | An artifact checksum mismatch is detected | Rebuild the locked solution on a clean machine offline. | Compare the full version, source and content-hash list. |
| 6 | The turn-five check passes | Can I preview a single-package update? | Select one package with a newer compatible release. The proposed lock diff names it. |
| 7 | The proposed lock diff names it | Now I’d like to require a transitive change. | Require a transitive change. The reason for each additional change is visible. |
| 7 | If the turn-six result differs | Can we trace what happens when we select one package with a newer compatible release? I expected this result — the proposed lock diff names it. | Capture the failing case, then repeat it once after the change. Confirm that the proposed lock diff names it. |
| 8 | The reason for each additional change is visible | Now help me cancel the update. | Cancel the update. The original lockfile bytes remain. |
| 9 | The original lockfile bytes remain | Can we keep the turn-three example working when we cancel the update? Give me a repeatable check for both. | On the earlier fixture, repeat the turn-three check. Inspect the incompatible old constraint and newly chosen range. Then use the newer fixture to cancel the update and confirm that the original lockfile bytes remain. |
| 10 | Both the earlier workflow and the turn-eight case pass | Give me an update preview accounting for every transitive lock change. | Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — the proposed lock diff names it, the reason for each additional change is visible, and the original lockfile bytes remain. |

### 40.6 Registry metadata indexing

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help me browse a large offline package catalog before solving anything. | Import two releases with distinct metadata. Both are queryable by exact identity. |
| 2 | Both are queryable by exact identity | Handle withdrawn releases. | Mark one yanked. Its selection policy is visible. |
| 2 | If one release shadows another | Show version and source keys. | Load identical names from two test registries. |
| 3 | Its selection policy is visible | Refresh only changed records. | Add one release. Unchanged records retain identity. |
| 4 | Unchanged records retain identity | Detect bad metadata early. | Remove a required field. The affected release has a useful diagnostic. |
| 5 | The affected release has a useful diagnostic | Rebuild from snapshots. | Compare package counts and hashes with the incremental index. |
| 6 | The turn-five check passes | Can an index handle a withdrawn release? | Index three local fixture versions. All three metadata records exist. |
| 7 | All three metadata records exist | What happens if we mark the middle release withdrawn? | Mark the middle release withdrawn. Fresh resolution follows the withdrawal rule. |
| 7 | If the turn-six result differs | Can we trace what happens when we index three local fixture versions? I expected this result — all three metadata records exist. | Keep the original input and rerun the smallest failing step after the repair. Confirm that all three metadata records exist. |
| 8 | Fresh resolution follows the withdrawal rule | Can we refresh unchanged metadata? | Refresh unchanged metadata. Package and version counts stay stable. |
| 9 | Package and version counts stay stable | Let’s keep a regression for the turn-four change alongside this case. It should catch a change where we refresh unchanged metadata and lose the expected result. | On the earlier fixture, repeat the turn-four check. Remove a required field. The affected release has a useful diagnostic. Then use the newer fixture to refresh unchanged metadata and confirm that package and version counts stay stable. |
| 10 | Both the earlier workflow and the turn-eight case pass | Show the withdrawal status alongside each indexed fixture version. | Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — all three metadata records exist, fresh resolution follows the withdrawal rule, and package and version counts stay stable. |

### 40.7 Feature unification

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help me see which optional features become active through multiple dependency paths. | Two parents request different features. The resulting feature set follows the declared policy. |
| 2 | The resulting feature set follows the declared policy | Distinguish defaults from explicit requests. | Disable defaults on one edge. The activation explanation is clear. |
| 2 | If a feature disappears on the second path | Trace each feature request to its parent. | Reverse manifest order and compare the union. |
| 3 | The activation explanation is clear | Expand feature aliases. | Inspect transitive activation. Each source is traceable. |
| 4 | Each source is traceable | Reject mutually exclusive features. | Enable the conflicting pair. Both originating paths are shown. |
| 5 | Both originating paths are shown | Export the resolved feature graph. | Replay offline and compare activated sets. |
| 6 | The turn-five check passes | Can one optional feature activate another? | Enable a feature with a transitive implication. Both features appear active. |
| 7 | Both features appear active | Help me remove the top-level requester. | Remove the top-level requester. Unused implications clear. |
| 7 | If the turn-six result differs | Can we trace what happens when we enable a feature with a transitive implication? I expected this result — both features appear active. | Record the discrepancy and retry the same steps after the fix. Confirm that both features appear active. |
| 8 | Unused implications clear | Next I want to add a second requester. | Add a second requester. Removing only the first preserves still-requested features. |
| 9 | Removing only the first preserves still-requested features | Can we compare the turn-five example with what happens when we add a second requester? I want to be able to repeat both on the next build. | On the earlier fixture, repeat the turn-five check. Replay offline and compare activated sets. Then use the newer fixture to add a second requester and confirm that removing only the first preserves still-requested features. |
| 10 | Both the earlier workflow and the turn-eight case pass | Give me a feature tree with every remaining requester named. | Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — both features appear active, unused implications clear, and removing only the first preserves still-requested features. |

### 40.8 Virtual capabilities

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | I want dependencies to request a capability supplied by interchangeable packages. | Declare two providers. The solver selects one compatible provider for a consumer. |
| 2 | The solver selects one compatible provider for a consumer | Prefer a selected provider explicitly. | Pin the preference. The explanation links to the root request. |
| 2 | If both providers appear where only one fits | Show the exclusivity rule. | Compare a single-provider fixture and its two-provider variant. |
| 3 | The explanation links to the root request | Add a provider version constraint. | Tighten the bound. Incompatible candidates drop out. |
| 4 | Incompatible candidates drop out | Resolve an unavailable preferred provider. | Remove its release. Fallback or failure is explicit. |
| 5 | Fallback or failure is explicit | Lock the chosen provider. | Rebuild and compare the actual package and capability mapping. |
| 6 | The turn-five check passes | Can two packages provide one capability? | Register two local fixture providers. Both candidates are identified. |
| 7 | Both candidates are identified | Can we prefer one compatible provider? | Prefer one compatible provider. The selected graph names it. |
| 7 | If the turn-six result differs | Can we trace what happens when we register two local fixture providers? I expected this result — both candidates are identified. | Repeat the turn-six test from its starting state. Confirm that both candidates are identified. |
| 8 | The selected graph names it | I’d also like to invalidate that provider’s version. | Invalidate that provider’s version. A valid alternative or clear conflict appears. |
| 9 | A valid alternative or clear conflict appears | Can we keep a regression case for what happens when we invalidate that provider’s version? I’d like it exercised alongside the opening example. | On the earlier fixture, repeat the turn-one check. Declare two providers. The solver selects one compatible provider for a consumer. Then use the newer fixture to invalidate that provider’s version and confirm that a valid alternative or clear conflict appears. |
| 10 | Both the earlier workflow and the turn-eight case pass | Prepare a provider-choice report after the preferred version becomes invalid. | Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — both candidates are identified, the selected graph names it, and a valid alternative or clear conflict appears. |

### 40.9 Dependency policy audit

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help me review a proposed dependency update against our project policies. | Apply a local allowlist to a fixture graph. Disallowed sources are identified by path. |
| 2 | Disallowed sources are identified by path | Audit a transitive license declaration. | Inspect the dependency chain. The triggering package is identifiable. |
| 2 | If an allowed exception covers too much | Show the exact policy match. | Compare two versions with only one approved exception. |
| 3 | The triggering package is identifiable | Distinguish missing from prohibited metadata. | Compare two fixtures. Their findings differ. |
| 4 | Their findings differ | Preview policy fixes. | Change one root constraint. Resolved findings update consistently. |
| 5 | Resolved findings update consistently | Export a policy report. | Match every finding to the lockfile identity and policy version. |
| 6 | The turn-five check passes | Can a policy exception cover just one dependency? | Exempt one pinned package from a local policy. The exception appears on that package. |
| 7 | The exception appears on that package | Now I’d like to add a same-named package from a different source. | Add a same-named package from a different source. The exception stays scoped. |
| 7 | If the turn-six result differs | Can we trace what happens when we exempt one pinned package from a local policy? I expected this result — the exception appears on that package. | Capture the failing case, then repeat it once after the change. Confirm that the exception appears on that package. |
| 8 | The exception stays scoped | Now help me expire the exemption in the fixture. | Expire the exemption in the fixture. The finding reappears. |
| 9 | The finding reappears | Can we keep the turn-three example working when we expire the exemption in the fixture? Give me a repeatable check for both. | On the earlier fixture, repeat the turn-three check. Compare two fixtures. Their findings differ. Then use the newer fixture to expire the exemption in the fixture and confirm that the finding reappears. |
| 10 | Both the earlier workflow and the turn-eight case pass | Show both source identities beside their policy-exception decisions. | Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — the exception appears on that package, the exception stays scoped, and the finding reappears. |

### 40.10 Large-graph performance

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | I want to know why some dependency graphs take much longer to resolve. | Solve a layered graph with a known solution. Time and decision counts are recorded together. |
| 2 | Time and decision counts are recorded together | Reuse learned conflicts within a solve. | Reorder independent roots. The solution remains valid. |
| 2 | If a small graph causes excessive retries | Identify the first repeatedly explored choice. | Compare a failing branch with and without the relevant constraint. |
| 3 | The solution remains valid | Bound work on an unsatisfiable case. | Set a work budget. Exhaustion is distinguishable from proven failure. |
| 4 | Exhaustion is distinguishable from proven failure | Compare solver revisions fairly. | Run a fixed seed corpus. Results include validity and search cost. |
| 5 | Results include validity and search cost | Preserve the slow example. | Reduce it while keeping the decisive conflict and verify it in a clean run. |
| 6 | The turn-five check passes | Can a diamond-heavy graph stay predictable? | Solve a fixture with many shared leaves. Selected leaves have stable identities. |
| 7 | Selected leaves have stable identities | What happens if we shuffle manifest declaration order? | Shuffle manifest declaration order. The solution follows the same tie rules. |
| 7 | If the turn-six result differs | Can we trace what happens when we solve a fixture with many shared leaves? I expected this result — selected leaves have stable identities. | Keep the original input and rerun the smallest failing step after the repair. Confirm that selected leaves have stable identities. |
| 8 | The solution follows the same tie rules | Can we double the diamonds with fixed versions? | Double the diamonds with fixed versions. Counts and timings expose the scaling change. |
| 9 | Counts and timings expose the scaling change | Let’s keep a regression for the turn-four change alongside this case. It should catch a change where we double the diamonds with fixed versions and lose the expected result. | On the earlier fixture, repeat the turn-four check. Run a fixed seed corpus. Results include validity and search cost. Then use the newer fixture to double the diamonds with fixed versions and confirm that counts and timings expose the scaling change. |
| 10 | Both the earlier workflow and the turn-eight case pass | Give me reproducible counts and timings for the original and doubled diamond graph. | Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — selected leaves have stable identities, the solution follows the same tie rules, and counts and timings expose the scaling change. |
