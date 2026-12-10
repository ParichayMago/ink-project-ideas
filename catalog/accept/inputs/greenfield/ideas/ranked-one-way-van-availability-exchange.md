# ranked-one-way-van-availability-exchange — One-way van availability exchange

## Persona

Fleet coordinator who can test new behavior with saved examples and report what actually happened.

## Stack

- Language: Python
- Build: python3 -m compileall -q src
- Test: python3 -m unittest discover -s tests
- Marker: pyproject.toml
- Starter: a Python entry point and unittest smoke check. Serve only on loopback when needed. Test with local HTTP fixtures and deterministic document snapshots.

## Product thinking

My role is fleet coordinator. I need to plan handoffs for one-way vehicles, account for future location changes, and verify a driver can actually complete each transfer.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Read vehicle and driver schedules** (support) | Read vehicle and driver schedules. Exercise the workflow with this concrete starting case: Three vans with different return points. | Fleet availability uses actual locations. | Three vans with different return points. | From observed results | None new |
| 2 | **Match one route** (add) | Match one route. Exercise the workflow with this concrete starting case: Known available driver and van. | Assignment meets both windows. | Known available driver and van. | See S2 | None new |
| 3 | **Handle successive handoffs** (support) | Handle successive handoffs. Exercise the workflow with this concrete starting case: Van is needed at another depot. | Travel time separates the commitments. | Van is needed at another depot. | See S3 | None new |
| 4 | **Respect driver availability** (add) | Respect driver availability. Exercise the workflow with this concrete starting case: Two drivers and a narrow buffer. | Only eligible driver appears. | Two drivers and a narrow buffer. | See S4 | None new |
| 5 | **Model a late return** (add) | Model a late return. Exercise the workflow with this concrete starting case: Vehicle arrives after planned exchange. | Dependent handoff is flagged. | Vehicle arrives after planned exchange. | See S5 | None new |
| 6 | **Compare route alternatives** (add) | Compare route alternatives. Exercise the workflow with this concrete starting case: Two swap patterns with one extra trip. | Costs and feasible pairings differ visibly. | Two swap patterns with one extra trip. | See S6 | None new |
| 7 | **Reserve an agreed handoff** (add) | Reserve an agreed handoff. Exercise the workflow with this concrete starting case: Concurrent request for the same van. | Double reservation is rejected. | Concurrent request for the same van. | See S7 | None new |
| 8 | **Revise a canceled route** (add) | Revise a canceled route. Exercise the workflow with this concrete starting case: One driver withdraws. | Rerun keeps unaffected commitments. | One driver withdraws. | See S8 | None new |
| 9 | **Review inconsistent logs** (add) | Review inconsistent logs. Exercise the workflow with this concrete starting case: Missing actual dropoff record. | Availability shows uncertainty. | Missing actual dropoff record. | See S9 | None new |
| 10 | **Export a fleet plan** (add) | Export a fleet plan. Exercise the workflow with this concrete starting case: Assignments and resolved conflict. | Every handoff has matching origins and times. | Assignments and resolved conflict. | See S10 | None new |

## Session plans

### S1 — Read vehicle and driver schedules (support)

**Turn-1 intent:** Read vehicle and driver schedules. Exercise the workflow with this concrete starting case: Three vans with different return points.

**Fixtures:** Three vans with different return points.

**Hidden checks:** Fleet availability uses actual locations.

### S2 — Match one route (add)

**Turn-1 intent:** Match one route. Exercise the workflow with this concrete starting case: Known available driver and van.

**Fixtures:** Known available driver and van.

**Hidden checks:** Assignment meets both windows.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Read vehicle and driver schedules. | Earlier sample: Three vans with different return points. Expected: Fleet availability uses actual locations. |

### S3 — Handle successive handoffs (support)

**Turn-1 intent:** Handle successive handoffs. Exercise the workflow with this concrete starting case: Van is needed at another depot.

**Fixtures:** Van is needed at another depot.

**Hidden checks:** Travel time separates the commitments.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Match one route. | Earlier sample: Known available driver and van. Expected: Assignment meets both windows. |

### S4 — Respect driver availability (add)

**Turn-1 intent:** Respect driver availability. Exercise the workflow with this concrete starting case: Two drivers and a narrow buffer.

**Fixtures:** Two drivers and a narrow buffer.

**Hidden checks:** Only eligible driver appears.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Handle successive handoffs. | Earlier sample: Van is needed at another depot. Expected: Travel time separates the commitments. |

### S5 — Model a late return (add)

**Turn-1 intent:** Model a late return. Exercise the workflow with this concrete starting case: Vehicle arrives after planned exchange.

**Fixtures:** Vehicle arrives after planned exchange.

**Hidden checks:** Dependent handoff is flagged.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Respect driver availability. | Earlier sample: Two drivers and a narrow buffer. Expected: Only eligible driver appears. |

### S6 — Compare route alternatives (add)

**Turn-1 intent:** Compare route alternatives. Exercise the workflow with this concrete starting case: Two swap patterns with one extra trip.

**Fixtures:** Two swap patterns with one extra trip.

**Hidden checks:** Costs and feasible pairings differ visibly.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Model a late return. | Earlier sample: Vehicle arrives after planned exchange. Expected: Dependent handoff is flagged. |

### S7 — Reserve an agreed handoff (add)

**Turn-1 intent:** Reserve an agreed handoff. Exercise the workflow with this concrete starting case: Concurrent request for the same van.

**Fixtures:** Concurrent request for the same van.

**Hidden checks:** Double reservation is rejected.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Compare route alternatives. | Earlier sample: Two swap patterns with one extra trip. Expected: Costs and feasible pairings differ visibly. |

### S8 — Revise a canceled route (add)

**Turn-1 intent:** Revise a canceled route. Exercise the workflow with this concrete starting case: One driver withdraws.

**Fixtures:** One driver withdraws.

**Hidden checks:** Rerun keeps unaffected commitments.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Reserve an agreed handoff. | Earlier sample: Concurrent request for the same van. Expected: Double reservation is rejected. |

### S9 — Review inconsistent logs (add)

**Turn-1 intent:** Review inconsistent logs. Exercise the workflow with this concrete starting case: Missing actual dropoff record.

**Fixtures:** Missing actual dropoff record.

**Hidden checks:** Availability shows uncertainty.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Revise a canceled route. | Earlier sample: One driver withdraws. Expected: Rerun keeps unaffected commitments. |

### S10 — Export a fleet plan (add)

**Turn-1 intent:** Export a fleet plan. Exercise the workflow with this concrete starting case: Assignments and resolved conflict.

**Fixtures:** Assignments and resolved conflict.

**Hidden checks:** Every handoff has matching origins and times.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Review inconsistent logs. | Earlier sample: Missing actual dropoff record. Expected: Availability shows uncertainty. |

[Source idea](https://product-idea-shortlist.parichaymago.chatgpt.site/)
