# ranked-settlement-duration-waterfall — Settlement duration waterfall

## Persona

Finance operations analyst who can test new behavior with saved examples and report what actually happened.

## Stack

- Language: Python
- Build: python3 -m compileall -q src
- Test: python3 -m unittest discover -s tests
- Marker: pyproject.toml
- Starter: a Python entry point and unittest smoke check. Use seeded input files and deterministic view snapshots in headless sessions. Stage a locally available desktop toolkit before GUI work.

## Product thinking

My role is finance operations analyst. I need to check an expected payment date, inspect where the actual settlement stalled, then reproduce the cash timing from source records.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Read settlement events** (support) | Read settlement events. Exercise the workflow with this concrete starting case: One fictional invoice with five events. | Postings retain timestamps. | One fictional invoice with five events. | From observed results | None new |
| 2 | **Measure phase intervals** (add) | Measure phase intervals. Exercise the workflow with this concrete starting case: Known review and clearing durations. | Totals sum to observed elapsed time. | Known review and clearing durations. | See S2 | None new |
| 3 | **Separate holds from processing** (add) | Separate holds from processing. Exercise the workflow with this concrete starting case: A suspended transaction and resumption. | Hold is an explicit phase. | A suspended transaction and resumption. | See S3 | None new |
| 4 | **Handle out-of-order events** (support) | Handle out-of-order events. Exercise the workflow with this concrete starting case: Delayed notification with earlier event time. | Logical timeline uses recorded event order. | Delayed notification with earlier event time. | See S4 | None new |
| 5 | **Reconcile partial amounts** (add) | Reconcile partial amounts. Exercise the workflow with this concrete starting case: Two installments and single fee. | Net received amount matches ledger. | Two installments and single fee. | See S5 | None new |
| 6 | **Compare settlement routes** (add) | Compare settlement routes. Exercise the workflow with this concrete starting case: Two channels with known latency differences. | Attribution identifies the differing phase. | Two channels with known latency differences. | See S6 | None new |
| 7 | **Flag missing confirmation** (add) | Flag missing confirmation. Exercise the workflow with this concrete starting case: A paid item with no acknowledgment. | Unconfirmed duration stays open. | A paid item with no acknowledgment. | See S7 | None new |
| 8 | **Review disputed timestamps** (add) | Review disputed timestamps. Exercise the workflow with this concrete starting case: Two sources disagree by hours. | Both appear with resolution reason. | Two sources disagree by hours. | See S8 | None new |
| 9 | **Aggregate monthly cohorts** (add) | Aggregate monthly cohorts. Exercise the workflow with this concrete starting case: Seeded group with canceled transaction. | Canceled status remains separate from settled. | Seeded group with canceled transaction. | See S9 | None new |
| 10 | **Export a reproducible bridge** (add) | Export a reproducible bridge. Exercise the workflow with this concrete starting case: Source events and calculation policy. | Independent run reproduces amounts and timing. | Source events and calculation policy. | See S10 | None new |

## Session plans

### S1 — Read settlement events (support)

**Turn-1 intent:** Read settlement events. Exercise the workflow with this concrete starting case: One fictional invoice with five events.

**Fixtures:** One fictional invoice with five events.

**Hidden checks:** Postings retain timestamps.

### S2 — Measure phase intervals (add)

**Turn-1 intent:** Measure phase intervals. Exercise the workflow with this concrete starting case: Known review and clearing durations.

**Fixtures:** Known review and clearing durations.

**Hidden checks:** Totals sum to observed elapsed time.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Read settlement events. | Earlier sample: One fictional invoice with five events. Expected: Postings retain timestamps. |

### S3 — Separate holds from processing (add)

**Turn-1 intent:** Separate holds from processing. Exercise the workflow with this concrete starting case: A suspended transaction and resumption.

**Fixtures:** A suspended transaction and resumption.

**Hidden checks:** Hold is an explicit phase.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Measure phase intervals. | Earlier sample: Known review and clearing durations. Expected: Totals sum to observed elapsed time. |

### S4 — Handle out-of-order events (support)

**Turn-1 intent:** Handle out-of-order events. Exercise the workflow with this concrete starting case: Delayed notification with earlier event time.

**Fixtures:** Delayed notification with earlier event time.

**Hidden checks:** Logical timeline uses recorded event order.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Separate holds from processing. | Earlier sample: A suspended transaction and resumption. Expected: Hold is an explicit phase. |

### S5 — Reconcile partial amounts (add)

**Turn-1 intent:** Reconcile partial amounts. Exercise the workflow with this concrete starting case: Two installments and single fee.

**Fixtures:** Two installments and single fee.

**Hidden checks:** Net received amount matches ledger.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Handle out-of-order events. | Earlier sample: Delayed notification with earlier event time. Expected: Logical timeline uses recorded event order. |

### S6 — Compare settlement routes (add)

**Turn-1 intent:** Compare settlement routes. Exercise the workflow with this concrete starting case: Two channels with known latency differences.

**Fixtures:** Two channels with known latency differences.

**Hidden checks:** Attribution identifies the differing phase.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Reconcile partial amounts. | Earlier sample: Two installments and single fee. Expected: Net received amount matches ledger. |

### S7 — Flag missing confirmation (add)

**Turn-1 intent:** Flag missing confirmation. Exercise the workflow with this concrete starting case: A paid item with no acknowledgment.

**Fixtures:** A paid item with no acknowledgment.

**Hidden checks:** Unconfirmed duration stays open.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Compare settlement routes. | Earlier sample: Two channels with known latency differences. Expected: Attribution identifies the differing phase. |

### S8 — Review disputed timestamps (add)

**Turn-1 intent:** Review disputed timestamps. Exercise the workflow with this concrete starting case: Two sources disagree by hours.

**Fixtures:** Two sources disagree by hours.

**Hidden checks:** Both appear with resolution reason.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Flag missing confirmation. | Earlier sample: A paid item with no acknowledgment. Expected: Unconfirmed duration stays open. |

### S9 — Aggregate monthly cohorts (add)

**Turn-1 intent:** Aggregate monthly cohorts. Exercise the workflow with this concrete starting case: Seeded group with canceled transaction.

**Fixtures:** Seeded group with canceled transaction.

**Hidden checks:** Canceled status remains separate from settled.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Review disputed timestamps. | Earlier sample: Two sources disagree by hours. Expected: Both appear with resolution reason. |

### S10 — Export a reproducible bridge (add)

**Turn-1 intent:** Export a reproducible bridge. Exercise the workflow with this concrete starting case: Source events and calculation policy.

**Fixtures:** Source events and calculation policy.

**Hidden checks:** Independent run reproduces amounts and timing.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Aggregate monthly cohorts. | Earlier sample: Seeded group with canceled transaction. Expected: Canceled status remains separate from settled. |

[Source idea](https://product-idea-shortlist.parichaymago.chatgpt.site/)
