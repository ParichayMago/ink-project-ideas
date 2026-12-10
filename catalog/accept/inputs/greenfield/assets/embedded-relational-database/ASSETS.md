# embedded-relational-database fixture plan

Generate or stage these samples before the corresponding session. Store the generator and
license details in the pipeline's asset manifest. Keep expected results with the checker.

| Session | Proposed samples |
| --- | --- |
| 1 | Join two fixture tables with duplicate keys on the many side and a missing customer. |
| 2 | Add a nullable column to a populated table and read older rows. |
| 3 | Build an index, compare plans and returned rows, then update an indexed value and rerun both scan and index paths. |
| 4 | Pause a writer between two updates and query from a reader. |
| 5 | Interrupt a two-row transfer at controlled write boundaries. |
| 6 | Group a tiny ledger with duplicate keys. |
| 7 | Delete most records from a large fixture. |
| 8 | Roll back an inner edit. |
| 9 | Back up amid two-row transfers. |
| 10 | Run a known join. |
