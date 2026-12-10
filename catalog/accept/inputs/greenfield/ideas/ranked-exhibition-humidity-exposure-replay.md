# ranked-exhibition-humidity-exposure-replay — Exhibition humidity exposure replay

## Persona

Conservation technician who can test new behavior with saved examples and report what actually happened.

## Stack

- Language: Python
- Build: python3 -m compileall -q src
- Test: python3 -m unittest discover -s tests
- Marker: pyproject.toml
- Starter: a Python entry point and unittest smoke check. Use seeded input files and deterministic view snapshots in headless sessions. Stage a locally available desktop toolkit before GUI work.

## Product thinking

My role is conservation technician. I need to replay recorded storage conditions along an exhibit object's route and verify which intervals exceeded the approved profile.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Load synthetic case humidity** (support) | Load synthetic case humidity. Exercise the workflow with this concrete starting case: Three sensors with time samples. | Device identity and units are visible. | Three sensors with time samples. | From observed results | None new |
| 2 | **Assign time-dependent artifact location** (add) | Assign time-dependent artifact location. Exercise the workflow with this concrete starting case: One movement between cases. | Each timestamp uses correct case. | One movement between cases. | See S2 | None new |
| 3 | **Compute exposure durations** (add) | Compute exposure durations. Exercise the workflow with this concrete starting case: Fixed threshold with two violations. | Duration matches reference calculations. | Fixed threshold with two violations. | See S3 | None new |
| 4 | **Apply calibration revisions** (add) | Apply calibration revisions. Exercise the workflow with this concrete starting case: Known offset changes at a date. | Old and new readings keep effective calibration. | Known offset changes at a date. | See S4 | None new |
| 5 | **Handle unmonitored transport** (support) | Handle unmonitored transport. Exercise the workflow with this concrete starting case: A two-hour gap between cases. | Exposure gap stays unmeasured. | A two-hour gap between cases. | See S5 | None new |
| 6 | **Compare alternative moves** (add) | Compare alternative moves. Exercise the workflow with this concrete starting case: One proposed later move under same conditions. | Comparison isolates schedule effect. | One proposed later move under same conditions. | See S6 | None new |
| 7 | **Review repeated exposure** (add) | Review repeated exposure. Exercise the workflow with this concrete starting case: Series of short excursions. | Grouped and separate events are distinguishable. | Series of short excursions. | See S7 | None new |
| 8 | **Aggregate over a show period** (add) | Aggregate over a show period. Exercise the workflow with this concrete starting case: Known placements with overlap. | Total time is counted once per artifact. | Known placements with overlap. | See S8 | None new |
| 9 | **Save historical record** (add) | Save historical record. Exercise the workflow with this concrete starting case: Later correction to sensor metadata. | Previously reviewed comparison stays reproducible. | Later correction to sensor metadata. | See S9 | None new |
| 10 | **Export preservation evidence** (add) | Export preservation evidence. Exercise the workflow with this concrete starting case: Approved conditions and incomplete intervals. | Report traces each event to relevant sensor. | Approved conditions and incomplete intervals. | See S10 | None new |

## Session plans

### S1 — Load synthetic case humidity (support)

**Turn-1 intent:** Load synthetic case humidity. Exercise the workflow with this concrete starting case: Three sensors with time samples.

**Fixtures:** Three sensors with time samples.

**Hidden checks:** Device identity and units are visible.

### S2 — Assign time-dependent artifact location (add)

**Turn-1 intent:** Assign time-dependent artifact location. Exercise the workflow with this concrete starting case: One movement between cases.

**Fixtures:** One movement between cases.

**Hidden checks:** Each timestamp uses correct case.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Load synthetic case humidity. | Earlier sample: Three sensors with time samples. Expected: Device identity and units are visible. |

### S3 — Compute exposure durations (add)

**Turn-1 intent:** Compute exposure durations. Exercise the workflow with this concrete starting case: Fixed threshold with two violations.

**Fixtures:** Fixed threshold with two violations.

**Hidden checks:** Duration matches reference calculations.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Assign time-dependent artifact location. | Earlier sample: One movement between cases. Expected: Each timestamp uses correct case. |

### S4 — Apply calibration revisions (add)

**Turn-1 intent:** Apply calibration revisions. Exercise the workflow with this concrete starting case: Known offset changes at a date.

**Fixtures:** Known offset changes at a date.

**Hidden checks:** Old and new readings keep effective calibration.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Compute exposure durations. | Earlier sample: Fixed threshold with two violations. Expected: Duration matches reference calculations. |

### S5 — Handle unmonitored transport (support)

**Turn-1 intent:** Handle unmonitored transport. Exercise the workflow with this concrete starting case: A two-hour gap between cases.

**Fixtures:** A two-hour gap between cases.

**Hidden checks:** Exposure gap stays unmeasured.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Apply calibration revisions. | Earlier sample: Known offset changes at a date. Expected: Old and new readings keep effective calibration. |

### S6 — Compare alternative moves (add)

**Turn-1 intent:** Compare alternative moves. Exercise the workflow with this concrete starting case: One proposed later move under same conditions.

**Fixtures:** One proposed later move under same conditions.

**Hidden checks:** Comparison isolates schedule effect.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Handle unmonitored transport. | Earlier sample: A two-hour gap between cases. Expected: Exposure gap stays unmeasured. |

### S7 — Review repeated exposure (add)

**Turn-1 intent:** Review repeated exposure. Exercise the workflow with this concrete starting case: Series of short excursions.

**Fixtures:** Series of short excursions.

**Hidden checks:** Grouped and separate events are distinguishable.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Compare alternative moves. | Earlier sample: One proposed later move under same conditions. Expected: Comparison isolates schedule effect. |

### S8 — Aggregate over a show period (add)

**Turn-1 intent:** Aggregate over a show period. Exercise the workflow with this concrete starting case: Known placements with overlap.

**Fixtures:** Known placements with overlap.

**Hidden checks:** Total time is counted once per artifact.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Review repeated exposure. | Earlier sample: Series of short excursions. Expected: Grouped and separate events are distinguishable. |

### S9 — Save historical record (add)

**Turn-1 intent:** Save historical record. Exercise the workflow with this concrete starting case: Later correction to sensor metadata.

**Fixtures:** Later correction to sensor metadata.

**Hidden checks:** Previously reviewed comparison stays reproducible.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Aggregate over a show period. | Earlier sample: Known placements with overlap. Expected: Total time is counted once per artifact. |

### S10 — Export preservation evidence (add)

**Turn-1 intent:** Export preservation evidence. Exercise the workflow with this concrete starting case: Approved conditions and incomplete intervals.

**Fixtures:** Approved conditions and incomplete intervals.

**Hidden checks:** Report traces each event to relevant sensor.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Save historical record. | Earlier sample: Later correction to sensor metadata. Expected: Previously reviewed comparison stays reproducible. |

[Source idea](https://product-idea-shortlist.parichaymago.chatgpt.site/)
