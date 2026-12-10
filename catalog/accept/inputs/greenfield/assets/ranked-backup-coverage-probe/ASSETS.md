# ranked-backup-coverage-probe fixture plan

Generate or stage these samples before the corresponding session. Store the generator and
license details in the pipeline's asset manifest. Keep expected results with the checker.

| Session | Proposed samples |
| --- | --- |
| 1 | Files, directory, and empty file. |
| 2 | Two present paths and one omitted. |
| 3 | One moved byte-identical file. |
| 4 | Identical names with one changed byte. |
| 5 | Two files differing only by mode. |
| 6 | Nested selection with shared ancestor. |
| 7 | Same filename in two generations. |
| 8 | One unreadable test entry. |
| 9 | A seeded tree with known gaps. |
| 10 | Mixed pass, missing, and unreadable files. |
