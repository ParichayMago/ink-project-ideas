# ranked-experiment-exclusion-multiverse — Experiment exclusion multiverse

## Persona

Experiment analyst who can test new behavior with saved examples and report what actually happened.

## Stack

- Language: Python
- Build: python3 -m compileall -q src
- Test: python3 -m unittest discover -s tests
- Marker: pyproject.toml
- Starter: a Python entry point and unittest smoke check. Use seeded input files and deterministic view snapshots in headless sessions. Stage a locally available desktop toolkit before GUI work.

## Product thinking

My role is experiment analyst. I need to edit exclusion rules against an experiment register, compare the resulting estimates, and share the selected analysis with its decisions.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Load synthetic experiment outcomes** (support) | Load synthetic experiment outcomes. Exercise the workflow with this concrete starting case: Three cohorts with known totals. | Each record maps to its cohort. | Three cohorts with known totals. | From observed results | None new |
| 2 | **Apply one exclusion rule** (add) | Apply one exclusion rule. Exercise the workflow with this concrete starting case: A marker for two predefined exclusions. | Only marked rows are removed. | A marker for two predefined exclusions. | See S2 | None new |
| 3 | **Compare several rule combinations** (add) | Compare several rule combinations. Exercise the workflow with this concrete starting case: Two independent flags and one overlapping case. | Each subset count matches reference. | Two independent flags and one overlapping case. | See S3 | None new |
| 4 | **Document rationales** (add) | Document rationales. Exercise the workflow with this concrete starting case: One missing inclusion rationale. | Unsupported choice remains marked. | One missing inclusion rationale. | See S4 | None new |
| 5 | **Fit a shared effect estimate** (add) | Fit a shared effect estimate. Exercise the workflow with this concrete starting case: Known synthetic difference between groups. | Displayed statistic matches arithmetic. | Known synthetic difference between groups. | See S5 | None new |
| 6 | **Show threshold sensitivity** (add) | Show threshold sensitivity. Exercise the workflow with this concrete starting case: Change one cutoff at boundary. | Only boundary records change. | Change one cutoff at boundary. | See S6 | None new |
| 7 | **Protect held-out records** (add) | Protect held-out records. Exercise the workflow with this concrete starting case: A frozen evaluation partition. | Fit changes cannot alter held-out membership. | A frozen evaluation partition. | See S7 | None new |
| 8 | **Retain comparison recipes** (add) | Retain comparison recipes. Exercise the workflow with this concrete starting case: Two saved rule sets. | Both rerun against same source revision. | Two saved rule sets. | See S8 | None new |
| 9 | **Scale cohort comparisons** (optimise) | Scale cohort comparisons. Exercise the workflow with this concrete starting case: Seeded trials with sparse missingness. | Batch output agrees with individual jobs. | Seeded trials with sparse missingness. | See S9 | None new |
| 10 | **Export comparison evidence** (add) | Export comparison evidence. Exercise the workflow with this concrete starting case: Original counts and excluded ids. | Reviewable package reproduces estimates. | Original counts and excluded ids. | See S10 | None new |

## Session plans

### S1 — Load synthetic experiment outcomes (support)

**Turn-1 intent:** Load synthetic experiment outcomes. Exercise the workflow with this concrete starting case: Three cohorts with known totals.

**Fixtures:** Three cohorts with known totals.

**Hidden checks:** Each record maps to its cohort.

### S2 — Apply one exclusion rule (add)

**Turn-1 intent:** Apply one exclusion rule. Exercise the workflow with this concrete starting case: A marker for two predefined exclusions.

**Fixtures:** A marker for two predefined exclusions.

**Hidden checks:** Only marked rows are removed.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Load synthetic experiment outcomes. | Earlier sample: Three cohorts with known totals. Expected: Each record maps to its cohort. |

### S3 — Compare several rule combinations (add)

**Turn-1 intent:** Compare several rule combinations. Exercise the workflow with this concrete starting case: Two independent flags and one overlapping case.

**Fixtures:** Two independent flags and one overlapping case.

**Hidden checks:** Each subset count matches reference.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Apply one exclusion rule. | Earlier sample: A marker for two predefined exclusions. Expected: Only marked rows are removed. |

### S4 — Document rationales (add)

**Turn-1 intent:** Document rationales. Exercise the workflow with this concrete starting case: One missing inclusion rationale.

**Fixtures:** One missing inclusion rationale.

**Hidden checks:** Unsupported choice remains marked.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Compare several rule combinations. | Earlier sample: Two independent flags and one overlapping case. Expected: Each subset count matches reference. |

### S5 — Fit a shared effect estimate (add)

**Turn-1 intent:** Fit a shared effect estimate. Exercise the workflow with this concrete starting case: Known synthetic difference between groups.

**Fixtures:** Known synthetic difference between groups.

**Hidden checks:** Displayed statistic matches arithmetic.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Document rationales. | Earlier sample: One missing inclusion rationale. Expected: Unsupported choice remains marked. |

### S6 — Show threshold sensitivity (add)

**Turn-1 intent:** Show threshold sensitivity. Exercise the workflow with this concrete starting case: Change one cutoff at boundary.

**Fixtures:** Change one cutoff at boundary.

**Hidden checks:** Only boundary records change.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Fit a shared effect estimate. | Earlier sample: Known synthetic difference between groups. Expected: Displayed statistic matches arithmetic. |

### S7 — Protect held-out records (add)

**Turn-1 intent:** Protect held-out records. Exercise the workflow with this concrete starting case: A frozen evaluation partition.

**Fixtures:** A frozen evaluation partition.

**Hidden checks:** Fit changes cannot alter held-out membership.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Show threshold sensitivity. | Earlier sample: Change one cutoff at boundary. Expected: Only boundary records change. |

### S8 — Retain comparison recipes (add)

**Turn-1 intent:** Retain comparison recipes. Exercise the workflow with this concrete starting case: Two saved rule sets.

**Fixtures:** Two saved rule sets.

**Hidden checks:** Both rerun against same source revision.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Protect held-out records. | Earlier sample: A frozen evaluation partition. Expected: Fit changes cannot alter held-out membership. |

### S9 — Scale cohort comparisons (optimise)

**Turn-1 intent:** Scale cohort comparisons. Exercise the workflow with this concrete starting case: Seeded trials with sparse missingness.

**Fixtures:** Seeded trials with sparse missingness.

**Hidden checks:** Batch output agrees with individual jobs.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Retain comparison recipes. | Earlier sample: Two saved rule sets. Expected: Both rerun against same source revision. |

### S10 — Export comparison evidence (add)

**Turn-1 intent:** Export comparison evidence. Exercise the workflow with this concrete starting case: Original counts and excluded ids.

**Fixtures:** Original counts and excluded ids.

**Hidden checks:** Reviewable package reproduces estimates.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Scale cohort comparisons. | Earlier sample: Seeded trials with sparse missingness. Expected: Batch output agrees with individual jobs. |

[Source idea](https://product-idea-shortlist.parichaymago.chatgpt.site/)
