# ranked-refrigerator-temperature-recovery-log — Refrigerator temperature recovery log

## Persona

Appliance performance technician who can test new behavior with saved examples and report what actually happened.

## Stack

- Language: C
- Build: cmake -S . -B build && cmake --build build
- Test: ctest --test-dir build --output-on-failure
- Marker: CMakeLists.txt
- Starter: a CMake C executable and a CTest smoke check. Run against a virtual clock and synthetic device input on the host. Stage real hardware independently when needed.

## Product thinking

My role is appliance performance technician. I need to run a controlled refrigerator recovery test, compare temperature curves, then repeat using the same door-open conditions.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Load a synthetic temperature trace** (support) | Load a synthetic temperature trace. Exercise the workflow with this concrete starting case: Stable baseline and one door event. | Event boundary matches the recorded instant. | Stable baseline and one door event. | From observed results | None new |
| 2 | **Align repeated trials** (add) | Align repeated trials. Exercise the workflow with this concrete starting case: Two comparable door-open tests. | Relative times share a baseline. | Two comparable door-open tests. | See S2 | None new |
| 3 | **Measure recovery duration** (add) | Measure recovery duration. Exercise the workflow with this concrete starting case: Known threshold crossing after closing. | Reported duration matches reference. | Known threshold crossing after closing. | See S3 | None new |
| 4 | **Apply sensor calibration** (add) | Apply sensor calibration. Exercise the workflow with this concrete starting case: A known probe bias. | Corrected and raw values remain distinct. | A known probe bias. | See S4 | None new |
| 5 | **Track conditions separately** (add) | Track conditions separately. Exercise the workflow with this concrete starting case: Warm and cool ambient trials. | Trial comparisons show ambient temperature. | Warm and cool ambient trials. | See S5 | None new |
| 6 | **Identify an interrupted test** (add) | Identify an interrupted test. Exercise the workflow with this concrete starting case: A second opening during recovery. | Interrupted trace is not counted as a full trial. | A second opening during recovery. | See S6 | None new |
| 7 | **Handle missing temperature samples** (support) | Handle missing temperature samples. Exercise the workflow with this concrete starting case: A gap at the threshold crossing. | Recovery time is bracketed and labeled. | A gap at the threshold crossing. | See S7 | None new |
| 8 | **Assess alternate settings** (add) | Assess alternate settings. Exercise the workflow with this concrete starting case: Two controlled simulation profiles. | Each result carries virtual control settings. | Two controlled simulation profiles. | See S8 | None new |
| 9 | **Replay a saved trial** (add) | Replay a saved trial. Exercise the workflow with this concrete starting case: Known synthetic trace and calibration. | Exported timings reproduce exactly. | Known synthetic trace and calibration. | See S9 | None new |
| 10 | **Compile a recovery report** (add) | Compile a recovery report. Exercise the workflow with this concrete starting case: Complete and incomplete trials. | The measurement record distinguishes both. | Complete and incomplete trials. | See S10 | None new |

## Session plans

### S1 — Load a synthetic temperature trace (support)

**Turn-1 intent:** Load a synthetic temperature trace. Exercise the workflow with this concrete starting case: Stable baseline and one door event.

**Fixtures:** Stable baseline and one door event.

**Hidden checks:** Event boundary matches the recorded instant.

### S2 — Align repeated trials (add)

**Turn-1 intent:** Align repeated trials. Exercise the workflow with this concrete starting case: Two comparable door-open tests.

**Fixtures:** Two comparable door-open tests.

**Hidden checks:** Relative times share a baseline.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Load a synthetic temperature trace. | Earlier sample: Stable baseline and one door event. Expected: Event boundary matches the recorded instant. |

### S3 — Measure recovery duration (add)

**Turn-1 intent:** Measure recovery duration. Exercise the workflow with this concrete starting case: Known threshold crossing after closing.

**Fixtures:** Known threshold crossing after closing.

**Hidden checks:** Reported duration matches reference.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Align repeated trials. | Earlier sample: Two comparable door-open tests. Expected: Relative times share a baseline. |

### S4 — Apply sensor calibration (add)

**Turn-1 intent:** Apply sensor calibration. Exercise the workflow with this concrete starting case: A known probe bias.

**Fixtures:** A known probe bias.

**Hidden checks:** Corrected and raw values remain distinct.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Measure recovery duration. | Earlier sample: Known threshold crossing after closing. Expected: Reported duration matches reference. |

### S5 — Track conditions separately (add)

**Turn-1 intent:** Track conditions separately. Exercise the workflow with this concrete starting case: Warm and cool ambient trials.

**Fixtures:** Warm and cool ambient trials.

**Hidden checks:** Trial comparisons show ambient temperature.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Apply sensor calibration. | Earlier sample: A known probe bias. Expected: Corrected and raw values remain distinct. |

### S6 — Identify an interrupted test (add)

**Turn-1 intent:** Identify an interrupted test. Exercise the workflow with this concrete starting case: A second opening during recovery.

**Fixtures:** A second opening during recovery.

**Hidden checks:** Interrupted trace is not counted as a full trial.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Track conditions separately. | Earlier sample: Warm and cool ambient trials. Expected: Trial comparisons show ambient temperature. |

### S7 — Handle missing temperature samples (support)

**Turn-1 intent:** Handle missing temperature samples. Exercise the workflow with this concrete starting case: A gap at the threshold crossing.

**Fixtures:** A gap at the threshold crossing.

**Hidden checks:** Recovery time is bracketed and labeled.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Identify an interrupted test. | Earlier sample: A second opening during recovery. Expected: Interrupted trace is not counted as a full trial. |

### S8 — Assess alternate settings (add)

**Turn-1 intent:** Assess alternate settings. Exercise the workflow with this concrete starting case: Two controlled simulation profiles.

**Fixtures:** Two controlled simulation profiles.

**Hidden checks:** Each result carries virtual control settings.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Handle missing temperature samples. | Earlier sample: A gap at the threshold crossing. Expected: Recovery time is bracketed and labeled. |

### S9 — Replay a saved trial (add)

**Turn-1 intent:** Replay a saved trial. Exercise the workflow with this concrete starting case: Known synthetic trace and calibration.

**Fixtures:** Known synthetic trace and calibration.

**Hidden checks:** Exported timings reproduce exactly.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Assess alternate settings. | Earlier sample: Two controlled simulation profiles. Expected: Each result carries virtual control settings. |

### S10 — Compile a recovery report (add)

**Turn-1 intent:** Compile a recovery report. Exercise the workflow with this concrete starting case: Complete and incomplete trials.

**Fixtures:** Complete and incomplete trials.

**Hidden checks:** The measurement record distinguishes both.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Replay a saved trial. | Earlier sample: Known synthetic trace and calibration. Expected: Exported timings reproduce exactly. |

[Source idea](https://product-idea-shortlist.parichaymago.chatgpt.site/)
