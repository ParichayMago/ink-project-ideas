# ranked-classroom-causality-simulator — Classroom causality simulator

## Persona

Science instructor who can test new behavior with saved examples and report what actually happened.

## Stack

- Language: Python
- Build: python3 -m compileall -q src
- Test: python3 -m unittest discover -s tests
- Marker: pyproject.toml
- Starter: a Python entry point and unittest smoke check. Use seeded input files and deterministic view snapshots in headless sessions. Stage a locally available desktop toolkit before GUI work.

## Product thinking

My role is science instructor. I need to explore a fictional physical model by changing one assumption, then compare causal explanations with the underlying known rules.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Create a toy rule network** (add) | Create a toy rule network. Exercise the workflow with this concrete starting case: Three fictional variables with fixed links. | Graph lists every stated dependency. | Three fictional variables with fixed links. | From observed results | None new |
| 2 | **Run an original scenario** (add) | Run an original scenario. Exercise the workflow with this concrete starting case: Known deterministic events under initial values. | Results match independent hand trace. | Known deterministic events under initial values. | See S2 | None new |
| 3 | **Change one assumption** (add) | Change one assumption. Exercise the workflow with this concrete starting case: One source variable adjusted. | Only reachable effects change. | One source variable adjusted. | See S3 | None new |
| 4 | **Compare parallel scenarios** (add) | Compare parallel scenarios. Exercise the workflow with this concrete starting case: Same starting state with two choices. | Outcomes remain separately reproducible. | Same starting state with two choices. | See S4 | None new |
| 5 | **Add a deliberately confounded case** (add) | Add a deliberately confounded case. Exercise the workflow with this concrete starting case: Synthetic data with shared driver. | Observed and causal links are distinguished. | Synthetic data with shared driver. | See S5 | None new |
| 6 | **Introduce uncertainty events** (add) | Introduce uncertainty events. Exercise the workflow with this concrete starting case: Repeated seeds with known distributions. | Each run retains its seed and outcomes. | Repeated seeds with known distributions. | See S6 | None new |
| 7 | **Explain selected changes** (add) | Explain selected changes. Exercise the workflow with this concrete starting case: One effect altered indirectly. | Chain includes actual intermediary. | One effect altered indirectly. | See S7 | None new |
| 8 | **Use original class exercises** (add) | Use original class exercises. Exercise the workflow with this concrete starting case: Two prompts with expected changes. | Scenarios match written prerequisites. | Two prompts with expected changes. | See S8 | None new |
| 9 | **Replay a corrected model** (add) | Replay a corrected model. Exercise the workflow with this concrete starting case: An earlier incorrect edge revised. | Old and new outcomes both reconstruct. | An earlier incorrect edge revised. | See S9 | None new |
| 10 | **Export a lesson comparison** (add) | Export a lesson comparison. Exercise the workflow with this concrete starting case: Selected settings and reference traces. | A new session reruns the same scenario. | Selected settings and reference traces. | See S10 | None new |

## Session plans

### S1 — Create a toy rule network (add)

**Turn-1 intent:** Create a toy rule network. Exercise the workflow with this concrete starting case: Three fictional variables with fixed links.

**Fixtures:** Three fictional variables with fixed links.

**Hidden checks:** Graph lists every stated dependency.

### S2 — Run an original scenario (add)

**Turn-1 intent:** Run an original scenario. Exercise the workflow with this concrete starting case: Known deterministic events under initial values.

**Fixtures:** Known deterministic events under initial values.

**Hidden checks:** Results match independent hand trace.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Create a toy rule network. | Earlier sample: Three fictional variables with fixed links. Expected: Graph lists every stated dependency. |

### S3 — Change one assumption (add)

**Turn-1 intent:** Change one assumption. Exercise the workflow with this concrete starting case: One source variable adjusted.

**Fixtures:** One source variable adjusted.

**Hidden checks:** Only reachable effects change.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Run an original scenario. | Earlier sample: Known deterministic events under initial values. Expected: Results match independent hand trace. |

### S4 — Compare parallel scenarios (add)

**Turn-1 intent:** Compare parallel scenarios. Exercise the workflow with this concrete starting case: Same starting state with two choices.

**Fixtures:** Same starting state with two choices.

**Hidden checks:** Outcomes remain separately reproducible.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Change one assumption. | Earlier sample: One source variable adjusted. Expected: Only reachable effects change. |

### S5 — Add a deliberately confounded case (add)

**Turn-1 intent:** Add a deliberately confounded case. Exercise the workflow with this concrete starting case: Synthetic data with shared driver.

**Fixtures:** Synthetic data with shared driver.

**Hidden checks:** Observed and causal links are distinguished.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Compare parallel scenarios. | Earlier sample: Same starting state with two choices. Expected: Outcomes remain separately reproducible. |

### S6 — Introduce uncertainty events (add)

**Turn-1 intent:** Introduce uncertainty events. Exercise the workflow with this concrete starting case: Repeated seeds with known distributions.

**Fixtures:** Repeated seeds with known distributions.

**Hidden checks:** Each run retains its seed and outcomes.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Add a deliberately confounded case. | Earlier sample: Synthetic data with shared driver. Expected: Observed and causal links are distinguished. |

### S7 — Explain selected changes (add)

**Turn-1 intent:** Explain selected changes. Exercise the workflow with this concrete starting case: One effect altered indirectly.

**Fixtures:** One effect altered indirectly.

**Hidden checks:** Chain includes actual intermediary.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Introduce uncertainty events. | Earlier sample: Repeated seeds with known distributions. Expected: Each run retains its seed and outcomes. |

### S8 — Use original class exercises (add)

**Turn-1 intent:** Use original class exercises. Exercise the workflow with this concrete starting case: Two prompts with expected changes.

**Fixtures:** Two prompts with expected changes.

**Hidden checks:** Scenarios match written prerequisites.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Explain selected changes. | Earlier sample: One effect altered indirectly. Expected: Chain includes actual intermediary. |

### S9 — Replay a corrected model (add)

**Turn-1 intent:** Replay a corrected model. Exercise the workflow with this concrete starting case: An earlier incorrect edge revised.

**Fixtures:** An earlier incorrect edge revised.

**Hidden checks:** Old and new outcomes both reconstruct.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Use original class exercises. | Earlier sample: Two prompts with expected changes. Expected: Scenarios match written prerequisites. |

### S10 — Export a lesson comparison (add)

**Turn-1 intent:** Export a lesson comparison. Exercise the workflow with this concrete starting case: Selected settings and reference traces.

**Fixtures:** Selected settings and reference traces.

**Hidden checks:** A new session reruns the same scenario.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Replay a corrected model. | Earlier sample: An earlier incorrect edge revised. Expected: Old and new outcomes both reconstruct. |

[Source idea](https://product-idea-shortlist.parichaymago.chatgpt.site/)
