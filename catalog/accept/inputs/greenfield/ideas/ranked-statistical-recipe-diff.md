# ranked-statistical-recipe-diff — Statistical recipe diff

## Persona

Data science reviewer who can test new behavior with saved examples and report what actually happened.

## Stack

- Language: Python
- Build: python3 -m compileall -q src
- Test: python3 -m unittest discover -s tests
- Marker: pyproject.toml
- Starter: a Python entry point and unittest smoke check. Use seeded input files and deterministic view snapshots in headless sessions. Stage a locally available desktop toolkit before GUI work.

## Product thinking

My role is data science reviewer. I need to compare two analysis recipes, inspect intermediate results, and isolate which transform changed the published estimate.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Load two analysis recipes** (support) | Load two analysis recipes. Exercise the workflow with this concrete starting case: Same inputs with two transform lists. | Stages match declared names. | Same inputs with two transform lists. | From observed results | None new |
| 2 | **Record intermediate outputs** (add) | Record intermediate outputs. Exercise the workflow with this concrete starting case: One filter and one aggregate step. | Outputs retain upstream ids. | One filter and one aggregate step. | See S2 | None new |
| 3 | **Isolate first difference** (add) | Isolate first difference. Exercise the workflow with this concrete starting case: A changed imputation decision. | First divergent stage is correctly named. | A changed imputation decision. | See S3 | None new |
| 4 | **Compare row-level changes** (add) | Compare row-level changes. Exercise the workflow with this concrete starting case: One row excluded for a stated reason. | Difference points to its source id. | One row excluded for a stated reason. | See S4 | None new |
| 5 | **Reconcile matching estimates** (add) | Reconcile matching estimates. Exercise the workflow with this concrete starting case: Different path produces equivalent total. | Path difference is reported independently. | Different path produces equivalent total. | See S5 | None new |
| 6 | **Trace changed thresholds** (add) | Trace changed thresholds. Exercise the workflow with this concrete starting case: One cutoff moved at a boundary. | Only intended rows are affected. | One cutoff moved at a boundary. | See S6 | None new |
| 7 | **Check time-order dependencies** (add) | Check time-order dependencies. Exercise the workflow with this concrete starting case: Two stages incorrectly re-ordered. | Validation identifies the invalid order. | Two stages incorrectly re-ordered. | See S7 | None new |
| 8 | **Retain synthetic reference fixtures** (add) | Retain synthetic reference fixtures. Exercise the workflow with this concrete starting case: Known small dataset and reference result. | Inputs can regenerate the comparison. | Known small dataset and reference result. | See S8 | None new |
| 9 | **Scale parallel recipe evaluation** (optimise) | Scale parallel recipe evaluation. Exercise the workflow with this concrete starting case: Seeded medium table with changed partition. | Parallel and sequential results agree. | Seeded medium table with changed partition. | See S9 | None new |
| 10 | **Export a reproducibility memo** (add) | Export a reproducibility memo. Exercise the workflow with this concrete starting case: Selected revised transformation and evidence. | Another process identifies same divergence. | Selected revised transformation and evidence. | See S10 | None new |

## Session plans

### S1 — Load two analysis recipes (support)

**Turn-1 intent:** Load two analysis recipes. Exercise the workflow with this concrete starting case: Same inputs with two transform lists.

**Fixtures:** Same inputs with two transform lists.

**Hidden checks:** Stages match declared names.

### S2 — Record intermediate outputs (add)

**Turn-1 intent:** Record intermediate outputs. Exercise the workflow with this concrete starting case: One filter and one aggregate step.

**Fixtures:** One filter and one aggregate step.

**Hidden checks:** Outputs retain upstream ids.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Load two analysis recipes. | Earlier sample: Same inputs with two transform lists. Expected: Stages match declared names. |

### S3 — Isolate first difference (add)

**Turn-1 intent:** Isolate first difference. Exercise the workflow with this concrete starting case: A changed imputation decision.

**Fixtures:** A changed imputation decision.

**Hidden checks:** First divergent stage is correctly named.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Record intermediate outputs. | Earlier sample: One filter and one aggregate step. Expected: Outputs retain upstream ids. |

### S4 — Compare row-level changes (add)

**Turn-1 intent:** Compare row-level changes. Exercise the workflow with this concrete starting case: One row excluded for a stated reason.

**Fixtures:** One row excluded for a stated reason.

**Hidden checks:** Difference points to its source id.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Isolate first difference. | Earlier sample: A changed imputation decision. Expected: First divergent stage is correctly named. |

### S5 — Reconcile matching estimates (add)

**Turn-1 intent:** Reconcile matching estimates. Exercise the workflow with this concrete starting case: Different path produces equivalent total.

**Fixtures:** Different path produces equivalent total.

**Hidden checks:** Path difference is reported independently.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Compare row-level changes. | Earlier sample: One row excluded for a stated reason. Expected: Difference points to its source id. |

### S6 — Trace changed thresholds (add)

**Turn-1 intent:** Trace changed thresholds. Exercise the workflow with this concrete starting case: One cutoff moved at a boundary.

**Fixtures:** One cutoff moved at a boundary.

**Hidden checks:** Only intended rows are affected.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Reconcile matching estimates. | Earlier sample: Different path produces equivalent total. Expected: Path difference is reported independently. |

### S7 — Check time-order dependencies (add)

**Turn-1 intent:** Check time-order dependencies. Exercise the workflow with this concrete starting case: Two stages incorrectly re-ordered.

**Fixtures:** Two stages incorrectly re-ordered.

**Hidden checks:** Validation identifies the invalid order.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Trace changed thresholds. | Earlier sample: One cutoff moved at a boundary. Expected: Only intended rows are affected. |

### S8 — Retain synthetic reference fixtures (add)

**Turn-1 intent:** Retain synthetic reference fixtures. Exercise the workflow with this concrete starting case: Known small dataset and reference result.

**Fixtures:** Known small dataset and reference result.

**Hidden checks:** Inputs can regenerate the comparison.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Check time-order dependencies. | Earlier sample: Two stages incorrectly re-ordered. Expected: Validation identifies the invalid order. |

### S9 — Scale parallel recipe evaluation (optimise)

**Turn-1 intent:** Scale parallel recipe evaluation. Exercise the workflow with this concrete starting case: Seeded medium table with changed partition.

**Fixtures:** Seeded medium table with changed partition.

**Hidden checks:** Parallel and sequential results agree.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Retain synthetic reference fixtures. | Earlier sample: Known small dataset and reference result. Expected: Inputs can regenerate the comparison. |

### S10 — Export a reproducibility memo (add)

**Turn-1 intent:** Export a reproducibility memo. Exercise the workflow with this concrete starting case: Selected revised transformation and evidence.

**Fixtures:** Selected revised transformation and evidence.

**Hidden checks:** Another process identifies same divergence.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Scale parallel recipe evaluation. | Earlier sample: Seeded medium table with changed partition. Expected: Parallel and sequential results agree. |

[Source idea](https://product-idea-shortlist.parichaymago.chatgpt.site/)
