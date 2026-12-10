# ranked-pilot-stopping-rule-simulator — Pilot stopping-rule simulator

## Persona

Experiment design analyst who can test new behavior with saved examples and report what actually happened.

## Stack

- Language: Python
- Build: python3 -m compileall -q src
- Test: python3 -m unittest discover -s tests
- Marker: pyproject.toml
- Starter: a Python entry point and unittest smoke check. Serve only on loopback when needed. Test with local HTTP fixtures and deterministic document snapshots.

## Product thinking

My role is experiment design analyst. I need to pick a study design, vary stopping rules and simulated attrition, and compare false positives from repeat runs.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Set a pilot scenario** (add) | Set a pilot scenario. Exercise the workflow with this concrete starting case: Seeded trial model with known control response. | Fixed seed yields identical samples. | Seeded trial model with known control response. | From observed results | None new |
| 2 | **Run a fixed-length trial** (add) | Run a fixed-length trial. Exercise the workflow with this concrete starting case: Known count and effect settings. | Final decision matches independent policy. | Known count and effect settings. | See S2 | None new |
| 3 | **Add interim looks** (add) | Add interim looks. Exercise the workflow with this concrete starting case: Stopping times at three checkpoints. | Decisions occur only at allowed times. | Stopping times at three checkpoints. | See S3 | None new |
| 4 | **Compare outcome rates** (add) | Compare outcome rates. Exercise the workflow with this concrete starting case: Null vs small true difference. | Reported counts match simulated decisions. | Null vs small true difference. | See S4 | None new |
| 5 | **Handle incomplete trials** (support) | Handle incomplete trials. Exercise the workflow with this concrete starting case: One simulated dropout before a look. | Missing cases have explicit eligibility. | One simulated dropout before a look. | See S5 | None new |
| 6 | **Plot delay versus decisions** (add) | Plot delay versus decisions. Exercise the workflow with this concrete starting case: Two reporting cadences. | Per-look participant counts reconcile. | Two reporting cadences. | See S6 | None new |
| 7 | **Separate analysis thresholds** (add) | Separate analysis thresholds. Exercise the workflow with this concrete starting case: Two rules with same trial samples. | Outcome difference only reflects thresholds. | Two rules with same trial samples. | See S7 | None new |
| 8 | **Review assumptions** (add) | Review assumptions. Exercise the workflow with this concrete starting case: One confounder-free and one shifted observation model. | Fixed data identities stay visible. | One confounder-free and one shifted observation model. | See S8 | None new |
| 9 | **Run a seeded batch** (add) | Run a seeded batch. Exercise the workflow with this concrete starting case: Repeat scenarios under changed sample sizes. | All replicate counts are accounted. | Repeat scenarios under changed sample sizes. | See S9 | None new |
| 10 | **Export a study comparison** (add) | Export a study comparison. Exercise the workflow with this concrete starting case: Rule settings and derived rates. | Independent run reproduces summary. | Rule settings and derived rates. | See S10 | None new |

## Session plans

### S1 — Set a pilot scenario (add)

**Turn-1 intent:** Set a pilot scenario. Exercise the workflow with this concrete starting case: Seeded trial model with known control response.

**Fixtures:** Seeded trial model with known control response.

**Hidden checks:** Fixed seed yields identical samples.

### S2 — Run a fixed-length trial (add)

**Turn-1 intent:** Run a fixed-length trial. Exercise the workflow with this concrete starting case: Known count and effect settings.

**Fixtures:** Known count and effect settings.

**Hidden checks:** Final decision matches independent policy.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Set a pilot scenario. | Earlier sample: Seeded trial model with known control response. Expected: Fixed seed yields identical samples. |

### S3 — Add interim looks (add)

**Turn-1 intent:** Add interim looks. Exercise the workflow with this concrete starting case: Stopping times at three checkpoints.

**Fixtures:** Stopping times at three checkpoints.

**Hidden checks:** Decisions occur only at allowed times.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Run a fixed-length trial. | Earlier sample: Known count and effect settings. Expected: Final decision matches independent policy. |

### S4 — Compare outcome rates (add)

**Turn-1 intent:** Compare outcome rates. Exercise the workflow with this concrete starting case: Null vs small true difference.

**Fixtures:** Null vs small true difference.

**Hidden checks:** Reported counts match simulated decisions.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Add interim looks. | Earlier sample: Stopping times at three checkpoints. Expected: Decisions occur only at allowed times. |

### S5 — Handle incomplete trials (support)

**Turn-1 intent:** Handle incomplete trials. Exercise the workflow with this concrete starting case: One simulated dropout before a look.

**Fixtures:** One simulated dropout before a look.

**Hidden checks:** Missing cases have explicit eligibility.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Compare outcome rates. | Earlier sample: Null vs small true difference. Expected: Reported counts match simulated decisions. |

### S6 — Plot delay versus decisions (add)

**Turn-1 intent:** Plot delay versus decisions. Exercise the workflow with this concrete starting case: Two reporting cadences.

**Fixtures:** Two reporting cadences.

**Hidden checks:** Per-look participant counts reconcile.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Handle incomplete trials. | Earlier sample: One simulated dropout before a look. Expected: Missing cases have explicit eligibility. |

### S7 — Separate analysis thresholds (add)

**Turn-1 intent:** Separate analysis thresholds. Exercise the workflow with this concrete starting case: Two rules with same trial samples.

**Fixtures:** Two rules with same trial samples.

**Hidden checks:** Outcome difference only reflects thresholds.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Plot delay versus decisions. | Earlier sample: Two reporting cadences. Expected: Per-look participant counts reconcile. |

### S8 — Review assumptions (add)

**Turn-1 intent:** Review assumptions. Exercise the workflow with this concrete starting case: One confounder-free and one shifted observation model.

**Fixtures:** One confounder-free and one shifted observation model.

**Hidden checks:** Fixed data identities stay visible.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Separate analysis thresholds. | Earlier sample: Two rules with same trial samples. Expected: Outcome difference only reflects thresholds. |

### S9 — Run a seeded batch (add)

**Turn-1 intent:** Run a seeded batch. Exercise the workflow with this concrete starting case: Repeat scenarios under changed sample sizes.

**Fixtures:** Repeat scenarios under changed sample sizes.

**Hidden checks:** All replicate counts are accounted.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Review assumptions. | Earlier sample: One confounder-free and one shifted observation model. Expected: Fixed data identities stay visible. |

### S10 — Export a study comparison (add)

**Turn-1 intent:** Export a study comparison. Exercise the workflow with this concrete starting case: Rule settings and derived rates.

**Fixtures:** Rule settings and derived rates.

**Hidden checks:** Independent run reproduces summary.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Run a seeded batch. | Earlier sample: Repeat scenarios under changed sample sizes. Expected: All replicate counts are accounted. |

[Source idea](https://product-idea-shortlist.parichaymago.chatgpt.site/)
