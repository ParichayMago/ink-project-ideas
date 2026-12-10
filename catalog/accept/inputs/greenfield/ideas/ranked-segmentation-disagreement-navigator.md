# ranked-segmentation-disagreement-navigator — Segmentation disagreement navigator

## Persona

Imaging annotation reviewer who can test new behavior with saved examples and report what actually happened.

## Stack

- Language: Python
- Build: python3 -m compileall -q src
- Test: python3 -m unittest discover -s tests
- Marker: pyproject.toml
- Starter: a Python entry point and unittest smoke check. Use seeded input files and deterministic view snapshots in headless sessions. Stage a locally available desktop toolkit before GUI work.

## Product thinking

My role is imaging annotation reviewer. I need to open two microscope annotation versions, review disagreement by region, and export revised labels with original frame ids.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Load masks with coordinate metadata** (support) | Load masks with coordinate metadata. Exercise the workflow with this concrete starting case: Two synthetic annotations over one image. | Labels align to native pixel grid. | Two synthetic annotations over one image. | From observed results | None new |
| 2 | **Compare labeled regions** (add) | Compare labeled regions. Exercise the workflow with this concrete starting case: Matching object and shifted boundary. | Boundary and detection errors are distinct. | Matching object and shifted boundary. | See S2 | None new |
| 3 | **Match objects across annotation ids** (add) | Match objects across annotation ids. Exercise the workflow with this concrete starting case: Labels numbered differently in both files. | Equivalent regions pair correctly. | Labels numbered differently in both files. | See S3 | None new |
| 4 | **Review overlapping claims** (add) | Review overlapping claims. Exercise the workflow with this concrete starting case: One split versus one merged region. | Differing interpretations both remain. | One split versus one merged region. | See S4 | None new |
| 5 | **Compute agreement metrics** (add) | Compute agreement metrics. Exercise the workflow with this concrete starting case: Known small masks with hand-counted pixels. | Intersections and overlap scores match. | Known small masks with hand-counted pixels. | See S5 | None new |
| 6 | **Inspect high-risk areas** (add) | Inspect high-risk areas. Exercise the workflow with this concrete starting case: Two ambiguous adjacent structures. | Viewer can isolate requested region. | Two ambiguous adjacent structures. | See S6 | None new |
| 7 | **Resolve a reviewed region** (add) | Resolve a reviewed region. Exercise the workflow with this concrete starting case: One chosen correction and untouched neighbor. | Only selected region changes. | One chosen correction and untouched neighbor. | See S7 | None new |
| 8 | **Keep annotation versions** (add) | Keep annotation versions. Exercise the workflow with this concrete starting case: Saved historical review and later correction. | Each state reopens with original masks. | Saved historical review and later correction. | See S8 | None new |
| 9 | **Scale tiled images** (optimise) | Scale tiled images. Exercise the workflow with this concrete starting case: Seeded large field with one changed tile. | Indexed differences match reference. | Seeded large field with one changed tile. | See S9 | None new |
| 10 | **Export reviewed labels** (add) | Export reviewed labels. Exercise the workflow with this concrete starting case: Approved changes and unresolved cases. | Output preserves coordinates and ids. | Approved changes and unresolved cases. | See S10 | None new |

## Session plans

### S1 — Load masks with coordinate metadata (support)

**Turn-1 intent:** Load masks with coordinate metadata. Exercise the workflow with this concrete starting case: Two synthetic annotations over one image.

**Fixtures:** Two synthetic annotations over one image.

**Hidden checks:** Labels align to native pixel grid.

### S2 — Compare labeled regions (add)

**Turn-1 intent:** Compare labeled regions. Exercise the workflow with this concrete starting case: Matching object and shifted boundary.

**Fixtures:** Matching object and shifted boundary.

**Hidden checks:** Boundary and detection errors are distinct.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Load masks with coordinate metadata. | Earlier sample: Two synthetic annotations over one image. Expected: Labels align to native pixel grid. |

### S3 — Match objects across annotation ids (add)

**Turn-1 intent:** Match objects across annotation ids. Exercise the workflow with this concrete starting case: Labels numbered differently in both files.

**Fixtures:** Labels numbered differently in both files.

**Hidden checks:** Equivalent regions pair correctly.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Compare labeled regions. | Earlier sample: Matching object and shifted boundary. Expected: Boundary and detection errors are distinct. |

### S4 — Review overlapping claims (add)

**Turn-1 intent:** Review overlapping claims. Exercise the workflow with this concrete starting case: One split versus one merged region.

**Fixtures:** One split versus one merged region.

**Hidden checks:** Differing interpretations both remain.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Match objects across annotation ids. | Earlier sample: Labels numbered differently in both files. Expected: Equivalent regions pair correctly. |

### S5 — Compute agreement metrics (add)

**Turn-1 intent:** Compute agreement metrics. Exercise the workflow with this concrete starting case: Known small masks with hand-counted pixels.

**Fixtures:** Known small masks with hand-counted pixels.

**Hidden checks:** Intersections and overlap scores match.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Review overlapping claims. | Earlier sample: One split versus one merged region. Expected: Differing interpretations both remain. |

### S6 — Inspect high-risk areas (add)

**Turn-1 intent:** Inspect high-risk areas. Exercise the workflow with this concrete starting case: Two ambiguous adjacent structures.

**Fixtures:** Two ambiguous adjacent structures.

**Hidden checks:** Viewer can isolate requested region.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Compute agreement metrics. | Earlier sample: Known small masks with hand-counted pixels. Expected: Intersections and overlap scores match. |

### S7 — Resolve a reviewed region (add)

**Turn-1 intent:** Resolve a reviewed region. Exercise the workflow with this concrete starting case: One chosen correction and untouched neighbor.

**Fixtures:** One chosen correction and untouched neighbor.

**Hidden checks:** Only selected region changes.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Inspect high-risk areas. | Earlier sample: Two ambiguous adjacent structures. Expected: Viewer can isolate requested region. |

### S8 — Keep annotation versions (add)

**Turn-1 intent:** Keep annotation versions. Exercise the workflow with this concrete starting case: Saved historical review and later correction.

**Fixtures:** Saved historical review and later correction.

**Hidden checks:** Each state reopens with original masks.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Resolve a reviewed region. | Earlier sample: One chosen correction and untouched neighbor. Expected: Only selected region changes. |

### S9 — Scale tiled images (optimise)

**Turn-1 intent:** Scale tiled images. Exercise the workflow with this concrete starting case: Seeded large field with one changed tile.

**Fixtures:** Seeded large field with one changed tile.

**Hidden checks:** Indexed differences match reference.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Keep annotation versions. | Earlier sample: Saved historical review and later correction. Expected: Each state reopens with original masks. |

### S10 — Export reviewed labels (add)

**Turn-1 intent:** Export reviewed labels. Exercise the workflow with this concrete starting case: Approved changes and unresolved cases.

**Fixtures:** Approved changes and unresolved cases.

**Hidden checks:** Output preserves coordinates and ids.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Scale tiled images. | Earlier sample: Seeded large field with one changed tile. Expected: Indexed differences match reference. |

[Source idea](https://product-idea-shortlist.parichaymago.chatgpt.site/)
