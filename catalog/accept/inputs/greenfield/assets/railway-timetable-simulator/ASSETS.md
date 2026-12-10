# railway-timetable-simulator fixture plan

Generate or stage these samples before the corresponding session. Store the generator and
license details in the pipeline's asset manifest. Keep expected results with the checker.

| Session | Proposed samples |
| --- | --- |
| 1 | Verify each run time from the fixture and check that two opposing trains never occupy the same exclusive block. |
| 2 | Schedule two trains calling at a station with one available platform. |
| 3 | Add a junction and a five-minute delay. |
| 4 | Link two services with a minimum turnaround time. |
| 5 | Replay the same initial delay under two policies. |
| 6 | Load a small origin-destination matrix. |
| 7 | Close one block for a fixed window. |
| 8 | Schedule two trains approaching one occupied block. |
| 9 | Try alternatives for one departure. |
| 10 | Define a train departing before midnight. |
