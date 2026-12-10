# ranked-uncertainty-aware-volume-landmarks — Uncertainty-aware volume landmarks

## Persona

Scientific imaging engineer who can test new behavior with saved examples and report what actually happened.

## Stack

- Language: Python
- Build: python3 -m compileall -q src
- Test: python3 -m unittest discover -s tests
- Marker: pyproject.toml
- Starter: a Python entry point and unittest smoke check. Use seeded input files and deterministic view snapshots in headless sessions. Stage a locally available desktop toolkit before GUI work.

## Product thinking

My role is scientific imaging engineer. I need to align two 3D views with uncertain landmarks, inspect confidence, and export the approved transform and point pairs.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Load an original synthetic volume pair** (support) | Load an original synthetic volume pair. Exercise the workflow with this concrete starting case: Two labeled point sets. | Axes and units are preserved. | Two labeled point sets. | From observed results | None new |
| 2 | **Fit landmark alignment** (add) | Fit landmark alignment. Exercise the workflow with this concrete starting case: Known rigid transform. | Residual falls within measurement tolerance. | Known rigid transform. | See S2 | None new |
| 3 | **Assign confidence to landmarks** (add) | Assign confidence to landmarks. Exercise the workflow with this concrete starting case: One less precise point. | Weighting reduces its effect appropriately. | One less precise point. | See S3 | None new |
| 4 | **Handle mismatched landmarks** (support) | Handle mismatched landmarks. Exercise the workflow with this concrete starting case: Extra reference point in one volume. | Unpaired point remains visible. | Extra reference point in one volume. | See S4 | None new |
| 5 | **Compare transform choices** (add) | Compare transform choices. Exercise the workflow with this concrete starting case: Rigid and affine examples. | Output explains model difference. | Rigid and affine examples. | See S5 | None new |
| 6 | **Propagate positional uncertainty** (add) | Propagate positional uncertainty. Exercise the workflow with this concrete starting case: Known symmetric error ranges. | Estimated uncertainty is symmetric as expected. | Known symmetric error ranges. | See S6 | None new |
| 7 | **Check coordinate convention swaps** (add) | Check coordinate convention swaps. Exercise the workflow with this concrete starting case: Axis reversed in one declared frame. | Viewer corrects explicit convention. | Axis reversed in one declared frame. | See S7 | None new |
| 8 | **Inspect residual distribution** (add) | Inspect residual distribution. Exercise the workflow with this concrete starting case: Landmark coverage clustered on one side. | Weak region is labeled. | Landmark coverage clustered on one side. | See S8 | None new |
| 9 | **Repeat on a larger field** (add) | Repeat on a larger field. Exercise the workflow with this concrete starting case: Seeded volume with planted outliers. | Robust fit matches reference bounds. | Seeded volume with planted outliers. | See S9 | None new |
| 10 | **Export a registration comparison** (add) | Export a registration comparison. Exercise the workflow with this concrete starting case: Selected transform and reviewed points. | Second reader reproduces correspondences. | Selected transform and reviewed points. | See S10 | None new |

## Session plans

### S1 — Load an original synthetic volume pair (support)

**Turn-1 intent:** Load an original synthetic volume pair. Exercise the workflow with this concrete starting case: Two labeled point sets.

**Fixtures:** Two labeled point sets.

**Hidden checks:** Axes and units are preserved.

### S2 — Fit landmark alignment (add)

**Turn-1 intent:** Fit landmark alignment. Exercise the workflow with this concrete starting case: Known rigid transform.

**Fixtures:** Known rigid transform.

**Hidden checks:** Residual falls within measurement tolerance.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Load an original synthetic volume pair. | Earlier sample: Two labeled point sets. Expected: Axes and units are preserved. |

### S3 — Assign confidence to landmarks (add)

**Turn-1 intent:** Assign confidence to landmarks. Exercise the workflow with this concrete starting case: One less precise point.

**Fixtures:** One less precise point.

**Hidden checks:** Weighting reduces its effect appropriately.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Fit landmark alignment. | Earlier sample: Known rigid transform. Expected: Residual falls within measurement tolerance. |

### S4 — Handle mismatched landmarks (support)

**Turn-1 intent:** Handle mismatched landmarks. Exercise the workflow with this concrete starting case: Extra reference point in one volume.

**Fixtures:** Extra reference point in one volume.

**Hidden checks:** Unpaired point remains visible.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Assign confidence to landmarks. | Earlier sample: One less precise point. Expected: Weighting reduces its effect appropriately. |

### S5 — Compare transform choices (add)

**Turn-1 intent:** Compare transform choices. Exercise the workflow with this concrete starting case: Rigid and affine examples.

**Fixtures:** Rigid and affine examples.

**Hidden checks:** Output explains model difference.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Handle mismatched landmarks. | Earlier sample: Extra reference point in one volume. Expected: Unpaired point remains visible. |

### S6 — Propagate positional uncertainty (add)

**Turn-1 intent:** Propagate positional uncertainty. Exercise the workflow with this concrete starting case: Known symmetric error ranges.

**Fixtures:** Known symmetric error ranges.

**Hidden checks:** Estimated uncertainty is symmetric as expected.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Compare transform choices. | Earlier sample: Rigid and affine examples. Expected: Output explains model difference. |

### S7 — Check coordinate convention swaps (add)

**Turn-1 intent:** Check coordinate convention swaps. Exercise the workflow with this concrete starting case: Axis reversed in one declared frame.

**Fixtures:** Axis reversed in one declared frame.

**Hidden checks:** Viewer corrects explicit convention.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Propagate positional uncertainty. | Earlier sample: Known symmetric error ranges. Expected: Estimated uncertainty is symmetric as expected. |

### S8 — Inspect residual distribution (add)

**Turn-1 intent:** Inspect residual distribution. Exercise the workflow with this concrete starting case: Landmark coverage clustered on one side.

**Fixtures:** Landmark coverage clustered on one side.

**Hidden checks:** Weak region is labeled.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Check coordinate convention swaps. | Earlier sample: Axis reversed in one declared frame. Expected: Viewer corrects explicit convention. |

### S9 — Repeat on a larger field (add)

**Turn-1 intent:** Repeat on a larger field. Exercise the workflow with this concrete starting case: Seeded volume with planted outliers.

**Fixtures:** Seeded volume with planted outliers.

**Hidden checks:** Robust fit matches reference bounds.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Inspect residual distribution. | Earlier sample: Landmark coverage clustered on one side. Expected: Weak region is labeled. |

### S10 — Export a registration comparison (add)

**Turn-1 intent:** Export a registration comparison. Exercise the workflow with this concrete starting case: Selected transform and reviewed points.

**Fixtures:** Selected transform and reviewed points.

**Hidden checks:** Second reader reproduces correspondences.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Repeat on a larger field. | Earlier sample: Seeded volume with planted outliers. Expected: Robust fit matches reference bounds. |

[Source idea](https://product-idea-shortlist.parichaymago.chatgpt.site/)
