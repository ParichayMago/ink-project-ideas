# gtfskit — Public transit feed planner

## Persona

Transit schedule analyst

## Stack

- Language: Go
- Build: GOPROXY=off go build ./...
- Test: GOPROXY=off go test ./...
- Marker: go.mod
- Starter: Start with a Go module and a main package that prints the project name and a local smoke check.

Proposed dependencies by session
- S8: cobra

## Product thinking

I need to validate local bus feed exports and explain which trips and connections riders can actually use.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Inspect a small transit feed** (add) | List stops, routes and weekday trips. | The route paths and trip counts match the input tables. | A synthetic two-route feed with three stops per route. | From observed results | None new |
| 2 | **Validate the calendar** (add) | Apply weekly service and exception dates. | Trip selection honors both exceptions. | A service cancelled on one date and added on another. | From observed results | None new |
| 3 | **Handle after-midnight trips** (support) | Display service-day time for trips crossing midnight. | The tool distinguishes the intended service dates. | A trip at 24:15 plus a next-day trip at 00:15. | From observed results | None new |
| 4 | **Make a stop timetable** (add) | Order trips and show meaningful notes for riders. | Rows are sorted with correct branch and stop coverage. | A stop with trips on separate branches and a skipped stop. | From observed results | None new |
| 5 | **Compare feed revisions** (add) | Identify changed times, stops and disappearing routes. | The revision report isolates those changes. | Two data versions with one change of each type. | From observed results | None new |
| 6 | **Find a journey with transfers** (add) | Search trips with an explicit transfer duration. | The valid journey is returned and the missed connection is excluded. | Two possible connections, one below the transfer minimum. | From observed results | None new |
| 7 | **Apply access and route constraints** (support) | Filter journeys by known walk and service options. | Accessible mode returns the step-free path with the correct arrival. | One step-free path and a shorter inaccessible alternative. | From observed results | None new |
| 8 | **Report broken data relationships** (reliability) | Diagnose dangling trip and stop references. | Both issues locate the source rows. | An unknown stop id and a duplicated route key. | From observed results | cobra |
| 9 | **Search a larger local feed** (optimise) | Index enough routes to answer repeated queries cheaply. | Indexed and exhaustive results agree on the test journeys. | A generated city grid with a known best trip. | From observed results | None new |
| 10 | **Package a depot review** (add) | Export route differences, validated schedules and reproducible queries. | Printed tables, coverage and journey fixtures agree. | A new feed version awaiting review with two canceled trips. | From observed results | None new |

## Session plans

### S1 — Inspect a small transit feed (add)

**Turn-1 intent:** List stops, routes and weekday trips.

**Fixtures:** A synthetic two-route feed with three stops per route.

**Hidden checks:** The route paths and trip counts match the input tables.

### S2 — Validate the calendar (add)

**Turn-1 intent:** Apply weekly service and exception dates.

**Fixtures:** A service cancelled on one date and added on another.

**Hidden checks:** Trip selection honors both exceptions.

### S3 — Handle after-midnight trips (support)

**Turn-1 intent:** Display service-day time for trips crossing midnight.

**Fixtures:** A trip at 24:15 plus a next-day trip at 00:15.

**Hidden checks:** The tool distinguishes the intended service dates.

### S4 — Make a stop timetable (add)

**Turn-1 intent:** Order trips and show meaningful notes for riders.

**Fixtures:** A stop with trips on separate branches and a skipped stop.

**Hidden checks:** Rows are sorted with correct branch and stop coverage.

### S5 — Compare feed revisions (add)

**Turn-1 intent:** Identify changed times, stops and disappearing routes.

**Fixtures:** Two data versions with one change of each type.

**Hidden checks:** The revision report isolates those changes.

### S6 — Find a journey with transfers (add)

**Turn-1 intent:** Search trips with an explicit transfer duration.

**Fixtures:** Two possible connections, one below the transfer minimum.

**Hidden checks:** The valid journey is returned and the missed connection is excluded.

### S7 — Apply access and route constraints (support)

**Turn-1 intent:** Filter journeys by known walk and service options.

**Fixtures:** One step-free path and a shorter inaccessible alternative.

**Hidden checks:** Accessible mode returns the step-free path with the correct arrival.

### S8 — Report broken data relationships (reliability)

**Turn-1 intent:** Diagnose dangling trip and stop references.

**Fixtures:** An unknown stop id and a duplicated route key.

**Hidden checks:** Both issues locate the source rows.

### S9 — Search a larger local feed (optimise)

**Turn-1 intent:** Index enough routes to answer repeated queries cheaply.

**Fixtures:** A generated city grid with a known best trip.

**Hidden checks:** Indexed and exhaustive results agree on the test journeys.

### S10 — Package a depot review (add)

**Turn-1 intent:** Export route differences, validated schedules and reproducible queries.

**Fixtures:** A new feed version awaiting review with two canceled trips.

**Hidden checks:** Printed tables, coverage and journey fixtures agree.

[Source idea](https://github.com/KothiyalAkshat99/greenfield-ideas/blob/b3f641e74ab62e49843fb212992bb5cd830f8c2d/gtfskit.md)
