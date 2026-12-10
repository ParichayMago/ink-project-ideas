# ranked-microcontroller-wake-up-budget-tracer fixture plan

Generate or stage these samples before the corresponding session. Store the generator and
license details in the pipeline's asset manifest. Keep expected results with the checker.

| Session | Proposed samples |
| --- | --- |
| 1 | Three scheduled wakes and one unexpected interrupt. |
| 2 | Fixed baseline and two measured virtual spikes. |
| 3 | Known time offset between streams. |
| 4 | Long quiescent region and short active run. |
| 5 | Same workload played under both. |
| 6 | An interrupt without source metadata. |
| 7 | Synthetic device timer wraps. |
| 8 | Extrapolation with declared variation. |
| 9 | Held-out virtual workload. |
| 10 | Selected wake group and calibrated reference. |
