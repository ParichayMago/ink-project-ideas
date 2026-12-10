# ranked-repeat-transect-deviation-guide — Repeat transect deviation guide

## Persona

Field survey technician who can test new behavior with saved examples and report what actually happened.

## Stack

- Language: TypeScript / Node.js
- Build: node --check src/main.ts
- Test: node --test
- Marker: package.json
- Starter: a Node.js package with a TypeScript entry point and a node:test smoke check. Build the mobile workflow in a local, mobile-sized browser interface. Use scripted viewport and interaction fixtures within the offline harness.

## Product thinking

My role is field survey technician. I need to repeat a field survey along a prescribed line, identify where the observer drifted, and export samples with uncertainty.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Load a planned transect** (support) | Load a planned transect. Exercise the workflow with this concrete starting case: Three surveyed waypoints and known spacing. | Path and markers match reference. | Three surveyed waypoints and known spacing. | From observed results | None new |
| 2 | **Record mock walk points** (add) | Record mock walk points. Exercise the workflow with this concrete starting case: Fixed trace crossing planned route. | Distances to reference are correct. | Fixed trace crossing planned route. | See S2 | None new |
| 3 | **Measure lateral deviation** (add) | Measure lateral deviation. Exercise the workflow with this concrete starting case: One planted drift segment. | Maximum drift matches independent calculation. | One planted drift segment. | See S3 | None new |
| 4 | **Flag uncertain fixes** (add) | Flag uncertain fixes. Exercise the workflow with this concrete starting case: One low-accuracy reading near threshold. | Uncertainty prevents false precision. | One low-accuracy reading near threshold. | See S4 | None new |
| 5 | **Compare repeat passes** (add) | Compare repeat passes. Exercise the workflow with this concrete starting case: Two tracks with same route and reversed direction. | Comparison normalizes orientation. | Two tracks with same route and reversed direction. | See S5 | None new |
| 6 | **Mark missing segments** (add) | Mark missing segments. Exercise the workflow with this concrete starting case: Time gap in a synthetic fix stream. | Gap stays distinct from actual drift. | Time gap in a synthetic fix stream. | See S6 | None new |
| 7 | **Attach site notes** (add) | Attach site notes. Exercise the workflow with this concrete starting case: Two observations at same waypoint. | Both retain independent provenance. | Two observations at same waypoint. | See S7 | None new |
| 8 | **Recover an interrupted assessment** (reliability) | Recover an interrupted assessment. Exercise the workflow with this concrete starting case: Mobile-sized workflow paused after one segment. | Progress restores consistently. | Mobile-sized workflow paused after one segment. | See S8 | None new |
| 9 | **Export field coverage** (add) | Export field coverage. Exercise the workflow with this concrete starting case: Fixture with known sampled and unsampled stretches. | Coverage lengths reconcile. | Fixture with known sampled and unsampled stretches. | See S9 | None new |
| 10 | **Package a repeat survey guide** (add) | Package a repeat survey guide. Exercise the workflow with this concrete starting case: Approved line and compared traces. | Second operator reproduces drift checks. | Approved line and compared traces. | See S10 | None new |

## Session plans

### S1 — Load a planned transect (support)

**Turn-1 intent:** Load a planned transect. Exercise the workflow with this concrete starting case: Three surveyed waypoints and known spacing.

**Fixtures:** Three surveyed waypoints and known spacing.

**Hidden checks:** Path and markers match reference.

### S2 — Record mock walk points (add)

**Turn-1 intent:** Record mock walk points. Exercise the workflow with this concrete starting case: Fixed trace crossing planned route.

**Fixtures:** Fixed trace crossing planned route.

**Hidden checks:** Distances to reference are correct.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Load a planned transect. | Earlier sample: Three surveyed waypoints and known spacing. Expected: Path and markers match reference. |

### S3 — Measure lateral deviation (add)

**Turn-1 intent:** Measure lateral deviation. Exercise the workflow with this concrete starting case: One planted drift segment.

**Fixtures:** One planted drift segment.

**Hidden checks:** Maximum drift matches independent calculation.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Record mock walk points. | Earlier sample: Fixed trace crossing planned route. Expected: Distances to reference are correct. |

### S4 — Flag uncertain fixes (add)

**Turn-1 intent:** Flag uncertain fixes. Exercise the workflow with this concrete starting case: One low-accuracy reading near threshold.

**Fixtures:** One low-accuracy reading near threshold.

**Hidden checks:** Uncertainty prevents false precision.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Measure lateral deviation. | Earlier sample: One planted drift segment. Expected: Maximum drift matches independent calculation. |

### S5 — Compare repeat passes (add)

**Turn-1 intent:** Compare repeat passes. Exercise the workflow with this concrete starting case: Two tracks with same route and reversed direction.

**Fixtures:** Two tracks with same route and reversed direction.

**Hidden checks:** Comparison normalizes orientation.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Flag uncertain fixes. | Earlier sample: One low-accuracy reading near threshold. Expected: Uncertainty prevents false precision. |

### S6 — Mark missing segments (add)

**Turn-1 intent:** Mark missing segments. Exercise the workflow with this concrete starting case: Time gap in a synthetic fix stream.

**Fixtures:** Time gap in a synthetic fix stream.

**Hidden checks:** Gap stays distinct from actual drift.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Compare repeat passes. | Earlier sample: Two tracks with same route and reversed direction. Expected: Comparison normalizes orientation. |

### S7 — Attach site notes (add)

**Turn-1 intent:** Attach site notes. Exercise the workflow with this concrete starting case: Two observations at same waypoint.

**Fixtures:** Two observations at same waypoint.

**Hidden checks:** Both retain independent provenance.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Mark missing segments. | Earlier sample: Time gap in a synthetic fix stream. Expected: Gap stays distinct from actual drift. |

### S8 — Recover an interrupted assessment (reliability)

**Turn-1 intent:** Recover an interrupted assessment. Exercise the workflow with this concrete starting case: Mobile-sized workflow paused after one segment.

**Fixtures:** Mobile-sized workflow paused after one segment.

**Hidden checks:** Progress restores consistently.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Attach site notes. | Earlier sample: Two observations at same waypoint. Expected: Both retain independent provenance. |

### S9 — Export field coverage (add)

**Turn-1 intent:** Export field coverage. Exercise the workflow with this concrete starting case: Fixture with known sampled and unsampled stretches.

**Fixtures:** Fixture with known sampled and unsampled stretches.

**Hidden checks:** Coverage lengths reconcile.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Recover an interrupted assessment. | Earlier sample: Mobile-sized workflow paused after one segment. Expected: Progress restores consistently. |

### S10 — Package a repeat survey guide (add)

**Turn-1 intent:** Package a repeat survey guide. Exercise the workflow with this concrete starting case: Approved line and compared traces.

**Fixtures:** Approved line and compared traces.

**Hidden checks:** Second operator reproduces drift checks.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Export field coverage. | Earlier sample: Fixture with known sampled and unsampled stretches. Expected: Coverage lengths reconcile. |

[Source idea](https://product-idea-shortlist.parichaymago.chatgpt.site/)
