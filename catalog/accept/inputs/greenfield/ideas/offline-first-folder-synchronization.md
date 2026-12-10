# offline-first-folder-synchronization — Offline-first folder synchronization

## Persona

Field data manager who tests changes on a small, repeatable example before asking for more.

## Stack

- Language: Go
- Build: GOPROXY=off go build ./...
- Test: GOPROXY=off go test ./...
- Marker: go.mod
- Starter: Start with a Go module and a main package that prints the project name and a local smoke check.

## Product thinking

I work as a field data manager and need this tool for my local workflow. A small team edits local folders independently and reconciles them when devices reconnect. Concurrent renames, deletions, conflict preservation, partial transfers, and cross-platform filesystem rules have surprising interactions.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Two-device sync** (add) | Keep these two working folders in step and show what will change. | Compare final paths and hashes after two sync runs. Final exercise: Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — its content arrives under the new name on the other, the original peer receives that change, and both trees keep one copy. | Add, edit, rename and delete files on one side. | See S1 | None new |
| 2 | **Filters and filesystem differences** (add) | I want to sync a project between two machines with different filesystem rules. | Inspect the sync plan for excluded files and the reported behavior for any case collision. Final exercise: Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — the preview shows its inclusion status, the sibling produces no transfer, and both peers show the new effective rule. | Include a local-only cache and two similarly named files. | See S2 | None new |
| 3 | **Disconnected edits** (add) | We both edited the same file offline. Help us keep both versions. | Check that each side can recover every conflicting version. Final exercise: Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — reconciliation preserves the edited bytes, its distinct identity is reviewable, and the same conflict does not recur. | Edit versus edit, rename versus edit, and delete versus edit on separate peers. | See S3 | None new |
| 4 | **History and restore** (add) | I want yesterday’s copy of a file after today’s version already synced. | Hash the restored bytes and compare them with the saved middle revision. Final exercise: Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — its content preview matches the old bytes, the current file stays intact, and the second peer receives both intended contents. | Sync three distinguishable revisions and restore the middle one. | See S4 | None new |
| 5 | **Interrupted transfer** (reliability) | One laptop drops out halfway through syncing a large file. | Check no partial file replaces the old version, both hashes converge, and retry adds no duplicates. Final exercise: Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — partial data is distinguishable from complete output, the proposed destination reflects the change or requests review, and final bytes match the source hash. | Stop a transfer mid-file and resume it. | See S5 | None new |
| 6 | **Selective synchronization** (add) | Help me keep a small laptop useful without copying an entire archive. | Only selected contents are hydrated. Final exercise: Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — its entries stay discoverable, only that file becomes locally available, and the downloaded member remains readable. | Mark one subtree for local availability. | See S6 | None new |
| 7 | **Peer discovery and pairing** (add) | Help my own devices recognize the same shared workspace on a local network. | Only the selected share is offered. Final exercise: Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — its stable identity is recorded, the two candidates remain distinguishable, and the other peer gains no inherited pairing. | Pair two test peers deliberately. | See S7 | None new |
| 8 | **Bandwidth-aware transfers** (add) | I want background sync to respect the link while foreground work stays usable. | Sustained rate follows the configured budget. Final exercise: Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — individual progress is visible, the small file can finish, and its completed byte count progresses from the valid checkpoint. | Cap a transfer of a known file. | See S8 | None new |
| 9 | **Metadata fidelity** (add) | Help me move creative project folders without losing meaningful file metadata. | Supported fields match. Final exercise: Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — its intended mode arrives, metadata differences are tracked, and the limitation is reported for that entry. | Sync timestamps and selected attributes between two test trees. | See S9 | None new |
| 10 | **Status and repair console** (add) | Help me tell why two replicas say they are finished but still look different. | Discrepant paths have an attributable reason. Final exercise: Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — its error identifies the path, retry succeeds for that entry, and its content and transfer history stay unchanged. | Compare two deliberately divergent trees. | See S10 | None new |

## Session plans

### S1 — Two-device sync (add)

**Turn-1 intent:** Keep these two working folders in step and show what will change.

**Fixtures:** Add, edit, rename and delete files on one side.

**Hidden checks:** Compare final paths and hashes after two sync runs. Final exercise: Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — its content arrives under the new name on the other, the original peer receives that change, and both trees keep one copy.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Preview which side will change before syncing. | Compare the preview with actual written paths. |
| If syncing a second time repeats changes | Show which file identity or state changed after the first pass. | Compare plans and hashes across two otherwise idle syncs. |
| Preview matches the applied transfer | Keep an empty file distinct from a deletion. | Sync both cases and compare directory entries. |
| Empty and deleted files are distinct | Handle a directory rename as a coherent change. | Check child paths and file hashes. |
| Whole-directory moves keep valid child paths | Run a second sync without edits. | Compare change count and destination hashes. |
| The turn-five check passes | Can two peers rename an unchanged file? | Rename a file on one peer. Its content arrives under the new name on the other. |
| Its content arrives under the new name on the other | Help me edit the renamed copy. | Edit the renamed copy. The original peer receives that change. |
| If the turn-six result differs | Can we trace what happens when we rename a file on one peer? I expected this result — its content arrives under the new name on the other. | Record the discrepancy and retry the same steps after the fix. Confirm that its content arrives under the new name on the other. |
| The original peer receives that change | Next I want to sync again with no edits. | Sync again with no edits. Both trees keep one copy. |
| Both trees keep one copy | Can we compare the turn-five example with what happens when we sync again with no edits? I want to be able to repeat both on the next build. | On the earlier fixture, repeat the turn-five check. Compare change count and destination hashes. Then use the newer fixture to sync again with no edits and confirm that both trees keep one copy. |
| Both the earlier workflow and the turn-eight case pass | Show me both peer trees after the renamed file is edited and synced. | Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — its content arrives under the new name on the other, the original peer receives that change, and both trees keep one copy. |

### S2 — Filters and filesystem differences (add)

**Turn-1 intent:** I want to sync a project between two machines with different filesystem rules.

**Fixtures:** Include a local-only cache and two similarly named files.

**Hidden checks:** Inspect the sync plan for excluded files and the reported behavior for any case collision. Final exercise: Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — the preview shows its inclusion status, the sibling produces no transfer, and both peers show the new effective rule.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Exclude generated caches while keeping source files. | Edit both and inspect planned transfers. |
| If a filtered cache is treated as deleted | Keep exclusion distinct from an explicit deletion. | Narrow a filter and inspect destination files before and after the preview. |
| Cache changes stay excluded | Show me a case-only naming collision. | Use a case-insensitive test volume or simulated policy. |
| A case collision is visible | Make symlink treatment explicit. | Sync a relative link and inspect whether its target bytes were copied. |
| Link handling follows the chosen rule | Change a filter without silently deleting work. | Narrow the rule and inspect preview and existing local files. |
| The turn-five check passes | Can an excluded directory contain an included exception? | Configure one explicit file exception. The preview shows its inclusion status. |
| The preview shows its inclusion status | Can we change an excluded sibling? | Change an excluded sibling. The sibling produces no transfer. |
| If the turn-six result differs | Can we trace what happens when we configure one explicit file exception? I expected this result — the preview shows its inclusion status. | Repeat the turn-six test from its starting state. Confirm that the preview shows its inclusion status. |
| The sibling produces no transfer | I’d also like to remove the exception. | Remove the exception. Both peers show the new effective rule. |
| Both peers show the new effective rule | Can we keep a regression case for what happens when we remove the exception? I’d like it exercised alongside the opening example. | On the earlier fixture, repeat the turn-one check. Include a local-only cache and two similarly named files. Inspect the sync plan for excluded files and the reported behavior for any case collision. Then use the newer fixture to remove the exception and confirm that both peers show the new effective rule. |
| Both the earlier workflow and the turn-eight case pass | Give me a filter preview naming the exception and excluded sibling. | Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — the preview shows its inclusion status, the sibling produces no transfer, and both peers show the new effective rule. |

### S3 — Disconnected edits (add)

**Turn-1 intent:** We both edited the same file offline. Help us keep both versions.

**Fixtures:** Edit versus edit, rename versus edit, and delete versus edit on separate peers.

**Hidden checks:** Check that each side can recover every conflicting version. Final exercise: Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — reconciliation preserves the edited bytes, its distinct identity is reviewable, and the same conflict does not recur.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Keep both offline revisions identifiable. | Inspect contents and origin of both conflict copies. |
| If one concurrent edit disappears | Preserve both versions until I resolve this file. | Make conflicting edits on disconnected peers and recover each exact byte sequence. |
| Both competing byte sequences survive | Show a directory rename racing a child edit. | Compare the resolved tree with both starting histories. |
| A directory move can be reconciled with child edits | Let me choose a resolution once and propagate it. | Resolve on one peer and repeat sync both ways. |
| A recorded resolution reaches the second peer | Bring a third offline peer back later. | Verify an old edit cannot silently resurrect a resolved conflict. |
| The turn-five check passes | Can an offline rename meet an offline edit? | Rename on one peer and edit on another. Reconciliation preserves the edited bytes. |
| Reconciliation preserves the edited bytes | Now I’d like to add a second file under the old name. | Add a second file under the old name. Its distinct identity is reviewable. |
| If the turn-six result differs | Can we trace what happens when we rename on one peer and edit on another? I expected this result — reconciliation preserves the edited bytes. | Capture the failing case, then repeat it once after the change. Confirm that reconciliation preserves the edited bytes. |
| Its distinct identity is reviewable | Now help me repeat the resolved sync. | Repeat the resolved sync. The same conflict does not recur. |
| The same conflict does not recur | Can we keep the turn-three example working when we repeat the resolved sync? Give me a repeatable check for both. | On the earlier fixture, repeat the turn-three check. Compare the resolved tree with both starting histories. Then use the newer fixture to repeat the resolved sync and confirm that the same conflict does not recur. |
| Both the earlier workflow and the turn-eight case pass | Give me a conflict record distinguishing the edited file from the reused old name. | Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — reconciliation preserves the edited bytes, its distinct identity is reviewable, and the same conflict does not recur. |

### S4 — History and restore (add)

**Turn-1 intent:** I want yesterday’s copy of a file after today’s version already synced.

**Fixtures:** Sync three distinguishable revisions and restore the middle one.

**Hidden checks:** Hash the restored bytes and compare them with the saved middle revision. Final exercise: Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — its content preview matches the old bytes, the current file stays intact, and the second peer receives both intended contents.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Preview exactly what the restore will replace. | Compare version IDs and hashes before writing. |
| If restore overwrites the wrong path | Show the historical path and proposed destination separately. | Restore a renamed file beside its current version and verify both. |
| The proposed destination is unambiguous | Restore a renamed file to a different destination. | Check both current and restored paths. |
| Restoring a renamed file preserves the current copy | Make retention limits visible. | Expire the oldest revision and inspect which restores are available. |
| Version expiry is visible | Sync a restored version to another peer. | Check the restored bytes arrive as an intentional new change. |
| The turn-five check passes | Let me restore one file beside its latest version. | Choose an earlier revision. Its content preview matches the old bytes. |
| Its content preview matches the old bytes | What happens if we restore under a different name? | Restore under a different name. The current file stays intact. |
| If the turn-six result differs | Can we trace what happens when we choose an earlier revision? I expected this result — its content preview matches the old bytes. | Keep the original input and rerun the smallest failing step after the repair. Confirm that its content preview matches the old bytes. |
| The current file stays intact | Can we sync both names? | Sync both names. The second peer receives both intended contents. |
| The second peer receives both intended contents | Let’s keep a regression for the turn-four change alongside this case. It should catch a change where we sync both names and lose the expected result. | On the earlier fixture, repeat the turn-four check. Expire the oldest revision and inspect which restores are available. Then use the newer fixture to sync both names and confirm that the second peer receives both intended contents. |
| Both the earlier workflow and the turn-eight case pass | Show the current file and separate restored version on both peers. | Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — its content preview matches the old bytes, the current file stays intact, and the second peer receives both intended contents. |

### S5 — Interrupted transfer (reliability)

**Turn-1 intent:** One laptop drops out halfway through syncing a large file.

**Fixtures:** Stop a transfer mid-file and resume it.

**Hidden checks:** Check no partial file replaces the old version, both hashes converge, and retry adds no duplicates. Final exercise: Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — partial data is distinguishable from complete output, the proposed destination reflects the change or requests review, and final bytes match the source hash.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Resume a large transfer after the source was edited. | Verify the old partial content cannot be combined with the new file. |
| If a resume produces mixed file contents | Restart or verify blocks against the current source revision. | Modify the source during interruption and compare both completed file hashes. |
| A changed source invalidates stale partial data | Detect a damaged transferred block. | Change a byte in a disposable staging copy and inspect verification. |
| Corruption is detected before replacement | Make out-of-space recovery understandable. | Use a small test quota and verify the last complete file remains readable. |
| Space exhaustion leaves the last complete file readable | Retry both peers after reconnecting. | Compare final trees, hashes and a zero-change follow-up sync. |
| The turn-five check passes | Can a partial transfer resume across a rename? | Interrupt a large test-file transfer. Partial data is distinguishable from complete output. |
| Partial data is distinguishable from complete output | Help me rename the source before resuming. | Rename the source before resuming. The proposed destination reflects the change or requests review. |
| If the turn-six result differs | Can we trace what happens when we interrupt a large test-file transfer? I expected this result — partial data is distinguishable from complete output. | Record the discrepancy and retry the same steps after the fix. Confirm that partial data is distinguishable from complete output. |
| The proposed destination reflects the change or requests review | Next I want to resume against the verified source. | Resume against the verified source. Final bytes match the source hash. |
| Final bytes match the source hash | Can we compare the turn-five example with what happens when we resume against the verified source? I want to be able to repeat both on the next build. | On the earlier fixture, repeat the turn-five check. Compare final trees, hashes and a zero-change follow-up sync. Then use the newer fixture to resume against the verified source and confirm that final bytes match the source hash. |
| Both the earlier workflow and the turn-eight case pass | Give me transfer evidence identifying the renamed source and final verified bytes. | Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — partial data is distinguishable from complete output, the proposed destination reflects the change or requests review, and final bytes match the source hash. |

### S6 — Selective synchronization (add)

**Turn-1 intent:** Help me keep a small laptop useful without copying an entire archive.

**Fixtures:** Mark one subtree for local availability.

**Hidden checks:** Only selected contents are hydrated. Final exercise: Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — its entries stay discoverable, only that file becomes locally available, and the downloaded member remains readable.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Only selected contents are hydrated | Fetch one file on demand. | Open a placeholder. Its checksum matches the source. |
| If an unselected file looks deleted | Distinguish remote-only state from removal. | Compare a remote placeholder with a deleted file. |
| Its checksum matches the source | Evict a clean local copy. | Reopen the listing. Remote availability remains visible. |
| Remote availability remains visible | Protect unsynced edits from eviction. | Attempt cleanup after an offline edit. The local change is retained. |
| The local change is retained | Reconnect after policy changes. | Compare selected paths and unresolved local changes. |
| The turn-five check passes | Can one peer keep a folder on demand? | Mark a folder metadata-only. Its entries stay discoverable. |
| Its entries stay discoverable | Can we request one member? | Request one member. Only that file becomes locally available. |
| If the turn-six result differs | Can we trace what happens when we mark a folder metadata-only? I expected this result — its entries stay discoverable. | Repeat the turn-six test from its starting state. Confirm that its entries stay discoverable. |
| Only that file becomes locally available | I’d also like to go offline and open it. | Go offline and open it. The downloaded member remains readable. |
| The downloaded member remains readable | Can we keep a regression case for what happens when we go offline and open it? I’d like it exercised alongside the opening example. | On the earlier fixture, repeat the turn-one check. Mark one subtree for local availability. Only selected contents are hydrated. Then use the newer fixture to go offline and open it and confirm that the downloaded member remains readable. |
| Both the earlier workflow and the turn-eight case pass | Give me an offline inventory distinguishing the resident and on-demand files. | Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — its entries stay discoverable, only that file becomes locally available, and the downloaded member remains readable. |

### S7 — Peer discovery and pairing (add)

**Turn-1 intent:** Help my own devices recognize the same shared workspace on a local network.

**Fixtures:** Pair two test peers deliberately.

**Hidden checks:** Only the selected share is offered. Final exercise: Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — its stable identity is recorded, the two candidates remain distinguishable, and the other peer gains no inherited pairing.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Only the selected share is offered | Limit a share to one folder. | Advertise a sibling folder. The peer sees only the configured share. |
| If the wrong same-named share appears | Show peer and workspace identities separately. | Create matching display names with distinct IDs. |
| The peer sees only the configured share | Revoke an already paired peer. | Attempt a normal sync. The removed peer no longer participates. |
| The removed peer no longer participates | Reconnect after an address change. | Confirm identity. Existing history remains associated with the same peer. |
| Existing history remains associated with the same peer | Review the pairing history. | Match device IDs, share scope and revocation status. |
| The turn-five check passes | Can two test peers use the same display name? | Pair the intended local test peer. Its stable identity is recorded. |
| Its stable identity is recorded | Now I’d like to introduce another peer under the same display name. | Introduce another peer under the same display name. The two candidates remain distinguishable. |
| If the turn-six result differs | Can we trace what happens when we pair the intended local test peer? I expected this result — its stable identity is recorded. | Capture the failing case, then repeat it once after the change. Confirm that its stable identity is recorded. |
| The two candidates remain distinguishable | Now help me remove the original pairing. | Remove the original pairing. The other peer gains no inherited pairing. |
| The other peer gains no inherited pairing | Can we keep the turn-three example working when we remove the original pairing? Give me a repeatable check for both. | On the earlier fixture, repeat the turn-three check. Attempt a normal sync. The removed peer no longer participates. Then use the newer fixture to remove the original pairing and confirm that the other peer gains no inherited pairing. |
| Both the earlier workflow and the turn-eight case pass | Give me a pairing view that distinguishes two peers using one display name. | Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — its stable identity is recorded, the two candidates remain distinguishable, and the other peer gains no inherited pairing. |

### S8 — Bandwidth-aware transfers (add)

**Turn-1 intent:** I want background sync to respect the link while foreground work stays usable.

**Fixtures:** Cap a transfer of a known file.

**Hidden checks:** Sustained rate follows the configured budget. Final exercise: Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — individual progress is visible, the small file can finish, and its completed byte count progresses from the valid checkpoint.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Sustained rate follows the configured budget | Prioritize a small urgent file. | Queue it behind a large file. Completion order reflects priority. |
| If bursts consume the whole link | Show the measured window behind the limiter. | Compare short and sustained throughput. |
| Completion order reflects priority | Pause a metered connection. | Inspect transfers. Staged data remains reusable. |
| Staged data remains reusable | Allocate bandwidth across two peers. | Measure each stream. The total stays within the shared budget. |
| The total stays within the shared budget | Resume normal speed. | Verify file hashes and that no duplicate work remains. |
| The turn-five check passes | Can a short transfer finish beside a long one? | Queue a small file behind a throttled large file. Individual progress is visible. |
| Individual progress is visible | What happens if we pause the large file? | Pause the large file. The small file can finish. |
| If the turn-six result differs | Can we trace what happens when we queue a small file behind a throttled large file? I expected this result — individual progress is visible. | Keep the original input and rerun the smallest failing step after the repair. Confirm that individual progress is visible. |
| The small file can finish | Can we resume the large file? | Resume the large file. Its completed byte count progresses from the valid checkpoint. |
| Its completed byte count progresses from the valid checkpoint | Let’s keep a regression for the turn-four change alongside this case. It should catch a change where we resume the large file and lose the expected result. | On the earlier fixture, repeat the turn-four check. Measure each stream. The total stays within the shared budget. Then use the newer fixture to resume the large file and confirm that its completed byte count progresses from the valid checkpoint. |
| Both the earlier workflow and the turn-eight case pass | Show me when the small transfer finished relative to the paused large transfer. | Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — individual progress is visible, the small file can finish, and its completed byte count progresses from the valid checkpoint. |

### S9 — Metadata fidelity (add)

**Turn-1 intent:** Help me move creative project folders without losing meaningful file metadata.

**Fixtures:** Sync timestamps and selected attributes between two test trees.

**Hidden checks:** Supported fields match. Final exercise: Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — its intended mode arrives, metadata differences are tracked, and the limitation is reported for that entry.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Supported fields match | Handle an unsupported attribute. | Inspect the report. The mismatch is explicit. |
| If a timestamp change never settles | Show timestamp precision on both filesystems. | Round-trip a subsecond value twice. |
| The mismatch is explicit | Preserve an executable bit where supported. | Compare source and destination modes. Policy is consistent. |
| Policy is consistent | Treat hard links deliberately. | Sync two names for one file. Their relationship follows the chosen rule. |
| Their relationship follows the chosen rule | Audit a cross-platform copy. | Compare content hashes and a per-field metadata report. |
| The turn-five check passes | Can a sync preserve an executable marker? | Copy a marked script between supporting filesystems. Its intended mode arrives. |
| Its intended mode arrives | Help me change only the mode. | Change only the mode. Metadata differences are tracked. |
| If the turn-six result differs | Can we trace what happens when we copy a marked script between supporting filesystems? I expected this result — its intended mode arrives. | Record the discrepancy and retry the same steps after the fix. Confirm that its intended mode arrives. |
| Metadata differences are tracked | Next I want to sync to a fixture lacking that metadata. | Sync to a fixture lacking that metadata. The limitation is reported for that entry. |
| The limitation is reported for that entry | Can we compare the turn-five example with what happens when we sync to a fixture lacking that metadata? I want to be able to repeat both on the next build. | On the earlier fixture, repeat the turn-five check. Compare content hashes and a per-field metadata report. Then use the newer fixture to sync to a fixture lacking that metadata and confirm that the limitation is reported for that entry. |
| Both the earlier workflow and the turn-eight case pass | Prepare a metadata comparison for a supporting and a limited filesystem. | Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — its intended mode arrives, metadata differences are tracked, and the limitation is reported for that entry. |

### S10 — Status and repair console (add)

**Turn-1 intent:** Help me tell why two replicas say they are finished but still look different.

**Fixtures:** Compare two deliberately divergent trees.

**Hidden checks:** Discrepant paths have an attributable reason. Final exercise: Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — its error identifies the path, retry succeeds for that entry, and its content and transfer history stay unchanged.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Discrepant paths have an attributable reason | Separate pending from ignored files. | Apply a filter and pause transfers. Statuses differ. |
| If counts match while bytes differ | Inspect verified content IDs. | Change a file without changing its length. |
| Statuses differ | Retry only one failed item. | Introduce an unreadable test file. Successful items stay complete. |
| Successful items stay complete | Rebuild the local catalog from the filesystem. | Compare proposed actions. Existing conflicts are retained. |
| Existing conflicts are retained | Export a reconciliation report. | Verify every discrepancy has a path, state and latest decision. |
| The turn-five check passes | Can I investigate one stuck file without resyncing everything? | Induce a read error on one test file. Its error identifies the path. |
| Its error identifies the path | Can we repair its availability? | Repair its availability. Retry succeeds for that entry. |
| If the turn-six result differs | Can we trace what happens when we induce a read error on one test file? I expected this result — its error identifies the path. | Repeat the turn-six test from its starting state. Confirm that its error identifies the path. |
| Retry succeeds for that entry | I’d also like to inspect an untouched neighboring file. | Inspect an untouched neighboring file. Its content and transfer history stay unchanged. |
| Its content and transfer history stay unchanged | Can we keep a regression case for what happens when we inspect an untouched neighboring file? I’d like it exercised alongside the opening example. | On the earlier fixture, repeat the turn-one check. Compare two deliberately divergent trees. Discrepant paths have an attributable reason. Then use the newer fixture to inspect an untouched neighboring file and confirm that its content and transfer history stay unchanged. |
| Both the earlier workflow and the turn-eight case pass | Give me a repair report showing only the affected file was transferred. | Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — its error identifies the path, retry succeeds for that entry, and its content and transfer history stay unchanged. |

[Source idea](https://github.com/ParichayMago/ink-project-ideas/blob/main/large-projects/systems.md#38-offline-first-folder-synchronization)
