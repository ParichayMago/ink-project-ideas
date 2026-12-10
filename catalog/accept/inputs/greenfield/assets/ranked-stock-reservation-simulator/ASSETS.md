# ranked-stock-reservation-simulator fixture plan

Generate or stage these samples before the corresponding session. Store the generator and
license details in the pipeline's asset manifest. Keep expected results with the checker.

| Session | Proposed samples |
| --- | --- |
| 1 | Two SKUs with test quantities. |
| 2 | Two carts competing for stock. |
| 3 | Virtual clock crosses one deadline. |
| 4 | Three units reserved and two shipped. |
| 5 | Payment event arrives after hold expiry. |
| 6 | Identical orders under two policies. |
| 7 | Duplicate order and cancellation events. |
| 8 | Seeded queue with replenishment lag. |
| 9 | Old and new hold durations. |
| 10 | Minimal partial-hold failure. |
