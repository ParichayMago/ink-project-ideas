# ranked-shared-stage-accessibility-scenarios — Shared stage accessibility scenarios

## Persona

Event accessibility planner who can test new behavior with saved examples and report what actually happened.

## Stack

- Language: Python
- Build: python3 -m compileall -q src
- Test: python3 -m unittest discover -s tests
- Marker: pyproject.toml
- Starter: a Python entry point and unittest smoke check. Serve only on loopback when needed. Test with local HTTP fixtures and deterministic document snapshots.

## Product thinking

My role is event accessibility planner. I need to plan an event-stage setup, examine access and sightlines, then regenerate the approved option as an organizer's walkthrough.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Load a model venue** (support) | Load a model venue. Exercise the workflow with this concrete starting case: Original stage, entry, and viewing positions. | Geometry preserves dimensions. | Original stage, entry, and viewing positions. | From observed results | None new |
| 2 | **Place seating and paths** (add) | Place seating and paths. Exercise the workflow with this concrete starting case: Two accessible seating areas. | Both connect to valid routes. | Two accessible seating areas. | See S2 | None new |
| 3 | **Compare stage heights** (add) | Compare stage heights. Exercise the workflow with this concrete starting case: Two layouts with different sightlines. | Sightline report matches model geometry. | Two layouts with different sightlines. | See S3 | None new |
| 4 | **Check setup windows** (add) | Check setup windows. Exercise the workflow with this concrete starting case: Timed equipment installation and door closure. | Route availability follows time. | Timed equipment installation and door closure. | See S4 | None new |
| 5 | **Review substitute layouts** (add) | Review substitute layouts. Exercise the workflow with this concrete starting case: Two furniture placements. | Effects on width and view are shown. | Two furniture placements. | See S5 | None new |
| 6 | **Place a spoken landmark route** (add) | Place a spoken landmark route. Exercise the workflow with this concrete starting case: Selected entrance and seating location. | Route order is accurate. | Selected entrance and seating location. | See S6 | None new |
| 7 | **Simulate a blocked entry** (add) | Simulate a blocked entry. Exercise the workflow with this concrete starting case: Planned doorway temporarily unavailable. | Walkthrough offers feasible alternate path. | Planned doorway temporarily unavailable. | See S7 | None new |
| 8 | **Record assumption differences** (add) | Record assumption differences. Exercise the workflow with this concrete starting case: One approximate corridor measurement. | Uncertain access remains distinguished. | One approximate corridor measurement. | See S8 | None new |
| 9 | **Save revised event scenarios** (add) | Save revised event scenarios. Exercise the workflow with this concrete starting case: Proposed and approved layouts. | Both remain reconstructible. | Proposed and approved layouts. | See S9 | None new |
| 10 | **Export organizer walkthrough** (add) | Export organizer walkthrough. Exercise the workflow with this concrete starting case: Approved route, schedule, and map. | Second run generates same access notes. | Approved route, schedule, and map. | See S10 | None new |

## Session plans

### S1 — Load a model venue (support)

**Turn-1 intent:** Load a model venue. Exercise the workflow with this concrete starting case: Original stage, entry, and viewing positions.

**Fixtures:** Original stage, entry, and viewing positions.

**Hidden checks:** Geometry preserves dimensions.

### S2 — Place seating and paths (add)

**Turn-1 intent:** Place seating and paths. Exercise the workflow with this concrete starting case: Two accessible seating areas.

**Fixtures:** Two accessible seating areas.

**Hidden checks:** Both connect to valid routes.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Load a model venue. | Earlier sample: Original stage, entry, and viewing positions. Expected: Geometry preserves dimensions. |

### S3 — Compare stage heights (add)

**Turn-1 intent:** Compare stage heights. Exercise the workflow with this concrete starting case: Two layouts with different sightlines.

**Fixtures:** Two layouts with different sightlines.

**Hidden checks:** Sightline report matches model geometry.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Place seating and paths. | Earlier sample: Two accessible seating areas. Expected: Both connect to valid routes. |

### S4 — Check setup windows (add)

**Turn-1 intent:** Check setup windows. Exercise the workflow with this concrete starting case: Timed equipment installation and door closure.

**Fixtures:** Timed equipment installation and door closure.

**Hidden checks:** Route availability follows time.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Compare stage heights. | Earlier sample: Two layouts with different sightlines. Expected: Sightline report matches model geometry. |

### S5 — Review substitute layouts (add)

**Turn-1 intent:** Review substitute layouts. Exercise the workflow with this concrete starting case: Two furniture placements.

**Fixtures:** Two furniture placements.

**Hidden checks:** Effects on width and view are shown.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Check setup windows. | Earlier sample: Timed equipment installation and door closure. Expected: Route availability follows time. |

### S6 — Place a spoken landmark route (add)

**Turn-1 intent:** Place a spoken landmark route. Exercise the workflow with this concrete starting case: Selected entrance and seating location.

**Fixtures:** Selected entrance and seating location.

**Hidden checks:** Route order is accurate.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Review substitute layouts. | Earlier sample: Two furniture placements. Expected: Effects on width and view are shown. |

### S7 — Simulate a blocked entry (add)

**Turn-1 intent:** Simulate a blocked entry. Exercise the workflow with this concrete starting case: Planned doorway temporarily unavailable.

**Fixtures:** Planned doorway temporarily unavailable.

**Hidden checks:** Walkthrough offers feasible alternate path.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Place a spoken landmark route. | Earlier sample: Selected entrance and seating location. Expected: Route order is accurate. |

### S8 — Record assumption differences (add)

**Turn-1 intent:** Record assumption differences. Exercise the workflow with this concrete starting case: One approximate corridor measurement.

**Fixtures:** One approximate corridor measurement.

**Hidden checks:** Uncertain access remains distinguished.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Simulate a blocked entry. | Earlier sample: Planned doorway temporarily unavailable. Expected: Walkthrough offers feasible alternate path. |

### S9 — Save revised event scenarios (add)

**Turn-1 intent:** Save revised event scenarios. Exercise the workflow with this concrete starting case: Proposed and approved layouts.

**Fixtures:** Proposed and approved layouts.

**Hidden checks:** Both remain reconstructible.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Record assumption differences. | Earlier sample: One approximate corridor measurement. Expected: Uncertain access remains distinguished. |

### S10 — Export organizer walkthrough (add)

**Turn-1 intent:** Export organizer walkthrough. Exercise the workflow with this concrete starting case: Approved route, schedule, and map.

**Fixtures:** Approved route, schedule, and map.

**Hidden checks:** Second run generates same access notes.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Save revised event scenarios. | Earlier sample: Proposed and approved layouts. Expected: Both remain reconstructible. |

[Source idea](https://product-idea-shortlist.parichaymago.chatgpt.site/)
