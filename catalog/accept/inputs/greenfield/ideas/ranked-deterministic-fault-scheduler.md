# ranked-deterministic-fault-scheduler — Deterministic fault scheduler

## Persona

Reliability engineer who can test new behavior with saved examples and report what actually happened.

## Stack

- Language: Python
- Build: python3 -m compileall -q src
- Test: python3 -m unittest discover -s tests
- Marker: pyproject.toml
- Starter: a Python entry point and unittest smoke check. Prove the documented public calls using a deterministic local test harness.

## Product thinking

My role is reliability engineer. I need to inject an interrupted disk write, replay the same timing, and verify the application's state recovers on repeat runs.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Replay timed fixture actions** (add) | Replay timed fixture actions. Exercise the workflow with this concrete starting case: Five tasks on a virtual clock. | Recorded order matches the schedule. | Five tasks on a virtual clock. | From observed results | None new |
| 2 | **Inject a failed write** (add) | Inject a failed write. Exercise the workflow with this concrete starting case: One virtual append and retry. | Failure occurs exactly once. | One virtual append and retry. | See S2 | None new |
| 3 | **Model partial writes** (add) | Model partial writes. Exercise the workflow with this concrete starting case: Two safe split points in a record. | Recovered state reflects committed bytes. | Two safe split points in a record. | See S3 | None new |
| 4 | **Pause scheduled I/O** (add) | Pause scheduled I/O. Exercise the workflow with this concrete starting case: A delayed event beside an independent task. | Independent task can still complete. | A delayed event beside an independent task. | See S4 | None new |
| 5 | **Record a recovery trace** (add) | Record a recovery trace. Exercise the workflow with this concrete starting case: An interrupted write followed by reopen. | Same seed reproduces transitions. | An interrupted write followed by reopen. | See S5 | None new |
| 6 | **Vary event ordering** (add) | Vary event ordering. Exercise the workflow with this concrete starting case: Two simultaneously ready tasks. | Ties follow the selected policy. | Two simultaneously ready tasks. | See S6 | None new |
| 7 | **Reduce a failed schedule** (add) | Reduce a failed schedule. Exercise the workflow with this concrete starting case: Ten irrelevant events around a failure. | Surviving schedule still fails. | Ten irrelevant events around a failure. | See S7 | None new |
| 8 | **Verify repeatability** (add) | Verify repeatability. Exercise the workflow with this concrete starting case: Twenty identical seeds and parameters. | All traces have the same digest. | Twenty identical seeds and parameters. | See S8 | None new |
| 9 | **Version the fixture schema** (add) | Version the fixture schema. Exercise the workflow with this concrete starting case: Earlier format lacking a seed field. | Older fixtures produce a documented migration. | Earlier format lacking a seed field. | See S9 | None new |
| 10 | **Package a regression case** (add) | Package a regression case. Exercise the workflow with this concrete starting case: A minimal synthetic write failure. | Time, fault and expected state replay independently. | A minimal synthetic write failure. | See S10 | None new |

## Session plans

### S1 — Replay timed fixture actions (add)

**Turn-1 intent:** Replay timed fixture actions. Exercise the workflow with this concrete starting case: Five tasks on a virtual clock.

**Fixtures:** Five tasks on a virtual clock.

**Hidden checks:** Recorded order matches the schedule.

### S2 — Inject a failed write (add)

**Turn-1 intent:** Inject a failed write. Exercise the workflow with this concrete starting case: One virtual append and retry.

**Fixtures:** One virtual append and retry.

**Hidden checks:** Failure occurs exactly once.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Replay timed fixture actions. | Earlier sample: Five tasks on a virtual clock. Expected: Recorded order matches the schedule. |

### S3 — Model partial writes (add)

**Turn-1 intent:** Model partial writes. Exercise the workflow with this concrete starting case: Two safe split points in a record.

**Fixtures:** Two safe split points in a record.

**Hidden checks:** Recovered state reflects committed bytes.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Inject a failed write. | Earlier sample: One virtual append and retry. Expected: Failure occurs exactly once. |

### S4 — Pause scheduled I/O (add)

**Turn-1 intent:** Pause scheduled I/O. Exercise the workflow with this concrete starting case: A delayed event beside an independent task.

**Fixtures:** A delayed event beside an independent task.

**Hidden checks:** Independent task can still complete.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Model partial writes. | Earlier sample: Two safe split points in a record. Expected: Recovered state reflects committed bytes. |

### S5 — Record a recovery trace (add)

**Turn-1 intent:** Record a recovery trace. Exercise the workflow with this concrete starting case: An interrupted write followed by reopen.

**Fixtures:** An interrupted write followed by reopen.

**Hidden checks:** Same seed reproduces transitions.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Pause scheduled I/O. | Earlier sample: A delayed event beside an independent task. Expected: Independent task can still complete. |

### S6 — Vary event ordering (add)

**Turn-1 intent:** Vary event ordering. Exercise the workflow with this concrete starting case: Two simultaneously ready tasks.

**Fixtures:** Two simultaneously ready tasks.

**Hidden checks:** Ties follow the selected policy.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Record a recovery trace. | Earlier sample: An interrupted write followed by reopen. Expected: Same seed reproduces transitions. |

### S7 — Reduce a failed schedule (add)

**Turn-1 intent:** Reduce a failed schedule. Exercise the workflow with this concrete starting case: Ten irrelevant events around a failure.

**Fixtures:** Ten irrelevant events around a failure.

**Hidden checks:** Surviving schedule still fails.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Vary event ordering. | Earlier sample: Two simultaneously ready tasks. Expected: Ties follow the selected policy. |

### S8 — Verify repeatability (add)

**Turn-1 intent:** Verify repeatability. Exercise the workflow with this concrete starting case: Twenty identical seeds and parameters.

**Fixtures:** Twenty identical seeds and parameters.

**Hidden checks:** All traces have the same digest.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Reduce a failed schedule. | Earlier sample: Ten irrelevant events around a failure. Expected: Surviving schedule still fails. |

### S9 — Version the fixture schema (add)

**Turn-1 intent:** Version the fixture schema. Exercise the workflow with this concrete starting case: Earlier format lacking a seed field.

**Fixtures:** Earlier format lacking a seed field.

**Hidden checks:** Older fixtures produce a documented migration.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Verify repeatability. | Earlier sample: Twenty identical seeds and parameters. Expected: All traces have the same digest. |

### S10 — Package a regression case (add)

**Turn-1 intent:** Package a regression case. Exercise the workflow with this concrete starting case: A minimal synthetic write failure.

**Fixtures:** A minimal synthetic write failure.

**Hidden checks:** Time, fault and expected state replay independently.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Version the fixture schema. | Earlier sample: Earlier format lacking a seed field. Expected: Older fixtures produce a documented migration. |

[Source idea](https://product-idea-shortlist.parichaymago.chatgpt.site/)
