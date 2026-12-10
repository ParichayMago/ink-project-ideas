# ranked-microscope-tile-seam-inspector — Microscope tile seam inspector

## Persona

Scientific imaging technician who can test new behavior with saved examples and report what actually happened.

## Stack

- Language: Python
- Build: python3 -m compileall -q src
- Test: python3 -m unittest discover -s tests
- Marker: pyproject.toml
- Starter: a Python entry point and unittest smoke check. Use seeded input files and deterministic view snapshots in headless sessions. Stage a locally available desktop toolkit before GUI work.

## Product thinking

My role is scientific imaging technician. I need to inspect stitch seams across a tiled acquisition, choose revised alignment or gain, and review what changed before exporting.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Load a synthetic tile set** (support) | Load a synthetic tile set. Exercise the workflow with this concrete starting case: Four generated tiles with overlap. | Tiles retain acquisition coordinates. | Four generated tiles with overlap. | From observed results | None new |
| 2 | **Show shared seam regions** (add) | Show shared seam regions. Exercise the workflow with this concrete starting case: Two tiles with marked landmarks. | Overlap size matches geometry. | Two tiles with marked landmarks. | See S2 | None new |
| 3 | **Measure translation mismatch** (add) | Measure translation mismatch. Exercise the workflow with this concrete starting case: A deliberate two-pixel tile shift. | Estimated shift matches reference. | A deliberate two-pixel tile shift. | See S3 | None new |
| 4 | **Measure gain disagreement** (add) | Measure gain disagreement. Exercise the workflow with this concrete starting case: Known intensity difference in overlap. | Reported gain direction is correct. | Known intensity difference in overlap. | See S4 | None new |
| 5 | **Suggest adjusted alignment** (add) | Suggest adjusted alignment. Exercise the workflow with this concrete starting case: One defective row in a four-tile set. | Correction improves only affected seam. | One defective row in a four-tile set. | See S5 | None new |
| 6 | **Review misleading landmarks** (add) | Review misleading landmarks. Exercise the workflow with this concrete starting case: Repeated texture in one shared region. | Ambiguous fit is flagged. | Repeated texture in one shared region. | See S6 | None new |
| 7 | **Compare alternative blending** (add) | Compare alternative blending. Exercise the workflow with this concrete starting case: Two ramps across same overlap. | Original samples remain untouched. | Two ramps across same overlap. | See S7 | None new |
| 8 | **Handle missing tiles** (support) | Handle missing tiles. Exercise the workflow with this concrete starting case: One absent corner tile. | Missing coverage is explicit. | One absent corner tile. | See S8 | None new |
| 9 | **Reopen an approved correction** (reliability) | Reopen an approved correction. Exercise the workflow with this concrete starting case: Saved transform and raw tiles. | Stitched output reproduces. | Saved transform and raw tiles. | See S9 | None new |
| 10 | **Export seam evidence** (add) | Export seam evidence. Exercise the workflow with this concrete starting case: Before and after preview coordinates. | Plan includes both source and corrected placement. | Before and after preview coordinates. | See S10 | None new |

## Session plans

### S1 — Load a synthetic tile set (support)

**Turn-1 intent:** Load a synthetic tile set. Exercise the workflow with this concrete starting case: Four generated tiles with overlap.

**Fixtures:** Four generated tiles with overlap.

**Hidden checks:** Tiles retain acquisition coordinates.

### S2 — Show shared seam regions (add)

**Turn-1 intent:** Show shared seam regions. Exercise the workflow with this concrete starting case: Two tiles with marked landmarks.

**Fixtures:** Two tiles with marked landmarks.

**Hidden checks:** Overlap size matches geometry.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Load a synthetic tile set. | Earlier sample: Four generated tiles with overlap. Expected: Tiles retain acquisition coordinates. |

### S3 — Measure translation mismatch (add)

**Turn-1 intent:** Measure translation mismatch. Exercise the workflow with this concrete starting case: A deliberate two-pixel tile shift.

**Fixtures:** A deliberate two-pixel tile shift.

**Hidden checks:** Estimated shift matches reference.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Show shared seam regions. | Earlier sample: Two tiles with marked landmarks. Expected: Overlap size matches geometry. |

### S4 — Measure gain disagreement (add)

**Turn-1 intent:** Measure gain disagreement. Exercise the workflow with this concrete starting case: Known intensity difference in overlap.

**Fixtures:** Known intensity difference in overlap.

**Hidden checks:** Reported gain direction is correct.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Measure translation mismatch. | Earlier sample: A deliberate two-pixel tile shift. Expected: Estimated shift matches reference. |

### S5 — Suggest adjusted alignment (add)

**Turn-1 intent:** Suggest adjusted alignment. Exercise the workflow with this concrete starting case: One defective row in a four-tile set.

**Fixtures:** One defective row in a four-tile set.

**Hidden checks:** Correction improves only affected seam.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Measure gain disagreement. | Earlier sample: Known intensity difference in overlap. Expected: Reported gain direction is correct. |

### S6 — Review misleading landmarks (add)

**Turn-1 intent:** Review misleading landmarks. Exercise the workflow with this concrete starting case: Repeated texture in one shared region.

**Fixtures:** Repeated texture in one shared region.

**Hidden checks:** Ambiguous fit is flagged.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Suggest adjusted alignment. | Earlier sample: One defective row in a four-tile set. Expected: Correction improves only affected seam. |

### S7 — Compare alternative blending (add)

**Turn-1 intent:** Compare alternative blending. Exercise the workflow with this concrete starting case: Two ramps across same overlap.

**Fixtures:** Two ramps across same overlap.

**Hidden checks:** Original samples remain untouched.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Review misleading landmarks. | Earlier sample: Repeated texture in one shared region. Expected: Ambiguous fit is flagged. |

### S8 — Handle missing tiles (support)

**Turn-1 intent:** Handle missing tiles. Exercise the workflow with this concrete starting case: One absent corner tile.

**Fixtures:** One absent corner tile.

**Hidden checks:** Missing coverage is explicit.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Compare alternative blending. | Earlier sample: Two ramps across same overlap. Expected: Original samples remain untouched. |

### S9 — Reopen an approved correction (reliability)

**Turn-1 intent:** Reopen an approved correction. Exercise the workflow with this concrete starting case: Saved transform and raw tiles.

**Fixtures:** Saved transform and raw tiles.

**Hidden checks:** Stitched output reproduces.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Handle missing tiles. | Earlier sample: One absent corner tile. Expected: Missing coverage is explicit. |

### S10 — Export seam evidence (add)

**Turn-1 intent:** Export seam evidence. Exercise the workflow with this concrete starting case: Before and after preview coordinates.

**Fixtures:** Before and after preview coordinates.

**Hidden checks:** Plan includes both source and corrected placement.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Reopen an approved correction. | Earlier sample: Saved transform and raw tiles. Expected: Stitched output reproduces. |

[Source idea](https://product-idea-shortlist.parichaymago.chatgpt.site/)
