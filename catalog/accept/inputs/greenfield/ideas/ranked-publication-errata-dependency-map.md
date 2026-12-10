# ranked-publication-errata-dependency-map — Publication errata dependency map

## Persona

Publishing coordinator who can test new behavior with saved examples and report what actually happened.

## Stack

- Language: Python
- Build: python3 -m compileall -q src
- Test: python3 -m unittest discover -s tests
- Marker: pyproject.toml
- Starter: a Python entry point and unittest smoke check. Serve only on loopback when needed. Test with local HTTP fixtures and deterministic document snapshots.

## Product thinking

My role is publishing coordinator. I need to approve a factual correction, inspect which editions and cross-references need updating, then verify the delivered replacement text.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Register issues across editions** (add) | Register issues across editions. Exercise the workflow with this concrete starting case: Three original releases with shared content. | Passage ids link versions. | Three original releases with shared content. | From observed results | None new |
| 2 | **Record a correction** (add) | Record a correction. Exercise the workflow with this concrete starting case: One admitted typo and corrected value. | Correction retains source and reason. | One admitted typo and corrected value. | See S2 | None new |
| 3 | **Find affected references** (add) | Find affected references. Exercise the workflow with this concrete starting case: Two editions cite the same number. | Both are flagged. | Two editions cite the same number. | See S3 | None new |
| 4 | **Distinguish unrelated repeats** (add) | Distinguish unrelated repeats. Exercise the workflow with this concrete starting case: Same words appear in other context. | Unrelated title stays unchanged. | Same words appear in other context. | See S4 | None new |
| 5 | **Track revised figures** (add) | Track revised figures. Exercise the workflow with this concrete starting case: One changed unit in caption and table. | Affected assets appear together. | One changed unit in caption and table. | See S5 | None new |
| 6 | **Review alternative wording** (add) | Review alternative wording. Exercise the workflow with this concrete starting case: Two proposed fixes on same citation. | Rationale and status remain separate. | Two proposed fixes on same citation. | See S6 | None new |
| 7 | **Mark a released correction** (add) | Mark a released correction. Exercise the workflow with this concrete starting case: Approved edition and remaining older copies. | Publication status differs by edition. | Approved edition and remaining older copies. | See S7 | None new |
| 8 | **Reconcile source changes** (add) | Reconcile source changes. Exercise the workflow with this concrete starting case: Source paragraph moved after approval. | Correction remains attached by passage id. | Source paragraph moved after approval. | See S8 | None new |
| 9 | **Batch an issue update** (add) | Batch an issue update. Exercise the workflow with this concrete starting case: Several fixes with overlapping references. | Each affected element appears once. | Several fixes with overlapping references. | See S9 | None new |
| 10 | **Export an errata register** (add) | Export an errata register. Exercise the workflow with this concrete starting case: Approved and outstanding corrections. | Report identifies actual edition status. | Approved and outstanding corrections. | See S10 | None new |

## Session plans

### S1 — Register issues across editions (add)

**Turn-1 intent:** Register issues across editions. Exercise the workflow with this concrete starting case: Three original releases with shared content.

**Fixtures:** Three original releases with shared content.

**Hidden checks:** Passage ids link versions.

### S2 — Record a correction (add)

**Turn-1 intent:** Record a correction. Exercise the workflow with this concrete starting case: One admitted typo and corrected value.

**Fixtures:** One admitted typo and corrected value.

**Hidden checks:** Correction retains source and reason.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Register issues across editions. | Earlier sample: Three original releases with shared content. Expected: Passage ids link versions. |

### S3 — Find affected references (add)

**Turn-1 intent:** Find affected references. Exercise the workflow with this concrete starting case: Two editions cite the same number.

**Fixtures:** Two editions cite the same number.

**Hidden checks:** Both are flagged.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Record a correction. | Earlier sample: One admitted typo and corrected value. Expected: Correction retains source and reason. |

### S4 — Distinguish unrelated repeats (add)

**Turn-1 intent:** Distinguish unrelated repeats. Exercise the workflow with this concrete starting case: Same words appear in other context.

**Fixtures:** Same words appear in other context.

**Hidden checks:** Unrelated title stays unchanged.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Find affected references. | Earlier sample: Two editions cite the same number. Expected: Both are flagged. |

### S5 — Track revised figures (add)

**Turn-1 intent:** Track revised figures. Exercise the workflow with this concrete starting case: One changed unit in caption and table.

**Fixtures:** One changed unit in caption and table.

**Hidden checks:** Affected assets appear together.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Distinguish unrelated repeats. | Earlier sample: Same words appear in other context. Expected: Unrelated title stays unchanged. |

### S6 — Review alternative wording (add)

**Turn-1 intent:** Review alternative wording. Exercise the workflow with this concrete starting case: Two proposed fixes on same citation.

**Fixtures:** Two proposed fixes on same citation.

**Hidden checks:** Rationale and status remain separate.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Track revised figures. | Earlier sample: One changed unit in caption and table. Expected: Affected assets appear together. |

### S7 — Mark a released correction (add)

**Turn-1 intent:** Mark a released correction. Exercise the workflow with this concrete starting case: Approved edition and remaining older copies.

**Fixtures:** Approved edition and remaining older copies.

**Hidden checks:** Publication status differs by edition.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Review alternative wording. | Earlier sample: Two proposed fixes on same citation. Expected: Rationale and status remain separate. |

### S8 — Reconcile source changes (add)

**Turn-1 intent:** Reconcile source changes. Exercise the workflow with this concrete starting case: Source paragraph moved after approval.

**Fixtures:** Source paragraph moved after approval.

**Hidden checks:** Correction remains attached by passage id.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Mark a released correction. | Earlier sample: Approved edition and remaining older copies. Expected: Publication status differs by edition. |

### S9 — Batch an issue update (add)

**Turn-1 intent:** Batch an issue update. Exercise the workflow with this concrete starting case: Several fixes with overlapping references.

**Fixtures:** Several fixes with overlapping references.

**Hidden checks:** Each affected element appears once.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Reconcile source changes. | Earlier sample: Source paragraph moved after approval. Expected: Correction remains attached by passage id. |

### S10 — Export an errata register (add)

**Turn-1 intent:** Export an errata register. Exercise the workflow with this concrete starting case: Approved and outstanding corrections.

**Fixtures:** Approved and outstanding corrections.

**Hidden checks:** Report identifies actual edition status.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Batch an issue update. | Earlier sample: Several fixes with overlapping references. Expected: Each affected element appears once. |

[Source idea](https://product-idea-shortlist.parichaymago.chatgpt.site/)
