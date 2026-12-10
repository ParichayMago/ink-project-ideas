# ranked-ui-interaction-trace-scrubber fixture plan

Generate or stage these samples before the corresponding session. Store the generator and
license details in the pipeline's asset manifest. Keep expected results with the checker.

| Session | Proposed samples |
| --- | --- |
| 1 | Key input and two paint events. |
| 2 | Two announcements after focus change. |
| 3 | Three frames with a dropped update. |
| 4 | One slow layout with unchanged other frames. |
| 5 | Two traces with one shifted paint. |
| 6 | Frame without expected accessibility event. |
| 7 | Synthetic private text field. |
| 8 | A long trace with one slow component. |
| 9 | Three windows sharing event ids. |
| 10 | Slow input and verified comparison. |
