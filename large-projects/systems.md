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

### 31.2 Generated files

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help me build a project whose input files are themselves produced by other tools. | Generate a header and consume it from two sources on a clean tree. Confirm the generator finishes before either consumer and runs only once. |
| 2 | If the opening check passes | Order consumers behind their generator. | Run with parallel workers and inspect start times. |
| 2 | If the first clean build races a generator | Make its consumers wait for the generated file. | Repeat from an empty output tree and inspect ordering and hashes. |
| 3 | The generator completes before its consumers | Make a removed generated output rebuild itself. | Delete only the header and compare final artifacts. |
| 4 | Deleting its product triggers a rebuild | Show me which action claims an output twice. | Add a second producer and inspect the conflict. |
| 5 | Duplicate producers are diagnosed | Move the generated directory. | Rebuild cleanly and inspect recorded dependencies for old paths. |

### 31.3 Precise invalidation

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Editing one generated header sometimes leaves stale output. Help me catch it. | Change an indirectly included header and a build flag separately. Compare outputs with a clean build and inspect the reasons for each rebuild. |
| 2 | If the opening check passes | Distinguish command-line changes from input edits. | Change a flag and inspect the rebuild explanation. |
| 2 | If an indirectly included header stays stale | Trace how that header entered the action’s dependencies. | Edit it alone and compare incremental output with a clean build. |
| 3 | Edited flags change the expected keys | Track an include discovered only during compilation. | Edit an indirect header and compare with a clean build. |
| 4 | Indirect headers invalidate their consumers | Ignore an output timestamp touch when the bytes agree under content tracking. | Compare command counts before and after touching it. |
| 5 | Content tracking distinguishes a touch from an edit | Diagnose an unnecessary rebuild. | Repeat the same build environment and inspect the first differing key component. |

### 31.4 Parallel scheduling

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | I want the build to finish quickly and still tell me where it failed. | Run two independent slow tasks feeding one final consumer. Measure overlap between producers and confirm the consumer starts after both finish. |
| 2 | If the opening check passes | Show what is waiting on the critical path. | Compare displayed dependencies with actual job start and end times. |
| 2 | If a consumer starts after its producer failed | Follow the failure down the dependency chain. | Fail one producer and compare blocked versus independent actions. |
| 3 | The critical path is explainable | Keep worker limits predictable. | Run with one and four slots and inspect peak concurrency. |
| 4 | Worker concurrency obeys the limit | Stop downstream work after one producer fails. | Introduce a controlled compile error and inspect which tasks still finish. |
| 5 | Dependent tasks stop on failure | Retry after correcting that source. | Compare executed jobs and final bytes against a clean build. |

### 31.5 Parallel cached builds

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | I want repeated builds to stay reliable across workers and cancellations. | Interrupt a job while writing output, then rebuild concurrently. Verify the partial artifact misses the cache and the final result matches a clean build. |
| 2 | If the opening check passes | Share one cached result between two clean workspaces. | Compare retrieved outputs and normalized keys. |
| 2 | If an interrupted result looks like a cache hit | Publish only completed, verified outputs. | Cancel during a staged write and compare retry output with a clean build. |
| 3 | Both workspaces retrieve the right artifact | Reject an incomplete cache entry. | Truncate a disposable cached object and inspect the recovery. |
| 4 | Damaged cache entries are rejected | Avoid publishing partial output after cancellation. | Interrupt a producer while it writes and rerun. |
| 5 | A cancelled producer leaves no valid cache hit | Compare a parallel cached build to a serial clean build. | Check artifact hashes and a small executable’s observed result. |

### 31.6 File watching

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help me stay in a fast edit-build loop. | Save a source file twice quickly. The final artifact reflects the latest bytes. |
| 2 | The final artifact reflects the latest bytes | Coalesce a burst of changes. | Edit three inputs together. The consumer sees a consistent final set. |
| 2 | If a save is missed | Compare filesystem events with content snapshots. | Test direct write and editor-style atomic replacement. |
| 3 | The consumer sees a consistent final set | Queue changes during compilation. | Save while a slow job runs. A follow-up build includes that revision. |
| 4 | A follow-up build includes that revision | Ignore the build’s own outputs. | Watch a generated directory. The build reaches idle. |
| 5 | The build reaches idle | Recover after a watcher overflow. | Rescan and compare artifacts with a clean build. |

### 31.7 Toolchain profiles

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help me build the same source with two different local toolchains. | Select two labeled compiler profiles. Each output records its chosen compiler. |
| 2 | Each output records its chosen compiler | Separate host and target tools. | Build a generator and a target artifact. Each uses its designated profile. |
| 2 | If profiles share stale outputs | Show the toolchain fields in the action key. | Switch only the compiler executable and compare keys. |
| 3 | Each uses its designated profile | Capture relevant environment changes. | Change a declared SDK path. Only dependent actions invalidate. |
| 4 | Only dependent actions invalidate | Relocate the project. | Rebuild under a new root. Path-sensitive differences are reported. |
| 5 | Path-sensitive differences are reported | Export a reproducible profile. | Compare flags, executable identities and output metadata. |

### 31.8 Build graph queries

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | I want to know what I can change without rebuilding the world. | Query reverse dependencies of one header. Both known downstream branches are listed. |
| 2 | Both known downstream branches are listed | Explain why a target is present. | Query a selected product. A path to the root is visible. |
| 2 | If transitive consumers are absent | Show every hop from input to final target. | Compare direct and transitive results on a diamond. |
| 3 | A path to the root is visible | Filter to test binaries only. | Inspect the result set. Non-test consumers remain excluded. |
| 4 | Non-test consumers remain excluded | Compare graphs across revisions. | Add one include. The new edge and its consequences are visible. |
| 5 | The new edge and its consequences are visible | Export a query snapshot. | Rerun on the same revision and compare stable target identities. |

### 31.9 Test scheduling

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help me run the smallest meaningful set of tests after an edit. | Change a library used by two tests. Both affected tests are scheduled. |
| 2 | Both affected tests are scheduled | Handle sharded tests. | Split a deterministic suite. Each case runs once. |
| 2 | If a failing test is reported as cached success | Trace test identity and result provenance. | Change one assertion and inspect the rerun. |
| 3 | Each case runs once | Distinguish retries from fresh cases. | Seed one transient failure. Attempts and final outcome are separate. |
| 4 | Attempts and final outcome are separate | Prioritize a short failing test. | Inspect execution order. Every affected test still runs. |
| 5 | Every affected test still runs | Save a revision’s test evidence. | Match results to target hashes, shards and exit status. |

### 31.10 Build provenance

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help me explain exactly how this binary was produced. | Trace one artifact. Its source, tool and declared inputs are identifiable. |
| 2 | Its source, tool and declared inputs are identifiable | Record generated inputs recursively. | Follow a header backward. Its producing action is visible. |
| 2 | If two builds claim the same identity but differ | Compare normalized inputs and output hashes. | Change a timestamp-producing step and locate the first divergence. |
| 3 | Its producing action is visible | Compare reproducibility across workspaces. | Build with distinct roots. Path-dependent outputs are identified. |
| 4 | Path-dependent outputs are identified | Keep private local paths out of a shared report. | Inspect the report. Inputs retain stable logical names. |
| 5 | Inputs retain stable logical names | Recreate one recorded build. | Compare action records and final artifact hashes. |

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

### 32.2 Watches and stop conditions

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help me catch the moment a program changes state in an unexpected way. | Watch a variable that changes on two iterations of a short loop. Check the stopped frame, old value and new value at each of the two writes. |
| 2 | If the opening check passes | Stop only when its value becomes negative. | Inspect the triggering write and call stack. |
| 2 | If the watch fires in a different invocation | Keep the watched location tied to its intended frame. | Use two recursive frames with different variable histories. |
| 3 | The watched value stops at the intended write | Ignore writes that repeat the current value. | Count stops for a repeated assignment. |
| 4 | Repeat assignments can be ignored | Scope a watch to one invocation. | Use recursion and inspect the frame that fired. |
| 5 | A watch can be scoped to one invocation | Remove a watch while paused. | Continue and compare remaining stops with a reference run. |

### 32.3 Reverse execution

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | I know this value is wrong now. Take me back to the write that changed it. | Record a small program with a seeded random input. Step backward across the write and forward. Compare variables and instruction position. |
| 2 | If the opening check passes | Go back across a function return. | Check the caller and callee locals against their recorded values. |
| 2 | If reverse-step changes the next input | Replay the recorded read at that instruction. | Step backward and forward across a read and compare its bytes. |
| 3 | Reverse execution restores the caller | Find the most recent write to one array element. | Modify adjacent elements and inspect the selected writer. |
| 4 | A write to the chosen element can be located | Replay an input read without requesting new input. | Compare recorded bytes and program output. |
| 5 | Forward replay reuses recorded input | Return to the original stop after stepping backward. | Compare instruction position, stack and visible memory. |

### 32.4 Branch a debugging experiment

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | I want to test a hypothesis from a paused point without destroying the original recording. | Fork a paused toy program and change one variable in the fork. Replay both paths and compare the first changed variable and the original path’s output. |
| 2 | If the opening check passes | Keep the original path available. | Alternate histories and compare the variable and output. |
| 2 | If changing the fork changes the original history | Isolate the edited checkpoint from its parent. | Compare both variables and outputs after changing just the fork. |
| 3 | Both histories remain accessible | Mark the first divergent instruction. | Inspect both states immediately before and after it. |
| 4 | The first point of divergence is known | Change a second input only in the experimental path. | Verify the original input log remains byte-identical. |
| 5 | A second input change stays in the fork | Save and reopen both histories. | Compare branch ancestry and terminal values. |

### 32.5 Long recording

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help me replay yesterday’s run without keeping every machine state in memory. | Save a long trace with checkpoints. Open it in a fresh process and compare reconstructed states at several positions with the original recording. |
| 2 | If the opening check passes | Jump to a checkpoint near the end. | Compare the state with a sequential replay at that position. |
| 2 | If checkpoint replay diverges | Locate the first instruction whose reconstructed state differs. | Compare a checkpoint replay with forward execution around a recorded input. |
| 3 | A late checkpoint reconstructs the reference state | Handle a runtime version mismatch explicitly. | Open a trace under a deliberately incompatible toy instruction set. |
| 4 | Incompatible traces are identifiable | Recover useful evidence from an incomplete recording. | Truncate a copy at a record boundary and inspect the last reachable stop. |
| 5 | A partial recording has a clear last valid stop | Repeat a trace query after a clean restart. | Compare the writer, stack and state checksum across processes. |

### 32.6 Conditional breakpoints

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help me stop at the interesting iteration in a long-running toy program. | Break when a loop variable equals seven. Execution pauses at that iteration. |
| 2 | Execution pauses at that iteration | Skip the first few hits. | Set a hit count. The stop index matches the setting. |
| 2 | If the stop sees another frame’s variable | Show the scope used in the condition. | Repeat the test inside a same-named nested loop. |
| 3 | The stop index matches the setting | Disable a breakpoint temporarily. | Run past its position. Other breakpoints still fire. |
| 4 | Other breakpoints still fire | Report an invalid expression without resuming. | Enter an unknown variable. Paused program state stays intact. |
| 5 | Paused program state stays intact | Save the breakpoint set. | Reopen and compare conditions, locations and hit settings. |

### 32.7 Source maps

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help me debug generated bytecode using the source I recognize. | Map two instructions to one source line. Stepping shows their shared source span. |
| 2 | Stepping shows their shared source span | Step across an inlined expression. | Inspect logical frames. Its origin is visible. |
| 2 | If stops appear one line late | Display instruction offsets beside source spans. | Check the first and last instruction in a multi-instruction statement. |
| 3 | Its origin is visible | Handle an unmapped instruction. | Enter a generated prologue. Raw position remains inspectable. |
| 4 | Raw position remains inspectable | Detect a revised source file. | Open an old trace. Its source mismatch is visible. |
| 5 | Its source mismatch is visible | Export a portable source bundle. | Reopen elsewhere and compare the same recorded stops. |

### 32.8 Timeline queries

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help me find an event by what happened rather than by its instruction number. | Search for writes to a known variable. Matching event positions are returned in order. |
| 2 | Matching event positions are returned in order | Search only between bookmarks. | Compare results. Outside events are excluded. |
| 2 | If reused locations mix unrelated variables | Include lifetime and frame identity. | Search two invocations sharing local slots. |
| 3 | Outside events are excluded | Let me search for a value written at one particular source line. | Filter writes by value and source line. Results satisfy both. |
| 4 | Results satisfy both | Jump from a hit to the state before it. | Step once. The expected value changes. |
| 5 | The expected value changes | Save a useful query. | Reopen the trace and compare matched event IDs. |

### 32.9 Cooperative task debugging

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help me understand two tasks taking turns in the toy runtime. | Run two labeled yielding tasks. Their scheduled order is visible. |
| 2 | Their scheduled order is visible | Step only the selected task. | Observe intervening scheduler events. The next selected-task stop is identifiable. |
| 2 | If task locals are mixed | Show the active task at each yield. | Pause at the same function in both tasks and compare locals. |
| 3 | The next selected-task stop is identifiable | Inspect a waiting task. | Follow its wait reason. The corresponding wake event is visible. |
| 4 | The corresponding wake event is visible | Reverse across a task switch. | Compare stacks. The earlier active task is restored. |
| 5 | The earlier active task is restored | Replay the same schedule. | Compare task order, outputs and final state. |

### 32.10 Trace minimization

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help me share the shortest useful recording of a wrong result. | Select a failing interval. Its starting state and dependent inputs can be replayed. |
| 2 | Its starting state and dependent inputs can be replayed | Trim an irrelevant prefix. | Replay the range. The same wrong value appears. |
| 2 | If the shortened trace starts incorrectly | Identify state needed before the first kept event. | Compare the first reconstructed instruction with the full trace. |
| 3 | The same wrong value appears | Preserve a required external input. | Remove an unrelated read. Replay still reaches the target. |
| 4 | Replay still reaches the target | Verify a teammate can inspect it. | Open in a clean profile. Symbols and source positions resolve. |
| 5 | Symbols and source positions resolve | Compare original and minimal recordings. | Match the first failing instruction and its prior state. |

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

### 33.2 Signal graphs and modules

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Let me reuse a small filter inside a larger instrument. | Instantiate two copies with independent state and feed an impulse to one. Inspect both output buffers and verify only the excited copy responds. |
| 2 | If the opening check passes | Give each copy its own controls. | Change cutoff in one and compare both outputs. |
| 2 | If one filter hears the other instance’s impulse | Keep module state private to its instance. | Excite one copy and check silence in the other. |
| 3 | Both filter copies have independent state | Explain a feedback loop with no delay. | Form an algebraic cycle and inspect the source locations. |
| 4 | The invalid cycle has a useful explanation | Keep module names clear through nesting. | Inspect a parameter in two identically named child instances. |
| 5 | Nested instance names are distinguishable | Save the graph and render the impulse again. | Compare sample count, channel order and both impulse responses. |

### 33.3 Compiler backend

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Make a larger patch run efficiently while keeping the sound I designed. | Compile the same stateful filter and compare output with the interpreter on impulses, silence, and several block sizes. |
| 2 | If the opening check passes | Show where interpreted and compiled outputs first disagree. | Compare a fixed input stream sample by sample. |
| 2 | If compiled output has an extra sample of delay | Align the evaluator and compiler on the first impulse. | Compare the first differing sample across several block sizes. |
| 3 | The first differing sample can be localized | Keep state across odd block sizes. | Render the same filter in blocks of 1, 63 and 256. |
| 4 | Different block boundaries preserve state | Make optimizations individually comparable. | Toggle one optimization and inspect timing and numerical tolerance. |
| 5 | One optimization can be measured in isolation | Export a standalone offline render. | Reopen its output and compare rate, duration and waveform with the evaluator. |

### 33.4 Control events

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | I want notes and automation to arrive at the sample where I put them. | Schedule a note and gain event inside the same audio block. Compare the intended event offsets with the first changed samples in the rendered block. |
| 2 | If the opening check passes | Define what happens to equal-time events. | Reverse their insertion order and inspect documented ordering. |
| 2 | If automation moves to a block edge | Honor the scheduled offset inside that block. | Place an event halfway through a block and inspect the actual change sample. |
| 3 | Equal-time event ordering is clear | Let me ramp a parameter instead of stepping it. | Observe adjacent samples through the transition. |
| 4 | Ramps behave differently from steps | Keep late events visible when they miss a deadline. | Inject one late event and inspect the reported timing. |
| 5 | Late events remain observable | Repeat the phrase at another block size. | Compare note onsets and automation boundaries in samples. |

### 33.5 Live replacement

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | I want to edit a filter during a sustained note. | Hot-reload a compatible change while recording output. Inspect continuity, then introduce a compile error and verify the previous patch keeps running. |
| 2 | If the opening check passes | Keep the old patch sounding through a compile error. | Introduce an incomplete expression while recording output. |
| 2 | If a failed edit silences the running patch | Keep the last successfully compiled patch active. | Record through a syntax error and the following corrected edit. |
| 3 | An invalid edit leaves audio running | Tell me which state can carry into a replacement. | Rename or resize a delay and inspect the migration result. |
| 4 | State migration is understandable | Make the transition between two valid patches audible on demand. | Compare hard switch and fade on a sustained tone. |
| 5 | The switch between valid patches sounds intentional | Replay a saved edit sequence offline. | Check continuity, sample count and recovery after the failing edit. |

### 33.6 Spectral processing

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Let me describe a frequency-domain effect in my patch language. | Pass a tone through an identity spectral patch. The reconstructed tone retains frequency and level. |
| 2 | The reconstructed tone retains frequency and level | Isolate a frequency band. | Mix two known tones. Only the selected band remains. |
| 2 | If the output pulses at frame boundaries | Show window overlap and normalization. | Compare an impulse near two neighboring block boundaries. |
| 3 | Only the selected band remains | Change transform size. | Inspect latency and resolution. Both changes are reported. |
| 4 | Both changes are reported | Process two channels independently. | Use different channel tones. No unintended crossfeed appears. |
| 5 | No unintended crossfeed appears | Render an identity round-trip. | Measure reconstruction error and delay on a deterministic sweep. |

### 33.7 Polyphonic voice allocation

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Let me play chords through a patch written for one note. | Trigger three distinct notes. Three independent pitch states sound. |
| 2 | Three independent pitch states sound | Repeat a pitch before releasing it. | Inspect voice assignments. Both note lifetimes follow the declared policy. |
| 2 | If releasing one note silences the whole chord | Trace note identity to voice ownership. | Release the middle pitch and inspect the remaining outputs. |
| 3 | Both note lifetimes follow the declared policy | Give this patch a fixed voice budget. | Exceed the limit. The stolen voice is identifiable. |
| 4 | The stolen voice is identifiable | Keep release tails audible. | Release the chord. Each envelope finishes predictably. |
| 5 | Each envelope finishes predictably | Replay a MIDI fixture. | Compare allocations and rendered onset positions. |

### 33.8 Patch diagnostics

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help me understand a patch that suddenly starts producing unusable output. | Feed a known bad parameter. The first invalid numeric node and time are reported. |
| 2 | The first invalid numeric node and time are reported | Watch a signal without changing its sound. | Add a probe. Output samples remain unchanged. |
| 2 | If every downstream node is blamed | Locate the earliest invalid operation. | Compare a clean oscillator with one invalid control expression. |
| 3 | Output samples remain unchanged | Limit visualization overhead. | Reduce the probe rate. Audio continues with bounded work. |
| 4 | Audio continues with bounded work | Trace clipped peaks to their inputs. | Sum two signals. The first clipped sample is attributable. |
| 5 | The first clipped sample is attributable | Export a short diagnostic trace. | Reproduce the numeric fault from its captured controls. |

### 33.9 Native host integration

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help a musician use a compiled patch from a desktop audio host. | Load a minimal patch in a test host. Audio passes with declared channels and rate. |
| 2 | Audio passes with declared channels and rate | Expose named parameters. | Automate one control. Its unit and range match the patch. |
| 2 | If the first block is silent unexpectedly | Inspect initialization and latency reporting. | Compare the host’s first impulse with standalone rendering. |
| 3 | Its unit and range match the patch | Save host session state. | Reopen. The patch and settings are restored. |
| 4 | The patch and settings are restored | Change the device sample rate. | Replay a reference tone. Pitch remains correct. |
| 5 | Pitch remains correct | Test two simultaneous instances. | Compare independent states through a saved session. |

### 33.10 Patch library evolution

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help me distribute patches and revise them without breaking older music. | Package a patch with a module dependency. A clean installation renders its reference tone. |
| 2 | A clean installation renders its reference tone | Introduce a compatible control. | Open an older preset. Existing values survive. |
| 2 | If the wrong module revision loads | Show the resolved module identities. | Install two revisions and inspect the recorded dependency. |
| 3 | Existing values survive | Deprecate a parameter visibly. | Load its older name. Migration is reported. |
| 4 | Migration is reported | Compare two library releases. | Render the same fixture. Intentional sound differences are attributable. |
| 5 | Intentional sound differences are attributable | Restore the older release. | Reload its locked dependency set and compare the output. |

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

### 34.2 Schema evolution

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | I need to change the data model without losing an existing customer’s orders. | Add a nullable column to a populated table and read older rows. Confirm pre-existing row IDs and balances survive and the newly nullable field is empty for those rows. |
| 2 | If the opening check passes | Backfill a default deliberately. | Compare existing and newly inserted rows. |
| 2 | If a failed migration leaves a partial schema | Restore the last committed schema and rows together. | Stop before migration commit and reopen from a clean process. |
| 3 | Backfilled and new rows have the intended values | Reject a constraint that old rows violate. | Add a duplicate then inspect the migration failure. |
| 4 | Invalid new constraints are rejected | Keep a failed migration reversible. | Interrupt a test migration before commit and inspect the schema. |
| 5 | Failed migration leaves the prior schema usable | Open the upgraded database from a fresh process. | Check column types, row counts and foreign-key relationships. |

### 34.3 Indexes and plans

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | The same query has slowed down as the order history grew. Help me understand it. | Build an index, compare plans and returned rows, then update an indexed value and rerun both scan and index paths. |
| 2 | If the opening check passes | Explain why the planner chose a scan. | Compare narrow and broad predicates on known data. |
| 2 | If an indexed lookup disagrees with a scan | Trace the index entry for the updated key. | Change a key, inspect old and new lookups, and compare scan output. |
| 3 | The plan choice is explainable | Keep an index correct after deleting a row. | Compare an indexed lookup and forced scan. |
| 4 | Deleted rows disappear from indexed lookups | Make a composite index useful for a prefix query. | Inspect the plan and compare result rows. |
| 5 | Prefix queries can use the composite index | Rebuild the index without changing query answers. | Run a set of bounded range queries before and after. |

### 34.4 Concurrent readers and writers

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Two parts of my app need to use the same data without seeing half an edit. | Pause a writer between two updates and query from a reader. Read both balances during the pause and verify their total reflects a consistent snapshot. |
| 2 | If the opening check passes | Show what an existing read transaction sees after commit. | Compare reads before commit and in a new transaction. |
| 2 | If a reader sees half a transfer | Keep its read view coherent across both row updates. | Pause a writer between updates and inspect the sum from the reader. |
| 3 | Read views remain coherent | Handle two writers targeting the same row. | Inspect wait, error or retry behavior and the final row. |
| 4 | Competing writers preserve a valid final row | Let a cancelled writer release its resources. | Cancel a waiting operation and check a subsequent writer proceeds. |
| 5 | Cancellation releases the waiting writer | Repeat the transaction ordering deterministically. | Use barriers and compare visible states to the documented isolation model. |

### 34.5 Transactions and recovery

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | I need balances to stay consistent if the app loses power midway through a transfer. | Interrupt a two-row transfer at controlled write boundaries. Reopen and verify either complete transaction state, total balance, and committed rows. |
| 2 | If the opening check passes | Recover a committed transfer even before cleanup. | Stop after a durable commit and inspect both balances. |
| 2 | If recovery produces a mixed transaction | Show which durable boundary recovery used. | Interrupt before and after commit and compare both balances on each restart. |
| 3 | A committed transfer survives a restart | Discard an unfinished transaction on restart. | Stop before commit and compare the prior account totals. |
| 4 | Uncommitted changes are discarded | Let me reopen the recovered database twice without applying the transfer again. | Reopen twice after the same simulated interruption. |
| 5 | Repeated recovery gives the same balances | Check indexed and scanned balances after recovery. | Compare all accounts, the conserved total and committed transaction IDs. |

### 34.6 Aggregation and grouping

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help me summarize a long ledger inside the database. | Group a tiny ledger with duplicate keys. Totals match a handwritten result. |
| 2 | Totals match a handwritten result | Add a filtered aggregate. | Apply a threshold. Only qualifying rows contribute. |
| 2 | If nULL keys disappear | Show how rows form groups. | Compare NULL keys with a literal empty-string key. |
| 3 | Only qualifying rows contribute | Order tied totals deterministically. | Add a secondary key. Repeated runs have the same order. |
| 4 | Repeated runs have the same order | Spill a large grouping to disk. | Lower its memory budget. Results match the in-memory run. |
| 5 | Results match the in-memory run | Compare grouped queries against a reference. | Check counts, sums and empty input cases. |

### 34.7 Page storage and compaction

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help me reclaim space from an aging database. | Delete most records from a large fixture. Live and reclaimable space are reported separately. |
| 2 | Live and reclaimable space are reported separately | Reclaim overflow values. | Delete a large payload. Orphan pages become reusable. |
| 2 | If compaction drops a retained row | Trace live page references. | Compare sorted surviving IDs before and after. |
| 3 | Orphan pages become reusable | Compact while preserving indexes. | Rerun point lookups. Results match scans. |
| 4 | Results match scans | Stop compaction midway. | Reopen a disposable copy. A complete valid version remains. |
| 5 | A complete valid version remains | Measure storage after reuse. | Insert new rows and compare file growth with the initial unused space. |

### 34.8 Savepoints

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Let an app undo one part of a larger transaction. | Roll back an inner edit. Earlier uncommitted changes remain visible to the writer. |
| 2 | Earlier uncommitted changes remain visible to the writer | Release an inner savepoint. | Roll back its parent. The merged inner changes roll back too. |
| 2 | If rolling back also removes the outer edit | Display nested savepoint boundaries. | Trace three labeled writes across two savepoints. |
| 3 | The merged inner changes roll back too | Include index changes. | Undo a key update. Old and new index lookups match the table. |
| 4 | Old and new index lookups match the table | Handle repeated savepoint names. | Use nested same-named marks. The documented target wins. |
| 5 | The documented target wins | Recover after an outer rollback. | Reopen and compare table and index contents. |

### 34.9 Backup and restore

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help me take a usable copy while the application keeps working. | Back up amid two-row transfers. Restored account totals are consistent. |
| 2 | Restored account totals are consistent | Restore into a different directory. | Start without the original files. The backup is self-contained. |
| 2 | If the backup mixes two commits | Show the read snapshot used for copying. | Compare restored row pairs against committed transaction IDs. |
| 3 | The backup is self-contained | Verify integrity before restore. | Damage a copied page. The diagnostic identifies corruption. |
| 4 | The diagnostic identifies corruption | Keep a series of incremental copies. | Restore the last chain. Row counts match the selected commit. |
| 5 | Row counts match the selected commit | Practice a full restore from scratch. | Compare schema, indexes and query answers. |

### 34.10 Query execution diagnostics

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help me find which part of a query consumed its time. | Run a known join. Measured versus estimated row counts appear per stage. |
| 2 | Measured versus estimated row counts appear per stage | Show temporary storage use. | Force a sort spill. Its stage reports written bytes. |
| 2 | If stage totals double-count work | Separate inclusive and self measurements. | Compare a two-stage plan with known input rows. |
| 3 | Its stage reports written bytes | Identify expensive repeated scans. | Use a correlated query. Invocation counts are visible. |
| 4 | Invocation counts are visible | Cancel one long report cleanly. | Interrupt execution. Subsequent queries still see intact data. |
| 5 | Subsequent queries still see intact data | Save an explain comparison. | Match plan stages across a statistics change. |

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

### 35.2 Cartridge and memory mapping

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help me run a homebrew program with more than one bank of data. | Map two distinct bytes at the same address in two banks. Switch banks and compare the observed byte at that address with each cartridge bank. |
| 2 | If the opening check passes | Let me see which bank supplied an instruction. | Switch banks and inspect the fetched byte and address. |
| 2 | If bank switching changes the wrong bytes | Show the mapped bank on the instruction fetch. | Compare two distinct known values at the same guest address. |
| 3 | Instruction fetches reflect the chosen bank | Protect read-only cartridge contents. | Attempt a guest write and compare cartridge bytes. |
| 4 | Read-only bytes survive a guest write | Handle a cartridge with an incomplete header. | Check the loader identifies the field and leaves the running cart intact. |
| 5 | A malformed cartridge can be identified | Reset after changing banks. | Inspect the documented power-on mapping. |

### 35.3 Video and input timing

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Get this scrolling test scene playing with responsive controls. | Use a screen counter and timestamped button events. Compare the displayed frame and interrupt sequence against the fixture schedule. |
| 2 | If the opening check passes | Show button timing relative to the frame boundary. | Schedule events on either side and compare sampled states. |
| 2 | If a button is seen one frame late | Trace its guest timestamp relative to the frame interrupt. | Schedule inputs just before and just after the same boundary. |
| 3 | Input edges align with the visible frame | Keep interrupts ordered on the same scan line. | Step a documented pair of events and inspect the sequence. |
| 4 | Interrupt order is known | Slow down the view without slowing the emulated clocks relative to each other. | Compare guest cycle counts at equal frame numbers. |
| 5 | Display speed leaves guest timing unchanged | Replay a scrolling scene from reset. | Verify frame counters and selected screen hashes. |

### 35.4 Debugger for cartridge authors

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help me catch the line of guest code that wrote a wrong tile. | Run a self-authored test cartridge that writes a known tile address twice. Stop at each intentional write and compare the instruction and changed tile. |
| 2 | If the opening check passes | Break on the second write. | Inspect instruction, bank and old/new byte. |
| 2 | If a watchpoint stops at the wrong tile write | Show address and bank as well as the displayed tile. | Write the same offset in two banks and verify the intended stop. |
| 3 | The selected write stops at the right instruction | Let me follow the tile through video memory. | Change one tile and identify affected screen cells. |
| 4 | Tile changes can be followed onto the grid | Keep single-stepping aligned with hardware events. | Stop near an interrupt and inspect its precise guest cycle. |
| 5 | Stepping is aligned with a hardware event | Save a debugging bookmark. | Reopen and confirm the intended instruction and mapped bank. |

### 35.5 Save states and audio

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | I want to resume a game mid-frame without changing what happens next. | Save between scan lines during a tone, restore and replay inputs. Compare a run of frame hashes, audio samples and memory states. |
| 2 | If the opening check passes | Restore a sustained tone without a phase jump. | Compare audio samples just after a saved mid-tone position. |
| 2 | If sound jumps after restoring a state | Preserve the audio phase and pending events at the saved cycle. | Compare post-restore samples with uninterrupted playback. |
| 3 | Saved audio phase resumes smoothly | Detect a state made for a different cartridge. | Load a same-named cart with different bytes and inspect the result. |
| 4 | A different cartridge is identified | Include pending input events in the state. | Save before a button transition and compare replayed timing. |
| 5 | Pending inputs survive restoration | Compare resumed and continuous execution over many frames. | Check guest memory, frame hashes and audio sample count. |

### 35.6 Timers and interrupts

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help a cartridge author reason about events between CPU instructions. | Program a period-four timer. Interrupts appear at the documented guest cycles. |
| 2 | Interrupts appear at the documented guest cycles | Mask one interrupt source. | Trigger two sources. The unmasked one remains serviceable. |
| 2 | If the first tick is off by one | Trace reload and decrement order. | Inspect cycles around an explicit reload. |
| 3 | The unmasked one remains serviceable | Resolve simultaneous requests. | Assert two pending flags. Priority matches the fictional spec. |
| 4 | Priority matches the fictional spec | Read and clear timer state. | Repeat register reads. Side effects match the documented semantics. |
| 5 | Side effects match the documented semantics | Save between ticks. | Compare the next interrupt sequence after restoration. |

### 35.7 Tile and sprite rendering

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help bring a homebrew artist’s layered scene to the screen. | Overlap two colored sprites. The front sprite follows the declared priority. |
| 2 | The front sprite follows the declared priority | Flip a sprite around its anchor. | Inspect corner markers. The anchor remains fixed. |
| 2 | If transparent pixels hide the background | Show indexed color and transparency per pixel. | Compare a transparent and opaque cell in one sprite. |
| 3 | The anchor remains fixed | Enforce a scan-line sprite limit. | Add one excess sprite. Overflow follows the documented order. |
| 4 | Overflow follows the documented order | Scroll the background across a tile boundary. | Compare edge pixels. Adjacent tiles join correctly. |
| 5 | Adjacent tiles join correctly | Export a reference frame. | Match its hash to a hand-constructed test scene. |

### 35.8 Audio synthesis

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Let me hear the console’s sound channels independently. | Enable one square-wave channel. Measured pitch matches its guest registers. |
| 2 | Measured pitch matches its guest registers | Mix a second voice. | Inspect the spectrum. Both tones are identifiable. |
| 2 | If pitch changes with host output rate | Show guest ticks per waveform period. | Render at two host rates and compare frequency. |
| 3 | Both tones are identifiable | Model envelope steps. | Record amplitude over time. Step positions follow the register settings. |
| 4 | Step positions follow the register settings | Mute a channel for inspection. | Unmute later. Guest phase has continued as documented. |
| 5 | Guest phase has continued as documented | Replay an audio test cartridge. | Compare deterministic guest samples before host conversion. |

### 35.9 Controller peripherals

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help me test a cartridge that uses more than a single basic controller. | Connect two simulated pads. Each port reports its own buttons. |
| 2 | Each port reports its own buttons | Test simultaneous presses. | Record two buttons at one tick. Both bits reach the cartridge. |
| 2 | If both ports mirror one pad | Trace the input device assigned to each port. | Send opposite directions and compare guest reads. |
| 3 | Both bits reach the cartridge | Add a pointer fixture. | Aim at three screen landmarks. Coordinates follow the displayed orientation. |
| 4 | Coordinates follow the displayed orientation | Disconnect during a read. | Inspect guest values. The documented unplug state appears. |
| 5 | The documented unplug state appears | Save a controller recording. | Replay from reset and compare input latches. |

### 35.10 Compatibility regression runner

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help me tell which cartridges changed behavior after a core edit. | Run small self-authored test cartridges. Each has an individually attributable result. |
| 2 | Each has an individually attributable result | Group tests by subsystem. | Select graphics only. Unrelated cartridges are excluded. |
| 2 | If failures only show a final hash | Identify the first differing checkpoint. | Compare CPU, memory and frame samples at the earliest mismatch. |
| 3 | Unrelated cartridges are excluded | Pin known spec variants. | Run both modes. Expected differences are recorded separately. |
| 4 | Expected differences are recorded separately | Reproduce a slow failure. | Start at its last valid checkpoint. The mismatch recurs. |
| 5 | The mismatch recurs | Publish a test report with the build. | Match fixture versions, guest cycles and outcome hashes. |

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

### 36.2 Comments and file representation

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | My source has carefully placed comments and mixed editing histories. Help me preserve them. | Merge independent edits around a distinctive comment and inspect the exact bytes. Check the comment still describes the right statement and untouched line endings survive. |
| 2 | If the opening check passes | Keep a trailing comment attached to its statement. | Move the statement on one branch and edit its value on the other. |
| 2 | If a comment moves to the wrong statement | Keep its attachment visible through the merge. | Move one commented statement and edit its neighbor on the other branch. |
| 3 | The comment follows the right statement | Distinguish a final newline change from a substantive edit. | Compare a single-line fixture with and without its newline. |
| 4 | Newline-only changes are recognizable | Preserve the chosen line-ending convention. | Merge edits made with LF and CRLF and inspect output bytes. |
| 5 | The chosen line ending survives the merge | Fall back clearly on a file the parser cannot read. | Give it incomplete syntax and verify all source text remains available. |

### 36.3 Moves and renames

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | One branch moved a function. The other edited it in place. Help me keep both intentions. | Apply the move/edit fixture and a second ambiguous duplicate. Check the unambiguous result and inspect the surfaced ambiguity. |
| 2 | If the opening check passes | Preview where the moved function came from. | Match origin and destination ranges in both parents. |
| 2 | If two similar functions get combined | Show me the candidate correspondences before matching the move. | Duplicate one body and confirm ambiguous matches remain reviewable. |
| 3 | The moved origin and destination match | Leave ambiguous duplicates open for review. | Duplicate a function then edit just one copy on the other side. |
| 4 | Ambiguous duplicates remain reviewable | Keep a rename from changing unrelated same-named locals. | Use two scopes and inspect both references. |
| 5 | An unrelated local keeps its name | Verify the combined result executes both intended changes. | Run a fixture with an observable moved call and edited return. |

### 36.4 Cross-file review

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help me review a change that moves a symbol into another file. | Move a definition while the other branch edits one caller. Follow the edited caller to the moved definition and run the fixture’s example call. |
| 2 | If the opening check passes | Show the matching symbol across paths. | Inspect old/new paths and the resolved body. |
| 2 | If a cross-file move strands a caller | Trace that reference to the definition chosen by the merge. | Exercise the moved symbol from both old and newly edited call sites. |
| 3 | A cross-file definition is matched | Keep the imports that the two branches added independently. | Merge two new imported names without dropping either. |
| 4 | Independent imports survive | Highlight a reference still pointing to the old location. | Run a static check or fixture import on the merged tree. |
| 5 | Any stale reference can be located | Undo a cross-file decision together. | Confirm both definition and caller return to the earlier version. |

### 36.5 Reviewable output

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Let me revisit my merge decisions and give Git an ordinary file at the end. | Partially resolve, save, reopen, and finish. Parse the output, compare comments and line endings, and run the fixture’s behavior tests. |
| 2 | If the opening check passes | Keep unresolved decisions visible on reopen. | Save midway and count unresolved nodes in a new process. |
| 2 | If reopening loses a conflict decision | Keep each resolution tied to the same base and parent ranges. | Save a partly resolved merge and check accepted and pending choices. |
| 3 | Resolution state survives reopening | Write only the files I accepted. | Check completed and unfinished output paths separately. |
| 4 | Only accepted files are written | Compare the final merged file to both parents. | Inspect syntax, comments and intentional differences. |
| 5 | The merged output reflects the intended changes from both parents | Repeat the review from its saved decisions. | Export to a new directory and compare file bytes. |

### 36.6 Language adapters

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Let me add a second language without changing the merge decisions that already work. | Merge independent edits in a second grammar. Both intended changes survive. |
| 2 | Both intended changes survive | Keep source trivia. | Move a commented declaration. Comments remain attributable. |
| 2 | If different node kinds match by accident | Show adapter-specific node identities. | Compare similarly shaped declarations of different kinds. |
| 3 | Comments remain attributable | Handle an unsupported language construct. | Inspect its fallback range. Untouched bytes survive. |
| 4 | Untouched bytes survive | Compare adapters on malformed source. | Use one incomplete declaration. Valid neighboring declarations stay reviewable. |
| 5 | Valid neighboring declarations stay reviewable | Run a compatibility suite. | Compare prior language results and round-tripped source bytes. |

### 36.7 Directory-level conflicts

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help me reconcile two branches that reorganized the same folders. | Move a directory on one side and edit its contents on the other. The edit appears at the resolved path. |
| 2 | The edit appears at the resolved path | Handle a rename versus delete. | Inspect alternatives. Both branch intentions are visible. |
| 2 | If both paths appear as unrelated new files | Show the candidate move relationship. | Compare source identity across the rename. |
| 3 | Both branch intentions are visible | Keep two same-named files distinct. | Merge their parent directories. Contents remain recoverable. |
| 4 | Contents remain recoverable | Preview the planned file operations. | Cancel the merge. The working copy remains untouched. |
| 5 | The working copy remains untouched | Apply the reviewed operation set. | Compare final paths and file hashes with the preview. |

### 36.8 Refactoring-aware review

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help me keep a method extraction and a behavioral fix to the original code. | Extract a helper on one branch and edit its former body on the other. The competing intentions are reviewable. |
| 2 | The competing intentions are reviewable | Preserve a changed call argument. | Inspect merged call sites. Arguments reflect the independent edit. |
| 2 | If a fix lands in the wrong duplicate | Show the source span and both candidate helpers. | Compare two near-identical helper bodies. |
| 3 | Arguments reflect the independent edit | Track a signature change across callers. | Run fixture type checks. Remaining inconsistencies are named. |
| 4 | Remaining inconsistencies are named | Keep a rejected mapping rejected. | Reopen the review. The rejected candidate stays distinguishable. |
| 5 | The rejected candidate stays distinguishable | Execute the merged behavior fixture. | Compare outputs for both intended changes. |

### 36.9 Merge policy profiles

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | I want consistent treatment of generated files and human-edited source. | Apply local rules to a mixed tree. Every path shows its chosen strategy. |
| 2 | Every path shows its chosen strategy | Keep generated-file rebuilds explicit. | Inspect a generated conflict. Its regeneration step is identified. |
| 2 | If a broad rule wins unexpectedly | Explain rule precedence for this path. | Compare a directory pattern and a single-file override. |
| 3 | Its regeneration step is identified | Preview policy changes without applying. | Switch profiles. Proposed resolutions differ predictably. |
| 4 | Proposed resolutions differ predictably | Disable a rule for one merge. | Reopen the project. The global policy is intact. |
| 5 | The global policy is intact | Export the active profile. | Repeat the fixture in a clean checkout and compare decisions. |

### 36.10 Conflict regression harness

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help me keep a difficult merge as a repeatable example. | Capture base, left and right inputs. Rerunning recreates the original dispute. |
| 2 | Rerunning recreates the original dispute | Store allowed alternative resolutions. | Test two equivalent outputs. Each accepted variant is identified. |
| 2 | If saved examples depend on local files | List every required fixture input. | Move the sample and rerun offline. |
| 3 | Each accepted variant is identified | Reduce an oversized example. | Remove unrelated declarations. The same conflict remains. |
| 4 | The same conflict remains | Measure false automatic resolutions. | Include a deliberately ambiguous case. It stays flagged for review. |
| 5 | It stays flagged for review | Compare resolver versions. | Produce per-fixture changes with links to the differing spans. |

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

### 37.2 Keyboard and selection

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | I want editing and copying to feel predictable inside a real terminal program. | Type accented and ordinary text into a local key-event viewer. Compare received events and decoded text with the typed keys and Unicode characters. |
| 2 | If the opening check passes | Distinguish literal Escape from modified keys. | Inspect the received encodings under the documented mode. |
| 2 | If a paste behaves like separately typed commands | Preserve paste mode around the whole pasted text. | Use a local byte-reporting client and inspect delimiters and payload. |
| 3 | Key encodings can be inspected | Paste multiple lines into a bracketed-paste client. | Check start/end markers and exact payload. |
| 4 | Pasted payload and markers arrive correctly | Select a wrapped Unicode phrase. | Compare copied text with the original code points. |
| 5 | Unicode selection copies the source characters | Keep mouse reporting separate from local selection. | Toggle the application mode and compare delivered events. |

### 37.3 Resizing and scrollback

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | I resize panes constantly and still need to copy the original command output. | Reflow a long wrapped line across three widths. Copy it back, comparing spaces and Unicode, and check the alternate screen restores correctly. |
| 2 | If the opening check passes | Keep a prompt anchored while resizing repeatedly. | Cycle three widths and inspect the last command line. |
| 2 | If resize inserts newlines into copied text | Preserve the difference between soft wrap and a hard break. | Copy a known paragraph before and after narrowing the pane. |
| 3 | Repeated resizes preserve the command | Preserve hard newlines during copy. | Compare a wrapped line and two explicitly separated lines. |
| 4 | Soft wraps differ from hard newlines | Restore scroll position after leaving the alternate screen. | Enter and exit a full-screen fixture from scrolled history. |
| 5 | Exiting the alternate screen restores scroll position | Bound memory on a very long output stream. | Set a scrollback limit and inspect oldest surviving lines and usage. |

### 37.4 Panes and process lifecycle

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | I need several tasks on one screen and a reliable sense of which one has focus. | Start two labeled shells in adjacent panes. Focus each pane, type a unique marker, and verify each appears in only its intended shell. |
| 2 | If the opening check passes | Send input only to the focused pane. | Type unique markers and inspect both outputs. |
| 2 | If input lands in the wrong pane | Show which process owns keyboard focus after a split. | Type different markers before and after switching panes. |
| 3 | Markers reach the focused pane | Resize a split while both programs run. | Check reported terminal sizes and pane boundaries. |
| 4 | Both programs receive their new sizes | Show that a process exited without disturbing its neighbor. | End one fixture and inspect the other counter. |
| 5 | One process can exit without closing its neighbor | Restore a saved layout. | Compare split geometry, orientation and active pane. |

### 37.5 Detach and reattach

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Keep a split session alive while I close the front end. | Detach during a counter process, reattach at a new size, and verify process continuity, pane identity, cursor and scrollback. |
| 2 | If the opening check passes | Let me detach during heavy scrollback. | Verify new output is preserved through reattachment within the configured history limit. |
| 2 | If output freezes after detaching | Keep draining the running process while no viewer is attached. | Detach during a bounded counter stream and inspect the tail after reattaching. |
| 3 | The detached stream remains intact | Distinguish two sessions with identical commands. | Reattach to each and check distinct counters. |
| 4 | Identically named sessions are distinguishable | Resolve two clients asking for different sizes. | Observe the size policy and both visible grids. |
| 5 | Competing client sizes have a clear policy | Exit the final process cleanly. | Inspect session listing and confirm no orphaned fixture remains. |

### 37.6 Terminal graphics

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help me display inline images alongside terminal text. | Render a small indexed checkerboard. Numbered corners appear in the expected cells. |
| 2 | Numbered corners appear in the expected cells | Resize a pane under a picture. | Inspect its bounds. The selected scaling rule holds. |
| 2 | If images move independently of their lines | Show the cell anchor for the image. | Scroll exactly one line and compare the anchor. |
| 3 | The selected scaling rule holds | Cover part of an image with text. | Redraw those cells. The intended layering appears. |
| 4 | The intended layering appears | Bound graphics memory. | Send repeated large fixtures. Eviction leaves the text grid usable. |
| 5 | Eviction leaves the text grid usable | Replay a graphics transcript. | Compare final text cells and visible image placements. |

### 37.7 Searchable session history

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help me find a command’s output after it has scrolled away. | Search two occurrences of one phrase. Each opens its own logical line. |
| 2 | Each opens its own logical line | Search backward from the cursor. | Advance through hits. Order follows the scrollback. |
| 2 | If wraps produce duplicate search hits | Search the unwrapped logical line. | Compare hit counts at two pane widths. |
| 3 | Order follows the scrollback | Include literal punctuation. | Search a regex-like string in literal mode. Only exact text matches. |
| 4 | Only exact text matches | Bookmark a result. | Append more output. Its anchor survives within retention. |
| 5 | Its anchor survives within retention | Export selected history. | Compare hard breaks and Unicode text against the original stream. |

### 37.8 Accessible terminal navigation

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Let me navigate a busy terminal without losing track of the cursor. | Read a recorded prompt and output using keyboard navigation. Their order matches logical lines. |
| 2 | Their order matches logical lines | Skip rapidly updating status lines. | Enable quiet review. The reading cursor stays put. |
| 2 | If a screen reader repeats full refreshes | Expose meaningful changed regions. | Update one status cell and inspect announcements. |
| 3 | The reading cursor stays put | Move to the last prompt. | Mark shell prompt boundaries. Navigation reaches each in sequence. |
| 4 | Navigation reaches each in sequence | Announce pane focus changes. | Switch between labeled panes. The destination is clear. |
| 5 | The destination is clear | Restore accessibility preferences. | Restart and verify focus, review mode and announcements. |

### 37.9 Session recording and playback

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help me explain a terminal interaction by replaying it later. | Record timed text and resize events. Replay reconstructs the final grid. |
| 2 | Replay reconstructs the final grid | Scrub to a middle timestamp. | Resume playback. Cursor and attributes match real time. |
| 2 | If a resize changes replayed text | Store dimensions at the event boundary. | Compare grids around one resize. |
| 3 | Cursor and attributes match real time | Skip idle time. | Compare event order. Only wall-clock gaps shorten. |
| 4 | Only wall-clock gaps shorten | Exclude a chosen private input interval. | Inspect the exported recording. The omitted payload is absent. |
| 5 | The omitted payload is absent | Replay in a fresh installation. | Compare checkpoints, pane size and final visible state. |

### 37.10 Layout profiles

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | I want a repeatable terminal workspace for different projects. | Apply a named layout. The pane arrangement matches the saved profile. |
| 2 | The pane arrangement matches the saved profile | Set per-pane starting directories. | Open two projects. Each starts at the intended path. |
| 2 | If opening a profile duplicates a task | Separate attaching from launching. | Reapply while a labeled process is alive. |
| 3 | Each starts at the intended path | Handle a missing startup command. | Inspect the failed pane. Working siblings remain interactive. |
| 4 | Working siblings remain interactive | Adapt the layout to a small display. | Reduce width. Each retained pane remains reachable. |
| 5 | Each retained pane remains reachable | Export a portable profile. | Relocate the project and verify directory substitutions and focus order. |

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

### 38.2 Filters and filesystem differences

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | I want to sync a project between two machines with different filesystem rules. | Include a local-only cache and two similarly named files. Inspect the sync plan for excluded files and the reported behavior for any case collision. |
| 2 | If the opening check passes | Exclude generated caches while keeping source files. | Edit both and inspect planned transfers. |
| 2 | If a filtered cache is treated as deleted | Keep exclusion distinct from an explicit deletion. | Narrow a filter and inspect destination files before and after the preview. |
| 3 | Cache changes stay excluded | Show me a case-only naming collision. | Use a case-insensitive test volume or simulated policy. |
| 4 | A case collision is visible | Make symlink treatment explicit. | Sync a relative link and inspect whether its target bytes were copied. |
| 5 | Link handling follows the chosen rule | Change a filter without silently deleting work. | Narrow the rule and inspect preview and existing local files. |

### 38.3 Disconnected edits

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | We both edited the same file offline. Help us keep both versions. | Edit versus edit, rename versus edit, and delete versus edit on separate peers. Check that each side can recover every conflicting version. |
| 2 | If the opening check passes | Keep both offline revisions identifiable. | Inspect contents and origin of both conflict copies. |
| 2 | If one concurrent edit disappears | Preserve both versions until I resolve this file. | Make conflicting edits on disconnected peers and recover each exact byte sequence. |
| 3 | Both competing byte sequences survive | Show a directory rename racing a child edit. | Compare the resolved tree with both starting histories. |
| 4 | A directory move can be reconciled with child edits | Let me choose a resolution once and propagate it. | Resolve on one peer and repeat sync both ways. |
| 5 | A recorded resolution reaches the second peer | Bring a third offline peer back later. | Verify an old edit cannot silently resurrect a resolved conflict. |

### 38.4 History and restore

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | I want yesterday’s copy of a file after today’s version already synced. | Sync three distinguishable revisions and restore the middle one. Hash the restored bytes and compare them with the saved middle revision. |
| 2 | If the opening check passes | Preview exactly what the restore will replace. | Compare version IDs and hashes before writing. |
| 2 | If restore overwrites the wrong path | Show the historical path and proposed destination separately. | Restore a renamed file beside its current version and verify both. |
| 3 | The proposed destination is unambiguous | Restore a renamed file to a different destination. | Check both current and restored paths. |
| 4 | Restoring a renamed file preserves the current copy | Make retention limits visible. | Expire the oldest revision and inspect which restores are available. |
| 5 | Version expiry is visible | Sync a restored version to another peer. | Check the restored bytes arrive as an intentional new change. |

### 38.5 Interrupted transfer

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | One laptop drops out halfway through syncing a large file. | Stop a transfer mid-file and resume it. Check no partial file replaces the old version, both hashes converge, and retry adds no duplicates. |
| 2 | If the opening check passes | Resume a large transfer after the source was edited. | Verify the old partial content cannot be combined with the new file. |
| 2 | If a resume produces mixed file contents | Restart or verify blocks against the current source revision. | Modify the source during interruption and compare both completed file hashes. |
| 3 | A changed source invalidates stale partial data | Detect a damaged transferred block. | Change a byte in a disposable staging copy and inspect verification. |
| 4 | Corruption is detected before replacement | Make out-of-space recovery understandable. | Use a small test quota and verify the last complete file remains readable. |
| 5 | Space exhaustion leaves the last complete file readable | Retry both peers after reconnecting. | Compare final trees, hashes and a zero-change follow-up sync. |

### 38.6 Selective synchronization

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help me keep a small laptop useful without copying an entire archive. | Mark one subtree for local availability. Only selected contents are hydrated. |
| 2 | Only selected contents are hydrated | Fetch one file on demand. | Open a placeholder. Its checksum matches the source. |
| 2 | If an unselected file looks deleted | Distinguish remote-only state from removal. | Compare a remote placeholder with a deleted file. |
| 3 | Its checksum matches the source | Evict a clean local copy. | Reopen the listing. Remote availability remains visible. |
| 4 | Remote availability remains visible | Protect unsynced edits from eviction. | Attempt cleanup after an offline edit. The local change is retained. |
| 5 | The local change is retained | Reconnect after policy changes. | Compare selected paths and unresolved local changes. |

### 38.7 Peer discovery and pairing

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help my own devices recognize the same shared workspace on a local network. | Pair two test peers deliberately. Only the selected share is offered. |
| 2 | Only the selected share is offered | Limit a share to one folder. | Advertise a sibling folder. The peer sees only the configured share. |
| 2 | If the wrong same-named share appears | Show peer and workspace identities separately. | Create matching display names with distinct IDs. |
| 3 | The peer sees only the configured share | Revoke an already paired peer. | Attempt a normal sync. The removed peer no longer participates. |
| 4 | The removed peer no longer participates | Reconnect after an address change. | Confirm identity. Existing history remains associated with the same peer. |
| 5 | Existing history remains associated with the same peer | Review the pairing history. | Match device IDs, share scope and revocation status. |

### 38.8 Bandwidth-aware transfers

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | I want background sync to respect the link while foreground work stays usable. | Cap a transfer of a known file. Sustained rate follows the configured budget. |
| 2 | Sustained rate follows the configured budget | Prioritize a small urgent file. | Queue it behind a large file. Completion order reflects priority. |
| 2 | If bursts consume the whole link | Show the measured window behind the limiter. | Compare short and sustained throughput. |
| 3 | Completion order reflects priority | Pause a metered connection. | Inspect transfers. Staged data remains reusable. |
| 4 | Staged data remains reusable | Allocate bandwidth across two peers. | Measure each stream. The total stays within the shared budget. |
| 5 | The total stays within the shared budget | Resume normal speed. | Verify file hashes and that no duplicate work remains. |

### 38.9 Metadata fidelity

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help me move creative project folders without losing meaningful file metadata. | Sync timestamps and selected attributes between two test trees. Supported fields match. |
| 2 | Supported fields match | Handle an unsupported attribute. | Inspect the report. The mismatch is explicit. |
| 2 | If a timestamp change never settles | Show timestamp precision on both filesystems. | Round-trip a subsecond value twice. |
| 3 | The mismatch is explicit | Preserve an executable bit where supported. | Compare source and destination modes. Policy is consistent. |
| 4 | Policy is consistent | Treat hard links deliberately. | Sync two names for one file. Their relationship follows the chosen rule. |
| 5 | Their relationship follows the chosen rule | Audit a cross-platform copy. | Compare content hashes and a per-field metadata report. |

### 38.10 Status and repair console

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help me tell why two replicas say they are finished but still look different. | Compare two deliberately divergent trees. Discrepant paths have an attributable reason. |
| 2 | Discrepant paths have an attributable reason | Separate pending from ignored files. | Apply a filter and pause transfers. Statuses differ. |
| 2 | If counts match while bytes differ | Inspect verified content IDs. | Change a file without changing its length. |
| 3 | Statuses differ | Retry only one failed item. | Introduce an unreadable test file. Successful items stay complete. |
| 4 | Successful items stay complete | Rebuild the local catalog from the filesystem. | Compare proposed actions. Existing conflicts are retained. |
| 5 | Existing conflicts are retained | Export a reconciliation report. | Verify every discrepancy has a path, state and latest decision. |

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

### 39.2 Capture overhead and sampling

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | I want useful profiles without drowning my program in recorded events. | Compare a short deterministic workload with full and sampled capture. Compare reported live totals and elapsed time against the known fixture and full capture. |
| 2 | If the opening check passes | Show what the sampling estimate represents. | Inspect observed sample count and estimated bytes separately. |
| 2 | If dropped events look like a smaller heap | Show when the capture could no longer keep up. | Throttle a known workload and inspect the gap counter alongside the estimate. |
| 3 | Observed and estimated totals are distinguishable | Attribute allocations from two threads. | Tag two known call sites and compare their totals. |
| 4 | Thread attribution is correct | Report dropped events rather than hiding them. | Throttle the collector and inspect gaps or counters. |
| 5 | Dropped events are disclosed | Repeat a capture at two sampling rates. | Compare overhead and error against the fully recorded fixture. |

### 39.3 Snapshot comparison

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Two runs have the same peak but very different memory left at the end. Help me see why. | Compare a bounded cache with a deliberately retained list. Check the growing call path across three equal workloads. |
| 2 | If the opening check passes | Group growing allocations by call path. | Inspect a bounded cache alongside the retained list. |
| 2 | If a bounded cache looks like a leak | Compare growth after equal amounts of completed work. | Contrast warmup and steady-state intervals at matching workload counts. |
| 3 | The growing call path can be isolated | Normalize two captures to equal work done. | Compare per-operation growth after different batch sizes. |
| 4 | Workload-normalized comparisons agree | Ignore allocations that existed before my selected interval. | Mark startup and compare baseline-adjusted totals. |
| 5 | Startup allocations are excluded as intended | Save the comparison settings. | Reopen both snapshots and verify the same ranked growth sites. |

### 39.4 Flame graph navigation

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help me move from a broad memory hotspot to the specific call responsible. | Generate two paths sharing a caller and inspect their combined width. Compare the root and child widths with their known inclusive allocation totals. |
| 2 | If the opening check passes | Expand recursion without double-counting live bytes. | Compare a recursive fixture with its known allocations. |
| 2 | If a caller appears larger than the whole capture | Show how inclusive bytes treat shared or recursive paths. | Compare the root total with a tiny hand-counted allocation tree. |
| 3 | Recursive paths keep their correct totals | Switch between inclusive and self bytes. | Verify child totals on a tiny call tree. |
| 4 | Inclusive and self views make sense | Hide runtime frames while retaining attribution. | Compare aggregate totals before and after filtering. |
| 5 | Filtering frames preserves the aggregate | Bookmark one hot path across snapshots. | Reopen the bookmark and inspect how its retained bytes changed. |

### 39.5 Object retention

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | I need to know what is keeping this object reachable. | Load a fixture graph with two owners and a cycle. Remove each owner in turn and verify the retention path and deduplicated retained-size totals. |
| 2 | If the opening check passes | Show both owners of a shared object. | Verify freeing one leaves the other path visible. |
| 2 | If two owners double the apparent retained size | Count the shared object once when evaluating their union. | Remove each owner separately and inspect the reachable object set. |
| 3 | Both owners are visible | Explain what makes a cycle reachable. | Remove the external root and recompute the reachable set. |
| 4 | Removing the root changes reachability correctly | Keep shared subgraphs out of double-counted retained totals. | Compare the union of known object sizes with the report. |
| 5 | Shared objects are counted once in the union | Save a minimal retention example for a teammate. | Open the graph separately and reproduce the root-to-object path. |

### 39.6 Lifetime cohorts

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help me distinguish expensive churn from objects that live too long. | Group a fixture into short and long lifetimes. Known objects land in their expected groups. |
| 2 | Known objects land in their expected groups | Change cohort boundaries. | Rebucket the fixture. The total allocated bytes stays fixed. |
| 2 | If reused addresses collapse separate allocations | Show allocation generation IDs. | Allocate and free two lifetimes at one address. |
| 3 | The total allocated bytes stays fixed | Compare lifetimes by call site. | Inspect two allocators. Their survival curves differ. |
| 4 | Their survival curves differ | Mark incomplete lifetimes at capture end. | Leave one object live. Its lifetime is shown as censored. |
| 5 | Its lifetime is shown as censored | Export the cohort data. | Recompute one bucket from the recorded events. |

### 39.7 Allocator arenas

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help me understand why resident memory stays high after my app frees objects. | Model a fixture with retained allocator pages. Live objects and reserved pages are distinct. |
| 2 | Live objects and reserved pages are distinct | Track fragmentation by size class. | Free alternating blocks. Internal free capacity is visible. |
| 2 | If freed bytes still count as live | Separate free-list capacity from object allocations. | Release a known block and inspect both totals. |
| 3 | Internal free capacity is visible | Compare two arena policies. | Run identical allocations. Peak reservation can be compared. |
| 4 | Peak reservation can be compared | Show which thread owns an arena. | Allocate across workers. Per-arena totals reconcile. |
| 5 | Per-arena totals reconcile | Save an allocator summary. | Cross-check reserved, used and free figures with fixture counters. |

### 39.8 Native symbol resolution

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | I want useful allocation stacks from a stripped application I built. | Load a fixture with separate debug symbols. Known call sites resolve to their source functions. |
| 2 | Known call sites resolve to their source functions | Represent inline frames. | Inspect a known inlined function. Logical call order is visible. |
| 2 | If same-named builds resolve incorrectly | Match symbol files by build identity. | Swap symbol packs between two builds. |
| 3 | Logical call order is visible | Leave unknown addresses searchable. | Omit one module’s symbols. Known frames still resolve. |
| 4 | Known frames still resolve | Re-symbolize an existing capture. | Add the correct symbols. Allocation events remain unchanged. |
| 5 | Allocation events remain unchanged | Package an offline symbol manifest. | Compare frame names and build IDs in a fresh profile. |

### 39.9 Memory budgets

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help me set useful limits for different phases of my application. | Mark startup and steady state. Each phase has an independent peak. |
| 2 | Each phase has an independent peak | Set a budget per subsystem. | Allocate in two subsystems. Only the exceeding one is flagged. |
| 2 | If a startup spike fails a steady-state rule | Show the exact measurement interval. | Move the boundary across a known allocation. |
| 3 | Only the exceeding one is flagged | Add a tolerance for ordinary fluctuations. | Compare below and above threshold fixtures. Warnings follow the rule. |
| 4 | Warnings follow the rule | Track a budget across releases. | Normalize by equal workload. The comparison identifies changed phases. |
| 5 | The comparison identifies changed phases | Export the budget result. | Recompute peak and pass/fail from the recorded intervals. |

### 39.10 Remote capture handoff

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | I want to collect a bounded profile on my own test machine and inspect it elsewhere. | Capture a fixed workload into a bundle. The viewer reproduces its peak and event count. |
| 2 | The viewer reproduces its peak and event count | Set an event or size limit. | Exceed the limit. Collection stops with a clear boundary. |
| 2 | If a partial bundle appears complete | Mark finished chunks and completeness. | Stop a disposable capture before the final chunk. |
| 3 | Collection stops with a clear boundary | Tag the workload and build. | Open two captures. They can be identified independently. |
| 4 | They can be identified independently | Omit local source path prefixes. | Inspect the shared bundle. Stack identities remain usable. |
| 5 | Stack identities remain usable | Resume interrupted delivery. | Compare the received bundle checksum and capture summary. |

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

### 40.2 Platform-specific dependencies

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | I need a package set that makes sense on each platform I ship. | Add one conditional dependency for each of two synthetic targets. Resolve for both targets and check each includes only its own conditional dependency. |
| 2 | If the opening check passes | Explain why a platform dependency disappeared. | Inspect the evaluated target predicate. |
| 2 | If host packages leak into the target solution | Show which platform predicate selected each dependency. | Resolve the same declared target on two simulated host platforms. |
| 3 | Platform predicates explain missing packages | Keep common dependencies shared across targets. | Compare common versions and platform-only entries. |
| 4 | Shared dependencies remain coherent | Catch impossible target requirements early. | Request incompatible architecture constraints and inspect their sources. |
| 5 | An impossible target has a traceable cause | Save and reproduce a target-specific result. | Resolve offline on a different host using the declared target. |

### 40.3 Conflict explanation

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Tell me why these two optional features can’t be installed together. | Enable features with incompatible transitive bounds. Trace the conflict to both root requests, then disable one and confirm resolution. |
| 2 | If the opening check passes | Show the smallest useful chain behind this conflict. | Compare the explanation with the two incompatible root paths. |
| 2 | If the explanation names only the final package | Trace both incompatible ranges to the original feature requests. | Disable each root feature separately and inspect the resulting solution. |
| 3 | The conflicting root paths are clear | Keep independent optional features available. | Disable only the conflicting feature and rerun. |
| 4 | Unrelated features remain available | Explain a conflict introduced through a shared transitive package. | Pin two incompatible ranges and inspect the named paths. |
| 5 | Shared transitive conflicts can be explained | Export an explanation another developer can reproduce. | Replay the same manifest and offline registry snapshot. |

### 40.4 Workspace resolution

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Several local packages share dependencies. Help me upgrade them together. | Make two workspace members depend on compatible ranges of one library. Inspect the chosen common version against both members’ ranges. |
| 2 | If the opening check passes | Prefer a local workspace member when declared. | Compare its source identity with a registry package of the same name. |
| 2 | If local and registry packages are confused | Keep source identity visible even when names and versions match. | Resolve once with each source and inspect selected content. |
| 3 | Workspace and registry sources are distinct | Handle a path dependency that moved. | Relocate the workspace under a new root and rerun. |
| 4 | Relative paths survive relocation | Scope an update to one member deliberately. | Compare shared and private dependencies in the resulting plan. |
| 5 | A scoped update shows its effect on other members | Detect a dependency cycle between members. | Add a loop and inspect the participating member names. |

### 40.5 Reproducible updates

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | I want to upgrade one dependency without rewriting my entire lockfile. | Add unrelated newer releases and request a targeted update. Check pinned unaffected packages and reproducible resolution from the saved lockfile. |
| 2 | If the opening check passes | Keep unaffected versions locked during a targeted upgrade. | Compare package IDs before and after one update. |
| 2 | If a targeted update changes unrelated packages | Show the constraint that forced each additional change. | Compare the lockfile diff with the updated root’s dependency closure. |
| 3 | Unrelated lock entries stay stable | Tell me why an extra transitive upgrade was necessary. | Inspect the incompatible old constraint and newly chosen range. |
| 4 | Forced transitive updates are explainable | Verify a registry package whose bytes changed under the same version. | Alter a test artifact and inspect the checksum failure. |
| 5 | An artifact checksum mismatch is detected | Rebuild the locked solution on a clean machine offline. | Compare the full version, source and content-hash list. |

### 40.6 Registry metadata indexing

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help me browse a large offline package catalog before solving anything. | Import two releases with distinct metadata. Both are queryable by exact identity. |
| 2 | Both are queryable by exact identity | Handle withdrawn releases. | Mark one yanked. Its selection policy is visible. |
| 2 | If one release shadows another | Show version and source keys. | Load identical names from two test registries. |
| 3 | Its selection policy is visible | Refresh only changed records. | Add one release. Unchanged records retain identity. |
| 4 | Unchanged records retain identity | Detect bad metadata early. | Remove a required field. The affected release has a useful diagnostic. |
| 5 | The affected release has a useful diagnostic | Rebuild from snapshots. | Compare package counts and hashes with the incremental index. |

### 40.7 Feature unification

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help me see which optional features become active through multiple dependency paths. | Two parents request different features. The resulting feature set follows the declared policy. |
| 2 | The resulting feature set follows the declared policy | Distinguish defaults from explicit requests. | Disable defaults on one edge. The activation explanation is clear. |
| 2 | If a feature disappears on the second path | Trace each feature request to its parent. | Reverse manifest order and compare the union. |
| 3 | The activation explanation is clear | Expand feature aliases. | Inspect transitive activation. Each source is traceable. |
| 4 | Each source is traceable | Reject mutually exclusive features. | Enable the conflicting pair. Both originating paths are shown. |
| 5 | Both originating paths are shown | Export the resolved feature graph. | Replay offline and compare activated sets. |

### 40.8 Virtual capabilities

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | I want dependencies to request a capability supplied by interchangeable packages. | Declare two providers. The solver selects one compatible provider for a consumer. |
| 2 | The solver selects one compatible provider for a consumer | Prefer a selected provider explicitly. | Pin the preference. The explanation links to the root request. |
| 2 | If both providers appear where only one fits | Show the exclusivity rule. | Compare a single-provider fixture and its two-provider variant. |
| 3 | The explanation links to the root request | Add a provider version constraint. | Tighten the bound. Incompatible candidates drop out. |
| 4 | Incompatible candidates drop out | Resolve an unavailable preferred provider. | Remove its release. Fallback or failure is explicit. |
| 5 | Fallback or failure is explicit | Lock the chosen provider. | Rebuild and compare the actual package and capability mapping. |

### 40.9 Dependency policy audit

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help me review a proposed dependency update against our project policies. | Apply a local allowlist to a fixture graph. Disallowed sources are identified by path. |
| 2 | Disallowed sources are identified by path | Audit a transitive license declaration. | Inspect the dependency chain. The triggering package is identifiable. |
| 2 | If an allowed exception covers too much | Show the exact policy match. | Compare two versions with only one approved exception. |
| 3 | The triggering package is identifiable | Distinguish missing from prohibited metadata. | Compare two fixtures. Their findings differ. |
| 4 | Their findings differ | Preview policy fixes. | Change one root constraint. Resolved findings update consistently. |
| 5 | Resolved findings update consistently | Export a policy report. | Match every finding to the lockfile identity and policy version. |

### 40.10 Large-graph performance

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | I want to know why some dependency graphs take much longer to resolve. | Solve a layered graph with a known solution. Time and decision counts are recorded together. |
| 2 | Time and decision counts are recorded together | Reuse learned conflicts within a solve. | Reorder independent roots. The solution remains valid. |
| 2 | If a small graph causes excessive retries | Identify the first repeatedly explored choice. | Compare a failing branch with and without the relevant constraint. |
| 3 | The solution remains valid | Bound work on an unsatisfiable case. | Set a work budget. Exhaustion is distinguishable from proven failure. |
| 4 | Exhaustion is distinguishable from proven failure | Compare solver revisions fairly. | Run a fixed seed corpus. Results include validity and search cost. |
| 5 | Results include validity and search cost | Preserve the slow example. | Reduce it while keeping the decisive conflict and verify it in a clean run. |
