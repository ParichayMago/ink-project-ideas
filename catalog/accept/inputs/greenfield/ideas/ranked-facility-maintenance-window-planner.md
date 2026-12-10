# ranked-facility-maintenance-window-planner — Facility maintenance window planner

## Persona

Facilities operations coordinator who can test new behavior with saved examples and report what actually happened.

## Stack

- Language: Python
- Build: python3 -m compileall -q src
- Test: python3 -m unittest discover -s tests
- Marker: pyproject.toml
- Starter: a Python entry point and unittest smoke check. Serve only on loopback when needed. Test with local HTTP fixtures and deterministic document snapshots.

## Product thinking

My role is facilities operations coordinator. I need to plan a maintenance window, find conflicting room reservations and equipment dependencies, then publish a reviewed change schedule.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Define rooms and resources** (add) | Define rooms and resources. Exercise the workflow with this concrete starting case: Three rooms and two shared tools. | Resources resolve to their owners. | Three rooms and two shared tools. | From observed results | None new |
| 2 | **Add maintenance prerequisites** (add) | Add maintenance prerequisites. Exercise the workflow with this concrete starting case: Three tasks in a locked order. | Plan respects edges. | Three tasks in a locked order. | See S2 | None new |
| 3 | **Check occupancy calendars** (add) | Check occupancy calendars. Exercise the workflow with this concrete starting case: One room has a late booking. | Maintenance avoids the booking. | One room has a late booking. | See S3 | None new |
| 4 | **Schedule equipment downtime** (add) | Schedule equipment downtime. Exercise the workflow with this concrete starting case: Tool affects two task groups. | Planner reports blocked intervals. | Tool affects two task groups. | See S4 | None new |
| 5 | **Handle alternate crews** (support) | Handle alternate crews. Exercise the workflow with this concrete starting case: Two crews with different availability. | Only eligible slots are offered. | Two crews with different availability. | See S5 | None new |
| 6 | **Place repair buffers** (add) | Place repair buffers. Exercise the workflow with this concrete starting case: Tasks require cooldown before access. | Buffer blocks rooms for correct duration. | Tasks require cooldown before access. | See S6 | None new |
| 7 | **Compare outage plans** (add) | Compare outage plans. Exercise the workflow with this concrete starting case: Two valid sequences with different access costs. | Presented tradeoffs match inputs. | Two valid sequences with different access costs. | See S7 | None new |
| 8 | **Lock an approved booking** (add) | Lock an approved booking. Exercise the workflow with this concrete starting case: Revise surrounding schedule. | Approved window stays fixed. | Revise surrounding schedule. | See S8 | None new |
| 9 | **Report a late dependency** (add) | Report a late dependency. Exercise the workflow with this concrete starting case: One prerequisite pushed by an hour. | Affected rooms and personnel are identified. | One prerequisite pushed by an hour. | See S9 | None new |
| 10 | **Export the selected schedule** (add) | Export the selected schedule. Exercise the workflow with this concrete starting case: Approved slots and an unresolved request. | Shared report matches resource state. | Approved slots and an unresolved request. | See S10 | None new |

## Session plans

### S1 — Define rooms and resources (add)

**Turn-1 intent:** Define rooms and resources. Exercise the workflow with this concrete starting case: Three rooms and two shared tools.

**Fixtures:** Three rooms and two shared tools.

**Hidden checks:** Resources resolve to their owners.

### S2 — Add maintenance prerequisites (add)

**Turn-1 intent:** Add maintenance prerequisites. Exercise the workflow with this concrete starting case: Three tasks in a locked order.

**Fixtures:** Three tasks in a locked order.

**Hidden checks:** Plan respects edges.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Define rooms and resources. | Earlier sample: Three rooms and two shared tools. Expected: Resources resolve to their owners. |

### S3 — Check occupancy calendars (add)

**Turn-1 intent:** Check occupancy calendars. Exercise the workflow with this concrete starting case: One room has a late booking.

**Fixtures:** One room has a late booking.

**Hidden checks:** Maintenance avoids the booking.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Add maintenance prerequisites. | Earlier sample: Three tasks in a locked order. Expected: Plan respects edges. |

### S4 — Schedule equipment downtime (add)

**Turn-1 intent:** Schedule equipment downtime. Exercise the workflow with this concrete starting case: Tool affects two task groups.

**Fixtures:** Tool affects two task groups.

**Hidden checks:** Planner reports blocked intervals.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Check occupancy calendars. | Earlier sample: One room has a late booking. Expected: Maintenance avoids the booking. |

### S5 — Handle alternate crews (support)

**Turn-1 intent:** Handle alternate crews. Exercise the workflow with this concrete starting case: Two crews with different availability.

**Fixtures:** Two crews with different availability.

**Hidden checks:** Only eligible slots are offered.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Schedule equipment downtime. | Earlier sample: Tool affects two task groups. Expected: Planner reports blocked intervals. |

### S6 — Place repair buffers (add)

**Turn-1 intent:** Place repair buffers. Exercise the workflow with this concrete starting case: Tasks require cooldown before access.

**Fixtures:** Tasks require cooldown before access.

**Hidden checks:** Buffer blocks rooms for correct duration.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Handle alternate crews. | Earlier sample: Two crews with different availability. Expected: Only eligible slots are offered. |

### S7 — Compare outage plans (add)

**Turn-1 intent:** Compare outage plans. Exercise the workflow with this concrete starting case: Two valid sequences with different access costs.

**Fixtures:** Two valid sequences with different access costs.

**Hidden checks:** Presented tradeoffs match inputs.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Place repair buffers. | Earlier sample: Tasks require cooldown before access. Expected: Buffer blocks rooms for correct duration. |

### S8 — Lock an approved booking (add)

**Turn-1 intent:** Lock an approved booking. Exercise the workflow with this concrete starting case: Revise surrounding schedule.

**Fixtures:** Revise surrounding schedule.

**Hidden checks:** Approved window stays fixed.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Compare outage plans. | Earlier sample: Two valid sequences with different access costs. Expected: Presented tradeoffs match inputs. |

### S9 — Report a late dependency (add)

**Turn-1 intent:** Report a late dependency. Exercise the workflow with this concrete starting case: One prerequisite pushed by an hour.

**Fixtures:** One prerequisite pushed by an hour.

**Hidden checks:** Affected rooms and personnel are identified.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Lock an approved booking. | Earlier sample: Revise surrounding schedule. Expected: Approved window stays fixed. |

### S10 — Export the selected schedule (add)

**Turn-1 intent:** Export the selected schedule. Exercise the workflow with this concrete starting case: Approved slots and an unresolved request.

**Fixtures:** Approved slots and an unresolved request.

**Hidden checks:** Shared report matches resource state.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Report a late dependency. | Earlier sample: One prerequisite pushed by an hour. Expected: Affected rooms and personnel are identified. |

[Source idea](https://product-idea-shortlist.parichaymago.chatgpt.site/)
