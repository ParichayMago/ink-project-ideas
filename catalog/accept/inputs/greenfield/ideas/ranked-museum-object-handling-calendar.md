# ranked-museum-object-handling-calendar — Museum object handling calendar

## Persona

Exhibition registrar who can test new behavior with saved examples and report what actually happened.

## Stack

- Language: Python
- Build: python3 -m compileall -q src
- Test: python3 -m unittest discover -s tests
- Marker: pyproject.toml
- Starter: a Python entry point and unittest smoke check. Serve only on loopback when needed. Test with local HTTP fixtures and deterministic document snapshots.

## Product thinking

My role is exhibition registrar. I need to plan movement of museum objects, coordinate case preparation, and check whether a revised opening date still fits.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Record proposed moves** (add) | Record proposed moves. Exercise the workflow with this concrete starting case: Three objects and two collection cases. | Each move has stable source and destination. | Three objects and two collection cases. | From observed results | None new |
| 2 | **Set handling prerequisites** (add) | Set handling prerequisites. Exercise the workflow with this concrete starting case: One case requires prior installation. | Schedule respects dependency. | One case requires prior installation. | See S2 | None new |
| 3 | **Reserve staff and equipment** (add) | Reserve staff and equipment. Exercise the workflow with this concrete starting case: Two objects share a lifting device. | Reservations do not overlap. | Two objects share a lifting device. | See S3 | None new |
| 4 | **Check gallery opening boundary** (add) | Check gallery opening boundary. Exercise the workflow with this concrete starting case: A move requiring more time than available. | Shortfall is identified before approval. | A move requiring more time than available. | See S4 | None new |
| 5 | **Handle route restrictions** (support) | Handle route restrictions. Exercise the workflow with this concrete starting case: One closed door in an optional route. | Alternative route respects documented limits. | One closed door in an optional route. | See S5 | None new |
| 6 | **Compare move order** (add) | Compare move order. Exercise the workflow with this concrete starting case: Two feasible alternatives. | Each lists differences in object exposure. | Two feasible alternatives. | See S6 | None new |
| 7 | **Preserve object state** (add) | Preserve object state. Exercise the workflow with this concrete starting case: An item stays in temporary storage. | Location can be reconstructed by time. | An item stays in temporary storage. | See S7 | None new |
| 8 | **Replan a deferred delivery** (add) | Replan a deferred delivery. Exercise the workflow with this concrete starting case: Late incoming object and approved slots. | Unrelated bookings remain fixed. | Late incoming object and approved slots. | See S8 | None new |
| 9 | **Review missing approvals** (add) | Review missing approvals. Exercise the workflow with this concrete starting case: One requested handling signoff. | Provisional status remains visible. | One requested handling signoff. | See S9 | None new |
| 10 | **Export a movement schedule** (add) | Export a movement schedule. Exercise the workflow with this concrete starting case: Approved calendar and unresolved prerequisites. | Case, person, and time references reconcile. | Approved calendar and unresolved prerequisites. | See S10 | None new |

## Session plans

### S1 — Record proposed moves (add)

**Turn-1 intent:** Record proposed moves. Exercise the workflow with this concrete starting case: Three objects and two collection cases.

**Fixtures:** Three objects and two collection cases.

**Hidden checks:** Each move has stable source and destination.

### S2 — Set handling prerequisites (add)

**Turn-1 intent:** Set handling prerequisites. Exercise the workflow with this concrete starting case: One case requires prior installation.

**Fixtures:** One case requires prior installation.

**Hidden checks:** Schedule respects dependency.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Record proposed moves. | Earlier sample: Three objects and two collection cases. Expected: Each move has stable source and destination. |

### S3 — Reserve staff and equipment (add)

**Turn-1 intent:** Reserve staff and equipment. Exercise the workflow with this concrete starting case: Two objects share a lifting device.

**Fixtures:** Two objects share a lifting device.

**Hidden checks:** Reservations do not overlap.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Set handling prerequisites. | Earlier sample: One case requires prior installation. Expected: Schedule respects dependency. |

### S4 — Check gallery opening boundary (add)

**Turn-1 intent:** Check gallery opening boundary. Exercise the workflow with this concrete starting case: A move requiring more time than available.

**Fixtures:** A move requiring more time than available.

**Hidden checks:** Shortfall is identified before approval.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Reserve staff and equipment. | Earlier sample: Two objects share a lifting device. Expected: Reservations do not overlap. |

### S5 — Handle route restrictions (support)

**Turn-1 intent:** Handle route restrictions. Exercise the workflow with this concrete starting case: One closed door in an optional route.

**Fixtures:** One closed door in an optional route.

**Hidden checks:** Alternative route respects documented limits.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Check gallery opening boundary. | Earlier sample: A move requiring more time than available. Expected: Shortfall is identified before approval. |

### S6 — Compare move order (add)

**Turn-1 intent:** Compare move order. Exercise the workflow with this concrete starting case: Two feasible alternatives.

**Fixtures:** Two feasible alternatives.

**Hidden checks:** Each lists differences in object exposure.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Handle route restrictions. | Earlier sample: One closed door in an optional route. Expected: Alternative route respects documented limits. |

### S7 — Preserve object state (add)

**Turn-1 intent:** Preserve object state. Exercise the workflow with this concrete starting case: An item stays in temporary storage.

**Fixtures:** An item stays in temporary storage.

**Hidden checks:** Location can be reconstructed by time.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Compare move order. | Earlier sample: Two feasible alternatives. Expected: Each lists differences in object exposure. |

### S8 — Replan a deferred delivery (add)

**Turn-1 intent:** Replan a deferred delivery. Exercise the workflow with this concrete starting case: Late incoming object and approved slots.

**Fixtures:** Late incoming object and approved slots.

**Hidden checks:** Unrelated bookings remain fixed.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Preserve object state. | Earlier sample: An item stays in temporary storage. Expected: Location can be reconstructed by time. |

### S9 — Review missing approvals (add)

**Turn-1 intent:** Review missing approvals. Exercise the workflow with this concrete starting case: One requested handling signoff.

**Fixtures:** One requested handling signoff.

**Hidden checks:** Provisional status remains visible.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Replan a deferred delivery. | Earlier sample: Late incoming object and approved slots. Expected: Unrelated bookings remain fixed. |

### S10 — Export a movement schedule (add)

**Turn-1 intent:** Export a movement schedule. Exercise the workflow with this concrete starting case: Approved calendar and unresolved prerequisites.

**Fixtures:** Approved calendar and unresolved prerequisites.

**Hidden checks:** Case, person, and time references reconcile.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Review missing approvals. | Earlier sample: One requested handling signoff. Expected: Provisional status remains visible. |

[Source idea](https://product-idea-shortlist.parichaymago.chatgpt.site/)
