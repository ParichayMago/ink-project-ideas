# ranked-cross-dock-transfer-rehearsal — Cross-dock transfer rehearsal

## Persona

Distribution planner who can test new behavior with saved examples and report what actually happened.

## Stack

- Language: Python
- Build: python3 -m compileall -q src
- Test: python3 -m unittest discover -s tests
- Marker: pyproject.toml
- Starter: a Python entry point and unittest smoke check. Serve only on loopback when needed. Test with local HTTP fixtures and deterministic document snapshots.

## Product thinking

My role is distribution planner. I need to stage incoming batches at a distribution center, account for a delayed transfer, and verify the revised dispatch against capacity limits.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Read incoming and outgoing batches** (support) | Read incoming and outgoing batches. Exercise the workflow with this concrete starting case: Two trucks and three destinations. | Every pallet has a stable id. | Two trucks and three destinations. | From observed results | None new |
| 2 | **Assign initial transfers** (add) | Assign initial transfers. Exercise the workflow with this concrete starting case: Feasible example with two dock doors. | All loads leave the correct door. | Feasible example with two dock doors. | See S2 | None new |
| 3 | **Apply staging capacity** (add) | Apply staging capacity. Exercise the workflow with this concrete starting case: Two arrivals overlap in one bay. | Occupancy never exceeds configured space. | Two arrivals overlap in one bay. | See S3 | None new |
| 4 | **Handle uncertain arrival times** (support) | Handle uncertain arrival times. Exercise the workflow with this concrete starting case: Late truck with a likely window. | Risky transfer is visibly marked. | Late truck with a likely window. | See S4 | None new |
| 5 | **Model batch splitting** (add) | Model batch splitting. Exercise the workflow with this concrete starting case: One shipment divided across doors. | Pallet counts reconcile. | One shipment divided across doors. | See S5 | None new |
| 6 | **Compare late delay recovery** (add) | Compare late delay recovery. Exercise the workflow with this concrete starting case: A missed departure and alternative slot. | Only feasible alternatives appear. | A missed departure and alternative slot. | See S6 | None new |
| 7 | **Lock warehouse commitments** (add) | Lock warehouse commitments. Exercise the workflow with this concrete starting case: Already loaded batch among pending items. | Revision does not move locked pallets. | Already loaded batch among pending items. | See S7 | None new |
| 8 | **Audit capacity bottlenecks** (add) | Audit capacity bottlenecks. Exercise the workflow with this concrete starting case: A full bay blocking unloading. | Blocker cites time and assigned pallets. | A full bay blocking unloading. | See S8 | None new |
| 9 | **Recalculate from a revised roster** (add) | Recalculate from a revised roster. Exercise the workflow with this concrete starting case: One added route and one closure. | All remaining assignments are valid. | One added route and one closure. | See S9 | None new |
| 10 | **Export a shift plan** (add) | Export a shift plan. Exercise the workflow with this concrete starting case: Approved conditions and uncertainty. | Second run reproduces schedule. | Approved conditions and uncertainty. | See S10 | None new |

## Session plans

### S1 — Read incoming and outgoing batches (support)

**Turn-1 intent:** Read incoming and outgoing batches. Exercise the workflow with this concrete starting case: Two trucks and three destinations.

**Fixtures:** Two trucks and three destinations.

**Hidden checks:** Every pallet has a stable id.

### S2 — Assign initial transfers (add)

**Turn-1 intent:** Assign initial transfers. Exercise the workflow with this concrete starting case: Feasible example with two dock doors.

**Fixtures:** Feasible example with two dock doors.

**Hidden checks:** All loads leave the correct door.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Read incoming and outgoing batches. | Earlier sample: Two trucks and three destinations. Expected: Every pallet has a stable id. |

### S3 — Apply staging capacity (add)

**Turn-1 intent:** Apply staging capacity. Exercise the workflow with this concrete starting case: Two arrivals overlap in one bay.

**Fixtures:** Two arrivals overlap in one bay.

**Hidden checks:** Occupancy never exceeds configured space.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Assign initial transfers. | Earlier sample: Feasible example with two dock doors. Expected: All loads leave the correct door. |

### S4 — Handle uncertain arrival times (support)

**Turn-1 intent:** Handle uncertain arrival times. Exercise the workflow with this concrete starting case: Late truck with a likely window.

**Fixtures:** Late truck with a likely window.

**Hidden checks:** Risky transfer is visibly marked.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Apply staging capacity. | Earlier sample: Two arrivals overlap in one bay. Expected: Occupancy never exceeds configured space. |

### S5 — Model batch splitting (add)

**Turn-1 intent:** Model batch splitting. Exercise the workflow with this concrete starting case: One shipment divided across doors.

**Fixtures:** One shipment divided across doors.

**Hidden checks:** Pallet counts reconcile.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Handle uncertain arrival times. | Earlier sample: Late truck with a likely window. Expected: Risky transfer is visibly marked. |

### S6 — Compare late delay recovery (add)

**Turn-1 intent:** Compare late delay recovery. Exercise the workflow with this concrete starting case: A missed departure and alternative slot.

**Fixtures:** A missed departure and alternative slot.

**Hidden checks:** Only feasible alternatives appear.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Model batch splitting. | Earlier sample: One shipment divided across doors. Expected: Pallet counts reconcile. |

### S7 — Lock warehouse commitments (add)

**Turn-1 intent:** Lock warehouse commitments. Exercise the workflow with this concrete starting case: Already loaded batch among pending items.

**Fixtures:** Already loaded batch among pending items.

**Hidden checks:** Revision does not move locked pallets.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Compare late delay recovery. | Earlier sample: A missed departure and alternative slot. Expected: Only feasible alternatives appear. |

### S8 — Audit capacity bottlenecks (add)

**Turn-1 intent:** Audit capacity bottlenecks. Exercise the workflow with this concrete starting case: A full bay blocking unloading.

**Fixtures:** A full bay blocking unloading.

**Hidden checks:** Blocker cites time and assigned pallets.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Lock warehouse commitments. | Earlier sample: Already loaded batch among pending items. Expected: Revision does not move locked pallets. |

### S9 — Recalculate from a revised roster (add)

**Turn-1 intent:** Recalculate from a revised roster. Exercise the workflow with this concrete starting case: One added route and one closure.

**Fixtures:** One added route and one closure.

**Hidden checks:** All remaining assignments are valid.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Audit capacity bottlenecks. | Earlier sample: A full bay blocking unloading. Expected: Blocker cites time and assigned pallets. |

### S10 — Export a shift plan (add)

**Turn-1 intent:** Export a shift plan. Exercise the workflow with this concrete starting case: Approved conditions and uncertainty.

**Fixtures:** Approved conditions and uncertainty.

**Hidden checks:** Second run reproduces schedule.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Recalculate from a revised roster. | Earlier sample: One added route and one closure. Expected: All remaining assignments are valid. |

[Source idea](https://product-idea-shortlist.parichaymago.chatgpt.site/)
