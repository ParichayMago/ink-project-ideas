# ranked-ui-interaction-trace-scrubber — UI interaction trace scrubber

## Persona

UI performance engineer who can test new behavior with saved examples and report what actually happened.

## Stack

- Language: Python
- Build: python3 -m compileall -q src
- Test: python3 -m unittest discover -s tests
- Marker: pyproject.toml
- Starter: a Python entry point and unittest smoke check. Use seeded input files and deterministic view snapshots in headless sessions. Stage a locally available desktop toolkit before GUI work.

## Product thinking

My role is ui performance engineer. I need to scrub a slow UI interaction by frame, connect input and screen-reader events to paint, and export the smallest reproducer.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Read a synthetic UI trace** (support) | Read a synthetic UI trace. Exercise the workflow with this concrete starting case: Key input and two paint events. | Event order matches timestamps. | Key input and two paint events. | From observed results | None new |
| 2 | **Align accessibility events** (add) | Align accessibility events. Exercise the workflow with this concrete starting case: Two announcements after focus change. | Each stays tied to the correct interaction. | Two announcements after focus change. | See S2 | None new |
| 3 | **Scrub across frames** (add) | Scrub across frames. Exercise the workflow with this concrete starting case: Three frames with a dropped update. | Selected view shows exact frame state. | Three frames with a dropped update. | See S3 | None new |
| 4 | **Select a slow interaction** (add) | Select a slow interaction. Exercise the workflow with this concrete starting case: One slow layout with unchanged other frames. | Report isolates its critical span. | One slow layout with unchanged other frames. | See S4 | None new |
| 5 | **Compare two versions** (add) | Compare two versions. Exercise the workflow with this concrete starting case: Two traces with one shifted paint. | Difference points to the changed stage. | Two traces with one shifted paint. | See S5 | None new |
| 6 | **Handle incomplete recordings** (support) | Handle incomplete recordings. Exercise the workflow with this concrete starting case: Frame without expected accessibility event. | Missing event is marked separately. | Frame without expected accessibility event. | See S6 | None new |
| 7 | **Filter sensitive annotations** (add) | Filter sensitive annotations. Exercise the workflow with this concrete starting case: Synthetic private text field. | Export redacts value and retains timings. | Synthetic private text field. | See S7 | None new |
| 8 | **Reduce a reproducer** (add) | Reduce a reproducer. Exercise the workflow with this concrete starting case: A long trace with one slow component. | Reduced trace preserves the slowdown. | A long trace with one slow component. | See S8 | None new |
| 9 | **Index a multi-window capture** (optimise) | Index a multi-window capture. Exercise the workflow with this concrete starting case: Three windows sharing event ids. | Windows remain isolated. | Three windows sharing event ids. | See S9 | None new |
| 10 | **Export a replay case** (add) | Export a replay case. Exercise the workflow with this concrete starting case: Slow input and verified comparison. | Independent viewer reconstructs same timing. | Slow input and verified comparison. | See S10 | None new |

## Session plans

### S1 — Read a synthetic UI trace (support)

**Turn-1 intent:** Read a synthetic UI trace. Exercise the workflow with this concrete starting case: Key input and two paint events.

**Fixtures:** Key input and two paint events.

**Hidden checks:** Event order matches timestamps.

### S2 — Align accessibility events (add)

**Turn-1 intent:** Align accessibility events. Exercise the workflow with this concrete starting case: Two announcements after focus change.

**Fixtures:** Two announcements after focus change.

**Hidden checks:** Each stays tied to the correct interaction.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Read a synthetic UI trace. | Earlier sample: Key input and two paint events. Expected: Event order matches timestamps. |

### S3 — Scrub across frames (add)

**Turn-1 intent:** Scrub across frames. Exercise the workflow with this concrete starting case: Three frames with a dropped update.

**Fixtures:** Three frames with a dropped update.

**Hidden checks:** Selected view shows exact frame state.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Align accessibility events. | Earlier sample: Two announcements after focus change. Expected: Each stays tied to the correct interaction. |

### S4 — Select a slow interaction (add)

**Turn-1 intent:** Select a slow interaction. Exercise the workflow with this concrete starting case: One slow layout with unchanged other frames.

**Fixtures:** One slow layout with unchanged other frames.

**Hidden checks:** Report isolates its critical span.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Scrub across frames. | Earlier sample: Three frames with a dropped update. Expected: Selected view shows exact frame state. |

### S5 — Compare two versions (add)

**Turn-1 intent:** Compare two versions. Exercise the workflow with this concrete starting case: Two traces with one shifted paint.

**Fixtures:** Two traces with one shifted paint.

**Hidden checks:** Difference points to the changed stage.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Select a slow interaction. | Earlier sample: One slow layout with unchanged other frames. Expected: Report isolates its critical span. |

### S6 — Handle incomplete recordings (support)

**Turn-1 intent:** Handle incomplete recordings. Exercise the workflow with this concrete starting case: Frame without expected accessibility event.

**Fixtures:** Frame without expected accessibility event.

**Hidden checks:** Missing event is marked separately.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Compare two versions. | Earlier sample: Two traces with one shifted paint. Expected: Difference points to the changed stage. |

### S7 — Filter sensitive annotations (add)

**Turn-1 intent:** Filter sensitive annotations. Exercise the workflow with this concrete starting case: Synthetic private text field.

**Fixtures:** Synthetic private text field.

**Hidden checks:** Export redacts value and retains timings.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Handle incomplete recordings. | Earlier sample: Frame without expected accessibility event. Expected: Missing event is marked separately. |

### S8 — Reduce a reproducer (add)

**Turn-1 intent:** Reduce a reproducer. Exercise the workflow with this concrete starting case: A long trace with one slow component.

**Fixtures:** A long trace with one slow component.

**Hidden checks:** Reduced trace preserves the slowdown.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Filter sensitive annotations. | Earlier sample: Synthetic private text field. Expected: Export redacts value and retains timings. |

### S9 — Index a multi-window capture (optimise)

**Turn-1 intent:** Index a multi-window capture. Exercise the workflow with this concrete starting case: Three windows sharing event ids.

**Fixtures:** Three windows sharing event ids.

**Hidden checks:** Windows remain isolated.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Reduce a reproducer. | Earlier sample: A long trace with one slow component. Expected: Reduced trace preserves the slowdown. |

### S10 — Export a replay case (add)

**Turn-1 intent:** Export a replay case. Exercise the workflow with this concrete starting case: Slow input and verified comparison.

**Fixtures:** Slow input and verified comparison.

**Hidden checks:** Independent viewer reconstructs same timing.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Index a multi-window capture. | Earlier sample: Three windows sharing event ids. Expected: Windows remain isolated. |

[Source idea](https://product-idea-shortlist.parichaymago.chatgpt.site/)
