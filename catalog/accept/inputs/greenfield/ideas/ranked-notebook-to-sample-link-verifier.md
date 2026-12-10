# ranked-notebook-to-sample-link-verifier — Notebook-to-sample link verifier

## Persona

Field collection technician who can test new behavior with saved examples and report what actually happened.

## Stack

- Language: TypeScript / Node.js
- Build: node --check src/main.ts
- Test: node --test
- Marker: package.json
- Starter: a Node.js package with a TypeScript entry point and a node:test smoke check. Build the mobile workflow in a local, mobile-sized browser interface. Use scripted viewport and interaction fixtures within the offline harness.

## Product thinking

My role is field collection technician. I need to link field labels to time-stamped notes, resolve uncertain associations in a later review, and export a verified collection register.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Create sample and note ids** (add) | Create sample and note ids. Exercise the workflow with this concrete starting case: Three mock sample packets and four notes. | Every record has stable identity. | Three mock sample packets and four notes. | From observed results | None new |
| 2 | **Link exact labels** (add) | Link exact labels. Exercise the workflow with this concrete starting case: Matching label and timestamp. | Reference links are reproducible. | Matching label and timestamp. | See S2 | None new |
| 3 | **Handle ambiguous labels** (support) | Handle ambiguous labels. Exercise the workflow with this concrete starting case: Two specimens share a partial code. | Both candidates remain in review. | Two specimens share a partial code. | See S3 | None new |
| 4 | **Capture on a disconnected device** (add) | Capture on a disconnected device. Exercise the workflow with this concrete starting case: Two observed notes near a clock reset. | Original times and device ids persist. | Two observed notes near a clock reset. | See S4 | None new |
| 5 | **Reconcile repeat observations** (add) | Reconcile repeat observations. Exercise the workflow with this concrete starting case: Duplicate note and a corrected field. | Corrected note remains traceable. | Duplicate note and a corrected field. | See S5 | None new |
| 6 | **Review a missing sample** (add) | Review a missing sample. Exercise the workflow with this concrete starting case: Expected label not present in returns. | Status differs from discarded sample. | Expected label not present in returns. | See S6 | None new |
| 7 | **Resolve time-zone variation** (add) | Resolve time-zone variation. Exercise the workflow with this concrete starting case: Two hours expressed under different offsets. | Comparison uses equivalent instants. | Two hours expressed under different offsets. | See S7 | None new |
| 8 | **Release a consented selection** (add) | Release a consented selection. Exercise the workflow with this concrete starting case: One anonymous note and one withheld record. | Only approved subset exports. | One anonymous note and one withheld record. | See S8 | None new |
| 9 | **Reopen an interrupted batch** (reliability) | Reopen an interrupted batch. Exercise the workflow with this concrete starting case: App restart mid-link review. | Saved decisions remain consistent. | App restart mid-link review. | See S9 | None new |
| 10 | **Export a collection register** (add) | Export a collection register. Exercise the workflow with this concrete starting case: Reviewed and unresolved associations. | Trace can rebuild links independently. | Reviewed and unresolved associations. | See S10 | None new |

## Session plans

### S1 — Create sample and note ids (add)

**Turn-1 intent:** Create sample and note ids. Exercise the workflow with this concrete starting case: Three mock sample packets and four notes.

**Fixtures:** Three mock sample packets and four notes.

**Hidden checks:** Every record has stable identity.

### S2 — Link exact labels (add)

**Turn-1 intent:** Link exact labels. Exercise the workflow with this concrete starting case: Matching label and timestamp.

**Fixtures:** Matching label and timestamp.

**Hidden checks:** Reference links are reproducible.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Create sample and note ids. | Earlier sample: Three mock sample packets and four notes. Expected: Every record has stable identity. |

### S3 — Handle ambiguous labels (support)

**Turn-1 intent:** Handle ambiguous labels. Exercise the workflow with this concrete starting case: Two specimens share a partial code.

**Fixtures:** Two specimens share a partial code.

**Hidden checks:** Both candidates remain in review.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Link exact labels. | Earlier sample: Matching label and timestamp. Expected: Reference links are reproducible. |

### S4 — Capture on a disconnected device (add)

**Turn-1 intent:** Capture on a disconnected device. Exercise the workflow with this concrete starting case: Two observed notes near a clock reset.

**Fixtures:** Two observed notes near a clock reset.

**Hidden checks:** Original times and device ids persist.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Handle ambiguous labels. | Earlier sample: Two specimens share a partial code. Expected: Both candidates remain in review. |

### S5 — Reconcile repeat observations (add)

**Turn-1 intent:** Reconcile repeat observations. Exercise the workflow with this concrete starting case: Duplicate note and a corrected field.

**Fixtures:** Duplicate note and a corrected field.

**Hidden checks:** Corrected note remains traceable.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Capture on a disconnected device. | Earlier sample: Two observed notes near a clock reset. Expected: Original times and device ids persist. |

### S6 — Review a missing sample (add)

**Turn-1 intent:** Review a missing sample. Exercise the workflow with this concrete starting case: Expected label not present in returns.

**Fixtures:** Expected label not present in returns.

**Hidden checks:** Status differs from discarded sample.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Reconcile repeat observations. | Earlier sample: Duplicate note and a corrected field. Expected: Corrected note remains traceable. |

### S7 — Resolve time-zone variation (add)

**Turn-1 intent:** Resolve time-zone variation. Exercise the workflow with this concrete starting case: Two hours expressed under different offsets.

**Fixtures:** Two hours expressed under different offsets.

**Hidden checks:** Comparison uses equivalent instants.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Review a missing sample. | Earlier sample: Expected label not present in returns. Expected: Status differs from discarded sample. |

### S8 — Release a consented selection (add)

**Turn-1 intent:** Release a consented selection. Exercise the workflow with this concrete starting case: One anonymous note and one withheld record.

**Fixtures:** One anonymous note and one withheld record.

**Hidden checks:** Only approved subset exports.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Resolve time-zone variation. | Earlier sample: Two hours expressed under different offsets. Expected: Comparison uses equivalent instants. |

### S9 — Reopen an interrupted batch (reliability)

**Turn-1 intent:** Reopen an interrupted batch. Exercise the workflow with this concrete starting case: App restart mid-link review.

**Fixtures:** App restart mid-link review.

**Hidden checks:** Saved decisions remain consistent.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Release a consented selection. | Earlier sample: One anonymous note and one withheld record. Expected: Only approved subset exports. |

### S10 — Export a collection register (add)

**Turn-1 intent:** Export a collection register. Exercise the workflow with this concrete starting case: Reviewed and unresolved associations.

**Fixtures:** Reviewed and unresolved associations.

**Hidden checks:** Trace can rebuild links independently.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Reopen an interrupted batch. | Earlier sample: App restart mid-link review. Expected: Saved decisions remain consistent. |

[Source idea](https://product-idea-shortlist.parichaymago.chatgpt.site/)
