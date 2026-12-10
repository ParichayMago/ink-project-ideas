# batchcost — Bakery batch costing

## Persona

Bakery production planner

## Stack

- Language: C# / .NET 8
- Build: dotnet build --no-restore
- Test: dotnet run --project tests --no-restore
- Marker: batchcost.csproj
- Starter: Start with a .NET console project and a separate console-based test project restored from the local feed that prints the project name and a local smoke check.

Proposed dependencies by session
- S9: xUnit

## Product thinking

I cost recipes and fit them around ovens and mixers. I need to see how today's prices and batch sizes change the plan.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Cost a recipe** (add) | Calculate ingredient cost from package prices and recipe quantities. | Subtotal equals a hand-calculated cost per batch. | Three ingredients with known grams and package prices. | From observed results | None new |
| 2 | **Convert kitchen units** (support) | Convert volume and count measures using ingredient-specific information. | Each conversion uses its own density and missing density yields a clear error. | A cup of flour and a cup of water with different densities. | From observed results | None new |
| 3 | **Scale a batch** (add) | Change the target yield and round purchase quantities separately. | Recipe mass scales while shopping rounds to whole units. | Two batch sizes with one partial package. | From observed results | None new |
| 4 | **Plan mixer use** (add) | Split large orders into feasible mixer loads. | Every load fits and quantities sum to the order. | A dough order larger than a mixer bowl by one portion. | From observed results | None new |
| 5 | **Schedule ovens** (add) | Build a day plan with temperature changes and changeover times. | No oven overlaps and the changeover is included. | Two ovens and three batches sharing one temperature. | From observed results | None new |
| 6 | **Capture price history** (support) | Use effective dates for supplier prices. | The old order retains its historical cost. | One ingredient changes price after a recorded order. | From observed results | None new |
| 7 | **Track recipe revisions** (reliability) | Keep an order tied to the actual formulation used. | Reopening each order shows the correct version and totals. | Two recipe versions with different yields. | From observed results | None new |
| 8 | **Consolidate purchases** (add) | Combine ingredient needs across orders and shared inventory. | Purchase quantity subtracts the inventory exactly once. | Three orders and one partially used sack. | From observed results | None new |
| 9 | **Compare schedule alternatives** (add) | Show lateness and equipment utilization for a proposed plan. | Reported lateness and utilization match the schedule timestamps. | Two orders with competing deadlines and feasible alternatives. | From observed results | xUnit |
| 10 | **Share the production day** (support) | Export preparation, oven and purchasing views. | The export identifies it without inventing a price. | One late order with a missing supplier quote. | From observed results | None new |

## Session plans

### S1 — Cost a recipe (add)

**Turn-1 intent:** Calculate ingredient cost from package prices and recipe quantities.

**Fixtures:** Three ingredients with known grams and package prices.

**Hidden checks:** Subtotal equals a hand-calculated cost per batch.

### S2 — Convert kitchen units (support)

**Turn-1 intent:** Convert volume and count measures using ingredient-specific information.

**Fixtures:** A cup of flour and a cup of water with different densities.

**Hidden checks:** Each conversion uses its own density and missing density yields a clear error.

### S3 — Scale a batch (add)

**Turn-1 intent:** Change the target yield and round purchase quantities separately.

**Fixtures:** Two batch sizes with one partial package.

**Hidden checks:** Recipe mass scales while shopping rounds to whole units.

### S4 — Plan mixer use (add)

**Turn-1 intent:** Split large orders into feasible mixer loads.

**Fixtures:** A dough order larger than a mixer bowl by one portion.

**Hidden checks:** Every load fits and quantities sum to the order.

### S5 — Schedule ovens (add)

**Turn-1 intent:** Build a day plan with temperature changes and changeover times.

**Fixtures:** Two ovens and three batches sharing one temperature.

**Hidden checks:** No oven overlaps and the changeover is included.

### S6 — Capture price history (support)

**Turn-1 intent:** Use effective dates for supplier prices.

**Fixtures:** One ingredient changes price after a recorded order.

**Hidden checks:** The old order retains its historical cost.

### S7 — Track recipe revisions (reliability)

**Turn-1 intent:** Keep an order tied to the actual formulation used.

**Fixtures:** Two recipe versions with different yields.

**Hidden checks:** Reopening each order shows the correct version and totals.

### S8 — Consolidate purchases (add)

**Turn-1 intent:** Combine ingredient needs across orders and shared inventory.

**Fixtures:** Three orders and one partially used sack.

**Hidden checks:** Purchase quantity subtracts the inventory exactly once.

### S9 — Compare schedule alternatives (add)

**Turn-1 intent:** Show lateness and equipment utilization for a proposed plan.

**Fixtures:** Two orders with competing deadlines and feasible alternatives.

**Hidden checks:** Reported lateness and utilization match the schedule timestamps.

### S10 — Share the production day (support)

**Turn-1 intent:** Export preparation, oven and purchasing views.

**Fixtures:** One late order with a missing supplier quote.

**Hidden checks:** The export identifies it without inventing a price.

[Source idea](https://github.com/KothiyalAkshat99/greenfield-ideas/blob/b3f641e74ab62e49843fb212992bb5cd830f8c2d/batchcost.md)
