# incremental-build-system fixture plan

Generate or stage these samples before the corresponding session. Store the generator and
license details in the pipeline's asset manifest. Keep expected results with the checker.

| Session | Proposed samples |
| --- | --- |
| 1 | Use a diamond dependency. |
| 2 | Generate a header and consume it from two sources on a clean tree. |
| 3 | Change an indirectly included header and a build flag separately. |
| 4 | Run two independent slow tasks feeding one final consumer. |
| 5 | Interrupt a job while writing output, then rebuild concurrently. |
| 6 | Save a source file twice quickly. |
| 7 | Select two labeled compiler profiles. |
| 8 | Query reverse dependencies of one header. |
| 9 | Change a library used by two tests. |
| 10 | Trace one artifact. |
