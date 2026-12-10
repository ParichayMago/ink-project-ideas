# ranked-simulation-instruction-playback — Simulation instruction playback

## Persona

Learning experience researcher who can test new behavior with saved examples and report what actually happened.

## Stack

- Language: Python
- Build: python3 -m compileall -q src
- Test: python3 -m unittest discover -s tests
- Marker: pyproject.toml
- Starter: a Python entry point and unittest smoke check. Serve only on loopback when needed. Test with local HTTP fixtures and deterministic document snapshots.

## Product thinking

My role is learning experience researcher. I need to run a teaching simulation, review where learners needed help, and audit which instruction revision changes the outcomes.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Load an original learning simulation** (support) | Load an original learning simulation. Exercise the workflow with this concrete starting case: Four fixed exercise checkpoints. | Order and states are correct. | Four fixed exercise checkpoints. | From observed results | None new |
| 2 | **Capture learner assistance events** (add) | Capture learner assistance events. Exercise the workflow with this concrete starting case: Synthetic anonymous test transcripts. | Requests align to correct checkpoints. | Synthetic anonymous test transcripts. | See S2 | None new |
| 3 | **Record an instruction revision** (add) | Record an instruction revision. Exercise the workflow with this concrete starting case: One rewritten explanation. | Version remains tied to practice run. | One rewritten explanation. | See S3 | None new |
| 4 | **Compare two replay traces** (add) | Compare two replay traces. Exercise the workflow with this concrete starting case: One help event moves earlier. | Difference identifies exact step. | One help event moves earlier. | See S4 | None new |
| 5 | **Distinguish skips and missing data** (add) | Distinguish skips and missing data. Exercise the workflow with this concrete starting case: One skipped step and one missing record. | Both are labeled independently. | One skipped step and one missing record. | See S5 | None new |
| 6 | **Measure repeat requests** (add) | Measure repeat requests. Exercise the workflow with this concrete starting case: Two prompts about same prerequisite. | Counts follow explicit grouping rules. | Two prompts about same prerequisite. | See S6 | None new |
| 7 | **Filter by task variant** (add) | Filter by task variant. Exercise the workflow with this concrete starting case: Two exercises with distinct starting states. | Review uses compatible traces only. | Two exercises with distinct starting states. | See S7 | None new |
| 8 | **Replay after modifying instruction order** (add) | Replay after modifying instruction order. Exercise the workflow with this concrete starting case: New explanation moved before task. | Later results cite correct revision. | New explanation moved before task. | See S8 | None new |
| 9 | **Validate aggregate summaries** (reliability) | Validate aggregate summaries. Exercise the workflow with this concrete starting case: Known learner cohort fixture. | Counts reconcile to visible evidence. | Known learner cohort fixture. | See S9 | None new |
| 10 | **Export a teaching review** (add) | Export a teaching review. Exercise the workflow with this concrete starting case: Instructions, replay markers, and gaps. | Reader reconstructs comparison. | Instructions, replay markers, and gaps. | See S10 | None new |

## Session plans

### S1 — Load an original learning simulation (support)

**Turn-1 intent:** Load an original learning simulation. Exercise the workflow with this concrete starting case: Four fixed exercise checkpoints.

**Fixtures:** Four fixed exercise checkpoints.

**Hidden checks:** Order and states are correct.

### S2 — Capture learner assistance events (add)

**Turn-1 intent:** Capture learner assistance events. Exercise the workflow with this concrete starting case: Synthetic anonymous test transcripts.

**Fixtures:** Synthetic anonymous test transcripts.

**Hidden checks:** Requests align to correct checkpoints.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Load an original learning simulation. | Earlier sample: Four fixed exercise checkpoints. Expected: Order and states are correct. |

### S3 — Record an instruction revision (add)

**Turn-1 intent:** Record an instruction revision. Exercise the workflow with this concrete starting case: One rewritten explanation.

**Fixtures:** One rewritten explanation.

**Hidden checks:** Version remains tied to practice run.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Capture learner assistance events. | Earlier sample: Synthetic anonymous test transcripts. Expected: Requests align to correct checkpoints. |

### S4 — Compare two replay traces (add)

**Turn-1 intent:** Compare two replay traces. Exercise the workflow with this concrete starting case: One help event moves earlier.

**Fixtures:** One help event moves earlier.

**Hidden checks:** Difference identifies exact step.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Record an instruction revision. | Earlier sample: One rewritten explanation. Expected: Version remains tied to practice run. |

### S5 — Distinguish skips and missing data (add)

**Turn-1 intent:** Distinguish skips and missing data. Exercise the workflow with this concrete starting case: One skipped step and one missing record.

**Fixtures:** One skipped step and one missing record.

**Hidden checks:** Both are labeled independently.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Compare two replay traces. | Earlier sample: One help event moves earlier. Expected: Difference identifies exact step. |

### S6 — Measure repeat requests (add)

**Turn-1 intent:** Measure repeat requests. Exercise the workflow with this concrete starting case: Two prompts about same prerequisite.

**Fixtures:** Two prompts about same prerequisite.

**Hidden checks:** Counts follow explicit grouping rules.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Distinguish skips and missing data. | Earlier sample: One skipped step and one missing record. Expected: Both are labeled independently. |

### S7 — Filter by task variant (add)

**Turn-1 intent:** Filter by task variant. Exercise the workflow with this concrete starting case: Two exercises with distinct starting states.

**Fixtures:** Two exercises with distinct starting states.

**Hidden checks:** Review uses compatible traces only.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Measure repeat requests. | Earlier sample: Two prompts about same prerequisite. Expected: Counts follow explicit grouping rules. |

### S8 — Replay after modifying instruction order (add)

**Turn-1 intent:** Replay after modifying instruction order. Exercise the workflow with this concrete starting case: New explanation moved before task.

**Fixtures:** New explanation moved before task.

**Hidden checks:** Later results cite correct revision.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Filter by task variant. | Earlier sample: Two exercises with distinct starting states. Expected: Review uses compatible traces only. |

### S9 — Validate aggregate summaries (reliability)

**Turn-1 intent:** Validate aggregate summaries. Exercise the workflow with this concrete starting case: Known learner cohort fixture.

**Fixtures:** Known learner cohort fixture.

**Hidden checks:** Counts reconcile to visible evidence.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Replay after modifying instruction order. | Earlier sample: New explanation moved before task. Expected: Later results cite correct revision. |

### S10 — Export a teaching review (add)

**Turn-1 intent:** Export a teaching review. Exercise the workflow with this concrete starting case: Instructions, replay markers, and gaps.

**Fixtures:** Instructions, replay markers, and gaps.

**Hidden checks:** Reader reconstructs comparison.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Validate aggregate summaries. | Earlier sample: Known learner cohort fixture. Expected: Counts reconcile to visible evidence. |

[Source idea](https://product-idea-shortlist.parichaymago.chatgpt.site/)
