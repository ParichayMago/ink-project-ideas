# ranked-boundary-negotiation-layer — Boundary negotiation layer

## Persona

Parcel mapping officer who can test new behavior with saved examples and report what actually happened.

## Stack

- Language: Python
- Build: python3 -m compileall -q src
- Test: python3 -m unittest discover -s tests
- Marker: pyproject.toml
- Starter: a Python entry point and unittest smoke check. Use seeded input files and deterministic view snapshots in headless sessions. Stage a locally available desktop toolkit before GUI work.

## Product thinking

My role is parcel mapping officer. I need to load two versions of a proposed boundary, compare which parcels switch jurisdiction, and export the reviewed difference.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Import two parcel layers** (support) | Import two parcel layers. Exercise the workflow with this concrete starting case: Five original abstract parcels. | Every parcel keeps source identity. | Five original abstract parcels. | From observed results | None new |
| 2 | **Align coordinate references** (add) | Align coordinate references. Exercise the workflow with this concrete starting case: Two known affine map frames. | Overlay lands within fixed tolerance. | Two known affine map frames. | See S2 | None new |
| 3 | **Calculate changed coverage** (add) | Calculate changed coverage. Exercise the workflow with this concrete starting case: One boundary moved across two parcels. | Affected area matches reference geometry. | One boundary moved across two parcels. | See S3 | None new |
| 4 | **Flag ambiguous slivers** (add) | Flag ambiguous slivers. Exercise the workflow with this concrete starting case: Small overlap below surveyed resolution. | Sliver stays visible for review. | Small overlap below surveyed resolution. | See S4 | None new |
| 5 | **Compare proposed alternatives** (add) | Compare proposed alternatives. Exercise the workflow with this concrete starting case: Two edited lines with different parcel splits. | Change sets are independent. | Two edited lines with different parcel splits. | See S5 | None new |
| 6 | **Attach evidence to a segment** (add) | Attach evidence to a segment. Exercise the workflow with this concrete starting case: One measurement supporting an edit. | Evidence follows its boundary segment. | One measurement supporting an edit. | See S6 | None new |
| 7 | **Reconcile conflicting edits** (add) | Reconcile conflicting edits. Exercise the workflow with this concrete starting case: Two proposals diverge at one corner. | Conflict retained until reviewed. | Two proposals diverge at one corner. | See S7 | None new |
| 8 | **Check shared topology** (add) | Check shared topology. Exercise the workflow with this concrete starting case: Approved line across adjacent layers. | No holes or double-covered regions are introduced. | Approved line across adjacent layers. | See S8 | None new |
| 9 | **Reassess after source revision** (add) | Reassess after source revision. Exercise the workflow with this concrete starting case: One corrected parcel reference. | Only affected comparisons invalidate. | One corrected parcel reference. | See S9 | None new |
| 10 | **Export approved boundary report** (add) | Export approved boundary report. Exercise the workflow with this concrete starting case: Selected version with uncertainty flags. | Counts and area reconcile on reimport. | Selected version with uncertainty flags. | See S10 | None new |

## Session plans

### S1 — Import two parcel layers (support)

**Turn-1 intent:** Import two parcel layers. Exercise the workflow with this concrete starting case: Five original abstract parcels.

**Fixtures:** Five original abstract parcels.

**Hidden checks:** Every parcel keeps source identity.

### S2 — Align coordinate references (add)

**Turn-1 intent:** Align coordinate references. Exercise the workflow with this concrete starting case: Two known affine map frames.

**Fixtures:** Two known affine map frames.

**Hidden checks:** Overlay lands within fixed tolerance.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Import two parcel layers. | Earlier sample: Five original abstract parcels. Expected: Every parcel keeps source identity. |

### S3 — Calculate changed coverage (add)

**Turn-1 intent:** Calculate changed coverage. Exercise the workflow with this concrete starting case: One boundary moved across two parcels.

**Fixtures:** One boundary moved across two parcels.

**Hidden checks:** Affected area matches reference geometry.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Align coordinate references. | Earlier sample: Two known affine map frames. Expected: Overlay lands within fixed tolerance. |

### S4 — Flag ambiguous slivers (add)

**Turn-1 intent:** Flag ambiguous slivers. Exercise the workflow with this concrete starting case: Small overlap below surveyed resolution.

**Fixtures:** Small overlap below surveyed resolution.

**Hidden checks:** Sliver stays visible for review.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Calculate changed coverage. | Earlier sample: One boundary moved across two parcels. Expected: Affected area matches reference geometry. |

### S5 — Compare proposed alternatives (add)

**Turn-1 intent:** Compare proposed alternatives. Exercise the workflow with this concrete starting case: Two edited lines with different parcel splits.

**Fixtures:** Two edited lines with different parcel splits.

**Hidden checks:** Change sets are independent.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Flag ambiguous slivers. | Earlier sample: Small overlap below surveyed resolution. Expected: Sliver stays visible for review. |

### S6 — Attach evidence to a segment (add)

**Turn-1 intent:** Attach evidence to a segment. Exercise the workflow with this concrete starting case: One measurement supporting an edit.

**Fixtures:** One measurement supporting an edit.

**Hidden checks:** Evidence follows its boundary segment.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Compare proposed alternatives. | Earlier sample: Two edited lines with different parcel splits. Expected: Change sets are independent. |

### S7 — Reconcile conflicting edits (add)

**Turn-1 intent:** Reconcile conflicting edits. Exercise the workflow with this concrete starting case: Two proposals diverge at one corner.

**Fixtures:** Two proposals diverge at one corner.

**Hidden checks:** Conflict retained until reviewed.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Attach evidence to a segment. | Earlier sample: One measurement supporting an edit. Expected: Evidence follows its boundary segment. |

### S8 — Check shared topology (add)

**Turn-1 intent:** Check shared topology. Exercise the workflow with this concrete starting case: Approved line across adjacent layers.

**Fixtures:** Approved line across adjacent layers.

**Hidden checks:** No holes or double-covered regions are introduced.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Reconcile conflicting edits. | Earlier sample: Two proposals diverge at one corner. Expected: Conflict retained until reviewed. |

### S9 — Reassess after source revision (add)

**Turn-1 intent:** Reassess after source revision. Exercise the workflow with this concrete starting case: One corrected parcel reference.

**Fixtures:** One corrected parcel reference.

**Hidden checks:** Only affected comparisons invalidate.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Check shared topology. | Earlier sample: Approved line across adjacent layers. Expected: No holes or double-covered regions are introduced. |

### S10 — Export approved boundary report (add)

**Turn-1 intent:** Export approved boundary report. Exercise the workflow with this concrete starting case: Selected version with uncertainty flags.

**Fixtures:** Selected version with uncertainty flags.

**Hidden checks:** Counts and area reconcile on reimport.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Reassess after source revision. | Earlier sample: One corrected parcel reference. Expected: Only affected comparisons invalidate. |

[Source idea](https://product-idea-shortlist.parichaymago.chatgpt.site/)
