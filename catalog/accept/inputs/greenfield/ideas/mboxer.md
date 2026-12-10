# mboxer — Offline mail archive organizer

## Persona

Records archivist

## Stack

- Language: Go
- Build: GOPROXY=off go build ./...
- Test: GOPROXY=off go test ./...
- Marker: go.mod
- Starter: Start with a Go module and a main package that prints the project name and a local smoke check.

Proposed dependencies by session
- S9: go-sqlite3

## Product thinking

I combine authorized mail exports held offline. I need to deduplicate messages and recover threads without losing attachments.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Read mail archives** (add) | List messages, dates and subjects from one export. | The quoted body line does not split a message. | A short synthetic mbox with a quoted From line. | From observed results | None new |
| 2 | **Decode message payloads** (support) | Handle multipart bodies and attachments with different encodings. | Extracted body and attachment hashes match the authored fixtures. | A synthetic email with Unicode text and a small attachment. | From observed results | None new |
| 3 | **Deduplicate imported conversations** (add) | Identify the same message across mailboxes. | Repeated items deduplicate while the conflict remains reviewable. | Two overlapping exports with one conflicting message id. | From observed results | None new |
| 4 | **Rebuild thread order** (add) | Use references and dates to group messages. | Only the messages with reference links share a thread. | Three related messages plus unrelated messages with equal subject. | From observed results | None new |
| 5 | **Search content locally** (add) | Find phrases and filter by selected mailbox fields. | Search returns exactly the expected test messages. | Synthetic messages with repeated words and distinct senders. | From observed results | None new |
| 6 | **Export selected conversations** (support) | Write a portable archive containing reviewed records. | Imported export has the same messages and verified attachment bytes. | A two-thread selection with one attachment. | From observed results | None new |
| 7 | **Apply scoped removal** (reliability) | Remove agreed records from a working archive and audit results. | Only the chosen archive record is removed under explicit rules. | One chosen message in a duplicated thread plus an unrelated message. | From observed results | None new |
| 8 | **Index a larger collection** (optimise) | Incrementally add archives without reindexing unchanged files. | Incremental search agrees with a clean import. | A seeded folder with one replaced export and one added export. | From observed results | None new |
| 9 | **Review retention choices** (add) | Show review decisions and what data they affect. | Only the approved scope changes the proposed export. | A pending retention choice alongside an approved one. | From observed results | go-sqlite3 |
| 10 | **Deliver an archive proof** (add) | Bundle index metadata, counts and attachment checksums. | Verified export matches expected records and lists the excluded item. | A synthetic handoff archive with one intentionally malformed item. | From observed results | None new |

## Session plans

### S1 — Read mail archives (add)

**Turn-1 intent:** List messages, dates and subjects from one export.

**Fixtures:** A short synthetic mbox with a quoted From line.

**Hidden checks:** The quoted body line does not split a message.

### S2 — Decode message payloads (support)

**Turn-1 intent:** Handle multipart bodies and attachments with different encodings.

**Fixtures:** A synthetic email with Unicode text and a small attachment.

**Hidden checks:** Extracted body and attachment hashes match the authored fixtures.

### S3 — Deduplicate imported conversations (add)

**Turn-1 intent:** Identify the same message across mailboxes.

**Fixtures:** Two overlapping exports with one conflicting message id.

**Hidden checks:** Repeated items deduplicate while the conflict remains reviewable.

### S4 — Rebuild thread order (add)

**Turn-1 intent:** Use references and dates to group messages.

**Fixtures:** Three related messages plus unrelated messages with equal subject.

**Hidden checks:** Only the messages with reference links share a thread.

### S5 — Search content locally (add)

**Turn-1 intent:** Find phrases and filter by selected mailbox fields.

**Fixtures:** Synthetic messages with repeated words and distinct senders.

**Hidden checks:** Search returns exactly the expected test messages.

### S6 — Export selected conversations (support)

**Turn-1 intent:** Write a portable archive containing reviewed records.

**Fixtures:** A two-thread selection with one attachment.

**Hidden checks:** Imported export has the same messages and verified attachment bytes.

### S7 — Apply scoped removal (reliability)

**Turn-1 intent:** Remove agreed records from a working archive and audit results.

**Fixtures:** One chosen message in a duplicated thread plus an unrelated message.

**Hidden checks:** Only the chosen archive record is removed under explicit rules.

### S8 — Index a larger collection (optimise)

**Turn-1 intent:** Incrementally add archives without reindexing unchanged files.

**Fixtures:** A seeded folder with one replaced export and one added export.

**Hidden checks:** Incremental search agrees with a clean import.

### S9 — Review retention choices (add)

**Turn-1 intent:** Show review decisions and what data they affect.

**Fixtures:** A pending retention choice alongside an approved one.

**Hidden checks:** Only the approved scope changes the proposed export.

### S10 — Deliver an archive proof (add)

**Turn-1 intent:** Bundle index metadata, counts and attachment checksums.

**Fixtures:** A synthetic handoff archive with one intentionally malformed item.

**Hidden checks:** Verified export matches expected records and lists the excluded item.

[Source idea](https://github.com/KothiyalAkshat99/greenfield-ideas/blob/b3f641e74ab62e49843fb212992bb5cd830f8c2d/mboxer.md)
