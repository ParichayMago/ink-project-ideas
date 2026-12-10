# ranked-microcontroller-wake-up-budget-tracer — Microcontroller wake-up budget tracer

## Persona

Low-power device engineer who can test new behavior with saved examples and report what actually happened.

## Stack

- Language: C
- Build: cmake -S . -B build && cmake --build build
- Test: ctest --test-dir build --output-on-failure
- Marker: CMakeLists.txt
- Starter: a CMake C executable and a CTest smoke check. Run against a virtual clock and synthetic device input on the host. Stage real hardware independently when needed.

## Product thinking

My role is low-power device engineer. I need to capture an owned device's scheduled wakes and current spikes, change its sleep policy, and verify the same workload lasts longer.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Parse simulated wake events** (add) | Parse simulated wake events. Exercise the workflow with this concrete starting case: Three scheduled wakes and one unexpected interrupt. | Classifications match reference. | Three scheduled wakes and one unexpected interrupt. | From observed results | None new |
| 2 | **Integrate a current trace** (add) | Integrate a current trace. Exercise the workflow with this concrete starting case: Fixed baseline and two measured virtual spikes. | Charge totals match known integral. | Fixed baseline and two measured virtual spikes. | See S2 | None new |
| 3 | **Align current and event clocks** (add) | Align current and event clocks. Exercise the workflow with this concrete starting case: Known time offset between streams. | Spikes associate to correct wakes. | Known time offset between streams. | See S3 | None new |
| 4 | **Separate sleep and run cycles** (add) | Separate sleep and run cycles. Exercise the workflow with this concrete starting case: Long quiescent region and short active run. | Duty cycle matches input. | Long quiescent region and short active run. | See S4 | None new |
| 5 | **Compare two sleep policies** (add) | Compare two sleep policies. Exercise the workflow with this concrete starting case: Same workload played under both. | Reported energy difference is attributable. | Same workload played under both. | See S5 | None new |
| 6 | **Flag unclassifiable wakes** (add) | Flag unclassifiable wakes. Exercise the workflow with this concrete starting case: An interrupt without source metadata. | Unknown reason stays distinct. | An interrupt without source metadata. | See S6 | None new |
| 7 | **Account for resets and rollover** (add) | Account for resets and rollover. Exercise the workflow with this concrete starting case: Synthetic device timer wraps. | Timeline remains monotonic. | Synthetic device timer wraps. | See S7 | None new |
| 8 | **Model a prolonged workload** (add) | Model a prolonged workload. Exercise the workflow with this concrete starting case: Extrapolation with declared variation. | Reported estimates cite actual measured windows. | Extrapolation with declared variation. | See S8 | None new |
| 9 | **Verify a proposed tuning** (add) | Verify a proposed tuning. Exercise the workflow with this concrete starting case: Held-out virtual workload. | Battery estimate stays consistent with measured charge. | Held-out virtual workload. | See S9 | None new |
| 10 | **Export an event-energy trace** (add) | Export an event-energy trace. Exercise the workflow with this concrete starting case: Selected wake group and calibrated reference. | Independent replay reconstructs totals. | Selected wake group and calibrated reference. | See S10 | None new |

## Session plans

### S1 — Parse simulated wake events (add)

**Turn-1 intent:** Parse simulated wake events. Exercise the workflow with this concrete starting case: Three scheduled wakes and one unexpected interrupt.

**Fixtures:** Three scheduled wakes and one unexpected interrupt.

**Hidden checks:** Classifications match reference.

### S2 — Integrate a current trace (add)

**Turn-1 intent:** Integrate a current trace. Exercise the workflow with this concrete starting case: Fixed baseline and two measured virtual spikes.

**Fixtures:** Fixed baseline and two measured virtual spikes.

**Hidden checks:** Charge totals match known integral.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Parse simulated wake events. | Earlier sample: Three scheduled wakes and one unexpected interrupt. Expected: Classifications match reference. |

### S3 — Align current and event clocks (add)

**Turn-1 intent:** Align current and event clocks. Exercise the workflow with this concrete starting case: Known time offset between streams.

**Fixtures:** Known time offset between streams.

**Hidden checks:** Spikes associate to correct wakes.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Integrate a current trace. | Earlier sample: Fixed baseline and two measured virtual spikes. Expected: Charge totals match known integral. |

### S4 — Separate sleep and run cycles (add)

**Turn-1 intent:** Separate sleep and run cycles. Exercise the workflow with this concrete starting case: Long quiescent region and short active run.

**Fixtures:** Long quiescent region and short active run.

**Hidden checks:** Duty cycle matches input.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Align current and event clocks. | Earlier sample: Known time offset between streams. Expected: Spikes associate to correct wakes. |

### S5 — Compare two sleep policies (add)

**Turn-1 intent:** Compare two sleep policies. Exercise the workflow with this concrete starting case: Same workload played under both.

**Fixtures:** Same workload played under both.

**Hidden checks:** Reported energy difference is attributable.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Separate sleep and run cycles. | Earlier sample: Long quiescent region and short active run. Expected: Duty cycle matches input. |

### S6 — Flag unclassifiable wakes (add)

**Turn-1 intent:** Flag unclassifiable wakes. Exercise the workflow with this concrete starting case: An interrupt without source metadata.

**Fixtures:** An interrupt without source metadata.

**Hidden checks:** Unknown reason stays distinct.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Compare two sleep policies. | Earlier sample: Same workload played under both. Expected: Reported energy difference is attributable. |

### S7 — Account for resets and rollover (add)

**Turn-1 intent:** Account for resets and rollover. Exercise the workflow with this concrete starting case: Synthetic device timer wraps.

**Fixtures:** Synthetic device timer wraps.

**Hidden checks:** Timeline remains monotonic.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Flag unclassifiable wakes. | Earlier sample: An interrupt without source metadata. Expected: Unknown reason stays distinct. |

### S8 — Model a prolonged workload (add)

**Turn-1 intent:** Model a prolonged workload. Exercise the workflow with this concrete starting case: Extrapolation with declared variation.

**Fixtures:** Extrapolation with declared variation.

**Hidden checks:** Reported estimates cite actual measured windows.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Account for resets and rollover. | Earlier sample: Synthetic device timer wraps. Expected: Timeline remains monotonic. |

### S9 — Verify a proposed tuning (add)

**Turn-1 intent:** Verify a proposed tuning. Exercise the workflow with this concrete starting case: Held-out virtual workload.

**Fixtures:** Held-out virtual workload.

**Hidden checks:** Battery estimate stays consistent with measured charge.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Model a prolonged workload. | Earlier sample: Extrapolation with declared variation. Expected: Reported estimates cite actual measured windows. |

### S10 — Export an event-energy trace (add)

**Turn-1 intent:** Export an event-energy trace. Exercise the workflow with this concrete starting case: Selected wake group and calibrated reference.

**Fixtures:** Selected wake group and calibrated reference.

**Hidden checks:** Independent replay reconstructs totals.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Verify a proposed tuning. | Earlier sample: Held-out virtual workload. Expected: Battery estimate stays consistent with measured charge. |

[Source idea](https://product-idea-shortlist.parichaymago.chatgpt.site/)
