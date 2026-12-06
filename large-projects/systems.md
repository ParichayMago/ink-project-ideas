# Systems and developer tools

[Browse all 50 projects](README.md) · [How to choose a follow-up](README.md#using-a-milestone)

## 31. Incremental build system

A developer rebuilds just the outputs affected by an edit and can explain each rebuild decision.

**Engineering depth.** Discovered dependencies, parallel scheduling, cache keys, and interrupted builds threaten correctness.

**Milestones** — [Build graph](#311-build-graph) · [Generated files](#312-generated-files) · [Precise invalidation](#313-precise-invalidation) · [Parallel scheduling](#314-parallel-scheduling) · [Parallel cached builds](#315-parallel-cached-builds)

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

## 32. Time-travel debugger for a toy runtime

A language developer can move backward through their own programs to find the write that changed a value.

**Engineering depth.** Checkpointing, input capture, state reconstruction, and source mapping become intertwined as executions grow.

**Milestones** — [Step and inspect](#321-step-and-inspect) · [Watches and stop conditions](#322-watches-and-stop-conditions) · [Reverse execution](#323-reverse-execution) · [Branch a debugging experiment](#324-branch-a-debugging-experiment) · [Long recording](#325-long-recording)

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

## 33. Audio DSP language and compiler

An instrument developer writes signal-processing programs and hears changes while notes are playing.

**Engineering depth.** Sample-rate semantics, stateful feedback, code generation, real-time allocation, and hot reload constrain the language.

**Milestones** — [Language and evaluator](#331-language-and-evaluator) · [Signal graphs and modules](#332-signal-graphs-and-modules) · [Compiler backend](#333-compiler-backend) · [Control events](#334-control-events) · [Live replacement](#335-live-replacement)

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

## 34. Embedded relational database

An app developer embeds a transactional database in a local product and expects writes to survive crashes.

**Engineering depth.** Query planning, indexes, journaling, isolation, and schema evolution must preserve one consistent view.

**Milestones** — [Tables and queries](#341-tables-and-queries) · [Schema evolution](#342-schema-evolution) · [Indexes and plans](#343-indexes-and-plans) · [Concurrent readers and writers](#344-concurrent-readers-and-writers) · [Transactions and recovery](#345-transactions-and-recovery)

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

## 35. Homebrew console emulator

A game developer tests cartridges for a documented fictional console on a desktop.

**Engineering depth.** CPU flags, memory mapping, interrupts, video scan timing, audio clocks, and save states all share one timeline.

**Milestones** — [CPU and memory](#351-cpu-and-memory) · [Cartridge and memory mapping](#352-cartridge-and-memory-mapping) · [Video and input timing](#353-video-and-input-timing) · [Debugger for cartridge authors](#354-debugger-for-cartridge-authors) · [Save states and audio](#355-save-states-and-audio)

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

## 36. Syntax-aware merge workbench

A maintainer merges two branches even when code moved, symbols changed name, and formatting obscures the diff.

**Engineering depth.** Syntax matching, provenance, ambiguous moves, conflict resolution, and round-tripping demand language-aware behavior.

**Milestones** — [Three-way review](#361-three-way-review) · [Comments and file representation](#362-comments-and-file-representation) · [Moves and renames](#363-moves-and-renames) · [Cross-file review](#364-cross-file-review) · [Reviewable output](#365-reviewable-output)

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

## 37. Terminal emulator and multiplexer

A developer runs long terminal sessions and reattaches without losing layout or text semantics.

**Engineering depth.** Escape-sequence parsing, Unicode graphemes, resize reflow, job control, and persistent sessions challenge simple terminal grids.

**Milestones** — [Terminal grid](#371-terminal-grid) · [Keyboard and selection](#372-keyboard-and-selection) · [Resizing and scrollback](#373-resizing-and-scrollback) · [Panes and process lifecycle](#374-panes-and-process-lifecycle) · [Detach and reattach](#375-detach-and-reattach)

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

## 38. Offline-first folder synchronization

A small team edits local folders independently and reconciles them when devices reconnect.

**Engineering depth.** Concurrent renames, deletions, conflict preservation, partial transfers, and cross-platform filesystem rules have surprising interactions.

**Milestones** — [Two-device sync](#381-two-device-sync) · [Filters and filesystem differences](#382-filters-and-filesystem-differences) · [Disconnected edits](#383-disconnected-edits) · [History and restore](#384-history-and-restore) · [Interrupted transfer](#385-interrupted-transfer)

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

## 39. Heap profiler and memory explorer

A developer wants to distinguish memory retained by a cache from objects accidentally kept alive.

**Engineering depth.** Allocation lifetimes, stack aggregation, snapshot differencing, and shared references can distort attribution.

**Milestones** — [Allocation timeline](#391-allocation-timeline) · [Capture overhead and sampling](#392-capture-overhead-and-sampling) · [Snapshot comparison](#393-snapshot-comparison) · [Flame graph navigation](#394-flame-graph-navigation) · [Object retention](#395-object-retention)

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

## 40. Package dependency resolver

A language ecosystem maintainer resolves package versions, explains conflicts, and reproduces builds from lockfiles.

**Engineering depth.** Transitive constraints, feature choices, platform conditions, and minimal-change upgrades make solving and explanations hard.

**Milestones** — [Version selection](#401-version-selection) · [Platform-specific dependencies](#402-platform-specific-dependencies) · [Conflict explanation](#403-conflict-explanation) · [Workspace resolution](#404-workspace-resolution) · [Reproducible updates](#405-reproducible-updates)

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
