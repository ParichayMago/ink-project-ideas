# sitecpm — Construction schedule comparison

## Persona

Project scheduler

## Stack

- Language: C# / .NET 8
- Build: dotnet build --no-restore
- Test: dotnet run --project tests --no-restore
- Marker: sitecpm.csproj
- Starter: Start with a .NET console project and a separate console-based test project restored from the local feed that prints the project name and a local smoke check.

Proposed dependencies by session
- S7: System.Xml
- S9: Microsoft.Data.Sqlite

## Product thinking

I plan small renovation sequences offline and need to explain which tasks drive dates when dependencies and crew calendars change.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Read a task network** (add) | List tasks, durations and precedence constraints. | Stored tasks and edges match the input. | A five-task schedule with a single blocked predecessor. | From observed results | None new |
| 2 | **Find the critical path** (add) | Calculate early and late dates and float. | Critical flags and slack match manual network calculation. | A diamond-shaped dependency graph with a known longest path. | From observed results | None new |
| 3 | **Respect work calendars** (support) | Schedule around weekends and training closures. | Finish dates honor each blocked day. | A task crossing a weekend and a one-day closure. | From observed results | None new |
| 4 | **Track actual progress** (add) | Separate scheduled duration from recorded start and finish. | Revised dates propagate while actual finish stays fixed. | A delayed task with remaining work and a completed task. | From observed results | None new |
| 5 | **Compare a baseline** (add) | Explain date differences between a saved and current schedule. | The report attributes each changed milestone to its actual cause. | A new closure and one shortened task duration. | From observed results | None new |
| 6 | **Level shared resources** (add) | Resolve conflicts between tasks using one crew. | No crew overlaps and the chosen move stays within the preferred rule. | Two same-day tasks sharing a crew with known float. | From observed results | None new |
| 7 | **Read a schedule interchange file** (support) | Carry calendar and dependency data through import. | Re-export retains the lag, durations and calendar assignments. | A synthetic file with a lagged relationship and two calendar ids. | From observed results | System.Xml |
| 8 | **Detect impossible constraints** (reliability) | Explain cycles and infeasible mandatory dates. | Both receive distinct diagnostics and no schedule is fabricated. | One cyclic graph and one insufficient calendar window. | From observed results | None new |
| 9 | **Review a larger phasing plan** (optimise) | Track incremental recalculations after an approved edit. | Incremental schedule and clean calculation agree. | A seeded project with a revised downstream dependency. | From observed results | Microsoft.Data.Sqlite |
| 10 | **Publish a progress review** (add) | Export a timeline, change summary and remaining questions. | Every changed date maps to the right task and scenario. | A baseline with a late task and a disputed crew assumption. | From observed results | None new |

## Session plans

### S1 — Read a task network (add)

**Turn-1 intent:** List tasks, durations and precedence constraints.

**Fixtures:** A five-task schedule with a single blocked predecessor.

**Hidden checks:** Stored tasks and edges match the input.

### S2 — Find the critical path (add)

**Turn-1 intent:** Calculate early and late dates and float.

**Fixtures:** A diamond-shaped dependency graph with a known longest path.

**Hidden checks:** Critical flags and slack match manual network calculation.

### S3 — Respect work calendars (support)

**Turn-1 intent:** Schedule around weekends and training closures.

**Fixtures:** A task crossing a weekend and a one-day closure.

**Hidden checks:** Finish dates honor each blocked day.

### S4 — Track actual progress (add)

**Turn-1 intent:** Separate scheduled duration from recorded start and finish.

**Fixtures:** A delayed task with remaining work and a completed task.

**Hidden checks:** Revised dates propagate while actual finish stays fixed.

### S5 — Compare a baseline (add)

**Turn-1 intent:** Explain date differences between a saved and current schedule.

**Fixtures:** A new closure and one shortened task duration.

**Hidden checks:** The report attributes each changed milestone to its actual cause.

### S6 — Level shared resources (add)

**Turn-1 intent:** Resolve conflicts between tasks using one crew.

**Fixtures:** Two same-day tasks sharing a crew with known float.

**Hidden checks:** No crew overlaps and the chosen move stays within the preferred rule.

### S7 — Read a schedule interchange file (support)

**Turn-1 intent:** Carry calendar and dependency data through import.

**Fixtures:** A synthetic file with a lagged relationship and two calendar ids.

**Hidden checks:** Re-export retains the lag, durations and calendar assignments.

### S8 — Detect impossible constraints (reliability)

**Turn-1 intent:** Explain cycles and infeasible mandatory dates.

**Fixtures:** One cyclic graph and one insufficient calendar window.

**Hidden checks:** Both receive distinct diagnostics and no schedule is fabricated.

### S9 — Review a larger phasing plan (optimise)

**Turn-1 intent:** Track incremental recalculations after an approved edit.

**Fixtures:** A seeded project with a revised downstream dependency.

**Hidden checks:** Incremental schedule and clean calculation agree.

### S10 — Publish a progress review (add)

**Turn-1 intent:** Export a timeline, change summary and remaining questions.

**Fixtures:** A baseline with a late task and a disputed crew assumption.

**Hidden checks:** Every changed date maps to the right task and scenario.

[Source idea](https://github.com/KothiyalAkshat99/greenfield-ideas/blob/b3f641e74ab62e49843fb212992bb5cd830f8c2d/sitecpm.md)
