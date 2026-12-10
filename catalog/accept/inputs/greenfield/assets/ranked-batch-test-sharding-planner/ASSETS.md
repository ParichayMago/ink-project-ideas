# ranked-batch-test-sharding-planner fixture plan

Generate or stage these samples before the corresponding session. Store the generator and
license details in the pipeline's asset manifest. Keep expected results with the checker.

| Session | Proposed samples |
| --- | --- |
| 1 | Six tests with measured durations. |
| 2 | Three workers and one long test. |
| 3 | Two large tests and one small worker. |
| 4 | Two suites sharing setup. |
| 5 | Two tests needing an exclusive resource. |
| 6 | New test beside measured suites. |
| 7 | One worker withdrawn during a run. |
| 8 | One unusually slow build. |
| 9 | Added test with duration change. |
| 10 | Pinned seeds and worker attributes. |
