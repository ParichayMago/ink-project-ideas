# framecalc — Planar frame analysis

## Persona

Structural engineering tutor

## Stack

- Language: C# / .NET 8
- Build: dotnet build --no-restore
- Test: dotnet run --project tests --no-restore
- Marker: framecalc.csproj
- Starter: Start with a .NET console project and a separate console-based test project restored from the local feed that prints the project name and a local smoke check.

Proposed dependencies by session
- S6: Math.NET Numerics

## Product thinking

I teach simplified frame analysis with known solutions. I need an offline tool that makes load, reactions and modeling assumptions inspectable.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Solve a simple beam** (add) | Calculate support reactions and displacement under basic loads. | Reaction and midpoint displacement match the closed-form example. | A simply supported beam with one central point load. | From observed results | None new |
| 2 | **Handle a two-dimensional frame** (add) | Include axial and bending effects in member results. | Response agrees with an independent reference solution. | A small portal frame with a lateral load. | From observed results | None new |
| 3 | **Model different support conditions** (support) | Represent pinned, fixed and released ends explicitly. | The computed moments vanish at intended releases. | Two equivalent beam examples with different end releases. | From observed results | None new |
| 4 | **Group loading cases** (add) | Compare distinct loading scenarios and their combinations. | Resultants match weighted sums of the available cases. | Dead and imposed load cases with explicit combination factors. | From observed results | None new |
| 5 | **Review member forces** (add) | Show continuous member positions, extrema and sign conventions. | The report locates the peak and labels the sign convention. | A uniformly loaded beam with a known peak moment. | From observed results | None new |
| 6 | **Describe timber checks as teaching examples** (support) | Run a configurable comparison of member demand and capacity. | Ratios reproduce the worksheet values with assumptions visible. | A synthetic worksheet with stated demonstration properties. | From observed results | Math.NET Numerics |
| 7 | **Diagnose unstable models** (reliability) | Catch mechanisms and missing restraints before results are displayed. | Both identify the unstable degrees of freedom. | A disconnected frame and a model without enough supports. | From observed results | None new |
| 8 | **Compare design variants** (add) | Retain distinct input revisions and compare their results. | The report attributes the changed response to the revised member. | Two portal frames with one changed member property. | From observed results | None new |
| 9 | **Analyze larger examples** (optimise) | Run generated frame families and report reference discrepancies. | Solutions preserve symmetry within tolerance. | A set of repeated bays with known symmetry. | From observed results | None new |
| 10 | **Write a reproducible analysis report** (add) | Include geometry, inputs, limits and results for each case. | A reader can reproduce accepted cases and distinguish rejected ones. | A versioned teaching example with one rejected load scenario. | From observed results | None new |

## Session plans

### S1 — Solve a simple beam (add)

**Turn-1 intent:** Calculate support reactions and displacement under basic loads.

**Fixtures:** A simply supported beam with one central point load.

**Hidden checks:** Reaction and midpoint displacement match the closed-form example.

### S2 — Handle a two-dimensional frame (add)

**Turn-1 intent:** Include axial and bending effects in member results.

**Fixtures:** A small portal frame with a lateral load.

**Hidden checks:** Response agrees with an independent reference solution.

### S3 — Model different support conditions (support)

**Turn-1 intent:** Represent pinned, fixed and released ends explicitly.

**Fixtures:** Two equivalent beam examples with different end releases.

**Hidden checks:** The computed moments vanish at intended releases.

### S4 — Group loading cases (add)

**Turn-1 intent:** Compare distinct loading scenarios and their combinations.

**Fixtures:** Dead and imposed load cases with explicit combination factors.

**Hidden checks:** Resultants match weighted sums of the available cases.

### S5 — Review member forces (add)

**Turn-1 intent:** Show continuous member positions, extrema and sign conventions.

**Fixtures:** A uniformly loaded beam with a known peak moment.

**Hidden checks:** The report locates the peak and labels the sign convention.

### S6 — Describe timber checks as teaching examples (support)

**Turn-1 intent:** Run a configurable comparison of member demand and capacity.

**Fixtures:** A synthetic worksheet with stated demonstration properties.

**Hidden checks:** Ratios reproduce the worksheet values with assumptions visible.

### S7 — Diagnose unstable models (reliability)

**Turn-1 intent:** Catch mechanisms and missing restraints before results are displayed.

**Fixtures:** A disconnected frame and a model without enough supports.

**Hidden checks:** Both identify the unstable degrees of freedom.

### S8 — Compare design variants (add)

**Turn-1 intent:** Retain distinct input revisions and compare their results.

**Fixtures:** Two portal frames with one changed member property.

**Hidden checks:** The report attributes the changed response to the revised member.

### S9 — Analyze larger examples (optimise)

**Turn-1 intent:** Run generated frame families and report reference discrepancies.

**Fixtures:** A set of repeated bays with known symmetry.

**Hidden checks:** Solutions preserve symmetry within tolerance.

### S10 — Write a reproducible analysis report (add)

**Turn-1 intent:** Include geometry, inputs, limits and results for each case.

**Fixtures:** A versioned teaching example with one rejected load scenario.

**Hidden checks:** A reader can reproduce accepted cases and distinguish rejected ones.

[Source idea](https://github.com/KothiyalAkshat99/greenfield-ideas/blob/b3f641e74ab62e49843fb212992bb5cd830f8c2d/framecalc.md)
