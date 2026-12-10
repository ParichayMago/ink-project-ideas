# ranked-volunteer-pickup-dependency-planner — Volunteer pickup dependency planner

## Persona

Community logistics coordinator who can test new behavior with saved examples and report what actually happened.

## Stack

- Language: Python
- Build: python3 -m compileall -q src
- Test: python3 -m unittest discover -s tests
- Marker: pyproject.toml
- Starter: a Python entry point and unittest smoke check. Serve only on loopback when needed. Test with local HTTP fixtures and deterministic document snapshots.

## Product thinking

My role is community logistics coordinator. I need to review a volunteer pickup queue, account for recipient readiness and loading limits, and recover coverage after a driver cancels.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Read volunteer trips and requests** (support) | Read volunteer trips and requests. Exercise the workflow with this concrete starting case: Four pickups with fixed readiness times. | Each request retains fulfillment constraints. | Four pickups with fixed readiness times. | From observed results | None new |
| 2 | **Assign a feasible pickup route** (add) | Assign a feasible pickup route. Exercise the workflow with this concrete starting case: Two drivers with different capacities. | Vehicle limits and times hold. | Two drivers with different capacities. | See S2 | None new |
| 3 | **Handle recipient handoffs** (support) | Handle recipient handoffs. Exercise the workflow with this concrete starting case: Two incompatible confirmed windows. | Unserved request explains its blocker. | Two incompatible confirmed windows. | See S3 | None new |
| 4 | **Model failed collection** (add) | Model failed collection. Exercise the workflow with this concrete starting case: One inaccessible donation. | Fallback respects remaining capacity. | One inaccessible donation. | See S4 | None new |
| 5 | **Reassign after a cancellation** (add) | Reassign after a cancellation. Exercise the workflow with this concrete starting case: A driver drops one route. | Existing unaffected trips stay stable. | A driver drops one route. | See S5 | None new |
| 6 | **Handle partial pickups** (support) | Handle partial pickups. Exercise the workflow with this concrete starting case: Donor offers more than assigned capacity. | Remainder remains unassigned. | Donor offers more than assigned capacity. | See S6 | None new |
| 7 | **Reserve shared loading space** (add) | Reserve shared loading space. Exercise the workflow with this concrete starting case: Two vans arrive together. | Dock capacity limits simultaneous handling. | Two vans arrive together. | See S7 | None new |
| 8 | **Compare route alternatives** (add) | Compare route alternatives. Exercise the workflow with this concrete starting case: Shorter travel versus earlier delivery. | Both report stated tradeoffs. | Shorter travel versus earlier delivery. | See S8 | None new |
| 9 | **Protect consented details** (add) | Protect consented details. Exercise the workflow with this concrete starting case: Synthetic contact data with opt-in destinations. | Public worksheet omits restricted fields. | Synthetic contact data with opt-in destinations. | See S9 | None new |
| 10 | **Export a shift handoff** (add) | Export a shift handoff. Exercise the workflow with this concrete starting case: Approved routes and one unserved pickup. | Recipients and quantities reconcile. | Approved routes and one unserved pickup. | See S10 | None new |

## Session plans

### S1 — Read volunteer trips and requests (support)

**Turn-1 intent:** Read volunteer trips and requests. Exercise the workflow with this concrete starting case: Four pickups with fixed readiness times.

**Fixtures:** Four pickups with fixed readiness times.

**Hidden checks:** Each request retains fulfillment constraints.

### S2 — Assign a feasible pickup route (add)

**Turn-1 intent:** Assign a feasible pickup route. Exercise the workflow with this concrete starting case: Two drivers with different capacities.

**Fixtures:** Two drivers with different capacities.

**Hidden checks:** Vehicle limits and times hold.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Read volunteer trips and requests. | Earlier sample: Four pickups with fixed readiness times. Expected: Each request retains fulfillment constraints. |

### S3 — Handle recipient handoffs (support)

**Turn-1 intent:** Handle recipient handoffs. Exercise the workflow with this concrete starting case: Two incompatible confirmed windows.

**Fixtures:** Two incompatible confirmed windows.

**Hidden checks:** Unserved request explains its blocker.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Assign a feasible pickup route. | Earlier sample: Two drivers with different capacities. Expected: Vehicle limits and times hold. |

### S4 — Model failed collection (add)

**Turn-1 intent:** Model failed collection. Exercise the workflow with this concrete starting case: One inaccessible donation.

**Fixtures:** One inaccessible donation.

**Hidden checks:** Fallback respects remaining capacity.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Handle recipient handoffs. | Earlier sample: Two incompatible confirmed windows. Expected: Unserved request explains its blocker. |

### S5 — Reassign after a cancellation (add)

**Turn-1 intent:** Reassign after a cancellation. Exercise the workflow with this concrete starting case: A driver drops one route.

**Fixtures:** A driver drops one route.

**Hidden checks:** Existing unaffected trips stay stable.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Model failed collection. | Earlier sample: One inaccessible donation. Expected: Fallback respects remaining capacity. |

### S6 — Handle partial pickups (support)

**Turn-1 intent:** Handle partial pickups. Exercise the workflow with this concrete starting case: Donor offers more than assigned capacity.

**Fixtures:** Donor offers more than assigned capacity.

**Hidden checks:** Remainder remains unassigned.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Reassign after a cancellation. | Earlier sample: A driver drops one route. Expected: Existing unaffected trips stay stable. |

### S7 — Reserve shared loading space (add)

**Turn-1 intent:** Reserve shared loading space. Exercise the workflow with this concrete starting case: Two vans arrive together.

**Fixtures:** Two vans arrive together.

**Hidden checks:** Dock capacity limits simultaneous handling.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Handle partial pickups. | Earlier sample: Donor offers more than assigned capacity. Expected: Remainder remains unassigned. |

### S8 — Compare route alternatives (add)

**Turn-1 intent:** Compare route alternatives. Exercise the workflow with this concrete starting case: Shorter travel versus earlier delivery.

**Fixtures:** Shorter travel versus earlier delivery.

**Hidden checks:** Both report stated tradeoffs.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Reserve shared loading space. | Earlier sample: Two vans arrive together. Expected: Dock capacity limits simultaneous handling. |

### S9 — Protect consented details (add)

**Turn-1 intent:** Protect consented details. Exercise the workflow with this concrete starting case: Synthetic contact data with opt-in destinations.

**Fixtures:** Synthetic contact data with opt-in destinations.

**Hidden checks:** Public worksheet omits restricted fields.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Compare route alternatives. | Earlier sample: Shorter travel versus earlier delivery. Expected: Both report stated tradeoffs. |

### S10 — Export a shift handoff (add)

**Turn-1 intent:** Export a shift handoff. Exercise the workflow with this concrete starting case: Approved routes and one unserved pickup.

**Fixtures:** Approved routes and one unserved pickup.

**Hidden checks:** Recipients and quantities reconcile.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Protect consented details. | Earlier sample: Synthetic contact data with opt-in destinations. Expected: Public worksheet omits restricted fields. |

[Source idea](https://product-idea-shortlist.parichaymago.chatgpt.site/)
