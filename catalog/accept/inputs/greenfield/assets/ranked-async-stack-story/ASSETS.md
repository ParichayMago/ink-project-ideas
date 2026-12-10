# ranked-async-stack-story fixture plan

Generate or stage these samples before the corresponding session. Store the generator and
license details in the pipeline's asset manifest. Keep expected results with the checker.

| Session | Proposed samples |
| --- | --- |
| 1 | Three tasks with spawn and completion records. |
| 2 | Two children from one parent. |
| 3 | Task with one resumed await. |
| 4 | Interleaved workers on two clocks. |
| 5 | Incomplete recording with absent parent. |
| 6 | Canceled child with two finalizers. |
| 7 | Ten unrelated tasks and blocked waiter. |
| 8 | Modified scheduling fixture. |
| 9 | Seeded trace with sparse causal anchors. |
| 10 | Redacted replay of one causal chain. |
