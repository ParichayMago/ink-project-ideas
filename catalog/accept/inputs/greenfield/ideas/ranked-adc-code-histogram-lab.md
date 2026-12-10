# ranked-adc-code-histogram-lab — ADC code histogram lab

## Persona

Instrumentation technician who can test new behavior with saved examples and report what actually happened.

## Stack

- Language: Python
- Build: python3 -m compileall -q src
- Test: python3 -m unittest discover -s tests
- Marker: pyproject.toml
- Starter: a Python entry point and unittest smoke check. Use seeded input files and deterministic view snapshots in headless sessions. Stage a locally available desktop toolkit before GUI work.

## Product thinking

My role is instrumentation technician. I need to run a calibrated voltage ramp, inspect gaps in the code histogram, and export a repeatable measurement case.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Load a synthetic ramp trace** (support) | Load a synthetic ramp trace. Exercise the workflow with this concrete starting case: Eight codes with a known missing code. | Counts match the supplied reference. | Eight codes with a known missing code. | From observed results | None new |
| 2 | **Plot code occupancy** (add) | Plot code occupancy. Exercise the workflow with this concrete starting case: Uniform sample rate and fixed ramp. | Histogram preserves raw counts. | Uniform sample rate and fixed ramp. | See S2 | None new |
| 3 | **Fit a ramp reference** (add) | Fit a ramp reference. Exercise the workflow with this concrete starting case: Ramp with a calibrated offset. | Fitted line agrees with known endpoints. | Ramp with a calibrated offset. | See S3 | None new |
| 4 | **Compare channel traces** (add) | Compare channel traces. Exercise the workflow with this concrete starting case: Two channels with different missing codes. | Each gap is independently attributed. | Two channels with different missing codes. | See S4 | None new |
| 5 | **Detect saturation separately** (reliability) | Detect saturation separately. Exercise the workflow with this concrete starting case: Samples held at max code. | Clamped samples do not masquerade as expected bins. | Samples held at max code. | See S5 | None new |
| 6 | **Estimate repeatability** (add) | Estimate repeatability. Exercise the workflow with this concrete starting case: Three seeded ramp cycles. | Variation report cites all replicates. | Three seeded ramp cycles. | See S6 | None new |
| 7 | **Mask bad capture spans** (add) | Mask bad capture spans. Exercise the workflow with this concrete starting case: One clipped time block. | Excluded samples are still viewable. | One clipped time block. | See S7 | None new |
| 8 | **Compare ADC settings** (add) | Compare ADC settings. Exercise the workflow with this concrete starting case: Two resolutions and same voltage ramp. | Expected step widths are normalized. | Two resolutions and same voltage ramp. | See S8 | None new |
| 9 | **Scale long captures** (optimise) | Scale long captures. Exercise the workflow with this concrete starting case: One million generated code observations. | Streaming results match reference histogram. | One million generated code observations. | See S9 | None new |
| 10 | **Export a measurement case** (add) | Export a measurement case. Exercise the workflow with this concrete starting case: Approved ramp and calibration settings. | Another run reproduces the report. | Approved ramp and calibration settings. | See S10 | None new |

## Session plans

### S1 — Load a synthetic ramp trace (support)

**Turn-1 intent:** Load a synthetic ramp trace. Exercise the workflow with this concrete starting case: Eight codes with a known missing code.

**Fixtures:** Eight codes with a known missing code.

**Hidden checks:** Counts match the supplied reference.

### S2 — Plot code occupancy (add)

**Turn-1 intent:** Plot code occupancy. Exercise the workflow with this concrete starting case: Uniform sample rate and fixed ramp.

**Fixtures:** Uniform sample rate and fixed ramp.

**Hidden checks:** Histogram preserves raw counts.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Load a synthetic ramp trace. | Earlier sample: Eight codes with a known missing code. Expected: Counts match the supplied reference. |

### S3 — Fit a ramp reference (add)

**Turn-1 intent:** Fit a ramp reference. Exercise the workflow with this concrete starting case: Ramp with a calibrated offset.

**Fixtures:** Ramp with a calibrated offset.

**Hidden checks:** Fitted line agrees with known endpoints.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Plot code occupancy. | Earlier sample: Uniform sample rate and fixed ramp. Expected: Histogram preserves raw counts. |

### S4 — Compare channel traces (add)

**Turn-1 intent:** Compare channel traces. Exercise the workflow with this concrete starting case: Two channels with different missing codes.

**Fixtures:** Two channels with different missing codes.

**Hidden checks:** Each gap is independently attributed.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Fit a ramp reference. | Earlier sample: Ramp with a calibrated offset. Expected: Fitted line agrees with known endpoints. |

### S5 — Detect saturation separately (reliability)

**Turn-1 intent:** Detect saturation separately. Exercise the workflow with this concrete starting case: Samples held at max code.

**Fixtures:** Samples held at max code.

**Hidden checks:** Clamped samples do not masquerade as expected bins.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Compare channel traces. | Earlier sample: Two channels with different missing codes. Expected: Each gap is independently attributed. |

### S6 — Estimate repeatability (add)

**Turn-1 intent:** Estimate repeatability. Exercise the workflow with this concrete starting case: Three seeded ramp cycles.

**Fixtures:** Three seeded ramp cycles.

**Hidden checks:** Variation report cites all replicates.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Detect saturation separately. | Earlier sample: Samples held at max code. Expected: Clamped samples do not masquerade as expected bins. |

### S7 — Mask bad capture spans (add)

**Turn-1 intent:** Mask bad capture spans. Exercise the workflow with this concrete starting case: One clipped time block.

**Fixtures:** One clipped time block.

**Hidden checks:** Excluded samples are still viewable.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Estimate repeatability. | Earlier sample: Three seeded ramp cycles. Expected: Variation report cites all replicates. |

### S8 — Compare ADC settings (add)

**Turn-1 intent:** Compare ADC settings. Exercise the workflow with this concrete starting case: Two resolutions and same voltage ramp.

**Fixtures:** Two resolutions and same voltage ramp.

**Hidden checks:** Expected step widths are normalized.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Mask bad capture spans. | Earlier sample: One clipped time block. Expected: Excluded samples are still viewable. |

### S9 — Scale long captures (optimise)

**Turn-1 intent:** Scale long captures. Exercise the workflow with this concrete starting case: One million generated code observations.

**Fixtures:** One million generated code observations.

**Hidden checks:** Streaming results match reference histogram.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Compare ADC settings. | Earlier sample: Two resolutions and same voltage ramp. Expected: Expected step widths are normalized. |

### S10 — Export a measurement case (add)

**Turn-1 intent:** Export a measurement case. Exercise the workflow with this concrete starting case: Approved ramp and calibration settings.

**Fixtures:** Approved ramp and calibration settings.

**Hidden checks:** Another run reproduces the report.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Scale long captures. | Earlier sample: One million generated code observations. Expected: Streaming results match reference histogram. |

[Source idea](https://product-idea-shortlist.parichaymago.chatgpt.site/)
