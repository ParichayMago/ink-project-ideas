# invoicer — Invoicing and payment ledger

## Persona

Small practice administrator

## Stack

- Language: C# / .NET 8
- Build: dotnet build --no-restore
- Test: dotnet run --project tests --no-restore
- Marker: invoicer.csproj
- Starter: Start with a .NET console project and a separate console-based test project restored from the local feed that prints the project name and a local smoke check.

Proposed dependencies by session
- S4: PDFsharp
- S8: Microsoft.Data.Sqlite

## Product thinking

I prepare invoices for staged projects and track what customers owe. I need document exports and a clear history of any correction.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Draft an invoice** (add) | Create invoice lines with explicit unit costs and a subtotal. | The total matches a manual decimal calculation. | Three lines including a fractional quantity. | From observed results | None new |
| 2 | **Track clients and numbering** (add) | Allocate unique document numbers per configured series. | Only committed invoices consume numbers and series stay independent. | Two drafts and one committed invoice from each of two series. | From observed results | None new |
| 3 | **Apply tax and rounding policies** (support) | Show how line and document rounding affect totals. | Each policy reports its own expected total and rounding adjustment. | Two fractional tax lines with a one-cent rounding difference. | From observed results | None new |
| 4 | **Issue a printable invoice** (add) | Generate a stable invoice document with required fields. | Page fields and line order match the issued record. | A two-page invoice with a long address and description. | From observed results | PDFsharp |
| 5 | **Bill staged work** (add) | Track progress invoices against a contract amount. | The new invoice does not double-bill the prior stage. | Three work stages and an earlier partial invoice. | From observed results | None new |
| 6 | **Correct an issued invoice** (reliability) | Issue a linked credit or replacement while preserving original history. | The original remains traceable and balances reconcile after the correction. | An issued invoice with a changed quantity after distribution. | From observed results | None new |
| 7 | **Create a structured invoice export** (support) | Publish the recorded fields in a machine-readable invoice format. | An independent reader finds the expected fields and totals. | A reference invoice with two tax categories. | From observed results | None new |
| 8 | **Record payments** (add) | Apply partial receipts and show remaining balances. | Remaining amount and customer credit are displayed separately. | One invoice paid twice with a small overpayment. | From observed results | Microsoft.Data.Sqlite |
| 9 | **Review overdue accounts** (add) | Make reminder drafts from outstanding transactions. | Only invoices overdue as of the selected date appear. | Three invoices with different terms and partial payments. | From observed results | None new |
| 10 | **Verify backup and portability** (reliability) | Restore records and reproduce approved exports. | Restored balances, issued numbers and document hash references agree. | A completed account with archived and outstanding invoices. | From observed results | None new |

## Session plans

### S1 — Draft an invoice (add)

**Turn-1 intent:** Create invoice lines with explicit unit costs and a subtotal.

**Fixtures:** Three lines including a fractional quantity.

**Hidden checks:** The total matches a manual decimal calculation.

### S2 — Track clients and numbering (add)

**Turn-1 intent:** Allocate unique document numbers per configured series.

**Fixtures:** Two drafts and one committed invoice from each of two series.

**Hidden checks:** Only committed invoices consume numbers and series stay independent.

### S3 — Apply tax and rounding policies (support)

**Turn-1 intent:** Show how line and document rounding affect totals.

**Fixtures:** Two fractional tax lines with a one-cent rounding difference.

**Hidden checks:** Each policy reports its own expected total and rounding adjustment.

### S4 — Issue a printable invoice (add)

**Turn-1 intent:** Generate a stable invoice document with required fields.

**Fixtures:** A two-page invoice with a long address and description.

**Hidden checks:** Page fields and line order match the issued record.

### S5 — Bill staged work (add)

**Turn-1 intent:** Track progress invoices against a contract amount.

**Fixtures:** Three work stages and an earlier partial invoice.

**Hidden checks:** The new invoice does not double-bill the prior stage.

### S6 — Correct an issued invoice (reliability)

**Turn-1 intent:** Issue a linked credit or replacement while preserving original history.

**Fixtures:** An issued invoice with a changed quantity after distribution.

**Hidden checks:** The original remains traceable and balances reconcile after the correction.

### S7 — Create a structured invoice export (support)

**Turn-1 intent:** Publish the recorded fields in a machine-readable invoice format.

**Fixtures:** A reference invoice with two tax categories.

**Hidden checks:** An independent reader finds the expected fields and totals.

### S8 — Record payments (add)

**Turn-1 intent:** Apply partial receipts and show remaining balances.

**Fixtures:** One invoice paid twice with a small overpayment.

**Hidden checks:** Remaining amount and customer credit are displayed separately.

### S9 — Review overdue accounts (add)

**Turn-1 intent:** Make reminder drafts from outstanding transactions.

**Fixtures:** Three invoices with different terms and partial payments.

**Hidden checks:** Only invoices overdue as of the selected date appear.

### S10 — Verify backup and portability (reliability)

**Turn-1 intent:** Restore records and reproduce approved exports.

**Fixtures:** A completed account with archived and outstanding invoices.

**Hidden checks:** Restored balances, issued numbers and document hash references agree.

[Source idea](https://github.com/KothiyalAkshat99/greenfield-ideas/blob/b3f641e74ab62e49843fb212992bb5cd830f8c2d/invoicer.md)
