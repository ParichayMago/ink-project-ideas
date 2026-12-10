# ranked-modular-digital-twin-reconciliation — Modular digital twin reconciliation

## Persona

Simulation calibration engineer who can test new behavior with saved examples and report what actually happened.

## Stack

- Language: Python
- Build: python3 -m compileall -q src
- Test: python3 -m unittest discover -s tests
- Marker: pyproject.toml
- Starter: a Python entry point and unittest smoke check. Use seeded input files and deterministic view snapshots in headless sessions. Stage a locally available desktop toolkit before GUI work.

## Product thinking

My role is simulation calibration engineer. I need to reconcile a teaching factory model with sample observations, adjust one component, and inspect which deviations are left unexplained.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Load a toy two-stage machine** (support) | Load a toy two-stage machine. Exercise the workflow with this concrete starting case: Fixed transition times and sensor samples. | Events and timeline align. | Fixed transition times and sensor samples. | From observed results | None new |
| 2 | **Simulate an original baseline** (add) | Simulate an original baseline. Exercise the workflow with this concrete starting case: Known input demand and throughput. | Material counts are conserved. | Known input demand and throughput. | See S2 | None new |
| 3 | **Compare synthetic measurements** (add) | Compare synthetic measurements. Exercise the workflow with this concrete starting case: One known capacity mismatch. | Residual report locates the stage. | One known capacity mismatch. | See S3 | None new |
| 4 | **Adjust a single component** (add) | Adjust a single component. Exercise the workflow with this concrete starting case: Known changed service duration. | Only dependent outputs change. | Known changed service duration. | See S4 | None new |
| 5 | **Align separate virtual clocks** (add) | Align separate virtual clocks. Exercise the workflow with this concrete starting case: Moderate known clock offsets. | Comparable events match correctly. | Moderate known clock offsets. | See S5 | None new |
| 6 | **Handle missing measurements** (support) | Handle missing measurements. Exercise the workflow with this concrete starting case: One dropped sensor span. | Unknowns remain explicit. | One dropped sensor span. | See S6 | None new |
| 7 | **Compare alternative calibrations** (add) | Compare alternative calibrations. Exercise the workflow with this concrete starting case: Two fits with similar totals. | Residual profiles remain separately inspectable. | Two fits with similar totals. | See S7 | None new |
| 8 | **Test held-out conditions** (add) | Test held-out conditions. Exercise the workflow with this concrete starting case: A larger fabricated input count. | Model reproduces expected limits. | A larger fabricated input count. | See S8 | None new |
| 9 | **Persist a revised component model** (add) | Persist a revised component model. Exercise the workflow with this concrete starting case: Two revisions and provenance. | Earlier scenario still reproduces baseline. | Two revisions and provenance. | See S9 | None new |
| 10 | **Export reconciliation evidence** (add) | Export reconciliation evidence. Exercise the workflow with this concrete starting case: Approved correction and unresolved deviations. | Independent replay matches residuals. | Approved correction and unresolved deviations. | See S10 | None new |

## Session plans

### S1 — Load a toy two-stage machine (support)

**Turn-1 intent:** Load a toy two-stage machine. Exercise the workflow with this concrete starting case: Fixed transition times and sensor samples.

**Fixtures:** Fixed transition times and sensor samples.

**Hidden checks:** Events and timeline align.

### S2 — Simulate an original baseline (add)

**Turn-1 intent:** Simulate an original baseline. Exercise the workflow with this concrete starting case: Known input demand and throughput.

**Fixtures:** Known input demand and throughput.

**Hidden checks:** Material counts are conserved.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Load a toy two-stage machine. | Earlier sample: Fixed transition times and sensor samples. Expected: Events and timeline align. |

### S3 — Compare synthetic measurements (add)

**Turn-1 intent:** Compare synthetic measurements. Exercise the workflow with this concrete starting case: One known capacity mismatch.

**Fixtures:** One known capacity mismatch.

**Hidden checks:** Residual report locates the stage.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Simulate an original baseline. | Earlier sample: Known input demand and throughput. Expected: Material counts are conserved. |

### S4 — Adjust a single component (add)

**Turn-1 intent:** Adjust a single component. Exercise the workflow with this concrete starting case: Known changed service duration.

**Fixtures:** Known changed service duration.

**Hidden checks:** Only dependent outputs change.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Compare synthetic measurements. | Earlier sample: One known capacity mismatch. Expected: Residual report locates the stage. |

### S5 — Align separate virtual clocks (add)

**Turn-1 intent:** Align separate virtual clocks. Exercise the workflow with this concrete starting case: Moderate known clock offsets.

**Fixtures:** Moderate known clock offsets.

**Hidden checks:** Comparable events match correctly.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Adjust a single component. | Earlier sample: Known changed service duration. Expected: Only dependent outputs change. |

### S6 — Handle missing measurements (support)

**Turn-1 intent:** Handle missing measurements. Exercise the workflow with this concrete starting case: One dropped sensor span.

**Fixtures:** One dropped sensor span.

**Hidden checks:** Unknowns remain explicit.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Align separate virtual clocks. | Earlier sample: Moderate known clock offsets. Expected: Comparable events match correctly. |

### S7 — Compare alternative calibrations (add)

**Turn-1 intent:** Compare alternative calibrations. Exercise the workflow with this concrete starting case: Two fits with similar totals.

**Fixtures:** Two fits with similar totals.

**Hidden checks:** Residual profiles remain separately inspectable.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Handle missing measurements. | Earlier sample: One dropped sensor span. Expected: Unknowns remain explicit. |

### S8 — Test held-out conditions (add)

**Turn-1 intent:** Test held-out conditions. Exercise the workflow with this concrete starting case: A larger fabricated input count.

**Fixtures:** A larger fabricated input count.

**Hidden checks:** Model reproduces expected limits.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Compare alternative calibrations. | Earlier sample: Two fits with similar totals. Expected: Residual profiles remain separately inspectable. |

### S9 — Persist a revised component model (add)

**Turn-1 intent:** Persist a revised component model. Exercise the workflow with this concrete starting case: Two revisions and provenance.

**Fixtures:** Two revisions and provenance.

**Hidden checks:** Earlier scenario still reproduces baseline.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Test held-out conditions. | Earlier sample: A larger fabricated input count. Expected: Model reproduces expected limits. |

### S10 — Export reconciliation evidence (add)

**Turn-1 intent:** Export reconciliation evidence. Exercise the workflow with this concrete starting case: Approved correction and unresolved deviations.

**Fixtures:** Approved correction and unresolved deviations.

**Hidden checks:** Independent replay matches residuals.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Persist a revised component model. | Earlier sample: Two revisions and provenance. Expected: Earlier scenario still reproduces baseline. |

[Source idea](https://product-idea-shortlist.parichaymago.chatgpt.site/)
