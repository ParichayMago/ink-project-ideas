# ranked-bin-count-discrepancy-walk — Bin count discrepancy walk

## Persona

Inventory supervisor who can test new behavior with saved examples and report what actually happened.

## Stack

- Language: TypeScript / Node.js
- Build: node --check src/main.ts
- Test: node --test
- Marker: package.json
- Starter: a Node.js package with a TypeScript entry point and a node:test smoke check. Build the mobile workflow in a local, mobile-sized browser interface. Use scripted viewport and interaction fixtures within the offline harness.

## Product thinking

My role is inventory supervisor. I need to walk a discrepancy route, scan affected bins, record inaccessible stock separately, and reconcile results with the previous count.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Load a count route** (support) | Load a count route. Exercise the workflow with this concrete starting case: Three bins and six synthetic items. | Original counts are visible. | Three bins and six synthetic items. | From observed results | None new |
| 2 | **Scan a mock bin label** (add) | Scan a mock bin label. Exercise the workflow with this concrete starting case: Two similar codes. | Exact code resolves unambiguously. | Two similar codes. | See S2 | None new |
| 3 | **Record observed quantities** (add) | Record observed quantities. Exercise the workflow with this concrete starting case: One counted and one inaccessible bin. | Inaccessible never becomes zero. | One counted and one inaccessible bin. | See S3 | None new |
| 4 | **Compare prior totals** (add) | Compare prior totals. Exercise the workflow with this concrete starting case: One missing unit and one surplus. | Both appear with signed changes. | One missing unit and one surplus. | See S4 | None new |
| 5 | **Log mixed package units** (add) | Log mixed package units. Exercise the workflow with this concrete starting case: Cartons and individual units in one item. | Counts normalize using explicit pack size. | Cartons and individual units in one item. | See S5 | None new |
| 6 | **Stage an offline recount** (add) | Stage an offline recount. Exercise the workflow with this concrete starting case: Device loses connectivity mid-route. | Progress remains available locally. | Device loses connectivity mid-route. | See S6 | None new |
| 7 | **Merge a second count pass** (add) | Merge a second count pass. Exercise the workflow with this concrete starting case: Two conflicting totals for a bin. | Both counts remain in review. | Two conflicting totals for a bin. | See S7 | None new |
| 8 | **Approve an adjustment** (add) | Approve an adjustment. Exercise the workflow with this concrete starting case: Reconciled difference with explanation. | Stock ledger records one approved event. | Reconciled difference with explanation. | See S8 | None new |
| 9 | **Resume a partial walk** (add) | Resume a partial walk. Exercise the workflow with this concrete starting case: Route paused after one bin. | Completed bin is skipped by default. | Route paused after one bin. | See S9 | None new |
| 10 | **Export count evidence** (add) | Export count evidence. Exercise the workflow with this concrete starting case: Approved changes plus skipped entries. | Counts are traceable to source scans. | Approved changes plus skipped entries. | See S10 | None new |

## Session plans

### S1 — Load a count route (support)

**Turn-1 intent:** Load a count route. Exercise the workflow with this concrete starting case: Three bins and six synthetic items.

**Fixtures:** Three bins and six synthetic items.

**Hidden checks:** Original counts are visible.

### S2 — Scan a mock bin label (add)

**Turn-1 intent:** Scan a mock bin label. Exercise the workflow with this concrete starting case: Two similar codes.

**Fixtures:** Two similar codes.

**Hidden checks:** Exact code resolves unambiguously.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Load a count route. | Earlier sample: Three bins and six synthetic items. Expected: Original counts are visible. |

### S3 — Record observed quantities (add)

**Turn-1 intent:** Record observed quantities. Exercise the workflow with this concrete starting case: One counted and one inaccessible bin.

**Fixtures:** One counted and one inaccessible bin.

**Hidden checks:** Inaccessible never becomes zero.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Scan a mock bin label. | Earlier sample: Two similar codes. Expected: Exact code resolves unambiguously. |

### S4 — Compare prior totals (add)

**Turn-1 intent:** Compare prior totals. Exercise the workflow with this concrete starting case: One missing unit and one surplus.

**Fixtures:** One missing unit and one surplus.

**Hidden checks:** Both appear with signed changes.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Record observed quantities. | Earlier sample: One counted and one inaccessible bin. Expected: Inaccessible never becomes zero. |

### S5 — Log mixed package units (add)

**Turn-1 intent:** Log mixed package units. Exercise the workflow with this concrete starting case: Cartons and individual units in one item.

**Fixtures:** Cartons and individual units in one item.

**Hidden checks:** Counts normalize using explicit pack size.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Compare prior totals. | Earlier sample: One missing unit and one surplus. Expected: Both appear with signed changes. |

### S6 — Stage an offline recount (add)

**Turn-1 intent:** Stage an offline recount. Exercise the workflow with this concrete starting case: Device loses connectivity mid-route.

**Fixtures:** Device loses connectivity mid-route.

**Hidden checks:** Progress remains available locally.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Log mixed package units. | Earlier sample: Cartons and individual units in one item. Expected: Counts normalize using explicit pack size. |

### S7 — Merge a second count pass (add)

**Turn-1 intent:** Merge a second count pass. Exercise the workflow with this concrete starting case: Two conflicting totals for a bin.

**Fixtures:** Two conflicting totals for a bin.

**Hidden checks:** Both counts remain in review.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Stage an offline recount. | Earlier sample: Device loses connectivity mid-route. Expected: Progress remains available locally. |

### S8 — Approve an adjustment (add)

**Turn-1 intent:** Approve an adjustment. Exercise the workflow with this concrete starting case: Reconciled difference with explanation.

**Fixtures:** Reconciled difference with explanation.

**Hidden checks:** Stock ledger records one approved event.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Merge a second count pass. | Earlier sample: Two conflicting totals for a bin. Expected: Both counts remain in review. |

### S9 — Resume a partial walk (add)

**Turn-1 intent:** Resume a partial walk. Exercise the workflow with this concrete starting case: Route paused after one bin.

**Fixtures:** Route paused after one bin.

**Hidden checks:** Completed bin is skipped by default.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Approve an adjustment. | Earlier sample: Reconciled difference with explanation. Expected: Stock ledger records one approved event. |

### S10 — Export count evidence (add)

**Turn-1 intent:** Export count evidence. Exercise the workflow with this concrete starting case: Approved changes plus skipped entries.

**Fixtures:** Approved changes plus skipped entries.

**Hidden checks:** Counts are traceable to source scans.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Resume a partial walk. | Earlier sample: Route paused after one bin. Expected: Completed bin is skipped by default. |

[Source idea](https://product-idea-shortlist.parichaymago.chatgpt.site/)
