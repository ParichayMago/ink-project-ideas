# syntax-aware-merge-workbench — Syntax-aware merge workbench

## Persona

Integration engineer who tests changes on a small, repeatable example before asking for more.

## Stack

- Language: Rust
- Build: cargo build --offline
- Test: cargo test --offline
- Marker: Cargo.toml
- Starter: Start with a Cargo binary with src/main.rs that prints the project name and a local smoke check.

## Product thinking

I work as an integration engineer and need this tool for my local workflow. A maintainer merges two branches even when code moved, symbols changed name, and formatting obscures the diff. Syntax matching, provenance, ambiguous moves, conflict resolution, and round-tripping demand language-aware behavior.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Three-way review** (add) | Show me which parts of these two edits actually conflict. | Verify the automatic result and the unresolved range. Final exercise: Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — both edits appear in the merge, the overlap is surfaced, and unchanged neighboring paragraphs retain their bytes. | Use independent changes on two branches plus one overlapping expression. | See S1 | None new |
| 2 | **Comments and file representation** (add) | My source has carefully placed comments and mixed editing histories. Help me preserve them. | Check the comment still describes the right statement and untouched line endings survive. Final exercise: Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — its line is identifiable, the note still points to the intended content, and the stored line-ending policy is visible. | Merge independent edits around a distinctive comment and inspect the exact bytes. | See S2 | None new |
| 3 | **Moves and renames** (add) | One branch moved a function. The other edited it in place. Help me keep both intentions. | Check the unambiguous result and inspect the surfaced ambiguity. Final exercise: Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — the proposed result includes both, the match still identifies the intended source, and the independent content decision stays inspectable. | Apply the move/edit fixture and a second ambiguous duplicate. | See S3 | None new |
| 4 | **Cross-file review** (add) | Help me review a change that moves a symbol into another file. | Follow the edited caller to the moved definition and run the fixture’s example call. Final exercise: Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — review groups the linked changes, the incomplete change is identifiable, and both files use the same name. | Move a definition while the other branch edits one caller. | See S4 | None new |
| 5 | **Reviewable output** (add) | Let me revisit my merge decisions and give Git an ordinary file at the end. | Parse the output, compare comments and line endings, and run the fixture’s behavior tests. Final exercise: Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — applying it to the recorded base yields the reviewed bytes, applying the resolution leaves it untouched, and any base mismatch is visible. | Partially resolve, save, reopen, and finish. | See S5 | None new |
| 6 | **Language adapters** (add) | Let me add a second language without changing the merge decisions that already work. | Both intended changes survive. Final exercise: Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — changes identify the correct enclosing classes, matching still uses the intended symbols, and fallback is explicit for that file. | Merge independent edits in a second grammar. | See S6 | None new |
| 7 | **Directory-level conflicts** (reliability) | Help me reconcile two branches that reorganized the same folders. | The edit appears at the resolved path. Final exercise: Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — the path collision is identified, both trees remain present, and contents match their respective source trees. | Move a directory on one side and edit its contents on the other. | See S7 | None new |
| 8 | **Refactoring-aware review** (add) | Help me keep a method extraction and a behavioral fix to the original code. | The competing intentions are reviewable. Final exercise: Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — both choices remain reviewable, its scope stays distinct, and references resolve to the intended declaration. | Extract a helper on one branch and edit its former body on the other. | See S8 | None new |
| 9 | **Merge policy profiles** (add) | I want consistent treatment of generated files and human-edited source. | Every path shows its chosen strategy. Final exercise: Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — its chosen policy is visible, the default policy applies there, and both files use the default. | Apply local rules to a mixed tree. | See S9 | None new |
| 10 | **Conflict regression harness** (reliability) | Help me keep a difficult merge as a repeatable example. | Rerunning recreates the original dispute. Final exercise: Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — the expected conflict is recorded, the runner exposes the discrepancy, and the original conflict fixture passes. | Capture base, left and right inputs. | See S10 | None new |

## Session plans

### S1 — Three-way review (add)

**Turn-1 intent:** Show me which parts of these two edits actually conflict.

**Fixtures:** Use independent changes on two branches plus one overlapping expression.

**Hidden checks:** Verify the automatic result and the unresolved range. Final exercise: Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — both edits appear in the merge, the overlap is surfaced, and unchanged neighboring paragraphs retain their bytes.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Show both parents of this resolved line. | Check provenance on a line modified by only one branch. |
| If an independent edit becomes a conflict | Show the base range shared by the two changes. | Use separate function bodies and compare each parent’s intended result. |
| Each changed line has visible provenance | Keep an unrelated whitespace change separate. | Compare the parsed result and preserved formatting. |
| Formatting changes can be isolated | Let me resolve a conflict a piece at a time. | Accept one expression and inspect unresolved neighbors. |
| Partial resolution leaves the remaining conflict visible | Undo one decision without losing another. | Compare selected hunks and the resulting syntax tree. |
| The turn-five check passes | Can we combine edits on opposite sides of a blank line? | Change different paragraphs on two branches. Both edits appear in the merge. |
| Both edits appear in the merge | Now I’d like to change the same word on both branches. | Change the same word on both branches. The overlap is surfaced. |
| If the turn-six result differs | Can we trace what happens when we change different paragraphs on two branches? I expected this result — both edits appear in the merge. | Capture the failing case, then repeat it once after the change. Confirm that both edits appear in the merge. |
| The overlap is surfaced | Now help me choose a manual wording. | Choose a manual wording. Unchanged neighboring paragraphs retain their bytes. |
| Unchanged neighboring paragraphs retain their bytes | Can we keep the turn-three example working when we choose a manual wording? Give me a repeatable check for both. | On the earlier fixture, repeat the turn-three check. Compare the parsed result and preserved formatting. Then use the newer fixture to choose a manual wording and confirm that unchanged neighboring paragraphs retain their bytes. |
| Both the earlier workflow and the turn-eight case pass | Give me a review patch that preserves the untouched paragraphs exactly. | Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — both edits appear in the merge, the overlap is surfaced, and unchanged neighboring paragraphs retain their bytes. |

### S2 — Comments and file representation (add)

**Turn-1 intent:** My source has carefully placed comments and mixed editing histories. Help me preserve them.

**Fixtures:** Merge independent edits around a distinctive comment and inspect the exact bytes.

**Hidden checks:** Check the comment still describes the right statement and untouched line endings survive. Final exercise: Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — its line is identifiable, the note still points to the intended content, and the stored line-ending policy is visible.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Keep a trailing comment attached to its statement. | Move the statement on one branch and edit its value on the other. |
| If a comment moves to the wrong statement | Keep its attachment visible through the merge. | Move one commented statement and edit its neighbor on the other branch. |
| The comment follows the right statement | Distinguish a final newline change from a substantive edit. | Compare a single-line fixture with and without its newline. |
| Newline-only changes are recognizable | Preserve the chosen line-ending convention. | Merge edits made with LF and CRLF and inspect output bytes. |
| The chosen line ending survives the merge | Fall back clearly on a file the parser cannot read. | Give it incomplete syntax and verify all source text remains available. |
| The turn-five check passes | Can a comment follow a line-ending change? | Attach a review note beside a line in a CRLF file. Its line is identifiable. |
| Its line is identifiable | What happens if we normalize endings on a review copy? | Normalize endings on a review copy. The note still points to the intended content. |
| If the turn-six result differs | Can we trace what happens when we attach a review note beside a line in a CRLF file? I expected this result — its line is identifiable. | Keep the original input and rerun the smallest failing step after the repair. Confirm that its line is identifiable. |
| The note still points to the intended content | Can we restore the original representation? | Restore the original representation. The stored line-ending policy is visible. |
| The stored line-ending policy is visible | Let’s keep a regression for the turn-four change alongside this case. It should catch a change where we restore the original representation and lose the expected result. | On the earlier fixture, repeat the turn-four check. Merge edits made with LF and CRLF and inspect output bytes. Then use the newer fixture to restore the original representation and confirm that the stored line-ending policy is visible. |
| Both the earlier workflow and the turn-eight case pass | Show me the anchored comment on both line-ending representations. | Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — its line is identifiable, the note still points to the intended content, and the stored line-ending policy is visible. |

### S3 — Moves and renames (add)

**Turn-1 intent:** One branch moved a function. The other edited it in place. Help me keep both intentions.

**Fixtures:** Apply the move/edit fixture and a second ambiguous duplicate.

**Hidden checks:** Check the unambiguous result and inspect the surfaced ambiguity. Final exercise: Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — the proposed result includes both, the match still identifies the intended source, and the independent content decision stays inspectable.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Preview where the moved function came from. | Match origin and destination ranges in both parents. |
| If two similar functions get combined | Show me the candidate correspondences before matching the move. | Duplicate one body and confirm ambiguous matches remain reviewable. |
| The moved origin and destination match | Leave ambiguous duplicates open for review. | Duplicate a function then edit just one copy on the other side. |
| Ambiguous duplicates remain reviewable | Keep a rename from changing unrelated same-named locals. | Use two scopes and inspect both references. |
| An unrelated local keeps its name | Verify the combined result executes both intended changes. | Run a fixture with an observable moved call and edited return. |
| The turn-five check passes | Can a rename and a small edit travel together? | Rename one file on the left and edit it on the right. The proposed result includes both. |
| The proposed result includes both | Help me give a sibling a similar name. | Give a sibling a similar name. The match still identifies the intended source. |
| If the turn-six result differs | Can we trace what happens when we rename one file on the left and edit it on the right? I expected this result — the proposed result includes both. | Record the discrepancy and retry the same steps after the fix. Confirm that the proposed result includes both. |
| The match still identifies the intended source | Next I want to reject the rename. | Reject the rename. The independent content decision stays inspectable. |
| The independent content decision stays inspectable | Can we compare the turn-five example with what happens when we reject the rename? I want to be able to repeat both on the next build. | On the earlier fixture, repeat the turn-five check. Run a fixture with an observable moved call and edited return. Then use the newer fixture to reject the rename and confirm that the independent content decision stays inspectable. |
| Both the earlier workflow and the turn-eight case pass | Make a resolution preview identifying the rename and separate edit. | Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — the proposed result includes both, the match still identifies the intended source, and the independent content decision stays inspectable. |

### S4 — Cross-file review (add)

**Turn-1 intent:** Help me review a change that moves a symbol into another file.

**Fixtures:** Move a definition while the other branch edits one caller.

**Hidden checks:** Follow the edited caller to the moved definition and run the fixture’s example call. Final exercise: Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — review groups the linked changes, the incomplete change is identifiable, and both files use the same name.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Show the matching symbol across paths. | Inspect old/new paths and the resolved body. |
| If a cross-file move strands a caller | Trace that reference to the definition chosen by the merge. | Exercise the moved symbol from both old and newly edited call sites. |
| A cross-file definition is matched | Keep the imports that the two branches added independently. | Merge two new imported names without dropping either. |
| Independent imports survive | Highlight a reference still pointing to the old location. | Run a static check or fixture import on the merged tree. |
| Any stale reference can be located | Undo a cross-file decision together. | Confirm both definition and caller return to the earlier version. |
| The turn-five check passes | Can a symbol change span two files? | Rename a definition and one caller. Review groups the linked changes. |
| Review groups the linked changes | Can we exclude the caller from a test resolution? | Exclude the caller from a test resolution. The incomplete change is identifiable. |
| If the turn-six result differs | Can we trace what happens when we rename a definition and one caller? I expected this result — review groups the linked changes. | Repeat the turn-six test from its starting state. Confirm that review groups the linked changes. |
| The incomplete change is identifiable | I’d also like to restore the caller edit. | Restore the caller edit. Both files use the same name. |
| Both files use the same name | Can we keep a regression case for what happens when we restore the caller edit? I’d like it exercised alongside the opening example. | On the earlier fixture, repeat the turn-one check. Move a definition while the other branch edits one caller. Follow the edited caller to the moved definition and run the fixture’s example call. Then use the newer fixture to restore the caller edit and confirm that both files use the same name. |
| Both the earlier workflow and the turn-eight case pass | Give me a cross-file review with the definition and caller linked. | Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — review groups the linked changes, the incomplete change is identifiable, and both files use the same name. |

### S5 — Reviewable output (add)

**Turn-1 intent:** Let me revisit my merge decisions and give Git an ordinary file at the end.

**Fixtures:** Partially resolve, save, reopen, and finish.

**Hidden checks:** Parse the output, compare comments and line endings, and run the fixture’s behavior tests. Final exercise: Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — applying it to the recorded base yields the reviewed bytes, applying the resolution leaves it untouched, and any base mismatch is visible.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Keep unresolved decisions visible on reopen. | Save midway and count unresolved nodes in a new process. |
| If reopening loses a conflict decision | Keep each resolution tied to the same base and parent ranges. | Save a partly resolved merge and check accepted and pending choices. |
| Resolution state survives reopening | Write only the files I accepted. | Check completed and unfinished output paths separately. |
| Only accepted files are written | Compare the final merged file to both parents. | Inspect syntax, comments and intentional differences. |
| The merged output reflects the intended changes from both parents | Repeat the review from its saved decisions. | Export to a new directory and compare file bytes. |
| The turn-five check passes | Let me verify a merge by rebuilding it. | Export an accepted resolution. Applying it to the recorded base yields the reviewed bytes. |
| Applying it to the recorded base yields the reviewed bytes | Now I’d like to add an untracked file to the destination. | Add an untracked file to the destination. Applying the resolution leaves it untouched. |
| If the turn-six result differs | Can we trace what happens when we export an accepted resolution? I expected this result — applying it to the recorded base yields the reviewed bytes. | Capture the failing case, then repeat it once after the change. Confirm that applying it to the recorded base yields the reviewed bytes. |
| Applying the resolution leaves it untouched | Now help me apply to a changed base copy. | Apply to a changed base copy. Any base mismatch is visible. |
| Any base mismatch is visible | Can we keep the turn-three example working when we apply to a changed base copy? Give me a repeatable check for both. | On the earlier fixture, repeat the turn-three check. Check completed and unfinished output paths separately. Then use the newer fixture to apply to a changed base copy and confirm that any base mismatch is visible. |
| Both the earlier workflow and the turn-eight case pass | Give me a clean-base replay that reproduces the reviewed bytes. | Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — applying it to the recorded base yields the reviewed bytes, applying the resolution leaves it untouched, and any base mismatch is visible. |

### S6 — Language adapters (add)

**Turn-1 intent:** Let me add a second language without changing the merge decisions that already work.

**Fixtures:** Merge independent edits in a second grammar.

**Hidden checks:** Both intended changes survive. Final exercise: Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — changes identify the correct enclosing classes, matching still uses the intended symbols, and fallback is explicit for that file.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Both intended changes survive | Keep source trivia. | Move a commented declaration. Comments remain attributable. |
| If different node kinds match by accident | Show adapter-specific node identities. | Compare similarly shaped declarations of different kinds. |
| Comments remain attributable | Handle an unsupported language construct. | Inspect its fallback range. Untouched bytes survive. |
| Untouched bytes survive | Compare adapters on malformed source. | Use one incomplete declaration. Valid neighboring declarations stay reviewable. |
| Valid neighboring declarations stay reviewable | Run a compatibility suite. | Compare prior language results and round-tripped source bytes. |
| The turn-five check passes | Can a language adapter handle repeated method names? | Edit two classes with a method named run. Changes identify the correct enclosing classes. |
| Changes identify the correct enclosing classes | What happens if we reorder the classes? | Reorder the classes. Matching still uses the intended symbols. |
| If the turn-six result differs | Can we trace what happens when we edit two classes with a method named run? I expected this result — changes identify the correct enclosing classes. | Keep the original input and rerun the smallest failing step after the repair. Confirm that changes identify the correct enclosing classes. |
| Matching still uses the intended symbols | Can we introduce unsupported syntax in one file? | Introduce unsupported syntax in one file. Fallback is explicit for that file. |
| Fallback is explicit for that file | Let’s keep a regression for the turn-four change alongside this case. It should catch a change where we introduce unsupported syntax in one file and lose the expected result. | On the earlier fixture, repeat the turn-four check. Use one incomplete declaration. Valid neighboring declarations stay reviewable. Then use the newer fixture to introduce unsupported syntax in one file and confirm that fallback is explicit for that file. |
| Both the earlier workflow and the turn-eight case pass | Show me which class owns each matching method edit. | Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — changes identify the correct enclosing classes, matching still uses the intended symbols, and fallback is explicit for that file. |

### S7 — Directory-level conflicts (reliability)

**Turn-1 intent:** Help me reconcile two branches that reorganized the same folders.

**Fixtures:** Move a directory on one side and edit its contents on the other.

**Hidden checks:** The edit appears at the resolved path. Final exercise: Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — the path collision is identified, both trees remain present, and contents match their respective source trees.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| The edit appears at the resolved path | Handle a rename versus delete. | Inspect alternatives. Both branch intentions are visible. |
| If both paths appear as unrelated new files | Show the candidate move relationship. | Compare source identity across the rename. |
| Both branch intentions are visible | Keep two same-named files distinct. | Merge their parent directories. Contents remain recoverable. |
| Contents remain recoverable | Preview the planned file operations. | Cancel the merge. The working copy remains untouched. |
| The working copy remains untouched | Apply the reviewed operation set. | Compare final paths and file hashes with the preview. |
| The turn-five check passes | Can two directory moves collide? | Move separate directories to one destination name. The path collision is identified. |
| The path collision is identified | Help me choose a distinct destination for one. | Choose a distinct destination for one. Both trees remain present. |
| If the turn-six result differs | Can we trace what happens when we move separate directories to one destination name? I expected this result — the path collision is identified. | Record the discrepancy and retry the same steps after the fix. Confirm that the path collision is identified. |
| Both trees remain present | Next I want to inspect a same-named child in each. | Inspect a same-named child in each. Contents match their respective source trees. |
| Contents match their respective source trees | Can we compare the turn-five example with what happens when we inspect a same-named child in each? I want to be able to repeat both on the next build. | On the earlier fixture, repeat the turn-five check. Compare final paths and file hashes with the preview. Then use the newer fixture to inspect a same-named child in each and confirm that contents match their respective source trees. |
| Both the earlier workflow and the turn-eight case pass | Give me the resolved destination tree with both source identities visible. | Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — the path collision is identified, both trees remain present, and contents match their respective source trees. |

### S8 — Refactoring-aware review (add)

**Turn-1 intent:** Help me keep a method extraction and a behavioral fix to the original code.

**Fixtures:** Extract a helper on one branch and edit its former body on the other.

**Hidden checks:** The competing intentions are reviewable. Final exercise: Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — both choices remain reviewable, its scope stays distinct, and references resolve to the intended declaration.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| The competing intentions are reviewable | Preserve a changed call argument. | Inspect merged call sites. Arguments reflect the independent edit. |
| If a fix lands in the wrong duplicate | Show the source span and both candidate helpers. | Compare two near-identical helper bodies. |
| Arguments reflect the independent edit | Track a signature change across callers. | Run fixture type checks. Remaining inconsistencies are named. |
| Remaining inconsistencies are named | Keep a rejected mapping rejected. | Reopen the review. The rejected candidate stays distinguishable. |
| The rejected candidate stays distinguishable | Execute the merged behavior fixture. | Compare outputs for both intended changes. |
| The turn-five check passes | Can a parameter rename coexist with a body edit? | Rename a parameter on one side and edit a return expression on the other. Both choices remain reviewable. |
| Both choices remain reviewable | Can we add a nested variable with the old name? | Add a nested variable with the old name. Its scope stays distinct. |
| If the turn-six result differs | Can we trace what happens when we rename a parameter on one side and edit a return expression on the other? I expected this result — both choices remain reviewable. | Repeat the turn-six test from its starting state. Confirm that both choices remain reviewable. |
| Its scope stays distinct | I’d also like to accept the combined edit. | Accept the combined edit. References resolve to the intended declaration. |
| References resolve to the intended declaration | Can we keep a regression case for what happens when we accept the combined edit? I’d like it exercised alongside the opening example. | On the earlier fixture, repeat the turn-one check. Extract a helper on one branch and edit its former body on the other. The competing intentions are reviewable. Then use the newer fixture to accept the combined edit and confirm that references resolve to the intended declaration. |
| Both the earlier workflow and the turn-eight case pass | Give me a scope-aware comparison of the renamed parameter and nested name. | Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — both choices remain reviewable, its scope stays distinct, and references resolve to the intended declaration. |

### S9 — Merge policy profiles (add)

**Turn-1 intent:** I want consistent treatment of generated files and human-edited source.

**Fixtures:** Apply local rules to a mixed tree.

**Hidden checks:** Every path shows its chosen strategy. Final exercise: Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — its chosen policy is visible, the default policy applies there, and both files use the default.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Every path shows its chosen strategy | Keep generated-file rebuilds explicit. | Inspect a generated conflict. Its regeneration step is identified. |
| If a broad rule wins unexpectedly | Explain rule precedence for this path. | Compare a directory pattern and a single-file override. |
| Its regeneration step is identified | Preview policy changes without applying. | Switch profiles. Proposed resolutions differ predictably. |
| Proposed resolutions differ predictably | Disable a rule for one merge. | Reopen the project. The global policy is intact. |
| The global policy is intact | Export the active profile. | Repeat the fixture in a clean checkout and compare decisions. |
| The turn-five check passes | Let one directory use a different merge policy. | Apply a local rule to generated text. Its chosen policy is visible. |
| Its chosen policy is visible | Now I’d like to place a similar file outside the directory. | Place a similar file outside the directory. The default policy applies there. |
| If the turn-six result differs | Can we trace what happens when we apply a local rule to generated text? I expected this result — its chosen policy is visible. | Capture the failing case, then repeat it once after the change. Confirm that its chosen policy is visible. |
| The default policy applies there | Now help me remove the local rule. | Remove the local rule. Both files use the default. |
| Both files use the default | Can we keep the turn-three example working when we remove the local rule? Give me a repeatable check for both. | On the earlier fixture, repeat the turn-three check. Switch profiles. Proposed resolutions differ predictably. Then use the newer fixture to remove the local rule and confirm that both files use the default. |
| Both the earlier workflow and the turn-eight case pass | Show which rule selected the merge policy for each of the two files. | Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — its chosen policy is visible, the default policy applies there, and both files use the default. |

### S10 — Conflict regression harness (reliability)

**Turn-1 intent:** Help me keep a difficult merge as a repeatable example.

**Fixtures:** Capture base, left and right inputs.

**Hidden checks:** Rerunning recreates the original dispute. Final exercise: Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — the expected conflict is recorded, the runner exposes the discrepancy, and the original conflict fixture passes.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Rerunning recreates the original dispute | Store allowed alternative resolutions. | Test two equivalent outputs. Each accepted variant is identified. |
| If saved examples depend on local files | List every required fixture input. | Move the sample and rerun offline. |
| Each accepted variant is identified | Reduce an oversized example. | Remove unrelated declarations. The same conflict remains. |
| The same conflict remains | Measure false automatic resolutions. | Include a deliberately ambiguous case. It stays flagged for review. |
| It stays flagged for review | Compare resolver versions. | Produce per-fixture changes with links to the differing spans. |
| The turn-five check passes | Can the harness check rejected resolutions too? | Store a fixture with an intentionally unresolved region. The expected conflict is recorded. |
| The expected conflict is recorded | What happens if we change only the fixture expectation? | Change only the fixture expectation. The runner exposes the discrepancy. |
| If the turn-six result differs | Can we trace what happens when we store a fixture with an intentionally unresolved region? I expected this result — the expected conflict is recorded. | Keep the original input and rerun the smallest failing step after the repair. Confirm that the expected conflict is recorded. |
| The runner exposes the discrepancy | Can we restore the expectation? | Restore the expectation. The original conflict fixture passes. |
| The original conflict fixture passes | Let’s keep a regression for the turn-four change alongside this case. It should catch a change where we restore the expectation and lose the expected result. | On the earlier fixture, repeat the turn-four check. Include a deliberately ambiguous case. It stays flagged for review. Then use the newer fixture to restore the expectation and confirm that the original conflict fixture passes. |
| Both the earlier workflow and the turn-eight case pass | Give me a regression fixture that passes when the expected conflict is present. | Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — the expected conflict is recorded, the runner exposes the discrepancy, and the original conflict fixture passes. |

[Source idea](https://github.com/ParichayMago/ink-project-ideas/blob/main/large-projects/systems.md#36-syntax-aware-merge-workbench)
