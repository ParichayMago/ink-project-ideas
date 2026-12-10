# ranked-offline-co-edit-merge-preview — Offline co-edit merge preview

## Persona

Mobile collaboration designer who can test new behavior with saved examples and report what actually happened.

## Stack

- Language: TypeScript / Node.js
- Build: node --check src/main.ts
- Test: node --test
- Marker: package.json
- Starter: a Node.js package with a TypeScript entry point and a node:test smoke check. Build the mobile workflow in a local, mobile-sized browser interface. Use scripted viewport and interaction fixtures within the offline harness.

## Product thinking

My role is mobile collaboration designer. I need to edit a shared checklist offline on two phones, reconnect, review conflicting updates, and verify common tasks keep their confirmations.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Create a shared checklist** (add) | Create a shared checklist. Exercise the workflow with this concrete starting case: Three synthetic tasks and two device ids. | Both devices load same starting state. | Three synthetic tasks and two device ids. | From observed results | None new |
| 2 | **Record independent edits** (add) | Record independent edits. Exercise the workflow with this concrete starting case: Offline completion of different tasks. | Both changes survive merge. | Offline completion of different tasks. | See S2 | None new |
| 3 | **Show concurrent conflict** (add) | Show concurrent conflict. Exercise the workflow with this concrete starting case: Two revisions of one task label. | Conflict is explicitly reviewable. | Two revisions of one task label. | See S3 | None new |
| 4 | **Preserve independent confirmations** (add) | Preserve independent confirmations. Exercise the workflow with this concrete starting case: One changed label on a completed task. | Confirmed action is retained. | One changed label on a completed task. | See S4 | None new |
| 5 | **Handle deletion and update** (support) | Handle deletion and update. Exercise the workflow with this concrete starting case: One device removes item while other edits. | Both operations are visible to reviewer. | One device removes item while other edits. | See S5 | None new |
| 6 | **Reorder without losing notes** (add) | Reorder without losing notes. Exercise the workflow with this concrete starting case: Two tasks moved after conflict resolution. | Stable ids retain annotations. | Two tasks moved after conflict resolution. | See S6 | None new |
| 7 | **Retry repeated synchronization** (reliability) | Retry repeated synchronization. Exercise the workflow with this concrete starting case: Duplicated operation events. | Merge result stays idempotent. | Duplicated operation events. | See S7 | None new |
| 8 | **Restore from interrupted sync** (reliability) | Restore from interrupted sync. Exercise the workflow with this concrete starting case: A partial transfer before shutdown. | Resumption does not duplicate tasks. | A partial transfer before shutdown. | See S8 | None new |
| 9 | **Compare saved histories** (add) | Compare saved histories. Exercise the workflow with this concrete starting case: Two reviewed merge resolutions. | Both replay from same baseline. | Two reviewed merge resolutions. | See S9 | None new |
| 10 | **Export an agreed checklist** (add) | Export an agreed checklist. Exercise the workflow with this concrete starting case: Approved version with retained audit. | Fresh devices reproduce exact state. | Approved version with retained audit. | See S10 | None new |

## Session plans

### S1 — Create a shared checklist (add)

**Turn-1 intent:** Create a shared checklist. Exercise the workflow with this concrete starting case: Three synthetic tasks and two device ids.

**Fixtures:** Three synthetic tasks and two device ids.

**Hidden checks:** Both devices load same starting state.

### S2 — Record independent edits (add)

**Turn-1 intent:** Record independent edits. Exercise the workflow with this concrete starting case: Offline completion of different tasks.

**Fixtures:** Offline completion of different tasks.

**Hidden checks:** Both changes survive merge.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Create a shared checklist. | Earlier sample: Three synthetic tasks and two device ids. Expected: Both devices load same starting state. |

### S3 — Show concurrent conflict (add)

**Turn-1 intent:** Show concurrent conflict. Exercise the workflow with this concrete starting case: Two revisions of one task label.

**Fixtures:** Two revisions of one task label.

**Hidden checks:** Conflict is explicitly reviewable.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Record independent edits. | Earlier sample: Offline completion of different tasks. Expected: Both changes survive merge. |

### S4 — Preserve independent confirmations (add)

**Turn-1 intent:** Preserve independent confirmations. Exercise the workflow with this concrete starting case: One changed label on a completed task.

**Fixtures:** One changed label on a completed task.

**Hidden checks:** Confirmed action is retained.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Show concurrent conflict. | Earlier sample: Two revisions of one task label. Expected: Conflict is explicitly reviewable. |

### S5 — Handle deletion and update (support)

**Turn-1 intent:** Handle deletion and update. Exercise the workflow with this concrete starting case: One device removes item while other edits.

**Fixtures:** One device removes item while other edits.

**Hidden checks:** Both operations are visible to reviewer.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Preserve independent confirmations. | Earlier sample: One changed label on a completed task. Expected: Confirmed action is retained. |

### S6 — Reorder without losing notes (add)

**Turn-1 intent:** Reorder without losing notes. Exercise the workflow with this concrete starting case: Two tasks moved after conflict resolution.

**Fixtures:** Two tasks moved after conflict resolution.

**Hidden checks:** Stable ids retain annotations.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Handle deletion and update. | Earlier sample: One device removes item while other edits. Expected: Both operations are visible to reviewer. |

### S7 — Retry repeated synchronization (reliability)

**Turn-1 intent:** Retry repeated synchronization. Exercise the workflow with this concrete starting case: Duplicated operation events.

**Fixtures:** Duplicated operation events.

**Hidden checks:** Merge result stays idempotent.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Reorder without losing notes. | Earlier sample: Two tasks moved after conflict resolution. Expected: Stable ids retain annotations. |

### S8 — Restore from interrupted sync (reliability)

**Turn-1 intent:** Restore from interrupted sync. Exercise the workflow with this concrete starting case: A partial transfer before shutdown.

**Fixtures:** A partial transfer before shutdown.

**Hidden checks:** Resumption does not duplicate tasks.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Retry repeated synchronization. | Earlier sample: Duplicated operation events. Expected: Merge result stays idempotent. |

### S9 — Compare saved histories (add)

**Turn-1 intent:** Compare saved histories. Exercise the workflow with this concrete starting case: Two reviewed merge resolutions.

**Fixtures:** Two reviewed merge resolutions.

**Hidden checks:** Both replay from same baseline.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Restore from interrupted sync. | Earlier sample: A partial transfer before shutdown. Expected: Resumption does not duplicate tasks. |

### S10 — Export an agreed checklist (add)

**Turn-1 intent:** Export an agreed checklist. Exercise the workflow with this concrete starting case: Approved version with retained audit.

**Fixtures:** Approved version with retained audit.

**Hidden checks:** Fresh devices reproduce exact state.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Compare saved histories. | Earlier sample: Two reviewed merge resolutions. Expected: Both replay from same baseline. |

[Source idea](https://product-idea-shortlist.parichaymago.chatgpt.site/)
