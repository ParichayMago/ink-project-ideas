# Systems and developer tools

[Browse all 50 projects](README.md)

## 31. Incremental build system

A developer rebuilds just the outputs affected by an edit and can explain each rebuild decision.

**Engineering depth.** Discovered dependencies, parallel scheduling, cache keys, and interrupted builds threaten correctness.

| Milestone | Example opening prompt | What to check after the response |
| --- | --- | --- |
| 1. Build graph | Build this little mixed-language project and tell me what depends on what. | Use a diamond dependency. Build twice and inspect which commands ran each time and the resulting artifact hashes. |
| 2. Precise invalidation | Editing one generated header sometimes leaves stale output. Help me catch it. | Change an indirectly included header and a build flag separately. Compare outputs with a clean build and inspect the reasons for each rebuild. |
| 3. Parallel cached builds | I want repeated builds to stay reliable across workers and cancellations. | Interrupt a job while writing output, then rebuild concurrently. Verify the partial artifact misses the cache and the final result matches a clean build. |

## 32. Time-travel debugger for a toy runtime

A language developer can move backward through their own programs to find the write that changed a value.

**Engineering depth.** Checkpointing, input capture, state reconstruction, and source mapping become intertwined as executions grow.

| Milestone | Example opening prompt | What to check after the response |
| --- | --- | --- |
| 1. Step and inspect | Let me step through my bytecode program and watch one variable change. | Run a loop with known values. Set a source breakpoint inside a called function and compare stack frames with expected calls. |
| 2. Reverse execution | I know this value is wrong now. Take me back to the write that changed it. | Record a small program with a seeded random input. Step backward across the write and forward. Compare variables and instruction position. |
| 3. Long recording | Help me replay yesterday’s run without keeping every machine state in memory. | Save a long trace with checkpoints. Open it in a fresh process and compare reconstructed states at several positions with the original recording. |

## 33. Audio DSP language and compiler

An instrument developer writes signal-processing programs and hears changes while notes are playing.

**Engineering depth.** Sample-rate semantics, stateful feedback, code generation, real-time allocation, and hot reload constrain the language.

| Milestone | Example opening prompt | What to check after the response |
| --- | --- | --- |
| 1. Language and evaluator | Let me describe a little oscillator and hear what the program means. | Evaluate a known sinusoid and a one-sample delay. Compare frequency and the first output samples against a small numerical reference. |
| 2. Compiler backend | Make a larger patch run efficiently while keeping the sound I designed. | Compile the same stateful filter and compare output with the interpreter on impulses, silence, and several block sizes. |
| 3. Live replacement | I want to edit a filter during a sustained note. | Hot-reload a compatible change while recording output. Inspect continuity, then introduce a compile error and verify the previous patch keeps running. |

## 34. Embedded relational database

An app developer embeds a transactional database in a local product and expects writes to survive crashes.

**Engineering depth.** Query planning, indexes, journaling, isolation, and schema evolution must preserve one consistent view.

| Milestone | Example opening prompt | What to check after the response |
| --- | --- | --- |
| 1. Tables and queries | Let me store orders and ask which customers have unpaid balances. | Join two fixture tables with duplicate keys on the many side and a missing customer. Compare counts, totals, and NULL behavior by hand. |
| 2. Indexes and plans | The same query has slowed down as the order history grew. Help me understand it. | Build an index, compare plans and returned rows, then update an indexed value and rerun both scan and index paths. |
| 3. Transactions and recovery | I need balances to stay consistent if the app loses power midway through a transfer. | Interrupt a two-row transfer at controlled write boundaries. Reopen and verify either complete transaction state, total balance, and committed rows. |

## 35. Homebrew console emulator

A game developer tests cartridges for a documented fictional console on a desktop.

**Engineering depth.** CPU flags, memory mapping, interrupts, video scan timing, audio clocks, and save states all share one timeline.

| Milestone | Example opening prompt | What to check after the response |
| --- | --- | --- |
| 1. CPU and memory | Run this tiny homebrew cartridge and let me inspect what the CPU did. | Execute known arithmetic, branch and stack fixtures. Compare registers, flags and selected memory cells after each instruction. |
| 2. Video and input timing | Get this scrolling test scene playing with responsive controls. | Use a screen counter and timestamped button events. Compare the displayed frame and interrupt sequence against the fixture schedule. |
| 3. Save states and audio | I want to resume a game mid-frame without changing what happens next. | Save between scan lines during a tone, restore and replay inputs. Compare a run of frame hashes, audio samples and memory states. |

## 36. Syntax-aware merge workbench

A maintainer merges two branches even when code moved, symbols changed name, and formatting obscures the diff.

**Engineering depth.** Syntax matching, provenance, ambiguous moves, conflict resolution, and round-tripping demand language-aware behavior.

| Milestone | Example opening prompt | What to check after the response |
| --- | --- | --- |
| 1. Three-way review | Show me which parts of these two edits actually conflict. | Use independent changes on two branches plus one overlapping expression. Verify the automatic result and the unresolved range. |
| 2. Moves and renames | One branch moved a function. The other edited it in place. Help me keep both intentions. | Apply the move/edit fixture and a second ambiguous duplicate. Check the unambiguous result and inspect the surfaced ambiguity. |
| 3. Reviewable output | Let me revisit my merge decisions and give Git an ordinary file at the end. | Partially resolve, save, reopen, and finish. Parse the output, compare comments and line endings, and run the fixture’s behavior tests. |

## 37. Terminal emulator and multiplexer

A developer runs long terminal sessions and reattaches without losing layout or text semantics.

**Engineering depth.** Escape-sequence parsing, Unicode graphemes, resize reflow, job control, and persistent sessions challenge simple terminal grids.

| Milestone | Example opening prompt | What to check after the response |
| --- | --- | --- |
| 1. Terminal grid | Run an interactive text program and show its output faithfully. | Feed recorded cursor moves, erase commands, combining marks and double-width characters. Compare the final cell grid to a known result. |
| 2. Resizing and scrollback | I resize panes constantly and still need to copy the original command output. | Reflow a long wrapped line across three widths. Copy it back, comparing spaces and Unicode, and check the alternate screen restores correctly. |
| 3. Detach and reattach | Keep a split session alive while I close the front end. | Detach during a counter process, reattach at a new size, and verify process continuity, pane identity, cursor and scrollback. |

## 38. Offline-first folder synchronization

A small team edits local folders independently and reconciles them when devices reconnect.

**Engineering depth.** Concurrent renames, deletions, conflict preservation, partial transfers, and cross-platform filesystem rules have surprising interactions.

| Milestone | Example opening prompt | What to check after the response |
| --- | --- | --- |
| 1. Two-device sync | Keep these two working folders in step and show what will change. | Add, edit, rename and delete files on one side. Compare final paths and hashes after two sync runs. |
| 2. Disconnected edits | We both edited the same file offline. Help us keep both versions. | Edit versus edit, rename versus edit, and delete versus edit on separate peers. Check that each side can recover every conflicting version. |
| 3. Interrupted transfer | One laptop drops out halfway through syncing a large file. | Stop a transfer mid-file and resume it. Check no partial file replaces the old version, both hashes converge, and retry adds no duplicates. |

## 39. Heap profiler and memory explorer

A developer wants to distinguish memory retained by a cache from objects accidentally kept alive.

**Engineering depth.** Allocation lifetimes, stack aggregation, snapshot differencing, and shared references can distort attribution.

| Milestone | Example opening prompt | What to check after the response |
| --- | --- | --- |
| 1. Allocation timeline | Show me what my sample program allocated during one operation. | Use a fixture with known allocation sizes and call sites. Compare peak live bytes, total allocated bytes, and bytes after releases. |
| 2. Snapshot comparison | Two runs have the same peak but very different memory left at the end. Help me see why. | Compare a bounded cache with a deliberately retained list. Check the growing call path across three equal workloads. |
| 3. Object retention | I need to know what is keeping this object reachable. | Load a fixture graph with two owners and a cycle. Remove each owner in turn and verify the retention path and deduplicated retained-size totals. |

## 40. Package dependency resolver

A language ecosystem maintainer resolves package versions, explains conflicts, and reproduces builds from lockfiles.

**Engineering depth.** Transitive constraints, feature choices, platform conditions, and minimal-change upgrades make solving and explanations hard.

| Milestone | Example opening prompt | What to check after the response |
| --- | --- | --- |
| 1. Version selection | Pick a coherent set of packages from this small offline registry. | Build a graph where picking the newest direct dependency first fails. Verify the solver finds the valid older combination. |
| 2. Conflict explanation | Tell me why these two optional features can’t be installed together. | Enable features with incompatible transitive bounds. Trace the conflict to both root requests, then disable one and confirm resolution. |
| 3. Reproducible updates | I want to upgrade one dependency without rewriting my entire lockfile. | Add unrelated newer releases and request a targeted update. Check pinned unaffected packages and reproducible resolution from the saved lockfile. |
