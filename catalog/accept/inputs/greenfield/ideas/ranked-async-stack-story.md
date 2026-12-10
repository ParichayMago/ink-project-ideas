# ranked-async-stack-story — Async stack story

## Persona

Runtime debugging engineer who can test new behavior with saved examples and report what actually happened.

## Stack

- Language: Python
- Build: python3 -m compileall -q src
- Test: python3 -m unittest discover -s tests
- Marker: pyproject.toml
- Starter: a Python entry point and unittest smoke check. Use seeded input files and deterministic view snapshots in headless sessions. Stage a locally available desktop toolkit before GUI work.

## Product thinking

My role is runtime debugging engineer. I need to inspect a recorded async hang, follow a task through scheduler boundaries, and bookmark its event chain for review.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Read local task events** (support) | Read local task events. Exercise the workflow with this concrete starting case: Three tasks with spawn and completion records. | Each event has its original task id. | Three tasks with spawn and completion records. | From observed results | None new |
| 2 | **Link task boundaries** (add) | Link task boundaries. Exercise the workflow with this concrete starting case: Two children from one parent. | Both carry the correct causal parent. | Two children from one parent. | See S2 | None new |
| 3 | **Inspect await intervals** (add) | Inspect await intervals. Exercise the workflow with this concrete starting case: Task with one resumed await. | Suspended time excludes active work. | Task with one resumed await. | See S3 | None new |
| 4 | **Follow concurrent branches** (add) | Follow concurrent branches. Exercise the workflow with this concrete starting case: Interleaved workers on two clocks. | Parent attribution survives interleaving. | Interleaved workers on two clocks. | See S4 | None new |
| 5 | **Mark missing context** (add) | Mark missing context. Exercise the workflow with this concrete starting case: Incomplete recording with absent parent. | Unknown parent stays visible. | Incomplete recording with absent parent. | See S5 | None new |
| 6 | **Show cancellation cleanup** (add) | Show cancellation cleanup. Exercise the workflow with this concrete starting case: Canceled child with two finalizers. | Cleanup order matches trace. | Canceled child with two finalizers. | See S6 | None new |
| 7 | **Filter to the hang** (add) | Filter to the hang. Exercise the workflow with this concrete starting case: Ten unrelated tasks and blocked waiter. | The relevant wait chain stays complete. | Ten unrelated tasks and blocked waiter. | See S7 | None new |
| 8 | **Compare trace revisions** (add) | Compare trace revisions. Exercise the workflow with this concrete starting case: Modified scheduling fixture. | First changed event is identified. | Modified scheduling fixture. | See S8 | None new |
| 9 | **Index large recordings** (optimise) | Index large recordings. Exercise the workflow with this concrete starting case: Seeded trace with sparse causal anchors. | Indexed lookup matches sequential scan. | Seeded trace with sparse causal anchors. | See S9 | None new |
| 10 | **Share a minimal trace** (add) | Share a minimal trace. Exercise the workflow with this concrete starting case: Redacted replay of one causal chain. | Export preserves dependencies and event order. | Redacted replay of one causal chain. | See S10 | None new |

## Session plans

### S1 — Read local task events (support)

**Turn-1 intent:** Read local task events. Exercise the workflow with this concrete starting case: Three tasks with spawn and completion records.

**Fixtures:** Three tasks with spawn and completion records.

**Hidden checks:** Each event has its original task id.

### S2 — Link task boundaries (add)

**Turn-1 intent:** Link task boundaries. Exercise the workflow with this concrete starting case: Two children from one parent.

**Fixtures:** Two children from one parent.

**Hidden checks:** Both carry the correct causal parent.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Read local task events. | Earlier sample: Three tasks with spawn and completion records. Expected: Each event has its original task id. |

### S3 — Inspect await intervals (add)

**Turn-1 intent:** Inspect await intervals. Exercise the workflow with this concrete starting case: Task with one resumed await.

**Fixtures:** Task with one resumed await.

**Hidden checks:** Suspended time excludes active work.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Link task boundaries. | Earlier sample: Two children from one parent. Expected: Both carry the correct causal parent. |

### S4 — Follow concurrent branches (add)

**Turn-1 intent:** Follow concurrent branches. Exercise the workflow with this concrete starting case: Interleaved workers on two clocks.

**Fixtures:** Interleaved workers on two clocks.

**Hidden checks:** Parent attribution survives interleaving.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Inspect await intervals. | Earlier sample: Task with one resumed await. Expected: Suspended time excludes active work. |

### S5 — Mark missing context (add)

**Turn-1 intent:** Mark missing context. Exercise the workflow with this concrete starting case: Incomplete recording with absent parent.

**Fixtures:** Incomplete recording with absent parent.

**Hidden checks:** Unknown parent stays visible.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Follow concurrent branches. | Earlier sample: Interleaved workers on two clocks. Expected: Parent attribution survives interleaving. |

### S6 — Show cancellation cleanup (add)

**Turn-1 intent:** Show cancellation cleanup. Exercise the workflow with this concrete starting case: Canceled child with two finalizers.

**Fixtures:** Canceled child with two finalizers.

**Hidden checks:** Cleanup order matches trace.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Mark missing context. | Earlier sample: Incomplete recording with absent parent. Expected: Unknown parent stays visible. |

### S7 — Filter to the hang (add)

**Turn-1 intent:** Filter to the hang. Exercise the workflow with this concrete starting case: Ten unrelated tasks and blocked waiter.

**Fixtures:** Ten unrelated tasks and blocked waiter.

**Hidden checks:** The relevant wait chain stays complete.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Show cancellation cleanup. | Earlier sample: Canceled child with two finalizers. Expected: Cleanup order matches trace. |

### S8 — Compare trace revisions (add)

**Turn-1 intent:** Compare trace revisions. Exercise the workflow with this concrete starting case: Modified scheduling fixture.

**Fixtures:** Modified scheduling fixture.

**Hidden checks:** First changed event is identified.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Filter to the hang. | Earlier sample: Ten unrelated tasks and blocked waiter. Expected: The relevant wait chain stays complete. |

### S9 — Index large recordings (optimise)

**Turn-1 intent:** Index large recordings. Exercise the workflow with this concrete starting case: Seeded trace with sparse causal anchors.

**Fixtures:** Seeded trace with sparse causal anchors.

**Hidden checks:** Indexed lookup matches sequential scan.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Compare trace revisions. | Earlier sample: Modified scheduling fixture. Expected: First changed event is identified. |

### S10 — Share a minimal trace (add)

**Turn-1 intent:** Share a minimal trace. Exercise the workflow with this concrete starting case: Redacted replay of one causal chain.

**Fixtures:** Redacted replay of one causal chain.

**Hidden checks:** Export preserves dependencies and event order.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Index large recordings. | Earlier sample: Seeded trace with sparse causal anchors. Expected: Indexed lookup matches sequential scan. |

[Source idea](https://product-idea-shortlist.parichaymago.chatgpt.site/)
