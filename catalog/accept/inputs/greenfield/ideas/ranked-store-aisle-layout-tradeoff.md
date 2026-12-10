# ranked-store-aisle-layout-tradeoff — Store aisle layout tradeoff

## Persona

Store operations planner who can test new behavior with saved examples and report what actually happened.

## Stack

- Language: Python
- Build: python3 -m compileall -q src
- Test: python3 -m unittest discover -s tests
- Marker: pyproject.toml
- Starter: a Python entry point and unittest smoke check. Use seeded input files and deterministic view snapshots in headless sessions. Stage a locally available desktop toolkit before GUI work.

## Product thinking

My role is store operations planner. I need to preview a store layout change, compare queue spill and restocking paths, then rerun the chosen layout on the same demand.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Load a floor plan** (support) | Load a floor plan. Exercise the workflow with this concrete starting case: Three aisles with measured widths. | Walkable envelope respects obstructions. | Three aisles with measured widths. | From observed results | None new |
| 2 | **Route a normal shopping path** (add) | Route a normal shopping path. Exercise the workflow with this concrete starting case: Entry, shelf, and checkout. | Path length matches reference. | Entry, shelf, and checkout. | See S2 | None new |
| 3 | **Add replenishment clearance** (add) | Add replenishment clearance. Exercise the workflow with this concrete starting case: Cart occupying a narrow aisle. | Blocked sections are shown. | Cart occupying a narrow aisle. | See S3 | None new |
| 4 | **Simulate checkout queues** (add) | Simulate checkout queues. Exercise the workflow with this concrete starting case: Fixed arrival sequence and capacities. | Waits match hand-computed cases. | Fixed arrival sequence and capacities. | See S4 | None new |
| 5 | **Compare two shelf arrangements** (add) | Compare two shelf arrangements. Exercise the workflow with this concrete starting case: Same demand and alternate footprints. | Differences are attributable to layout. | Same demand and alternate footprints. | See S5 | None new |
| 6 | **Check accessible passage** (add) | Check accessible passage. Exercise the workflow with this concrete starting case: A turn below minimum clearance. | Minimum clearance rule catches it. | A turn below minimum clearance. | See S6 | None new |
| 7 | **Model an unavailable checkout** (add) | Model an unavailable checkout. Exercise the workflow with this concrete starting case: One lane closed for ten minutes. | Spill and wait change at known point. | One lane closed for ten minutes. | See S7 | None new |
| 8 | **Preserve selected layout revisions** (add) | Preserve selected layout revisions. Exercise the workflow with this concrete starting case: Approved plan and a rejected variation. | Both reopen with original parameters. | Approved plan and a rejected variation. | See S8 | None new |
| 9 | **Calibrate staffing assumptions** (add) | Calibrate staffing assumptions. Exercise the workflow with this concrete starting case: Synthetic observation counts. | Model reports its residual errors. | Synthetic observation counts. | See S9 | None new |
| 10 | **Export a decision comparison** (add) | Export a decision comparison. Exercise the workflow with this concrete starting case: Before and after layouts with metrics. | Rerun reproduces queue and travel results. | Before and after layouts with metrics. | See S10 | None new |

## Session plans

### S1 — Load a floor plan (support)

**Turn-1 intent:** Load a floor plan. Exercise the workflow with this concrete starting case: Three aisles with measured widths.

**Fixtures:** Three aisles with measured widths.

**Hidden checks:** Walkable envelope respects obstructions.

### S2 — Route a normal shopping path (add)

**Turn-1 intent:** Route a normal shopping path. Exercise the workflow with this concrete starting case: Entry, shelf, and checkout.

**Fixtures:** Entry, shelf, and checkout.

**Hidden checks:** Path length matches reference.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Load a floor plan. | Earlier sample: Three aisles with measured widths. Expected: Walkable envelope respects obstructions. |

### S3 — Add replenishment clearance (add)

**Turn-1 intent:** Add replenishment clearance. Exercise the workflow with this concrete starting case: Cart occupying a narrow aisle.

**Fixtures:** Cart occupying a narrow aisle.

**Hidden checks:** Blocked sections are shown.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Route a normal shopping path. | Earlier sample: Entry, shelf, and checkout. Expected: Path length matches reference. |

### S4 — Simulate checkout queues (add)

**Turn-1 intent:** Simulate checkout queues. Exercise the workflow with this concrete starting case: Fixed arrival sequence and capacities.

**Fixtures:** Fixed arrival sequence and capacities.

**Hidden checks:** Waits match hand-computed cases.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Add replenishment clearance. | Earlier sample: Cart occupying a narrow aisle. Expected: Blocked sections are shown. |

### S5 — Compare two shelf arrangements (add)

**Turn-1 intent:** Compare two shelf arrangements. Exercise the workflow with this concrete starting case: Same demand and alternate footprints.

**Fixtures:** Same demand and alternate footprints.

**Hidden checks:** Differences are attributable to layout.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Simulate checkout queues. | Earlier sample: Fixed arrival sequence and capacities. Expected: Waits match hand-computed cases. |

### S6 — Check accessible passage (add)

**Turn-1 intent:** Check accessible passage. Exercise the workflow with this concrete starting case: A turn below minimum clearance.

**Fixtures:** A turn below minimum clearance.

**Hidden checks:** Minimum clearance rule catches it.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Compare two shelf arrangements. | Earlier sample: Same demand and alternate footprints. Expected: Differences are attributable to layout. |

### S7 — Model an unavailable checkout (add)

**Turn-1 intent:** Model an unavailable checkout. Exercise the workflow with this concrete starting case: One lane closed for ten minutes.

**Fixtures:** One lane closed for ten minutes.

**Hidden checks:** Spill and wait change at known point.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Check accessible passage. | Earlier sample: A turn below minimum clearance. Expected: Minimum clearance rule catches it. |

### S8 — Preserve selected layout revisions (add)

**Turn-1 intent:** Preserve selected layout revisions. Exercise the workflow with this concrete starting case: Approved plan and a rejected variation.

**Fixtures:** Approved plan and a rejected variation.

**Hidden checks:** Both reopen with original parameters.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Model an unavailable checkout. | Earlier sample: One lane closed for ten minutes. Expected: Spill and wait change at known point. |

### S9 — Calibrate staffing assumptions (add)

**Turn-1 intent:** Calibrate staffing assumptions. Exercise the workflow with this concrete starting case: Synthetic observation counts.

**Fixtures:** Synthetic observation counts.

**Hidden checks:** Model reports its residual errors.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Preserve selected layout revisions. | Earlier sample: Approved plan and a rejected variation. Expected: Both reopen with original parameters. |

### S10 — Export a decision comparison (add)

**Turn-1 intent:** Export a decision comparison. Exercise the workflow with this concrete starting case: Before and after layouts with metrics.

**Fixtures:** Before and after layouts with metrics.

**Hidden checks:** Rerun reproduces queue and travel results.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Calibrate staffing assumptions. | Earlier sample: Synthetic observation counts. Expected: Model reports its residual errors. |

[Source idea](https://product-idea-shortlist.parichaymago.chatgpt.site/)
