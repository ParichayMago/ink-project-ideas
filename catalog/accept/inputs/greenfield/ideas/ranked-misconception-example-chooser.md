# ranked-misconception-example-chooser — Misconception example chooser

## Persona

Curriculum designer who can test new behavior with saved examples and report what actually happened.

## Stack

- Language: Python
- Build: python3 -m compileall -q src
- Test: python3 -m unittest discover -s tests
- Marker: pyproject.toml
- Starter: a Python entry point and unittest smoke check. Serve only on loopback when needed. Test with local HTTP fixtures and deterministic document snapshots.

## Product thinking

My role is curriculum designer. I need to choose a misconception to test, assign a contrastive exercise, and inspect which answers distinguish the underlying misunderstandings.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Define reasoning categories** (add) | Define reasoning categories. Exercise the workflow with this concrete starting case: Two original misunderstandings and correct rule. | Cases retain explicit assumptions. | Two original misunderstandings and correct rule. | From observed results | None new |
| 2 | **Import candidate exercises** (support) | Import candidate exercises. Exercise the workflow with this concrete starting case: Four generated questions. | Each has a known expected answer. | Four generated questions. | See S2 | None new |
| 3 | **Find distinguishing examples** (add) | Find distinguishing examples. Exercise the workflow with this concrete starting case: One problem separating both rules. | Predicted answers actually differ. | One problem separating both rules. | See S3 | None new |
| 4 | **Filter difficulty** (add) | Filter difficulty. Exercise the workflow with this concrete starting case: Examples requiring different reasoning steps. | Selected set respects known prerequisites. | Examples requiring different reasoning steps. | See S4 | None new |
| 5 | **Detect ambiguous questions** (reliability) | Detect ambiguous questions. Exercise the workflow with this concrete starting case: One question where both explanations fit. | Ambiguity is shown to teacher. | One question where both explanations fit. | See S5 | None new |
| 6 | **Compare alternate wording** (add) | Compare alternate wording. Exercise the workflow with this concrete starting case: Two equivalent task wordings. | Inferred misconception remains unchanged. | Two equivalent task wordings. | See S6 | None new |
| 7 | **Review custom examples** (add) | Review custom examples. Exercise the workflow with this concrete starting case: One invalid answer key. | Explanatory check names mismatch. | One invalid answer key. | See S7 | None new |
| 8 | **Store revisioned diagnostics** (add) | Store revisioned diagnostics. Exercise the workflow with this concrete starting case: Two corrected rules and prior version. | Historical tests stay reproducible. | Two corrected rules and prior version. | See S8 | None new |
| 9 | **Run full exercise sweep** (add) | Run full exercise sweep. Exercise the workflow with this concrete starting case: Seeded exercises with known rare cases. | Every selected item remains valid. | Seeded exercises with known rare cases. | See S9 | None new |
| 10 | **Export a teaching set** (add) | Export a teaching set. Exercise the workflow with this concrete starting case: Chosen questions with independent answers. | Companion proof reproduces classification. | Chosen questions with independent answers. | See S10 | None new |

## Session plans

### S1 — Define reasoning categories (add)

**Turn-1 intent:** Define reasoning categories. Exercise the workflow with this concrete starting case: Two original misunderstandings and correct rule.

**Fixtures:** Two original misunderstandings and correct rule.

**Hidden checks:** Cases retain explicit assumptions.

### S2 — Import candidate exercises (support)

**Turn-1 intent:** Import candidate exercises. Exercise the workflow with this concrete starting case: Four generated questions.

**Fixtures:** Four generated questions.

**Hidden checks:** Each has a known expected answer.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Define reasoning categories. | Earlier sample: Two original misunderstandings and correct rule. Expected: Cases retain explicit assumptions. |

### S3 — Find distinguishing examples (add)

**Turn-1 intent:** Find distinguishing examples. Exercise the workflow with this concrete starting case: One problem separating both rules.

**Fixtures:** One problem separating both rules.

**Hidden checks:** Predicted answers actually differ.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Import candidate exercises. | Earlier sample: Four generated questions. Expected: Each has a known expected answer. |

### S4 — Filter difficulty (add)

**Turn-1 intent:** Filter difficulty. Exercise the workflow with this concrete starting case: Examples requiring different reasoning steps.

**Fixtures:** Examples requiring different reasoning steps.

**Hidden checks:** Selected set respects known prerequisites.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Find distinguishing examples. | Earlier sample: One problem separating both rules. Expected: Predicted answers actually differ. |

### S5 — Detect ambiguous questions (reliability)

**Turn-1 intent:** Detect ambiguous questions. Exercise the workflow with this concrete starting case: One question where both explanations fit.

**Fixtures:** One question where both explanations fit.

**Hidden checks:** Ambiguity is shown to teacher.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Filter difficulty. | Earlier sample: Examples requiring different reasoning steps. Expected: Selected set respects known prerequisites. |

### S6 — Compare alternate wording (add)

**Turn-1 intent:** Compare alternate wording. Exercise the workflow with this concrete starting case: Two equivalent task wordings.

**Fixtures:** Two equivalent task wordings.

**Hidden checks:** Inferred misconception remains unchanged.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Detect ambiguous questions. | Earlier sample: One question where both explanations fit. Expected: Ambiguity is shown to teacher. |

### S7 — Review custom examples (add)

**Turn-1 intent:** Review custom examples. Exercise the workflow with this concrete starting case: One invalid answer key.

**Fixtures:** One invalid answer key.

**Hidden checks:** Explanatory check names mismatch.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Compare alternate wording. | Earlier sample: Two equivalent task wordings. Expected: Inferred misconception remains unchanged. |

### S8 — Store revisioned diagnostics (add)

**Turn-1 intent:** Store revisioned diagnostics. Exercise the workflow with this concrete starting case: Two corrected rules and prior version.

**Fixtures:** Two corrected rules and prior version.

**Hidden checks:** Historical tests stay reproducible.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Review custom examples. | Earlier sample: One invalid answer key. Expected: Explanatory check names mismatch. |

### S9 — Run full exercise sweep (add)

**Turn-1 intent:** Run full exercise sweep. Exercise the workflow with this concrete starting case: Seeded exercises with known rare cases.

**Fixtures:** Seeded exercises with known rare cases.

**Hidden checks:** Every selected item remains valid.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Store revisioned diagnostics. | Earlier sample: Two corrected rules and prior version. Expected: Historical tests stay reproducible. |

### S10 — Export a teaching set (add)

**Turn-1 intent:** Export a teaching set. Exercise the workflow with this concrete starting case: Chosen questions with independent answers.

**Fixtures:** Chosen questions with independent answers.

**Hidden checks:** Companion proof reproduces classification.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Run full exercise sweep. | Earlier sample: Seeded exercises with known rare cases. Expected: Every selected item remains valid. |

[Source idea](https://product-idea-shortlist.parichaymago.chatgpt.site/)
