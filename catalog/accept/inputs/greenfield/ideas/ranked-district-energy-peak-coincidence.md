# ranked-district-energy-peak-coincidence — District energy peak coincidence

## Persona

Building energy analyst who can test new behavior with saved examples and report what actually happened.

## Stack

- Language: Python
- Build: python3 -m compileall -q src
- Test: python3 -m unittest discover -s tests
- Marker: pyproject.toml
- Starter: a Python entry point and unittest smoke check. Use seeded input files and deterministic view snapshots in headless sessions. Stage a locally available desktop toolkit before GUI work.

## Product thinking

My role is building energy analyst. I need to compare energy peaks across several buildings, shift one load scenario, and measure the true effect on shared demand.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Import hourly building loads** (support) | Import hourly building loads. Exercise the workflow with this concrete starting case: Three buildings and one missing interval. | Units and meter identity are preserved. | Three buildings and one missing interval. | From observed results | None new |
| 2 | **Calculate separate peaks** (add) | Calculate separate peaks. Exercise the workflow with this concrete starting case: Two buildings peak at different hours. | Peak times match input. | Two buildings peak at different hours. | See S2 | None new |
| 3 | **Calculate district coincidence** (add) | Calculate district coincidence. Exercise the workflow with this concrete starting case: Known combined block with smaller maximum. | Aggregate peak matches exact sum. | Known combined block with smaller maximum. | See S3 | None new |
| 4 | **Compare shifted demand** (add) | Compare shifted demand. Exercise the workflow with this concrete starting case: A load moved to an off-peak interval. | Total energy is conserved. | A load moved to an off-peak interval. | See S4 | None new |
| 5 | **Account for uncertainty** (add) | Account for uncertainty. Exercise the workflow with this concrete starting case: Imperfect coverage in one building. | Uncertain interval cannot be treated as zero. | Imperfect coverage in one building. | See S5 | None new |
| 6 | **Evaluate distinct time zones** (add) | Evaluate distinct time zones. Exercise the workflow with this concrete starting case: Two local profile clocks. | Combined records use equivalent instants. | Two local profile clocks. | See S6 | None new |
| 7 | **Track source meter changes** (add) | Track source meter changes. Exercise the workflow with this concrete starting case: One sensor replaced mid-series. | Peak is linked to correct source. | One sensor replaced mid-series. | See S7 | None new |
| 8 | **Test simultaneous scenarios** (add) | Test simultaneous scenarios. Exercise the workflow with this concrete starting case: A newly added building and revised schedule. | Each alternative remains independent. | A newly added building and revised schedule. | See S8 | None new |
| 9 | **Generate a reproducible report** (add) | Generate a reproducible report. Exercise the workflow with this concrete starting case: Two modeled and one measured profile. | Reports show denominators and source choices. | Two modeled and one measured profile. | See S9 | None new |
| 10 | **Scale full permit set** (optimise) | Scale full permit set. Exercise the workflow with this concrete starting case: Seeded year of hour samples. | Incremental output equals full lookback. | Seeded year of hour samples. | See S10 | None new |

## Session plans

### S1 — Import hourly building loads (support)

**Turn-1 intent:** Import hourly building loads. Exercise the workflow with this concrete starting case: Three buildings and one missing interval.

**Fixtures:** Three buildings and one missing interval.

**Hidden checks:** Units and meter identity are preserved.

### S2 — Calculate separate peaks (add)

**Turn-1 intent:** Calculate separate peaks. Exercise the workflow with this concrete starting case: Two buildings peak at different hours.

**Fixtures:** Two buildings peak at different hours.

**Hidden checks:** Peak times match input.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Import hourly building loads. | Earlier sample: Three buildings and one missing interval. Expected: Units and meter identity are preserved. |

### S3 — Calculate district coincidence (add)

**Turn-1 intent:** Calculate district coincidence. Exercise the workflow with this concrete starting case: Known combined block with smaller maximum.

**Fixtures:** Known combined block with smaller maximum.

**Hidden checks:** Aggregate peak matches exact sum.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Calculate separate peaks. | Earlier sample: Two buildings peak at different hours. Expected: Peak times match input. |

### S4 — Compare shifted demand (add)

**Turn-1 intent:** Compare shifted demand. Exercise the workflow with this concrete starting case: A load moved to an off-peak interval.

**Fixtures:** A load moved to an off-peak interval.

**Hidden checks:** Total energy is conserved.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Calculate district coincidence. | Earlier sample: Known combined block with smaller maximum. Expected: Aggregate peak matches exact sum. |

### S5 — Account for uncertainty (add)

**Turn-1 intent:** Account for uncertainty. Exercise the workflow with this concrete starting case: Imperfect coverage in one building.

**Fixtures:** Imperfect coverage in one building.

**Hidden checks:** Uncertain interval cannot be treated as zero.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Compare shifted demand. | Earlier sample: A load moved to an off-peak interval. Expected: Total energy is conserved. |

### S6 — Evaluate distinct time zones (add)

**Turn-1 intent:** Evaluate distinct time zones. Exercise the workflow with this concrete starting case: Two local profile clocks.

**Fixtures:** Two local profile clocks.

**Hidden checks:** Combined records use equivalent instants.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Account for uncertainty. | Earlier sample: Imperfect coverage in one building. Expected: Uncertain interval cannot be treated as zero. |

### S7 — Track source meter changes (add)

**Turn-1 intent:** Track source meter changes. Exercise the workflow with this concrete starting case: One sensor replaced mid-series.

**Fixtures:** One sensor replaced mid-series.

**Hidden checks:** Peak is linked to correct source.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Evaluate distinct time zones. | Earlier sample: Two local profile clocks. Expected: Combined records use equivalent instants. |

### S8 — Test simultaneous scenarios (add)

**Turn-1 intent:** Test simultaneous scenarios. Exercise the workflow with this concrete starting case: A newly added building and revised schedule.

**Fixtures:** A newly added building and revised schedule.

**Hidden checks:** Each alternative remains independent.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Track source meter changes. | Earlier sample: One sensor replaced mid-series. Expected: Peak is linked to correct source. |

### S9 — Generate a reproducible report (add)

**Turn-1 intent:** Generate a reproducible report. Exercise the workflow with this concrete starting case: Two modeled and one measured profile.

**Fixtures:** Two modeled and one measured profile.

**Hidden checks:** Reports show denominators and source choices.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Test simultaneous scenarios. | Earlier sample: A newly added building and revised schedule. Expected: Each alternative remains independent. |

### S10 — Scale full permit set (optimise)

**Turn-1 intent:** Scale full permit set. Exercise the workflow with this concrete starting case: Seeded year of hour samples.

**Fixtures:** Seeded year of hour samples.

**Hidden checks:** Incremental output equals full lookback.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Generate a reproducible report. | Earlier sample: Two modeled and one measured profile. Expected: Reports show denominators and source choices. |

[Source idea](https://product-idea-shortlist.parichaymago.chatgpt.site/)
