# ranked-batch-test-sharding-planner — Batch-test sharding planner

## Persona

Test infrastructure engineer who can test new behavior with saved examples and report what actually happened.

## Stack

- Language: Python
- Build: python3 -m compileall -q src
- Test: python3 -m unittest discover -s tests
- Marker: pyproject.toml
- Starter: a Python entry point and unittest smoke check. Serve only on loopback when needed. Test with local HTTP fixtures and deterministic document snapshots.

## Product thinking

My role is test infrastructure engineer. I need to queue a batch of slow tests, move memory-heavy suites to separate shards, and compare completion against the prior run.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Read test timing history** (support) | Read test timing history. Exercise the workflow with this concrete starting case: Six tests with measured durations. | Totals match source data. | Six tests with measured durations. | From observed results | None new |
| 2 | **Plan equal-duration shards** (add) | Plan equal-duration shards. Exercise the workflow with this concrete starting case: Three workers and one long test. | Each test goes to one shard. | Three workers and one long test. | See S2 | None new |
| 3 | **Respect memory limits** (add) | Respect memory limits. Exercise the workflow with this concrete starting case: Two large tests and one small worker. | Large tests avoid the small worker. | Two large tests and one small worker. | See S3 | None new |
| 4 | **Group fixture users** (add) | Group fixture users. Exercise the workflow with this concrete starting case: Two suites sharing setup. | Shared setup is charged once per worker. | Two suites sharing setup. | See S4 | None new |
| 5 | **Pin incompatible suites** (add) | Pin incompatible suites. Exercise the workflow with this concrete starting case: Two tests needing an exclusive resource. | They do not overlap. | Two tests needing an exclusive resource. | See S5 | None new |
| 6 | **Handle unknown durations** (support) | Handle unknown durations. Exercise the workflow with this concrete starting case: New test beside measured suites. | Estimated duration is marked. | New test beside measured suites. | See S6 | None new |
| 7 | **Compare failed worker scenarios** (add) | Compare failed worker scenarios. Exercise the workflow with this concrete starting case: One worker withdrawn during a run. | Rerun schedule preserves completed tests. | One worker withdrawn during a run. | See S7 | None new |
| 8 | **Reuse historical estimates** (add) | Reuse historical estimates. Exercise the workflow with this concrete starting case: One unusually slow build. | Reported estimate explains outlier handling. | One unusually slow build. | See S8 | None new |
| 9 | **Replan incrementally** (add) | Replan incrementally. Exercise the workflow with this concrete starting case: Added test with duration change. | Updated assignments satisfy all hard limits. | Added test with duration change. | See S9 | None new |
| 10 | **Export a replayable plan** (add) | Export a replayable plan. Exercise the workflow with this concrete starting case: Pinned seeds and worker attributes. | A second run returns the same assignments. | Pinned seeds and worker attributes. | See S10 | None new |

## Session plans

### S1 — Read test timing history (support)

**Turn-1 intent:** Read test timing history. Exercise the workflow with this concrete starting case: Six tests with measured durations.

**Fixtures:** Six tests with measured durations.

**Hidden checks:** Totals match source data.

### S2 — Plan equal-duration shards (add)

**Turn-1 intent:** Plan equal-duration shards. Exercise the workflow with this concrete starting case: Three workers and one long test.

**Fixtures:** Three workers and one long test.

**Hidden checks:** Each test goes to one shard.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Read test timing history. | Earlier sample: Six tests with measured durations. Expected: Totals match source data. |

### S3 — Respect memory limits (add)

**Turn-1 intent:** Respect memory limits. Exercise the workflow with this concrete starting case: Two large tests and one small worker.

**Fixtures:** Two large tests and one small worker.

**Hidden checks:** Large tests avoid the small worker.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Plan equal-duration shards. | Earlier sample: Three workers and one long test. Expected: Each test goes to one shard. |

### S4 — Group fixture users (add)

**Turn-1 intent:** Group fixture users. Exercise the workflow with this concrete starting case: Two suites sharing setup.

**Fixtures:** Two suites sharing setup.

**Hidden checks:** Shared setup is charged once per worker.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Respect memory limits. | Earlier sample: Two large tests and one small worker. Expected: Large tests avoid the small worker. |

### S5 — Pin incompatible suites (add)

**Turn-1 intent:** Pin incompatible suites. Exercise the workflow with this concrete starting case: Two tests needing an exclusive resource.

**Fixtures:** Two tests needing an exclusive resource.

**Hidden checks:** They do not overlap.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Group fixture users. | Earlier sample: Two suites sharing setup. Expected: Shared setup is charged once per worker. |

### S6 — Handle unknown durations (support)

**Turn-1 intent:** Handle unknown durations. Exercise the workflow with this concrete starting case: New test beside measured suites.

**Fixtures:** New test beside measured suites.

**Hidden checks:** Estimated duration is marked.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Pin incompatible suites. | Earlier sample: Two tests needing an exclusive resource. Expected: They do not overlap. |

### S7 — Compare failed worker scenarios (add)

**Turn-1 intent:** Compare failed worker scenarios. Exercise the workflow with this concrete starting case: One worker withdrawn during a run.

**Fixtures:** One worker withdrawn during a run.

**Hidden checks:** Rerun schedule preserves completed tests.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Handle unknown durations. | Earlier sample: New test beside measured suites. Expected: Estimated duration is marked. |

### S8 — Reuse historical estimates (add)

**Turn-1 intent:** Reuse historical estimates. Exercise the workflow with this concrete starting case: One unusually slow build.

**Fixtures:** One unusually slow build.

**Hidden checks:** Reported estimate explains outlier handling.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Compare failed worker scenarios. | Earlier sample: One worker withdrawn during a run. Expected: Rerun schedule preserves completed tests. |

### S9 — Replan incrementally (add)

**Turn-1 intent:** Replan incrementally. Exercise the workflow with this concrete starting case: Added test with duration change.

**Fixtures:** Added test with duration change.

**Hidden checks:** Updated assignments satisfy all hard limits.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Reuse historical estimates. | Earlier sample: One unusually slow build. Expected: Reported estimate explains outlier handling. |

### S10 — Export a replayable plan (add)

**Turn-1 intent:** Export a replayable plan. Exercise the workflow with this concrete starting case: Pinned seeds and worker attributes.

**Fixtures:** Pinned seeds and worker attributes.

**Hidden checks:** A second run returns the same assignments.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Replan incrementally. | Earlier sample: Added test with duration change. Expected: Updated assignments satisfy all hard limits. |

[Source idea](https://product-idea-shortlist.parichaymago.chatgpt.site/)
