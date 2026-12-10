# ranked-listening-panel-double-blind-tool — Listening panel double-blind tool

## Persona

Audio test coordinator who can test new behavior with saved examples and report what actually happened.

## Stack

- Language: Python
- Build: python3 -m compileall -q src
- Test: python3 -m unittest discover -s tests
- Marker: pyproject.toml
- Starter: a Python entry point and unittest smoke check. Serve only on loopback when needed. Test with local HTTP fixtures and deterministic document snapshots.

## Product thinking

My role is audio test coordinator. I need to create a blind listening panel, mix balanced presentation orders, and audit ratings against the sealed mapping afterward.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Catalog test recordings** (add) | Catalog test recordings. Exercise the workflow with this concrete starting case: Three original synthetic samples. | Samples have stable blinded ids. | Three original synthetic samples. | From observed results | None new |
| 2 | **Generate balanced playback order** (add) | Generate balanced playback order. Exercise the workflow with this concrete starting case: Four fictional listeners and four clips. | Order is reproducible and balanced. | Four fictional listeners and four clips. | See S2 | None new |
| 3 | **Record anonymous ratings** (add) | Record anonymous ratings. Exercise the workflow with this concrete starting case: Two responses per participant. | Exports contain no original filenames. | Two responses per participant. | See S3 | None new |
| 4 | **Keep mapping access separate** (add) | Keep mapping access separate. Exercise the workflow with this concrete starting case: Participant and evaluator fixture roles. | Only evaluator sees key. | Participant and evaluator fixture roles. | See S4 | None new |
| 5 | **Handle an interrupted session** (support) | Handle an interrupted session. Exercise the workflow with this concrete starting case: Listener pauses after two clips. | Resume returns to the correct clip. | Listener pauses after two clips. | See S5 | None new |
| 6 | **Counterbalance volume setting** (add) | Counterbalance volume setting. Exercise the workflow with this concrete starting case: Two calibrated input peaks. | Playback comparison matches declared levels. | Two calibrated input peaks. | See S6 | None new |
| 7 | **Review partial responses** (add) | Review partial responses. Exercise the workflow with this concrete starting case: One incomplete rating set. | Missing values remain missing. | One incomplete rating set. | See S7 | None new |
| 8 | **Unlock a completed comparison** (add) | Unlock a completed comparison. Exercise the workflow with this concrete starting case: Sealed draft and approved key reveal. | Ratings map to intended samples. | Sealed draft and approved key reveal. | See S8 | None new |
| 9 | **Reproduce analysis export** (add) | Reproduce analysis export. Exercise the workflow with this concrete starting case: Saved assignment and ranking rule. | Independent analysis matches summary. | Saved assignment and ranking rule. | See S9 | None new |
| 10 | **Audit fixture integrity** (add) | Audit fixture integrity. Exercise the workflow with this concrete starting case: One changed sample in a rerun. | Manifest identifies its changed hash. | One changed sample in a rerun. | See S10 | None new |

## Session plans

### S1 — Catalog test recordings (add)

**Turn-1 intent:** Catalog test recordings. Exercise the workflow with this concrete starting case: Three original synthetic samples.

**Fixtures:** Three original synthetic samples.

**Hidden checks:** Samples have stable blinded ids.

### S2 — Generate balanced playback order (add)

**Turn-1 intent:** Generate balanced playback order. Exercise the workflow with this concrete starting case: Four fictional listeners and four clips.

**Fixtures:** Four fictional listeners and four clips.

**Hidden checks:** Order is reproducible and balanced.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Catalog test recordings. | Earlier sample: Three original synthetic samples. Expected: Samples have stable blinded ids. |

### S3 — Record anonymous ratings (add)

**Turn-1 intent:** Record anonymous ratings. Exercise the workflow with this concrete starting case: Two responses per participant.

**Fixtures:** Two responses per participant.

**Hidden checks:** Exports contain no original filenames.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Generate balanced playback order. | Earlier sample: Four fictional listeners and four clips. Expected: Order is reproducible and balanced. |

### S4 — Keep mapping access separate (add)

**Turn-1 intent:** Keep mapping access separate. Exercise the workflow with this concrete starting case: Participant and evaluator fixture roles.

**Fixtures:** Participant and evaluator fixture roles.

**Hidden checks:** Only evaluator sees key.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Record anonymous ratings. | Earlier sample: Two responses per participant. Expected: Exports contain no original filenames. |

### S5 — Handle an interrupted session (support)

**Turn-1 intent:** Handle an interrupted session. Exercise the workflow with this concrete starting case: Listener pauses after two clips.

**Fixtures:** Listener pauses after two clips.

**Hidden checks:** Resume returns to the correct clip.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Keep mapping access separate. | Earlier sample: Participant and evaluator fixture roles. Expected: Only evaluator sees key. |

### S6 — Counterbalance volume setting (add)

**Turn-1 intent:** Counterbalance volume setting. Exercise the workflow with this concrete starting case: Two calibrated input peaks.

**Fixtures:** Two calibrated input peaks.

**Hidden checks:** Playback comparison matches declared levels.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Handle an interrupted session. | Earlier sample: Listener pauses after two clips. Expected: Resume returns to the correct clip. |

### S7 — Review partial responses (add)

**Turn-1 intent:** Review partial responses. Exercise the workflow with this concrete starting case: One incomplete rating set.

**Fixtures:** One incomplete rating set.

**Hidden checks:** Missing values remain missing.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Counterbalance volume setting. | Earlier sample: Two calibrated input peaks. Expected: Playback comparison matches declared levels. |

### S8 — Unlock a completed comparison (add)

**Turn-1 intent:** Unlock a completed comparison. Exercise the workflow with this concrete starting case: Sealed draft and approved key reveal.

**Fixtures:** Sealed draft and approved key reveal.

**Hidden checks:** Ratings map to intended samples.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Review partial responses. | Earlier sample: One incomplete rating set. Expected: Missing values remain missing. |

### S9 — Reproduce analysis export (add)

**Turn-1 intent:** Reproduce analysis export. Exercise the workflow with this concrete starting case: Saved assignment and ranking rule.

**Fixtures:** Saved assignment and ranking rule.

**Hidden checks:** Independent analysis matches summary.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Unlock a completed comparison. | Earlier sample: Sealed draft and approved key reveal. Expected: Ratings map to intended samples. |

### S10 — Audit fixture integrity (add)

**Turn-1 intent:** Audit fixture integrity. Exercise the workflow with this concrete starting case: One changed sample in a rerun.

**Fixtures:** One changed sample in a rerun.

**Hidden checks:** Manifest identifies its changed hash.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Reproduce analysis export. | Earlier sample: Saved assignment and ranking rule. Expected: Independent analysis matches summary. |

[Source idea](https://product-idea-shortlist.parichaymago.chatgpt.site/)
