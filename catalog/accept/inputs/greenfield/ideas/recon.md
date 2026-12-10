# recon — Bank and card reconciliation

## Persona

Bookkeeper

## Stack

- Language: C# / .NET 8
- Build: dotnet build --no-restore
- Test: dotnet run --project tests --no-restore
- Marker: recon.csproj
- Starter: Start with a .NET console project and a separate console-based test project restored from the local feed that prints the project name and a local smoke check.

Proposed dependencies by session
- S9: Microsoft.Data.Sqlite, Dapper
- S10: ClosedXML

## Product thinking

I reconcile account exports from several banks. I need to understand which transactions describe the same movement and where the balances disagree.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Read account exports** (add) | Normalize signed postings from one bank and one card. | Valid amounts normalize and the bad header has a useful error. | One CSV from each format with debits, credits and a header error. | From observed results | None new |
| 2 | **Find duplicate postings** (add) | Propose pairs for overlapping downloads. | Only the five duplicate pairs are proposed. | Two months of downloads sharing five entries. | From observed results | None new |
| 3 | **Pair internal transfers** (add) | Link both sides without counting an expense twice. | Only the actual transfer pair cancels. | Two accounts with delayed matching transfers and a same-amount purchase. | From observed results | None new |
| 4 | **Review and categorize entries** (add) | Record exclusions and category edits separately from raw data. | Reimport preserves both decisions and raw amounts. | Previously ignored fee and a manually categorized purchase. | From observed results | None new |
| 5 | **Represent currency conversions** (support) | Reconcile transfer legs with fees at a recorded rate. | Net balances reconcile to the cent with an explicit fee posting. | A conversion with known original amount, rate and fee. | From observed results | None new |
| 6 | **Migrate a bank format** (support) | Import the same statement in older and newer layouts. | The format switch creates zero duplicate balance movements. | Overlapping statements with different descriptions and stable references. | From observed results | None new |
| 7 | **Handle corrections** (reliability) | Apply a late bank correction without silently deleting a record. | Audit trail shows all three and reports the final net amount. | Original charge and separate reversal followed by replacement. | From observed results | None new |
| 8 | **Close an accounting month** (add) | Compare derived and statement balances per account. | Close shows precisely the ten-cent discrepancy. | One perfect account and one missing ten-cent posting. | From observed results | None new |
| 9 | **Import a year incrementally** (optimise) | Keep prior matches while appending data to a local store. | Incremental and full reports agree, with prior decisions intact. | Twelve seeded statements and a final small update. | From observed results | Microsoft.Data.Sqlite, Dapper |
| 10 | **Export a reconciliation workbook** (add) | Share categorized amounts and split allocations. | Allocated amounts sum exactly to the original total. | A purchase split 60/40 with rounding at an odd cent. | From observed results | ClosedXML |

## Session plans

### S1 — Read account exports (add)

**Turn-1 intent:** Normalize signed postings from one bank and one card.

**Fixtures:** One CSV from each format with debits, credits and a header error.

**Hidden checks:** Valid amounts normalize and the bad header has a useful error.

### S2 — Find duplicate postings (add)

**Turn-1 intent:** Propose pairs for overlapping downloads.

**Fixtures:** Two months of downloads sharing five entries.

**Hidden checks:** Only the five duplicate pairs are proposed.

### S3 — Pair internal transfers (add)

**Turn-1 intent:** Link both sides without counting an expense twice.

**Fixtures:** Two accounts with delayed matching transfers and a same-amount purchase.

**Hidden checks:** Only the actual transfer pair cancels.

### S4 — Review and categorize entries (add)

**Turn-1 intent:** Record exclusions and category edits separately from raw data.

**Fixtures:** Previously ignored fee and a manually categorized purchase.

**Hidden checks:** Reimport preserves both decisions and raw amounts.

### S5 — Represent currency conversions (support)

**Turn-1 intent:** Reconcile transfer legs with fees at a recorded rate.

**Fixtures:** A conversion with known original amount, rate and fee.

**Hidden checks:** Net balances reconcile to the cent with an explicit fee posting.

### S6 — Migrate a bank format (support)

**Turn-1 intent:** Import the same statement in older and newer layouts.

**Fixtures:** Overlapping statements with different descriptions and stable references.

**Hidden checks:** The format switch creates zero duplicate balance movements.

### S7 — Handle corrections (reliability)

**Turn-1 intent:** Apply a late bank correction without silently deleting a record.

**Fixtures:** Original charge and separate reversal followed by replacement.

**Hidden checks:** Audit trail shows all three and reports the final net amount.

### S8 — Close an accounting month (add)

**Turn-1 intent:** Compare derived and statement balances per account.

**Fixtures:** One perfect account and one missing ten-cent posting.

**Hidden checks:** Close shows precisely the ten-cent discrepancy.

### S9 — Import a year incrementally (optimise)

**Turn-1 intent:** Keep prior matches while appending data to a local store.

**Fixtures:** Twelve seeded statements and a final small update.

**Hidden checks:** Incremental and full reports agree, with prior decisions intact.

### S10 — Export a reconciliation workbook (add)

**Turn-1 intent:** Share categorized amounts and split allocations.

**Fixtures:** A purchase split 60/40 with rounding at an odd cent.

**Hidden checks:** Allocated amounts sum exactly to the original total.

[Source idea](https://github.com/KothiyalAkshat99/greenfield-ideas/blob/b3f641e74ab62e49843fb212992bb5cd830f8c2d/recon.md)
