# ranked-community-monitoring-coverage — Community monitoring coverage

## Persona

Citizen monitoring coordinator who can test new behavior with saved examples and report what actually happened.

## Stack

- Language: Python
- Build: python3 -m compileall -q src
- Test: python3 -m unittest discover -s tests
- Marker: pyproject.toml
- Starter: a Python entry point and unittest smoke check. Serve only on loopback when needed. Test with local HTTP fixtures and deterministic document snapshots.

## Product thinking

My role is citizen monitoring coordinator. I need to coordinate community monitors, check how gaps affect overall conclusions, and review the audit trail for the released dataset.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Load approved observation windows** (support) | Load approved observation windows. Exercise the workflow with this concrete starting case: Three zones with different times. | Planned coverage map matches source. | Three zones with different times. | From observed results | None new |
| 2 | **Attach actual observations** (add) | Attach actual observations. Exercise the workflow with this concrete starting case: Two valid and one off-window report. | Only eligible observations count. | Two valid and one off-window report. | See S2 | None new |
| 3 | **Compare volunteers' coverage gaps** (add) | Compare volunteers' coverage gaps. Exercise the workflow with this concrete starting case: Two overlapping observations and one missing area. | Overlap is counted once. | Two overlapping observations and one missing area. | See S3 | None new |
| 4 | **Separate consent states** (add) | Separate consent states. Exercise the workflow with this concrete starting case: Synthetic authorized and withheld notes. | Released view uses authorized records. | Synthetic authorized and withheld notes. | See S4 | None new |
| 5 | **Add calibration metadata** (add) | Add calibration metadata. Exercise the workflow with this concrete starting case: One observation lacks a valid instrument check. | Eligibility status explains exclusion. | One observation lacks a valid instrument check. | See S5 | None new |
| 6 | **Review geography mismatches** (add) | Review geography mismatches. Exercise the workflow with this concrete starting case: A point outside its assigned area. | Observation remains visible for correction. | A point outside its assigned area. | See S6 | None new |
| 7 | **Compare alternate area schedules** (add) | Compare alternate area schedules. Exercise the workflow with this concrete starting case: Two planning versions and weather disruptions. | Coverage changes link to affected region. | Two planning versions and weather disruptions. | See S7 | None new |
| 8 | **Resolve repeated submissions** (add) | Resolve repeated submissions. Exercise the workflow with this concrete starting case: Two versions of one visit. | Approved record appears once. | Two versions of one visit. | See S8 | None new |
| 9 | **Aggregate a month** (add) | Aggregate a month. Exercise the workflow with this concrete starting case: Fixed seeded check-ins. | Totals match direct enumeration. | Fixed seeded check-ins. | See S9 | None new |
| 10 | **Export review evidence** (add) | Export review evidence. Exercise the workflow with this concrete starting case: Published subset and gap report. | Area counts and time windows reconcile. | Published subset and gap report. | See S10 | None new |

## Session plans

### S1 — Load approved observation windows (support)

**Turn-1 intent:** Load approved observation windows. Exercise the workflow with this concrete starting case: Three zones with different times.

**Fixtures:** Three zones with different times.

**Hidden checks:** Planned coverage map matches source.

### S2 — Attach actual observations (add)

**Turn-1 intent:** Attach actual observations. Exercise the workflow with this concrete starting case: Two valid and one off-window report.

**Fixtures:** Two valid and one off-window report.

**Hidden checks:** Only eligible observations count.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Load approved observation windows. | Earlier sample: Three zones with different times. Expected: Planned coverage map matches source. |

### S3 — Compare volunteers' coverage gaps (add)

**Turn-1 intent:** Compare volunteers' coverage gaps. Exercise the workflow with this concrete starting case: Two overlapping observations and one missing area.

**Fixtures:** Two overlapping observations and one missing area.

**Hidden checks:** Overlap is counted once.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Attach actual observations. | Earlier sample: Two valid and one off-window report. Expected: Only eligible observations count. |

### S4 — Separate consent states (add)

**Turn-1 intent:** Separate consent states. Exercise the workflow with this concrete starting case: Synthetic authorized and withheld notes.

**Fixtures:** Synthetic authorized and withheld notes.

**Hidden checks:** Released view uses authorized records.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Compare volunteers' coverage gaps. | Earlier sample: Two overlapping observations and one missing area. Expected: Overlap is counted once. |

### S5 — Add calibration metadata (add)

**Turn-1 intent:** Add calibration metadata. Exercise the workflow with this concrete starting case: One observation lacks a valid instrument check.

**Fixtures:** One observation lacks a valid instrument check.

**Hidden checks:** Eligibility status explains exclusion.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Separate consent states. | Earlier sample: Synthetic authorized and withheld notes. Expected: Released view uses authorized records. |

### S6 — Review geography mismatches (add)

**Turn-1 intent:** Review geography mismatches. Exercise the workflow with this concrete starting case: A point outside its assigned area.

**Fixtures:** A point outside its assigned area.

**Hidden checks:** Observation remains visible for correction.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Add calibration metadata. | Earlier sample: One observation lacks a valid instrument check. Expected: Eligibility status explains exclusion. |

### S7 — Compare alternate area schedules (add)

**Turn-1 intent:** Compare alternate area schedules. Exercise the workflow with this concrete starting case: Two planning versions and weather disruptions.

**Fixtures:** Two planning versions and weather disruptions.

**Hidden checks:** Coverage changes link to affected region.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Review geography mismatches. | Earlier sample: A point outside its assigned area. Expected: Observation remains visible for correction. |

### S8 — Resolve repeated submissions (add)

**Turn-1 intent:** Resolve repeated submissions. Exercise the workflow with this concrete starting case: Two versions of one visit.

**Fixtures:** Two versions of one visit.

**Hidden checks:** Approved record appears once.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Compare alternate area schedules. | Earlier sample: Two planning versions and weather disruptions. Expected: Coverage changes link to affected region. |

### S9 — Aggregate a month (add)

**Turn-1 intent:** Aggregate a month. Exercise the workflow with this concrete starting case: Fixed seeded check-ins.

**Fixtures:** Fixed seeded check-ins.

**Hidden checks:** Totals match direct enumeration.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Resolve repeated submissions. | Earlier sample: Two versions of one visit. Expected: Approved record appears once. |

### S10 — Export review evidence (add)

**Turn-1 intent:** Export review evidence. Exercise the workflow with this concrete starting case: Published subset and gap report.

**Fixtures:** Published subset and gap report.

**Hidden checks:** Area counts and time windows reconcile.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Aggregate a month. | Earlier sample: Fixed seeded check-ins. Expected: Totals match direct enumeration. |

[Source idea](https://product-idea-shortlist.parichaymago.chatgpt.site/)
