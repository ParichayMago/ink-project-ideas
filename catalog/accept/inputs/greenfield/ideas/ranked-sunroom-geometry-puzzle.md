# ranked-sunroom-geometry-puzzle — Sunroom geometry puzzle

## Persona

Original environmental puzzle designer who can test new behavior with saved examples and report what actually happened.

## Stack

- Language: Python
- Build: python3 -m compileall -q src
- Test: python3 -m unittest discover -s tests
- Marker: pyproject.toml
- Starter: a Python entry point and unittest smoke check. Use seeded input files and deterministic view snapshots in headless sessions. Stage a locally available desktop toolkit before GUI work.

## Product thinking

My role is original environmental puzzle designer. I need to arrange greenhouse panels for one season, inspect the shadow pattern, and revise a level until several target schedules can work.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Draw an original sunroom grid** (add) | Draw an original sunroom grid. Exercise the workflow with this concrete starting case: Four panels and three marked plants. | All cells match the fixture. | Four panels and three marked plants. | From observed results | None new |
| 2 | **Model one sun position** (add) | Model one sun position. Exercise the workflow with this concrete starting case: Known shadow direction. | Shadow path hits expected cells. | Known shadow direction. | See S2 | None new |
| 3 | **Establish a seasonal objective** (add) | Establish a seasonal objective. Exercise the workflow with this concrete starting case: Two plant light quotas. | Checker reflects stated exposure rules. | Two plant light quotas. | See S3 | None new |
| 4 | **Move shade panels** (add) | Move shade panels. Exercise the workflow with this concrete starting case: One adjustable frame with limited rotations. | Placements respect authored constraints. | One adjustable frame with limited rotations. | See S4 | None new |
| 5 | **Compare seasonal outcomes** (add) | Compare seasonal outcomes. Exercise the workflow with this concrete starting case: Two time windows and same layout. | Light total changes by actual angles. | Two time windows and same layout. | See S5 | None new |
| 6 | **Introduce resource limits** (add) | Introduce resource limits. Exercise the workflow with this concrete starting case: Three useful panels and two available slots. | Invalid placement exceeds allowed budget. | Three useful panels and two available slots. | See S6 | None new |
| 7 | **Rehearse a failed layout** (add) | Rehearse a failed layout. Exercise the workflow with this concrete starting case: Known underlit plant and unchanged neighbor. | Failure identifies the actual quota. | Known underlit plant and unchanged neighbor. | See S7 | None new |
| 8 | **Author a new puzzle** (add) | Author a new puzzle. Exercise the workflow with this concrete starting case: Original room with multiple valid arrangements. | Level reopens with same terrain and goals. | Original room with multiple valid arrangements. | See S8 | None new |
| 9 | **Find a repeatable solution** (add) | Find a repeatable solution. Exercise the workflow with this concrete starting case: One small scenario with known valid sequence. | Replay achieves each required quota. | One small scenario with known valid sequence. | See S9 | None new |
| 10 | **Export a puzzle pack** (add) | Export a puzzle pack. Exercise the workflow with this concrete starting case: Three original levels and solution replays. | Fresh session reproduces target states. | Three original levels and solution replays. | See S10 | None new |

## Session plans

### S1 — Draw an original sunroom grid (add)

**Turn-1 intent:** Draw an original sunroom grid. Exercise the workflow with this concrete starting case: Four panels and three marked plants.

**Fixtures:** Four panels and three marked plants.

**Hidden checks:** All cells match the fixture.

### S2 — Model one sun position (add)

**Turn-1 intent:** Model one sun position. Exercise the workflow with this concrete starting case: Known shadow direction.

**Fixtures:** Known shadow direction.

**Hidden checks:** Shadow path hits expected cells.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Draw an original sunroom grid. | Earlier sample: Four panels and three marked plants. Expected: All cells match the fixture. |

### S3 — Establish a seasonal objective (add)

**Turn-1 intent:** Establish a seasonal objective. Exercise the workflow with this concrete starting case: Two plant light quotas.

**Fixtures:** Two plant light quotas.

**Hidden checks:** Checker reflects stated exposure rules.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Model one sun position. | Earlier sample: Known shadow direction. Expected: Shadow path hits expected cells. |

### S4 — Move shade panels (add)

**Turn-1 intent:** Move shade panels. Exercise the workflow with this concrete starting case: One adjustable frame with limited rotations.

**Fixtures:** One adjustable frame with limited rotations.

**Hidden checks:** Placements respect authored constraints.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Establish a seasonal objective. | Earlier sample: Two plant light quotas. Expected: Checker reflects stated exposure rules. |

### S5 — Compare seasonal outcomes (add)

**Turn-1 intent:** Compare seasonal outcomes. Exercise the workflow with this concrete starting case: Two time windows and same layout.

**Fixtures:** Two time windows and same layout.

**Hidden checks:** Light total changes by actual angles.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Move shade panels. | Earlier sample: One adjustable frame with limited rotations. Expected: Placements respect authored constraints. |

### S6 — Introduce resource limits (add)

**Turn-1 intent:** Introduce resource limits. Exercise the workflow with this concrete starting case: Three useful panels and two available slots.

**Fixtures:** Three useful panels and two available slots.

**Hidden checks:** Invalid placement exceeds allowed budget.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Compare seasonal outcomes. | Earlier sample: Two time windows and same layout. Expected: Light total changes by actual angles. |

### S7 — Rehearse a failed layout (add)

**Turn-1 intent:** Rehearse a failed layout. Exercise the workflow with this concrete starting case: Known underlit plant and unchanged neighbor.

**Fixtures:** Known underlit plant and unchanged neighbor.

**Hidden checks:** Failure identifies the actual quota.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Introduce resource limits. | Earlier sample: Three useful panels and two available slots. Expected: Invalid placement exceeds allowed budget. |

### S8 — Author a new puzzle (add)

**Turn-1 intent:** Author a new puzzle. Exercise the workflow with this concrete starting case: Original room with multiple valid arrangements.

**Fixtures:** Original room with multiple valid arrangements.

**Hidden checks:** Level reopens with same terrain and goals.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Rehearse a failed layout. | Earlier sample: Known underlit plant and unchanged neighbor. Expected: Failure identifies the actual quota. |

### S9 — Find a repeatable solution (add)

**Turn-1 intent:** Find a repeatable solution. Exercise the workflow with this concrete starting case: One small scenario with known valid sequence.

**Fixtures:** One small scenario with known valid sequence.

**Hidden checks:** Replay achieves each required quota.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Author a new puzzle. | Earlier sample: Original room with multiple valid arrangements. Expected: Level reopens with same terrain and goals. |

### S10 — Export a puzzle pack (add)

**Turn-1 intent:** Export a puzzle pack. Exercise the workflow with this concrete starting case: Three original levels and solution replays.

**Fixtures:** Three original levels and solution replays.

**Hidden checks:** Fresh session reproduces target states.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Find a repeatable solution. | Earlier sample: One small scenario with known valid sequence. Expected: Replay achieves each required quota. |

[Source idea](https://product-idea-shortlist.parichaymago.chatgpt.site/)
