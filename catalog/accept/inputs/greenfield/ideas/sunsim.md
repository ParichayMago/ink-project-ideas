# sunsim — Home solar and storage simulator

## Persona

Home energy analyst

## Stack

- Language: Go
- Build: GOPROXY=off go build ./...
- Test: GOPROXY=off go test ./...
- Marker: go.mod
- Starter: Start with a Go module and a main package that prints the project name and a local smoke check.

Proposed dependencies by session
- S3: shopspring/decimal

## Product thinking

I compare hypothetical rooftop solar, household demand and battery schedules from local data. I need a transparent energy and cost balance.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Read household load and generation** (add) | Import interval readings with explicit units. | Daily sums match the supplied kWh totals. | A synthetic day of hourly loads and solar output. | From observed results | None new |
| 2 | **Calculate energy balance** (add) | Show imports, exports and self-consumption. | All flows conserve energy at every interval. | A small trace with exact daytime surplus and evening deficit. | From observed results | None new |
| 3 | **Apply a time-of-use tariff** (add) | Calculate charges and credits from a schedule. | Costs match manual sums for the input intervals. | Two tariff windows and a fixed export rate. | From observed results | shopspring/decimal |
| 4 | **Simulate battery dispatch** (add) | Track charge, discharge and total stored energy. | State stays inside bounds and energy losses reconcile. | A sequence exercising capacity and efficiency limits. | From observed results | None new |
| 5 | **Handle missing or uneven intervals** (support) | Make interpolation choices visible in reports. | Coverage and energy totals follow the declared policy. | One irregularly sampled day with a missing interval. | From observed results | None new |
| 6 | **Compare battery configurations** (add) | Show cost and throughput across battery sizes. | Each scenario shows the expected change in energy traded. | Identical inputs with two capacities and no storage. | From observed results | None new |
| 7 | **Search dispatch schedules** (optimise) | Compare known demand against a configurable objective. | The suggested cost equals the fixed reference within precision. | A toy tariff with a known feasible minimum-cost schedule. | From observed results | None new |
| 8 | **Report clock and tariff mismatches** (reliability) | Show duplicate local intervals and missing price data. | Unpriced intervals are identified and never priced implicitly. | A clock change with an uncovered tariff period. | From observed results | None new |
| 9 | **Prepare a scenario report** (add) | Separate measured inputs, assumptions and simulated outputs. | Each cost and flow figure ties back to its scenario. | Two installation assumptions and a complete input trace. | From observed results | None new |
| 10 | **Reuse a scenario from disk** (add) | Save inputs, selected schedule and result definitions. | A clean run reproduces the same energy balance and cost. | An exported case with a custom demand profile. | From observed results | None new |

## Session plans

### S1 — Read household load and generation (add)

**Turn-1 intent:** Import interval readings with explicit units.

**Fixtures:** A synthetic day of hourly loads and solar output.

**Hidden checks:** Daily sums match the supplied kWh totals.

### S2 — Calculate energy balance (add)

**Turn-1 intent:** Show imports, exports and self-consumption.

**Fixtures:** A small trace with exact daytime surplus and evening deficit.

**Hidden checks:** All flows conserve energy at every interval.

### S3 — Apply a time-of-use tariff (add)

**Turn-1 intent:** Calculate charges and credits from a schedule.

**Fixtures:** Two tariff windows and a fixed export rate.

**Hidden checks:** Costs match manual sums for the input intervals.

### S4 — Simulate battery dispatch (add)

**Turn-1 intent:** Track charge, discharge and total stored energy.

**Fixtures:** A sequence exercising capacity and efficiency limits.

**Hidden checks:** State stays inside bounds and energy losses reconcile.

### S5 — Handle missing or uneven intervals (support)

**Turn-1 intent:** Make interpolation choices visible in reports.

**Fixtures:** One irregularly sampled day with a missing interval.

**Hidden checks:** Coverage and energy totals follow the declared policy.

### S6 — Compare battery configurations (add)

**Turn-1 intent:** Show cost and throughput across battery sizes.

**Fixtures:** Identical inputs with two capacities and no storage.

**Hidden checks:** Each scenario shows the expected change in energy traded.

### S7 — Search dispatch schedules (optimise)

**Turn-1 intent:** Compare known demand against a configurable objective.

**Fixtures:** A toy tariff with a known feasible minimum-cost schedule.

**Hidden checks:** The suggested cost equals the fixed reference within precision.

### S8 — Report clock and tariff mismatches (reliability)

**Turn-1 intent:** Show duplicate local intervals and missing price data.

**Fixtures:** A clock change with an uncovered tariff period.

**Hidden checks:** Unpriced intervals are identified and never priced implicitly.

### S9 — Prepare a scenario report (add)

**Turn-1 intent:** Separate measured inputs, assumptions and simulated outputs.

**Fixtures:** Two installation assumptions and a complete input trace.

**Hidden checks:** Each cost and flow figure ties back to its scenario.

### S10 — Reuse a scenario from disk (add)

**Turn-1 intent:** Save inputs, selected schedule and result definitions.

**Fixtures:** An exported case with a custom demand profile.

**Hidden checks:** A clean run reproduces the same energy balance and cost.

[Source idea](https://github.com/KothiyalAkshat99/greenfield-ideas/blob/b3f641e74ab62e49843fb212992bb5cd830f8c2d/sunsim.md)
