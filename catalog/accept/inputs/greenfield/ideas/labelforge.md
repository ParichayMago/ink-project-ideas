# labelforge — Barcode label generator

## Persona

Small production label operator

## Stack

- Language: Go
- Build: GOPROXY=off go build ./...
- Test: GOPROXY=off go test ./...
- Marker: go.mod
- Starter: Start with a Go module and a main package that prints the project name and a local smoke check.

Proposed dependencies by session
- S5: bbolt

## Product thinking

I make barcode labels for small batches and need to verify that print layout and numbering match the production record.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Draw a basic barcode** (add) | Encode a fixed product number and show its check digit. | Encoded digits and calculated check digit match the reference. | An independently validated EAN reference value. | From observed results | None new |
| 2 | **Lay out a printable sheet** (add) | Position labels on a user-defined grid. | Rendered positions and label sizes agree with the grid. | A three-by-two sheet with explicit margins. | From observed results | None new |
| 3 | **Encode data-rich labels** (support) | Add a second code type with optional lot and date fields. | Independent decode returns original payload and field order. | A product and a known batch code payload. | From observed results | None new |
| 4 | **Produce thermal output** (support) | Generate printer instructions from the same layout. | Both outputs place the barcode at the correct physical size. | A one-label sample at two resolutions. | From observed results | None new |
| 5 | **Keep serial counters** (add) | Allocate serial numbers as labels are issued. | Issued labels remain unique and the abort is recorded. | Two consecutive batches with a controlled aborted draft. | From observed results | bbolt |
| 6 | **Reprint an identified label** (reliability) | Reproduce a specific historical label with its original payload. | Approved reprint preserves the issued code and records the event. | A product description changes after an earlier batch. | From observed results | None new |
| 7 | **Track lots and templates** (add) | Store label configuration and production history. | Each saved job recovers its original effective settings. | Two products share the same base template but use different prefixes. | From observed results | None new |
| 8 | **Handle Unicode product text** (support) | Render human-readable fields with a local font. | Text remains readable and code payload stays unmodified. | Labels with accented letters and distinct code and display text. | From observed results | None new |
| 9 | **Validate a large run** (optimise) | Generate many labels with a reproducible verification sample. | Valid outputs retain serial order and the invalid row is isolated. | A seeded batch of one thousand plus one invalid record. | From observed results | None new |
| 10 | **Deliver a printable production pack** (add) | Export layouts, batch inventory and scan checks. | Report separates active labels, reprints and voids. | One job with approved reprints and a voided serial. | From observed results | None new |

## Session plans

### S1 — Draw a basic barcode (add)

**Turn-1 intent:** Encode a fixed product number and show its check digit.

**Fixtures:** An independently validated EAN reference value.

**Hidden checks:** Encoded digits and calculated check digit match the reference.

### S2 — Lay out a printable sheet (add)

**Turn-1 intent:** Position labels on a user-defined grid.

**Fixtures:** A three-by-two sheet with explicit margins.

**Hidden checks:** Rendered positions and label sizes agree with the grid.

### S3 — Encode data-rich labels (support)

**Turn-1 intent:** Add a second code type with optional lot and date fields.

**Fixtures:** A product and a known batch code payload.

**Hidden checks:** Independent decode returns original payload and field order.

### S4 — Produce thermal output (support)

**Turn-1 intent:** Generate printer instructions from the same layout.

**Fixtures:** A one-label sample at two resolutions.

**Hidden checks:** Both outputs place the barcode at the correct physical size.

### S5 — Keep serial counters (add)

**Turn-1 intent:** Allocate serial numbers as labels are issued.

**Fixtures:** Two consecutive batches with a controlled aborted draft.

**Hidden checks:** Issued labels remain unique and the abort is recorded.

### S6 — Reprint an identified label (reliability)

**Turn-1 intent:** Reproduce a specific historical label with its original payload.

**Fixtures:** A product description changes after an earlier batch.

**Hidden checks:** Approved reprint preserves the issued code and records the event.

### S7 — Track lots and templates (add)

**Turn-1 intent:** Store label configuration and production history.

**Fixtures:** Two products share the same base template but use different prefixes.

**Hidden checks:** Each saved job recovers its original effective settings.

### S8 — Handle Unicode product text (support)

**Turn-1 intent:** Render human-readable fields with a local font.

**Fixtures:** Labels with accented letters and distinct code and display text.

**Hidden checks:** Text remains readable and code payload stays unmodified.

### S9 — Validate a large run (optimise)

**Turn-1 intent:** Generate many labels with a reproducible verification sample.

**Fixtures:** A seeded batch of one thousand plus one invalid record.

**Hidden checks:** Valid outputs retain serial order and the invalid row is isolated.

### S10 — Deliver a printable production pack (add)

**Turn-1 intent:** Export layouts, batch inventory and scan checks.

**Fixtures:** One job with approved reprints and a voided serial.

**Hidden checks:** Report separates active labels, reprints and voids.

[Source idea](https://github.com/KothiyalAkshat99/greenfield-ideas/blob/b3f641e74ab62e49843fb212992bb5cd830f8c2d/labelforge.md)
