# pad-scope fixture plan

Generate or stage these samples before the corresponding session. Store the generator and
license details in the pipeline's asset manifest. Keep expected results with the checker.

| Session | Proposed samples |
| --- | --- |
| 1 | Prepare a synthetic one-second event stream. Axis X starts at 0.00, fluctuates within ±0.03, reaches 0.75 and returns. Button A goes down at 200 ms and up at 350 ms. Add an unplug at 900 ms. |
| 2 | Prepare a synthetic one-second event stream. Axis X starts at 0.00, fluctuates within ±0.03, reaches 0.75 and returns. Button A goes down at 200 ms and up at 350 ms. Add an unplug at 900 ms. |
| 3 | Prepare a synthetic one-second event stream. Axis X starts at 0.00, fluctuates within ±0.03, reaches 0.75 and returns. Button A goes down at 200 ms and up at 350 ms. Add an unplug at 900 ms. |
| 4 | A sweep with known near-center noise and one clipped extreme. |
| 5 | Two equivalent traces with different reported axis order. |
| 6 | Two profiles sharing a button assigned to two actions. |
| 7 | An injected four-millisecond queue delay in a synthetic replay. |
| 8 | A trace skipping event 12 and swapping 15 and 16. |
| 9 | A long fixture with one necessary axis motion and one button event. |
| 10 | A two-controller case with one documented incompatibility. |
