# ranked-rig-constraint-causality-mapper — Rig constraint causality mapper

## Persona

Animation rig technician who can test new behavior with saved examples and report what actually happened.

## Stack

- Language: Python
- Build: python3 -m compileall -q src
- Test: python3 -m unittest discover -s tests
- Marker: pyproject.toml
- Starter: a Python entry point and unittest smoke check. Use seeded input files and deterministic view snapshots in headless sessions. Stage a locally available desktop toolkit before GUI work.

## Product thinking

My role is animation rig technician. I need to open a character rig with visible popping, isolate a conflicting constraint, and verify a revised control on the same pose sequence.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Read a toy original rig** (support) | Read a toy original rig. Exercise the workflow with this concrete starting case: Three bones with explicit parent map. | Transform graph is correct. | Three bones with explicit parent map. | From observed results | None new |
| 2 | **Replay original pose keys** (add) | Replay original pose keys. Exercise the workflow with this concrete starting case: Five frames with fixed positions. | Rendered landmark coordinates match reference. | Five frames with fixed positions. | See S2 | None new |
| 3 | **Add constraints** (add) | Add constraints. Exercise the workflow with this concrete starting case: Two controls acting on same joint. | Constraint order is visible. | Two controls acting on same joint. | See S3 | None new |
| 4 | **Locate an observed pop** (add) | Locate an observed pop. Exercise the workflow with this concrete starting case: One frame with a position jump. | Jump is linked to active constraints. | One frame with a position jump. | See S4 | None new |
| 5 | **Compare disabled constraints** (add) | Compare disabled constraints. Exercise the workflow with this concrete starting case: Same animation with one rule suspended. | Difference isolates the responsible rule. | Same animation with one rule suspended. | See S5 | None new |
| 6 | **Handle cycle risks** (support) | Handle cycle risks. Exercise the workflow with this concrete starting case: A control depends on its own target. | Validation reports a dependency cycle. | A control depends on its own target. | See S6 | None new |
| 7 | **Preserve animation after fixes** (add) | Preserve animation after fixes. Exercise the workflow with this concrete starting case: A pose adjustment near one key. | Unchanged frames keep baseline output. | A pose adjustment near one key. | See S7 | None new |
| 8 | **Test reusable constraints** (add) | Test reusable constraints. Exercise the workflow with this concrete starting case: Two rig instances with one preset. | Overrides remain independent. | Two rig instances with one preset. | See S8 | None new |
| 9 | **Export replay evidence** (add) | Export replay evidence. Exercise the workflow with this concrete starting case: Known bad and repaired pose sequences. | Both reopen with correct timing. | Known bad and repaired pose sequences. | See S9 | None new |
| 10 | **Audit changed rig versions** (add) | Audit changed rig versions. Exercise the workflow with this concrete starting case: Modified dependency and unchanged keyframes. | Report attributes difference to rig revision. | Modified dependency and unchanged keyframes. | See S10 | None new |

## Session plans

### S1 — Read a toy original rig (support)

**Turn-1 intent:** Read a toy original rig. Exercise the workflow with this concrete starting case: Three bones with explicit parent map.

**Fixtures:** Three bones with explicit parent map.

**Hidden checks:** Transform graph is correct.

### S2 — Replay original pose keys (add)

**Turn-1 intent:** Replay original pose keys. Exercise the workflow with this concrete starting case: Five frames with fixed positions.

**Fixtures:** Five frames with fixed positions.

**Hidden checks:** Rendered landmark coordinates match reference.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Read a toy original rig. | Earlier sample: Three bones with explicit parent map. Expected: Transform graph is correct. |

### S3 — Add constraints (add)

**Turn-1 intent:** Add constraints. Exercise the workflow with this concrete starting case: Two controls acting on same joint.

**Fixtures:** Two controls acting on same joint.

**Hidden checks:** Constraint order is visible.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Replay original pose keys. | Earlier sample: Five frames with fixed positions. Expected: Rendered landmark coordinates match reference. |

### S4 — Locate an observed pop (add)

**Turn-1 intent:** Locate an observed pop. Exercise the workflow with this concrete starting case: One frame with a position jump.

**Fixtures:** One frame with a position jump.

**Hidden checks:** Jump is linked to active constraints.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Add constraints. | Earlier sample: Two controls acting on same joint. Expected: Constraint order is visible. |

### S5 — Compare disabled constraints (add)

**Turn-1 intent:** Compare disabled constraints. Exercise the workflow with this concrete starting case: Same animation with one rule suspended.

**Fixtures:** Same animation with one rule suspended.

**Hidden checks:** Difference isolates the responsible rule.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Locate an observed pop. | Earlier sample: One frame with a position jump. Expected: Jump is linked to active constraints. |

### S6 — Handle cycle risks (support)

**Turn-1 intent:** Handle cycle risks. Exercise the workflow with this concrete starting case: A control depends on its own target.

**Fixtures:** A control depends on its own target.

**Hidden checks:** Validation reports a dependency cycle.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Compare disabled constraints. | Earlier sample: Same animation with one rule suspended. Expected: Difference isolates the responsible rule. |

### S7 — Preserve animation after fixes (add)

**Turn-1 intent:** Preserve animation after fixes. Exercise the workflow with this concrete starting case: A pose adjustment near one key.

**Fixtures:** A pose adjustment near one key.

**Hidden checks:** Unchanged frames keep baseline output.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Handle cycle risks. | Earlier sample: A control depends on its own target. Expected: Validation reports a dependency cycle. |

### S8 — Test reusable constraints (add)

**Turn-1 intent:** Test reusable constraints. Exercise the workflow with this concrete starting case: Two rig instances with one preset.

**Fixtures:** Two rig instances with one preset.

**Hidden checks:** Overrides remain independent.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Preserve animation after fixes. | Earlier sample: A pose adjustment near one key. Expected: Unchanged frames keep baseline output. |

### S9 — Export replay evidence (add)

**Turn-1 intent:** Export replay evidence. Exercise the workflow with this concrete starting case: Known bad and repaired pose sequences.

**Fixtures:** Known bad and repaired pose sequences.

**Hidden checks:** Both reopen with correct timing.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Test reusable constraints. | Earlier sample: Two rig instances with one preset. Expected: Overrides remain independent. |

### S10 — Audit changed rig versions (add)

**Turn-1 intent:** Audit changed rig versions. Exercise the workflow with this concrete starting case: Modified dependency and unchanged keyframes.

**Fixtures:** Modified dependency and unchanged keyframes.

**Hidden checks:** Report attributes difference to rig revision.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Export replay evidence. | Earlier sample: Known bad and repaired pose sequences. Expected: Both reopen with correct timing. |

[Source idea](https://product-idea-shortlist.parichaymago.chatgpt.site/)
