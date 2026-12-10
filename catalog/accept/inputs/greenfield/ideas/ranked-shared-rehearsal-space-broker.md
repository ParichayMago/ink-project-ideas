# ranked-shared-rehearsal-space-broker — Shared rehearsal space broker

## Persona

Venue coordinator who can test new behavior with saved examples and report what actually happened.

## Stack

- Language: Python
- Build: python3 -m compileall -q src
- Test: python3 -m unittest discover -s tests
- Marker: pyproject.toml
- Starter: a Python entry point and unittest smoke check. Serve only on loopback when needed. Test with local HTTP fixtures and deterministic document snapshots.

## Product thinking

My role is venue coordinator. I need to record a shared venue booking, detect incompatible sound and setup windows, and agree on a swap both groups can use.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Record space constraints** (add) | Record space constraints. Exercise the workflow with this concrete starting case: Two rooms with noise and equipment rules. | Constraints are searchable. | Two rooms with noise and equipment rules. | From observed results | None new |
| 2 | **Create a valid booking** (add) | Create a valid booking. Exercise the workflow with this concrete starting case: Group needs a piano and thirty minutes. | Only compatible room is allocated. | Group needs a piano and thirty minutes. | See S2 | None new |
| 3 | **Check setup buffers** (add) | Check setup buffers. Exercise the workflow with this concrete starting case: Adjacent bookings with conflicting resets. | Overlap includes required reset time. | Adjacent bookings with conflicting resets. | See S3 | None new |
| 4 | **Handle temporary holds** (support) | Handle temporary holds. Exercise the workflow with this concrete starting case: One provisional reservation and confirmation. | Held and allocated capacity differ. | One provisional reservation and confirmation. | See S4 | None new |
| 5 | **Negotiate a feasible swap** (add) | Negotiate a feasible swap. Exercise the workflow with this concrete starting case: Two groups with different stop times. | Swap satisfies both sets of limits. | Two groups with different stop times. | See S5 | None new |
| 6 | **Model cancellation** (add) | Model cancellation. Exercise the workflow with this concrete starting case: One rehearsal withdrawn. | Released time becomes available. | One rehearsal withdrawn. | See S6 | None new |
| 7 | **Review accessibility requests** (add) | Review accessibility requests. Exercise the workflow with this concrete starting case: A room with blocked lift route. | Accessible option respects current access. | A room with blocked lift route. | See S7 | None new |
| 8 | **Resolve simultaneous edits** (add) | Resolve simultaneous edits. Exercise the workflow with this concrete starting case: Two coordinators claim one room. | Double booking is prevented. | Two coordinators claim one room. | See S8 | None new |
| 9 | **Compare schedule revisions** (add) | Compare schedule revisions. Exercise the workflow with this concrete starting case: One added maintenance window. | Affected groups are identified. | One added maintenance window. | See S9 | None new |
| 10 | **Export a room plan** (add) | Export a room plan. Exercise the workflow with this concrete starting case: Confirmed bookings and unresolved requests. | Shared report matches source commitments. | Confirmed bookings and unresolved requests. | See S10 | None new |

## Session plans

### S1 — Record space constraints (add)

**Turn-1 intent:** Record space constraints. Exercise the workflow with this concrete starting case: Two rooms with noise and equipment rules.

**Fixtures:** Two rooms with noise and equipment rules.

**Hidden checks:** Constraints are searchable.

### S2 — Create a valid booking (add)

**Turn-1 intent:** Create a valid booking. Exercise the workflow with this concrete starting case: Group needs a piano and thirty minutes.

**Fixtures:** Group needs a piano and thirty minutes.

**Hidden checks:** Only compatible room is allocated.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Record space constraints. | Earlier sample: Two rooms with noise and equipment rules. Expected: Constraints are searchable. |

### S3 — Check setup buffers (add)

**Turn-1 intent:** Check setup buffers. Exercise the workflow with this concrete starting case: Adjacent bookings with conflicting resets.

**Fixtures:** Adjacent bookings with conflicting resets.

**Hidden checks:** Overlap includes required reset time.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Create a valid booking. | Earlier sample: Group needs a piano and thirty minutes. Expected: Only compatible room is allocated. |

### S4 — Handle temporary holds (support)

**Turn-1 intent:** Handle temporary holds. Exercise the workflow with this concrete starting case: One provisional reservation and confirmation.

**Fixtures:** One provisional reservation and confirmation.

**Hidden checks:** Held and allocated capacity differ.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Check setup buffers. | Earlier sample: Adjacent bookings with conflicting resets. Expected: Overlap includes required reset time. |

### S5 — Negotiate a feasible swap (add)

**Turn-1 intent:** Negotiate a feasible swap. Exercise the workflow with this concrete starting case: Two groups with different stop times.

**Fixtures:** Two groups with different stop times.

**Hidden checks:** Swap satisfies both sets of limits.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Handle temporary holds. | Earlier sample: One provisional reservation and confirmation. Expected: Held and allocated capacity differ. |

### S6 — Model cancellation (add)

**Turn-1 intent:** Model cancellation. Exercise the workflow with this concrete starting case: One rehearsal withdrawn.

**Fixtures:** One rehearsal withdrawn.

**Hidden checks:** Released time becomes available.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Negotiate a feasible swap. | Earlier sample: Two groups with different stop times. Expected: Swap satisfies both sets of limits. |

### S7 — Review accessibility requests (add)

**Turn-1 intent:** Review accessibility requests. Exercise the workflow with this concrete starting case: A room with blocked lift route.

**Fixtures:** A room with blocked lift route.

**Hidden checks:** Accessible option respects current access.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Model cancellation. | Earlier sample: One rehearsal withdrawn. Expected: Released time becomes available. |

### S8 — Resolve simultaneous edits (add)

**Turn-1 intent:** Resolve simultaneous edits. Exercise the workflow with this concrete starting case: Two coordinators claim one room.

**Fixtures:** Two coordinators claim one room.

**Hidden checks:** Double booking is prevented.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Review accessibility requests. | Earlier sample: A room with blocked lift route. Expected: Accessible option respects current access. |

### S9 — Compare schedule revisions (add)

**Turn-1 intent:** Compare schedule revisions. Exercise the workflow with this concrete starting case: One added maintenance window.

**Fixtures:** One added maintenance window.

**Hidden checks:** Affected groups are identified.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Resolve simultaneous edits. | Earlier sample: Two coordinators claim one room. Expected: Double booking is prevented. |

### S10 — Export a room plan (add)

**Turn-1 intent:** Export a room plan. Exercise the workflow with this concrete starting case: Confirmed bookings and unresolved requests.

**Fixtures:** Confirmed bookings and unresolved requests.

**Hidden checks:** Shared report matches source commitments.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Compare schedule revisions. | Earlier sample: One added maintenance window. Expected: Affected groups are identified. |

[Source idea](https://product-idea-shortlist.parichaymago.chatgpt.site/)
