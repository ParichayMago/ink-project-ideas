# ranked-neighborhood-event-rain-relocation — Neighborhood event rain relocation

## Persona

Community event coordinator who can test new behavior with saved examples and report what actually happened.

## Stack

- Language: Python
- Build: python3 -m compileall -q src
- Test: python3 -m unittest discover -s tests
- Marker: pyproject.toml
- Starter: a Python entry point and unittest smoke check. Serve only on loopback when needed. Test with local HTTP fixtures and deterministic document snapshots.

## Product thinking

My role is community event coordinator. I need to compare rain relocation choices for a community event, move tasks and shared equipment, and find a schedule volunteers can still complete.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Load a planned outdoor event** (support) | Load a planned outdoor event. Exercise the workflow with this concrete starting case: Three activities with resources and times. | Original event sequence is visible. | Three activities with resources and times. | From observed results | None new |
| 2 | **Add an alternate venue** (add) | Add an alternate venue. Exercise the workflow with this concrete starting case: Two rooms with measured capacity. | Compatible activities can be placed. | Two rooms with measured capacity. | See S2 | None new |
| 3 | **Reassign a closed location** (add) | Reassign a closed location. Exercise the workflow with this concrete starting case: Rain cancels one outdoor zone. | Affected tasks move to feasible alternatives. | Rain cancels one outdoor zone. | See S3 | None new |
| 4 | **Respect setup dependencies** (add) | Respect setup dependencies. Exercise the workflow with this concrete starting case: Two tasks share equipment before opening. | Transfer and reset durations fit slots. | Two tasks share equipment before opening. | See S4 | None new |
| 5 | **Handle volunteer availability** (support) | Handle volunteer availability. Exercise the workflow with this concrete starting case: Different time windows for two teams. | Unassigned duties are reported. | Different time windows for two teams. | See S5 | None new |
| 6 | **Compare several rain profiles** (add) | Compare several rain profiles. Exercise the workflow with this concrete starting case: Mild rain and full closure. | Each uses stated venue restrictions. | Mild rain and full closure. | See S6 | None new |
| 7 | **Record confirmed arrangements** (add) | Record confirmed arrangements. Exercise the workflow with this concrete starting case: One activity approved and locked. | Later plan respects confirmed position. | One activity approved and locked. | See S7 | None new |
| 8 | **Offer accessible routes** (add) | Offer accessible routes. Exercise the workflow with this concrete starting case: One blocked entrance during relocation. | Alternate route remains feasible. | One blocked entrance during relocation. | See S8 | None new |
| 9 | **Replan after sponsor changes** (add) | Replan after sponsor changes. Exercise the workflow with this concrete starting case: Updated equipment requirement. | Unaffected assignments remain stable. | Updated equipment requirement. | See S9 | None new |
| 10 | **Export an approved contingency plan** (add) | Export an approved contingency plan. Exercise the workflow with this concrete starting case: Roles, timings, and unresolved items. | Recipients can recreate assigned duties. | Roles, timings, and unresolved items. | See S10 | None new |

## Session plans

### S1 — Load a planned outdoor event (support)

**Turn-1 intent:** Load a planned outdoor event. Exercise the workflow with this concrete starting case: Three activities with resources and times.

**Fixtures:** Three activities with resources and times.

**Hidden checks:** Original event sequence is visible.

### S2 — Add an alternate venue (add)

**Turn-1 intent:** Add an alternate venue. Exercise the workflow with this concrete starting case: Two rooms with measured capacity.

**Fixtures:** Two rooms with measured capacity.

**Hidden checks:** Compatible activities can be placed.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Load a planned outdoor event. | Earlier sample: Three activities with resources and times. Expected: Original event sequence is visible. |

### S3 — Reassign a closed location (add)

**Turn-1 intent:** Reassign a closed location. Exercise the workflow with this concrete starting case: Rain cancels one outdoor zone.

**Fixtures:** Rain cancels one outdoor zone.

**Hidden checks:** Affected tasks move to feasible alternatives.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Add an alternate venue. | Earlier sample: Two rooms with measured capacity. Expected: Compatible activities can be placed. |

### S4 — Respect setup dependencies (add)

**Turn-1 intent:** Respect setup dependencies. Exercise the workflow with this concrete starting case: Two tasks share equipment before opening.

**Fixtures:** Two tasks share equipment before opening.

**Hidden checks:** Transfer and reset durations fit slots.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Reassign a closed location. | Earlier sample: Rain cancels one outdoor zone. Expected: Affected tasks move to feasible alternatives. |

### S5 — Handle volunteer availability (support)

**Turn-1 intent:** Handle volunteer availability. Exercise the workflow with this concrete starting case: Different time windows for two teams.

**Fixtures:** Different time windows for two teams.

**Hidden checks:** Unassigned duties are reported.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Respect setup dependencies. | Earlier sample: Two tasks share equipment before opening. Expected: Transfer and reset durations fit slots. |

### S6 — Compare several rain profiles (add)

**Turn-1 intent:** Compare several rain profiles. Exercise the workflow with this concrete starting case: Mild rain and full closure.

**Fixtures:** Mild rain and full closure.

**Hidden checks:** Each uses stated venue restrictions.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Handle volunteer availability. | Earlier sample: Different time windows for two teams. Expected: Unassigned duties are reported. |

### S7 — Record confirmed arrangements (add)

**Turn-1 intent:** Record confirmed arrangements. Exercise the workflow with this concrete starting case: One activity approved and locked.

**Fixtures:** One activity approved and locked.

**Hidden checks:** Later plan respects confirmed position.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Compare several rain profiles. | Earlier sample: Mild rain and full closure. Expected: Each uses stated venue restrictions. |

### S8 — Offer accessible routes (add)

**Turn-1 intent:** Offer accessible routes. Exercise the workflow with this concrete starting case: One blocked entrance during relocation.

**Fixtures:** One blocked entrance during relocation.

**Hidden checks:** Alternate route remains feasible.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Record confirmed arrangements. | Earlier sample: One activity approved and locked. Expected: Later plan respects confirmed position. |

### S9 — Replan after sponsor changes (add)

**Turn-1 intent:** Replan after sponsor changes. Exercise the workflow with this concrete starting case: Updated equipment requirement.

**Fixtures:** Updated equipment requirement.

**Hidden checks:** Unaffected assignments remain stable.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Offer accessible routes. | Earlier sample: One blocked entrance during relocation. Expected: Alternate route remains feasible. |

### S10 — Export an approved contingency plan (add)

**Turn-1 intent:** Export an approved contingency plan. Exercise the workflow with this concrete starting case: Roles, timings, and unresolved items.

**Fixtures:** Roles, timings, and unresolved items.

**Hidden checks:** Recipients can recreate assigned duties.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Replan after sponsor changes. | Earlier sample: Updated equipment requirement. Expected: Unaffected assignments remain stable. |

[Source idea](https://product-idea-shortlist.parichaymago.chatgpt.site/)
