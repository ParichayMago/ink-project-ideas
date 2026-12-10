# ranked-transfer-buffer-sensitivity-lab — Transfer buffer sensitivity lab

## Persona

Transit operations planner who can test new behavior with saved examples and report what actually happened.

## Stack

- Language: Python
- Build: python3 -m compileall -q src
- Test: python3 -m unittest discover -s tests
- Marker: pyproject.toml
- Starter: a Python entry point and unittest smoke check. Use seeded input files and deterministic view snapshots in headless sessions. Stage a locally available desktop toolkit before GUI work.

## Product thinking

My role is transit operations planner. I need to compare trips under a missed connection, adjust buffer time, and see which part of the itinerary actually needs more slack.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Read an itinerary** (support) | Read an itinerary. Exercise the workflow with this concrete starting case: Three legs with two transfer points. | Timing and dwell match input. | Three legs with two transfer points. | From observed results | None new |
| 2 | **Calculate minimum buffers** (add) | Calculate minimum buffers. Exercise the workflow with this concrete starting case: One feasible and one missed transfer. | Missed transfer is correctly identified. | One feasible and one missed transfer. | See S2 | None new |
| 3 | **Add a delay profile** (add) | Add a delay profile. Exercise the workflow with this concrete starting case: Known delayed first leg. | Downstream buffers update. | Known delayed first leg. | See S3 | None new |
| 4 | **Compare shifted buffer options** (add) | Compare shifted buffer options. Exercise the workflow with this concrete starting case: Two feasible schedules with same total duration. | Benefits differ by transfer risk. | Two feasible schedules with same total duration. | See S4 | None new |
| 5 | **Model rebooking** (add) | Model rebooking. Exercise the workflow with this concrete starting case: A missed last departure. | Unavailable alternatives are explicit. | A missed last departure. | See S5 | None new |
| 6 | **Separate uncertain delays** (add) | Separate uncertain delays. Exercise the workflow with this concrete starting case: One observed point and a projected range. | Risk estimates retain the input uncertainty. | One observed point and a projected range. | See S6 | None new |
| 7 | **Review timed station access** (add) | Review timed station access. Exercise the workflow with this concrete starting case: Closed escalator with a longer route. | Transfer time reflects reachable path. | Closed escalator with a longer route. | See S7 | None new |
| 8 | **Run paired scenarios** (add) | Run paired scenarios. Exercise the workflow with this concrete starting case: Same seeded delays and changed buffer. | Differences isolate buffer choice. | Same seeded delays and changed buffer. | See S8 | None new |
| 9 | **Check a large route set** (add) | Check a large route set. Exercise the workflow with this concrete starting case: Known transfer failure counts. | Batch results match reference summary. | Known transfer failure counts. | See S9 | None new |
| 10 | **Export an operations decision** (add) | Export an operations decision. Exercise the workflow with this concrete starting case: Selected buffer with before-after metrics. | All timing can be reproduced. | Selected buffer with before-after metrics. | See S10 | None new |

## Session plans

### S1 — Read an itinerary (support)

**Turn-1 intent:** Read an itinerary. Exercise the workflow with this concrete starting case: Three legs with two transfer points.

**Fixtures:** Three legs with two transfer points.

**Hidden checks:** Timing and dwell match input.

### S2 — Calculate minimum buffers (add)

**Turn-1 intent:** Calculate minimum buffers. Exercise the workflow with this concrete starting case: One feasible and one missed transfer.

**Fixtures:** One feasible and one missed transfer.

**Hidden checks:** Missed transfer is correctly identified.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Read an itinerary. | Earlier sample: Three legs with two transfer points. Expected: Timing and dwell match input. |

### S3 — Add a delay profile (add)

**Turn-1 intent:** Add a delay profile. Exercise the workflow with this concrete starting case: Known delayed first leg.

**Fixtures:** Known delayed first leg.

**Hidden checks:** Downstream buffers update.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Calculate minimum buffers. | Earlier sample: One feasible and one missed transfer. Expected: Missed transfer is correctly identified. |

### S4 — Compare shifted buffer options (add)

**Turn-1 intent:** Compare shifted buffer options. Exercise the workflow with this concrete starting case: Two feasible schedules with same total duration.

**Fixtures:** Two feasible schedules with same total duration.

**Hidden checks:** Benefits differ by transfer risk.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Add a delay profile. | Earlier sample: Known delayed first leg. Expected: Downstream buffers update. |

### S5 — Model rebooking (add)

**Turn-1 intent:** Model rebooking. Exercise the workflow with this concrete starting case: A missed last departure.

**Fixtures:** A missed last departure.

**Hidden checks:** Unavailable alternatives are explicit.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Compare shifted buffer options. | Earlier sample: Two feasible schedules with same total duration. Expected: Benefits differ by transfer risk. |

### S6 — Separate uncertain delays (add)

**Turn-1 intent:** Separate uncertain delays. Exercise the workflow with this concrete starting case: One observed point and a projected range.

**Fixtures:** One observed point and a projected range.

**Hidden checks:** Risk estimates retain the input uncertainty.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Model rebooking. | Earlier sample: A missed last departure. Expected: Unavailable alternatives are explicit. |

### S7 — Review timed station access (add)

**Turn-1 intent:** Review timed station access. Exercise the workflow with this concrete starting case: Closed escalator with a longer route.

**Fixtures:** Closed escalator with a longer route.

**Hidden checks:** Transfer time reflects reachable path.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Separate uncertain delays. | Earlier sample: One observed point and a projected range. Expected: Risk estimates retain the input uncertainty. |

### S8 — Run paired scenarios (add)

**Turn-1 intent:** Run paired scenarios. Exercise the workflow with this concrete starting case: Same seeded delays and changed buffer.

**Fixtures:** Same seeded delays and changed buffer.

**Hidden checks:** Differences isolate buffer choice.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Review timed station access. | Earlier sample: Closed escalator with a longer route. Expected: Transfer time reflects reachable path. |

### S9 — Check a large route set (add)

**Turn-1 intent:** Check a large route set. Exercise the workflow with this concrete starting case: Known transfer failure counts.

**Fixtures:** Known transfer failure counts.

**Hidden checks:** Batch results match reference summary.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Run paired scenarios. | Earlier sample: Same seeded delays and changed buffer. Expected: Differences isolate buffer choice. |

### S10 — Export an operations decision (add)

**Turn-1 intent:** Export an operations decision. Exercise the workflow with this concrete starting case: Selected buffer with before-after metrics.

**Fixtures:** Selected buffer with before-after metrics.

**Hidden checks:** All timing can be reproduced.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Check a large route set. | Earlier sample: Known transfer failure counts. Expected: Batch results match reference summary. |

[Source idea](https://product-idea-shortlist.parichaymago.chatgpt.site/)
