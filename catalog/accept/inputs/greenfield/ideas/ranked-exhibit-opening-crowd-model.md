# ranked-exhibit-opening-crowd-model — Exhibit opening crowd model

## Persona

Venue operations analyst who can test new behavior with saved examples and report what actually happened.

## Stack

- Language: Python
- Build: python3 -m compileall -q src
- Test: python3 -m unittest discover -s tests
- Marker: pyproject.toml
- Starter: a Python entry point and unittest smoke check. Use seeded input files and deterministic view snapshots in headless sessions. Stage a locally available desktop toolkit before GUI work.

## Product thinking

My role is venue operations analyst. I need to rehearse a public gallery opening, edit entry and exit layout, and inspect crowd-flow bottlenecks under the same arrivals.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Load an original floor map** (support) | Load an original floor map. Exercise the workflow with this concrete starting case: Two entrances and one narrow hallway. | Connectivity matches measured fixture. | Two entrances and one narrow hallway. | From observed results | None new |
| 2 | **Simulate one arrival group** (add) | Simulate one arrival group. Exercise the workflow with this concrete starting case: Known arrival times and entry route. | Progression matches reference. | Known arrival times and entry route. | See S2 | None new |
| 3 | **Add entrance capacity** (add) | Add entrance capacity. Exercise the workflow with this concrete starting case: Short queue at a constrained doorway. | Waiting times respect flow limit. | Short queue at a constrained doorway. | See S3 | None new |
| 4 | **Compare revised exit layout** (add) | Compare revised exit layout. Exercise the workflow with this concrete starting case: New open doorway in same floor plan. | Crowd path changes only where feasible. | New open doorway in same floor plan. | See S4 | None new |
| 5 | **Model an accessibility constraint** (add) | Model an accessibility constraint. Exercise the workflow with this concrete starting case: One longer accessible route. | Assigned paths meet restrictions. | One longer accessible route. | See S5 | None new |
| 6 | **Inspect queue spill** (add) | Inspect queue spill. Exercise the workflow with this concrete starting case: Known burst extending into separate corridor. | Report identifies time and affected region. | Known burst extending into separate corridor. | See S6 | None new |
| 7 | **Calibrate scenario inputs** (add) | Calibrate scenario inputs. Exercise the workflow with this concrete starting case: Synthetic passage counts. | Residuals are visible and reproducible. | Synthetic passage counts. | See S7 | None new |
| 8 | **Compare alternative opening schedules** (add) | Compare alternative opening schedules. Exercise the workflow with this concrete starting case: Staggered and simultaneous arrivals. | Differences use same attendance and seed. | Staggered and simultaneous arrivals. | See S8 | None new |
| 9 | **Save and replay a layout** (add) | Save and replay a layout. Exercise the workflow with this concrete starting case: Earlier venue geometry and recorded arrivals. | Results reproduce after reopening. | Earlier venue geometry and recorded arrivals. | See S9 | None new |
| 10 | **Export a venue decision brief** (add) | Export a venue decision brief. Exercise the workflow with this concrete starting case: Approved entrance plan and rejected alternative. | Each reruns with audit details. | Approved entrance plan and rejected alternative. | See S10 | None new |

## Session plans

### S1 — Load an original floor map (support)

**Turn-1 intent:** Load an original floor map. Exercise the workflow with this concrete starting case: Two entrances and one narrow hallway.

**Fixtures:** Two entrances and one narrow hallway.

**Hidden checks:** Connectivity matches measured fixture.

### S2 — Simulate one arrival group (add)

**Turn-1 intent:** Simulate one arrival group. Exercise the workflow with this concrete starting case: Known arrival times and entry route.

**Fixtures:** Known arrival times and entry route.

**Hidden checks:** Progression matches reference.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Load an original floor map. | Earlier sample: Two entrances and one narrow hallway. Expected: Connectivity matches measured fixture. |

### S3 — Add entrance capacity (add)

**Turn-1 intent:** Add entrance capacity. Exercise the workflow with this concrete starting case: Short queue at a constrained doorway.

**Fixtures:** Short queue at a constrained doorway.

**Hidden checks:** Waiting times respect flow limit.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Simulate one arrival group. | Earlier sample: Known arrival times and entry route. Expected: Progression matches reference. |

### S4 — Compare revised exit layout (add)

**Turn-1 intent:** Compare revised exit layout. Exercise the workflow with this concrete starting case: New open doorway in same floor plan.

**Fixtures:** New open doorway in same floor plan.

**Hidden checks:** Crowd path changes only where feasible.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Add entrance capacity. | Earlier sample: Short queue at a constrained doorway. Expected: Waiting times respect flow limit. |

### S5 — Model an accessibility constraint (add)

**Turn-1 intent:** Model an accessibility constraint. Exercise the workflow with this concrete starting case: One longer accessible route.

**Fixtures:** One longer accessible route.

**Hidden checks:** Assigned paths meet restrictions.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Compare revised exit layout. | Earlier sample: New open doorway in same floor plan. Expected: Crowd path changes only where feasible. |

### S6 — Inspect queue spill (add)

**Turn-1 intent:** Inspect queue spill. Exercise the workflow with this concrete starting case: Known burst extending into separate corridor.

**Fixtures:** Known burst extending into separate corridor.

**Hidden checks:** Report identifies time and affected region.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Model an accessibility constraint. | Earlier sample: One longer accessible route. Expected: Assigned paths meet restrictions. |

### S7 — Calibrate scenario inputs (add)

**Turn-1 intent:** Calibrate scenario inputs. Exercise the workflow with this concrete starting case: Synthetic passage counts.

**Fixtures:** Synthetic passage counts.

**Hidden checks:** Residuals are visible and reproducible.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Inspect queue spill. | Earlier sample: Known burst extending into separate corridor. Expected: Report identifies time and affected region. |

### S8 — Compare alternative opening schedules (add)

**Turn-1 intent:** Compare alternative opening schedules. Exercise the workflow with this concrete starting case: Staggered and simultaneous arrivals.

**Fixtures:** Staggered and simultaneous arrivals.

**Hidden checks:** Differences use same attendance and seed.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Calibrate scenario inputs. | Earlier sample: Synthetic passage counts. Expected: Residuals are visible and reproducible. |

### S9 — Save and replay a layout (add)

**Turn-1 intent:** Save and replay a layout. Exercise the workflow with this concrete starting case: Earlier venue geometry and recorded arrivals.

**Fixtures:** Earlier venue geometry and recorded arrivals.

**Hidden checks:** Results reproduce after reopening.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Compare alternative opening schedules. | Earlier sample: Staggered and simultaneous arrivals. Expected: Differences use same attendance and seed. |

### S10 — Export a venue decision brief (add)

**Turn-1 intent:** Export a venue decision brief. Exercise the workflow with this concrete starting case: Approved entrance plan and rejected alternative.

**Fixtures:** Approved entrance plan and rejected alternative.

**Hidden checks:** Each reruns with audit details.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Save and replay a layout. | Earlier sample: Earlier venue geometry and recorded arrivals. Expected: Results reproduce after reopening. |

[Source idea](https://product-idea-shortlist.parichaymago.chatgpt.site/)
