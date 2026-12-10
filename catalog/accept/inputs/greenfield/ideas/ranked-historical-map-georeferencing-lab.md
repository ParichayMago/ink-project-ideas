# ranked-historical-map-georeferencing-lab — Historical map georeferencing lab

## Persona

Historical cartographer who can test new behavior with saved examples and report what actually happened.

## Stack

- Language: Python
- Build: python3 -m compileall -q src
- Test: python3 -m unittest discover -s tests
- Marker: pyproject.toml
- Starter: a Python entry point and unittest smoke check. Use seeded input files and deterministic view snapshots in headless sessions. Stage a locally available desktop toolkit before GUI work.

## Product thinking

My role is historical cartographer. I need to align a scanned survey map to control points, inspect residuals, and mark areas whose mapped positions are unreliable.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Open original map and reference** (add) | Open original map and reference. Exercise the workflow with this concrete starting case: Synthetic scanned grid and surveyed points. | Both coordinate spaces are clear. | Synthetic scanned grid and surveyed points. | From observed results | None new |
| 2 | **Pair control points** (add) | Pair control points. Exercise the workflow with this concrete starting case: Four landmarks with known offset. | Pair directions remain correct. | Four landmarks with known offset. | See S2 | None new |
| 3 | **Fit a simple transform** (add) | Fit a simple transform. Exercise the workflow with this concrete starting case: Scale, rotation, and translation fixture. | Recovered parameters match reference. | Scale, rotation, and translation fixture. | See S3 | None new |
| 4 | **Compare perspective model** (add) | Compare perspective model. Exercise the workflow with this concrete starting case: Skewed original grid. | Correct transform lowers held-out errors. | Skewed original grid. | See S4 | None new |
| 5 | **Isolate a poor control** (add) | Isolate a poor control. Exercise the workflow with this concrete starting case: One deliberately shifted landmark. | Residual report names the point. | One deliberately shifted landmark. | See S5 | None new |
| 6 | **Map weak coverage** (add) | Map weak coverage. Exercise the workflow with this concrete starting case: Points clustered in one region. | Distant uncertain region is labeled. | Points clustered in one region. | See S6 | None new |
| 7 | **Preserve historic annotation** (add) | Preserve historic annotation. Exercise the workflow with this concrete starting case: One label on original scan. | Registration preserves its source span. | One label on original scan. | See S7 | None new |
| 8 | **Export a warped derivative** (add) | Export a warped derivative. Exercise the workflow with this concrete starting case: Known transform over test grid. | Sidecar coordinates match landmarks. | Known transform over test grid. | See S8 | None new |
| 9 | **Compare two rectifications** (add) | Compare two rectifications. Exercise the workflow with this concrete starting case: Alternative control selection. | Differences cite chosen anchors. | Alternative control selection. | See S9 | None new |
| 10 | **Save a restoration evidence set** (add) | Save a restoration evidence set. Exercise the workflow with this concrete starting case: Approved transformation and rejected control. | Another tool can verify point mapping. | Approved transformation and rejected control. | See S10 | None new |

## Session plans

### S1 — Open original map and reference (add)

**Turn-1 intent:** Open original map and reference. Exercise the workflow with this concrete starting case: Synthetic scanned grid and surveyed points.

**Fixtures:** Synthetic scanned grid and surveyed points.

**Hidden checks:** Both coordinate spaces are clear.

### S2 — Pair control points (add)

**Turn-1 intent:** Pair control points. Exercise the workflow with this concrete starting case: Four landmarks with known offset.

**Fixtures:** Four landmarks with known offset.

**Hidden checks:** Pair directions remain correct.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Open original map and reference. | Earlier sample: Synthetic scanned grid and surveyed points. Expected: Both coordinate spaces are clear. |

### S3 — Fit a simple transform (add)

**Turn-1 intent:** Fit a simple transform. Exercise the workflow with this concrete starting case: Scale, rotation, and translation fixture.

**Fixtures:** Scale, rotation, and translation fixture.

**Hidden checks:** Recovered parameters match reference.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Pair control points. | Earlier sample: Four landmarks with known offset. Expected: Pair directions remain correct. |

### S4 — Compare perspective model (add)

**Turn-1 intent:** Compare perspective model. Exercise the workflow with this concrete starting case: Skewed original grid.

**Fixtures:** Skewed original grid.

**Hidden checks:** Correct transform lowers held-out errors.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Fit a simple transform. | Earlier sample: Scale, rotation, and translation fixture. Expected: Recovered parameters match reference. |

### S5 — Isolate a poor control (add)

**Turn-1 intent:** Isolate a poor control. Exercise the workflow with this concrete starting case: One deliberately shifted landmark.

**Fixtures:** One deliberately shifted landmark.

**Hidden checks:** Residual report names the point.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Compare perspective model. | Earlier sample: Skewed original grid. Expected: Correct transform lowers held-out errors. |

### S6 — Map weak coverage (add)

**Turn-1 intent:** Map weak coverage. Exercise the workflow with this concrete starting case: Points clustered in one region.

**Fixtures:** Points clustered in one region.

**Hidden checks:** Distant uncertain region is labeled.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Isolate a poor control. | Earlier sample: One deliberately shifted landmark. Expected: Residual report names the point. |

### S7 — Preserve historic annotation (add)

**Turn-1 intent:** Preserve historic annotation. Exercise the workflow with this concrete starting case: One label on original scan.

**Fixtures:** One label on original scan.

**Hidden checks:** Registration preserves its source span.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Map weak coverage. | Earlier sample: Points clustered in one region. Expected: Distant uncertain region is labeled. |

### S8 — Export a warped derivative (add)

**Turn-1 intent:** Export a warped derivative. Exercise the workflow with this concrete starting case: Known transform over test grid.

**Fixtures:** Known transform over test grid.

**Hidden checks:** Sidecar coordinates match landmarks.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Preserve historic annotation. | Earlier sample: One label on original scan. Expected: Registration preserves its source span. |

### S9 — Compare two rectifications (add)

**Turn-1 intent:** Compare two rectifications. Exercise the workflow with this concrete starting case: Alternative control selection.

**Fixtures:** Alternative control selection.

**Hidden checks:** Differences cite chosen anchors.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Export a warped derivative. | Earlier sample: Known transform over test grid. Expected: Sidecar coordinates match landmarks. |

### S10 — Save a restoration evidence set (add)

**Turn-1 intent:** Save a restoration evidence set. Exercise the workflow with this concrete starting case: Approved transformation and rejected control.

**Fixtures:** Approved transformation and rejected control.

**Hidden checks:** Another tool can verify point mapping.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Compare two rectifications. | Earlier sample: Alternative control selection. Expected: Differences cite chosen anchors. |

[Source idea](https://product-idea-shortlist.parichaymago.chatgpt.site/)
