# ranked-hermeticity-trace-report fixture plan

Generate or stage these samples before the corresponding session. Store the generator and
license details in the pipeline's asset manifest. Keep expected results with the checker.

| Session | Proposed samples |
| --- | --- |
| 1 | One build target reading three paths. |
| 2 | Compilation fork with inherited cwd. |
| 3 | One undeclared local config read. |
| 4 | Relative and absolute aliases. |
| 5 | Link inside tree to fixture outside. |
| 6 | One output-cache access and one source read. |
| 7 | Different temp paths with same content. |
| 8 | Missing end marker for one process. |
| 9 | Seeded trace with sparse external reads. |
| 10 | Build step with hidden config. |
