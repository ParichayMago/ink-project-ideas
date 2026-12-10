# ranked-occultation-clock-reconciliation — Occultation clock reconciliation

## Persona

Observatory data technician who can test new behavior with saved examples and report what actually happened.

## Stack

- Language: Python
- Build: python3 -m compileall -q src
- Test: python3 -m unittest discover -s tests
- Marker: pyproject.toml
- Starter: a Python entry point and unittest smoke check. Use seeded input files and deterministic view snapshots in headless sessions. Stage a locally available desktop toolkit before GUI work.

## Product thinking

My role is observatory data technician. I need to open local observatory recordings, align their timing markers, and inspect which intervals can support a contact-time claim.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Load synthetic observation timings** (support) | Load synthetic observation timings. Exercise the workflow with this concrete starting case: Two recordings and known alignment pulses. | Origin and units remain visible. | Two recordings and known alignment pulses. | From observed results | None new |
| 2 | **Match common markers** (add) | Match common markers. Exercise the workflow with this concrete starting case: Three signal peaks with ids. | Correct peaks pair across recordings. | Three signal peaks with ids. | See S2 | None new |
| 3 | **Fit a clock offset** (add) | Fit a clock offset. Exercise the workflow with this concrete starting case: Known constant shift. | Recovered offset matches sample precision. | Known constant shift. | See S3 | None new |
| 4 | **Model clock drift** (add) | Model clock drift. Exercise the workflow with this concrete starting case: Gradual timing difference over recording. | Affine fit explains the expected slope. | Gradual timing difference over recording. | See S4 | None new |
| 5 | **Identify a doubtful marker** (add) | Identify a doubtful marker. Exercise the workflow with this concrete starting case: A shifted sync candidate. | Outlier remains separately reviewable. | A shifted sync candidate. | See S5 | None new |
| 6 | **Estimate contact instant** (add) | Estimate contact instant. Exercise the workflow with this concrete starting case: Toy dip event with known boundaries. | Observed event falls in reported interval. | Toy dip event with known boundaries. | See S6 | None new |
| 7 | **Combine multi-station clocks** (add) | Combine multi-station clocks. Exercise the workflow with this concrete starting case: Three clocks with differing uncertainty. | Weights and independent intervals are visible. | Three clocks with differing uncertainty. | See S7 | None new |
| 8 | **Compare calibration choices** (add) | Compare calibration choices. Exercise the workflow with this concrete starting case: Two legitimate synchronization models. | Model assumptions link to results. | Two legitimate synchronization models. | See S8 | None new |
| 9 | **Search an edited recording** (add) | Search an edited recording. Exercise the workflow with this concrete starting case: Missing sync interval after local trim. | Lost marker is distinguished from true time shift. | Missing sync interval after local trim. | See S9 | None new |
| 10 | **Export a timing study** (add) | Export a timing study. Exercise the workflow with this concrete starting case: Approved markers and unverified spans. | Independent fit yields matching uncertainty. | Approved markers and unverified spans. | See S10 | None new |

## Session plans

### S1 — Load synthetic observation timings (support)

**Turn-1 intent:** Load synthetic observation timings. Exercise the workflow with this concrete starting case: Two recordings and known alignment pulses.

**Fixtures:** Two recordings and known alignment pulses.

**Hidden checks:** Origin and units remain visible.

### S2 — Match common markers (add)

**Turn-1 intent:** Match common markers. Exercise the workflow with this concrete starting case: Three signal peaks with ids.

**Fixtures:** Three signal peaks with ids.

**Hidden checks:** Correct peaks pair across recordings.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Load synthetic observation timings. | Earlier sample: Two recordings and known alignment pulses. Expected: Origin and units remain visible. |

### S3 — Fit a clock offset (add)

**Turn-1 intent:** Fit a clock offset. Exercise the workflow with this concrete starting case: Known constant shift.

**Fixtures:** Known constant shift.

**Hidden checks:** Recovered offset matches sample precision.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Match common markers. | Earlier sample: Three signal peaks with ids. Expected: Correct peaks pair across recordings. |

### S4 — Model clock drift (add)

**Turn-1 intent:** Model clock drift. Exercise the workflow with this concrete starting case: Gradual timing difference over recording.

**Fixtures:** Gradual timing difference over recording.

**Hidden checks:** Affine fit explains the expected slope.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Fit a clock offset. | Earlier sample: Known constant shift. Expected: Recovered offset matches sample precision. |

### S5 — Identify a doubtful marker (add)

**Turn-1 intent:** Identify a doubtful marker. Exercise the workflow with this concrete starting case: A shifted sync candidate.

**Fixtures:** A shifted sync candidate.

**Hidden checks:** Outlier remains separately reviewable.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Model clock drift. | Earlier sample: Gradual timing difference over recording. Expected: Affine fit explains the expected slope. |

### S6 — Estimate contact instant (add)

**Turn-1 intent:** Estimate contact instant. Exercise the workflow with this concrete starting case: Toy dip event with known boundaries.

**Fixtures:** Toy dip event with known boundaries.

**Hidden checks:** Observed event falls in reported interval.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Identify a doubtful marker. | Earlier sample: A shifted sync candidate. Expected: Outlier remains separately reviewable. |

### S7 — Combine multi-station clocks (add)

**Turn-1 intent:** Combine multi-station clocks. Exercise the workflow with this concrete starting case: Three clocks with differing uncertainty.

**Fixtures:** Three clocks with differing uncertainty.

**Hidden checks:** Weights and independent intervals are visible.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Estimate contact instant. | Earlier sample: Toy dip event with known boundaries. Expected: Observed event falls in reported interval. |

### S8 — Compare calibration choices (add)

**Turn-1 intent:** Compare calibration choices. Exercise the workflow with this concrete starting case: Two legitimate synchronization models.

**Fixtures:** Two legitimate synchronization models.

**Hidden checks:** Model assumptions link to results.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Combine multi-station clocks. | Earlier sample: Three clocks with differing uncertainty. Expected: Weights and independent intervals are visible. |

### S9 — Search an edited recording (add)

**Turn-1 intent:** Search an edited recording. Exercise the workflow with this concrete starting case: Missing sync interval after local trim.

**Fixtures:** Missing sync interval after local trim.

**Hidden checks:** Lost marker is distinguished from true time shift.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Compare calibration choices. | Earlier sample: Two legitimate synchronization models. Expected: Model assumptions link to results. |

### S10 — Export a timing study (add)

**Turn-1 intent:** Export a timing study. Exercise the workflow with this concrete starting case: Approved markers and unverified spans.

**Fixtures:** Approved markers and unverified spans.

**Hidden checks:** Independent fit yields matching uncertainty.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Search an edited recording. | Earlier sample: Missing sync interval after local trim. Expected: Lost marker is distinguished from true time shift. |

[Source idea](https://product-idea-shortlist.parichaymago.chatgpt.site/)
