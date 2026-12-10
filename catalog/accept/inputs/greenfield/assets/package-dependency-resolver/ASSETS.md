# package-dependency-resolver fixture plan

Generate or stage these samples before the corresponding session. Store the generator and
license details in the pipeline's asset manifest. Keep expected results with the checker.

| Session | Proposed samples |
| --- | --- |
| 1 | Build a graph where picking the newest direct dependency first fails. |
| 2 | Add one conditional dependency for each of two synthetic targets. |
| 3 | Enable features with incompatible transitive bounds. |
| 4 | Make two workspace members depend on compatible ranges of one library. |
| 5 | Add unrelated newer releases and request a targeted update. |
| 6 | Import two releases with distinct metadata. |
| 7 | Two parents request different features. |
| 8 | Declare two providers. |
| 9 | Apply a local allowlist to a fixture graph. |
| 10 | Solve a layered graph with a known solution. |
