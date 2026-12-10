# shelfmark — Small library catalog and circulation

## Persona

Volunteer librarian

## Stack

- Language: Go
- Build: GOPROXY=off go build ./...
- Test: GOPROXY=off go test ./...
- Marker: go.mod
- Starter: Start with a Go module and a main package that prints the project name and a local smoke check.

Proposed dependencies by session
- S2: x/text
- S8: go-sqlite3

## Product thinking

I manage a community library with donated books and imperfect imports. I need separate records for editions and physical copies.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Catalog books and copies** (add) | Record a title and assign physical copy identifiers. | Three copies appear under the correct two editions. | Two copies of one edition and a separate edition. | From observed results | None new |
| 2 | **Import standard catalog records** (support) | Keep alternate titles and local shelf codes. | Repeated fields and shelf location survive normalization. | A synthetic MARC record with repeated author fields. | From observed results | x/text |
| 3 | **Check a copy out and in** (add) | Record loan status and expected dates. | Checking one in leaves the other loan unchanged. | Two copies lent to different test borrowers. | From observed results | None new |
| 4 | **Handle reservations** (add) | Queue holds without allowing duplicate active reservations. | The correct first eligible request is assigned. | Three requests and one return event. | From observed results | None new |
| 5 | **Print shelf and copy labels** (add) | Generate labels from status and shelf identifiers. | Labels remain unique and identify the right shelves. | Two titles sharing a prefix and separate shelf locations. | From observed results | None new |
| 6 | **Reconcile donated duplicates** (support) | Review probable duplicate records while preserving loan history. | The duplicate merges only after approval and copies remain traceable. | An imported duplicate title and a legitimately different edition. | From observed results | None new |
| 7 | **Correct a damaged inventory record** (reliability) | Replace a bad shelf location without invalidating past loans. | The correction leaves old loan references readable. | One missing barcode and a renamed shelf. | From observed results | None new |
| 8 | **Review overdue stock** (add) | Show overdue copies, due dates and borrowing history offline. | Only the truly overdue item appears. | A dated checkout set with one late item and one renewed item. | From observed results | go-sqlite3 |
| 9 | **Index a larger donated collection** (optimise) | Find records across alternate names and encodings. | Search returns the expected edition ids in a deterministic order. | A generated catalog with accents and repeated title words. | From observed results | None new |
| 10 | **Export a catalog handoff** (add) | Transfer bibliographic records, copy ids and current loans. | Import on a fresh machine reconstructs current circulation state. | A live example with one active hold and two loans. | From observed results | None new |

## Session plans

### S1 — Catalog books and copies (add)

**Turn-1 intent:** Record a title and assign physical copy identifiers.

**Fixtures:** Two copies of one edition and a separate edition.

**Hidden checks:** Three copies appear under the correct two editions.

### S2 — Import standard catalog records (support)

**Turn-1 intent:** Keep alternate titles and local shelf codes.

**Fixtures:** A synthetic MARC record with repeated author fields.

**Hidden checks:** Repeated fields and shelf location survive normalization.

### S3 — Check a copy out and in (add)

**Turn-1 intent:** Record loan status and expected dates.

**Fixtures:** Two copies lent to different test borrowers.

**Hidden checks:** Checking one in leaves the other loan unchanged.

### S4 — Handle reservations (add)

**Turn-1 intent:** Queue holds without allowing duplicate active reservations.

**Fixtures:** Three requests and one return event.

**Hidden checks:** The correct first eligible request is assigned.

### S5 — Print shelf and copy labels (add)

**Turn-1 intent:** Generate labels from status and shelf identifiers.

**Fixtures:** Two titles sharing a prefix and separate shelf locations.

**Hidden checks:** Labels remain unique and identify the right shelves.

### S6 — Reconcile donated duplicates (support)

**Turn-1 intent:** Review probable duplicate records while preserving loan history.

**Fixtures:** An imported duplicate title and a legitimately different edition.

**Hidden checks:** The duplicate merges only after approval and copies remain traceable.

### S7 — Correct a damaged inventory record (reliability)

**Turn-1 intent:** Replace a bad shelf location without invalidating past loans.

**Fixtures:** One missing barcode and a renamed shelf.

**Hidden checks:** The correction leaves old loan references readable.

### S8 — Review overdue stock (add)

**Turn-1 intent:** Show overdue copies, due dates and borrowing history offline.

**Fixtures:** A dated checkout set with one late item and one renewed item.

**Hidden checks:** Only the truly overdue item appears.

### S9 — Index a larger donated collection (optimise)

**Turn-1 intent:** Find records across alternate names and encodings.

**Fixtures:** A generated catalog with accents and repeated title words.

**Hidden checks:** Search returns the expected edition ids in a deterministic order.

### S10 — Export a catalog handoff (add)

**Turn-1 intent:** Transfer bibliographic records, copy ids and current loans.

**Fixtures:** A live example with one active hold and two loans.

**Hidden checks:** Import on a fresh machine reconstructs current circulation state.

[Source idea](https://github.com/KothiyalAkshat99/greenfield-ideas/blob/b3f641e74ab62e49843fb212992bb5cd830f8c2d/shelfmark.md)
