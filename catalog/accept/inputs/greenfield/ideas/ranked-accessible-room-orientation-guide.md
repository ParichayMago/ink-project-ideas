# ranked-accessible-room-orientation-guide — Accessible room orientation guide

## Persona

Venue accessibility coordinator who can test new behavior with saved examples and report what actually happened.

## Stack

- Language: Python
- Build: python3 -m compileall -q src
- Test: python3 -m unittest discover -s tests
- Marker: pyproject.toml
- Starter: a Python entry point and unittest smoke check. Serve only on loopback when needed. Test with local HTTP fixtures and deterministic document snapshots.

## Product thinking

My role is venue accessibility coordinator. I need to review a real venue's entry options, assemble a spoken route, and verify an alternative path when one entrance changes.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Map a small room** (add) | Map a small room. Exercise the workflow with this concrete starting case: Original plan with entrance and three landmarks. | Positions align with the plan. | Original plan with entrance and three landmarks. | From observed results | None new |
| 2 | **Record verbal landmark descriptions** (add) | Record verbal landmark descriptions. Exercise the workflow with this concrete starting case: Two user-approved labels per waypoint. | Report uses selected language. | Two user-approved labels per waypoint. | See S2 | None new |
| 3 | **Lay out a spoken route** (add) | Lay out a spoken route. Exercise the workflow with this concrete starting case: Known sequence between two destinations. | Steps appear in correct order. | Known sequence between two destinations. | See S3 | None new |
| 4 | **Handle barriers** (support) | Handle barriers. Exercise the workflow with this concrete starting case: Closed door and alternate branch. | Invalid branch is not offered. | Closed door and alternate branch. | See S4 | None new |
| 5 | **Add seating and quiet points** (add) | Add seating and quiet points. Exercise the workflow with this concrete starting case: Two optional resting areas. | Only relevant points enter directions. | Two optional resting areas. | See S5 | None new |
| 6 | **Support different entry choices** (support) | Support different entry choices. Exercise the workflow with this concrete starting case: Two entrances to same location. | Directions are anchored to actual start. | Two entrances to same location. | See S6 | None new |
| 7 | **Review uncertain landmarks** (add) | Review uncertain landmarks. Exercise the workflow with this concrete starting case: Temporary sign with unknown position. | It remains labeled unverified. | Temporary sign with unknown position. | See S7 | None new |
| 8 | **Version routes after updates** (add) | Version routes after updates. Exercise the workflow with this concrete starting case: New furniture and changed entry plan. | Previous route retains source floor plan. | New furniture and changed entry plan. | See S8 | None new |
| 9 | **Test accessible render order** (add) | Test accessible render order. Exercise the workflow with this concrete starting case: Headings, stops, and alternate route. | Semantic order matches spoken sequence. | Headings, stops, and alternate route. | See S9 | None new |
| 10 | **Export a portable guide** (add) | Export a portable guide. Exercise the workflow with this concrete starting case: Approved route and access conditions. | Second renderer reproduces directions. | Approved route and access conditions. | See S10 | None new |

## Session plans

### S1 — Map a small room (add)

**Turn-1 intent:** Map a small room. Exercise the workflow with this concrete starting case: Original plan with entrance and three landmarks.

**Fixtures:** Original plan with entrance and three landmarks.

**Hidden checks:** Positions align with the plan.

### S2 — Record verbal landmark descriptions (add)

**Turn-1 intent:** Record verbal landmark descriptions. Exercise the workflow with this concrete starting case: Two user-approved labels per waypoint.

**Fixtures:** Two user-approved labels per waypoint.

**Hidden checks:** Report uses selected language.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Map a small room. | Earlier sample: Original plan with entrance and three landmarks. Expected: Positions align with the plan. |

### S3 — Lay out a spoken route (add)

**Turn-1 intent:** Lay out a spoken route. Exercise the workflow with this concrete starting case: Known sequence between two destinations.

**Fixtures:** Known sequence between two destinations.

**Hidden checks:** Steps appear in correct order.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Record verbal landmark descriptions. | Earlier sample: Two user-approved labels per waypoint. Expected: Report uses selected language. |

### S4 — Handle barriers (support)

**Turn-1 intent:** Handle barriers. Exercise the workflow with this concrete starting case: Closed door and alternate branch.

**Fixtures:** Closed door and alternate branch.

**Hidden checks:** Invalid branch is not offered.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Lay out a spoken route. | Earlier sample: Known sequence between two destinations. Expected: Steps appear in correct order. |

### S5 — Add seating and quiet points (add)

**Turn-1 intent:** Add seating and quiet points. Exercise the workflow with this concrete starting case: Two optional resting areas.

**Fixtures:** Two optional resting areas.

**Hidden checks:** Only relevant points enter directions.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Handle barriers. | Earlier sample: Closed door and alternate branch. Expected: Invalid branch is not offered. |

### S6 — Support different entry choices (support)

**Turn-1 intent:** Support different entry choices. Exercise the workflow with this concrete starting case: Two entrances to same location.

**Fixtures:** Two entrances to same location.

**Hidden checks:** Directions are anchored to actual start.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Add seating and quiet points. | Earlier sample: Two optional resting areas. Expected: Only relevant points enter directions. |

### S7 — Review uncertain landmarks (add)

**Turn-1 intent:** Review uncertain landmarks. Exercise the workflow with this concrete starting case: Temporary sign with unknown position.

**Fixtures:** Temporary sign with unknown position.

**Hidden checks:** It remains labeled unverified.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Support different entry choices. | Earlier sample: Two entrances to same location. Expected: Directions are anchored to actual start. |

### S8 — Version routes after updates (add)

**Turn-1 intent:** Version routes after updates. Exercise the workflow with this concrete starting case: New furniture and changed entry plan.

**Fixtures:** New furniture and changed entry plan.

**Hidden checks:** Previous route retains source floor plan.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Review uncertain landmarks. | Earlier sample: Temporary sign with unknown position. Expected: It remains labeled unverified. |

### S9 — Test accessible render order (add)

**Turn-1 intent:** Test accessible render order. Exercise the workflow with this concrete starting case: Headings, stops, and alternate route.

**Fixtures:** Headings, stops, and alternate route.

**Hidden checks:** Semantic order matches spoken sequence.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Version routes after updates. | Earlier sample: New furniture and changed entry plan. Expected: Previous route retains source floor plan. |

### S10 — Export a portable guide (add)

**Turn-1 intent:** Export a portable guide. Exercise the workflow with this concrete starting case: Approved route and access conditions.

**Fixtures:** Approved route and access conditions.

**Hidden checks:** Second renderer reproduces directions.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Test accessible render order. | Earlier sample: Headings, stops, and alternate route. Expected: Semantic order matches spoken sequence. |

[Source idea](https://product-idea-shortlist.parichaymago.chatgpt.site/)
