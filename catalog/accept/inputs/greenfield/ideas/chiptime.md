# chiptime — Race timing results

## Persona

Club race timer

## Stack

- Language: C# / .NET 8
- Build: dotnet build --no-restore
- Test: dotnet run --project tests --no-restore
- Marker: chiptime.csproj
- Starter: Start with a .NET console project and a separate console-based test project restored from the local feed that prints the project name and a local smoke check.

Proposed dependencies by session
- S5: Microsoft.Data.Sqlite
- S10: ClosedXML

## Product thinking

I need to turn RFID mat reads into race results that explain missed reads, corrections and relay handoffs.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Read timing mat exports** (add) | Import bibs and timestamped readings. | Elapsed times match both clocks after synchronization. | A start mat and a finish mat with known reference times. | From observed results | None new |
| 2 | **Filter repeat reads** (add) | Collapse multiple reads caused by one mat crossing. | One event contributes to the result. | One expected crossing and four adjacent duplicate reads. | From observed results | None new |
| 3 | **Calculate course splits** (add) | Associate reads with checkpoints and lap numbers. | Missing split stays visible and lap order remains valid. | A course with two laps and one missing intermediate read. | From observed results | None new |
| 4 | **Handle wave starts** (support) | Assign start times per participant and wave. | Chip and gun times differ by the recorded start offsets. | Two waves with equal finish timestamps. | From observed results | None new |
| 5 | **Review finish corrections** (add) | Record manual edits with the original timestamp and author label. | Both updates show in standings and retain the source records. | One mistriggered finish and one corrected bib. | From observed results | Microsoft.Data.Sqlite |
| 6 | **Calculate relay results** (add) | Associate legs and exchanges with teams. | Team totals and exchange warnings are reproducible. | Two relay teams with one late exchange read. | From observed results | None new |
| 7 | **Score divisions and series** (add) | Compute categories with an explicit points rule. | Category totals match hand-computed points. | A three-race series with dropped scores and ties. | From observed results | None new |
| 8 | **Recover a partial import** (reliability) | Resume when a timing file arrives in two parts. | Reimport creates no duplicate events. | A truncated and then completed mat export. | From observed results | None new |
| 9 | **Refresh results during a race** (optimise) | Update only affected participants when new reads arrive. | Incremental rankings agree with recalculation. | A seeded field of five thousand with twenty more reads. | From observed results | None new |
| 10 | **Export official results and evidence** (add) | Publish a results file and a separate correction report. | Results and evidence distinguish all three cases. | A finish with a tie, a withdrawal and an amended result. | From observed results | ClosedXML |

## Session plans

### S1 — Read timing mat exports (add)

**Turn-1 intent:** Import bibs and timestamped readings.

**Fixtures:** A start mat and a finish mat with known reference times.

**Hidden checks:** Elapsed times match both clocks after synchronization.

### S2 — Filter repeat reads (add)

**Turn-1 intent:** Collapse multiple reads caused by one mat crossing.

**Fixtures:** One expected crossing and four adjacent duplicate reads.

**Hidden checks:** One event contributes to the result.

### S3 — Calculate course splits (add)

**Turn-1 intent:** Associate reads with checkpoints and lap numbers.

**Fixtures:** A course with two laps and one missing intermediate read.

**Hidden checks:** Missing split stays visible and lap order remains valid.

### S4 — Handle wave starts (support)

**Turn-1 intent:** Assign start times per participant and wave.

**Fixtures:** Two waves with equal finish timestamps.

**Hidden checks:** Chip and gun times differ by the recorded start offsets.

### S5 — Review finish corrections (add)

**Turn-1 intent:** Record manual edits with the original timestamp and author label.

**Fixtures:** One mistriggered finish and one corrected bib.

**Hidden checks:** Both updates show in standings and retain the source records.

### S6 — Calculate relay results (add)

**Turn-1 intent:** Associate legs and exchanges with teams.

**Fixtures:** Two relay teams with one late exchange read.

**Hidden checks:** Team totals and exchange warnings are reproducible.

### S7 — Score divisions and series (add)

**Turn-1 intent:** Compute categories with an explicit points rule.

**Fixtures:** A three-race series with dropped scores and ties.

**Hidden checks:** Category totals match hand-computed points.

### S8 — Recover a partial import (reliability)

**Turn-1 intent:** Resume when a timing file arrives in two parts.

**Fixtures:** A truncated and then completed mat export.

**Hidden checks:** Reimport creates no duplicate events.

### S9 — Refresh results during a race (optimise)

**Turn-1 intent:** Update only affected participants when new reads arrive.

**Fixtures:** A seeded field of five thousand with twenty more reads.

**Hidden checks:** Incremental rankings agree with recalculation.

### S10 — Export official results and evidence (add)

**Turn-1 intent:** Publish a results file and a separate correction report.

**Fixtures:** A finish with a tie, a withdrawal and an amended result.

**Hidden checks:** Results and evidence distinguish all three cases.

[Source idea](https://github.com/KothiyalAkshat99/greenfield-ideas/blob/b3f641e74ab62e49843fb212992bb5cd830f8c2d/chiptime.md)
