# ranked-smart-plug-standby-diary — Smart-plug standby diary

## Persona

Energy efficiency technician who can test new behavior with saved examples and report what actually happened.

## Stack

- Language: C
- Build: cmake -S . -B build && cmake --build build
- Test: ctest --test-dir build --output-on-failure
- Marker: CMakeLists.txt
- Starter: a CMake C executable and a CTest smoke check. Run against a virtual clock and synthetic device input on the host. Stage real hardware independently when needed.

## Product thinking

My role is energy efficiency technician. I need to measure an owned device during normal and standby operation, compare repeats, and report energy against a verified reference.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Read simulated plug samples** (support) | Read simulated plug samples. Exercise the workflow with this concrete starting case: One appliance at active and standby levels. | Power units and timestamps normalize. | One appliance at active and standby levels. | From observed results | None new |
| 2 | **Mark operating states** (add) | Mark operating states. Exercise the workflow with this concrete starting case: Known transition times. | Computed intervals match fixture. | Known transition times. | See S2 | None new |
| 3 | **Integrate standby charge** (add) | Integrate standby charge. Exercise the workflow with this concrete starting case: A constant fractional load. | Energy matches independent arithmetic. | A constant fractional load. | See S3 | None new |
| 4 | **Apply calibration reference** (add) | Apply calibration reference. Exercise the workflow with this concrete starting case: Known plus one watt offset. | Raw and calibrated results remain inspectable. | Known plus one watt offset. | See S4 | None new |
| 5 | **Handle sampling gaps** (support) | Handle sampling gaps. Exercise the workflow with this concrete starting case: One missing period across a mode change. | Coverage and energy bounds are reported. | One missing period across a mode change. | See S5 | None new |
| 6 | **Compare repeated duty cycles** (add) | Compare repeated duty cycles. Exercise the workflow with this concrete starting case: Two identical loads on separate days. | Normalized standby durations agree. | Two identical loads on separate days. | See S6 | None new |
| 7 | **Separate device profiles** (add) | Separate device profiles. Exercise the workflow with this concrete starting case: Three appliances sharing a model label. | Records stay distinct by measured unit. | Three appliances sharing a model label. | See S7 | None new |
| 8 | **Check a standby policy change** (add) | Check a standby policy change. Exercise the workflow with this concrete starting case: A mock firmware reduces idle draw. | Comparison highlights the expected interval. | A mock firmware reduces idle draw. | See S8 | None new |
| 9 | **Aggregate a repeatable period** (add) | Aggregate a repeatable period. Exercise the workflow with this concrete starting case: Seven seeded days with variable use. | Report totals reconcile to samples. | Seven seeded days with variable use. | See S9 | None new |
| 10 | **Export an appliance energy report** (add) | Export an appliance energy report. Exercise the workflow with this concrete starting case: Multiple measurements and assumptions. | Approved estimate reproduces from exported data. | Multiple measurements and assumptions. | See S10 | None new |

## Session plans

### S1 — Read simulated plug samples (support)

**Turn-1 intent:** Read simulated plug samples. Exercise the workflow with this concrete starting case: One appliance at active and standby levels.

**Fixtures:** One appliance at active and standby levels.

**Hidden checks:** Power units and timestamps normalize.

### S2 — Mark operating states (add)

**Turn-1 intent:** Mark operating states. Exercise the workflow with this concrete starting case: Known transition times.

**Fixtures:** Known transition times.

**Hidden checks:** Computed intervals match fixture.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Read simulated plug samples. | Earlier sample: One appliance at active and standby levels. Expected: Power units and timestamps normalize. |

### S3 — Integrate standby charge (add)

**Turn-1 intent:** Integrate standby charge. Exercise the workflow with this concrete starting case: A constant fractional load.

**Fixtures:** A constant fractional load.

**Hidden checks:** Energy matches independent arithmetic.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Mark operating states. | Earlier sample: Known transition times. Expected: Computed intervals match fixture. |

### S4 — Apply calibration reference (add)

**Turn-1 intent:** Apply calibration reference. Exercise the workflow with this concrete starting case: Known plus one watt offset.

**Fixtures:** Known plus one watt offset.

**Hidden checks:** Raw and calibrated results remain inspectable.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Integrate standby charge. | Earlier sample: A constant fractional load. Expected: Energy matches independent arithmetic. |

### S5 — Handle sampling gaps (support)

**Turn-1 intent:** Handle sampling gaps. Exercise the workflow with this concrete starting case: One missing period across a mode change.

**Fixtures:** One missing period across a mode change.

**Hidden checks:** Coverage and energy bounds are reported.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Apply calibration reference. | Earlier sample: Known plus one watt offset. Expected: Raw and calibrated results remain inspectable. |

### S6 — Compare repeated duty cycles (add)

**Turn-1 intent:** Compare repeated duty cycles. Exercise the workflow with this concrete starting case: Two identical loads on separate days.

**Fixtures:** Two identical loads on separate days.

**Hidden checks:** Normalized standby durations agree.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Handle sampling gaps. | Earlier sample: One missing period across a mode change. Expected: Coverage and energy bounds are reported. |

### S7 — Separate device profiles (add)

**Turn-1 intent:** Separate device profiles. Exercise the workflow with this concrete starting case: Three appliances sharing a model label.

**Fixtures:** Three appliances sharing a model label.

**Hidden checks:** Records stay distinct by measured unit.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Compare repeated duty cycles. | Earlier sample: Two identical loads on separate days. Expected: Normalized standby durations agree. |

### S8 — Check a standby policy change (add)

**Turn-1 intent:** Check a standby policy change. Exercise the workflow with this concrete starting case: A mock firmware reduces idle draw.

**Fixtures:** A mock firmware reduces idle draw.

**Hidden checks:** Comparison highlights the expected interval.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Separate device profiles. | Earlier sample: Three appliances sharing a model label. Expected: Records stay distinct by measured unit. |

### S9 — Aggregate a repeatable period (add)

**Turn-1 intent:** Aggregate a repeatable period. Exercise the workflow with this concrete starting case: Seven seeded days with variable use.

**Fixtures:** Seven seeded days with variable use.

**Hidden checks:** Report totals reconcile to samples.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Check a standby policy change. | Earlier sample: A mock firmware reduces idle draw. Expected: Comparison highlights the expected interval. |

### S10 — Export an appliance energy report (add)

**Turn-1 intent:** Export an appliance energy report. Exercise the workflow with this concrete starting case: Multiple measurements and assumptions.

**Fixtures:** Multiple measurements and assumptions.

**Hidden checks:** Approved estimate reproduces from exported data.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Aggregate a repeatable period. | Earlier sample: Seven seeded days with variable use. Expected: Report totals reconcile to samples. |

[Source idea](https://product-idea-shortlist.parichaymago.chatgpt.site/)
