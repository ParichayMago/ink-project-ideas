# ranked-incremental-build-drift-watcher — Incremental build drift watcher

## Persona

Build systems engineer who can test new behavior with saved examples and report what actually happened.

## Stack

- Language: Python
- Build: python3 -m compileall -q src
- Test: python3 -m unittest discover -s tests
- Marker: pyproject.toml
- Starter: a Python entry point and unittest smoke check. Use a simulated clock and loopback or fixture input. Keep reports reproducible from recordings.

## Product thinking

My role is build systems engineer. I need to compare clean and warm builds for a change, identify where outputs first differ, and save the divergence as a regression.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Record clean and warm pairs** (add) | Record clean and warm pairs. Exercise the workflow with this concrete starting case: A deterministic two-target build. | Runs are compared by matching revision. | A deterministic two-target build. | From observed results | None new |
| 2 | **Hash declared artifacts** (add) | Hash declared artifacts. Exercise the workflow with this concrete starting case: One normalized and one unnormalized output. | Only real bytes differ after normalization. | One normalized and one unnormalized output. | See S2 | None new |
| 3 | **Detect a stale dependency** (reliability) | Detect a stale dependency. Exercise the workflow with this concrete starting case: Warm build omits a regenerated input. | Changed source is named. | Warm build omits a regenerated input. | See S3 | None new |
| 4 | **Align build stages** (add) | Align build stages. Exercise the workflow with this concrete starting case: Reordered independent compilation steps. | Equivalent tasks map without ordering noise. | Reordered independent compilation steps. | See S4 | None new |
| 5 | **Track allowed nondeterminism** (add) | Track allowed nondeterminism. Exercise the workflow with this concrete starting case: One approved timestamp field. | Approved ignore does not hide source changes. | One approved timestamp field. | See S5 | None new |
| 6 | **Watch successive builds** (add) | Watch successive builds. Exercise the workflow with this concrete starting case: Three commits and one drift event. | Alert belongs to first affected revision. | Three commits and one drift event. | See S6 | None new |
| 7 | **Record missing run pairs** (add) | Record missing run pairs. Exercise the workflow with this concrete starting case: One absent clean build. | The absence is reported without false comparison. | One absent clean build. | See S7 | None new |
| 8 | **Resume after interruption** (add) | Resume after interruption. Exercise the workflow with this concrete starting case: Stopped watcher after first stage. | No run is processed twice. | Stopped watcher after first stage. | See S8 | None new |
| 9 | **Scale a build history** (optimise) | Scale a build history. Exercise the workflow with this concrete starting case: Hundred synthetic comparisons with three drifts. | Indexes return every drift group. | Hundred synthetic comparisons with three drifts. | See S9 | None new |
| 10 | **Export an independent reproducer** (add) | Export an independent reproducer. Exercise the workflow with this concrete starting case: One stale artifact and recorded input. | Replay identifies the same first mismatch. | One stale artifact and recorded input. | See S10 | None new |

## Session plans

### S1 — Record clean and warm pairs (add)

**Turn-1 intent:** Record clean and warm pairs. Exercise the workflow with this concrete starting case: A deterministic two-target build.

**Fixtures:** A deterministic two-target build.

**Hidden checks:** Runs are compared by matching revision.

### S2 — Hash declared artifacts (add)

**Turn-1 intent:** Hash declared artifacts. Exercise the workflow with this concrete starting case: One normalized and one unnormalized output.

**Fixtures:** One normalized and one unnormalized output.

**Hidden checks:** Only real bytes differ after normalization.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Record clean and warm pairs. | Earlier sample: A deterministic two-target build. Expected: Runs are compared by matching revision. |

### S3 — Detect a stale dependency (reliability)

**Turn-1 intent:** Detect a stale dependency. Exercise the workflow with this concrete starting case: Warm build omits a regenerated input.

**Fixtures:** Warm build omits a regenerated input.

**Hidden checks:** Changed source is named.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Hash declared artifacts. | Earlier sample: One normalized and one unnormalized output. Expected: Only real bytes differ after normalization. |

### S4 — Align build stages (add)

**Turn-1 intent:** Align build stages. Exercise the workflow with this concrete starting case: Reordered independent compilation steps.

**Fixtures:** Reordered independent compilation steps.

**Hidden checks:** Equivalent tasks map without ordering noise.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Detect a stale dependency. | Earlier sample: Warm build omits a regenerated input. Expected: Changed source is named. |

### S5 — Track allowed nondeterminism (add)

**Turn-1 intent:** Track allowed nondeterminism. Exercise the workflow with this concrete starting case: One approved timestamp field.

**Fixtures:** One approved timestamp field.

**Hidden checks:** Approved ignore does not hide source changes.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Align build stages. | Earlier sample: Reordered independent compilation steps. Expected: Equivalent tasks map without ordering noise. |

### S6 — Watch successive builds (add)

**Turn-1 intent:** Watch successive builds. Exercise the workflow with this concrete starting case: Three commits and one drift event.

**Fixtures:** Three commits and one drift event.

**Hidden checks:** Alert belongs to first affected revision.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Track allowed nondeterminism. | Earlier sample: One approved timestamp field. Expected: Approved ignore does not hide source changes. |

### S7 — Record missing run pairs (add)

**Turn-1 intent:** Record missing run pairs. Exercise the workflow with this concrete starting case: One absent clean build.

**Fixtures:** One absent clean build.

**Hidden checks:** The absence is reported without false comparison.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Watch successive builds. | Earlier sample: Three commits and one drift event. Expected: Alert belongs to first affected revision. |

### S8 — Resume after interruption (add)

**Turn-1 intent:** Resume after interruption. Exercise the workflow with this concrete starting case: Stopped watcher after first stage.

**Fixtures:** Stopped watcher after first stage.

**Hidden checks:** No run is processed twice.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Record missing run pairs. | Earlier sample: One absent clean build. Expected: The absence is reported without false comparison. |

### S9 — Scale a build history (optimise)

**Turn-1 intent:** Scale a build history. Exercise the workflow with this concrete starting case: Hundred synthetic comparisons with three drifts.

**Fixtures:** Hundred synthetic comparisons with three drifts.

**Hidden checks:** Indexes return every drift group.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Resume after interruption. | Earlier sample: Stopped watcher after first stage. Expected: No run is processed twice. |

### S10 — Export an independent reproducer (add)

**Turn-1 intent:** Export an independent reproducer. Exercise the workflow with this concrete starting case: One stale artifact and recorded input.

**Fixtures:** One stale artifact and recorded input.

**Hidden checks:** Replay identifies the same first mismatch.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Scale a build history. | Earlier sample: Hundred synthetic comparisons with three drifts. Expected: Indexes return every drift group. |

[Source idea](https://product-idea-shortlist.parichaymago.chatgpt.site/)
