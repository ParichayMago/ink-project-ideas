# ranked-wetland-hydroperiod-explorer — Wetland hydroperiod explorer

## Persona

Hydrology field analyst who can test new behavior with saved examples and report what actually happened.

## Stack

- Language: Python
- Build: python3 -m compileall -q src
- Test: python3 -m unittest discover -s tests
- Marker: pyproject.toml
- Starter: a Python entry point and unittest smoke check. Use seeded input files and deterministic view snapshots in headless sessions. Stage a locally available desktop toolkit before GUI work.

## Product thinking

My role is hydrology field analyst. I need to load seasonal sensor records, change a wetland threshold, and compare lower and upper inundation estimates with missing data marked.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Import synthetic water levels** (support) | Import synthetic water levels. Exercise the workflow with this concrete starting case: Three sensors and matching reference levels. | Units and sites reconcile. | Three sensors and matching reference levels. | From observed results | None new |
| 2 | **Calculate inundated intervals** (add) | Calculate inundated intervals. Exercise the workflow with this concrete starting case: Known crossings around a threshold. | Total time matches expected intervals. | Known crossings around a threshold. | See S2 | None new |
| 3 | **Represent coverage gaps** (add) | Represent coverage gaps. Exercise the workflow with this concrete starting case: A missing interval spanning rising water. | Lower and upper estimates differ visibly. | A missing interval spanning rising water. | See S3 | None new |
| 4 | **Compare threshold uncertainty** (add) | Compare threshold uncertainty. Exercise the workflow with this concrete starting case: Two elevation estimates at same station. | Range contains known possible outcomes. | Two elevation estimates at same station. | See S4 | None new |
| 5 | **Merge alternative observations** (add) | Merge alternative observations. Exercise the workflow with this concrete starting case: Two sensors covering adjacent regions. | Overlapping periods do not double count. | Two sensors covering adjacent regions. | See S5 | None new |
| 6 | **Review drift after calibration** (add) | Review drift after calibration. Exercise the workflow with this concrete starting case: Known sensor shift in a repeat trace. | Only affected interval updates. | Known sensor shift in a repeat trace. | See S6 | None new |
| 7 | **Compare seasons by site** (add) | Compare seasons by site. Exercise the workflow with this concrete starting case: Two synthetic years with unequal coverage. | Report labels coverage explicitly. | Two synthetic years with unequal coverage. | See S7 | None new |
| 8 | **Retain selected scenarios** (add) | Retain selected scenarios. Exercise the workflow with this concrete starting case: Named threshold and missingness rules. | Prior analysis remains reproducible. | Named threshold and missingness rules. | See S8 | None new |
| 9 | **Scale daily estimates** (optimise) | Scale daily estimates. Exercise the workflow with this concrete starting case: Seeded multi-year record. | Batch totals match simple daily sums. | Seeded multi-year record. | See S9 | None new |
| 10 | **Export a review snapshot** (add) | Export a review snapshot. Exercise the workflow with this concrete starting case: Map, input series, bounds and assumptions. | Independent report reconstructs intervals. | Map, input series, bounds and assumptions. | See S10 | None new |

## Session plans

### S1 — Import synthetic water levels (support)

**Turn-1 intent:** Import synthetic water levels. Exercise the workflow with this concrete starting case: Three sensors and matching reference levels.

**Fixtures:** Three sensors and matching reference levels.

**Hidden checks:** Units and sites reconcile.

### S2 — Calculate inundated intervals (add)

**Turn-1 intent:** Calculate inundated intervals. Exercise the workflow with this concrete starting case: Known crossings around a threshold.

**Fixtures:** Known crossings around a threshold.

**Hidden checks:** Total time matches expected intervals.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Import synthetic water levels. | Earlier sample: Three sensors and matching reference levels. Expected: Units and sites reconcile. |

### S3 — Represent coverage gaps (add)

**Turn-1 intent:** Represent coverage gaps. Exercise the workflow with this concrete starting case: A missing interval spanning rising water.

**Fixtures:** A missing interval spanning rising water.

**Hidden checks:** Lower and upper estimates differ visibly.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Calculate inundated intervals. | Earlier sample: Known crossings around a threshold. Expected: Total time matches expected intervals. |

### S4 — Compare threshold uncertainty (add)

**Turn-1 intent:** Compare threshold uncertainty. Exercise the workflow with this concrete starting case: Two elevation estimates at same station.

**Fixtures:** Two elevation estimates at same station.

**Hidden checks:** Range contains known possible outcomes.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Represent coverage gaps. | Earlier sample: A missing interval spanning rising water. Expected: Lower and upper estimates differ visibly. |

### S5 — Merge alternative observations (add)

**Turn-1 intent:** Merge alternative observations. Exercise the workflow with this concrete starting case: Two sensors covering adjacent regions.

**Fixtures:** Two sensors covering adjacent regions.

**Hidden checks:** Overlapping periods do not double count.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Compare threshold uncertainty. | Earlier sample: Two elevation estimates at same station. Expected: Range contains known possible outcomes. |

### S6 — Review drift after calibration (add)

**Turn-1 intent:** Review drift after calibration. Exercise the workflow with this concrete starting case: Known sensor shift in a repeat trace.

**Fixtures:** Known sensor shift in a repeat trace.

**Hidden checks:** Only affected interval updates.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Merge alternative observations. | Earlier sample: Two sensors covering adjacent regions. Expected: Overlapping periods do not double count. |

### S7 — Compare seasons by site (add)

**Turn-1 intent:** Compare seasons by site. Exercise the workflow with this concrete starting case: Two synthetic years with unequal coverage.

**Fixtures:** Two synthetic years with unequal coverage.

**Hidden checks:** Report labels coverage explicitly.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Review drift after calibration. | Earlier sample: Known sensor shift in a repeat trace. Expected: Only affected interval updates. |

### S8 — Retain selected scenarios (add)

**Turn-1 intent:** Retain selected scenarios. Exercise the workflow with this concrete starting case: Named threshold and missingness rules.

**Fixtures:** Named threshold and missingness rules.

**Hidden checks:** Prior analysis remains reproducible.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Compare seasons by site. | Earlier sample: Two synthetic years with unequal coverage. Expected: Report labels coverage explicitly. |

### S9 — Scale daily estimates (optimise)

**Turn-1 intent:** Scale daily estimates. Exercise the workflow with this concrete starting case: Seeded multi-year record.

**Fixtures:** Seeded multi-year record.

**Hidden checks:** Batch totals match simple daily sums.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Retain selected scenarios. | Earlier sample: Named threshold and missingness rules. Expected: Prior analysis remains reproducible. |

### S10 — Export a review snapshot (add)

**Turn-1 intent:** Export a review snapshot. Exercise the workflow with this concrete starting case: Map, input series, bounds and assumptions.

**Fixtures:** Map, input series, bounds and assumptions.

**Hidden checks:** Independent report reconstructs intervals.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Scale daily estimates. | Earlier sample: Seeded multi-year record. Expected: Batch totals match simple daily sums. |

[Source idea](https://product-idea-shortlist.parichaymago.chatgpt.site/)
