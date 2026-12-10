# ranked-queue-delay-decomposition fixture plan

Generate or stage these samples before the corresponding session. Store the generator and
license details in the pipeline's asset manifest. Keep expected results with the checker.

| Session | Proposed samples |
| --- | --- |
| 1 | Five events across a queued request. |
| 2 | Wait, work and retry with checked times. |
| 3 | One retry and capped request. |
| 4 | Two spans with specified clock offsets. |
| 5 | Incomplete request with absent completion. |
| 6 | A slowdown isolated to retries. |
| 7 | Tail requests distributed across workers. |
| 8 | An example with approved redacted events. |
| 9 | Seeded data with late-arriving records. |
| 10 | Saved input and filter rules. |
