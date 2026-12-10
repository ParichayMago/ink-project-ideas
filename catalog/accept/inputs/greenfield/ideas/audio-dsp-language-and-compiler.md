# audio-dsp-language-and-compiler — Audio DSP language and compiler

## Persona

Dsp engineer who tests changes on a small, repeatable example before asking for more.

## Stack

- Language: C++
- Build: cmake -S . -B build && cmake --build build
- Test: ctest --test-dir build --output-on-failure
- Marker: CMakeLists.txt
- Starter: Start with a CMake C++ executable and a CTest smoke test that prints the project name and a local smoke check.

## Product thinking

I work as a DSP engineer and need this tool for my local workflow. An instrument developer writes signal-processing programs and hears changes while notes are playing. Sample-rate semantics, stateful feedback, code generation, real-time allocation, and hot reload constrain the language.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Language and evaluator** (add) | Let me describe a little oscillator and hear what the program means. | Compare frequency and the first output samples against a small numerical reference. Final exercise: Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — output amplitude halves, finite input renders silence, and output matches the original sample values. | Evaluate a known sinusoid and a one-sample delay. | See S1 | None new |
| 2 | **Signal graphs and modules** (add) | Let me reuse a small filter inside a larger instrument. | Inspect both output buffers and verify only the excited copy responds. Final exercise: Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — only its output rings, later input excites the other instance, and the other retains its pending tail. | Instantiate two copies with independent state and feed an impulse to one. | See S2 | None new |
| 3 | **Compiler backend** (add) | Make a larger patch run efficiently while keeping the sound I designed. | Compile the same stateful filter and compare output with the interpreter on impulses, silence, and several block sizes. Final exercise: Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — samples agree within stated precision, output length and event order stay fixed, and evaluated and compiled results still agree. | Compile the same stateful filter and compare output with the interpreter on impulses, silence, and several block sizes. | See S3 | None new |
| 4 | **Control events** (add) | I want notes and automation to arrive at the sample where I put them. | Compare the intended event offsets with the first changed samples in the rendered block. Final exercise: Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — each starts at its own sample, the declared tie order determines the result, and output samples stay equivalent. | Schedule a note and gain event inside the same audio block. | See S4 | None new |
| 5 | **Live replacement** (add) | I want to edit a filter during a sustained note. | Inspect continuity, then introduce a compile error and verify the previous patch keeps running. Final exercise: Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — the tail continues under the stated migration rule, the migration decision is reported, and the host remains able to produce valid audio. | Hot-reload a compatible change while recording output. | See S5 | None new |
| 6 | **Spectral processing** (add) | Let me describe a frequency-domain effect in my patch language. | The reconstructed tone retains frequency and level. Final exercise: Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — its strongest bin matches the tone, energy spreads across neighboring bins, and the measured sidelobes change with the window. | Pass a tone through an identity spectral patch. | See S6 | None new |
| 7 | **Polyphonic voice allocation** (add) | Let me play chords through a patch written for one note. | Three independent pitch states sound. Final exercise: Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — both note IDs are active, the freed voice serves the third note, and the newer note keeps sounding. | Trigger three distinct notes. | See S7 | None new |
| 8 | **Patch diagnostics** (add) | Help me understand a patch that suddenly starts producing unusable output. | The first invalid numeric node and time are reported. Final exercise: Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — the affected node and channel are named, the neighboring channel remains healthy, and the same block renders without the diagnostic. | Feed a known bad parameter. | See S8 | None new |
| 9 | **Native host integration** (add) | Help a musician use a compiled patch from a desktop audio host. | Audio passes with declared channels and rate. Final exercise: Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — exactly those frames are written, no stale tail samples leak from unused storage, and the reported patch rate matches the host. | Load a minimal patch in a test host. | See S9 | None new |
| 10 | **Patch library evolution** (add) | Help me distribute patches and revise them without breaking older music. | A clean installation renders its reference tone. Final exercise: Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — its mapped value is visible, the documented default applies, and reopening preserves the mapped value. | Package a patch with a module dependency. | See S10 | None new |

## Session plans

### S1 — Language and evaluator (add)

**Turn-1 intent:** Let me describe a little oscillator and hear what the program means.

**Fixtures:** Evaluate a known sinusoid and a one-sample delay.

**Hidden checks:** Compare frequency and the first output samples against a small numerical reference. Final exercise: Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — output amplitude halves, finite input renders silence, and output matches the original sample values.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Let me hear a parameter change in a running oscillator. | Check measured frequency before and after a pitch change. |
| If the note changes pitch with block size | Keep oscillator state continuous across block boundaries. | Compare frequency and phase across two block-size choices. |
| Pitch responds correctly to a parameter edit | Make a feedback path’s delay understandable. | Send an impulse and locate echoes at known sample offsets. |
| A feedback delay is measurable | Point to the expression that has an invalid channel count. | Connect mono and stereo under an unsupported operation. |
| Invalid channel counts point to the expression | Reopen a patch with the same starting state. | Compare the first block of a deterministic oscillator. |
| The turn-five check passes | Can I audition a literal gain change? | Halve a constant-gain patch. Output amplitude halves. |
| Output amplitude halves | What happens if we set gain to zero? | Set gain to zero. Finite input renders silence. |
| If the turn-six result differs | Can we trace what happens when we halve a constant-gain patch? I expected this result — output amplitude halves. | Keep the original input and rerun the smallest failing step after the repair. Confirm that output amplitude halves. |
| Finite input renders silence | Can we restore unity? | Restore unity. Output matches the original sample values. |
| Output matches the original sample values | Let’s keep a regression for the turn-four change alongside this case. It should catch a change where we restore unity and lose the expected result. | On the earlier fixture, repeat the turn-four check. Connect mono and stereo under an unsupported operation. Then use the newer fixture to restore unity and confirm that output matches the original sample values. |
| Both the earlier workflow and the turn-eight case pass | Give me a three-level gain patch with known reference samples. | Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — output amplitude halves, finite input renders silence, and output matches the original sample values. |

### S2 — Signal graphs and modules (add)

**Turn-1 intent:** Let me reuse a small filter inside a larger instrument.

**Fixtures:** Instantiate two copies with independent state and feed an impulse to one.

**Hidden checks:** Inspect both output buffers and verify only the excited copy responds. Final exercise: Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — only its output rings, later input excites the other instance, and the other retains its pending tail.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Give each copy its own controls. | Change cutoff in one and compare both outputs. |
| If one filter hears the other instance’s impulse | Keep module state private to its instance. | Excite one copy and check silence in the other. |
| Both filter copies have independent state | Explain a feedback loop with no delay. | Form an algebraic cycle and inspect the source locations. |
| The invalid cycle has a useful explanation | Keep module names clear through nesting. | Inspect a parameter in two identically named child instances. |
| Nested instance names are distinguishable | Save the graph and render the impulse again. | Compare sample count, channel order and both impulse responses. |
| The turn-five check passes | Can two patch instances keep independent delay memory? | Feed an impulse to one delay instance. Only its output rings. |
| Only its output rings | Help me swap input connections. | Swap input connections. Later input excites the other instance. |
| If the turn-six result differs | Can we trace what happens when we feed an impulse to one delay instance? I expected this result — only its output rings. | Record the discrepancy and retry the same steps after the fix. Confirm that only its output rings. |
| Later input excites the other instance | Next I want to clear one instance. | Clear one instance. The other retains its pending tail. |
| The other retains its pending tail | Can we compare the turn-five example with what happens when we clear one instance? I want to be able to repeat both on the next build. | On the earlier fixture, repeat the turn-five check. Compare sample count, channel order and both impulse responses. Then use the newer fixture to clear one instance and confirm that the other retains its pending tail. |
| Both the earlier workflow and the turn-eight case pass | Show which delay instance owns each impulse tail. | Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — only its output rings, later input excites the other instance, and the other retains its pending tail. |

### S3 — Compiler backend (add)

**Turn-1 intent:** Make a larger patch run efficiently while keeping the sound I designed.

**Fixtures:** Compile the same stateful filter and compare output with the interpreter on impulses, silence, and several block sizes.

**Hidden checks:** Compile the same stateful filter and compare output with the interpreter on impulses, silence, and several block sizes. Final exercise: Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — samples agree within stated precision, output length and event order stay fixed, and evaluated and compiled results still agree.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Show where interpreted and compiled outputs first disagree. | Compare a fixed input stream sample by sample. |
| If compiled output has an extra sample of delay | Align the evaluator and compiler on the first impulse. | Compare the first differing sample across several block sizes. |
| The first differing sample can be localized | Keep state across odd block sizes. | Render the same filter in blocks of 1, 63 and 256. |
| Different block boundaries preserve state | Make optimizations individually comparable. | Toggle one optimization and inspect timing and numerical tolerance. |
| One optimization can be measured in isolation | Export a standalone offline render. | Reopen its output and compare rate, duration and waveform with the evaluator. |
| The turn-five check passes | Can I compare compiler output with the evaluator? | Render a fixed impulse through both paths. Samples agree within stated precision. |
| Samples agree within stated precision | Can we change block size? | Change block size. Output length and event order stay fixed. |
| If the turn-six result differs | Can we trace what happens when we render a fixed impulse through both paths? I expected this result — samples agree within stated precision. | Repeat the turn-six test from its starting state. Confirm that samples agree within stated precision. |
| Output length and event order stay fixed | I’d also like to add a constant-foldable expression. | Add a constant-foldable expression. Evaluated and compiled results still agree. |
| Evaluated and compiled results still agree | Can we keep a regression case for what happens when we add a constant-foldable expression? I’d like it exercised alongside the opening example. | On the earlier fixture, repeat the turn-one check. Compile the same stateful filter and compare output with the interpreter on impulses, silence, and several block sizes. Then use the newer fixture to add a constant-foldable expression and confirm that evaluated and compiled results still agree. |
| Both the earlier workflow and the turn-eight case pass | Give me an evaluator and compiler sample comparison at two block sizes. | Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — samples agree within stated precision, output length and event order stay fixed, and evaluated and compiled results still agree. |

### S4 — Control events (add)

**Turn-1 intent:** I want notes and automation to arrive at the sample where I put them.

**Fixtures:** Schedule a note and gain event inside the same audio block.

**Hidden checks:** Compare the intended event offsets with the first changed samples in the rendered block. Final exercise: Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — each starts at its own sample, the declared tie order determines the result, and output samples stay equivalent.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Define what happens to equal-time events. | Reverse their insertion order and inspect documented ordering. |
| If automation moves to a block edge | Honor the scheduled offset inside that block. | Place an event halfway through a block and inspect the actual change sample. |
| Equal-time event ordering is clear | Let me ramp a parameter instead of stepping it. | Observe adjacent samples through the transition. |
| Ramps behave differently from steps | Keep late events visible when they miss a deadline. | Inject one late event and inspect the reported timing. |
| Late events remain observable | Repeat the phrase at another block size. | Compare note onsets and automation boundaries in samples. |
| The turn-five check passes | Let me place two events inside one audio block. | Schedule two gain steps at distinct offsets. Each starts at its own sample. |
| Each starts at its own sample | Now I’d like to place both at the same offset. | Place both at the same offset. The declared tie order determines the result. |
| If the turn-six result differs | Can we trace what happens when we schedule two gain steps at distinct offsets? I expected this result — each starts at its own sample. | Capture the failing case, then repeat it once after the change. Confirm that each starts at its own sample. |
| The declared tie order determines the result | Now help me split the audio block between events. | Split the audio block between events. Output samples stay equivalent. |
| Output samples stay equivalent | Can we keep the turn-three example working when we split the audio block between events? Give me a repeatable check for both. | On the earlier fixture, repeat the turn-three check. Observe adjacent samples through the transition. Then use the newer fixture to split the audio block between events and confirm that output samples stay equivalent. |
| Both the earlier workflow and the turn-eight case pass | Mark the event sample positions before and after splitting the block. | Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — each starts at its own sample, the declared tie order determines the result, and output samples stay equivalent. |

### S5 — Live replacement (add)

**Turn-1 intent:** I want to edit a filter during a sustained note.

**Fixtures:** Hot-reload a compatible change while recording output.

**Hidden checks:** Inspect continuity, then introduce a compile error and verify the previous patch keeps running. Final exercise: Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — the tail continues under the stated migration rule, the migration decision is reported, and the host remains able to produce valid audio.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Keep the old patch sounding through a compile error. | Introduce an incomplete expression while recording output. |
| If a failed edit silences the running patch | Keep the last successfully compiled patch active. | Record through a syntax error and the following corrected edit. |
| An invalid edit leaves audio running | Tell me which state can carry into a replacement. | Rename or resize a delay and inspect the migration result. |
| State migration is understandable | Make the transition between two valid patches audible on demand. | Compare hard switch and fade on a sustained tone. |
| The switch between valid patches sounds intentional | Replay a saved edit sequence offline. | Check continuity, sample count and recovery after the failing edit. |
| The turn-five check passes | Can a replacement preserve a ringing delay? | Reload a compatible patch during a tail. The tail continues under the stated migration rule. |
| The tail continues under the stated migration rule | What happens if we change the delay state shape? | Change the delay state shape. The migration decision is reported. |
| If the turn-six result differs | Can we trace what happens when we reload a compatible patch during a tail? I expected this result — the tail continues under the stated migration rule. | Keep the original input and rerun the smallest failing step after the repair. Confirm that the tail continues under the stated migration rule. |
| The migration decision is reported | Can we reload the original patch again? | Reload the original patch again. The host remains able to produce valid audio. |
| The host remains able to produce valid audio | Let’s keep a regression for the turn-four change alongside this case. It should catch a change where we reload the original patch again and lose the expected result. | On the earlier fixture, repeat the turn-four check. Compare hard switch and fade on a sustained tone. Then use the newer fixture to reload the original patch again and confirm that the host remains able to produce valid audio. |
| Both the earlier workflow and the turn-eight case pass | Give me an audio trace across a compatible and incompatible reload. | Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — the tail continues under the stated migration rule, the migration decision is reported, and the host remains able to produce valid audio. |

### S6 — Spectral processing (add)

**Turn-1 intent:** Let me describe a frequency-domain effect in my patch language.

**Fixtures:** Pass a tone through an identity spectral patch.

**Hidden checks:** The reconstructed tone retains frequency and level. Final exercise: Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — its strongest bin matches the tone, energy spreads across neighboring bins, and the measured sidelobes change with the window.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| The reconstructed tone retains frequency and level | Isolate a frequency band. | Mix two known tones. Only the selected band remains. |
| If the output pulses at frame boundaries | Show window overlap and normalization. | Compare an impulse near two neighboring block boundaries. |
| Only the selected band remains | Change transform size. | Inspect latency and resolution. Both changes are reported. |
| Both changes are reported | Process two channels independently. | Use different channel tones. No unintended crossfeed appears. |
| No unintended crossfeed appears | Render an identity round-trip. | Measure reconstruction error and delay on a deterministic sweep. |
| The turn-five check passes | Can I inspect spectral leakage. | Analyze a bin-centered sine. Its strongest bin matches the tone. |
| Its strongest bin matches the tone | Help me shift the tone half a bin. | Shift the tone half a bin. Energy spreads across neighboring bins. |
| If the turn-six result differs | Can we trace what happens when we analyze a bin-centered sine? I expected this result — its strongest bin matches the tone. | Record the discrepancy and retry the same steps after the fix. Confirm that its strongest bin matches the tone. |
| Energy spreads across neighboring bins | Next I want to change the window. | Change the window. The measured sidelobes change with the window. |
| The measured sidelobes change with the window | Can we compare the turn-five example with what happens when we change the window? I want to be able to repeat both on the next build. | On the earlier fixture, repeat the turn-five check. Measure reconstruction error and delay on a deterministic sweep. Then use the newer fixture to change the window and confirm that the measured sidelobes change with the window. |
| Both the earlier workflow and the turn-eight case pass | Prepare two windowed spectra with the input tone and bin centers marked. | Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — its strongest bin matches the tone, energy spreads across neighboring bins, and the measured sidelobes change with the window. |

### S7 — Polyphonic voice allocation (add)

**Turn-1 intent:** Let me play chords through a patch written for one note.

**Fixtures:** Trigger three distinct notes.

**Hidden checks:** Three independent pitch states sound. Final exercise: Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — both note IDs are active, the freed voice serves the third note, and the newer note keeps sounding.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Three independent pitch states sound | Repeat a pitch before releasing it. | Inspect voice assignments. Both note lifetimes follow the declared policy. |
| If releasing one note silences the whole chord | Trace note identity to voice ownership. | Release the middle pitch and inspect the remaining outputs. |
| Both note lifetimes follow the declared policy | Give this patch a fixed voice budget. | Exceed the limit. The stolen voice is identifiable. |
| The stolen voice is identifiable | Keep release tails audible. | Release the chord. Each envelope finishes predictably. |
| Each envelope finishes predictably | Replay a MIDI fixture. | Compare allocations and rendered onset positions. |
| The turn-five check passes | Let me reuse a voice after note release. | Fill a two-voice patch. Both note IDs are active. |
| Both note IDs are active | Can we release one note before playing a third? | Release one note before playing a third. The freed voice serves the third note. |
| If the turn-six result differs | Can we trace what happens when we fill a two-voice patch? I expected this result — both note IDs are active. | Repeat the turn-six test from its starting state. Confirm that both note IDs are active. |
| The freed voice serves the third note | I’d also like to send the old note’s final release. | Send the old note’s final release. The newer note keeps sounding. |
| The newer note keeps sounding | Can we keep a regression case for what happens when we send the old note’s final release? I’d like it exercised alongside the opening example. | On the earlier fixture, repeat the turn-one check. Trigger three distinct notes. Three independent pitch states sound. Then use the newer fixture to send the old note’s final release and confirm that the newer note keeps sounding. |
| Both the earlier workflow and the turn-eight case pass | Show the note-to-voice assignment as the released voice is reused. | Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — both note IDs are active, the freed voice serves the third note, and the newer note keeps sounding. |

### S8 — Patch diagnostics (add)

**Turn-1 intent:** Help me understand a patch that suddenly starts producing unusable output.

**Fixtures:** Feed a known bad parameter.

**Hidden checks:** The first invalid numeric node and time are reported. Final exercise: Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — the affected node and channel are named, the neighboring channel remains healthy, and the same block renders without the diagnostic.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| The first invalid numeric node and time are reported | Watch a signal without changing its sound. | Add a probe. Output samples remain unchanged. |
| If every downstream node is blamed | Locate the earliest invalid operation. | Compare a clean oscillator with one invalid control expression. |
| Output samples remain unchanged | Limit visualization overhead. | Reduce the probe rate. Audio continues with bounded work. |
| Audio continues with bounded work | Trace clipped peaks to their inputs. | Sum two signals. The first clipped sample is attributable. |
| The first clipped sample is attributable | Export a short diagnostic trace. | Reproduce the numeric fault from its captured controls. |
| The turn-five check passes | Can diagnostics identify the bad channel? | Feed a nonfinite value into one channel. The affected node and channel are named. |
| The affected node and channel are named | Now I’d like to bypass that input. | Bypass that input. The neighboring channel remains healthy. |
| If the turn-six result differs | Can we trace what happens when we feed a nonfinite value into one channel? I expected this result — the affected node and channel are named. | Capture the failing case, then repeat it once after the change. Confirm that the affected node and channel are named. |
| The neighboring channel remains healthy | Now help me restore a finite value. | Restore a finite value. The same block renders without the diagnostic. |
| The same block renders without the diagnostic | Can we keep the turn-three example working when we restore a finite value? Give me a repeatable check for both. | On the earlier fixture, repeat the turn-three check. Reduce the probe rate. Audio continues with bounded work. Then use the newer fixture to restore a finite value and confirm that the same block renders without the diagnostic. |
| Both the earlier workflow and the turn-eight case pass | Give me the first affected channel and the clean block after repair. | Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — the affected node and channel are named, the neighboring channel remains healthy, and the same block renders without the diagnostic. |

### S9 — Native host integration (add)

**Turn-1 intent:** Help a musician use a compiled patch from a desktop audio host.

**Fixtures:** Load a minimal patch in a test host.

**Hidden checks:** Audio passes with declared channels and rate. Final exercise: Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — exactly those frames are written, no stale tail samples leak from unused storage, and the reported patch rate matches the host.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Audio passes with declared channels and rate | Expose named parameters. | Automate one control. Its unit and range match the patch. |
| If the first block is silent unexpectedly | Inspect initialization and latency reporting. | Compare the host’s first impulse with standalone rendering. |
| Its unit and range match the patch | Save host session state. | Reopen. The patch and settings are restored. |
| The patch and settings are restored | Change the device sample rate. | Replay a reference tone. Pitch remains correct. |
| Pitch remains correct | Test two simultaneous instances. | Compare independent states through a saved session. |
| The turn-five check passes | Can a host process a short final block? | Send fewer frames than the usual block size. Exactly those frames are written. |
| Exactly those frames are written | What happens if we follow it with a full silent block? | Follow it with a full silent block. No stale tail samples leak from unused storage. |
| If the turn-six result differs | Can we trace what happens when we send fewer frames than the usual block size? I expected this result — exactly those frames are written. | Keep the original input and rerun the smallest failing step after the repair. Confirm that exactly those frames are written. |
| No stale tail samples leak from unused storage | Can we change sample rate between sessions? | Change sample rate between sessions. The reported patch rate matches the host. |
| The reported patch rate matches the host | Let’s keep a regression for the turn-four change alongside this case. It should catch a change where we change sample rate between sessions and lose the expected result. | On the earlier fixture, repeat the turn-four check. Replay a reference tone. Pitch remains correct. Then use the newer fixture to change sample rate between sessions and confirm that the reported patch rate matches the host. |
| Both the earlier workflow and the turn-eight case pass | Give me a host fixture with a short final block and a following silent block. | Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — exactly those frames are written, no stale tail samples leak from unused storage, and the reported patch rate matches the host. |

### S10 — Patch library evolution (add)

**Turn-1 intent:** Help me distribute patches and revise them without breaking older music.

**Fixtures:** Package a patch with a module dependency.

**Hidden checks:** A clean installation renders its reference tone. Final exercise: Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — its mapped value is visible, the documented default applies, and reopening preserves the mapped value.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| A clean installation renders its reference tone | Introduce a compatible control. | Open an older preset. Existing values survive. |
| If the wrong module revision loads | Show the resolved module identities. | Install two revisions and inspect the recorded dependency. |
| Existing values survive | Deprecate a parameter visibly. | Load its older name. Migration is reported. |
| Migration is reported | Compare two library releases. | Render the same fixture. Intentional sound differences are attributable. |
| Intentional sound differences are attributable | Restore the older release. | Reload its locked dependency set and compare the output. |
| The turn-five check passes | Can I migrate a renamed patch parameter? | Load a preset using the old parameter name. Its mapped value is visible. |
| Its mapped value is visible | Help me load a preset missing the field. | Load a preset missing the field. The documented default applies. |
| If the turn-six result differs | Can we trace what happens when we load a preset using the old parameter name? I expected this result — its mapped value is visible. | Record the discrepancy and retry the same steps after the fix. Confirm that its mapped value is visible. |
| The documented default applies | Next I want to resave the migrated preset. | Resave the migrated preset. Reopening preserves the mapped value. |
| Reopening preserves the mapped value | Can we compare the turn-five example with what happens when we resave the migrated preset? I want to be able to repeat both on the next build. | On the earlier fixture, repeat the turn-five check. Reload its locked dependency set and compare the output. Then use the newer fixture to resave the migrated preset and confirm that reopening preserves the mapped value. |
| Both the earlier workflow and the turn-eight case pass | Prepare a migrated preset with the old and new parameter names identified. | Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — its mapped value is visible, the documented default applies, and reopening preserves the mapped value. |

[Source idea](https://github.com/ParichayMago/ink-project-ideas/blob/main/large-projects/systems.md#33-audio-dsp-language-and-compiler)
