# ranked-alternate-input-mapping-planner — Alternate input mapping planner

## Persona

Assistive input designer who can test new behavior with saved examples and report what actually happened.

## Stack

- Language: Python
- Build: python3 -m compileall -q src
- Test: python3 -m unittest discover -s tests
- Marker: pyproject.toml
- Starter: a Python entry point and unittest smoke check. Use seeded input files and deterministic view snapshots in headless sessions. Stage a locally available desktop toolkit before GUI work.

## Product thinking

My role is assistive input designer. I need to review the order of controls in an original demo, compare alternative input mappings, and verify every required action is achievable.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Load required interactions** (support) | Load required interactions. Exercise the workflow with this concrete starting case: Six actions for an original demo. | Checklist preserves action identifiers. | Six actions for an original demo. | From observed results | None new |
| 2 | **Map a single alternate input** (add) | Map a single alternate input. Exercise the workflow with this concrete starting case: Key replaced by a single switch. | Required action fires once. | Key replaced by a single switch. | See S2 | None new |
| 3 | **Identify unassigned actions** (add) | Identify unassigned actions. Exercise the workflow with this concrete starting case: One action lacks any equivalent. | Coverage report names it. | One action lacks any equivalent. | See S3 | None new |
| 4 | **Compare chord assignments** (add) | Compare chord assignments. Exercise the workflow with this concrete starting case: Two chords share a component key. | Conflict is flagged at correct context. | Two chords share a component key. | See S4 | None new |
| 5 | **Adjust dwell timing** (add) | Adjust dwell timing. Exercise the workflow with this concrete starting case: Short and long press fixture. | Timing respects configured thresholds. | Short and long press fixture. | See S5 | None new |
| 6 | **Model configuration variants** (add) | Model configuration variants. Exercise the workflow with this concrete starting case: Two user-chosen accessibility profiles. | Each retains independent bindings. | Two user-chosen accessibility profiles. | See S6 | None new |
| 7 | **Recover a failed mapping change** (reliability) | Recover a failed mapping change. Exercise the workflow with this concrete starting case: An action becomes unreachable. | Rollback restores prior coverage. | An action becomes unreachable. | See S7 | None new |
| 8 | **Replay a recorded path** (add) | Replay a recorded path. Exercise the workflow with this concrete starting case: Original synthetic input trace. | Mapped event sequence is exactly reproducible. | Original synthetic input trace. | See S8 | None new |
| 9 | **Check host compatibility** (add) | Check host compatibility. Exercise the workflow with this concrete starting case: Mock device stream with unsupported action. | Unsupported binding remains visible. | Mock device stream with unsupported action. | See S9 | None new |
| 10 | **Export an input coverage proof** (add) | Export an input coverage proof. Exercise the workflow with this concrete starting case: Approved settings and missing features. | Independent verifier obtains same actions. | Approved settings and missing features. | See S10 | None new |

## Session plans

### S1 — Load required interactions (support)

**Turn-1 intent:** Load required interactions. Exercise the workflow with this concrete starting case: Six actions for an original demo.

**Fixtures:** Six actions for an original demo.

**Hidden checks:** Checklist preserves action identifiers.

### S2 — Map a single alternate input (add)

**Turn-1 intent:** Map a single alternate input. Exercise the workflow with this concrete starting case: Key replaced by a single switch.

**Fixtures:** Key replaced by a single switch.

**Hidden checks:** Required action fires once.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Load required interactions. | Earlier sample: Six actions for an original demo. Expected: Checklist preserves action identifiers. |

### S3 — Identify unassigned actions (add)

**Turn-1 intent:** Identify unassigned actions. Exercise the workflow with this concrete starting case: One action lacks any equivalent.

**Fixtures:** One action lacks any equivalent.

**Hidden checks:** Coverage report names it.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Map a single alternate input. | Earlier sample: Key replaced by a single switch. Expected: Required action fires once. |

### S4 — Compare chord assignments (add)

**Turn-1 intent:** Compare chord assignments. Exercise the workflow with this concrete starting case: Two chords share a component key.

**Fixtures:** Two chords share a component key.

**Hidden checks:** Conflict is flagged at correct context.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Identify unassigned actions. | Earlier sample: One action lacks any equivalent. Expected: Coverage report names it. |

### S5 — Adjust dwell timing (add)

**Turn-1 intent:** Adjust dwell timing. Exercise the workflow with this concrete starting case: Short and long press fixture.

**Fixtures:** Short and long press fixture.

**Hidden checks:** Timing respects configured thresholds.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Compare chord assignments. | Earlier sample: Two chords share a component key. Expected: Conflict is flagged at correct context. |

### S6 — Model configuration variants (add)

**Turn-1 intent:** Model configuration variants. Exercise the workflow with this concrete starting case: Two user-chosen accessibility profiles.

**Fixtures:** Two user-chosen accessibility profiles.

**Hidden checks:** Each retains independent bindings.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Adjust dwell timing. | Earlier sample: Short and long press fixture. Expected: Timing respects configured thresholds. |

### S7 — Recover a failed mapping change (reliability)

**Turn-1 intent:** Recover a failed mapping change. Exercise the workflow with this concrete starting case: An action becomes unreachable.

**Fixtures:** An action becomes unreachable.

**Hidden checks:** Rollback restores prior coverage.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Model configuration variants. | Earlier sample: Two user-chosen accessibility profiles. Expected: Each retains independent bindings. |

### S8 — Replay a recorded path (add)

**Turn-1 intent:** Replay a recorded path. Exercise the workflow with this concrete starting case: Original synthetic input trace.

**Fixtures:** Original synthetic input trace.

**Hidden checks:** Mapped event sequence is exactly reproducible.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Recover a failed mapping change. | Earlier sample: An action becomes unreachable. Expected: Rollback restores prior coverage. |

### S9 — Check host compatibility (add)

**Turn-1 intent:** Check host compatibility. Exercise the workflow with this concrete starting case: Mock device stream with unsupported action.

**Fixtures:** Mock device stream with unsupported action.

**Hidden checks:** Unsupported binding remains visible.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Replay a recorded path. | Earlier sample: Original synthetic input trace. Expected: Mapped event sequence is exactly reproducible. |

### S10 — Export an input coverage proof (add)

**Turn-1 intent:** Export an input coverage proof. Exercise the workflow with this concrete starting case: Approved settings and missing features.

**Fixtures:** Approved settings and missing features.

**Hidden checks:** Independent verifier obtains same actions.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Check host compatibility. | Earlier sample: Mock device stream with unsupported action. Expected: Unsupported binding remains visible. |

[Source idea](https://product-idea-shortlist.parichaymago.chatgpt.site/)
