# ranked-deterministic-fault-scheduler fixture plan

Generate or stage these samples before the corresponding session. Store the generator and
license details in the pipeline's asset manifest. Keep expected results with the checker.

| Session | Proposed samples |
| --- | --- |
| 1 | Five tasks on a virtual clock. |
| 2 | One virtual append and retry. |
| 3 | Two safe split points in a record. |
| 4 | A delayed event beside an independent task. |
| 5 | An interrupted write followed by reopen. |
| 6 | Two simultaneously ready tasks. |
| 7 | Ten irrelevant events around a failure. |
| 8 | Twenty identical seeds and parameters. |
| 9 | Earlier format lacking a seed field. |
| 10 | A minimal synthetic write failure. |
