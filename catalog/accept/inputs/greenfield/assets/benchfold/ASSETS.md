# benchfold fixture plan

Generate or stage these samples before the corresponding session. Store the generator and
license details in the pipeline's asset manifest. Keep expected results with the checker.

| Session | Proposed samples |
| --- | --- |
| 1 | Use CSV rows with run, case, sample, duration, and unit. For case parse, baseline durations are 10, 10, 10, 10, 60 ms; candidate durations are 12, 12, 12, 12, 12 ms. Include a second case present on only one side. |
| 2 | Use CSV rows with run, case, sample, duration, and unit. For case parse, baseline durations are 10, 10, 10, 10, 60 ms; candidate durations are 12, 12, 12, 12, 12 ms. Include a second case present on only one side. |
| 3 | Use CSV rows with run, case, sample, duration, and unit. For case parse, baseline durations are 10, 10, 10, 10, 60 ms; candidate durations are 12, 12, 12, 12, 12 ms. Include a second case present on only one side. |
| 4 | Two exported runs with one renamed case and one legitimately removed case. |
| 5 | A known warm-up ramp followed by steady measurements. |
| 6 | Two similar runs that differ only in compiler settings. |
| 7 | A generated history with one transient spike and a permanent shift. |
| 8 | A saved report using a nondefault threshold and one borderline result. |
| 9 | A seeded project with one added run and known case correspondences. |
| 10 | Two reports referencing the same data with different filters. |
