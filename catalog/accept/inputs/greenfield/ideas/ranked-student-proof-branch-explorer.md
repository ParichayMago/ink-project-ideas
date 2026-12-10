# ranked-student-proof-branch-explorer — Student proof branch explorer

## Persona

Mathematics instructor who can test new behavior with saved examples and report what actually happened.

## Stack

- Language: Python
- Build: python3 -m compileall -q src
- Test: python3 -m unittest discover -s tests
- Marker: pyproject.toml
- Starter: a Python entry point and unittest smoke check. Use seeded input files and deterministic view snapshots in headless sessions. Stage a locally available desktop toolkit before GUI work.

## Product thinking

My role is mathematics instructor. I need to load a student proof example, explain the first unjustified step, and compare a corrected branch against the original.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Load an original proof tree** (support) | Load an original proof tree. Exercise the workflow with this concrete starting case: Four steps and a stated assumption. | Dependencies are preserved. | Four steps and a stated assumption. | From observed results | None new |
| 2 | **Mark an unjustified step** (add) | Mark an unjustified step. Exercise the workflow with this concrete starting case: Known missing inference. | First invalid step is identified. | Known missing inference. | See S2 | None new |
| 3 | **Explain dependency chain** (add) | Explain dependency chain. Exercise the workflow with this concrete starting case: Two facts needed by later step. | Both stated antecedents appear. | Two facts needed by later step. | See S3 | None new |
| 4 | **Insert a corrected branch** (add) | Insert a corrected branch. Exercise the workflow with this concrete starting case: Alternative lemma for same conclusion. | Proof validates under chosen rules. | Alternative lemma for same conclusion. | See S4 | None new |
| 5 | **Preserve the first attempt** (add) | Preserve the first attempt. Exercise the workflow with this concrete starting case: Later correction after earlier unrevised proof. | Original branch remains readable. | Later correction after earlier unrevised proof. | See S5 | None new |
| 6 | **Compare alternative assumptions** (add) | Compare alternative assumptions. Exercise the workflow with this concrete starting case: Two axiom sets with one disagreement. | Only dependent steps differ. | Two axiom sets with one disagreement. | See S6 | None new |
| 7 | **Find circular reasoning** (add) | Find circular reasoning. Exercise the workflow with this concrete starting case: A step depends on its own conclusion. | Cycle is reported with relevant nodes. | A step depends on its own conclusion. | See S7 | None new |
| 8 | **Filter by exercise level** (add) | Filter by exercise level. Exercise the workflow with this concrete starting case: Two proof styles with different allowed rules. | Report matches selected educational scope. | Two proof styles with different allowed rules. | See S8 | None new |
| 9 | **Track annotated feedback** (add) | Track annotated feedback. Exercise the workflow with this concrete starting case: One reviewed and one new observation. | Feedback follows correct version. | One reviewed and one new observation. | See S9 | None new |
| 10 | **Export a reasoning comparison** (add) | Export a reasoning comparison. Exercise the workflow with this concrete starting case: Successful and failed branches. | Independent checker obtains same validity statuses. | Successful and failed branches. | See S10 | None new |

## Session plans

### S1 — Load an original proof tree (support)

**Turn-1 intent:** Load an original proof tree. Exercise the workflow with this concrete starting case: Four steps and a stated assumption.

**Fixtures:** Four steps and a stated assumption.

**Hidden checks:** Dependencies are preserved.

### S2 — Mark an unjustified step (add)

**Turn-1 intent:** Mark an unjustified step. Exercise the workflow with this concrete starting case: Known missing inference.

**Fixtures:** Known missing inference.

**Hidden checks:** First invalid step is identified.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Load an original proof tree. | Earlier sample: Four steps and a stated assumption. Expected: Dependencies are preserved. |

### S3 — Explain dependency chain (add)

**Turn-1 intent:** Explain dependency chain. Exercise the workflow with this concrete starting case: Two facts needed by later step.

**Fixtures:** Two facts needed by later step.

**Hidden checks:** Both stated antecedents appear.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Mark an unjustified step. | Earlier sample: Known missing inference. Expected: First invalid step is identified. |

### S4 — Insert a corrected branch (add)

**Turn-1 intent:** Insert a corrected branch. Exercise the workflow with this concrete starting case: Alternative lemma for same conclusion.

**Fixtures:** Alternative lemma for same conclusion.

**Hidden checks:** Proof validates under chosen rules.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Explain dependency chain. | Earlier sample: Two facts needed by later step. Expected: Both stated antecedents appear. |

### S5 — Preserve the first attempt (add)

**Turn-1 intent:** Preserve the first attempt. Exercise the workflow with this concrete starting case: Later correction after earlier unrevised proof.

**Fixtures:** Later correction after earlier unrevised proof.

**Hidden checks:** Original branch remains readable.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Insert a corrected branch. | Earlier sample: Alternative lemma for same conclusion. Expected: Proof validates under chosen rules. |

### S6 — Compare alternative assumptions (add)

**Turn-1 intent:** Compare alternative assumptions. Exercise the workflow with this concrete starting case: Two axiom sets with one disagreement.

**Fixtures:** Two axiom sets with one disagreement.

**Hidden checks:** Only dependent steps differ.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Preserve the first attempt. | Earlier sample: Later correction after earlier unrevised proof. Expected: Original branch remains readable. |

### S7 — Find circular reasoning (add)

**Turn-1 intent:** Find circular reasoning. Exercise the workflow with this concrete starting case: A step depends on its own conclusion.

**Fixtures:** A step depends on its own conclusion.

**Hidden checks:** Cycle is reported with relevant nodes.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Compare alternative assumptions. | Earlier sample: Two axiom sets with one disagreement. Expected: Only dependent steps differ. |

### S8 — Filter by exercise level (add)

**Turn-1 intent:** Filter by exercise level. Exercise the workflow with this concrete starting case: Two proof styles with different allowed rules.

**Fixtures:** Two proof styles with different allowed rules.

**Hidden checks:** Report matches selected educational scope.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Find circular reasoning. | Earlier sample: A step depends on its own conclusion. Expected: Cycle is reported with relevant nodes. |

### S9 — Track annotated feedback (add)

**Turn-1 intent:** Track annotated feedback. Exercise the workflow with this concrete starting case: One reviewed and one new observation.

**Fixtures:** One reviewed and one new observation.

**Hidden checks:** Feedback follows correct version.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Filter by exercise level. | Earlier sample: Two proof styles with different allowed rules. Expected: Report matches selected educational scope. |

### S10 — Export a reasoning comparison (add)

**Turn-1 intent:** Export a reasoning comparison. Exercise the workflow with this concrete starting case: Successful and failed branches.

**Fixtures:** Successful and failed branches.

**Hidden checks:** Independent checker obtains same validity statuses.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Track annotated feedback. | Earlier sample: One reviewed and one new observation. Expected: Feedback follows correct version. |

[Source idea](https://product-idea-shortlist.parichaymago.chatgpt.site/)
