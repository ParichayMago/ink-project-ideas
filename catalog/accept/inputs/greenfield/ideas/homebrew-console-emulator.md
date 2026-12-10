# homebrew-console-emulator — Homebrew console emulator

## Persona

Homebrew systems hobbyist who tests changes on a small, repeatable example before asking for more.

## Stack

- Language: C
- Build: cmake -S . -B build && cmake --build build
- Test: ctest --test-dir build --output-on-failure
- Marker: CMakeLists.txt
- Starter: Start with a CMake C executable and a CTest smoke test that prints the project name and a local smoke check.

## Product thinking

I work as a homebrew systems hobbyist and need this tool for my local workflow. A game developer tests cartridges for a documented fictional console on a desktop. CPU flags, memory mapping, interrupts, video scan timing, audio clocks, and save states all share one timeline.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **CPU and memory** (add) | Run this tiny homebrew cartridge and let me inspect what the CPU did. | Compare registers, flags and selected memory cells after each instruction. Final exercise: Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — accumulator and carry follow its specification, the saved carry affects the result, and registers reach the same values. | Execute known arithmetic, branch and stack fixtures. | See S1 | None new |
| 2 | **Cartridge and memory mapping** (add) | Help me run a homebrew program with more than one bank of data. | Switch banks and compare the observed byte at that address with each cartridge bank. Final exercise: Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — the selected bank’s signature is read, the original signature returns, and it stays unchanged across switches. | Map two distinct bytes at the same address in two banks. | See S2 | None new |
| 3 | **Video and input timing** (add) | Get this scrolling test scene playing with responsive controls. | Compare the displayed frame and interrupt sequence against the fixture schedule. Final exercise: Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — the cartridge sees it at the specified poll, visibility moves to the next eligible poll, and the same frames observe the button. | Use a screen counter and timestamped button events. | See S3 | None new |
| 4 | **Debugger for cartridge authors** (add) | Help me catch the line of guest code that wrote a wrong tile. | Stop at each intentional write and compare the instruction and changed tile. Final exercise: Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — each resolves in its own bank, writes to its namesake stay distinct, and the new address is displayed. | Run a self-authored test cartridge that writes a known tile address twice. | See S4 | None new |
| 5 | **Save states and audio** (add) | I want to resume a game mid-frame without changing what happens next. | Compare a run of frame hashes, audio samples and memory states. Final exercise: Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — the restored oscillator resumes at the saved phase, the first post-load block matches its reference, and emulated audio state advances consistently. | Save between scan lines during a tone, restore and replay inputs. | See S5 | None new |
| 6 | **Timers and interrupts** (add) | Help a cartridge author reason about events between CPU instructions. | Interrupts appear at the documented guest cycles. Final exercise: Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — both flags become pending, the second stays pending, and its behavior matches the console’s interrupt rule. | Program a period-four timer. | See S6 | None new |
| 7 | **Tile and sprite rendering** (add) | Help bring a homebrew artist’s layered scene to the screen. | The front sprite follows the declared priority. Final exercise: Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — the documented priority selects the visible pixel, the rear pixel shows, and transparency follows its flipped coordinates. | Overlap two colored sprites. | See S7 | None new |
| 8 | **Audio synthesis** (add) | Let me hear the console’s sound channels independently. | Measured pitch matches its guest registers. Final exercise: Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — both periods are measurable, the other keeps its frequency, and the active channel keeps its phase. | Enable one square-wave channel. | See S8 | None new |
| 9 | **Controller peripherals** (add) | Help me test a cartridge that uses more than a single basic controller. | Each port reports its own buttons. Final exercise: Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — both bits remain set, only its bit clears, and the port returns its declared idle state. | Connect two simulated pads. | See S9 | None new |
| 10 | **Compatibility regression runner** (reliability) | Help me tell which cartridges changed behavior after a core edit. | Each has an individually attributable result. Final exercise: Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — matching frame hashes are recorded, the report names that first difference, and the same frame difference is reported. | Run small self-authored test cartridges. | See S10 | None new |

## Session plans

### S1 — CPU and memory (add)

**Turn-1 intent:** Run this tiny homebrew cartridge and let me inspect what the CPU did.

**Fixtures:** Execute known arithmetic, branch and stack fixtures.

**Hidden checks:** Compare registers, flags and selected memory cells after each instruction. Final exercise: Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — accumulator and carry follow its specification, the saved carry affects the result, and registers reach the same values.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Show flags alongside the instruction that changed them. | Step over carry and zero cases. |
| If arithmetic fails only at a byte boundary | Step through the carry and zero flags on that instruction. | Compare register and flags at the fixture’s wraparound case. |
| Flags match the arithmetic fixture | Follow a call and return through the stack. | Inspect stack pointer and return address. |
| Call and return restore the intended address | Make memory-mapped reads visible. | Read a documented register and compare its specified effect. |
| Register reads follow the documented device behavior | Re-run a cartridge from power-on. | Match register and memory checkpoints across resets. |
| The turn-five check passes | Can I follow carry across a byte boundary? | Add one to the toy CPU’s largest byte. Accumulator and carry follow its specification. |
| Accumulator and carry follow its specification | Can we add with carry on the next instruction? | Add with carry on the next instruction. The saved carry affects the result. |
| If the turn-six result differs | Can we trace what happens when we add one to the toy CPU’s largest byte? I expected this result — accumulator and carry follow its specification. | Repeat the turn-six test from its starting state. Confirm that accumulator and carry follow its specification. |
| The saved carry affects the result | I’d also like to reset and repeat. | Reset and repeat. Registers reach the same values. |
| Registers reach the same values | Can we keep a regression case for what happens when we reset and repeat? I’d like it exercised alongside the opening example. | On the earlier fixture, repeat the turn-one check. Execute known arithmetic, branch and stack fixtures. Compare registers, flags and selected memory cells after each instruction. Then use the newer fixture to reset and repeat and confirm that registers reach the same values. |
| Both the earlier workflow and the turn-eight case pass | Give me a cartridge trace showing the carry bit on both instructions. | Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — accumulator and carry follow its specification, the saved carry affects the result, and registers reach the same values. |

### S2 — Cartridge and memory mapping (add)

**Turn-1 intent:** Help me run a homebrew program with more than one bank of data.

**Fixtures:** Map two distinct bytes at the same address in two banks.

**Hidden checks:** Switch banks and compare the observed byte at that address with each cartridge bank. Final exercise: Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — the selected bank’s signature is read, the original signature returns, and it stays unchanged across switches.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Let me see which bank supplied an instruction. | Switch banks and inspect the fetched byte and address. |
| If bank switching changes the wrong bytes | Show the mapped bank on the instruction fetch. | Compare two distinct known values at the same guest address. |
| Instruction fetches reflect the chosen bank | Protect read-only cartridge contents. | Attempt a guest write and compare cartridge bytes. |
| Read-only bytes survive a guest write | Handle a cartridge with an incomplete header. | Check the loader identifies the field and leaves the running cart intact. |
| A malformed cartridge can be identified | Reset after changing banks. | Inspect the documented power-on mapping. |
| The turn-five check passes | Can two cartridge banks share an address? | Put different signatures at one banked address. The selected bank’s signature is read. |
| The selected bank’s signature is read | Now I’d like to switch banks twice. | Switch banks twice. The original signature returns. |
| If the turn-six result differs | Can we trace what happens when we put different signatures at one banked address? I expected this result — the selected bank’s signature is read. | Capture the failing case, then repeat it once after the change. Confirm that the selected bank’s signature is read. |
| The original signature returns | Now help me read a fixed-region byte. | Read a fixed-region byte. It stays unchanged across switches. |
| It stays unchanged across switches | Can we keep the turn-three example working when we read a fixed-region byte? Give me a repeatable check for both. | On the earlier fixture, repeat the turn-three check. Attempt a guest write and compare cartridge bytes. Then use the newer fixture to read a fixed-region byte and confirm that it stays unchanged across switches. |
| Both the earlier workflow and the turn-eight case pass | Give me a memory view identifying the same address in both banks. | Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — the selected bank’s signature is read, the original signature returns, and it stays unchanged across switches. |

### S3 — Video and input timing (add)

**Turn-1 intent:** Get this scrolling test scene playing with responsive controls.

**Fixtures:** Use a screen counter and timestamped button events.

**Hidden checks:** Compare the displayed frame and interrupt sequence against the fixture schedule. Final exercise: Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — the cartridge sees it at the specified poll, visibility moves to the next eligible poll, and the same frames observe the button.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Show button timing relative to the frame boundary. | Schedule events on either side and compare sampled states. |
| If a button is seen one frame late | Trace its guest timestamp relative to the frame interrupt. | Schedule inputs just before and just after the same boundary. |
| Input edges align with the visible frame | Keep interrupts ordered on the same scan line. | Step a documented pair of events and inspect the sequence. |
| Interrupt order is known | Slow down the view without slowing the emulated clocks relative to each other. | Compare guest cycle counts at equal frame numbers. |
| Display speed leaves guest timing unchanged | Replay a scrolling scene from reset. | Verify frame counters and selected screen hashes. |
| The turn-five check passes | Can I sample input at a specific scanline? | Schedule a button on a marked scanline. The cartridge sees it at the specified poll. |
| The cartridge sees it at the specified poll | What happens if we move the press past the poll? | Move the press past the poll. Visibility moves to the next eligible poll. |
| If the turn-six result differs | Can we trace what happens when we schedule a button on a marked scanline? I expected this result — the cartridge sees it at the specified poll. | Keep the original input and rerun the smallest failing step after the repair. Confirm that the cartridge sees it at the specified poll. |
| Visibility moves to the next eligible poll | Can we replay the same event list? | Replay the same event list. The same frames observe the button. |
| The same frames observe the button | Let’s keep a regression for the turn-four change alongside this case. It should catch a change where we replay the same event list and lose the expected result. | On the earlier fixture, repeat the turn-four check. Compare guest cycle counts at equal frame numbers. Then use the newer fixture to replay the same event list and confirm that the same frames observe the button. |
| Both the earlier workflow and the turn-eight case pass | Mark the scanline of the input event and the first poll that sees it. | Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — the cartridge sees it at the specified poll, visibility moves to the next eligible poll, and the same frames observe the button. |

### S4 — Debugger for cartridge authors (add)

**Turn-1 intent:** Help me catch the line of guest code that wrote a wrong tile.

**Fixtures:** Run a self-authored test cartridge that writes a known tile address twice.

**Hidden checks:** Stop at each intentional write and compare the instruction and changed tile. Final exercise: Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — each resolves in its own bank, writes to its namesake stay distinct, and the new address is displayed.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Break on the second write. | Inspect instruction, bank and old/new byte. |
| If a watchpoint stops at the wrong tile write | Show address and bank as well as the displayed tile. | Write the same offset in two banks and verify the intended stop. |
| The selected write stops at the right instruction | Let me follow the tile through video memory. | Change one tile and identify affected screen cells. |
| Tile changes can be followed onto the grid | Keep single-stepping aligned with hardware events. | Stop near an interrupt and inspect its precise guest cycle. |
| Stepping is aligned with a hardware event | Save a debugging bookmark. | Reopen and confirm the intended instruction and mapped bank. |
| The turn-five check passes | Let me label scratch memory for a cartridge. | Assign two symbols in different banks. Each resolves in its own bank. |
| Each resolves in its own bank | Help me set a watch on one bank. | Set a watch on one bank. Writes to its namesake stay distinct. |
| If the turn-six result differs | Can we trace what happens when we assign two symbols in different banks? I expected this result — each resolves in its own bank. | Record the discrepancy and retry the same steps after the fix. Confirm that each resolves in its own bank. |
| Writes to its namesake stay distinct | Next I want to reload symbols after a label move. | Reload symbols after a label move. The new address is displayed. |
| The new address is displayed | Can we compare the turn-five example with what happens when we reload symbols after a label move? I want to be able to repeat both on the next build. | On the earlier fixture, repeat the turn-five check. Reopen and confirm the intended instruction and mapped bank. Then use the newer fixture to reload symbols after a label move and confirm that the new address is displayed. |
| Both the earlier workflow and the turn-eight case pass | Give cartridge authors a symbol map distinguishing the banked watchers. | Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — each resolves in its own bank, writes to its namesake stay distinct, and the new address is displayed. |

### S5 — Save states and audio (add)

**Turn-1 intent:** I want to resume a game mid-frame without changing what happens next.

**Fixtures:** Save between scan lines during a tone, restore and replay inputs.

**Hidden checks:** Compare a run of frame hashes, audio samples and memory states. Final exercise: Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — the restored oscillator resumes at the saved phase, the first post-load block matches its reference, and emulated audio state advances consistently.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Restore a sustained tone without a phase jump. | Compare audio samples just after a saved mid-tone position. |
| If sound jumps after restoring a state | Preserve the audio phase and pending events at the saved cycle. | Compare post-restore samples with uninterrupted playback. |
| Saved audio phase resumes smoothly | Detect a state made for a different cartridge. | Load a same-named cart with different bytes and inspect the result. |
| A different cartridge is identified | Include pending input events in the state. | Save before a button transition and compare replayed timing. |
| Pending inputs survive restoration | Compare resumed and continuous execution over many frames. | Check guest memory, frame hashes and audio sample count. |
| The turn-five check passes | Can a state preserve the middle of a tone? | Save during a periodic tone. The restored oscillator resumes at the saved phase. |
| The restored oscillator resumes at the saved phase | Can we replay a fixed sample count? | Replay a fixed sample count. The first post-load block matches its reference. |
| If the turn-six result differs | Can we trace what happens when we save during a periodic tone? I expected this result — the restored oscillator resumes at the saved phase. | Repeat the turn-six test from its starting state. Confirm that the restored oscillator resumes at the saved phase. |
| The first post-load block matches its reference | I’d also like to mute only host playback. | Mute only host playback. Emulated audio state advances consistently. |
| Emulated audio state advances consistently | Can we keep a regression case for what happens when we mute only host playback? I’d like it exercised alongside the opening example. | On the earlier fixture, repeat the turn-one check. Save between scan lines during a tone, restore and replay inputs. Compare a run of frame hashes, audio samples and memory states. Then use the newer fixture to mute only host playback and confirm that emulated audio state advances consistently. |
| Both the earlier workflow and the turn-eight case pass | Save the first restored audio block beside the uninterrupted reference. | Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — the restored oscillator resumes at the saved phase, the first post-load block matches its reference, and emulated audio state advances consistently. |

### S6 — Timers and interrupts (add)

**Turn-1 intent:** Help a cartridge author reason about events between CPU instructions.

**Fixtures:** Program a period-four timer.

**Hidden checks:** Interrupts appear at the documented guest cycles. Final exercise: Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — both flags become pending, the second stays pending, and its behavior matches the console’s interrupt rule.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Interrupts appear at the documented guest cycles | Mask one interrupt source. | Trigger two sources. The unmasked one remains serviceable. |
| If the first tick is off by one | Trace reload and decrement order. | Inspect cycles around an explicit reload. |
| The unmasked one remains serviceable | Resolve simultaneous requests. | Assert two pending flags. Priority matches the fictional spec. |
| Priority matches the fictional spec | Read and clear timer state. | Repeat register reads. Side effects match the documented semantics. |
| Side effects match the documented semantics | Save between ticks. | Compare the next interrupt sequence after restoration. |
| The turn-five check passes | Can simultaneous timer flags stay separate? | Expire two timers on one tick. Both flags become pending. |
| Both flags become pending | Now I’d like to acknowledge only the first. | Acknowledge only the first. The second stays pending. |
| If the turn-six result differs | Can we trace what happens when we expire two timers on one tick? I expected this result — both flags become pending. | Capture the failing case, then repeat it once after the change. Confirm that both flags become pending. |
| The second stays pending | Now help me mask the second before servicing. | Mask the second before servicing. Its behavior matches the console’s interrupt rule. |
| Its behavior matches the console’s interrupt rule | Can we keep the turn-three example working when we mask the second before servicing? Give me a repeatable check for both. | On the earlier fixture, repeat the turn-three check. Assert two pending flags. Priority matches the fictional spec. Then use the newer fixture to mask the second before servicing and confirm that its behavior matches the console’s interrupt rule. |
| Both the earlier workflow and the turn-eight case pass | Show both timer flags before and after acknowledging just one. | Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — both flags become pending, the second stays pending, and its behavior matches the console’s interrupt rule. |

### S7 — Tile and sprite rendering (add)

**Turn-1 intent:** Help bring a homebrew artist’s layered scene to the screen.

**Fixtures:** Overlap two colored sprites.

**Hidden checks:** The front sprite follows the declared priority. Final exercise: Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — the documented priority selects the visible pixel, the rear pixel shows, and transparency follows its flipped coordinates.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| The front sprite follows the declared priority | Flip a sprite around its anchor. | Inspect corner markers. The anchor remains fixed. |
| If transparent pixels hide the background | Show indexed color and transparency per pixel. | Compare a transparent and opaque cell in one sprite. |
| The anchor remains fixed | Enforce a scan-line sprite limit. | Add one excess sprite. Overflow follows the documented order. |
| Overflow follows the documented order | Scroll the background across a tile boundary. | Compare edge pixels. Adjacent tiles join correctly. |
| Adjacent tiles join correctly | Export a reference frame. | Match its hash to a hand-constructed test scene. |
| The turn-five check passes | Let me inspect overlapping sprite priorities. | Overlap two numbered sprites. The documented priority selects the visible pixel. |
| The documented priority selects the visible pixel | What happens if we make the front pixel transparent? | Make the front pixel transparent. The rear pixel shows. |
| If the turn-six result differs | Can we trace what happens when we overlap two numbered sprites? I expected this result — the documented priority selects the visible pixel. | Keep the original input and rerun the smallest failing step after the repair. Confirm that the documented priority selects the visible pixel. |
| The rear pixel shows | Can we flip the front sprite? | Flip the front sprite. Transparency follows its flipped coordinates. |
| Transparency follows its flipped coordinates | Let’s keep a regression for the turn-four change alongside this case. It should catch a change where we flip the front sprite and lose the expected result. | On the earlier fixture, repeat the turn-four check. Compare edge pixels. Adjacent tiles join correctly. Then use the newer fixture to flip the front sprite and confirm that transparency follows its flipped coordinates. |
| Both the earlier workflow and the turn-eight case pass | Give me a sprite overlap test with the transparent pixel marked. | Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — the documented priority selects the visible pixel, the rear pixel shows, and transparency follows its flipped coordinates. |

### S8 — Audio synthesis (add)

**Turn-1 intent:** Let me hear the console’s sound channels independently.

**Fixtures:** Enable one square-wave channel.

**Hidden checks:** Measured pitch matches its guest registers. Final exercise: Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — both periods are measurable, the other keeps its frequency, and the active channel keeps its phase.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Measured pitch matches its guest registers | Mix a second voice. | Inspect the spectrum. Both tones are identifiable. |
| If pitch changes with host output rate | Show guest ticks per waveform period. | Render at two host rates and compare frequency. |
| Both tones are identifiable | Model envelope steps. | Record amplitude over time. Step positions follow the register settings. |
| Step positions follow the register settings | Mute a channel for inspection. | Unmute later. Guest phase has continued as documented. |
| Guest phase has continued as documented | Replay an audio test cartridge. | Compare deterministic guest samples before host conversion. |
| The turn-five check passes | Can two audio channels keep independent pitch? | Mix two square tones. Both periods are measurable. |
| Both periods are measurable | Help me mute one channel. | Mute one channel. The other keeps its frequency. |
| If the turn-six result differs | Can we trace what happens when we mix two square tones? I expected this result — both periods are measurable. | Record the discrepancy and retry the same steps after the fix. Confirm that both periods are measurable. |
| The other keeps its frequency | Next I want to reset only the muted oscillator. | Reset only the muted oscillator. The active channel keeps its phase. |
| The active channel keeps its phase | Can we compare the turn-five example with what happens when we reset only the muted oscillator? I want to be able to repeat both on the next build. | On the earlier fixture, repeat the turn-five check. Compare deterministic guest samples before host conversion. Then use the newer fixture to reset only the muted oscillator and confirm that the active channel keeps its phase. |
| Both the earlier workflow and the turn-eight case pass | Make a two-channel test tone with each oscillator’s measured period. | Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — both periods are measurable, the other keeps its frequency, and the active channel keeps its phase. |

### S9 — Controller peripherals (add)

**Turn-1 intent:** Help me test a cartridge that uses more than a single basic controller.

**Fixtures:** Connect two simulated pads.

**Hidden checks:** Each port reports its own buttons. Final exercise: Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — both bits remain set, only its bit clears, and the port returns its declared idle state.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Each port reports its own buttons | Test simultaneous presses. | Record two buttons at one tick. Both bits reach the cartridge. |
| If both ports mirror one pad | Trace the input device assigned to each port. | Send opposite directions and compare guest reads. |
| Both bits reach the cartridge | Add a pointer fixture. | Aim at three screen landmarks. Coordinates follow the displayed orientation. |
| Coordinates follow the displayed orientation | Disconnect during a read. | Inspect guest values. The documented unplug state appears. |
| The documented unplug state appears | Save a controller recording. | Replay from reset and compare input latches. |
| The turn-five check passes | Can the homebrew controller report held buttons? | Hold two buttons across repeated polls. Both bits remain set. |
| Both bits remain set | Can we release one between polls? | Release one between polls. Only its bit clears. |
| If the turn-six result differs | Can we trace what happens when we hold two buttons across repeated polls? I expected this result — both bits remain set. | Repeat the turn-six test from its starting state. Confirm that both bits remain set. |
| Only its bit clears | I’d also like to unplug the simulated controller. | Unplug the simulated controller. The port returns its declared idle state. |
| The port returns its declared idle state | Can we keep a regression case for what happens when we unplug the simulated controller? I’d like it exercised alongside the opening example. | On the earlier fixture, repeat the turn-one check. Connect two simulated pads. Each port reports its own buttons. Then use the newer fixture to unplug the simulated controller and confirm that the port returns its declared idle state. |
| Both the earlier workflow and the turn-eight case pass | Give me a poll trace covering hold, release and disconnect. | Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — both bits remain set, only its bit clears, and the port returns its declared idle state. |

### S10 — Compatibility regression runner (reliability)

**Turn-1 intent:** Help me tell which cartridges changed behavior after a core edit.

**Fixtures:** Run small self-authored test cartridges.

**Hidden checks:** Each has an individually attributable result. Final exercise: Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — matching frame hashes are recorded, the report names that first difference, and the same frame difference is reported.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Each has an individually attributable result | Group tests by subsystem. | Select graphics only. Unrelated cartridges are excluded. |
| If failures only show a final hash | Identify the first differing checkpoint. | Compare CPU, memory and frame samples at the earliest mismatch. |
| Unrelated cartridges are excluded | Pin known spec variants. | Run both modes. Expected differences are recorded separately. |
| Expected differences are recorded separately | Reproduce a slow failure. | Start at its last valid checkpoint. The mismatch recurs. |
| The mismatch recurs | Publish a test report with the build. | Match fixture versions, guest cycles and outcome hashes. |
| The turn-five check passes | Can the suite find the first visibly wrong frame? | Run a reference cartridge with numbered frames. Matching frame hashes are recorded. |
| Matching frame hashes are recorded | Now I’d like to alter one expected frame in the fixture. | Alter one expected frame in the fixture. The report names that first difference. |
| If the turn-six result differs | Can we trace what happens when we run a reference cartridge with numbered frames? I expected this result — matching frame hashes are recorded. | Capture the failing case, then repeat it once after the change. Confirm that matching frame hashes are recorded. |
| The report names that first difference | Now help me rerun just that cartridge. | Rerun just that cartridge. The same frame difference is reported. |
| The same frame difference is reported | Can we keep the turn-three example working when we rerun just that cartridge? Give me a repeatable check for both. | On the earlier fixture, repeat the turn-three check. Run both modes. Expected differences are recorded separately. Then use the newer fixture to rerun just that cartridge and confirm that the same frame difference is reported. |
| Both the earlier workflow and the turn-eight case pass | Give me a regression report identifying the first mismatched frame. | Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — matching frame hashes are recorded, the report names that first difference, and the same frame difference is reported. |

[Source idea](https://github.com/ParichayMago/ink-project-ideas/blob/main/large-projects/systems.md#35-homebrew-console-emulator)
