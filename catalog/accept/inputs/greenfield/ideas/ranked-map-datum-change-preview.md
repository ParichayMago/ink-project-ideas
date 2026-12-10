# ranked-map-datum-change-preview — Map datum change preview

## Persona

Spatial data editor who can test new behavior with saved examples and report what actually happened.

## Stack

- Language: Python
- Build: python3 -m compileall -q src
- Test: python3 -m unittest discover -s tests
- Marker: pyproject.toml
- Starter: a Python entry point and unittest smoke check. Use seeded input files and deterministic view snapshots in headless sessions. Stage a locally available desktop toolkit before GUI work.

## Product thinking

My role is spatial data editor. I need to compare shapes changed by a map datum migration, identify ambiguous areas, and save a candidate transition map.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Read original layer metadata** (support) | Read original layer metadata. Exercise the workflow with this concrete starting case: Two synthetic coordinate definitions. | Each source reference is identified. | Two synthetic coordinate definitions. | From observed results | None new |
| 2 | **Transform a control point** (add) | Transform a control point. Exercise the workflow with this concrete starting case: Hand-calculated translation example. | Mapped point matches expected coordinates. | Hand-calculated translation example. | See S2 | None new |
| 3 | **Overlay before and after geometry** (add) | Overlay before and after geometry. Exercise the workflow with this concrete starting case: Three polygons with small shifts. | Moved edges and units are explicit. | Three polygons with small shifts. | See S3 | None new |
| 4 | **Report affected area** (add) | Report affected area. Exercise the workflow with this concrete starting case: One boundary segment near reference. | Change area matches reference overlay. | One boundary segment near reference. | See S4 | None new |
| 5 | **Detect invalid input CRS** (reliability) | Detect invalid input CRS. Exercise the workflow with this concrete starting case: One unspecified coordinate declaration. | Conversion pauses for that layer. | One unspecified coordinate declaration. | See S5 | None new |
| 6 | **Compare alternate transforms** (add) | Compare alternate transforms. Exercise the workflow with this concrete starting case: Two proposed parameter sets. | Differences remain separately reviewable. | Two proposed parameter sets. | See S6 | None new |
| 7 | **Distinguish rounding artifacts** (add) | Distinguish rounding artifacts. Exercise the workflow with this concrete starting case: Subprecision changes at known bounds. | Expected tiny shifts are classified. | Subprecision changes at known bounds. | See S7 | None new |
| 8 | **Annotate uncertain features** (add) | Annotate uncertain features. Exercise the workflow with this concrete starting case: Reviewer marks one disputed edge. | Comment follows stable feature id. | Reviewer marks one disputed edge. | See S8 | None new |
| 9 | **Refresh after input revision** (add) | Refresh after input revision. Exercise the workflow with this concrete starting case: One polygon corrected earlier. | Earlier comparison remains reproducible. | One polygon corrected earlier. | See S9 | None new |
| 10 | **Export approved exceptions** (add) | Export approved exceptions. Exercise the workflow with this concrete starting case: Accepted and rejected geometry moves. | Both retain source and target coordinates. | Accepted and rejected geometry moves. | See S10 | None new |

## Session plans

### S1 — Read original layer metadata (support)

**Turn-1 intent:** Read original layer metadata. Exercise the workflow with this concrete starting case: Two synthetic coordinate definitions.

**Fixtures:** Two synthetic coordinate definitions.

**Hidden checks:** Each source reference is identified.

### S2 — Transform a control point (add)

**Turn-1 intent:** Transform a control point. Exercise the workflow with this concrete starting case: Hand-calculated translation example.

**Fixtures:** Hand-calculated translation example.

**Hidden checks:** Mapped point matches expected coordinates.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Read original layer metadata. | Earlier sample: Two synthetic coordinate definitions. Expected: Each source reference is identified. |

### S3 — Overlay before and after geometry (add)

**Turn-1 intent:** Overlay before and after geometry. Exercise the workflow with this concrete starting case: Three polygons with small shifts.

**Fixtures:** Three polygons with small shifts.

**Hidden checks:** Moved edges and units are explicit.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Transform a control point. | Earlier sample: Hand-calculated translation example. Expected: Mapped point matches expected coordinates. |

### S4 — Report affected area (add)

**Turn-1 intent:** Report affected area. Exercise the workflow with this concrete starting case: One boundary segment near reference.

**Fixtures:** One boundary segment near reference.

**Hidden checks:** Change area matches reference overlay.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Overlay before and after geometry. | Earlier sample: Three polygons with small shifts. Expected: Moved edges and units are explicit. |

### S5 — Detect invalid input CRS (reliability)

**Turn-1 intent:** Detect invalid input CRS. Exercise the workflow with this concrete starting case: One unspecified coordinate declaration.

**Fixtures:** One unspecified coordinate declaration.

**Hidden checks:** Conversion pauses for that layer.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Report affected area. | Earlier sample: One boundary segment near reference. Expected: Change area matches reference overlay. |

### S6 — Compare alternate transforms (add)

**Turn-1 intent:** Compare alternate transforms. Exercise the workflow with this concrete starting case: Two proposed parameter sets.

**Fixtures:** Two proposed parameter sets.

**Hidden checks:** Differences remain separately reviewable.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Detect invalid input CRS. | Earlier sample: One unspecified coordinate declaration. Expected: Conversion pauses for that layer. |

### S7 — Distinguish rounding artifacts (add)

**Turn-1 intent:** Distinguish rounding artifacts. Exercise the workflow with this concrete starting case: Subprecision changes at known bounds.

**Fixtures:** Subprecision changes at known bounds.

**Hidden checks:** Expected tiny shifts are classified.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Compare alternate transforms. | Earlier sample: Two proposed parameter sets. Expected: Differences remain separately reviewable. |

### S8 — Annotate uncertain features (add)

**Turn-1 intent:** Annotate uncertain features. Exercise the workflow with this concrete starting case: Reviewer marks one disputed edge.

**Fixtures:** Reviewer marks one disputed edge.

**Hidden checks:** Comment follows stable feature id.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Distinguish rounding artifacts. | Earlier sample: Subprecision changes at known bounds. Expected: Expected tiny shifts are classified. |

### S9 — Refresh after input revision (add)

**Turn-1 intent:** Refresh after input revision. Exercise the workflow with this concrete starting case: One polygon corrected earlier.

**Fixtures:** One polygon corrected earlier.

**Hidden checks:** Earlier comparison remains reproducible.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Annotate uncertain features. | Earlier sample: Reviewer marks one disputed edge. Expected: Comment follows stable feature id. |

### S10 — Export approved exceptions (add)

**Turn-1 intent:** Export approved exceptions. Exercise the workflow with this concrete starting case: Accepted and rejected geometry moves.

**Fixtures:** Accepted and rejected geometry moves.

**Hidden checks:** Both retain source and target coordinates.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Refresh after input revision. | Earlier sample: One polygon corrected earlier. Expected: Earlier comparison remains reproducible. |

[Source idea](https://product-idea-shortlist.parichaymago.chatgpt.site/)
