# ranked-hospitality-service-queue-twin — Hospitality service queue twin

## Persona

Service design analyst who can test new behavior with saved examples and report what actually happened.

## Stack

- Language: Python
- Build: python3 -m compileall -q src
- Test: python3 -m unittest discover -s tests
- Marker: pyproject.toml
- Starter: a Python entry point and unittest smoke check. Use seeded input files and deterministic view snapshots in headless sessions. Stage a locally available desktop toolkit before GUI work.

## Product thinking

My role is service design analyst. I need to lay out a fictional café, replay different staff patterns and order mixes, and compare waiting time at the bottlenecks.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Set up a fictional cafe** (add) | Set up a fictional cafe. Exercise the workflow with this concrete starting case: Two service stations and fixed staffing. | Station capacity matches configuration. | Two service stations and fixed staffing. | From observed results | None new |
| 2 | **Load a synthetic arrival sequence** (support) | Load a synthetic arrival sequence. Exercise the workflow with this concrete starting case: Ten orders of different types. | Arrival times and complexity preserved. | Ten orders of different types. | See S2 | None new |
| 3 | **Compare one staffing policy** (add) | Compare one staffing policy. Exercise the workflow with this concrete starting case: One cashier and two preparers. | Known waits and bottlenecks match reference. | One cashier and two preparers. | See S3 | None new |
| 4 | **Model queue routing** (add) | Model queue routing. Exercise the workflow with this concrete starting case: One customer order can use two counters. | Policy chooses feasible station. | One customer order can use two counters. | See S4 | None new |
| 5 | **Test equipment downtime** (add) | Test equipment downtime. Exercise the workflow with this concrete starting case: Station closes for a fixed block. | Capacity drops only during closure. | Station closes for a fixed block. | See S5 | None new |
| 6 | **Review menu mix changes** (add) | Review menu mix changes. Exercise the workflow with this concrete starting case: Same arrival times with changed preparation tasks. | Differences follow changed inputs. | Same arrival times with changed preparation tasks. | See S6 | None new |
| 7 | **Compare alternative layouts** (add) | Compare alternative layouts. Exercise the workflow with this concrete starting case: Two paths and narrow collection area. | Travel waits appear separately. | Two paths and narrow collection area. | See S7 | None new |
| 8 | **Account for incomplete observations** (add) | Account for incomplete observations. Exercise the workflow with this concrete starting case: Missing observed preparation time. | Calibration does not invent duration. | Missing observed preparation time. | See S8 | None new |
| 9 | **Run paired repeat scenarios** (add) | Run paired repeat scenarios. Exercise the workflow with this concrete starting case: Seeded arrivals and service differences. | Reported gaps isolate policy effect. | Seeded arrivals and service differences. | See S9 | None new |
| 10 | **Export a planning comparison** (add) | Export a planning comparison. Exercise the workflow with this concrete starting case: Selected layout, schedule, and metrics. | Independent replay matches wait totals. | Selected layout, schedule, and metrics. | See S10 | None new |

## Session plans

### S1 — Set up a fictional cafe (add)

**Turn-1 intent:** Set up a fictional cafe. Exercise the workflow with this concrete starting case: Two service stations and fixed staffing.

**Fixtures:** Two service stations and fixed staffing.

**Hidden checks:** Station capacity matches configuration.

### S2 — Load a synthetic arrival sequence (support)

**Turn-1 intent:** Load a synthetic arrival sequence. Exercise the workflow with this concrete starting case: Ten orders of different types.

**Fixtures:** Ten orders of different types.

**Hidden checks:** Arrival times and complexity preserved.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Set up a fictional cafe. | Earlier sample: Two service stations and fixed staffing. Expected: Station capacity matches configuration. |

### S3 — Compare one staffing policy (add)

**Turn-1 intent:** Compare one staffing policy. Exercise the workflow with this concrete starting case: One cashier and two preparers.

**Fixtures:** One cashier and two preparers.

**Hidden checks:** Known waits and bottlenecks match reference.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Load a synthetic arrival sequence. | Earlier sample: Ten orders of different types. Expected: Arrival times and complexity preserved. |

### S4 — Model queue routing (add)

**Turn-1 intent:** Model queue routing. Exercise the workflow with this concrete starting case: One customer order can use two counters.

**Fixtures:** One customer order can use two counters.

**Hidden checks:** Policy chooses feasible station.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Compare one staffing policy. | Earlier sample: One cashier and two preparers. Expected: Known waits and bottlenecks match reference. |

### S5 — Test equipment downtime (add)

**Turn-1 intent:** Test equipment downtime. Exercise the workflow with this concrete starting case: Station closes for a fixed block.

**Fixtures:** Station closes for a fixed block.

**Hidden checks:** Capacity drops only during closure.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Model queue routing. | Earlier sample: One customer order can use two counters. Expected: Policy chooses feasible station. |

### S6 — Review menu mix changes (add)

**Turn-1 intent:** Review menu mix changes. Exercise the workflow with this concrete starting case: Same arrival times with changed preparation tasks.

**Fixtures:** Same arrival times with changed preparation tasks.

**Hidden checks:** Differences follow changed inputs.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Test equipment downtime. | Earlier sample: Station closes for a fixed block. Expected: Capacity drops only during closure. |

### S7 — Compare alternative layouts (add)

**Turn-1 intent:** Compare alternative layouts. Exercise the workflow with this concrete starting case: Two paths and narrow collection area.

**Fixtures:** Two paths and narrow collection area.

**Hidden checks:** Travel waits appear separately.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Review menu mix changes. | Earlier sample: Same arrival times with changed preparation tasks. Expected: Differences follow changed inputs. |

### S8 — Account for incomplete observations (add)

**Turn-1 intent:** Account for incomplete observations. Exercise the workflow with this concrete starting case: Missing observed preparation time.

**Fixtures:** Missing observed preparation time.

**Hidden checks:** Calibration does not invent duration.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Compare alternative layouts. | Earlier sample: Two paths and narrow collection area. Expected: Travel waits appear separately. |

### S9 — Run paired repeat scenarios (add)

**Turn-1 intent:** Run paired repeat scenarios. Exercise the workflow with this concrete starting case: Seeded arrivals and service differences.

**Fixtures:** Seeded arrivals and service differences.

**Hidden checks:** Reported gaps isolate policy effect.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Account for incomplete observations. | Earlier sample: Missing observed preparation time. Expected: Calibration does not invent duration. |

### S10 — Export a planning comparison (add)

**Turn-1 intent:** Export a planning comparison. Exercise the workflow with this concrete starting case: Selected layout, schedule, and metrics.

**Fixtures:** Selected layout, schedule, and metrics.

**Hidden checks:** Independent replay matches wait totals.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Run paired repeat scenarios. | Earlier sample: Seeded arrivals and service differences. Expected: Reported gaps isolate policy effect. |

[Source idea](https://product-idea-shortlist.parichaymago.chatgpt.site/)
