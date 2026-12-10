# analog-circuit-simulator — Analog circuit simulator

## Persona

Electronics instructor who tests changes on a small, repeatable example before asking for more.

## Stack

- Language: C++
- Build: cmake -S . -B build && cmake --build build
- Test: ctest --test-dir build --output-on-failure
- Marker: CMakeLists.txt
- Starter: Start with a CMake C++ executable and a CTest smoke test that prints the project name and a local smoke check.

## Product thinking

I work as an electronics instructor and need this tool for my local workflow. A student draws low-voltage circuits and compares their behavior over time and frequency. Matrix conditioning, nonlinear device models, adaptive stepping, and convergence diagnostics make numerical behavior visible.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **DC operating point** (add) | Let me draw a little divider and probe any node. | Expect 0.5 V at the midpoint. Disconnect the reference and inspect the diagnostic. Final exercise: Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — the midpoint reads 1 V, the midpoint reads about 1.333 V, and the midpoint sign reverses. | Drive two equal resistors in series from 1 V. | See S1 | None new |
| 2 | **Model library** (add) | Help me compare simple component models in the same circuit. | Use unequal known values and compare each current against the same circuit calculation. Final exercise: Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — its instance reports the override, it reports the library value, and only the inheriting instance changes. | Swap two resistor models in the divider and inspect the calculated current. | See S2 | None new |
| 3 | **Transient solver** (add) | Show me how a capacitor charges after I flip the input. | Halve the maximum step and compare convergence. Final exercise: Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — voltage reaches about 63 percent at one time constant, the time to that level doubles, and the measured crossing converges. | For an ideal RC step, inspect voltage at one time constant, about 63.2% of the step. | See S3 | None new |
| 4 | **Nonlinear operating points** (add) | I want to see how a diode behaves as I turn up a small source. | At one converged point, add the reported diode and resistor drops and compare with the supply. Final exercise: Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — current changes continuously near zero, the forward branch changes direction, and stable operating points agree at matching biases. | Sweep a diode and series resistor over a bounded low-voltage range. | See S4 | None new |
| 5 | **AC analysis** (add) | I want to compare the measured and predicted cutoff across component changes. | Check the approximately −3 dB point against 1/(2πRC) before and after doubling C. Final exercise: Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — phase is about minus 45 degrees, phase approaches minus 90 degrees, and the phase crossing moves to half the frequency. | Sweep a first-order RC low-pass. | See S5 | None new |
| 6 | **Parameter sweeps** (add) | Help me see which resistor matters most to this output. | The voltage follows the analytic divider curve. Final exercise: Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — each pair gets its own result, they all produce half the supply, and indexed results match by parameter pair. | Sweep one divider resistor. | See S6 | None new |
| 7 | **Controlled sources** (add) | Let me model a small amplifier as a behavioral block. | Output equals gain times control voltage. Final exercise: Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — the output doubles, the output changes sign, and the output remains zero across the sweep. | Drive an ideal voltage-controlled source. | See S7 | None new |
| 8 | **Frequency-domain noise** (add) | I want to compare noise at two points in a quiet circuit. | Its reported voltage-noise density matches the reference model. Final exercise: Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — their source noise densities agree, its noise power density doubles, and integrated white noise power falls with bandwidth. | Analyze a resistor at a stated temperature. | See S8 | None new |
| 9 | **Tolerance analysis** (add) | Help me estimate how part tolerances affect a batch of circuits. | Results stay inside analytic extremes. Final exercise: Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — rerunning yields the same component values, that component stays fixed, and sampled values stay within the revised bounds. | Vary two divider resistors over bounded ranges. | See S9 | None new |
| 10 | **Subcircuits and hierarchy** (add) | I want to probe a reusable amplifier inside a bigger schematic. | Internal nodes have independent values. Final exercise: Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — each midpoint resolves within its instance, only its output shifts, and both traces identify distinct instances. | Instantiate two identical divider subcircuits. | See S10 | None new |

## Session plans

### S1 — DC operating point (add)

**Turn-1 intent:** Let me draw a little divider and probe any node.

**Fixtures:** Drive two equal resistors in series from 1 V.

**Hidden checks:** Expect 0.5 V at the midpoint. Disconnect the reference and inspect the diagnostic. Final exercise: Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — the midpoint reads 1 V, the midpoint reads about 1.333 V, and the midpoint sign reverses.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Let me probe voltage between two nodes. | Reverse probe order and compare signs. |
| If the midpoint differs from half the supply | Show the node values and resistor connections behind this probe. | Compare against a 1 V equal-resistor divider with an explicit ground. |
| Probe polarity is correct | Change one resistor while keeping the probes. | Compare with the voltage-divider expression. |
| Changing resistance gives the expected voltage | Explain why an isolated branch cannot be solved. | Disconnect its reference and locate the affected branch. |
| The disconnected reference is diagnosed | Restore the circuit and repeat the solve. | Compare node voltages and source current. |
| The turn-five check passes | Can I use a divider as a reference? | Connect equal resistors across 2 V. The midpoint reads 1 V. |
| The midpoint reads 1 V | Help me double the lower resistance. | Double the lower resistance. The midpoint reads about 1.333 V. |
| If the turn-six result differs | Can we trace what happens when we connect equal resistors across 2 V? I expected this result — the midpoint reads 1 V. | Record the discrepancy and retry the same steps after the fix. Confirm that the midpoint reads 1 V. |
| The midpoint reads about 1.333 V | Next I want to reverse the supply. | Reverse the supply. The midpoint sign reverses. |
| The midpoint sign reverses | Can we compare the turn-five example with what happens when we reverse the supply? I want to be able to repeat both on the next build. | On the earlier fixture, repeat the turn-five check. Compare node voltages and source current. Then use the newer fixture to reverse the supply and confirm that the midpoint sign reverses. |
| Both the earlier workflow and the turn-eight case pass | Give me measured and calculated readings for the three divider setups. | Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — the midpoint reads 1 V, the midpoint reads about 1.333 V, and the midpoint sign reverses. |

### S2 — Model library (add)

**Turn-1 intent:** Help me compare simple component models in the same circuit.

**Fixtures:** Swap two resistor models in the divider and inspect the calculated current.

**Hidden checks:** Use unequal known values and compare each current against the same circuit calculation. Final exercise: Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — its instance reports the override, it reports the library value, and only the inheriting instance changes.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Show me which parameter belongs to this instance. | Change one of two identical components and compare values. |
| If editing one resistor changes both | Distinguish model defaults from instance overrides. | Set unequal values and recompute the divider. |
| Instance overrides stay independent | Let a parameter reference another value. | Double a reference resistance and check dependent values. |
| Parameter references evaluate | Catch a circular parameter definition. | Make a two-name cycle and inspect its diagnostic. |
| A parameter cycle gives a useful diagnostic | Save a model with the circuit. | Reload without a user library and repeat the divider calculation. |
| The turn-five check passes | Let me inspect inherited model values. | Override one resistor model value. Its instance reports the override. |
| Its instance reports the override | Can we add another instance without an override? | Add another instance without an override. It reports the library value. |
| If the turn-six result differs | Can we trace what happens when we override one resistor model value? I expected this result — its instance reports the override. | Repeat the turn-six test from its starting state. Confirm that its instance reports the override. |
| It reports the library value | I’d also like to change the library default. | Change the library default. Only the inheriting instance changes. |
| Only the inheriting instance changes | Can we keep a regression case for what happens when we change the library default? I’d like it exercised alongside the opening example. | On the earlier fixture, repeat the turn-one check. Swap two resistor models in the divider and inspect the calculated current. Use unequal known values and compare each current against the same circuit calculation. Then use the newer fixture to change the library default and confirm that only the inheriting instance changes. |
| Both the earlier workflow and the turn-eight case pass | Save a model card separating inherited and overridden values. | Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — its instance reports the override, it reports the library value, and only the inheriting instance changes. |

### S3 — Transient solver (add)

**Turn-1 intent:** Show me how a capacitor charges after I flip the input.

**Fixtures:** For an ideal RC step, inspect voltage at one time constant, about 63.2% of the step.

**Hidden checks:** Halve the maximum step and compare convergence. Final exercise: Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — voltage reaches about 63 percent at one time constant, the time to that level doubles, and the measured crossing converges.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Let me zoom into the first part of the charge. | Check initial voltage and the one-time-constant marker. |
| If the charging curve depends strongly on step size | Help me find a time step where the result settles. | Compare voltage at one time constant over three successively smaller steps. |
| The charge curve reaches the expected marker | Compare charge and discharge from the same state. | Inspect opposite slopes for equal step magnitudes. |
| Opposite steps behave symmetrically | Help me tell a coarse time step from a circuit effect. | Halve the maximum step until sampled voltages stabilize. |
| The sampled curve has converged | Save the run with its initial conditions. | Reopen and overlay the original and repeated traces. |
| The turn-five check passes | Can I measure an RC time constant? | Step a discharged RC network. Voltage reaches about 63 percent at one time constant. |
| Voltage reaches about 63 percent at one time constant | Now I’d like to double capacitance. | Double capacitance. The time to that level doubles. |
| If the turn-six result differs | Can we trace what happens when we step a discharged RC network? I expected this result — voltage reaches about 63 percent at one time constant. | Capture the failing case, then repeat it once after the change. Confirm that voltage reaches about 63 percent at one time constant. |
| The time to that level doubles | Now help me halve the maximum time step. | Halve the maximum time step. The measured crossing converges. |
| The measured crossing converges | Can we keep the turn-three example working when we halve the maximum time step? Give me a repeatable check for both. | On the earlier fixture, repeat the turn-three check. Inspect opposite slopes for equal step magnitudes. Then use the newer fixture to halve the maximum time step and confirm that the measured crossing converges. |
| Both the earlier workflow and the turn-eight case pass | Plot the measured and expected RC crossing on the same axes. | Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — voltage reaches about 63 percent at one time constant, the time to that level doubles, and the measured crossing converges. |

### S4 — Nonlinear operating points (add)

**Turn-1 intent:** I want to see how a diode behaves as I turn up a small source.

**Fixtures:** Sweep a diode and series resistor over a bounded low-voltage range.

**Hidden checks:** At one converged point, add the reported diode and resistor drops and compare with the supply. Final exercise: Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — current changes continuously near zero, the forward branch changes direction, and stable operating points agree at matching biases.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Show voltage and current on the same sweep. | Check resistor drop equals current times resistance. |
| If a sweep point looks suspicious | Show its convergence status alongside the reported current. | Limit iterations at one point and inspect residual and status. |
| Voltage and current satisfy the resistor relation | Let me compare warm and cold starting guesses. | Compare converged solutions for the same circuit. |
| Different starting guesses converge | Explain when a point failed to converge. | Limit solver iterations and inspect residual reporting. |
| Failed points are distinguishable from valid points | Repeat the sweep in reverse. | Compare matching operating points within the stated solver tolerance. |
| The turn-five check passes | Can a diode curve cross zero smoothly? | Sweep a diode through zero bias. Current changes continuously near zero. |
| Current changes continuously near zero | What happens if we reverse its orientation? | Reverse its orientation. The forward branch changes direction. |
| If the turn-six result differs | Can we trace what happens when we sweep a diode through zero bias? I expected this result — current changes continuously near zero. | Keep the original input and rerun the smallest failing step after the repair. Confirm that current changes continuously near zero. |
| The forward branch changes direction | Can we repeat the sweep backward? | Repeat the sweep backward. Stable operating points agree at matching biases. |
| Stable operating points agree at matching biases | Let’s keep a regression for the turn-four change alongside this case. It should catch a change where we repeat the sweep backward and lose the expected result. | On the earlier fixture, repeat the turn-four check. Limit solver iterations and inspect residual reporting. Then use the newer fixture to repeat the sweep backward and confirm that stable operating points agree at matching biases. |
| Both the earlier workflow and the turn-eight case pass | Give me both diode sweeps with polarity and direction labeled. | Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — current changes continuously near zero, the forward branch changes direction, and stable operating points agree at matching biases. |

### S5 — AC analysis (add)

**Turn-1 intent:** I want to compare the measured and predicted cutoff across component changes.

**Fixtures:** Sweep a first-order RC low-pass.

**Hidden checks:** Check the approximately −3 dB point against 1/(2πRC) before and after doubling C. Final exercise: Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — phase is about minus 45 degrees, phase approaches minus 90 degrees, and the phase crossing moves to half the frequency.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Read gain and phase at my cursor. | Check the first-order filter phase near cutoff. |
| If the cutoff marker is misplaced | Find the frequency where gain drops relative to the actual passband. | Compare the reference RC cutoff before and after doubling capacitance. |
| Gain and phase can be measured | Sweep two capacitor values together. | Doubling C should halve the cutoff. |
| Doubling capacitance shifts cutoff as expected | Let me see linear and logarithmic frequency axes. | Switch axes and compare values at identical frequencies. |
| The same frequency reads correctly on both axes | Export the sweep for independent plotting. | Parse frequency, magnitude, phase and units from the file. |
| The turn-five check passes | Let me compare phase as well as gain. | Sample an RC low-pass at cutoff. Phase is about minus 45 degrees. |
| Phase is about minus 45 degrees | Help me sweep a decade above cutoff. | Sweep a decade above cutoff. Phase approaches minus 90 degrees. |
| If the turn-six result differs | Can we trace what happens when we sample an RC low-pass at cutoff? I expected this result — phase is about minus 45 degrees. | Record the discrepancy and retry the same steps after the fix. Confirm that phase is about minus 45 degrees. |
| Phase approaches minus 90 degrees | Next I want to double the capacitor. | Double the capacitor. The phase crossing moves to half the frequency. |
| The phase crossing moves to half the frequency | Can we compare the turn-five example with what happens when we double the capacitor? I want to be able to repeat both on the next build. | On the earlier fixture, repeat the turn-five check. Parse frequency, magnitude, phase and units from the file. Then use the newer fixture to double the capacitor and confirm that the phase crossing moves to half the frequency. |
| Both the earlier workflow and the turn-eight case pass | Mark the old and new cutoff frequencies on one Bode plot. | Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — phase is about minus 45 degrees, phase approaches minus 90 degrees, and the phase crossing moves to half the frequency. |

### S6 — Parameter sweeps (add)

**Turn-1 intent:** Help me see which resistor matters most to this output.

**Fixtures:** Sweep one divider resistor.

**Hidden checks:** The voltage follows the analytic divider curve. Final exercise: Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — each pair gets its own result, they all produce half the supply, and indexed results match by parameter pair.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| The voltage follows the analytic divider curve | Sweep two parameters together. | Inspect table dimensions. Every requested combination occurs once. |
| If the sweep appears flat | Show the resolved instance parameter per point. | Compare the first and last circuit values. |
| Every requested combination occurs once | Select an operating constraint. | Filter by voltage. Boundary points follow the stated inequality. |
| Boundary points follow the stated inequality | Reuse a sweep with another source. | Compare configurations. Component values stay fixed. |
| Component values stay fixed | Export the sweep table. | Recalculate three points independently. |
| The turn-five check passes | Can I sweep two component values independently? | Sweep two resistances in a divider. Each pair gets its own result. |
| Each pair gets its own result | Can we include equal-value pairs? | Include equal-value pairs. They all produce half the supply. |
| If the turn-six result differs | Can we trace what happens when we sweep two resistances in a divider? I expected this result — each pair gets its own result. | Repeat the turn-six test from its starting state. Confirm that each pair gets its own result. |
| They all produce half the supply | I’d also like to reverse the outer sweep. | Reverse the outer sweep. Indexed results match by parameter pair. |
| Indexed results match by parameter pair | Can we keep a regression case for what happens when we reverse the outer sweep? I’d like it exercised alongside the opening example. | On the earlier fixture, repeat the turn-one check. Sweep one divider resistor. The voltage follows the analytic divider curve. Then use the newer fixture to reverse the outer sweep and confirm that indexed results match by parameter pair. |
| Both the earlier workflow and the turn-eight case pass | Make a sweep table I can check by its equal-resistance diagonal. | Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — each pair gets its own result, they all produce half the supply, and indexed results match by parameter pair. |

### S7 — Controlled sources (add)

**Turn-1 intent:** Let me model a small amplifier as a behavioral block.

**Fixtures:** Drive an ideal voltage-controlled source.

**Hidden checks:** Output equals gain times control voltage. Final exercise: Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — the output doubles, the output changes sign, and the output remains zero across the sweep.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Output equals gain times control voltage | Give the output finite resistance. | Add a load. The measured drop matches the equivalent circuit. |
| If the gain sign reverses | Label the controlling and output polarities. | Reverse one probe and inspect the sign. |
| The measured drop matches the equivalent circuit | Use a current-controlled source. | Compare branch currents. Gain uses the correct dimensions. |
| Gain uses the correct dimensions | Diagnose an undefined control branch. | Remove its reference. The diagnostic names the affected source. |
| The diagnostic names the affected source | Package the block for reuse. | Simulate two independent instances at different inputs. |
| The turn-five check passes | Let me check a dependent source’s polarity. | Apply a positive control to a gain-two voltage source. The output doubles. |
| The output doubles | Now I’d like to reverse the sensing terminals. | Reverse the sensing terminals. The output changes sign. |
| If the turn-six result differs | Can we trace what happens when we apply a positive control to a gain-two voltage source? I expected this result — the output doubles. | Capture the failing case, then repeat it once after the change. Confirm that the output doubles. |
| The output changes sign | Now help me set gain to zero. | Set gain to zero. The output remains zero across the sweep. |
| The output remains zero across the sweep | Can we keep the turn-three example working when we set gain to zero? Give me a repeatable check for both. | On the earlier fixture, repeat the turn-three check. Compare branch currents. Gain uses the correct dimensions. Then use the newer fixture to set gain to zero and confirm that the output remains zero across the sweep. |
| Both the earlier workflow and the turn-eight case pass | Give me a polarity test card for the controlled source. | Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — the output doubles, the output changes sign, and the output remains zero across the sweep. |

### S8 — Frequency-domain noise (add)

**Turn-1 intent:** I want to compare noise at two points in a quiet circuit.

**Fixtures:** Analyze a resistor at a stated temperature.

**Hidden checks:** Its reported voltage-noise density matches the reference model. Final exercise: Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — their source noise densities agree, its noise power density doubles, and integrated white noise power falls with bandwidth.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Its reported voltage-noise density matches the reference model | Combine independent sources. | Double equal independent contributions. Powers add as expected. |
| If density and integrated noise disagree | Show spectral units and bandwidth. | Integrate a flat reference spectrum over a known band. |
| Powers add as expected | Inspect one source at a time. | Compare the listed contributions. Their sum recovers total noise power. |
| Their sum recovers total noise power | Apply a low-pass filter. | Narrow bandwidth. Integrated output noise falls. |
| Integrated output noise falls | Export a labeled spectrum. | Reintegrate the sampled curve under the stated convention. |
| The turn-five check passes | Can I tell which resistor dominates noise? | Compare equal resistors at equal temperatures. Their source noise densities agree. |
| Their source noise densities agree | What happens if we double one temperature in kelvin? | Double one temperature in kelvin. Its noise power density doubles. |
| If the turn-six result differs | Can we trace what happens when we compare equal resistors at equal temperatures? I expected this result — their source noise densities agree. | Keep the original input and rerun the smallest failing step after the repair. Confirm that their source noise densities agree. |
| Its noise power density doubles | Can we narrow the integration band? | Narrow the integration band. Integrated white noise power falls with bandwidth. |
| Integrated white noise power falls with bandwidth | Let’s keep a regression for the turn-four change alongside this case. It should catch a change where we narrow the integration band and lose the expected result. | On the earlier fixture, repeat the turn-four check. Narrow bandwidth. Integrated output noise falls. Then use the newer fixture to narrow the integration band and confirm that integrated white noise power falls with bandwidth. |
| Both the earlier workflow and the turn-eight case pass | Give me a noise budget separating density from integrated power. | Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — their source noise densities agree, its noise power density doubles, and integrated white noise power falls with bandwidth. |

### S9 — Tolerance analysis (add)

**Turn-1 intent:** Help me estimate how part tolerances affect a batch of circuits.

**Fixtures:** Vary two divider resistors over bounded ranges.

**Hidden checks:** Results stay inside analytic extremes. Final exercise: Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — rerunning yields the same component values, that component stays fixed, and sampled values stay within the revised bounds.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Results stay inside analytic extremes | Use a repeatable seed. | Repeat the experiment. Sampled values match. |
| If samples exceed the bounds | Show sampled parameters for the extreme run. | Recalculate that divider point directly. |
| Sampled values match | Compare random variation with worst corners. | Evaluate all corners. The reference extrema are visible. |
| The reference extrema are visible | Relate drift to one component. | Plot output versus that value. Sensitivity direction matches a manual perturbation. |
| Sensitivity direction matches a manual perturbation | Share the experiment. | Reopen with the distribution, seed, units and sample count intact. |
| The turn-five check passes | Let me reproduce one tolerance outlier. | Record a sample seed. Rerunning yields the same component values. |
| Rerunning yields the same component values | Help me set one tolerance to zero. | Set one tolerance to zero. That component stays fixed. |
| If the turn-six result differs | Can we trace what happens when we record a sample seed? I expected this result — rerunning yields the same component values. | Record the discrepancy and retry the same steps after the fix. Confirm that rerunning yields the same component values. |
| That component stays fixed | Next I want to rerun the same seed with tighter tolerances. | Rerun the same seed with tighter tolerances. Sampled values stay within the revised bounds. |
| Sampled values stay within the revised bounds | Can we compare the turn-five example with what happens when we rerun the same seed with tighter tolerances? I want to be able to repeat both on the next build. | On the earlier fixture, repeat the turn-five check. Reopen with the distribution, seed, units and sample count intact. Then use the newer fixture to rerun the same seed with tighter tolerances and confirm that sampled values stay within the revised bounds. |
| Both the earlier workflow and the turn-eight case pass | Save one tolerance outlier with its exact component values. | Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — rerunning yields the same component values, that component stays fixed, and sampled values stay within the revised bounds. |

### S10 — Subcircuits and hierarchy (add)

**Turn-1 intent:** I want to probe a reusable amplifier inside a bigger schematic.

**Fixtures:** Instantiate two identical divider subcircuits.

**Hidden checks:** Internal nodes have independent values. Final exercise: Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — each midpoint resolves within its instance, only its output shifts, and both traces identify distinct instances.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Internal nodes have independent values | Expose a gain parameter. | Override one instance. The sibling remains at default. |
| If instances share a hidden node | Show qualified node names. | Drive the instances with different sources and compare probes. |
| The sibling remains at default | Nest one module inside another. | Probe its internal node. The complete path identifies the signal. |
| The complete path identifies the signal | Catch recursive definitions. | Create a cycle. The module chain is reported. |
| The module chain is reported | Flatten and compare. | Run flat and hierarchical versions and compare named boundary voltages. |
| The turn-five check passes | Can two subcircuits have identical internal labels? | Instantiate two dividers named alike internally. Each midpoint resolves within its instance. |
| Each midpoint resolves within its instance | Can we override one divider? | Override one divider. Only its output shifts. |
| If the turn-six result differs | Can we trace what happens when we instantiate two dividers named alike internally? I expected this result — each midpoint resolves within its instance. | Repeat the turn-six test from its starting state. Confirm that each midpoint resolves within its instance. |
| Only its output shifts | I’d also like to probe both by hierarchical path. | Probe both by hierarchical path. Both traces identify distinct instances. |
| Both traces identify distinct instances | Can we keep a regression case for what happens when we probe both by hierarchical path? I’d like it exercised alongside the opening example. | On the earlier fixture, repeat the turn-one check. Instantiate two identical divider subcircuits. Internal nodes have independent values. Then use the newer fixture to probe both by hierarchical path and confirm that both traces identify distinct instances. |
| Both the earlier workflow and the turn-eight case pass | Give me a probe list that distinguishes the two internal midpoints. | Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — each midpoint resolves within its instance, only its output shifts, and both traces identify distinct instances. |

[Source idea](https://github.com/ParichayMago/ink-project-ideas/blob/main/large-projects/design-engineering.md#14-analog-circuit-simulator)
