# translation-workbench — Translation workbench

## Persona

Technical translator who tests changes on a small, repeatable example before asking for more.

## Stack

- Language: Python
- Build: python3 -m compileall -q src
- Test: python3 -m unittest discover -s tests
- Marker: pyproject.toml
- Starter: Start with a pyproject.toml, src/main.py, and a unittest folder that prints the project name and a local smoke check.

## Product thinking

I work as a technical translator and need this tool for my local workflow. A translator revises long manuals while preserving formatting tags, terminology, and approved translations. Segment alignment, translation memory, placeholder constraints, and source revisions can silently corrupt deliverables.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Segment and translate** (add) | Put the source and my translation side by side without losing inline markup. | Export and check markup nesting and placeholder identity. Final exercise: Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — both halves keep source order, the first stays unfinished, and translated text remains associated with its source span. | Translate a paragraph containing bold text and a numbered placeholder. | See S1 | None new |
| 2 | **Glossary and terminology** (add) | Help a team use the same words throughout a manual. | Compare the suggestion for each sentence and the warning on the forbidden form. Final exercise: Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — its use raises a terminology issue, the issue clears, and handling follows the project’s protection rule. | Enter an approved term, a forbidden variant and two matching source sentences. | See S2 | None new |
| 3 | **Translation memory** (add) | This manual repeats itself with tiny changes. Help me reuse approved wording. | Verify provenance and the highlighted difference. Final exercise: Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — both translations are identifiable, only the active segment changes, and its saved translation remains available. | Approve one segment, then compare an exact duplicate and a near match with a changed number. | See S3 | None new |
| 4 | **Quality review** (add) | I want a review pass that catches the mistakes readers notice. | Locate all three seeded findings and verify a clean neighboring segment has none. Final exercise: Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — its waiver records the segment, the new occurrence is flagged, and its earlier waiver can be reviewed. | Introduce a missing unit, unmatched tag and duplicated space in separate segments. | See S4 | None new |
| 5 | **Revised source** (add) | A new manual arrived halfway through. Show me what actually needs another pass. | Check retained approvals, the review queue, and the rebuilt document’s order. Final exercise: Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — the old translation remains traceable, the second remains independently pending, and conflicting translations are surfaced for review. | Insert, split and edit three source segments. | See S5 | None new |
| 6 | **Bilingual file interchange** (support) | Help a translator take a job into another desktop editor and bring it back. | Source, target and IDs survive. Final exercise: Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — both IDs appear, reimport preserves their identities, and import flags the affected segment. | Round-trip three tagged segments. | See S6 | None new |
| 7 | **Terminology extraction** (add) | Help me discover recurring terms before beginning a technical translation. | Repeated candidate phrases can be traced to occurrences. Final exercise: Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — source occurrences back each candidate, its component words stay independently reviewable, and its candidate frequency updates. | Analyze a manual with planted terms. | See S7 | None new |
| 8 | **Batch concordance** (add) | Let me see how a phrase was translated across several past projects. | Each source match opens its paired target. Final exercise: Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — matching segments name their files, drafts disappear, and its surrounding segments belong to that file. | Search parallel archives. | See S8 | None new |
| 9 | **Offline review reconciliation** (add) | Two reviewers edited the same translation package. Help me combine their decisions. | Both approved revisions survive. Final exercise: Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — both changes are identifiable, the term decision stays open, and the accepted punctuation is not duplicated. | Merge independent segment edits. | See S9 | None new |
| 10 | **Project planning and leverage** (add) | Help me estimate a translation job from the material already approved. | Exact, fuzzy and new segments have separate counts. Final exercise: Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — repetitions are broken out, its leverage category updates, and the baseline counts return. | Analyze a small job against known memory. | See S10 | None new |

## Session plans

### S1 — Segment and translate (add)

**Turn-1 intent:** Put the source and my translation side by side without losing inline markup.

**Fixtures:** Translate a paragraph containing bold text and a numbered placeholder.

**Hidden checks:** Export and check markup nesting and placeholder identity. Final exercise: Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — both halves keep source order, the first stays unfinished, and translated text remains associated with its source span.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Keep punctuation next to its inline tag. | Export and inspect a phrase spanning bold and plain text. |
| If a translated document loses a placeholder | Show which token disappeared on the way back to the file. | Round-trip a sentence with two numbered placeholders in reversed grammatical order. |
| Inline punctuation survives export | Let me split a segment where a sentence was misidentified. | Compare both source spans and reconstructed text. |
| A bad segment break can be corrected | Help me restore a missing placeholder. | Remove one numbered placeholder and verify the warning clears after repair. |
| Missing placeholders can be restored | Resume translation at the first unfinished segment. | Reopen and check approval and cursor position. |
| The turn-five check passes | Can I split a segment then change my mind? | Split one bilingual segment. Both halves keep source order. |
| Both halves keep source order | Now I’d like to translate only the second half. | Translate only the second half. The first stays unfinished. |
| If the turn-six result differs | Can we trace what happens when we split one bilingual segment? I expected this result — both halves keep source order. | Capture the failing case, then repeat it once after the change. Confirm that both halves keep source order. |
| The first stays unfinished | Now help me merge them again. | Merge them again. Translated text remains associated with its source span. |
| Translated text remains associated with its source span | Can we keep the turn-three example working when we merge them again? Give me a repeatable check for both. | On the earlier fixture, repeat the turn-three check. Compare both source spans and reconstructed text. Then use the newer fixture to merge them again and confirm that translated text remains associated with its source span. |
| Both the earlier workflow and the turn-eight case pass | Give the reviewer a segment history across the split and merge. | Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — both halves keep source order, the first stays unfinished, and translated text remains associated with its source span. |

### S2 — Glossary and terminology (add)

**Turn-1 intent:** Help a team use the same words throughout a manual.

**Fixtures:** Enter an approved term, a forbidden variant and two matching source sentences.

**Hidden checks:** Compare the suggestion for each sentence and the warning on the forbidden form. Final exercise: Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — its use raises a terminology issue, the issue clears, and handling follows the project’s protection rule.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Show the term while I translate its sentence. | Inspect matches with and without punctuation. |
| If an approved term matches the middle of unrelated words | Expose the glossary’s matching boundaries. | Compare an exact term with a longer word containing it. |
| Glossary hits appear in context | Distinguish a product name from the ordinary word. | Add a case-sensitive glossary entry and compare occurrences. |
| Case distinguishes the intended sense | Let me justify a one-time exception. | Approve an exception and verify another occurrence still warns. |
| A local exception does not mute other findings | Share a glossary revision. | Reopen it in a second profile and compare term IDs and notes. |
| The turn-five check passes | Can a term have a forbidden translation? | Mark an outdated translation as forbidden. Its use raises a terminology issue. |
| Its use raises a terminology issue | What happens if we substitute the preferred term? | Substitute the preferred term. The issue clears. |
| If the turn-six result differs | Can we trace what happens when we mark an outdated translation as forbidden? I expected this result — its use raises a terminology issue. | Keep the original input and rerun the smallest failing step after the repair. Confirm that its use raises a terminology issue. |
| The issue clears | Can we leave the same word inside a protected code span? | Leave the same word inside a protected code span. Handling follows the project’s protection rule. |
| Handling follows the project’s protection rule | Let’s keep a regression for the turn-four change alongside this case. It should catch a change where we leave the same word inside a protected code span and lose the expected result. | On the earlier fixture, repeat the turn-four check. Approve an exception and verify another occurrence still warns. Then use the newer fixture to leave the same word inside a protected code span and confirm that handling follows the project’s protection rule. |
| Both the earlier workflow and the turn-eight case pass | Save a glossary check showing the preferred term in running text. | Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — its use raises a terminology issue, the issue clears, and handling follows the project’s protection rule. |

### S3 — Translation memory (add)

**Turn-1 intent:** This manual repeats itself with tiny changes. Help me reuse approved wording.

**Fixtures:** Approve one segment, then compare an exact duplicate and a near match with a changed number.

**Hidden checks:** Verify provenance and the highlighted difference. Final exercise: Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — both translations are identifiable, only the active segment changes, and its saved translation remains available.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Show where an exact match originally came from. | Inspect source document and approval state. |
| If a near match looks approved automatically | Keep the changed number and approval decision visible. | Compare exact and altered-quantity segments in the approval queue. |
| The approved source can be traced | Highlight just the number that changed. | Compare a near match with an altered quantity. |
| A changed number stands out | Let me edit a proposal without rewriting its source entry. | Accept with changes and inspect the two records. |
| An edited proposal leaves its source entry intact | Resolve two approved translations of the same text. | Check selection and provenance after reopening. |
| The turn-five check passes | Can context distinguish matching sentences? | Reuse one source sentence in two contexts. Both translations are identifiable. |
| Both translations are identifiable | Help me choose the context-specific match. | Choose the context-specific match. Only the active segment changes. |
| If the turn-six result differs | Can we trace what happens when we reuse one source sentence in two contexts? I expected this result — both translations are identifiable. | Record the discrepancy and retry the same steps after the fix. Confirm that both translations are identifiable. |
| Only the active segment changes | Next I want to revisit the other context. | Revisit the other context. Its saved translation remains available. |
| Its saved translation remains available | Can we compare the turn-five example with what happens when we revisit the other context? I want to be able to repeat both on the next build. | On the earlier fixture, repeat the turn-five check. Check selection and provenance after reopening. Then use the newer fixture to revisit the other context and confirm that its saved translation remains available. |
| Both the earlier workflow and the turn-eight case pass | Show me both memory matches with enough context to choose correctly. | Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — both translations are identifiable, only the active segment changes, and its saved translation remains available. |

### S4 — Quality review (add)

**Turn-1 intent:** I want a review pass that catches the mistakes readers notice.

**Fixtures:** Introduce a missing unit, unmatched tag and duplicated space in separate segments.

**Hidden checks:** Locate all three seeded findings and verify a clean neighboring segment has none. Final exercise: Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — its waiver records the segment, the new occurrence is flagged, and its earlier waiver can be reviewed.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Separate structural problems from style suggestions. | Inspect the severity and cause of each finding. |
| If the quality report flags the same issue twice | Link findings to the precise segment and rule. | Rerun checks twice on one misplaced unit and count findings. |
| Severity and cause are distinguishable | Jump to the exact token in a long segment. | Navigate from a finding and check the selected text. |
| A finding selects the right token | Record a reviewed exception for one finding. | Rerun checks and verify the other two remain open. |
| Exceptions remain scoped to one finding | Export the review report. | Compare segments, severities and exception notes with the live review. |
| The turn-five check passes | Can review ignore one intentional mismatch? | Waive a number warning on one segment. Its waiver records the segment. |
| Its waiver records the segment | Can we introduce the same mismatch elsewhere? | Introduce the same mismatch elsewhere. The new occurrence is flagged. |
| If the turn-six result differs | Can we trace what happens when we waive a number warning on one segment? I expected this result — its waiver records the segment. | Repeat the turn-six test from its starting state. Confirm that its waiver records the segment. |
| The new occurrence is flagged | I’d also like to edit the waived source. | Edit the waived source. Its earlier waiver can be reviewed. |
| Its earlier waiver can be reviewed | Can we keep a regression case for what happens when we edit the waived source? I’d like it exercised alongside the opening example. | On the earlier fixture, repeat the turn-one check. Introduce a missing unit, unmatched tag and duplicated space in separate segments. Locate all three seeded findings and verify a clean neighboring segment has none. Then use the newer fixture to edit the waived source and confirm that its earlier waiver can be reviewed. |
| Both the earlier workflow and the turn-eight case pass | Give me a QA report distinguishing the waived and new number issues. | Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — its waiver records the segment, the new occurrence is flagged, and its earlier waiver can be reviewed. |

### S5 — Revised source (add)

**Turn-1 intent:** A new manual arrived halfway through. Show me what actually needs another pass.

**Fixtures:** Insert, split and edit three source segments.

**Hidden checks:** Check retained approvals, the review queue, and the rebuilt document’s order. Final exercise: Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — the old translation remains traceable, the second remains independently pending, and conflicting translations are surfaced for review.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Keep approvals on unchanged paragraphs. | Insert a new paragraph before an approved one and verify its identity. |
| If unchanged translations get orphaned by an insertion | Compare segment identity across the two source revisions. | Insert a paragraph and inspect the next three translations. |
| Approvals survive a source insertion | Show where one source segment became two. | Inspect proposed alignments and approval requirements. |
| Split segments are flagged for review | Let me resolve ambiguous repeated sentences. | Check the chosen translation stays with its intended section. |
| Repeated wording can be aligned explicitly | Rebuild the revised manual. | Compare ordered text, inline tags, updated numbers and outstanding approvals. |
| The turn-five check passes | Let me identify a source split during revision. | Replace one sentence with two. The old translation remains traceable. |
| The old translation remains traceable | Now I’d like to translate the first new sentence. | Translate the first new sentence. The second remains independently pending. |
| If the turn-six result differs | Can we trace what happens when we replace one sentence with two? I expected this result — the old translation remains traceable. | Capture the failing case, then repeat it once after the change. Confirm that the old translation remains traceable. |
| The second remains independently pending | Now help me merge the source sentences again. | Merge the source sentences again. Conflicting translations are surfaced for review. |
| Conflicting translations are surfaced for review | Can we keep the turn-three example working when we merge the source sentences again? Give me a repeatable check for both. | On the earlier fixture, repeat the turn-three check. Inspect proposed alignments and approval requirements. Then use the newer fixture to merge the source sentences again and confirm that conflicting translations are surfaced for review. |
| Both the earlier workflow and the turn-eight case pass | Make a revision map between the old sentence and both new segments. | Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — the old translation remains traceable, the second remains independently pending, and conflicting translations are surfaced for review. |

### S6 — Bilingual file interchange (support)

**Turn-1 intent:** Help a translator take a job into another desktop editor and bring it back.

**Fixtures:** Round-trip three tagged segments.

**Hidden checks:** Source, target and IDs survive. Final exercise: Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — both IDs appear, reimport preserves their identities, and import flags the affected segment.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Source, target and IDs survive | Preserve locked segments. | Edit the exchange copy. Protected content is reported or retained. |
| If returned translations map to the wrong rows | Match stable segment IDs. | Reorder the intermediate file and reimport. |
| Protected content is reported or retained | Carry review states. | Mark one fuzzy and one approved. Both states round-trip. |
| Both states round-trip | Flag unsupported inline elements. | Include a nested tag. The limitation points to its segment. |
| The limitation points to its segment | Rebuild the source-format document. | Compare paragraph order and placeholders independently. |
| The turn-five check passes | Can inline placeholders survive exchange? | Export a segment with two distinct placeholders. Both IDs appear. |
| Both IDs appear | What happens if we reorder the placeholders in translation? | Reorder the placeholders in translation. Reimport preserves their identities. |
| If the turn-six result differs | Can we trace what happens when we export a segment with two distinct placeholders? I expected this result — both IDs appear. | Keep the original input and rerun the smallest failing step after the repair. Confirm that both IDs appear. |
| Reimport preserves their identities | Can we drop one placeholder in a test copy? | Drop one placeholder in a test copy. Import flags the affected segment. |
| Import flags the affected segment | Let’s keep a regression for the turn-four change alongside this case. It should catch a change where we drop one placeholder in a test copy and lose the expected result. | On the earlier fixture, repeat the turn-four check. Include a nested tag. The limitation points to its segment. Then use the newer fixture to drop one placeholder in a test copy and confirm that import flags the affected segment. |
| Both the earlier workflow and the turn-eight case pass | Give me an interchange fixture where the two placeholders change order. | Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — both IDs appear, reimport preserves their identities, and import flags the affected segment. |

### S7 — Terminology extraction (add)

**Turn-1 intent:** Help me discover recurring terms before beginning a technical translation.

**Fixtures:** Analyze a manual with planted terms.

**Hidden checks:** Repeated candidate phrases can be traced to occurrences. Final exercise: Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — source occurrences back each candidate, its component words stay independently reviewable, and its candidate frequency updates.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Repeated candidate phrases can be traced to occurrences | Merge inflected forms. | Review candidate examples. Their original surfaces stay visible. |
| If boilerplate dominates | Show count and distribution across sections. | Compare a footer with a repeated technical term. |
| Their original surfaces stay visible | Exclude common phrases. | Add a stop entry. Unrelated candidates retain counts. |
| Unrelated candidates retain counts | Promote a candidate into a glossary. | Translate it in context. Its approved term is suggested. |
| Its approved term is suggested | Export the term list. | Compare entries, provenance and example sentences. |
| The turn-five check passes | Can I distinguish a term from a common fragment? | Extract repeated noun phrases from a tiny corpus. Source occurrences back each candidate. |
| Source occurrences back each candidate | Help me exclude one phrase. | Exclude one phrase. Its component words stay independently reviewable. |
| If the turn-six result differs | Can we trace what happens when we extract repeated noun phrases from a tiny corpus? I expected this result — source occurrences back each candidate. | Record the discrepancy and retry the same steps after the fix. Confirm that source occurrences back each candidate. |
| Its component words stay independently reviewable | Next I want to add a new source occurrence. | Add a new source occurrence. Its candidate frequency updates. |
| Its candidate frequency updates | Can we compare the turn-five example with what happens when we add a new source occurrence? I want to be able to repeat both on the next build. | On the earlier fixture, repeat the turn-five check. Compare entries, provenance and example sentences. Then use the newer fixture to add a new source occurrence and confirm that its candidate frequency updates. |
| Both the earlier workflow and the turn-eight case pass | Give the terminologist concordance lines backing the candidate count. | Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — source occurrences back each candidate, its component words stay independently reviewable, and its candidate frequency updates. |

### S8 — Batch concordance (add)

**Turn-1 intent:** Let me see how a phrase was translated across several past projects.

**Fixtures:** Search parallel archives.

**Hidden checks:** Each source match opens its paired target. Final exercise: Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — matching segments name their files, drafts disappear, and its surrounding segments belong to that file.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Each source match opens its paired target | Filter by client or subject. | Apply a project filter. Only eligible examples remain. |
| If a target comes from the next segment | Trace pair IDs through the result list. | Check repeated text with different translations. |
| Only eligible examples remain | Compare variants around a phrase. | Inspect adjacent context. Each example stays in its own document. |
| Each example stays in its own document | Pin a preferred precedent. | Reopen the current segment. The pinned source is reachable. |
| The pinned source is reachable | Share a concordance packet. | Verify quotations and project attribution after import. |
| The turn-five check passes | Let me search for an inflected term in context. | Query a stem across two files. Matching segments name their files. |
| Matching segments name their files | Can we restrict search to approved segments? | Restrict search to approved segments. Drafts disappear. |
| If the turn-six result differs | Can we trace what happens when we query a stem across two files? I expected this result — matching segments name their files. | Repeat the turn-six test from its starting state. Confirm that matching segments name their files. |
| Drafts disappear | I’d also like to open a result from the second file. | Open a result from the second file. Its surrounding segments belong to that file. |
| Its surrounding segments belong to that file | Can we keep a regression case for what happens when we open a result from the second file? I’d like it exercised alongside the opening example. | On the earlier fixture, repeat the turn-one check. Search parallel archives. Each source match opens its paired target. Then use the newer fixture to open a result from the second file and confirm that its surrounding segments belong to that file. |
| Both the earlier workflow and the turn-eight case pass | Save a concordance search that opens the second file in context. | Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — matching segments name their files, drafts disappear, and its surrounding segments belong to that file. |

### S9 — Offline review reconciliation (add)

**Turn-1 intent:** Two reviewers edited the same translation package. Help me combine their decisions.

**Fixtures:** Merge independent segment edits.

**Hidden checks:** Both approved revisions survive. Final exercise: Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — both changes are identifiable, the term decision stays open, and the accepted punctuation is not duplicated.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Both approved revisions survive | Inspect competing translations together. | Choose one target. The other remains in history. |
| If a reviewer’s approval masks changed wording | Bind approval to the reviewed text version. | Change one approved target then merge. |
| The other remains in history | Merge independent comments. | Reorder the segments. Each comment follows its source ID. |
| Each comment follows its source ID | Handle source text revised during review. | Inspect stale approvals. Changed segments return to review. |
| Changed segments return to review | Reimport the same review package. | Confirm no duplicate edits or comments. |
| The turn-five check passes | Can I accept a reviewer’s punctuation only? | Import independent punctuation and terminology edits. Both changes are identifiable. |
| Both changes are identifiable | Now I’d like to accept just punctuation. | Accept just punctuation. The term decision stays open. |
| If the turn-six result differs | Can we trace what happens when we import independent punctuation and terminology edits? I expected this result — both changes are identifiable. | Capture the failing case, then repeat it once after the change. Confirm that both changes are identifiable. |
| The term decision stays open | Now help me import the same review again. | Import the same review again. The accepted punctuation is not duplicated. |
| The accepted punctuation is not duplicated | Can we keep the turn-three example working when we import the same review again? Give me a repeatable check for both. | On the earlier fixture, repeat the turn-three check. Reorder the segments. Each comment follows its source ID. Then use the newer fixture to import the same review again and confirm that the accepted punctuation is not duplicated. |
| Both the earlier workflow and the turn-eight case pass | Show the punctuation decision beside the unresolved terminology edit. | Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — both changes are identifiable, the term decision stays open, and the accepted punctuation is not duplicated. |

### S10 — Project planning and leverage (add)

**Turn-1 intent:** Help me estimate a translation job from the material already approved.

**Fixtures:** Analyze a small job against known memory.

**Hidden checks:** Exact, fuzzy and new segments have separate counts. Final exercise: Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — repetitions are broken out, its leverage category updates, and the baseline counts return.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Exact, fuzzy and new segments have separate counts | Change the fuzzy threshold. | Compare both estimates. Borderline segments move predictably. |
| If repeats inflate the workload | Show first occurrences and repetitions. | Count repeated words on a hand-labeled fixture. |
| Borderline segments move predictably | Exclude nontranslatable content. | Lock a code block. Its word count is separated. |
| Its word count is separated | Update progress as approvals arrive. | Approve two segments. Outstanding work decreases by the expected amount. |
| Outstanding work decreases by the expected amount | Export an auditable estimate. | Recompute totals from the segment-level breakdown. |
| The turn-five check passes | Can I estimate a repeated segment only once? | Analyze a file containing identical segments. Repetitions are broken out. |
| Repetitions are broken out | What happens if we add an approved exact memory match? | Add an approved exact memory match. Its leverage category updates. |
| If the turn-six result differs | Can we trace what happens when we analyze a file containing identical segments? I expected this result — repetitions are broken out. | Keep the original input and rerun the smallest failing step after the repair. Confirm that repetitions are broken out. |
| Its leverage category updates | Can we remove that memory entry? | Remove that memory entry. The baseline counts return. |
| The baseline counts return | Let’s keep a regression for the turn-four change alongside this case. It should catch a change where we remove that memory entry and lose the expected result. | On the earlier fixture, repeat the turn-four check. Approve two segments. Outstanding work decreases by the expected amount. Then use the newer fixture to remove that memory entry and confirm that the baseline counts return. |
| Both the earlier workflow and the turn-eight case pass | Give me a leverage report that reconciles repetitions and exact matches. | Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — repetitions are broken out, its leverage category updates, and the baseline counts return. |

[Source idea](https://github.com/ParichayMago/ink-project-ideas/blob/main/large-projects/documents.md#28-translation-workbench)
