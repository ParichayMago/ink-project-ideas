# gtfskit fixture plan

Generate or stage these samples before the corresponding session. Store the generator and
license details in the pipeline's asset manifest. Keep expected results with the checker.

| Session | Proposed samples |
| --- | --- |
| 1 | A synthetic two-route feed with three stops per route. |
| 2 | A service cancelled on one date and added on another. |
| 3 | A trip at 24:15 plus a next-day trip at 00:15. |
| 4 | A stop with trips on separate branches and a skipped stop. |
| 5 | Two data versions with one change of each type. |
| 6 | Two possible connections, one below the transfer minimum. |
| 7 | One step-free path and a shorter inaccessible alternative. |
| 8 | An unknown stop id and a duplicated route key. |
| 9 | A generated city grid with a known best trip. |
| 10 | A new feed version awaiting review with two canceled trips. |
