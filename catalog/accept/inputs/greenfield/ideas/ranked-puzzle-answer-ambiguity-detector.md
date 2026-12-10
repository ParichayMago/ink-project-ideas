# ranked-puzzle-answer-ambiguity-detector — Puzzle answer ambiguity detector

## Persona

Puzzle QA designer who can test new behavior with saved examples and report what actually happened.

## Stack

- Language: Python
- Build: python3 -m compileall -q src
- Test: python3 -m unittest discover -s tests
- Marker: pyproject.toml
- Starter: a Python entry point and unittest smoke check. Use seeded input files and deterministic view snapshots in headless sessions. Stage a locally available desktop toolkit before GUI work.

## Product thinking

My role is puzzle qa designer. I need to load an authored puzzle, compare two rule sets, inspect accidental shortcuts, and export the smallest unexpected answer path.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Load original puzzle rules** (support) | Load original puzzle rules. Exercise the workflow with this concrete starting case: Four small legal states and transitions. | State graph matches authored puzzle. | Four small legal states and transitions. | From observed results | None new |
| 2 | **Run a known solution** (add) | Run a known solution. Exercise the workflow with this concrete starting case: One original path from start to goal. | Every step matches expected state. | One original path from start to goal. | See S2 | None new |
| 3 | **Find unexpected routes** (add) | Find unexpected routes. Exercise the workflow with this concrete starting case: A deliberately planted shortcut. | Tool reports the shortest witness. | A deliberately planted shortcut. | See S3 | None new |
| 4 | **Compare rule variants** (add) | Compare rule variants. Exercise the workflow with this concrete starting case: Two rule sets with different constraints. | Result identifies which paths changed. | Two rule sets with different constraints. | See S4 | None new |
| 5 | **Handle equivalently ordered actions** (support) | Handle equivalently ordered actions. Exercise the workflow with this concrete starting case: Two independent moves leading to same state. | Equivalent outcomes do not count as distinct endings. | Two independent moves leading to same state. | See S5 | None new |
| 6 | **Detect unreachable goals** (reliability) | Detect unreachable goals. Exercise the workflow with this concrete starting case: One blocked original level. | Failure shows reached state coverage. | One blocked original level. | See S6 | None new |
| 7 | **Reduce a surprise solution** (add) | Reduce a surprise solution. Exercise the workflow with this concrete starting case: Shortcut includes irrelevant steps. | Reduced replay achieves same outcome. | Shortcut includes irrelevant steps. | See S7 | None new |
| 8 | **Support authored priorities** (support) | Support authored priorities. Exercise the workflow with this concrete starting case: Optional move costs and fixed preferences. | Optimal route uses configured costs. | Optional move costs and fixed preferences. | See S8 | None new |
| 9 | **Scale several puzzles** (optimise) | Scale several puzzles. Exercise the workflow with this concrete starting case: Seeded batch with known ambiguity counts. | Solver handles cases independently. | Seeded batch with known ambiguity counts. | See S9 | None new |
| 10 | **Export a puzzle QA pack** (add) | Export a puzzle QA pack. Exercise the workflow with this concrete starting case: Active rules and verified witness replays. | Second solver confirms expected outcomes. | Active rules and verified witness replays. | See S10 | None new |

## Session plans

### S1 — Load original puzzle rules (support)

**Turn-1 intent:** Load original puzzle rules. Exercise the workflow with this concrete starting case: Four small legal states and transitions.

**Fixtures:** Four small legal states and transitions.

**Hidden checks:** State graph matches authored puzzle.

### S2 — Run a known solution (add)

**Turn-1 intent:** Run a known solution. Exercise the workflow with this concrete starting case: One original path from start to goal.

**Fixtures:** One original path from start to goal.

**Hidden checks:** Every step matches expected state.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Load original puzzle rules. | Earlier sample: Four small legal states and transitions. Expected: State graph matches authored puzzle. |

### S3 — Find unexpected routes (add)

**Turn-1 intent:** Find unexpected routes. Exercise the workflow with this concrete starting case: A deliberately planted shortcut.

**Fixtures:** A deliberately planted shortcut.

**Hidden checks:** Tool reports the shortest witness.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Run a known solution. | Earlier sample: One original path from start to goal. Expected: Every step matches expected state. |

### S4 — Compare rule variants (add)

**Turn-1 intent:** Compare rule variants. Exercise the workflow with this concrete starting case: Two rule sets with different constraints.

**Fixtures:** Two rule sets with different constraints.

**Hidden checks:** Result identifies which paths changed.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Find unexpected routes. | Earlier sample: A deliberately planted shortcut. Expected: Tool reports the shortest witness. |

### S5 — Handle equivalently ordered actions (support)

**Turn-1 intent:** Handle equivalently ordered actions. Exercise the workflow with this concrete starting case: Two independent moves leading to same state.

**Fixtures:** Two independent moves leading to same state.

**Hidden checks:** Equivalent outcomes do not count as distinct endings.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Compare rule variants. | Earlier sample: Two rule sets with different constraints. Expected: Result identifies which paths changed. |

### S6 — Detect unreachable goals (reliability)

**Turn-1 intent:** Detect unreachable goals. Exercise the workflow with this concrete starting case: One blocked original level.

**Fixtures:** One blocked original level.

**Hidden checks:** Failure shows reached state coverage.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Handle equivalently ordered actions. | Earlier sample: Two independent moves leading to same state. Expected: Equivalent outcomes do not count as distinct endings. |

### S7 — Reduce a surprise solution (add)

**Turn-1 intent:** Reduce a surprise solution. Exercise the workflow with this concrete starting case: Shortcut includes irrelevant steps.

**Fixtures:** Shortcut includes irrelevant steps.

**Hidden checks:** Reduced replay achieves same outcome.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Detect unreachable goals. | Earlier sample: One blocked original level. Expected: Failure shows reached state coverage. |

### S8 — Support authored priorities (support)

**Turn-1 intent:** Support authored priorities. Exercise the workflow with this concrete starting case: Optional move costs and fixed preferences.

**Fixtures:** Optional move costs and fixed preferences.

**Hidden checks:** Optimal route uses configured costs.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Reduce a surprise solution. | Earlier sample: Shortcut includes irrelevant steps. Expected: Reduced replay achieves same outcome. |

### S9 — Scale several puzzles (optimise)

**Turn-1 intent:** Scale several puzzles. Exercise the workflow with this concrete starting case: Seeded batch with known ambiguity counts.

**Fixtures:** Seeded batch with known ambiguity counts.

**Hidden checks:** Solver handles cases independently.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Support authored priorities. | Earlier sample: Optional move costs and fixed preferences. Expected: Optimal route uses configured costs. |

### S10 — Export a puzzle QA pack (add)

**Turn-1 intent:** Export a puzzle QA pack. Exercise the workflow with this concrete starting case: Active rules and verified witness replays.

**Fixtures:** Active rules and verified witness replays.

**Hidden checks:** Second solver confirms expected outcomes.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Scale several puzzles. | Earlier sample: Seeded batch with known ambiguity counts. Expected: Solver handles cases independently. |

[Source idea](https://product-idea-shortlist.parichaymago.chatgpt.site/)
