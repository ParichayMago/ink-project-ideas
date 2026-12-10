# ranked-version-evidence-archive — Version evidence archive

## Persona

Quality records manager who can test new behavior with saved examples and report what actually happened.

## Stack

- Language: Python
- Build: python3 -m compileall -q src
- Test: python3 -m unittest discover -s tests
- Marker: pyproject.toml
- Starter: a Python entry point and unittest smoke check. Use seeded input files and deterministic view snapshots in headless sessions. Stage a locally available desktop toolkit before GUI work.

## Product thinking

My role is quality records manager. I need to choose a historical records revision, compare its approved statements and evidence, then recover the workflow used to authorize it.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Store a document revision** (add) | Store a document revision. Exercise the workflow with this concrete starting case: Baseline and one amended statement. | Both versions remain independently readable. | Baseline and one amended statement. | From observed results | None new |
| 2 | **Link evidence to claims** (add) | Link evidence to claims. Exercise the workflow with this concrete starting case: Two reports support different statements. | Links are scoped to specific versions. | Two reports support different statements. | See S2 | None new |
| 3 | **Compare an approved revision** (add) | Compare an approved revision. Exercise the workflow with this concrete starting case: One altered fact and one deleted quote. | Both changes point to sources. | One altered fact and one deleted quote. | See S3 | None new |
| 4 | **Track revocations** (add) | Track revocations. Exercise the workflow with this concrete starting case: Approval withdrawn after a newer version. | Historical states remain explicit. | Approval withdrawn after a newer version. | See S4 | None new |
| 5 | **Recover a previous version** (reliability) | Recover a previous version. Exercise the workflow with this concrete starting case: Two unrelated later changes. | Earlier content reconstructs exactly. | Two unrelated later changes. | See S5 | None new |
| 6 | **Flag missing evidence** (add) | Flag missing evidence. Exercise the workflow with this concrete starting case: One removed supporting report. | Current review shows missing support. | One removed supporting report. | See S6 | None new |
| 7 | **Review competing notes** (add) | Review competing notes. Exercise the workflow with this concrete starting case: Two different explanations for a change. | Each keeps its original author label. | Two different explanations for a change. | See S7 | None new |
| 8 | **Export a redacted audit** (add) | Export a redacted audit. Exercise the workflow with this concrete starting case: Synthetic private text in one source. | Permitted links and evidence remain intact. | Synthetic private text in one source. | See S8 | None new |
| 9 | **Reindex a large archive** (add) | Reindex a large archive. Exercise the workflow with this concrete starting case: One revised claim among many. | Search finds latest and historical context. | One revised claim among many. | See S9 | None new |
| 10 | **Verify portable evidence** (add) | Verify portable evidence. Exercise the workflow with this concrete starting case: Export opened without source system. | References and revision hashes resolve. | Export opened without source system. | See S10 | None new |

## Session plans

### S1 — Store a document revision (add)

**Turn-1 intent:** Store a document revision. Exercise the workflow with this concrete starting case: Baseline and one amended statement.

**Fixtures:** Baseline and one amended statement.

**Hidden checks:** Both versions remain independently readable.

### S2 — Link evidence to claims (add)

**Turn-1 intent:** Link evidence to claims. Exercise the workflow with this concrete starting case: Two reports support different statements.

**Fixtures:** Two reports support different statements.

**Hidden checks:** Links are scoped to specific versions.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Store a document revision. | Earlier sample: Baseline and one amended statement. Expected: Both versions remain independently readable. |

### S3 — Compare an approved revision (add)

**Turn-1 intent:** Compare an approved revision. Exercise the workflow with this concrete starting case: One altered fact and one deleted quote.

**Fixtures:** One altered fact and one deleted quote.

**Hidden checks:** Both changes point to sources.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Link evidence to claims. | Earlier sample: Two reports support different statements. Expected: Links are scoped to specific versions. |

### S4 — Track revocations (add)

**Turn-1 intent:** Track revocations. Exercise the workflow with this concrete starting case: Approval withdrawn after a newer version.

**Fixtures:** Approval withdrawn after a newer version.

**Hidden checks:** Historical states remain explicit.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Compare an approved revision. | Earlier sample: One altered fact and one deleted quote. Expected: Both changes point to sources. |

### S5 — Recover a previous version (reliability)

**Turn-1 intent:** Recover a previous version. Exercise the workflow with this concrete starting case: Two unrelated later changes.

**Fixtures:** Two unrelated later changes.

**Hidden checks:** Earlier content reconstructs exactly.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Track revocations. | Earlier sample: Approval withdrawn after a newer version. Expected: Historical states remain explicit. |

### S6 — Flag missing evidence (add)

**Turn-1 intent:** Flag missing evidence. Exercise the workflow with this concrete starting case: One removed supporting report.

**Fixtures:** One removed supporting report.

**Hidden checks:** Current review shows missing support.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Recover a previous version. | Earlier sample: Two unrelated later changes. Expected: Earlier content reconstructs exactly. |

### S7 — Review competing notes (add)

**Turn-1 intent:** Review competing notes. Exercise the workflow with this concrete starting case: Two different explanations for a change.

**Fixtures:** Two different explanations for a change.

**Hidden checks:** Each keeps its original author label.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Flag missing evidence. | Earlier sample: One removed supporting report. Expected: Current review shows missing support. |

### S8 — Export a redacted audit (add)

**Turn-1 intent:** Export a redacted audit. Exercise the workflow with this concrete starting case: Synthetic private text in one source.

**Fixtures:** Synthetic private text in one source.

**Hidden checks:** Permitted links and evidence remain intact.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Review competing notes. | Earlier sample: Two different explanations for a change. Expected: Each keeps its original author label. |

### S9 — Reindex a large archive (add)

**Turn-1 intent:** Reindex a large archive. Exercise the workflow with this concrete starting case: One revised claim among many.

**Fixtures:** One revised claim among many.

**Hidden checks:** Search finds latest and historical context.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Export a redacted audit. | Earlier sample: Synthetic private text in one source. Expected: Permitted links and evidence remain intact. |

### S10 — Verify portable evidence (add)

**Turn-1 intent:** Verify portable evidence. Exercise the workflow with this concrete starting case: Export opened without source system.

**Fixtures:** Export opened without source system.

**Hidden checks:** References and revision hashes resolve.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Reindex a large archive. | Earlier sample: One revised claim among many. Expected: Search finds latest and historical context. |

[Source idea](https://product-idea-shortlist.parichaymago.chatgpt.site/)
