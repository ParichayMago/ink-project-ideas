# digital-logic-simulator-and-waveform-viewer — Digital logic simulator and waveform viewer

## Persona

Digital systems instructor who tests changes on a small, repeatable example before asking for more.

## Stack

- Language: Rust
- Build: cargo build --offline
- Test: cargo test --offline
- Marker: Cargo.toml
- Starter: Start with a Cargo binary with src/main.rs that prints the project name and a local smoke check.

## Product thinking

I work as a digital systems instructor and need this tool for my local workflow. A student builds clocked circuits and traces a wrong output back through logic. Event scheduling, four-state values, simultaneous updates, and hierarchical tracing demand precise semantics.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Combinational logic** (add) | Let me wire up a small adder and inspect its signals. | Leave an input undriven and inspect the documented unknown state. Final exercise: Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — only unequal pairs read high, output stays low for both stable levels, and output stays high for both stable levels. | Enumerate every pair of two-bit inputs against integer addition. | See S1 | None new |
| 2 | **Reusable circuit blocks** (add) | I want to build a larger circuit out of parts I already understand. | Try a carry from the low bit into the high bit and inspect the two instances separately. Final exercise: Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — existing wires retain their logical connections, its pin labels match the definition, and an existing wire still drives its intended signal. | Place two instances of a one-bit adder and check carry propagation. | See S2 | None new |
| 3 | **Clocked logic** (add) | I need to see what registers sampled on the same edge. | Verify a value takes two active edges to traverse them regardless of component construction order. Final exercise: Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — the register takes its reset value, stored output stays reset, and the next edge captures data. | Connect two registers in series. | See S3 | None new |
| 4 | **Testbench stimuli** (add) | I need a short repeatable test for this counter. | Compare the last count and the number of clock edges with the scripted values. Final exercise: Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — the trace has four rising edges, every edge shifts by one tick, and the first three keep their timings. | Drive reset and a known number of clock pulses from a saved sequence. | See S4 | None new |
| 5 | **Trace debugging** (add) | Help me find the first cycle where this counter diverges. | Check the first mismatching timestamp and hierarchical signal name. Final exercise: Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — the first unequal tick is marked, the mismatch moves or clears, and both values agree there. | Reset on a known edge, compare against an expected trace, and export/reopen the waveform. | See S5 | None new |
| 6 | **Propagation delays** (add) | Help me see whether a short pulse actually reaches the output. | Output transitions appear at the specified times. Final exercise: Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — the trace follows the stated delay model, a settled output transition appears, and only the affected edge timing changes. | Drive a gate with a known delay. | See S6 | None new |
| 7 | **Shared buses** (add) | Help several simulated devices take turns on one bus. | Its value appears on the wire. Final exercise: Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — the trace marks contention, the remaining driver sets the level, and the bus enters its undriven state. | Enable one tri-state driver. | See S7 | None new |
| 8 | **Memory components** (add) | Let me build and inspect a tiny working memory. | Subsequent reads return their corresponding values. Final exercise: Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — both bytes read back, the other byte stays intact, and the original word retains its masked update. | Write two different addresses. | See S8 | None new |
| 9 | **Multiple clock domains** (add) | Help me reason about a request crossing two simulated clock domains. | Their edge times follow independent sequences. Final exercise: Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — their rising edges coincide every fifteen ticks, coincidence ticks shift predictably, and the other counter continues. | Run unrelated periodic clocks. | See S9 | None new |
| 10 | **Assertions and coverage** (add) | Help me see what my digital design’s tests have missed. | A seeded double grant gives one counterexample. Final exercise: Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — the trigger count is zero, coverage increments once, and the failure names its triggering cycle. | Assert that grants are mutually exclusive. | See S10 | None new |

## Session plans

### S1 — Combinational logic (add)

**Turn-1 intent:** Let me wire up a small adder and inspect its signals.

**Fixtures:** Enumerate every pair of two-bit inputs against integer addition.

**Hidden checks:** Leave an input undriven and inspect the documented unknown state. Final exercise: Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — only unequal pairs read high, output stays low for both stable levels, and output stays high for both stable levels.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Inspect the carry from a single addition. | Compare low and high bits with the truth table. |
| If one adder row is wrong | Follow the bad carry through a single input combination. | Inspect intermediate bits and compare with the hand-calculated sum. |
| The carry can be traced | Let an input float without silently becoming zero. | Inspect the propagated four-state value. |
| Undriven inputs propagate the declared unknown state | Show me a bus in binary and hexadecimal. | Compare values at boundary 0111 to 1000. |
| The bus representation is unambiguous | Save and reload the adder. | Re-run every input combination. |
| The turn-five check passes | Can I compare a gate against a small truth table? | Enumerate both inputs of XOR. Only unequal pairs read high. |
| Only unequal pairs read high | Can we tie both inputs together? | Tie both inputs together. Output stays low for both stable levels. |
| If the turn-six result differs | Can we trace what happens when we enumerate both inputs of XOR? I expected this result — only unequal pairs read high. | Repeat the turn-six test from its starting state. Confirm that only unequal pairs read high. |
| Output stays low for both stable levels | I’d also like to invert one tied input. | Invert one tied input. Output stays high for both stable levels. |
| Output stays high for both stable levels | Can we keep a regression case for what happens when we invert one tied input? I’d like it exercised alongside the opening example. | On the earlier fixture, repeat the turn-one check. Enumerate every pair of two-bit inputs against integer addition. Leave an input undriven and inspect the documented unknown state. Then use the newer fixture to invert one tied input and confirm that output stays high for both stable levels. |
| Both the earlier workflow and the turn-eight case pass | Make the XOR result easy to compare against all four input pairs. | Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — only unequal pairs read high, output stays low for both stable levels, and output stays high for both stable levels. |

### S2 — Reusable circuit blocks (add)

**Turn-1 intent:** I want to build a larger circuit out of parts I already understand.

**Fixtures:** Place two instances of a one-bit adder and check carry propagation.

**Hidden checks:** Try a carry from the low bit into the high bit and inspect the two instances separately. Final exercise: Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — existing wires retain their logical connections, its pin labels match the definition, and an existing wire still drives its intended signal.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Rename an internal wire in just the block definition. | Verify both instances retain distinct signal paths. |
| If two block instances share a signal unexpectedly | Trace the hierarchy for that one internal wire. | Drive different input patterns and inspect both instance paths. |
| The renamed wire is visible through its hierarchy | Let me look inside one instance while it runs. | Feed different operands and inspect each local signal. |
| The instances have distinct states | Catch a port-width mismatch during wiring. | Connect a two-bit source to a one-bit port and inspect the indicated range. |
| A port-width error is localized | Reopen a nested circuit. | Compare instance hierarchy and adder truth table. |
| The turn-five check passes | Let me revise a block pin order. | Swap two displayed input pins. Existing wires retain their logical connections. |
| Existing wires retain their logical connections | Now I’d like to instantiate the revised block. | Instantiate the revised block. Its pin labels match the definition. |
| If the turn-six result differs | Can we trace what happens when we swap two displayed input pins? I expected this result — existing wires retain their logical connections. | Capture the failing case, then repeat it once after the change. Confirm that existing wires retain their logical connections. |
| Its pin labels match the definition | Now help me rename one pin. | Rename one pin. An existing wire still drives its intended signal. |
| An existing wire still drives its intended signal | Can we keep the turn-three example working when we rename one pin? Give me a repeatable check for both. | On the earlier fixture, repeat the turn-three check. Feed different operands and inspect each local signal. Then use the newer fixture to rename one pin and confirm that an existing wire still drives its intended signal. |
| Both the earlier workflow and the turn-eight case pass | Give me a pin map before and after the reusable block edit. | Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — existing wires retain their logical connections, its pin labels match the definition, and an existing wire still drives its intended signal. |

### S3 — Clocked logic (add)

**Turn-1 intent:** I need to see what registers sampled on the same edge.

**Fixtures:** Connect two registers in series.

**Hidden checks:** Verify a value takes two active edges to traverse them regardless of component construction order. Final exercise: Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — the register takes its reset value, stored output stays reset, and the next edge captures data.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Let me single-step clock edges. | Compare both register values around one edge. |
| If register order changes the answer | Show what both registers sampled before any outputs updated. | Reverse construction order and compare state at each rising edge. |
| Each clock edge samples the expected values | Make reset timing explicit. | Assert reset between edges and observe the declared reset behavior. |
| The reset semantics are visible | Help me inspect two simultaneous updates. | Reverse construction order and compare their timestamps and state. |
| Event ordering is reproducible | Repeat the clocked run from reset. | Compare traces across ten edges. |
| The turn-five check passes | Can I inspect reset priority? | Assert reset on a rising edge. The register takes its reset value. |
| The register takes its reset value | What happens if we hold reset through a data change? | Hold reset through a data change. Stored output stays reset. |
| If the turn-six result differs | Can we trace what happens when we assert reset on a rising edge? I expected this result — the register takes its reset value. | Keep the original input and rerun the smallest failing step after the repair. Confirm that the register takes its reset value. |
| Stored output stays reset | Can we release reset before the next edge? | Release reset before the next edge. The next edge captures data. |
| The next edge captures data | Let’s keep a regression for the turn-four change alongside this case. It should catch a change where we release reset before the next edge and lose the expected result. | On the earlier fixture, repeat the turn-four check. Reverse construction order and compare their timestamps and state. Then use the newer fixture to release reset before the next edge and confirm that the next edge captures data. |
| Both the earlier workflow and the turn-eight case pass | Save a waveform showing the edge where reset releases. | Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — the register takes its reset value, stored output stays reset, and the next edge captures data. |

### S4 — Testbench stimuli (add)

**Turn-1 intent:** I need a short repeatable test for this counter.

**Fixtures:** Drive reset and a known number of clock pulses from a saved sequence.

**Hidden checks:** Compare the last count and the number of clock edges with the scripted values. Final exercise: Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — the trace has four rising edges, every edge shifts by one tick, and the first three keep their timings.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Let me hold a signal for several cycles. | Count sampled edges during the hold. |
| If a testbench transition lands on the wrong tick | Expose its scheduled time and actual sampling edge. | Use one transition midway between edges and inspect both times. |
| The hold lasts the right cycle count | Compare expected output at a chosen edge. | Introduce one wrong expected bit and locate it. |
| The first wrong bit can be found | Keep asynchronous events between ticks. | Schedule an input halfway through a period and inspect its timestamp. |
| Between-edge events retain their times | Rerun after editing just one stimulus. | Diff signal changes before and after that edit. |
| The turn-five check passes | Let me express a repeated pulse train. | Generate four pulses. The trace has four rising edges. |
| The trace has four rising edges | Help me shift the start one tick. | Shift the start one tick. Every edge shifts by one tick. |
| If the turn-six result differs | Can we trace what happens when we generate four pulses? I expected this result — the trace has four rising edges. | Record the discrepancy and retry the same steps after the fix. Confirm that the trace has four rising edges. |
| Every edge shifts by one tick | Next I want to cancel the last pulse. | Cancel the last pulse. The first three keep their timings. |
| The first three keep their timings | Can we compare the turn-five example with what happens when we cancel the last pulse? I want to be able to repeat both on the next build. | On the earlier fixture, repeat the turn-five check. Diff signal changes before and after that edit. Then use the newer fixture to cancel the last pulse and confirm that the first three keep their timings. |
| Both the earlier workflow and the turn-eight case pass | Give me a stimulus listing with each pulse’s start tick. | Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — the trace has four rising edges, every edge shifts by one tick, and the first three keep their timings. |

### S5 — Trace debugging (add)

**Turn-1 intent:** Help me find the first cycle where this counter diverges.

**Fixtures:** Reset on a known edge, compare against an expected trace, and export/reopen the waveform.

**Hidden checks:** Check the first mismatching timestamp and hierarchical signal name. Final exercise: Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — the first unequal tick is marked, the mismatch moves or clears, and both values agree there.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Jump straight to the first differing cycle. | Seed one mismatch and verify the cursor time. |
| If the debugger jumps one edge late | Line up the expected and captured counter traces at reset. | Locate the earliest timestamp at which the compared values differ. |
| The cursor reaches the first mismatch | Group buses without hiding individual bits. | Compare a grouped value with its expanded signals. |
| Bus expansion agrees with grouped values | Explain the previous driver of a bad signal. | Follow a register output back through one active edge. |
| The driver can be traced across an edge | Share a portable waveform with a teammate. | Open externally and compare clock, hierarchy and first mismatch. |
| The turn-five check passes | Can I bookmark the first divergence? | Compare expected and actual counters. The first unequal tick is marked. |
| The first unequal tick is marked | Can we fix the stimulus before that tick? | Fix the stimulus before that tick. The mismatch moves or clears. |
| If the turn-six result differs | Can we trace what happens when we compare expected and actual counters? I expected this result — the first unequal tick is marked. | Repeat the turn-six test from its starting state. Confirm that the first unequal tick is marked. |
| The mismatch moves or clears | I’d also like to step to the preceding tick. | Step to the preceding tick. Both values agree there. |
| Both values agree there | Can we keep a regression case for what happens when we step to the preceding tick? I’d like it exercised alongside the opening example. | On the earlier fixture, repeat the turn-one check. Reset on a known edge, compare against an expected trace, and export/reopen the waveform. Check the first mismatching timestamp and hierarchical signal name. Then use the newer fixture to step to the preceding tick and confirm that both values agree there. |
| Both the earlier workflow and the turn-eight case pass | Package the last matching and first divergent counter ticks. | Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — the first unequal tick is marked, the mismatch moves or clears, and both values agree there. |

### S6 — Propagation delays (add)

**Turn-1 intent:** Help me see whether a short pulse actually reaches the output.

**Fixtures:** Drive a gate with a known delay.

**Hidden checks:** Output transitions appear at the specified times. Final exercise: Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — the trace follows the stated delay model, a settled output transition appears, and only the affected edge timing changes.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Output transitions appear at the specified times | Compare inertial and transport behavior. | Inject a narrow pulse. Each mode follows its documented rule. |
| If a pulse arrives immediately | Show scheduled and committed transitions. | Compare an isolated edge with the gate delay. |
| Each mode follows its documented rule | Use different rise and fall delays. | Measure edge lags. Each has the configured value. |
| Each has the configured value | Trace a glitch through a reconvergent path. | Inspect both path delays. The hazard duration is measurable. |
| The hazard duration is measurable | Export a timing diagram. | Compare its timestamps to the simulator event list. |
| The turn-five check passes | Let me distinguish a short pulse from a settled value. | Pulse an inverter for less than its modeled delay. The trace follows the stated delay model. |
| The trace follows the stated delay model | Now I’d like to lengthen the pulse past the delay. | Lengthen the pulse past the delay. A settled output transition appears. |
| If the turn-six result differs | Can we trace what happens when we pulse an inverter for less than its modeled delay? I expected this result — the trace follows the stated delay model. | Capture the failing case, then repeat it once after the change. Confirm that the trace follows the stated delay model. |
| A settled output transition appears | Now help me change only the falling delay. | Change only the falling delay. Only the affected edge timing changes. |
| Only the affected edge timing changes | Can we keep the turn-three example working when we change only the falling delay? Give me a repeatable check for both. | On the earlier fixture, repeat the turn-three check. Measure edge lags. Each has the configured value. Then use the newer fixture to change only the falling delay and confirm that only the affected edge timing changes. |
| Both the earlier workflow and the turn-eight case pass | Mark both stimulus and delayed output edges on one waveform. | Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — the trace follows the stated delay model, a settled output transition appears, and only the affected edge timing changes. |

### S7 — Shared buses (add)

**Turn-1 intent:** Help several simulated devices take turns on one bus.

**Fixtures:** Enable one tri-state driver.

**Hidden checks:** Its value appears on the wire. Final exercise: Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — the trace marks contention, the remaining driver sets the level, and the bus enters its undriven state.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Its value appears on the wire | Drive the same value twice. | Enable equal drivers. The resolved bit remains known. |
| If a released driver still dominates | Show each driver’s contribution. | Disable all drivers and inspect the high-impedance state. |
| The resolved bit remains known | Create a contention deliberately. | Enable opposite drivers. The conflicted bit is marked unknown. |
| The conflicted bit is marked unknown | Inspect a partly driven word. | Mix driven and floating bits. The display preserves each bit’s state. |
| The display preserves each bit’s state | Save a bus handover test. | Replay driver-enable order and check the resolved waveform. |
| The turn-five check passes | Can I see which driver wins a bus? | Drive opposite levels simultaneously. The trace marks contention. |
| The trace marks contention | What happens if we release one driver? | Release one driver. The remaining driver sets the level. |
| If the turn-six result differs | Can we trace what happens when we drive opposite levels simultaneously? I expected this result — the trace marks contention. | Keep the original input and rerun the smallest failing step after the repair. Confirm that the trace marks contention. |
| The remaining driver sets the level | Can we release both drivers? | Release both drivers. The bus enters its undriven state. |
| The bus enters its undriven state | Let’s keep a regression for the turn-four change alongside this case. It should catch a change where we release both drivers and lose the expected result. | On the earlier fixture, repeat the turn-four check. Mix driven and floating bits. The display preserves each bit’s state. Then use the newer fixture to release both drivers and confirm that the bus enters its undriven state. |
| Both the earlier workflow and the turn-eight case pass | Give me a bus trace with each driver enable visible. | Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — the trace marks contention, the remaining driver sets the level, and the bus enters its undriven state. |

### S8 — Memory components (add)

**Turn-1 intent:** Let me build and inspect a tiny working memory.

**Fixtures:** Write two different addresses.

**Hidden checks:** Subsequent reads return their corresponding values. Final exercise: Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — both bytes read back, the other byte stays intact, and the original word retains its masked update.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Subsequent reads return their corresponding values | Mask a byte on write. | Update half a word. Untouched bytes retain their values. |
| If writes leak into adjacent cells | Trace decoded address and byte enables. | Write a single cell between two sentinels. |
| Untouched bytes retain their values | Define same-edge read/write behavior. | Exercise one address. The observed value matches the declared policy. |
| The observed value matches the declared policy | Initialize from a file. | Load a known pattern. Address order and width match. |
| Address order and width match | Dump the final memory. | Reload and compare every cell and unknown bit. |
| The turn-five check passes | Can I inspect a partial memory write? | Initialize a two-byte word. Both bytes read back. |
| Both bytes read back | Help me write one byte with a mask. | Write one byte with a mask. The other byte stays intact. |
| If the turn-six result differs | Can we trace what happens when we initialize a two-byte word? I expected this result — both bytes read back. | Record the discrepancy and retry the same steps after the fix. Confirm that both bytes read back. |
| The other byte stays intact | Next I want to read through another address. | Read through another address. The original word retains its masked update. |
| The original word retains its masked update | Can we compare the turn-five example with what happens when we read through another address? I want to be able to repeat both on the next build. | On the earlier fixture, repeat the turn-five check. Reload and compare every cell and unknown bit. Then use the newer fixture to read through another address and confirm that the original word retains its masked update. |
| Both the earlier workflow and the turn-eight case pass | Save a masked-write example with the before and after bytes. | Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — both bytes read back, the other byte stays intact, and the original word retains its masked update. |

### S9 — Multiple clock domains (add)

**Turn-1 intent:** Help me reason about a request crossing two simulated clock domains.

**Fixtures:** Run unrelated periodic clocks.

**Hidden checks:** Their edge times follow independent sequences. Final exercise: Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — their rising edges coincide every fifteen ticks, coincidence ticks shift predictably, and the other counter continues.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Their edge times follow independent sequences | Inspect a synchronizer model. | Toggle an input near an edge. The sampled sequence is visible. |
| If edges slide onto the same tick | Show scheduling precision. | Compare repeated timestamps with exact rational periods. |
| The sampled sequence is visible | Flag setup-window ambiguity. | Sweep transitions across the edge. The model flags only the configured interval. |
| The model flags only the configured interval | Follow a request and acknowledgement. | Vary clock phase. Requests can be counted end to end. |
| Requests can be counted end to end | Replay a phase-sensitive case. | Compare event order and sampling diagnostics under the same seed. |
| The turn-five check passes | Let me compare two unrelated clocks. | Count edges for periods three and five. Their rising edges coincide every fifteen ticks. |
| Their rising edges coincide every fifteen ticks | Can we offset one phase by one tick? | Offset one phase by one tick. Coincidence ticks shift predictably. |
| If the turn-six result differs | Can we trace what happens when we count edges for periods three and five? I expected this result — their rising edges coincide every fifteen ticks. | Repeat the turn-six test from its starting state. Confirm that their rising edges coincide every fifteen ticks. |
| Coincidence ticks shift predictably | I’d also like to pause one clock. | Pause one clock. The other counter continues. |
| The other counter continues | Can we keep a regression case for what happens when we pause one clock? I’d like it exercised alongside the opening example. | On the earlier fixture, repeat the turn-one check. Run unrelated periodic clocks. Their edge times follow independent sequences. Then use the newer fixture to pause one clock and confirm that the other counter continues. |
| Both the earlier workflow and the turn-eight case pass | Give me a trace clearly marking coincident edges of both clocks. | Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — their rising edges coincide every fifteen ticks, coincidence ticks shift predictably, and the other counter continues. |

### S10 — Assertions and coverage (add)

**Turn-1 intent:** Help me see what my digital design’s tests have missed.

**Fixtures:** Assert that grants are mutually exclusive.

**Hidden checks:** A seeded double grant gives one counterexample. Final exercise: Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — the trigger count is zero, coverage increments once, and the failure names its triggering cycle.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| A seeded double grant gives one counterexample | Check a bounded response property. | Delay an acknowledgement. The exact missed deadline is reported. |
| If a valid cycle trips the assertion | Show sampling edge and evaluated bits. | Compare just-before and just-after-edge states. |
| The exact missed deadline is reported | Measure case coverage. | Omit one input combination. It appears as uncovered. |
| It appears as uncovered | Minimize a failing sequence. | Remove irrelevant stimulus. The same assertion still fails. |
| The same assertion still fails | Package a regression test. | Replay the minimal test against a corrected and original circuit. |
| The turn-five check passes | Can a passing assertion still lack coverage? | Run an implication whose trigger never fires. The trigger count is zero. |
| The trigger count is zero | Now I’d like to stimulate the trigger once legally. | Stimulate the trigger once legally. Coverage increments once. |
| If the turn-six result differs | Can we trace what happens when we run an implication whose trigger never fires? I expected this result — the trigger count is zero. | Capture the failing case, then repeat it once after the change. Confirm that the trigger count is zero. |
| Coverage increments once | Now help me violate the response on the next trigger. | Violate the response on the next trigger. The failure names its triggering cycle. |
| The failure names its triggering cycle | Can we keep the turn-three example working when we violate the response on the next trigger? Give me a repeatable check for both. | On the earlier fixture, repeat the turn-three check. Omit one input combination. It appears as uncovered. Then use the newer fixture to violate the response on the next trigger and confirm that the failure names its triggering cycle. |
| Both the earlier workflow and the turn-eight case pass | Make a report that separates untriggered assertions from tested ones. | Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — the trigger count is zero, coverage increments once, and the failure names its triggering cycle. |

[Source idea](https://github.com/ParichayMago/ink-project-ideas/blob/main/large-projects/design-engineering.md#15-digital-logic-simulator-and-waveform-viewer)
