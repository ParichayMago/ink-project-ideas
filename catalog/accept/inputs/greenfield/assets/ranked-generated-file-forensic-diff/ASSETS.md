# ranked-generated-file-forensic-diff fixture plan

Generate or stage these samples before the corresponding session. Store the generator and
license details in the pipeline's asset manifest. Keep expected results with the checker.

| Session | Proposed samples |
| --- | --- |
| 1 | Two generators with pinned inputs. |
| 2 | One dangling timestamp and one changed line. |
| 3 | Two outputs sharing a config. |
| 4 | One version that changes header formatting. |
| 5 | Isolated data file modification. |
| 6 | An artifact with no manifest. |
| 7 | Seeded cached artifact with stale dependency. |
| 8 | Three changed files with one cause. |
| 9 | One altered output in a generated project. |
| 10 | One generator bug and one intentional change. |
