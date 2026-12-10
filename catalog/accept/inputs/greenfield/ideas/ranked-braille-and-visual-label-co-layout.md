# ranked-braille-and-visual-label-co-layout — Braille and visual label co-layout

## Persona

Museum signage designer who can test new behavior with saved examples and report what actually happened.

## Stack

- Language: Python
- Build: python3 -m compileall -q src
- Test: python3 -m unittest discover -s tests
- Marker: pyproject.toml
- Starter: a Python entry point and unittest smoke check. Use seeded input files and deterministic view snapshots in headless sessions. Stage a locally available desktop toolkit before GUI work.

## Product thinking

My role is museum signage designer. I need to plan museum label placement around original cases, inspect visual and tactile reach, then export a measured layout.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Load an original case plan** (support) | Load an original case plan. Exercise the workflow with this concrete starting case: Two exhibit objects and mounting areas. | Dimensions normalize to declared units. | Two exhibit objects and mounting areas. | From observed results | None new |
| 2 | **Place a visual label** (add) | Place a visual label. Exercise the workflow with this concrete starting case: Known sightline in a rectangular case. | Layout respects viewer range. | Known sightline in a rectangular case. | See S2 | None new |
| 3 | **Place tactile text panel** (add) | Place tactile text panel. Exercise the workflow with this concrete starting case: Supplied synthetic Braille dot grid. | Dot spacing and panel bounds are preserved. | Supplied synthetic Braille dot grid. | See S3 | None new |
| 4 | **Check reach clearance** (add) | Check reach clearance. Exercise the workflow with this concrete starting case: One label placed behind a barrier. | Unreachable panel is flagged. | One label placed behind a barrier. | See S4 | None new |
| 5 | **Resolve competing positions** (add) | Resolve competing positions. Exercise the workflow with this concrete starting case: Tactile and visual zones overlap. | Both layouts can be reviewed separately. | Tactile and visual zones overlap. | See S5 | None new |
| 6 | **Compare alternative label revisions** (add) | Compare alternative label revisions. Exercise the workflow with this concrete starting case: Facsimile panels with changed translation length. | New panel still fits measured footprint. | Facsimile panels with changed translation length. | See S6 | None new |
| 7 | **Handle equipment alternatives** (support) | Handle equipment alternatives. Exercise the workflow with this concrete starting case: One case with different mounting depths. | Constraints follow selected case. | One case with different mounting depths. | See S7 | None new |
| 8 | **Validate logical reading sequence** (reliability) | Validate logical reading sequence. Exercise the workflow with this concrete starting case: Two adjacent labels and section markers. | Order matches the intended route. | Two adjacent labels and section markers. | See S8 | None new |
| 9 | **Save a full-scale proof** (add) | Save a full-scale proof. Exercise the workflow with this concrete starting case: Paper scale and two tactile grids. | Printed marks match reference dimensions. | Paper scale and two tactile grids. | See S9 | None new |
| 10 | **Export a sign package** (add) | Export a sign package. Exercise the workflow with this concrete starting case: Approved placements and rejected options. | Evidence list reconstructs the final layout. | Approved placements and rejected options. | See S10 | None new |

## Session plans

### S1 — Load an original case plan (support)

**Turn-1 intent:** Load an original case plan. Exercise the workflow with this concrete starting case: Two exhibit objects and mounting areas.

**Fixtures:** Two exhibit objects and mounting areas.

**Hidden checks:** Dimensions normalize to declared units.

### S2 — Place a visual label (add)

**Turn-1 intent:** Place a visual label. Exercise the workflow with this concrete starting case: Known sightline in a rectangular case.

**Fixtures:** Known sightline in a rectangular case.

**Hidden checks:** Layout respects viewer range.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Load an original case plan. | Earlier sample: Two exhibit objects and mounting areas. Expected: Dimensions normalize to declared units. |

### S3 — Place tactile text panel (add)

**Turn-1 intent:** Place tactile text panel. Exercise the workflow with this concrete starting case: Supplied synthetic Braille dot grid.

**Fixtures:** Supplied synthetic Braille dot grid.

**Hidden checks:** Dot spacing and panel bounds are preserved.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Place a visual label. | Earlier sample: Known sightline in a rectangular case. Expected: Layout respects viewer range. |

### S4 — Check reach clearance (add)

**Turn-1 intent:** Check reach clearance. Exercise the workflow with this concrete starting case: One label placed behind a barrier.

**Fixtures:** One label placed behind a barrier.

**Hidden checks:** Unreachable panel is flagged.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Place tactile text panel. | Earlier sample: Supplied synthetic Braille dot grid. Expected: Dot spacing and panel bounds are preserved. |

### S5 — Resolve competing positions (add)

**Turn-1 intent:** Resolve competing positions. Exercise the workflow with this concrete starting case: Tactile and visual zones overlap.

**Fixtures:** Tactile and visual zones overlap.

**Hidden checks:** Both layouts can be reviewed separately.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Check reach clearance. | Earlier sample: One label placed behind a barrier. Expected: Unreachable panel is flagged. |

### S6 — Compare alternative label revisions (add)

**Turn-1 intent:** Compare alternative label revisions. Exercise the workflow with this concrete starting case: Facsimile panels with changed translation length.

**Fixtures:** Facsimile panels with changed translation length.

**Hidden checks:** New panel still fits measured footprint.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Resolve competing positions. | Earlier sample: Tactile and visual zones overlap. Expected: Both layouts can be reviewed separately. |

### S7 — Handle equipment alternatives (support)

**Turn-1 intent:** Handle equipment alternatives. Exercise the workflow with this concrete starting case: One case with different mounting depths.

**Fixtures:** One case with different mounting depths.

**Hidden checks:** Constraints follow selected case.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Compare alternative label revisions. | Earlier sample: Facsimile panels with changed translation length. Expected: New panel still fits measured footprint. |

### S8 — Validate logical reading sequence (reliability)

**Turn-1 intent:** Validate logical reading sequence. Exercise the workflow with this concrete starting case: Two adjacent labels and section markers.

**Fixtures:** Two adjacent labels and section markers.

**Hidden checks:** Order matches the intended route.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Handle equipment alternatives. | Earlier sample: One case with different mounting depths. Expected: Constraints follow selected case. |

### S9 — Save a full-scale proof (add)

**Turn-1 intent:** Save a full-scale proof. Exercise the workflow with this concrete starting case: Paper scale and two tactile grids.

**Fixtures:** Paper scale and two tactile grids.

**Hidden checks:** Printed marks match reference dimensions.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Validate logical reading sequence. | Earlier sample: Two adjacent labels and section markers. Expected: Order matches the intended route. |

### S10 — Export a sign package (add)

**Turn-1 intent:** Export a sign package. Exercise the workflow with this concrete starting case: Approved placements and rejected options.

**Fixtures:** Approved placements and rejected options.

**Hidden checks:** Evidence list reconstructs the final layout.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Save a full-scale proof. | Earlier sample: Paper scale and two tactile grids. Expected: Printed marks match reference dimensions. |

[Source idea](https://product-idea-shortlist.parichaymago.chatgpt.site/)
