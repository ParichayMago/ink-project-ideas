# embedded-relational-database — Embedded relational database

## Persona

Database developer who tests changes on a small, repeatable example before asking for more.

## Stack

- Language: Rust
- Build: cargo build --offline
- Test: cargo test --offline
- Marker: Cargo.toml
- Starter: Start with a Cargo binary with src/main.rs that prints the project name and a local smoke check.

## Product thinking

I work as a database developer and need this tool for my local workflow. An app developer embeds a transactional database in a local product and expects writes to survive crashes. Query planning, indexes, journaling, isolation, and schema evolution must preserve one consistent view.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Tables and queries** (add) | Let me store orders and ask which customers have unpaid balances. | Compare counts, totals, and NULL behavior by hand. Final exercise: Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — both rows appear, the other row stays unchanged, and the original duplicate remains. | Join two fixture tables with duplicate keys on the many side and a missing customer. | See S1 | None new |
| 2 | **Schema evolution** (add) | I need to change the data model without losing an existing customer’s orders. | Confirm pre-existing row IDs and balances survive and the newly nullable field is empty for those rows. Final exercise: Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — old rows read the migration’s intended value, it receives the default, and null handling follows the declared constraint. | Add a nullable column to a populated table and read older rows. | See S2 | None new |
| 3 | **Indexes and plans** (add) | The same query has slowed down as the order history grew. Help me understand it. | Build an index, compare plans and returned rows, then update an indexed value and rerun both scan and index paths. Final exercise: Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — all matching row IDs are returned once, other matching rows remain, and index and scan return the same ID set. | Build an index, compare plans and returned rows, then update an indexed value and rerun both scan and index paths. | See S3 | None new |
| 4 | **Concurrent readers and writers** (add) | Two parts of my app need to use the same data without seeing half an edit. | Read both balances during the pause and verify their total reflects a consistent snapshot. Final exercise: Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — the old reader keeps its snapshot, it sees the committed row, and later reads see the new value. | Pause a writer between two updates and query from a reader. | See S4 | None new |
| 5 | **Transactions and recovery** (reliability) | I need balances to stay consistent if the app loses power midway through a transfer. | Reopen and verify either complete transaction state, total balance, and committed rows. Final exercise: Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — the old key finds the row, the constraint failure leaves counts unchanged, and table and index agree on surviving rows. | Interrupt a two-row transfer at controlled write boundaries. | See S5 | None new |
| 6 | **Aggregation and grouping** (add) | Help me summarize a long ledger inside the database. | Totals match a handwritten result. Final exercise: Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — row count and non-null count differ as expected, non-null count becomes zero, and each aggregate uses only its own rows. | Group a tiny ledger with duplicate keys. | See S6 | None new |
| 7 | **Page storage and compaction** (add) | Help me reclaim space from an aging database. | Live and reclaimable space are reported separately. Final exercise: Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — the record remains absent, the new payload reads back intact, and remaining keys and payloads match the pre-compaction snapshot. | Delete most records from a large fixture. | See S7 | None new |
| 8 | **Savepoints** (add) | Let an app undo one part of a larger transaction. | Earlier uncommitted changes remain visible to the writer. Final exercise: Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — both edits are initially visible, the outer value returns, and reopening shows the outer value. | Roll back an inner edit. | See S8 | None new |
| 9 | **Backup and restore** (add) | Help me take a usable copy while the application keeps working. | Restored account totals are consistent. Final exercise: Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — the restored copy has one consistent snapshot, restored data excludes later commits, and source and restored databases can be queried independently. | Back up amid two-row transfers. | See S9 | None new |
| 10 | **Query execution diagnostics** (add) | Help me find which part of a query consumed its time. | Measured versus estimated row counts appear per stage. Final exercise: Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — operator row counts differ, changes in access path are visible, and logical rows match their pre-index results. | Run a known join. | See S10 | None new |

## Session plans

### S1 — Tables and queries (add)

**Turn-1 intent:** Let me store orders and ask which customers have unpaid balances.

**Fixtures:** Join two fixture tables with duplicate keys on the many side and a missing customer.

**Hidden checks:** Compare counts, totals, and NULL behavior by hand. Final exercise: Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — both rows appear, the other row stays unchanged, and the original duplicate remains.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Show customers with no matching order as well. | Compare inner and left joins on three hand-counted rows. |
| If a join silently drops a customer | Show what happens to this unmatched row. | Compare inner and left join results on the same known fixture. |
| The outer join includes the unmatched customer | Make NULL handling visible in a total. | Compare count of rows with count of non-NULL balances. |
| NULL handling matches the aggregate rule | Bind values without altering the query text. | Run the same statement with two distinct customer IDs. |
| Parameters can change independently | Reopen the database and repeat the join. | Compare row values using an explicit sort order. |
| The turn-five check passes | Can two equal values occupy separate rows? | Insert two equal values under different keys. Both rows appear. |
| Both rows appear | Help me update one by key. | Update one by key. The other row stays unchanged. |
| If the turn-six result differs | Can we trace what happens when we insert two equal values under different keys? I expected this result — both rows appear. | Record the discrepancy and retry the same steps after the fix. Confirm that both rows appear. |
| The other row stays unchanged | Next I want to delete the updated row. | Delete the updated row. The original duplicate remains. |
| The original duplicate remains | Can we compare the turn-five example with what happens when we delete the updated row? I want to be able to repeat both on the next build. | On the earlier fixture, repeat the turn-five check. Compare row values using an explicit sort order. Then use the newer fixture to delete the updated row and confirm that the original duplicate remains. |
| Both the earlier workflow and the turn-eight case pass | Give me a tiny table proving only the keyed duplicate changed. | Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — both rows appear, the other row stays unchanged, and the original duplicate remains. |

### S2 — Schema evolution (add)

**Turn-1 intent:** I need to change the data model without losing an existing customer’s orders.

**Fixtures:** Add a nullable column to a populated table and read older rows.

**Hidden checks:** Confirm pre-existing row IDs and balances survive and the newly nullable field is empty for those rows. Final exercise: Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — old rows read the migration’s intended value, it receives the default, and null handling follows the declared constraint.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Backfill a default deliberately. | Compare existing and newly inserted rows. |
| If a failed migration leaves a partial schema | Restore the last committed schema and rows together. | Stop before migration commit and reopen from a clean process. |
| Backfilled and new rows have the intended values | Reject a constraint that old rows violate. | Add a duplicate then inspect the migration failure. |
| Invalid new constraints are rejected | Keep a failed migration reversible. | Interrupt a test migration before commit and inspect the schema. |
| Failed migration leaves the prior schema usable | Open the upgraded database from a fresh process. | Check column types, row counts and foreign-key relationships. |
| The turn-five check passes | Can new rows use a new default? | Add a defaulted column to a populated table. Old rows read the migration’s intended value. |
| Old rows read the migration’s intended value | Can we insert a row without the column? | Insert a row without the column. It receives the default. |
| If the turn-six result differs | Can we trace what happens when we add a defaulted column to a populated table? I expected this result — old rows read the migration’s intended value. | Repeat the turn-six test from its starting state. Confirm that old rows read the migration’s intended value. |
| It receives the default | I’d also like to insert an explicit null. | Insert an explicit null. Null handling follows the declared constraint. |
| Null handling follows the declared constraint | Can we keep a regression case for what happens when we insert an explicit null? I’d like it exercised alongside the opening example. | On the earlier fixture, repeat the turn-one check. Add a nullable column to a populated table and read older rows. Confirm pre-existing row IDs and balances survive and the newly nullable field is empty for those rows. Then use the newer fixture to insert an explicit null and confirm that null handling follows the declared constraint. |
| Both the earlier workflow and the turn-eight case pass | Show the migrated, defaulted and explicitly null rows together. | Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — old rows read the migration’s intended value, it receives the default, and null handling follows the declared constraint. |

### S3 — Indexes and plans (add)

**Turn-1 intent:** The same query has slowed down as the order history grew. Help me understand it.

**Fixtures:** Build an index, compare plans and returned rows, then update an indexed value and rerun both scan and index paths.

**Hidden checks:** Build an index, compare plans and returned rows, then update an indexed value and rerun both scan and index paths. Final exercise: Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — all matching row IDs are returned once, other matching rows remain, and index and scan return the same ID set.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Explain why the planner chose a scan. | Compare narrow and broad predicates on known data. |
| If an indexed lookup disagrees with a scan | Trace the index entry for the updated key. | Change a key, inspect old and new lookups, and compare scan output. |
| The plan choice is explainable | Keep an index correct after deleting a row. | Compare an indexed lookup and forced scan. |
| Deleted rows disappear from indexed lookups | Make a composite index useful for a prefix query. | Inspect the plan and compare result rows. |
| Prefix queries can use the composite index | Rebuild the index without changing query answers. | Run a set of bounded range queries before and after. |
| The turn-five check passes | Can a range scan handle duplicate keys? | Index repeated values on a range boundary. All matching row IDs are returned once. |
| All matching row IDs are returned once | Now I’d like to delete one duplicate. | Delete one duplicate. Other matching rows remain. |
| If the turn-six result differs | Can we trace what happens when we index repeated values on a range boundary? I expected this result — all matching row IDs are returned once. | Capture the failing case, then repeat it once after the change. Confirm that all matching row IDs are returned once. |
| Other matching rows remain | Now help me run an equivalent full scan. | Run an equivalent full scan. Index and scan return the same ID set. |
| Index and scan return the same ID set | Can we keep the turn-three example working when we run an equivalent full scan? Give me a repeatable check for both. | On the earlier fixture, repeat the turn-three check. Compare an indexed lookup and forced scan. Then use the newer fixture to run an equivalent full scan and confirm that index and scan return the same ID set. |
| Both the earlier workflow and the turn-eight case pass | Give me the matching row IDs from the index scan and full scan. | Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — all matching row IDs are returned once, other matching rows remain, and index and scan return the same ID set. |

### S4 — Concurrent readers and writers (add)

**Turn-1 intent:** Two parts of my app need to use the same data without seeing half an edit.

**Fixtures:** Pause a writer between two updates and query from a reader.

**Hidden checks:** Read both balances during the pause and verify their total reflects a consistent snapshot. Final exercise: Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — the old reader keeps its snapshot, it sees the committed row, and later reads see the new value.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Show what an existing read transaction sees after commit. | Compare reads before commit and in a new transaction. |
| If a reader sees half a transfer | Keep its read view coherent across both row updates. | Pause a writer between updates and inspect the sum from the reader. |
| Read views remain coherent | Handle two writers targeting the same row. | Inspect wait, error or retry behavior and the final row. |
| Competing writers preserve a valid final row | Let a cancelled writer release its resources. | Cancel a waiting operation and check a subsequent writer proceeds. |
| Cancellation releases the waiting writer | Repeat the transaction ordering deterministically. | Use barriers and compare visible states to the documented isolation model. |
| The turn-five check passes | Can a reader keep a consistent snapshot? | Hold a read transaction across a writer commit. The old reader keeps its snapshot. |
| The old reader keeps its snapshot | What happens if we start another reader? | Start another reader. It sees the committed row. |
| If the turn-six result differs | Can we trace what happens when we hold a read transaction across a writer commit? I expected this result — the old reader keeps its snapshot. | Keep the original input and rerun the smallest failing step after the repair. Confirm that the old reader keeps its snapshot. |
| It sees the committed row | Can we close the old reader? | Close the old reader. Later reads see the new value. |
| Later reads see the new value | Let’s keep a regression for the turn-four change alongside this case. It should catch a change where we close the old reader and lose the expected result. | On the earlier fixture, repeat the turn-four check. Cancel a waiting operation and check a subsequent writer proceeds. Then use the newer fixture to close the old reader and confirm that later reads see the new value. |
| Both the earlier workflow and the turn-eight case pass | Show the same row from the old reader and the new reader. | Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — the old reader keeps its snapshot, it sees the committed row, and later reads see the new value. |

### S5 — Transactions and recovery (reliability)

**Turn-1 intent:** I need balances to stay consistent if the app loses power midway through a transfer.

**Fixtures:** Interrupt a two-row transfer at controlled write boundaries.

**Hidden checks:** Reopen and verify either complete transaction state, total balance, and committed rows. Final exercise: Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — the old key finds the row, the constraint failure leaves counts unchanged, and table and index agree on surviving rows.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Recover a committed transfer even before cleanup. | Stop after a durable commit and inspect both balances. |
| If recovery produces a mixed transaction | Show which durable boundary recovery used. | Interrupt before and after commit and compare both balances on each restart. |
| A committed transfer survives a restart | Discard an unfinished transaction on restart. | Stop before commit and compare the prior account totals. |
| Uncommitted changes are discarded | Let me reopen the recovered database twice without applying the transfer again. | Reopen twice after the same simulated interruption. |
| Repeated recovery gives the same balances | Check indexed and scanned balances after recovery. | Compare all accounts, the conserved total and committed transaction IDs. |
| The turn-five check passes | Can a failed transaction leave an index clean? | Change an indexed key then roll back. The old key finds the row. |
| The old key finds the row | Help me attempt a conflicting unique insert. | Attempt a conflicting unique insert. The constraint failure leaves counts unchanged. |
| If the turn-six result differs | Can we trace what happens when we change an indexed key then roll back? I expected this result — the old key finds the row. | Record the discrepancy and retry the same steps after the fix. Confirm that the old key finds the row. |
| The constraint failure leaves counts unchanged | Next I want to reopen the database. | Reopen the database. Table and index agree on surviving rows. |
| Table and index agree on surviving rows | Can we compare the turn-five example with what happens when we reopen the database? I want to be able to repeat both on the next build. | On the earlier fixture, repeat the turn-five check. Compare all accounts, the conserved total and committed transaction IDs. Then use the newer fixture to reopen the database and confirm that table and index agree on surviving rows. |
| Both the earlier workflow and the turn-eight case pass | Give me a rollback fixture I can query through both the table and index. | Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — the old key finds the row, the constraint failure leaves counts unchanged, and table and index agree on surviving rows. |

### S6 — Aggregation and grouping (add)

**Turn-1 intent:** Help me summarize a long ledger inside the database.

**Fixtures:** Group a tiny ledger with duplicate keys.

**Hidden checks:** Totals match a handwritten result. Final exercise: Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — row count and non-null count differ as expected, non-null count becomes zero, and each aggregate uses only its own rows.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Totals match a handwritten result | Add a filtered aggregate. | Apply a threshold. Only qualifying rows contribute. |
| If nULL keys disappear | Show how rows form groups. | Compare NULL keys with a literal empty-string key. |
| Only qualifying rows contribute | Order tied totals deterministically. | Add a secondary key. Repeated runs have the same order. |
| Repeated runs have the same order | Spill a large grouping to disk. | Lower its memory budget. Results match the in-memory run. |
| Results match the in-memory run | Compare grouped queries against a reference. | Check counts, sums and empty input cases. |
| The turn-five check passes | How do nulls affect grouped counts? | Group a mix of null and non-null values. Row count and non-null count differ as expected. |
| Row count and non-null count differ as expected | Can we filter away the only populated value? | Filter away the only populated value. Non-null count becomes zero. |
| If the turn-six result differs | Can we trace what happens when we group a mix of null and non-null values? I expected this result — row count and non-null count differ as expected. | Repeat the turn-six test from its starting state. Confirm that row count and non-null count differ as expected. |
| Non-null count becomes zero | I’d also like to add a second group. | Add a second group. Each aggregate uses only its own rows. |
| Each aggregate uses only its own rows | Can we keep a regression case for what happens when we add a second group? I’d like it exercised alongside the opening example. | On the earlier fixture, repeat the turn-one check. Group a tiny ledger with duplicate keys. Totals match a handwritten result. Then use the newer fixture to add a second group and confirm that each aggregate uses only its own rows. |
| Both the earlier workflow and the turn-eight case pass | Make me a grouped result showing the difference between the two count forms. | Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — row count and non-null count differ as expected, non-null count becomes zero, and each aggregate uses only its own rows. |

### S7 — Page storage and compaction (add)

**Turn-1 intent:** Help me reclaim space from an aging database.

**Fixtures:** Delete most records from a large fixture.

**Hidden checks:** Live and reclaimable space are reported separately. Final exercise: Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — the record remains absent, the new payload reads back intact, and remaining keys and payloads match the pre-compaction snapshot.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Live and reclaimable space are reported separately | Reclaim overflow values. | Delete a large payload. Orphan pages become reusable. |
| If compaction drops a retained row | Trace live page references. | Compare sorted surviving IDs before and after. |
| Orphan pages become reusable | Compact while preserving indexes. | Rerun point lookups. Results match scans. |
| Results match scans | Stop compaction midway. | Reopen a disposable copy. A complete valid version remains. |
| A complete valid version remains | Measure storage after reuse. | Insert new rows and compare file growth with the initial unused space. |
| The turn-five check passes | Can compaction reclaim a large deleted row? | Delete a large record then compact a copy. The record remains absent. |
| The record remains absent | Now I’d like to insert another large record. | Insert another large record. The new payload reads back intact. |
| If the turn-six result differs | Can we trace what happens when we delete a large record then compact a copy? I expected this result — the record remains absent. | Capture the failing case, then repeat it once after the change. Confirm that the record remains absent. |
| The new payload reads back intact | Now help me scan the compacted table. | Scan the compacted table. Remaining keys and payloads match the pre-compaction snapshot. |
| Remaining keys and payloads match the pre-compaction snapshot | Can we keep the turn-three example working when we scan the compacted table? Give me a repeatable check for both. | On the earlier fixture, repeat the turn-three check. Rerun point lookups. Results match scans. Then use the newer fixture to scan the compacted table and confirm that remaining keys and payloads match the pre-compaction snapshot. |
| Both the earlier workflow and the turn-eight case pass | Give me a compaction comparison keyed by surviving row identity. | Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — the record remains absent, the new payload reads back intact, and remaining keys and payloads match the pre-compaction snapshot. |

### S8 — Savepoints (add)

**Turn-1 intent:** Let an app undo one part of a larger transaction.

**Fixtures:** Roll back an inner edit.

**Hidden checks:** Earlier uncommitted changes remain visible to the writer. Final exercise: Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — both edits are initially visible, the outer value returns, and reopening shows the outer value.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Earlier uncommitted changes remain visible to the writer | Release an inner savepoint. | Roll back its parent. The merged inner changes roll back too. |
| If rolling back also removes the outer edit | Display nested savepoint boundaries. | Trace three labeled writes across two savepoints. |
| The merged inner changes roll back too | Include index changes. | Undo a key update. Old and new index lookups match the table. |
| Old and new index lookups match the table | Handle repeated savepoint names. | Use nested same-named marks. The documented target wins. |
| The documented target wins | Recover after an outer rollback. | Reopen and compare table and index contents. |
| The turn-five check passes | Let me roll back an inner savepoint. | Change one row before and after an inner savepoint. Both edits are initially visible. |
| Both edits are initially visible | What happens if we roll back just the inner edit? | Roll back just the inner edit. The outer value returns. |
| If the turn-six result differs | Can we trace what happens when we change one row before and after an inner savepoint? I expected this result — both edits are initially visible. | Keep the original input and rerun the smallest failing step after the repair. Confirm that both edits are initially visible. |
| The outer value returns | Can we commit the outer transaction? | Commit the outer transaction. Reopening shows the outer value. |
| Reopening shows the outer value | Let’s keep a regression for the turn-four change alongside this case. It should catch a change where we commit the outer transaction and lose the expected result. | On the earlier fixture, repeat the turn-four check. Use nested same-named marks. The documented target wins. Then use the newer fixture to commit the outer transaction and confirm that reopening shows the outer value. |
| Both the earlier workflow and the turn-eight case pass | Give me an inner rollback followed by a committed outer value. | Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — both edits are initially visible, the outer value returns, and reopening shows the outer value. |

### S9 — Backup and restore (add)

**Turn-1 intent:** Help me take a usable copy while the application keeps working.

**Fixtures:** Back up amid two-row transfers.

**Hidden checks:** Restored account totals are consistent. Final exercise: Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — the restored copy has one consistent snapshot, restored data excludes later commits, and source and restored databases can be queried independently.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Restored account totals are consistent | Restore into a different directory. | Start without the original files. The backup is self-contained. |
| If the backup mixes two commits | Show the read snapshot used for copying. | Compare restored row pairs against committed transaction IDs. |
| The backup is self-contained | Verify integrity before restore. | Damage a copied page. The diagnostic identifies corruption. |
| The diagnostic identifies corruption | Keep a series of incremental copies. | Restore the last chain. Row counts match the selected commit. |
| Row counts match the selected commit | Practice a full restore from scratch. | Compare schema, indexes and query answers. |
| The turn-five check passes | Can a backup include a consistent point in time? | Back up while a second connection writes. The restored copy has one consistent snapshot. |
| The restored copy has one consistent snapshot | Help me write more after backup completes. | Write more after backup completes. Restored data excludes later commits. |
| If the turn-six result differs | Can we trace what happens when we back up while a second connection writes? I expected this result — the restored copy has one consistent snapshot. | Record the discrepancy and retry the same steps after the fix. Confirm that the restored copy has one consistent snapshot. |
| Restored data excludes later commits | Next I want to restore into a separate directory. | Restore into a separate directory. Source and restored databases can be queried independently. |
| Source and restored databases can be queried independently | Can we compare the turn-five example with what happens when we restore into a separate directory? I want to be able to repeat both on the next build. | On the earlier fixture, repeat the turn-five check. Compare schema, indexes and query answers. Then use the newer fixture to restore into a separate directory and confirm that source and restored databases can be queried independently. |
| Both the earlier workflow and the turn-eight case pass | Show me a restored backup beside the source after its later write. | Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — the restored copy has one consistent snapshot, restored data excludes later commits, and source and restored databases can be queried independently. |

### S10 — Query execution diagnostics (add)

**Turn-1 intent:** Help me find which part of a query consumed its time.

**Fixtures:** Run a known join.

**Hidden checks:** Measured versus estimated row counts appear per stage. Final exercise: Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — operator row counts differ, changes in access path are visible, and logical rows match their pre-index results.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Measured versus estimated row counts appear per stage | Show temporary storage use. | Force a sort spill. Its stage reports written bytes. |
| If stage totals double-count work | Separate inclusive and self measurements. | Compare a two-stage plan with known input rows. |
| Its stage reports written bytes | Identify expensive repeated scans. | Use a correlated query. Invocation counts are visible. |
| Invocation counts are visible | Cancel one long report cleanly. | Interrupt execution. Subsequent queries still see intact data. |
| Subsequent queries still see intact data | Save an explain comparison. | Match plan stages across a statistics change. |
| The turn-five check passes | Show me where a filter discards rows. | Compare a selective predicate with a broad one. Operator row counts differ. |
| Operator row counts differ | Can we add an index? | Add an index. Changes in access path are visible. |
| If the turn-six result differs | Can we trace what happens when we compare a selective predicate with a broad one? I expected this result — operator row counts differ. | Repeat the turn-six test from its starting state. Confirm that operator row counts differ. |
| Changes in access path are visible | I’d also like to compare both result sets again. | Compare both result sets again. Logical rows match their pre-index results. |
| Logical rows match their pre-index results | Can we keep a regression case for what happens when we compare both result sets again? I’d like it exercised alongside the opening example. | On the earlier fixture, repeat the turn-one check. Run a known join. Measured versus estimated row counts appear per stage. Then use the newer fixture to compare both result sets again and confirm that logical rows match their pre-index results. |
| Both the earlier workflow and the turn-eight case pass | Give me a plan comparison with operator counts and resulting row IDs. | Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — operator row counts differ, changes in access path are visible, and logical rows match their pre-index results. |

[Source idea](https://github.com/ParichayMago/ink-project-ideas/blob/main/large-projects/systems.md#34-embedded-relational-database)
