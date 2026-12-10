# ranked-technical-decision-timeline-diff — Technical decision timeline diff

## Persona

Engineering lead who can test new behavior with saved examples and report what actually happened.

## Stack

- Language: Python
- Build: python3 -m compileall -q src
- Test: python3 -m unittest discover -s tests
- Marker: pyproject.toml
- Starter: a Python entry point and unittest smoke check. Use seeded input files and deterministic view snapshots in headless sessions. Stage a locally available desktop toolkit before GUI work.

## Product thinking

My role is engineering lead. I need to compare competing design revisions, open the supporting experiment, and find when an assumption became unsupported.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Create versioned proposals** (add) | Create versioned proposals. Exercise the workflow with this concrete starting case: Two deck versions and shared decision id. | Both remain independently readable. | Two deck versions and shared decision id. | From observed results | None new |
| 2 | **Attach source evidence** (add) | Attach source evidence. Exercise the workflow with this concrete starting case: A test report and code result. | Evidence links resolve. | A test report and code result. | See S2 | None new |
| 3 | **Compare assumptions** (add) | Compare assumptions. Exercise the workflow with this concrete starting case: One corrected premise and unchanged reason. | Changed premise is highlighted. | One corrected premise and unchanged reason. | See S3 | None new |
| 4 | **Track superseding decisions** (add) | Track superseding decisions. Exercise the workflow with this concrete starting case: Three approvals with one withdrawn. | Decision chronology records all states. | Three approvals with one withdrawn. | See S4 | None new |
| 5 | **Show affected conclusions** (add) | Show affected conclusions. Exercise the workflow with this concrete starting case: Two conclusions depending on one claim. | Both are marked after evidence changes. | Two conclusions depending on one claim. | See S5 | None new |
| 6 | **Reconcile concurrent edits** (add) | Reconcile concurrent edits. Exercise the workflow with this concrete starting case: Different updates to one alternative. | Both remain visible until review. | Different updates to one alternative. | See S6 | None new |
| 7 | **Persist unresolved items** (add) | Persist unresolved items. Exercise the workflow with this concrete starting case: One unanswered experiment question. | Question keeps its original evidence links. | One unanswered experiment question. | See S7 | None new |
| 8 | **Rebuild a past version** (add) | Rebuild a past version. Exercise the workflow with this concrete starting case: A revision preceding a changed decision. | Past evidence resolves to original snapshots. | A revision preceding a changed decision. | See S8 | None new |
| 9 | **Index large records** (optimise) | Index large records. Exercise the workflow with this concrete starting case: Seeded proposal history with notes. | Query results match linear scan. | Seeded proposal history with notes. | See S9 | None new |
| 10 | **Export a decision log** (add) | Export a decision log. Exercise the workflow with this concrete starting case: Cross-linked choices and later observations. | Portable links and chronological order hold. | Cross-linked choices and later observations. | See S10 | None new |

## Session plans

### S1 — Create versioned proposals (add)

**Turn-1 intent:** Create versioned proposals. Exercise the workflow with this concrete starting case: Two deck versions and shared decision id.

**Fixtures:** Two deck versions and shared decision id.

**Hidden checks:** Both remain independently readable.

### S2 — Attach source evidence (add)

**Turn-1 intent:** Attach source evidence. Exercise the workflow with this concrete starting case: A test report and code result.

**Fixtures:** A test report and code result.

**Hidden checks:** Evidence links resolve.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Create versioned proposals. | Earlier sample: Two deck versions and shared decision id. Expected: Both remain independently readable. |

### S3 — Compare assumptions (add)

**Turn-1 intent:** Compare assumptions. Exercise the workflow with this concrete starting case: One corrected premise and unchanged reason.

**Fixtures:** One corrected premise and unchanged reason.

**Hidden checks:** Changed premise is highlighted.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Attach source evidence. | Earlier sample: A test report and code result. Expected: Evidence links resolve. |

### S4 — Track superseding decisions (add)

**Turn-1 intent:** Track superseding decisions. Exercise the workflow with this concrete starting case: Three approvals with one withdrawn.

**Fixtures:** Three approvals with one withdrawn.

**Hidden checks:** Decision chronology records all states.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Compare assumptions. | Earlier sample: One corrected premise and unchanged reason. Expected: Changed premise is highlighted. |

### S5 — Show affected conclusions (add)

**Turn-1 intent:** Show affected conclusions. Exercise the workflow with this concrete starting case: Two conclusions depending on one claim.

**Fixtures:** Two conclusions depending on one claim.

**Hidden checks:** Both are marked after evidence changes.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Track superseding decisions. | Earlier sample: Three approvals with one withdrawn. Expected: Decision chronology records all states. |

### S6 — Reconcile concurrent edits (add)

**Turn-1 intent:** Reconcile concurrent edits. Exercise the workflow with this concrete starting case: Different updates to one alternative.

**Fixtures:** Different updates to one alternative.

**Hidden checks:** Both remain visible until review.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Show affected conclusions. | Earlier sample: Two conclusions depending on one claim. Expected: Both are marked after evidence changes. |

### S7 — Persist unresolved items (add)

**Turn-1 intent:** Persist unresolved items. Exercise the workflow with this concrete starting case: One unanswered experiment question.

**Fixtures:** One unanswered experiment question.

**Hidden checks:** Question keeps its original evidence links.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Reconcile concurrent edits. | Earlier sample: Different updates to one alternative. Expected: Both remain visible until review. |

### S8 — Rebuild a past version (add)

**Turn-1 intent:** Rebuild a past version. Exercise the workflow with this concrete starting case: A revision preceding a changed decision.

**Fixtures:** A revision preceding a changed decision.

**Hidden checks:** Past evidence resolves to original snapshots.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Persist unresolved items. | Earlier sample: One unanswered experiment question. Expected: Question keeps its original evidence links. |

### S9 — Index large records (optimise)

**Turn-1 intent:** Index large records. Exercise the workflow with this concrete starting case: Seeded proposal history with notes.

**Fixtures:** Seeded proposal history with notes.

**Hidden checks:** Query results match linear scan.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Rebuild a past version. | Earlier sample: A revision preceding a changed decision. Expected: Past evidence resolves to original snapshots. |

### S10 — Export a decision log (add)

**Turn-1 intent:** Export a decision log. Exercise the workflow with this concrete starting case: Cross-linked choices and later observations.

**Fixtures:** Cross-linked choices and later observations.

**Hidden checks:** Portable links and chronological order hold.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Index large records. | Earlier sample: Seeded proposal history with notes. Expected: Query results match linear scan. |

[Source idea](https://product-idea-shortlist.parichaymago.chatgpt.site/)
