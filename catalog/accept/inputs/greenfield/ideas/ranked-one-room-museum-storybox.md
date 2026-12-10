# ranked-one-room-museum-storybox — One-room museum storybox

## Persona

Interactive narrative designer who can test new behavior with saved examples and report what actually happened.

## Stack

- Language: Python
- Build: python3 -m compileall -q src
- Test: python3 -m unittest discover -s tests
- Marker: pyproject.toml
- Starter: a Python entry point and unittest smoke check. Use seeded input files and deterministic view snapshots in headless sessions. Stage a locally available desktop toolkit before GUI work.

## Product thinking

My role is interactive narrative designer. I need to design a museum scene, move lamps and exhibits, test alternate readings of the story, and package the original scenario.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Lay out original exhibits** (add) | Lay out original exhibits. Exercise the workflow with this concrete starting case: Four objects and two lamps. | Positions match authored scene. | Four objects and two lamps. | From observed results | None new |
| 2 | **Inspect a selectable object** (add) | Inspect a selectable object. Exercise the workflow with this concrete starting case: Two labels at different distances. | Interaction selects intended object. | Two labels at different distances. | See S2 | None new |
| 3 | **Model light-dependent clues** (add) | Model light-dependent clues. Exercise the workflow with this concrete starting case: One item visible under specified angle. | Only qualifying scene reveals clue. | One item visible under specified angle. | See S3 | None new |
| 4 | **Add original story rules** (add) | Add original story rules. Exercise the workflow with this concrete starting case: Two interpretations tied to clue sets. | Each conclusion requires correct evidence. | Two interpretations tied to clue sets. | See S4 | None new |
| 5 | **Move objects between cases** (add) | Move objects between cases. Exercise the workflow with this concrete starting case: One rearrangement changes sightline. | Updated clue state matches geometry. | One rearrangement changes sightline. | See S5 | None new |
| 6 | **Resolve competing placements** (add) | Resolve competing placements. Exercise the workflow with this concrete starting case: Two props overlap on one plinth. | Placement validator diagnoses it. | Two props overlap on one plinth. | See S6 | None new |
| 7 | **Test replay after reordering** (add) | Test replay after reordering. Exercise the workflow with this concrete starting case: Author edits furniture placement. | Old replay uses original version. | Author edits furniture placement. | See S7 | None new |
| 8 | **Add a second valid interpretation** (add) | Add a second valid interpretation. Exercise the workflow with this concrete starting case: Different light and clue path. | Checker accepts both authentic routes. | Different light and clue path. | See S8 | None new |
| 9 | **Author a room scenario** (add) | Author a room scenario. Exercise the workflow with this concrete starting case: New scene and known walkthrough. | Saved scenario reloads correctly. | New scene and known walkthrough. | See S9 | None new |
| 10 | **Export an interactive story pack** (add) | Export an interactive story pack. Exercise the workflow with this concrete starting case: Approved exhibits, states, and tests. | Fresh run reaches expected endings. | Approved exhibits, states, and tests. | See S10 | None new |

## Session plans

### S1 — Lay out original exhibits (add)

**Turn-1 intent:** Lay out original exhibits. Exercise the workflow with this concrete starting case: Four objects and two lamps.

**Fixtures:** Four objects and two lamps.

**Hidden checks:** Positions match authored scene.

### S2 — Inspect a selectable object (add)

**Turn-1 intent:** Inspect a selectable object. Exercise the workflow with this concrete starting case: Two labels at different distances.

**Fixtures:** Two labels at different distances.

**Hidden checks:** Interaction selects intended object.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Lay out original exhibits. | Earlier sample: Four objects and two lamps. Expected: Positions match authored scene. |

### S3 — Model light-dependent clues (add)

**Turn-1 intent:** Model light-dependent clues. Exercise the workflow with this concrete starting case: One item visible under specified angle.

**Fixtures:** One item visible under specified angle.

**Hidden checks:** Only qualifying scene reveals clue.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Inspect a selectable object. | Earlier sample: Two labels at different distances. Expected: Interaction selects intended object. |

### S4 — Add original story rules (add)

**Turn-1 intent:** Add original story rules. Exercise the workflow with this concrete starting case: Two interpretations tied to clue sets.

**Fixtures:** Two interpretations tied to clue sets.

**Hidden checks:** Each conclusion requires correct evidence.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Model light-dependent clues. | Earlier sample: One item visible under specified angle. Expected: Only qualifying scene reveals clue. |

### S5 — Move objects between cases (add)

**Turn-1 intent:** Move objects between cases. Exercise the workflow with this concrete starting case: One rearrangement changes sightline.

**Fixtures:** One rearrangement changes sightline.

**Hidden checks:** Updated clue state matches geometry.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Add original story rules. | Earlier sample: Two interpretations tied to clue sets. Expected: Each conclusion requires correct evidence. |

### S6 — Resolve competing placements (add)

**Turn-1 intent:** Resolve competing placements. Exercise the workflow with this concrete starting case: Two props overlap on one plinth.

**Fixtures:** Two props overlap on one plinth.

**Hidden checks:** Placement validator diagnoses it.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Move objects between cases. | Earlier sample: One rearrangement changes sightline. Expected: Updated clue state matches geometry. |

### S7 — Test replay after reordering (add)

**Turn-1 intent:** Test replay after reordering. Exercise the workflow with this concrete starting case: Author edits furniture placement.

**Fixtures:** Author edits furniture placement.

**Hidden checks:** Old replay uses original version.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Resolve competing placements. | Earlier sample: Two props overlap on one plinth. Expected: Placement validator diagnoses it. |

### S8 — Add a second valid interpretation (add)

**Turn-1 intent:** Add a second valid interpretation. Exercise the workflow with this concrete starting case: Different light and clue path.

**Fixtures:** Different light and clue path.

**Hidden checks:** Checker accepts both authentic routes.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Test replay after reordering. | Earlier sample: Author edits furniture placement. Expected: Old replay uses original version. |

### S9 — Author a room scenario (add)

**Turn-1 intent:** Author a room scenario. Exercise the workflow with this concrete starting case: New scene and known walkthrough.

**Fixtures:** New scene and known walkthrough.

**Hidden checks:** Saved scenario reloads correctly.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Add a second valid interpretation. | Earlier sample: Different light and clue path. Expected: Checker accepts both authentic routes. |

### S10 — Export an interactive story pack (add)

**Turn-1 intent:** Export an interactive story pack. Exercise the workflow with this concrete starting case: Approved exhibits, states, and tests.

**Fixtures:** Approved exhibits, states, and tests.

**Hidden checks:** Fresh run reaches expected endings.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Author a room scenario. | Earlier sample: New scene and known walkthrough. Expected: Saved scenario reloads correctly. |

[Source idea](https://product-idea-shortlist.parichaymago.chatgpt.site/)
