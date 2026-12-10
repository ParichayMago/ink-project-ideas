# ranked-incremental-build-drift-watcher fixture plan

Generate or stage these samples before the corresponding session. Store the generator and
license details in the pipeline's asset manifest. Keep expected results with the checker.

| Session | Proposed samples |
| --- | --- |
| 1 | A deterministic two-target build. |
| 2 | One normalized and one unnormalized output. |
| 3 | Warm build omits a regenerated input. |
| 4 | Reordered independent compilation steps. |
| 5 | One approved timestamp field. |
| 6 | Three commits and one drift event. |
| 7 | One absent clean build. |
| 8 | Stopped watcher after first stage. |
| 9 | Hundred synthetic comparisons with three drifts. |
| 10 | One stale artifact and recorded input. |
