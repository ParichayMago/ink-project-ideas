# heap-profiler-and-memory-explorer fixture plan

Generate or stage these samples before the corresponding session. Store the generator and
license details in the pipeline's asset manifest. Keep expected results with the checker.

| Session | Proposed samples |
| --- | --- |
| 1 | Use a fixture with known allocation sizes and call sites. |
| 2 | Compare a short deterministic workload with full and sampled capture. |
| 3 | Compare a bounded cache with a deliberately retained list. |
| 4 | Generate two paths sharing a caller and inspect their combined width. |
| 5 | Load a fixture graph with two owners and a cycle. |
| 6 | Group a fixture into short and long lifetimes. |
| 7 | Model a fixture with retained allocator pages. |
| 8 | Load a fixture with separate debug symbols. |
| 9 | Mark startup and steady state. |
| 10 | Capture a fixed workload into a bundle. |
