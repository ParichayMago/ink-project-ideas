# timetabler — School timetable planner

## Persona

School schedule coordinator

## Stack

- Language: Rust
- Build: cargo build --offline
- Test: cargo test --offline
- Marker: Cargo.toml
- Starter: Start with a Cargo binary with src/main.rs that prints the project name and a local smoke check.

Proposed dependencies by session
- S9: rand, rayon

## Product thinking

I build schedules around teachers, rooms and student choices. I need useful explanations when requests cannot all fit.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Represent classes and periods** (add) | Read teachers, rooms and class requirements. | Every requirement appears once in the input view. | A two-day synthetic timetable with six class requests. | From observed results | None new |
| 2 | **Build a conflict-free plan** (add) | Assign periods without double-booking rooms or teachers. | All requirements fit with zero conflicts. | A feasible schedule with one scarce teacher. | From observed results | None new |
| 3 | **Fit room requirements** (add) | Respect capacity and specialized room demands. | The lab session uses the equipped room. | Two rooms and one class needing lab equipment. | From observed results | None new |
| 4 | **Balance preferences** (add) | Optimize soft constraints while retaining hard ones. | The selected plan has the expected preference score. | Two feasible plans with different preferred early slots. | From observed results | None new |
| 5 | **Schedule option blocks** (support) | Keep compatible electives available to the same cohort. | The required pair never conflicts. | One paired elective with overlapping student choices. | From observed results | None new |
| 6 | **Handle temporary cover** (add) | Find a substitution for an absent teacher. | Only the available substitute is offered. | Two possible substitutes, one already teaching. | From observed results | None new |
| 7 | **Explain infeasible demand** (reliability) | Identify the smallest visible bottleneck for review. | The report identifies the common room constraint. | One room needed by three simultaneous mandatory sessions. | From observed results | None new |
| 8 | **Track manual overrides** (add) | Pin an agreed period while regenerating other assignments. | Lab period is stable and the new class receives a valid placement. | Pinned lab and newly added class request. | From observed results | None new |
| 9 | **Replan a larger cohort** (optimise) | Improve scheduling speed with seeded local search. | All hard checks pass and score stays within the stated bound. | A generated school day and one last-minute staffing change. | From observed results | rand, rayon |
| 10 | **Publish a scheduling package** (add) | Export teacher, room and student versions of the same timetable. | All views agree on period, room and teacher ids. | A schedule with one substitution and one elective choice. | From observed results | None new |

## Session plans

### S1 — Represent classes and periods (add)

**Turn-1 intent:** Read teachers, rooms and class requirements.

**Fixtures:** A two-day synthetic timetable with six class requests.

**Hidden checks:** Every requirement appears once in the input view.

### S2 — Build a conflict-free plan (add)

**Turn-1 intent:** Assign periods without double-booking rooms or teachers.

**Fixtures:** A feasible schedule with one scarce teacher.

**Hidden checks:** All requirements fit with zero conflicts.

### S3 — Fit room requirements (add)

**Turn-1 intent:** Respect capacity and specialized room demands.

**Fixtures:** Two rooms and one class needing lab equipment.

**Hidden checks:** The lab session uses the equipped room.

### S4 — Balance preferences (add)

**Turn-1 intent:** Optimize soft constraints while retaining hard ones.

**Fixtures:** Two feasible plans with different preferred early slots.

**Hidden checks:** The selected plan has the expected preference score.

### S5 — Schedule option blocks (support)

**Turn-1 intent:** Keep compatible electives available to the same cohort.

**Fixtures:** One paired elective with overlapping student choices.

**Hidden checks:** The required pair never conflicts.

### S6 — Handle temporary cover (add)

**Turn-1 intent:** Find a substitution for an absent teacher.

**Fixtures:** Two possible substitutes, one already teaching.

**Hidden checks:** Only the available substitute is offered.

### S7 — Explain infeasible demand (reliability)

**Turn-1 intent:** Identify the smallest visible bottleneck for review.

**Fixtures:** One room needed by three simultaneous mandatory sessions.

**Hidden checks:** The report identifies the common room constraint.

### S8 — Track manual overrides (add)

**Turn-1 intent:** Pin an agreed period while regenerating other assignments.

**Fixtures:** Pinned lab and newly added class request.

**Hidden checks:** Lab period is stable and the new class receives a valid placement.

### S9 — Replan a larger cohort (optimise)

**Turn-1 intent:** Improve scheduling speed with seeded local search.

**Fixtures:** A generated school day and one last-minute staffing change.

**Hidden checks:** All hard checks pass and score stays within the stated bound.

### S10 — Publish a scheduling package (add)

**Turn-1 intent:** Export teacher, room and student versions of the same timetable.

**Fixtures:** A schedule with one substitution and one elective choice.

**Hidden checks:** All views agree on period, room and teacher ids.

[Source idea](https://github.com/KothiyalAkshat99/greenfield-ideas/blob/b3f641e74ab62e49843fb212992bb5cd830f8c2d/timetabler.md)
