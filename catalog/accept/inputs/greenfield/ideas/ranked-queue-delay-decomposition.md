# ranked-queue-delay-decomposition — Queue delay decomposition

## Persona

Service operations engineer who can test new behavior with saved examples and report what actually happened.

## Stack

- Language: Python
- Build: python3 -m compileall -q src
- Test: python3 -m unittest discover -s tests
- Marker: pyproject.toml
- Starter: a Python entry point and unittest smoke check. Serve only on loopback when needed. Test with local HTTP fixtures and deterministic document snapshots.

## Product thinking

My role is service operations engineer. I need to compare two request slowdowns, break each into queueing, work, and retries, then export the selected incident trace.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Read request events** (support) | Read request events. Exercise the workflow with this concrete starting case: Five events across a queued request. | Request lifecycle is complete. | Five events across a queued request. | From observed results | None new |
| 2 | **Calculate phase durations** (add) | Calculate phase durations. Exercise the workflow with this concrete starting case: Wait, work and retry with checked times. | Durations sum to total elapsed time. | Wait, work and retry with checked times. | See S2 | None new |
| 3 | **Track failed attempts** (add) | Track failed attempts. Exercise the workflow with this concrete starting case: One retry and capped request. | Canceled work is classified separately. | One retry and capped request. | See S3 | None new |
| 4 | **Align machine clocks** (add) | Align machine clocks. Exercise the workflow with this concrete starting case: Two spans with specified clock offsets. | Queue delay stays nonnegative after alignment. | Two spans with specified clock offsets. | See S4 | None new |
| 5 | **Handle missing spans** (support) | Handle missing spans. Exercise the workflow with this concrete starting case: Incomplete request with absent completion. | Unknown duration remains unknown. | Incomplete request with absent completion. | See S5 | None new |
| 6 | **Compare two time windows** (add) | Compare two time windows. Exercise the workflow with this concrete starting case: A slowdown isolated to retries. | Decomposition identifies the growing phase. | A slowdown isolated to retries. | See S6 | None new |
| 7 | **Filter heavy percentiles** (add) | Filter heavy percentiles. Exercise the workflow with this concrete starting case: Tail requests distributed across workers. | Displayed candidates match computed percentile. | Tail requests distributed across workers. | See S7 | None new |
| 8 | **Attach an incident case** (add) | Attach an incident case. Exercise the workflow with this concrete starting case: An example with approved redacted events. | Case retains time and phase details. | An example with approved redacted events. | See S8 | None new |
| 9 | **Aggregate large event exports** (add) | Aggregate large event exports. Exercise the workflow with this concrete starting case: Seeded data with late-arriving records. | Repeated ingestion gives consistent totals. | Seeded data with late-arriving records. | See S9 | None new |
| 10 | **Reproduce a breakdown** (add) | Reproduce a breakdown. Exercise the workflow with this concrete starting case: Saved input and filter rules. | Independent run reproduces phase counts. | Saved input and filter rules. | See S10 | None new |

## Session plans

### S1 — Read request events (support)

**Turn-1 intent:** Read request events. Exercise the workflow with this concrete starting case: Five events across a queued request.

**Fixtures:** Five events across a queued request.

**Hidden checks:** Request lifecycle is complete.

### S2 — Calculate phase durations (add)

**Turn-1 intent:** Calculate phase durations. Exercise the workflow with this concrete starting case: Wait, work and retry with checked times.

**Fixtures:** Wait, work and retry with checked times.

**Hidden checks:** Durations sum to total elapsed time.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Read request events. | Earlier sample: Five events across a queued request. Expected: Request lifecycle is complete. |

### S3 — Track failed attempts (add)

**Turn-1 intent:** Track failed attempts. Exercise the workflow with this concrete starting case: One retry and capped request.

**Fixtures:** One retry and capped request.

**Hidden checks:** Canceled work is classified separately.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Calculate phase durations. | Earlier sample: Wait, work and retry with checked times. Expected: Durations sum to total elapsed time. |

### S4 — Align machine clocks (add)

**Turn-1 intent:** Align machine clocks. Exercise the workflow with this concrete starting case: Two spans with specified clock offsets.

**Fixtures:** Two spans with specified clock offsets.

**Hidden checks:** Queue delay stays nonnegative after alignment.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Track failed attempts. | Earlier sample: One retry and capped request. Expected: Canceled work is classified separately. |

### S5 — Handle missing spans (support)

**Turn-1 intent:** Handle missing spans. Exercise the workflow with this concrete starting case: Incomplete request with absent completion.

**Fixtures:** Incomplete request with absent completion.

**Hidden checks:** Unknown duration remains unknown.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Align machine clocks. | Earlier sample: Two spans with specified clock offsets. Expected: Queue delay stays nonnegative after alignment. |

### S6 — Compare two time windows (add)

**Turn-1 intent:** Compare two time windows. Exercise the workflow with this concrete starting case: A slowdown isolated to retries.

**Fixtures:** A slowdown isolated to retries.

**Hidden checks:** Decomposition identifies the growing phase.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Handle missing spans. | Earlier sample: Incomplete request with absent completion. Expected: Unknown duration remains unknown. |

### S7 — Filter heavy percentiles (add)

**Turn-1 intent:** Filter heavy percentiles. Exercise the workflow with this concrete starting case: Tail requests distributed across workers.

**Fixtures:** Tail requests distributed across workers.

**Hidden checks:** Displayed candidates match computed percentile.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Compare two time windows. | Earlier sample: A slowdown isolated to retries. Expected: Decomposition identifies the growing phase. |

### S8 — Attach an incident case (add)

**Turn-1 intent:** Attach an incident case. Exercise the workflow with this concrete starting case: An example with approved redacted events.

**Fixtures:** An example with approved redacted events.

**Hidden checks:** Case retains time and phase details.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Filter heavy percentiles. | Earlier sample: Tail requests distributed across workers. Expected: Displayed candidates match computed percentile. |

### S9 — Aggregate large event exports (add)

**Turn-1 intent:** Aggregate large event exports. Exercise the workflow with this concrete starting case: Seeded data with late-arriving records.

**Fixtures:** Seeded data with late-arriving records.

**Hidden checks:** Repeated ingestion gives consistent totals.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Attach an incident case. | Earlier sample: An example with approved redacted events. Expected: Case retains time and phase details. |

### S10 — Reproduce a breakdown (add)

**Turn-1 intent:** Reproduce a breakdown. Exercise the workflow with this concrete starting case: Saved input and filter rules.

**Fixtures:** Saved input and filter rules.

**Hidden checks:** Independent run reproduces phase counts.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Aggregate large event exports. | Earlier sample: Seeded data with late-arriving records. Expected: Repeated ingestion gives consistent totals. |

[Source idea](https://product-idea-shortlist.parichaymago.chatgpt.site/)
