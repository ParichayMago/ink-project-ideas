# ranked-missingness-mechanism-sandbox — Missingness mechanism sandbox

## Persona

Applied statistics researcher who can test new behavior with saved examples and report what actually happened.

## Stack

- Language: Python
- Build: python3 -m compileall -q src
- Test: python3 -m unittest discover -s tests
- Marker: pyproject.toml
- Starter: a Python entry point and unittest smoke check. Use seeded input files and deterministic view snapshots in headless sessions. Stage a locally available desktop toolkit before GUI work.

## Product thinking

My role is applied statistics researcher. I need to mask parts of a reference dataset, compare imputed results against known values, and inspect where assumptions fail.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Create a synthetic truth table** (add) | Create a synthetic truth table. Exercise the workflow with this concrete starting case: Two subgroups with fixed reference values. | Stored unmasked estimates match hand calculation. | Two subgroups with fixed reference values. | From observed results | None new |
| 2 | **Inject random missing values** (add) | Inject random missing values. Exercise the workflow with this concrete starting case: Seed and requested omission rate. | Mask is reproducible. | Seed and requested omission rate. | See S2 | None new |
| 3 | **Inject conditional missingness** (add) | Inject conditional missingness. Exercise the workflow with this concrete starting case: Omit according to threshold variable. | Missing groups reflect declared condition. | Omit according to threshold variable. | See S3 | None new |
| 4 | **Compare complete and known truth estimates** (add) | Compare complete and known truth estimates. Exercise the workflow with this concrete starting case: Reference subset and full table. | Displayed bias equals known difference. | Reference subset and full table. | See S4 | None new |
| 5 | **Evaluate simple imputation** (add) | Evaluate simple imputation. Exercise the workflow with this concrete starting case: A fixed fill policy on toy values. | Recovered estimates are auditable. | A fixed fill policy on toy values. | See S5 | None new |
| 6 | **Show subgroup inference shifts** (add) | Show subgroup inference shifts. Exercise the workflow with this concrete starting case: One underrepresented group. | Report retains denominators by subgroup. | One underrepresented group. | See S6 | None new |
| 7 | **Compare alternate missing processes** (add) | Compare alternate missing processes. Exercise the workflow with this concrete starting case: Same observations under two policies. | Each mechanism has independent settings. | Same observations under two policies. | See S7 | None new |
| 8 | **Validate held-out recovery** (reliability) | Validate held-out recovery. Exercise the workflow with this concrete starting case: Known reserve subset and recorded mask. | Evaluation uses only designated rows. | Known reserve subset and recorded mask. | See S8 | None new |
| 9 | **Run repeated trials** (add) | Run repeated trials. Exercise the workflow with this concrete starting case: Seeded batches with no repeated seed. | Aggregate and fixture counts reconcile. | Seeded batches with no repeated seed. | See S9 | None new |
| 10 | **Export an analysis replay** (add) | Export an analysis replay. Exercise the workflow with this concrete starting case: Selected policy, seed, and expected statistics. | Independent run reproduces comparison. | Selected policy, seed, and expected statistics. | See S10 | None new |

## Session plans

### S1 — Create a synthetic truth table (add)

**Turn-1 intent:** Create a synthetic truth table. Exercise the workflow with this concrete starting case: Two subgroups with fixed reference values.

**Fixtures:** Two subgroups with fixed reference values.

**Hidden checks:** Stored unmasked estimates match hand calculation.

### S2 — Inject random missing values (add)

**Turn-1 intent:** Inject random missing values. Exercise the workflow with this concrete starting case: Seed and requested omission rate.

**Fixtures:** Seed and requested omission rate.

**Hidden checks:** Mask is reproducible.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Create a synthetic truth table. | Earlier sample: Two subgroups with fixed reference values. Expected: Stored unmasked estimates match hand calculation. |

### S3 — Inject conditional missingness (add)

**Turn-1 intent:** Inject conditional missingness. Exercise the workflow with this concrete starting case: Omit according to threshold variable.

**Fixtures:** Omit according to threshold variable.

**Hidden checks:** Missing groups reflect declared condition.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Inject random missing values. | Earlier sample: Seed and requested omission rate. Expected: Mask is reproducible. |

### S4 — Compare complete and known truth estimates (add)

**Turn-1 intent:** Compare complete and known truth estimates. Exercise the workflow with this concrete starting case: Reference subset and full table.

**Fixtures:** Reference subset and full table.

**Hidden checks:** Displayed bias equals known difference.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Inject conditional missingness. | Earlier sample: Omit according to threshold variable. Expected: Missing groups reflect declared condition. |

### S5 — Evaluate simple imputation (add)

**Turn-1 intent:** Evaluate simple imputation. Exercise the workflow with this concrete starting case: A fixed fill policy on toy values.

**Fixtures:** A fixed fill policy on toy values.

**Hidden checks:** Recovered estimates are auditable.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Compare complete and known truth estimates. | Earlier sample: Reference subset and full table. Expected: Displayed bias equals known difference. |

### S6 — Show subgroup inference shifts (add)

**Turn-1 intent:** Show subgroup inference shifts. Exercise the workflow with this concrete starting case: One underrepresented group.

**Fixtures:** One underrepresented group.

**Hidden checks:** Report retains denominators by subgroup.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Evaluate simple imputation. | Earlier sample: A fixed fill policy on toy values. Expected: Recovered estimates are auditable. |

### S7 — Compare alternate missing processes (add)

**Turn-1 intent:** Compare alternate missing processes. Exercise the workflow with this concrete starting case: Same observations under two policies.

**Fixtures:** Same observations under two policies.

**Hidden checks:** Each mechanism has independent settings.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Show subgroup inference shifts. | Earlier sample: One underrepresented group. Expected: Report retains denominators by subgroup. |

### S8 — Validate held-out recovery (reliability)

**Turn-1 intent:** Validate held-out recovery. Exercise the workflow with this concrete starting case: Known reserve subset and recorded mask.

**Fixtures:** Known reserve subset and recorded mask.

**Hidden checks:** Evaluation uses only designated rows.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Compare alternate missing processes. | Earlier sample: Same observations under two policies. Expected: Each mechanism has independent settings. |

### S9 — Run repeated trials (add)

**Turn-1 intent:** Run repeated trials. Exercise the workflow with this concrete starting case: Seeded batches with no repeated seed.

**Fixtures:** Seeded batches with no repeated seed.

**Hidden checks:** Aggregate and fixture counts reconcile.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Validate held-out recovery. | Earlier sample: Known reserve subset and recorded mask. Expected: Evaluation uses only designated rows. |

### S10 — Export an analysis replay (add)

**Turn-1 intent:** Export an analysis replay. Exercise the workflow with this concrete starting case: Selected policy, seed, and expected statistics.

**Fixtures:** Selected policy, seed, and expected statistics.

**Hidden checks:** Independent run reproduces comparison.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Run repeated trials. | Earlier sample: Seeded batches with no repeated seed. Expected: Aggregate and fixture counts reconcile. |

[Source idea](https://product-idea-shortlist.parichaymago.chatgpt.site/)
