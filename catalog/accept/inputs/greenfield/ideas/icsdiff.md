# icsdiff — Recurring calendar comparison

## Persona

Calendar administrator

## Stack

- Language: Go
- Build: GOPROXY=off go build ./...
- Test: GOPROXY=off go test ./...
- Marker: go.mod
- Starter: Start with a Go module and a main package that prints the project name and a local smoke check.

Proposed dependencies by session
- S10: chi, cobra

## Product thinking

I coordinate meetings across teams that exchange calendar exports. I need to compare recurring schedules and find clear meeting slots offline.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Read calendar export** (add) | List imported events and rejected records. | The two valid events keep their titles and the rejected record is identified. | An export with two valid events and one incomplete event. | From observed results | None new |
| 2 | **Expand repeating events** (add) | Show occurrences within a chosen date range. | The excluded date vanishes and the moved slot appears exactly once. | Weekly series with an excluded date and a moved instance. | From observed results | None new |
| 3 | **Handle time zones** (support) | Display equivalent event instants in the comparison zone. | Both exports place the same occurrence at the same instant. | Two exports straddling the clock change with different zone names. | From observed results | None new |
| 4 | **Compare edits** (add) | Show changes to a series and its exceptions by field. | Venue and occurrence changes appear independently. | Original export plus versions with a changed venue and a moved occurrence. | From observed results | None new |
| 5 | **Find schedule conflicts** (add) | Show meetings sharing an actual time interval. | Adjacency is clear and both real conflicts appear. | Adjacent events, a one-minute overlap, and an all-day hold. | From observed results | None new |
| 6 | **Suggest shared availability** (add) | Find free intervals within a stated working day. | Returned slots equal the intersection of available intervals. | Three staff exports with separate lunch and travel blocks. | From observed results | None new |
| 7 | **Merge edits with review** (reliability) | Approve individual changes and keep a conflict record. | The merged item contains both edits and records each origin. | One version changes the location and another changes the description. | From observed results | None new |
| 8 | **Cache expanded calendars** (optimise) | Reopen a large set of exports with incremental parsing. | The edit invalidates only its parse cache and output matches a clean read. | One hundred seeded calendars with one edited file. | From observed results | None new |
| 9 | **Share a merged export** (support) | Write a file another calendar can import. | Reimport produces the same occurrence instants and exception count. | A combined calendar with exceptions, UTC and local-time events. | From observed results | None new |
| 10 | **Plan a schedule comparison** (add) | Present free slots and conflicting edits together in a local report. | The report links every suggested slot to its contributing calendars. | A month-long synthetic planning scenario with a known hand-edited resolution. | From observed results | chi, cobra |

## Session plans

### S1 — Read calendar export (add)

**Turn-1 intent:** List imported events and rejected records.

**Fixtures:** An export with two valid events and one incomplete event.

**Hidden checks:** The two valid events keep their titles and the rejected record is identified.

### S2 — Expand repeating events (add)

**Turn-1 intent:** Show occurrences within a chosen date range.

**Fixtures:** Weekly series with an excluded date and a moved instance.

**Hidden checks:** The excluded date vanishes and the moved slot appears exactly once.

### S3 — Handle time zones (support)

**Turn-1 intent:** Display equivalent event instants in the comparison zone.

**Fixtures:** Two exports straddling the clock change with different zone names.

**Hidden checks:** Both exports place the same occurrence at the same instant.

### S4 — Compare edits (add)

**Turn-1 intent:** Show changes to a series and its exceptions by field.

**Fixtures:** Original export plus versions with a changed venue and a moved occurrence.

**Hidden checks:** Venue and occurrence changes appear independently.

### S5 — Find schedule conflicts (add)

**Turn-1 intent:** Show meetings sharing an actual time interval.

**Fixtures:** Adjacent events, a one-minute overlap, and an all-day hold.

**Hidden checks:** Adjacency is clear and both real conflicts appear.

### S6 — Suggest shared availability (add)

**Turn-1 intent:** Find free intervals within a stated working day.

**Fixtures:** Three staff exports with separate lunch and travel blocks.

**Hidden checks:** Returned slots equal the intersection of available intervals.

### S7 — Merge edits with review (reliability)

**Turn-1 intent:** Approve individual changes and keep a conflict record.

**Fixtures:** One version changes the location and another changes the description.

**Hidden checks:** The merged item contains both edits and records each origin.

### S8 — Cache expanded calendars (optimise)

**Turn-1 intent:** Reopen a large set of exports with incremental parsing.

**Fixtures:** One hundred seeded calendars with one edited file.

**Hidden checks:** The edit invalidates only its parse cache and output matches a clean read.

### S9 — Share a merged export (support)

**Turn-1 intent:** Write a file another calendar can import.

**Fixtures:** A combined calendar with exceptions, UTC and local-time events.

**Hidden checks:** Reimport produces the same occurrence instants and exception count.

### S10 — Plan a schedule comparison (add)

**Turn-1 intent:** Present free slots and conflicting edits together in a local report.

**Fixtures:** A month-long synthetic planning scenario with a known hand-edited resolution.

**Hidden checks:** The report links every suggested slot to its contributing calendars.

[Source idea](https://github.com/KothiyalAkshat99/greenfield-ideas/blob/b3f641e74ab62e49843fb212992bb5cd830f8c2d/icsdiff.md)
