# ranked-field-sampling-accessibility-planner — Field sampling accessibility planner

## Persona

Fieldwork coordinator who can test new behavior with saved examples and report what actually happened.

## Stack

- Language: Python
- Build: python3 -m compileall -q src
- Test: python3 -m unittest discover -s tests
- Marker: pyproject.toml
- Starter: a Python entry point and unittest smoke check. Use seeded input files and deterministic view snapshots in headless sessions. Stage a locally available desktop toolkit before GUI work.

## Product thinking

My role is fieldwork coordinator. I need to plan sampling visits around measured walking constraints, simulate a closure, and compare what coverage remains achievable.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Load a synthetic survey area** (support) | Load a synthetic survey area. Exercise the workflow with this concrete starting case: Six sites with distances and grades. | Site properties match fixture. | Six sites with distances and grades. | From observed results | None new |
| 2 | **Assign equipment constraints** (add) | Assign equipment constraints. Exercise the workflow with this concrete starting case: One heavy kit and one narrow bridge. | Infeasible path is excluded. | One heavy kit and one narrow bridge. | See S2 | None new |
| 3 | **Plan a visit order** (add) | Plan a visit order. Exercise the workflow with this concrete starting case: Three required sites and fixed day window. | Sequence completes within limits. | Three required sites and fixed day window. | See S3 | None new |
| 4 | **Apply step-free conditions** (add) | Apply step-free conditions. Exercise the workflow with this concrete starting case: One steep route and an alternative. | Chosen plan meets access settings. | One steep route and an alternative. | See S4 | None new |
| 5 | **Model a route closure** (add) | Model a route closure. Exercise the workflow with this concrete starting case: A reported inaccessible trail segment. | Unreachable sites are named. | A reported inaccessible trail segment. | See S5 | None new |
| 6 | **Compare coverage tradeoffs** (add) | Compare coverage tradeoffs. Exercise the workflow with this concrete starting case: Two feasible plans under equal hours. | Completed visits count matches schedules. | Two feasible plans under equal hours. | See S6 | None new |
| 7 | **Account for access uncertainty** (add) | Account for access uncertainty. Exercise the workflow with this concrete starting case: One condition unverified. | Possible route is distinguished. | One condition unverified. | See S7 | None new |
| 8 | **Save and revise a planned day** (add) | Save and revise a planned day. Exercise the workflow with this concrete starting case: New measurement changes one site duration. | Old plan remains reconstructible. | New measurement changes one site duration. | See S8 | None new |
| 9 | **Check a longer seeded survey** (add) | Check a longer seeded survey. Exercise the workflow with this concrete starting case: Synthetic connected area with one bottleneck. | Planner never exceeds constraints. | Synthetic connected area with one bottleneck. | See S9 | None new |
| 10 | **Export visit evidence** (add) | Export visit evidence. Exercise the workflow with this concrete starting case: Selected route and deferred points. | Reimport preserves order and limitations. | Selected route and deferred points. | See S10 | None new |

## Session plans

### S1 — Load a synthetic survey area (support)

**Turn-1 intent:** Load a synthetic survey area. Exercise the workflow with this concrete starting case: Six sites with distances and grades.

**Fixtures:** Six sites with distances and grades.

**Hidden checks:** Site properties match fixture.

### S2 — Assign equipment constraints (add)

**Turn-1 intent:** Assign equipment constraints. Exercise the workflow with this concrete starting case: One heavy kit and one narrow bridge.

**Fixtures:** One heavy kit and one narrow bridge.

**Hidden checks:** Infeasible path is excluded.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Load a synthetic survey area. | Earlier sample: Six sites with distances and grades. Expected: Site properties match fixture. |

### S3 — Plan a visit order (add)

**Turn-1 intent:** Plan a visit order. Exercise the workflow with this concrete starting case: Three required sites and fixed day window.

**Fixtures:** Three required sites and fixed day window.

**Hidden checks:** Sequence completes within limits.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Assign equipment constraints. | Earlier sample: One heavy kit and one narrow bridge. Expected: Infeasible path is excluded. |

### S4 — Apply step-free conditions (add)

**Turn-1 intent:** Apply step-free conditions. Exercise the workflow with this concrete starting case: One steep route and an alternative.

**Fixtures:** One steep route and an alternative.

**Hidden checks:** Chosen plan meets access settings.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Plan a visit order. | Earlier sample: Three required sites and fixed day window. Expected: Sequence completes within limits. |

### S5 — Model a route closure (add)

**Turn-1 intent:** Model a route closure. Exercise the workflow with this concrete starting case: A reported inaccessible trail segment.

**Fixtures:** A reported inaccessible trail segment.

**Hidden checks:** Unreachable sites are named.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Apply step-free conditions. | Earlier sample: One steep route and an alternative. Expected: Chosen plan meets access settings. |

### S6 — Compare coverage tradeoffs (add)

**Turn-1 intent:** Compare coverage tradeoffs. Exercise the workflow with this concrete starting case: Two feasible plans under equal hours.

**Fixtures:** Two feasible plans under equal hours.

**Hidden checks:** Completed visits count matches schedules.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Model a route closure. | Earlier sample: A reported inaccessible trail segment. Expected: Unreachable sites are named. |

### S7 — Account for access uncertainty (add)

**Turn-1 intent:** Account for access uncertainty. Exercise the workflow with this concrete starting case: One condition unverified.

**Fixtures:** One condition unverified.

**Hidden checks:** Possible route is distinguished.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Compare coverage tradeoffs. | Earlier sample: Two feasible plans under equal hours. Expected: Completed visits count matches schedules. |

### S8 — Save and revise a planned day (add)

**Turn-1 intent:** Save and revise a planned day. Exercise the workflow with this concrete starting case: New measurement changes one site duration.

**Fixtures:** New measurement changes one site duration.

**Hidden checks:** Old plan remains reconstructible.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Account for access uncertainty. | Earlier sample: One condition unverified. Expected: Possible route is distinguished. |

### S9 — Check a longer seeded survey (add)

**Turn-1 intent:** Check a longer seeded survey. Exercise the workflow with this concrete starting case: Synthetic connected area with one bottleneck.

**Fixtures:** Synthetic connected area with one bottleneck.

**Hidden checks:** Planner never exceeds constraints.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Save and revise a planned day. | Earlier sample: New measurement changes one site duration. Expected: Old plan remains reconstructible. |

### S10 — Export visit evidence (add)

**Turn-1 intent:** Export visit evidence. Exercise the workflow with this concrete starting case: Selected route and deferred points.

**Fixtures:** Selected route and deferred points.

**Hidden checks:** Reimport preserves order and limitations.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Check a longer seeded survey. | Earlier sample: Synthetic connected area with one bottleneck. Expected: Planner never exceeds constraints. |

[Source idea](https://product-idea-shortlist.parichaymago.chatgpt.site/)
