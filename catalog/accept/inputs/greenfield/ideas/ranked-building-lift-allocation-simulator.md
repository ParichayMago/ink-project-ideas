# ranked-building-lift-allocation-simulator — Building lift allocation simulator

## Persona

Facilities systems analyst who can test new behavior with saved examples and report what actually happened.

## Stack

- Language: Python
- Build: python3 -m compileall -q src
- Test: python3 -m unittest discover -s tests
- Marker: pyproject.toml
- Starter: a Python entry point and unittest smoke check. Use seeded input files and deterministic view snapshots in headless sessions. Stage a locally available desktop toolkit before GUI work.

## Product thinking

My role is facilities systems analyst. I need to compare building lift policies under a repeatable synthetic demand spike and verify how the choice affects passenger access.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Model a building and lifts** (add) | Model a building and lifts. Exercise the workflow with this concrete starting case: Four levels and two stop patterns. | Lift eligibility matches served levels. | Four levels and two stop patterns. | From observed results | None new |
| 2 | **Read a synthetic arrival trace** (support) | Read a synthetic arrival trace. Exercise the workflow with this concrete starting case: Known passengers at staggered times. | Request order and destination are preserved. | Known passengers at staggered times. | See S2 | None new |
| 3 | **Simulate one queue policy** (add) | Simulate one queue policy. Exercise the workflow with this concrete starting case: A two-stop reference run. | Wait and travel times match hand trace. | A two-stop reference run. | See S3 | None new |
| 4 | **Handle uneven capacity** (support) | Handle uneven capacity. Exercise the workflow with this concrete starting case: One accessible request and full lift. | Capacity and access constraints hold. | One accessible request and full lift. | See S4 | None new |
| 5 | **Compare dispatch policies** (add) | Compare dispatch policies. Exercise the workflow with this concrete starting case: Same arrivals under two policies. | Reported differences only reflect dispatch. | Same arrivals under two policies. | See S5 | None new |
| 6 | **Model temporary closure** (add) | Model temporary closure. Exercise the workflow with this concrete starting case: Lift unavailable for fixed interval. | Requests are served by feasible alternatives. | Lift unavailable for fixed interval. | See S6 | None new |
| 7 | **Track groups separately** (add) | Track groups separately. Exercise the workflow with this concrete starting case: Two cohorts with different requirements. | Wait measures show proper denominators. | Two cohorts with different requirements. | See S7 | None new |
| 8 | **Detect invalid commitment** (reliability) | Detect invalid commitment. Exercise the workflow with this concrete starting case: Schedule sends a lift to unserved floor. | Decision names its violated constraint. | Schedule sends a lift to unserved floor. | See S8 | None new |
| 9 | **Run repeatable stress scenarios** (add) | Run repeatable stress scenarios. Exercise the workflow with this concrete starting case: Seeded arrival bursts. | Output event order stays deterministic. | Seeded arrival bursts. | See S9 | None new |
| 10 | **Export a decision report** (add) | Export a decision report. Exercise the workflow with this concrete starting case: Fixed inputs and chosen policy. | Another process reproduces queue outcomes. | Fixed inputs and chosen policy. | See S10 | None new |

## Session plans

### S1 — Model a building and lifts (add)

**Turn-1 intent:** Model a building and lifts. Exercise the workflow with this concrete starting case: Four levels and two stop patterns.

**Fixtures:** Four levels and two stop patterns.

**Hidden checks:** Lift eligibility matches served levels.

### S2 — Read a synthetic arrival trace (support)

**Turn-1 intent:** Read a synthetic arrival trace. Exercise the workflow with this concrete starting case: Known passengers at staggered times.

**Fixtures:** Known passengers at staggered times.

**Hidden checks:** Request order and destination are preserved.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Model a building and lifts. | Earlier sample: Four levels and two stop patterns. Expected: Lift eligibility matches served levels. |

### S3 — Simulate one queue policy (add)

**Turn-1 intent:** Simulate one queue policy. Exercise the workflow with this concrete starting case: A two-stop reference run.

**Fixtures:** A two-stop reference run.

**Hidden checks:** Wait and travel times match hand trace.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Read a synthetic arrival trace. | Earlier sample: Known passengers at staggered times. Expected: Request order and destination are preserved. |

### S4 — Handle uneven capacity (support)

**Turn-1 intent:** Handle uneven capacity. Exercise the workflow with this concrete starting case: One accessible request and full lift.

**Fixtures:** One accessible request and full lift.

**Hidden checks:** Capacity and access constraints hold.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Simulate one queue policy. | Earlier sample: A two-stop reference run. Expected: Wait and travel times match hand trace. |

### S5 — Compare dispatch policies (add)

**Turn-1 intent:** Compare dispatch policies. Exercise the workflow with this concrete starting case: Same arrivals under two policies.

**Fixtures:** Same arrivals under two policies.

**Hidden checks:** Reported differences only reflect dispatch.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Handle uneven capacity. | Earlier sample: One accessible request and full lift. Expected: Capacity and access constraints hold. |

### S6 — Model temporary closure (add)

**Turn-1 intent:** Model temporary closure. Exercise the workflow with this concrete starting case: Lift unavailable for fixed interval.

**Fixtures:** Lift unavailable for fixed interval.

**Hidden checks:** Requests are served by feasible alternatives.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Compare dispatch policies. | Earlier sample: Same arrivals under two policies. Expected: Reported differences only reflect dispatch. |

### S7 — Track groups separately (add)

**Turn-1 intent:** Track groups separately. Exercise the workflow with this concrete starting case: Two cohorts with different requirements.

**Fixtures:** Two cohorts with different requirements.

**Hidden checks:** Wait measures show proper denominators.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Model temporary closure. | Earlier sample: Lift unavailable for fixed interval. Expected: Requests are served by feasible alternatives. |

### S8 — Detect invalid commitment (reliability)

**Turn-1 intent:** Detect invalid commitment. Exercise the workflow with this concrete starting case: Schedule sends a lift to unserved floor.

**Fixtures:** Schedule sends a lift to unserved floor.

**Hidden checks:** Decision names its violated constraint.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Track groups separately. | Earlier sample: Two cohorts with different requirements. Expected: Wait measures show proper denominators. |

### S9 — Run repeatable stress scenarios (add)

**Turn-1 intent:** Run repeatable stress scenarios. Exercise the workflow with this concrete starting case: Seeded arrival bursts.

**Fixtures:** Seeded arrival bursts.

**Hidden checks:** Output event order stays deterministic.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Detect invalid commitment. | Earlier sample: Schedule sends a lift to unserved floor. Expected: Decision names its violated constraint. |

### S10 — Export a decision report (add)

**Turn-1 intent:** Export a decision report. Exercise the workflow with this concrete starting case: Fixed inputs and chosen policy.

**Fixtures:** Fixed inputs and chosen policy.

**Hidden checks:** Another process reproduces queue outcomes.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Run repeatable stress scenarios. | Earlier sample: Seeded arrival bursts. Expected: Output event order stays deterministic. |

[Source idea](https://product-idea-shortlist.parichaymago.chatgpt.site/)
