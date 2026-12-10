# ranked-deterministic-embedded-concurrency-harness fixture plan

Generate or stage these samples before the corresponding session. Store the generator and
license details in the pipeline's asset manifest. Keep expected results with the checker.

| Session | Proposed samples |
| --- | --- |
| 1 | Known interrupt and application tasks. |
| 2 | Three deadlines and one queued write. |
| 3 | Two simultaneous interrupts. |
| 4 | Synthetic race in read and update. |
| 5 | Power cut after a staged write. |
| 6 | Two priority schemes on same input. |
| 7 | Five unrelated interrupts around a race. |
| 8 | Counter crosses maximum once. |
| 9 | Accepted regression with fixture and trace. |
| 10 | Older fixture missing priority default. |
