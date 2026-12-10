# ranked-heat-recovery-design-comparer — Heat recovery design comparer

## Persona

Energy modeling technician who can test new behavior with saved examples and report what actually happened.

## Stack

- Language: Python
- Build: python3 -m compileall -q src
- Test: python3 -m unittest discover -s tests
- Marker: pyproject.toml
- Starter: a Python entry point and unittest smoke check. Use seeded input files and deterministic view snapshots in headless sessions. Stage a locally available desktop toolkit before GUI work.

## Product thinking

My role is energy modeling technician. I need to import measured temperature and flow conditions, compare heat-recovery alternatives, and inspect why two results differ.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Read a synthetic flow profile** (support) | Read a synthetic flow profile. Exercise the workflow with this concrete starting case: Measured inflow and ambient conditions. | Temperatures and units normalize. | Measured inflow and ambient conditions. | From observed results | None new |
| 2 | **Compute a baseline energy balance** (add) | Compute a baseline energy balance. Exercise the workflow with this concrete starting case: Reference steady heat transfer case. | Result matches known balance. | Reference steady heat transfer case. | See S2 | None new |
| 3 | **Model a recovery option** (add) | Model a recovery option. Exercise the workflow with this concrete starting case: Fixed transfer efficiency fixture. | Recovered energy matches reference. | Fixed transfer efficiency fixture. | See S3 | None new |
| 4 | **Compare two exchanger assumptions** (add) | Compare two exchanger assumptions. Exercise the workflow with this concrete starting case: Same record and alternate effectiveness. | Differences are attributable to parameter. | Same record and alternate effectiveness. | See S4 | None new |
| 5 | **Handle missing sensors** (support) | Handle missing sensors. Exercise the workflow with this concrete starting case: Flow value absent in part of profile. | Energy bound reports coverage. | Flow value absent in part of profile. | See S5 | None new |
| 6 | **Tune a simple calibration** (add) | Tune a simple calibration. Exercise the workflow with this concrete starting case: Known target and adjustable model constant. | Held-out calculation agrees within tolerance. | Known target and adjustable model constant. | See S6 | None new |
| 7 | **Compare season scenarios** (add) | Compare season scenarios. Exercise the workflow with this concrete starting case: Two demand windows with shared baseline. | Results display source periods. | Two demand windows with shared baseline. | See S7 | None new |
| 8 | **Detect incompatible units** (reliability) | Detect incompatible units. Exercise the workflow with this concrete starting case: Mixed-flow input columns. | Wrong dimension is diagnosed. | Mixed-flow input columns. | See S8 | None new |
| 9 | **Propagate measured uncertainty** (add) | Propagate measured uncertainty. Exercise the workflow with this concrete starting case: Two correlated readings. | Output reflects the stated relationship. | Two correlated readings. | See S9 | None new |
| 10 | **Export a reproducible study** (add) | Export a reproducible study. Exercise the workflow with this concrete starting case: Approved assumptions and measurements. | Comparison regenerates without external inputs. | Approved assumptions and measurements. | See S10 | None new |

## Session plans

### S1 — Read a synthetic flow profile (support)

**Turn-1 intent:** Read a synthetic flow profile. Exercise the workflow with this concrete starting case: Measured inflow and ambient conditions.

**Fixtures:** Measured inflow and ambient conditions.

**Hidden checks:** Temperatures and units normalize.

### S2 — Compute a baseline energy balance (add)

**Turn-1 intent:** Compute a baseline energy balance. Exercise the workflow with this concrete starting case: Reference steady heat transfer case.

**Fixtures:** Reference steady heat transfer case.

**Hidden checks:** Result matches known balance.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Read a synthetic flow profile. | Earlier sample: Measured inflow and ambient conditions. Expected: Temperatures and units normalize. |

### S3 — Model a recovery option (add)

**Turn-1 intent:** Model a recovery option. Exercise the workflow with this concrete starting case: Fixed transfer efficiency fixture.

**Fixtures:** Fixed transfer efficiency fixture.

**Hidden checks:** Recovered energy matches reference.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Compute a baseline energy balance. | Earlier sample: Reference steady heat transfer case. Expected: Result matches known balance. |

### S4 — Compare two exchanger assumptions (add)

**Turn-1 intent:** Compare two exchanger assumptions. Exercise the workflow with this concrete starting case: Same record and alternate effectiveness.

**Fixtures:** Same record and alternate effectiveness.

**Hidden checks:** Differences are attributable to parameter.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Model a recovery option. | Earlier sample: Fixed transfer efficiency fixture. Expected: Recovered energy matches reference. |

### S5 — Handle missing sensors (support)

**Turn-1 intent:** Handle missing sensors. Exercise the workflow with this concrete starting case: Flow value absent in part of profile.

**Fixtures:** Flow value absent in part of profile.

**Hidden checks:** Energy bound reports coverage.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Compare two exchanger assumptions. | Earlier sample: Same record and alternate effectiveness. Expected: Differences are attributable to parameter. |

### S6 — Tune a simple calibration (add)

**Turn-1 intent:** Tune a simple calibration. Exercise the workflow with this concrete starting case: Known target and adjustable model constant.

**Fixtures:** Known target and adjustable model constant.

**Hidden checks:** Held-out calculation agrees within tolerance.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Handle missing sensors. | Earlier sample: Flow value absent in part of profile. Expected: Energy bound reports coverage. |

### S7 — Compare season scenarios (add)

**Turn-1 intent:** Compare season scenarios. Exercise the workflow with this concrete starting case: Two demand windows with shared baseline.

**Fixtures:** Two demand windows with shared baseline.

**Hidden checks:** Results display source periods.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Tune a simple calibration. | Earlier sample: Known target and adjustable model constant. Expected: Held-out calculation agrees within tolerance. |

### S8 — Detect incompatible units (reliability)

**Turn-1 intent:** Detect incompatible units. Exercise the workflow with this concrete starting case: Mixed-flow input columns.

**Fixtures:** Mixed-flow input columns.

**Hidden checks:** Wrong dimension is diagnosed.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Compare season scenarios. | Earlier sample: Two demand windows with shared baseline. Expected: Results display source periods. |

### S9 — Propagate measured uncertainty (add)

**Turn-1 intent:** Propagate measured uncertainty. Exercise the workflow with this concrete starting case: Two correlated readings.

**Fixtures:** Two correlated readings.

**Hidden checks:** Output reflects the stated relationship.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Detect incompatible units. | Earlier sample: Mixed-flow input columns. Expected: Wrong dimension is diagnosed. |

### S10 — Export a reproducible study (add)

**Turn-1 intent:** Export a reproducible study. Exercise the workflow with this concrete starting case: Approved assumptions and measurements.

**Fixtures:** Approved assumptions and measurements.

**Hidden checks:** Comparison regenerates without external inputs.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Propagate measured uncertainty. | Earlier sample: Two correlated readings. Expected: Output reflects the stated relationship. |

[Source idea](https://product-idea-shortlist.parichaymago.chatgpt.site/)
