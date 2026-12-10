# ranked-grant-restriction-cost-planner — Grant restriction cost planner

## Persona

Grant coordinator who can test new behavior with saved examples and report what actually happened.

## Stack

- Language: Python
- Build: python3 -m compileall -q src
- Test: python3 -m unittest discover -s tests
- Marker: pyproject.toml
- Starter: a Python entry point and unittest smoke check. Serve only on loopback when needed. Test with local HTTP fixtures and deterministic document snapshots.

## Product thinking

My role is grant coordinator. I need to match restricted grants to proposed expenses, revise an allocation with a recorded justification, and verify the report from receipts.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Read example grants and costs** (support) | Read example grants and costs. Exercise the workflow with this concrete starting case: Two grant categories and three expense types. | Allowed scopes are visible. | Two grant categories and three expense types. | From observed results | None new |
| 2 | **Allocate one eligible expense** (add) | Allocate one eligible expense. Exercise the workflow with this concrete starting case: One dated cost and suitable grant. | Allocation reduces available balance. | One dated cost and suitable grant. | See S2 | None new |
| 3 | **Reject ineligible periods** (reliability) | Reject ineligible periods. Exercise the workflow with this concrete starting case: Cost outside allowed dates. | Rejection references its condition. | Cost outside allowed dates. | See S3 | None new |
| 4 | **Split a cost across grants** (add) | Split a cost across grants. Exercise the workflow with this concrete starting case: Uneven cents across two awards. | Allocations add to the expense exactly. | Uneven cents across two awards. | See S4 | None new |
| 5 | **Track required approvals** (add) | Track required approvals. Exercise the workflow with this concrete starting case: Two allocations with different signoff. | Draft and approved balances are distinct. | Two allocations with different signoff. | See S5 | None new |
| 6 | **Compare budget scenarios** (add) | Compare budget scenarios. Exercise the workflow with this concrete starting case: One new restriction on shared costs. | Affected choices explain the rule. | One new restriction on shared costs. | See S6 | None new |
| 7 | **Handle a receipt correction** (support) | Handle a receipt correction. Exercise the workflow with this concrete starting case: A previously approved amount revised. | Audit preserves the original entry. | A previously approved amount revised. | See S7 | None new |
| 8 | **Review a blocked proposal** (add) | Review a blocked proposal. Exercise the workflow with this concrete starting case: Overlapping grants and missing evidence. | Both eligibility and evidence failures appear. | Overlapping grants and missing evidence. | See S8 | None new |
| 9 | **Reproduce an annual report** (add) | Reproduce an annual report. Exercise the workflow with this concrete starting case: Seeded list with adjustments. | Totals reconcile to dated source rows. | Seeded list with adjustments. | See S9 | None new |
| 10 | **Export allocation records** (add) | Export allocation records. Exercise the workflow with this concrete starting case: Approved and conditional lines. | Each report line retains document references. | Approved and conditional lines. | See S10 | None new |

## Session plans

### S1 — Read example grants and costs (support)

**Turn-1 intent:** Read example grants and costs. Exercise the workflow with this concrete starting case: Two grant categories and three expense types.

**Fixtures:** Two grant categories and three expense types.

**Hidden checks:** Allowed scopes are visible.

### S2 — Allocate one eligible expense (add)

**Turn-1 intent:** Allocate one eligible expense. Exercise the workflow with this concrete starting case: One dated cost and suitable grant.

**Fixtures:** One dated cost and suitable grant.

**Hidden checks:** Allocation reduces available balance.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Read example grants and costs. | Earlier sample: Two grant categories and three expense types. Expected: Allowed scopes are visible. |

### S3 — Reject ineligible periods (reliability)

**Turn-1 intent:** Reject ineligible periods. Exercise the workflow with this concrete starting case: Cost outside allowed dates.

**Fixtures:** Cost outside allowed dates.

**Hidden checks:** Rejection references its condition.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Allocate one eligible expense. | Earlier sample: One dated cost and suitable grant. Expected: Allocation reduces available balance. |

### S4 — Split a cost across grants (add)

**Turn-1 intent:** Split a cost across grants. Exercise the workflow with this concrete starting case: Uneven cents across two awards.

**Fixtures:** Uneven cents across two awards.

**Hidden checks:** Allocations add to the expense exactly.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Reject ineligible periods. | Earlier sample: Cost outside allowed dates. Expected: Rejection references its condition. |

### S5 — Track required approvals (add)

**Turn-1 intent:** Track required approvals. Exercise the workflow with this concrete starting case: Two allocations with different signoff.

**Fixtures:** Two allocations with different signoff.

**Hidden checks:** Draft and approved balances are distinct.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Split a cost across grants. | Earlier sample: Uneven cents across two awards. Expected: Allocations add to the expense exactly. |

### S6 — Compare budget scenarios (add)

**Turn-1 intent:** Compare budget scenarios. Exercise the workflow with this concrete starting case: One new restriction on shared costs.

**Fixtures:** One new restriction on shared costs.

**Hidden checks:** Affected choices explain the rule.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Track required approvals. | Earlier sample: Two allocations with different signoff. Expected: Draft and approved balances are distinct. |

### S7 — Handle a receipt correction (support)

**Turn-1 intent:** Handle a receipt correction. Exercise the workflow with this concrete starting case: A previously approved amount revised.

**Fixtures:** A previously approved amount revised.

**Hidden checks:** Audit preserves the original entry.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Compare budget scenarios. | Earlier sample: One new restriction on shared costs. Expected: Affected choices explain the rule. |

### S8 — Review a blocked proposal (add)

**Turn-1 intent:** Review a blocked proposal. Exercise the workflow with this concrete starting case: Overlapping grants and missing evidence.

**Fixtures:** Overlapping grants and missing evidence.

**Hidden checks:** Both eligibility and evidence failures appear.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Handle a receipt correction. | Earlier sample: A previously approved amount revised. Expected: Audit preserves the original entry. |

### S9 — Reproduce an annual report (add)

**Turn-1 intent:** Reproduce an annual report. Exercise the workflow with this concrete starting case: Seeded list with adjustments.

**Fixtures:** Seeded list with adjustments.

**Hidden checks:** Totals reconcile to dated source rows.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Review a blocked proposal. | Earlier sample: Overlapping grants and missing evidence. Expected: Both eligibility and evidence failures appear. |

### S10 — Export allocation records (add)

**Turn-1 intent:** Export allocation records. Exercise the workflow with this concrete starting case: Approved and conditional lines.

**Fixtures:** Approved and conditional lines.

**Hidden checks:** Each report line retains document references.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Reproduce an annual report. | Earlier sample: Seeded list with adjustments. Expected: Totals reconcile to dated source rows. |

[Source idea](https://product-idea-shortlist.parichaymago.chatgpt.site/)
