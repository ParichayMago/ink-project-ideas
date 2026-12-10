# ranked-print-viewing-conditions-lab — Print viewing conditions lab

## Persona

Color proof technician who can test new behavior with saved examples and report what actually happened.

## Stack

- Language: Python
- Build: python3 -m compileall -q src
- Test: python3 -m unittest discover -s tests
- Marker: pyproject.toml
- Starter: a Python entry point and unittest smoke check. Use seeded input files and deterministic view snapshots in headless sessions. Stage a locally available desktop toolkit before GUI work.

## Product thinking

My role is color proof technician. I need to load a print target and a proof, change the viewing assumptions, then see which regions shift enough to revise the artwork.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Import a synthetic reference target** (support) | Import a synthetic reference target. Exercise the workflow with this concrete starting case: Known swatches and neutral patch. | Patch ids match color samples. | Known swatches and neutral patch. | From observed results | None new |
| 2 | **Record viewing conditions** (add) | Record viewing conditions. Exercise the workflow with this concrete starting case: Two supplied light distributions. | Each setting belongs to one proof. | Two supplied light distributions. | See S2 | None new |
| 3 | **Compare displayed and printed sample** (add) | Compare displayed and printed sample. Exercise the workflow with this concrete starting case: Known neutral color target. | Differences use recorded model assumptions. | Known neutral color target. | See S3 | None new |
| 4 | **Fit a color conversion** (add) | Fit a color conversion. Exercise the workflow with this concrete starting case: Hand-authored calibration chart. | Predicted output matches reference tolerance. | Hand-authored calibration chart. | See S4 | None new |
| 5 | **Flag gamut limits** (add) | Flag gamut limits. Exercise the workflow with this concrete starting case: Two colors outside output gamut. | Only those swatches are highlighted. | Two colors outside output gamut. | See S5 | None new |
| 6 | **Review uneven illumination** (add) | Review uneven illumination. Exercise the workflow with this concrete starting case: One known light gradient. | Measured and adjusted values remain separate. | One known light gradient. | See S6 | None new |
| 7 | **Compare treatment recipes** (add) | Compare treatment recipes. Exercise the workflow with this concrete starting case: Two color correction choices. | Output identifies regions improved and worsened. | Two color correction choices. | See S7 | None new |
| 8 | **Save calibration revisions** (add) | Save calibration revisions. Exercise the workflow with this concrete starting case: Two dates with one instrument correction. | Old proof remains reproducible. | Two dates with one instrument correction. | See S8 | None new |
| 9 | **Batch additional proofs** (add) | Batch additional proofs. Exercise the workflow with this concrete starting case: Seeded chart set with one bad patch. | Failures are pinpointed by file and patch. | Seeded chart set with one bad patch. | See S9 | None new |
| 10 | **Export a print decision record** (add) | Export a print decision record. Exercise the workflow with this concrete starting case: Approved correction and calibration evidence. | Inputs and measurements can be reproduced. | Approved correction and calibration evidence. | See S10 | None new |

## Session plans

### S1 — Import a synthetic reference target (support)

**Turn-1 intent:** Import a synthetic reference target. Exercise the workflow with this concrete starting case: Known swatches and neutral patch.

**Fixtures:** Known swatches and neutral patch.

**Hidden checks:** Patch ids match color samples.

### S2 — Record viewing conditions (add)

**Turn-1 intent:** Record viewing conditions. Exercise the workflow with this concrete starting case: Two supplied light distributions.

**Fixtures:** Two supplied light distributions.

**Hidden checks:** Each setting belongs to one proof.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Import a synthetic reference target. | Earlier sample: Known swatches and neutral patch. Expected: Patch ids match color samples. |

### S3 — Compare displayed and printed sample (add)

**Turn-1 intent:** Compare displayed and printed sample. Exercise the workflow with this concrete starting case: Known neutral color target.

**Fixtures:** Known neutral color target.

**Hidden checks:** Differences use recorded model assumptions.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Record viewing conditions. | Earlier sample: Two supplied light distributions. Expected: Each setting belongs to one proof. |

### S4 — Fit a color conversion (add)

**Turn-1 intent:** Fit a color conversion. Exercise the workflow with this concrete starting case: Hand-authored calibration chart.

**Fixtures:** Hand-authored calibration chart.

**Hidden checks:** Predicted output matches reference tolerance.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Compare displayed and printed sample. | Earlier sample: Known neutral color target. Expected: Differences use recorded model assumptions. |

### S5 — Flag gamut limits (add)

**Turn-1 intent:** Flag gamut limits. Exercise the workflow with this concrete starting case: Two colors outside output gamut.

**Fixtures:** Two colors outside output gamut.

**Hidden checks:** Only those swatches are highlighted.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Fit a color conversion. | Earlier sample: Hand-authored calibration chart. Expected: Predicted output matches reference tolerance. |

### S6 — Review uneven illumination (add)

**Turn-1 intent:** Review uneven illumination. Exercise the workflow with this concrete starting case: One known light gradient.

**Fixtures:** One known light gradient.

**Hidden checks:** Measured and adjusted values remain separate.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Flag gamut limits. | Earlier sample: Two colors outside output gamut. Expected: Only those swatches are highlighted. |

### S7 — Compare treatment recipes (add)

**Turn-1 intent:** Compare treatment recipes. Exercise the workflow with this concrete starting case: Two color correction choices.

**Fixtures:** Two color correction choices.

**Hidden checks:** Output identifies regions improved and worsened.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Review uneven illumination. | Earlier sample: One known light gradient. Expected: Measured and adjusted values remain separate. |

### S8 — Save calibration revisions (add)

**Turn-1 intent:** Save calibration revisions. Exercise the workflow with this concrete starting case: Two dates with one instrument correction.

**Fixtures:** Two dates with one instrument correction.

**Hidden checks:** Old proof remains reproducible.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Compare treatment recipes. | Earlier sample: Two color correction choices. Expected: Output identifies regions improved and worsened. |

### S9 — Batch additional proofs (add)

**Turn-1 intent:** Batch additional proofs. Exercise the workflow with this concrete starting case: Seeded chart set with one bad patch.

**Fixtures:** Seeded chart set with one bad patch.

**Hidden checks:** Failures are pinpointed by file and patch.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Save calibration revisions. | Earlier sample: Two dates with one instrument correction. Expected: Old proof remains reproducible. |

### S10 — Export a print decision record (add)

**Turn-1 intent:** Export a print decision record. Exercise the workflow with this concrete starting case: Approved correction and calibration evidence.

**Fixtures:** Approved correction and calibration evidence.

**Hidden checks:** Inputs and measurements can be reproduced.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Batch additional proofs. | Earlier sample: Seeded chart set with one bad patch. Expected: Failures are pinpointed by file and patch. |

[Source idea](https://product-idea-shortlist.parichaymago.chatgpt.site/)
