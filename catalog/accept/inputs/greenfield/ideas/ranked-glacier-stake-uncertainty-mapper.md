# ranked-glacier-stake-uncertainty-mapper — Glacier stake uncertainty mapper

## Persona

Survey data analyst who can test new behavior with saved examples and report what actually happened.

## Stack

- Language: Python
- Build: python3 -m compileall -q src
- Test: python3 -m unittest discover -s tests
- Marker: pyproject.toml
- Starter: a Python entry point and unittest smoke check. Use seeded input files and deterministic view snapshots in headless sessions. Stage a locally available desktop toolkit before GUI work.

## Product thinking

My role is survey data analyst. I need to inspect repeated stake measurements, adjust a confidence estimate, and export glacier movement with reliable uncertainty bounds.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Import synthetic stake positions** (support) | Import synthetic stake positions. Exercise the workflow with this concrete starting case: Four points tied to measured benchmarks. | Coordinates and datum are visible. | Four points tied to measured benchmarks. | From observed results | None new |
| 2 | **Pair repeated observations** (add) | Pair repeated observations. Exercise the workflow with this concrete starting case: Same stake names and moved labels. | Identity remains distinct. | Same stake names and moved labels. | See S2 | None new |
| 3 | **Compute displacement** (add) | Compute displacement. Exercise the workflow with this concrete starting case: Known translation between visits. | Motion vector matches reference. | Known translation between visits. | See S3 | None new |
| 4 | **Propagate measurement uncertainty** (add) | Propagate measurement uncertainty. Exercise the workflow with this concrete starting case: Two independent error models. | Bounds include the known displacement. | Two independent error models. | See S4 | None new |
| 5 | **Fit a shifted reference** (add) | Fit a shifted reference. Exercise the workflow with this concrete starting case: One control stake moved separately. | Potential frame bias is reported. | One control stake moved separately. | See S5 | None new |
| 6 | **Review unmatched points** (add) | Review unmatched points. Exercise the workflow with this concrete starting case: A lost stake and new replacement. | Unmatched locations remain explicit. | A lost stake and new replacement. | See S6 | None new |
| 7 | **Compare seasons** (add) | Compare seasons. Exercise the workflow with this concrete starting case: Two annual windows with different lengths. | Rates normalize by actual elapsed period. | Two annual windows with different lengths. | See S7 | None new |
| 8 | **Show correlated uncertainty** (add) | Show correlated uncertainty. Exercise the workflow with this concrete starting case: Shared reference uncertainty across points. | Combined confidence uses declared covariance. | Shared reference uncertainty across points. | See S8 | None new |
| 9 | **Revise an observation** (add) | Revise an observation. Exercise the workflow with this concrete starting case: Corrected coordinate for one stake. | Only its dependent outputs update. | Corrected coordinate for one stake. | See S9 | None new |
| 10 | **Export verifiable movement map** (add) | Export verifiable movement map. Exercise the workflow with this concrete starting case: Selected season and reference controls. | Rerun regenerates all vectors and uncertainty. | Selected season and reference controls. | See S10 | None new |

## Session plans

### S1 — Import synthetic stake positions (support)

**Turn-1 intent:** Import synthetic stake positions. Exercise the workflow with this concrete starting case: Four points tied to measured benchmarks.

**Fixtures:** Four points tied to measured benchmarks.

**Hidden checks:** Coordinates and datum are visible.

### S2 — Pair repeated observations (add)

**Turn-1 intent:** Pair repeated observations. Exercise the workflow with this concrete starting case: Same stake names and moved labels.

**Fixtures:** Same stake names and moved labels.

**Hidden checks:** Identity remains distinct.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Import synthetic stake positions. | Earlier sample: Four points tied to measured benchmarks. Expected: Coordinates and datum are visible. |

### S3 — Compute displacement (add)

**Turn-1 intent:** Compute displacement. Exercise the workflow with this concrete starting case: Known translation between visits.

**Fixtures:** Known translation between visits.

**Hidden checks:** Motion vector matches reference.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Pair repeated observations. | Earlier sample: Same stake names and moved labels. Expected: Identity remains distinct. |

### S4 — Propagate measurement uncertainty (add)

**Turn-1 intent:** Propagate measurement uncertainty. Exercise the workflow with this concrete starting case: Two independent error models.

**Fixtures:** Two independent error models.

**Hidden checks:** Bounds include the known displacement.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Compute displacement. | Earlier sample: Known translation between visits. Expected: Motion vector matches reference. |

### S5 — Fit a shifted reference (add)

**Turn-1 intent:** Fit a shifted reference. Exercise the workflow with this concrete starting case: One control stake moved separately.

**Fixtures:** One control stake moved separately.

**Hidden checks:** Potential frame bias is reported.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Propagate measurement uncertainty. | Earlier sample: Two independent error models. Expected: Bounds include the known displacement. |

### S6 — Review unmatched points (add)

**Turn-1 intent:** Review unmatched points. Exercise the workflow with this concrete starting case: A lost stake and new replacement.

**Fixtures:** A lost stake and new replacement.

**Hidden checks:** Unmatched locations remain explicit.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Fit a shifted reference. | Earlier sample: One control stake moved separately. Expected: Potential frame bias is reported. |

### S7 — Compare seasons (add)

**Turn-1 intent:** Compare seasons. Exercise the workflow with this concrete starting case: Two annual windows with different lengths.

**Fixtures:** Two annual windows with different lengths.

**Hidden checks:** Rates normalize by actual elapsed period.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Review unmatched points. | Earlier sample: A lost stake and new replacement. Expected: Unmatched locations remain explicit. |

### S8 — Show correlated uncertainty (add)

**Turn-1 intent:** Show correlated uncertainty. Exercise the workflow with this concrete starting case: Shared reference uncertainty across points.

**Fixtures:** Shared reference uncertainty across points.

**Hidden checks:** Combined confidence uses declared covariance.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Compare seasons. | Earlier sample: Two annual windows with different lengths. Expected: Rates normalize by actual elapsed period. |

### S9 — Revise an observation (add)

**Turn-1 intent:** Revise an observation. Exercise the workflow with this concrete starting case: Corrected coordinate for one stake.

**Fixtures:** Corrected coordinate for one stake.

**Hidden checks:** Only its dependent outputs update.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Show correlated uncertainty. | Earlier sample: Shared reference uncertainty across points. Expected: Combined confidence uses declared covariance. |

### S10 — Export verifiable movement map (add)

**Turn-1 intent:** Export verifiable movement map. Exercise the workflow with this concrete starting case: Selected season and reference controls.

**Fixtures:** Selected season and reference controls.

**Hidden checks:** Rerun regenerates all vectors and uncertainty.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Revise an observation. | Earlier sample: Corrected coordinate for one stake. Expected: Only its dependent outputs update. |

[Source idea](https://product-idea-shortlist.parichaymago.chatgpt.site/)
