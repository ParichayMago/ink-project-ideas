# ranked-participatory-budget-scenario-viewer — Participatory budget scenario viewer

## Persona

Community budget facilitator who can test new behavior with saved examples and report what actually happened.

## Stack

- Language: Python
- Build: python3 -m compileall -q src
- Test: python3 -m unittest discover -s tests
- Marker: pyproject.toml
- Starter: a Python entry point and unittest smoke check. Serve only on loopback when needed. Test with local HTTP fixtures and deterministic document snapshots.

## Product thinking

My role is community budget facilitator. I need to compare community budget allocations, record tradeoffs, and verify each proposal satisfies the published constraints.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Import a sample budget** (support) | Import a sample budget. Exercise the workflow with this concrete starting case: Fixed total and five eligible categories. | Categories and available amounts reconcile. | Fixed total and five eligible categories. | From observed results | None new |
| 2 | **Draft an allocation** (add) | Draft an allocation. Exercise the workflow with this concrete starting case: Three amounts with one remaining reserve. | Proposed sums match exact arithmetic. | Three amounts with one remaining reserve. | See S2 | None new |
| 3 | **Apply published constraints** (add) | Apply published constraints. Exercise the workflow with this concrete starting case: One allocation passes and one exceeds cap. | Failed rule is named. | One allocation passes and one exceeds cap. | See S3 | None new |
| 4 | **Compare alternative proposals** (add) | Compare alternative proposals. Exercise the workflow with this concrete starting case: Two different feasible allocations. | Displayed differences add to total. | Two different feasible allocations. | See S4 | None new |
| 5 | **Retain evidence for assumptions** (add) | Retain evidence for assumptions. Exercise the workflow with this concrete starting case: A cost revised from proposed to verified. | Report keeps source and date. | A cost revised from proposed to verified. | See S5 | None new |
| 6 | **Represent unresolved tradeoffs** (add) | Represent unresolved tradeoffs. Exercise the workflow with this concrete starting case: One benefit disputed by two reviewers. | Both comments attach to proposal choice. | One benefit disputed by two reviewers. | See S6 | None new |
| 7 | **Handle restricted funds** (support) | Handle restricted funds. Exercise the workflow with this concrete starting case: An earmarked amount and free reserve. | Restrictions apply to correct pool. | An earmarked amount and free reserve. | See S7 | None new |
| 8 | **Check scope changes** (add) | Check scope changes. Exercise the workflow with this concrete starting case: A withdrawn project and new request. | Available allocation updates consistently. | A withdrawn project and new request. | See S8 | None new |
| 9 | **Share a consented review snapshot** (add) | Share a consented review snapshot. Exercise the workflow with this concrete starting case: Two proposed approaches and no participant details. | Only approved details appear. | Two proposed approaches and no participant details. | See S9 | None new |
| 10 | **Export public comparison** (add) | Export public comparison. Exercise the workflow with this concrete starting case: Selected and unselected budget scenarios. | Each reproduces stated calculations. | Selected and unselected budget scenarios. | See S10 | None new |

## Session plans

### S1 — Import a sample budget (support)

**Turn-1 intent:** Import a sample budget. Exercise the workflow with this concrete starting case: Fixed total and five eligible categories.

**Fixtures:** Fixed total and five eligible categories.

**Hidden checks:** Categories and available amounts reconcile.

### S2 — Draft an allocation (add)

**Turn-1 intent:** Draft an allocation. Exercise the workflow with this concrete starting case: Three amounts with one remaining reserve.

**Fixtures:** Three amounts with one remaining reserve.

**Hidden checks:** Proposed sums match exact arithmetic.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Import a sample budget. | Earlier sample: Fixed total and five eligible categories. Expected: Categories and available amounts reconcile. |

### S3 — Apply published constraints (add)

**Turn-1 intent:** Apply published constraints. Exercise the workflow with this concrete starting case: One allocation passes and one exceeds cap.

**Fixtures:** One allocation passes and one exceeds cap.

**Hidden checks:** Failed rule is named.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Draft an allocation. | Earlier sample: Three amounts with one remaining reserve. Expected: Proposed sums match exact arithmetic. |

### S4 — Compare alternative proposals (add)

**Turn-1 intent:** Compare alternative proposals. Exercise the workflow with this concrete starting case: Two different feasible allocations.

**Fixtures:** Two different feasible allocations.

**Hidden checks:** Displayed differences add to total.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Apply published constraints. | Earlier sample: One allocation passes and one exceeds cap. Expected: Failed rule is named. |

### S5 — Retain evidence for assumptions (add)

**Turn-1 intent:** Retain evidence for assumptions. Exercise the workflow with this concrete starting case: A cost revised from proposed to verified.

**Fixtures:** A cost revised from proposed to verified.

**Hidden checks:** Report keeps source and date.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Compare alternative proposals. | Earlier sample: Two different feasible allocations. Expected: Displayed differences add to total. |

### S6 — Represent unresolved tradeoffs (add)

**Turn-1 intent:** Represent unresolved tradeoffs. Exercise the workflow with this concrete starting case: One benefit disputed by two reviewers.

**Fixtures:** One benefit disputed by two reviewers.

**Hidden checks:** Both comments attach to proposal choice.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Retain evidence for assumptions. | Earlier sample: A cost revised from proposed to verified. Expected: Report keeps source and date. |

### S7 — Handle restricted funds (support)

**Turn-1 intent:** Handle restricted funds. Exercise the workflow with this concrete starting case: An earmarked amount and free reserve.

**Fixtures:** An earmarked amount and free reserve.

**Hidden checks:** Restrictions apply to correct pool.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Represent unresolved tradeoffs. | Earlier sample: One benefit disputed by two reviewers. Expected: Both comments attach to proposal choice. |

### S8 — Check scope changes (add)

**Turn-1 intent:** Check scope changes. Exercise the workflow with this concrete starting case: A withdrawn project and new request.

**Fixtures:** A withdrawn project and new request.

**Hidden checks:** Available allocation updates consistently.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Handle restricted funds. | Earlier sample: An earmarked amount and free reserve. Expected: Restrictions apply to correct pool. |

### S9 — Share a consented review snapshot (add)

**Turn-1 intent:** Share a consented review snapshot. Exercise the workflow with this concrete starting case: Two proposed approaches and no participant details.

**Fixtures:** Two proposed approaches and no participant details.

**Hidden checks:** Only approved details appear.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Check scope changes. | Earlier sample: A withdrawn project and new request. Expected: Available allocation updates consistently. |

### S10 — Export public comparison (add)

**Turn-1 intent:** Export public comparison. Exercise the workflow with this concrete starting case: Selected and unselected budget scenarios.

**Fixtures:** Selected and unselected budget scenarios.

**Hidden checks:** Each reproduces stated calculations.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Share a consented review snapshot. | Earlier sample: Two proposed approaches and no participant details. Expected: Only approved details appear. |

[Source idea](https://product-idea-shortlist.parichaymago.chatgpt.site/)
