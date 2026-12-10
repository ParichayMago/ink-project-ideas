# genealogy-research-database — Genealogy research database

## Persona

Family history researcher who tests changes on a small, repeatable example before asking for more.

## Stack

- Language: Python
- Build: python3 -m compileall -q src
- Test: python3 -m unittest discover -s tests
- Marker: pyproject.toml
- Starter: Start with a pyproject.toml, src/main.py, and a unittest folder that prints the project name and a local smoke check.

## Product thinking

I work as a family history researcher and need this tool for my local workflow. A family historian reconciles conflicting sources while preserving evidence for competing claims. Identity merges, uncertain dates, multiple parent relationships, citation lineage, and interchange make simple trees inadequate.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Evidence-backed people** (add) | These two records might describe the same person. Help me keep the evidence straight. | Trace each claim to its own source. Final exercise: Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — their identities remain distinct, only that person gains the citation, and the second person’s evidence stays linked. | Enter two people sharing a name but with different birth claims. | See S1 | None new |
| 2 | **Relationships and timelines** (add) | I want to see a family’s story even when dates and parentage are uncertain. | Follow both relationships to the intended adults and check their distinct event types and dates. Final exercise: Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — uncertainty is visible, ordering is unambiguous, and the view preserves the uncertainty. | Add a biological and adoptive relationship with different events. | See S2 | None new |
| 3 | **Merge and undo** (reliability) | I want to try a merge without losing the disagreement between records. | Check relationship counts, source links, and original IDs. Final exercise: Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — both birth claims remain inspectable, each retains its provenance, and both original people and links return. | Merge the two people, preserve both claims, and undo. | See S3 | None new |
| 4 | **Source archive** (add) | I want to trace every conclusion back to the exact place in my records. | Open each citation from its claim and verify it highlights the corresponding region. Final exercise: Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — each claim opens its own region, region links remain resolvable, and any invalid regions are identifiable. | Link two claims to different regions of one scanned page. | See S4 | None new |
| 5 | **Exchange and audit** (add) | Share one branch of the family with another researcher. | Verify supported relationships and explicit reporting of any lossy fields. Final exercise: Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — the uncertainty marker survives reimport, it stays separate from citations, and person count and uncertainty markers remain stable. | Export and reimport a chosen branch, including adoption and an approximate date. | See S5 | None new |
| 6 | **Historical place authorities** (add) | Help me distinguish places that shared a name or changed jurisdiction. | Events retain distinct place identities. Final exercise: Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — each period shows the relevant parent, boundary handling is visible, and the historical venue remains discoverable. | Enter two identically named towns. | See S6 | None new |
| 7 | **Research task planning** (add) | Help me decide what evidence would resolve a disputed relationship. | Both claims remain visible in the task. Final exercise: Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — both retain their supporting evidence, the other stays open, and it can be linked to the relevant hypothesis. | Attach a question to two competing claims. | See S7 | None new |
| 8 | **Record linkage** (add) | Help me find plausible matches across two historical registers. | Reasons for the suggestion are visible. Final exercise: Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — the decision is recorded, the pair stays resolved, and the earlier decision and new evidence are distinguishable. | Match a known pair with a spelling variation. | See S8 | None new |
| 9 | **Kinship queries** (add) | Help me explain how two people in this collection are connected. | A traceable path joins them. Final exercise: Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — paths name their relationship types, excluded paths disappear, and the returned path remains logically consistent. | Select two cousins in a synthetic family. | See S9 | None new |
| 10 | **Narrative publication** (add) | Help me prepare a sourced family booklet from the archive. | Its factual statements link to their supporting citations. Final exercise: Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — the text identifies its uncertainty, its private details disappear, and retained public claims still have matching citations. | Generate a short family narrative. | See S10 | None new |

## Session plans

### S1 — Evidence-backed people (add)

**Turn-1 intent:** These two records might describe the same person. Help me keep the evidence straight.

**Fixtures:** Enter two people sharing a name but with different birth claims.

**Hidden checks:** Trace each claim to its own source. Final exercise: Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — their identities remain distinct, only that person gains the citation, and the second person’s evidence stays linked.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Keep alternate spellings attached to one record. | Search by both spellings and compare the person ID. |
| If two same-named people became one entry | Keep identity separate from display spelling. | Open both records and follow their distinct source citations. |
| Alternate spellings find one identity | Let two sources disagree about a birth date. | Inspect both claims and source citations. |
| Competing dates remain distinct claims | Show me the original transcription beside a normalized value. | Compare the source phrase with its searchable date. |
| A transcription can be compared to its normalized date | Reopen a record with an uncertain year. | Verify uncertainty and both sources survived. |
| The turn-five check passes | Can two people share a name and birth year? | Enter two people with separate source records. Their identities remain distinct. |
| Their identities remain distinct | Help me attach a census record to the second. | Attach a census record to the second. Only that person gains the citation. |
| If the turn-six result differs | Can we trace what happens when we enter two people with separate source records? I expected this result — their identities remain distinct. | Record the discrepancy and retry the same steps after the fix. Confirm that their identities remain distinct. |
| Only that person gains the citation | Next I want to rename the first person. | Rename the first person. The second person’s evidence stays linked. |
| The second person’s evidence stays linked | Can we compare the turn-five example with what happens when we rename the first person? I want to be able to repeat both on the next build. | On the earlier fixture, repeat the turn-five check. Verify uncertainty and both sources survived. Then use the newer fixture to rename the first person and confirm that the second person’s evidence stays linked. |
| Both the earlier workflow and the turn-eight case pass | Give me two short evidence cards that distinguish these namesakes. | Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — their identities remain distinct, only that person gains the citation, and the second person’s evidence stays linked. |

### S2 — Relationships and timelines (add)

**Turn-1 intent:** I want to see a family’s story even when dates and parentage are uncertain.

**Fixtures:** Add a biological and adoptive relationship with different events.

**Hidden checks:** Follow both relationships to the intended adults and check their distinct event types and dates. Final exercise: Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — uncertainty is visible, ordering is unambiguous, and the view preserves the uncertainty.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Show each relationship in its own context. | Traverse both parents and inspect relationship types. |
| If an adoption appears as a birth relationship | Carry the relationship type into the timeline and family view. | Follow both parent links and compare the stated type. |
| Both parentage types remain clear | Put an approximate event on the timeline. | Compare its displayed range with an exact date. |
| Uncertain events show a range | Flag an implausible event without deleting it. | Enter an event predating a parent’s birth and inspect its sources. |
| Questionable events retain their source evidence | Follow a family through a remarriage. | Verify spouses, children and household dates on the timeline. |
| The turn-five check passes | Can uncertain dates appear on the timeline? | Record a birth as a date range. Uncertainty is visible. |
| Uncertainty is visible | Can we add an event entirely before the range? | Add an event entirely before the range. Ordering is unambiguous. |
| If the turn-six result differs | Can we trace what happens when we record a birth as a date range? I expected this result — uncertainty is visible. | Repeat the turn-six test from its starting state. Confirm that uncertainty is visible. |
| Ordering is unambiguous | I’d also like to add an overlapping event. | Add an overlapping event. The view preserves the uncertainty. |
| The view preserves the uncertainty | Can we keep a regression case for what happens when we add an overlapping event? I’d like it exercised alongside the opening example. | On the earlier fixture, repeat the turn-one check. Add a biological and adoptive relationship with different events. Follow both relationships to the intended adults and check their distinct event types and dates. Then use the newer fixture to add an overlapping event and confirm that the view preserves the uncertainty. |
| Both the earlier workflow and the turn-eight case pass | Give me a timeline that leaves the overlapping dates visibly uncertain. | Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — uncertainty is visible, ordering is unambiguous, and the view preserves the uncertainty. |

### S3 — Merge and undo (reliability)

**Turn-1 intent:** I want to try a merge without losing the disagreement between records.

**Fixtures:** Merge the two people, preserve both claims, and undo.

**Hidden checks:** Check relationship counts, source links, and original IDs. Final exercise: Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — both birth claims remain inspectable, each retains its provenance, and both original people and links return.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Preview what a merge will combine. | Inspect duplicate and distinct sources before committing. |
| If a merge discards a competing birth date | Keep both claims and their evidence until I choose. | Merge, inspect both citations and undo to the two original people. |
| The merge preview preserves distinct sources | Keep a disputed parent link during a merge. | Check both claims remain attributable. |
| Disputed relationships retain attribution | Help me split two people I merged too early. | Reassign a citation and verify the correct person retains it. |
| A citation can be reassigned on split | Undo and compare the two original records. | Check stable IDs, dates and relationship counts. |
| The turn-five check passes | Let me preview a merge with conflicting facts. | Merge two candidate records in preview. Both birth claims remain inspectable. |
| Both birth claims remain inspectable | Now I’d like to keep both claims with their citations. | Keep both claims with their citations. Each retains its provenance. |
| If the turn-six result differs | Can we trace what happens when we merge two candidate records in preview? I expected this result — both birth claims remain inspectable. | Capture the failing case, then repeat it once after the change. Confirm that both birth claims remain inspectable. |
| Each retains its provenance | Now help me undo the completed merge. | Undo the completed merge. Both original people and links return. |
| Both original people and links return | Can we keep the turn-three example working when we undo the completed merge? Give me a repeatable check for both. | On the earlier fixture, repeat the turn-three check. Check both claims remain attributable. Then use the newer fixture to undo the completed merge and confirm that both original people and links return. |
| Both the earlier workflow and the turn-eight case pass | Show what happens to both conflicting birth citations through merge and undo. | Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — both birth claims remain inspectable, each retains its provenance, and both original people and links return. |

### S4 — Source archive (add)

**Turn-1 intent:** I want to trace every conclusion back to the exact place in my records.

**Fixtures:** Link two claims to different regions of one scanned page.

**Hidden checks:** Open each citation from its claim and verify it highlights the corresponding region. Final exercise: Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — each claim opens its own region, region links remain resolvable, and any invalid regions are identifiable.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Highlight the cited region on the original scan. | Follow both links and inspect coordinates. |
| If a citation points at the wrong scanned region | Show the image version and coordinates it references. | Follow two distinct source regions before and after replacing a scan. |
| Both citations locate their source regions | Replace a low-quality image without losing its citations. | Check the mapped region or a visible relinking request. |
| A replacement scan can be reconciled | Keep transcript edits separate from the original image. | Revise a transcription and compare the file hash. |
| Transcription edits preserve the image | Find claims whose source is missing. | Move one scan and verify only its dependents report a missing source. |
| The turn-five check passes | Can one archive image support two claims? | Cite two regions on one scan. Each claim opens its own region. |
| Each claim opens its own region | What happens if we rename the scan? | Rename the scan. Region links remain resolvable. |
| If the turn-six result differs | Can we trace what happens when we cite two regions on one scan? I expected this result — each claim opens its own region. | Keep the original input and rerun the smallest failing step after the repair. Confirm that each claim opens its own region. |
| Region links remain resolvable | Can we replace it with a differently sized copy? | Replace it with a differently sized copy. Any invalid regions are identifiable. |
| Any invalid regions are identifiable | Let’s keep a regression for the turn-four change alongside this case. It should catch a change where we replace it with a differently sized copy and lose the expected result. | On the earlier fixture, repeat the turn-four check. Revise a transcription and compare the file hash. Then use the newer fixture to replace it with a differently sized copy and confirm that any invalid regions are identifiable. |
| Both the earlier workflow and the turn-eight case pass | Make an archive reference that opens each claim’s exact scan region. | Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — each claim opens its own region, region links remain resolvable, and any invalid regions are identifiable. |

### S5 — Exchange and audit (add)

**Turn-1 intent:** Share one branch of the family with another researcher.

**Fixtures:** Export and reimport a chosen branch, including adoption and an approximate date.

**Hidden checks:** Verify supported relationships and explicit reporting of any lossy fields. Final exercise: Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — the uncertainty marker survives reimport, it stays separate from citations, and person count and uncertainty markers remain stable.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Choose which branch and living-person details to share. | Inspect the exported subset against the selection. |
| If a shared branch drops approximate dates | Show which dates the target format could represent. | Reimport an exact date, a range and an approximate year and compare. |
| The exported branch has the intended members | Preserve unknown dates during interchange. | Compare an empty date, a range and an approximate year. |
| Uncertain dates survive the round trip | Tell me which fields the destination cannot represent. | Inspect a deliberately unsupported custom field. |
| Interchange losses are identified | Import into a clean database and follow the evidence. | Compare source links, relationship types and the chosen branch boundaries. |
| The turn-five check passes | Can I round-trip an approximate date? | Export an approximate birth year. The uncertainty marker survives reimport. |
| The uncertainty marker survives reimport | Help me include an unsourced note. | Include an unsourced note. It stays separate from citations. |
| If the turn-six result differs | Can we trace what happens when we export an approximate birth year? I expected this result — the uncertainty marker survives reimport. | Record the discrepancy and retry the same steps after the fix. Confirm that the uncertainty marker survives reimport. |
| It stays separate from citations | Next I want to export a second time. | Export a second time. Person count and uncertainty markers remain stable. |
| Person count and uncertainty markers remain stable | Can we compare the turn-five example with what happens when we export a second time? I want to be able to repeat both on the next build. | On the earlier fixture, repeat the turn-five check. Compare source links, relationship types and the chosen branch boundaries. Then use the newer fixture to export a second time and confirm that person count and uncertainty markers remain stable. |
| Both the earlier workflow and the turn-eight case pass | Give me an exchange sample that preserves the approximate birth year. | Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — the uncertainty marker survives reimport, it stays separate from citations, and person count and uncertainty markers remain stable. |

### S6 — Historical place authorities (add)

**Turn-1 intent:** Help me distinguish places that shared a name or changed jurisdiction.

**Fixtures:** Enter two identically named towns.

**Hidden checks:** Events retain distinct place identities. Final exercise: Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — each period shows the relevant parent, boundary handling is visible, and the historical venue remains discoverable.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Events retain distinct place identities | Add a former spelling. | Search both names. They resolve to one selected place. |
| If a historic event uses the modern county | Show jurisdiction by date. | Query the same place before and after its boundary change. |
| They resolve to one selected place | Record an uncertain location. | Attach a bounded area. Precision stays visible. |
| Precision stays visible | Merge duplicate place records. | Inspect existing citations. Each keeps its source wording. |
| Each keeps its source wording | Export a dated gazetteer. | Check names, dates and identifiers against the fixture. |
| The turn-five check passes | Can a place change jurisdictions? | Give a town two dated parent regions. Each period shows the relevant parent. |
| Each period shows the relevant parent | Can we date an event on the transition? | Date an event on the transition. Boundary handling is visible. |
| If the turn-six result differs | Can we trace what happens when we give a town two dated parent regions? I expected this result — each period shows the relevant parent. | Repeat the turn-six test from its starting state. Confirm that each period shows the relevant parent. |
| Boundary handling is visible | I’d also like to search an obsolete place name. | Search an obsolete place name. The historical venue remains discoverable. |
| The historical venue remains discoverable | Can we keep a regression case for what happens when we search an obsolete place name? I’d like it exercised alongside the opening example. | On the earlier fixture, repeat the turn-one check. Enter two identically named towns. Events retain distinct place identities. Then use the newer fixture to search an obsolete place name and confirm that the historical venue remains discoverable. |
| Both the earlier workflow and the turn-eight case pass | Give me an event summary under each of the town’s historic jurisdictions. | Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — each period shows the relevant parent, boundary handling is visible, and the historical venue remains discoverable. |

### S7 — Research task planning (add)

**Turn-1 intent:** Help me decide what evidence would resolve a disputed relationship.

**Fixtures:** Attach a question to two competing claims.

**Hidden checks:** Both claims remain visible in the task. Final exercise: Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — both retain their supporting evidence, the other stays open, and it can be linked to the relevant hypothesis.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Both claims remain visible in the task | Record a negative search. | Enter repository and date range. Its limits remain visible. |
| If completing a task marks a claim proven | Separate research status from evidence. | Close the task and inspect both confidence assessments. |
| Its limits remain visible | Assign a follow-up source. | Reorder tasks. The citation stays attached. |
| The citation stays attached | Reopen a question after new evidence. | Compare task history. Earlier findings remain accessible. |
| Earlier findings remain accessible | Share a research log. | Trace each action to its people, sources and dates. |
| The turn-five check passes | Let me track two competing research hypotheses. | Attach separate tasks to one question. Both retain their supporting evidence. |
| Both retain their supporting evidence | Now I’d like to close one task as inconclusive. | Close one task as inconclusive. The other stays open. |
| If the turn-six result differs | Can we trace what happens when we attach separate tasks to one question? I expected this result — both retain their supporting evidence. | Capture the failing case, then repeat it once after the change. Confirm that both retain their supporting evidence. |
| The other stays open | Now help me add a new citation. | Add a new citation. It can be linked to the relevant hypothesis. |
| It can be linked to the relevant hypothesis | Can we keep the turn-three example working when we add a new citation? Give me a repeatable check for both. | On the earlier fixture, repeat the turn-three check. Reorder tasks. The citation stays attached. Then use the newer fixture to add a new citation and confirm that it can be linked to the relevant hypothesis. |
| Both the earlier workflow and the turn-eight case pass | Give me a research log separating the open hypothesis from the inconclusive one. | Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — both retain their supporting evidence, the other stays open, and it can be linked to the relevant hypothesis. |

### S8 — Record linkage (add)

**Turn-1 intent:** Help me find plausible matches across two historical registers.

**Fixtures:** Match a known pair with a spelling variation.

**Hidden checks:** Reasons for the suggestion are visible. Final exercise: Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — the decision is recorded, the pair stays resolved, and the earlier decision and new evidence are distinguishable.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Reasons for the suggestion are visible | Adjust an uncertain birth-year window. | Review candidate changes. Excluded pairs have an explanation. |
| If people with common surnames dominate | Show each field’s contribution. | Compare similar names with incompatible dates or locations. |
| Excluded pairs have an explanation | Reject one plausible match. | Rerun linkage. The rejection persists without merging records. |
| The rejection persists without merging records | Preserve ambiguous alternatives. | Inspect a two-candidate case. Neither becomes a confirmed identity automatically. |
| Neither becomes a confirmed identity automatically | Export reviewed matches. | Compare decisions, source IDs and unreviewed pairs. |
| The turn-five check passes | Can a near match stay explicitly rejected? | Reject two similar census records as a pair. The decision is recorded. |
| The decision is recorded | What happens if we rerun matching unchanged? | Rerun matching unchanged. The pair stays resolved. |
| If the turn-six result differs | Can we trace what happens when we reject two similar census records as a pair? I expected this result — the decision is recorded. | Keep the original input and rerun the smallest failing step after the repair. Confirm that the decision is recorded. |
| The pair stays resolved | Can we revise a material fact? | Revise a material fact. The earlier decision and new evidence are distinguishable. |
| The earlier decision and new evidence are distinguishable | Let’s keep a regression for the turn-four change alongside this case. It should catch a change where we revise a material fact and lose the expected result. | On the earlier fixture, repeat the turn-four check. Inspect a two-candidate case. Neither becomes a confirmed identity automatically. Then use the newer fixture to revise a material fact and confirm that the earlier decision and new evidence are distinguishable. |
| Both the earlier workflow and the turn-eight case pass | Show me why the rejected census pair came up for review again. | Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — the decision is recorded, the pair stays resolved, and the earlier decision and new evidence are distinguishable. |

### S9 — Kinship queries (add)

**Turn-1 intent:** Help me explain how two people in this collection are connected.

**Fixtures:** Select two cousins in a synthetic family.

**Hidden checks:** A traceable path joins them. Final exercise: Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — paths name their relationship types, excluded paths disappear, and the returned path remains logically consistent.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| A traceable path joins them | Include or exclude adoptive links. | Compare the two paths. Relationship types are explicit. |
| If the path loops through the same person | Show visited people and relationship edges. | Test a pedigree with a shared ancestor on two branches. |
| Relationship types are explicit | List multiple valid connections. | Inspect pedigree collapse. Shared ancestors remain distinct from duplicate people. |
| Shared ancestors remain distinct from duplicate people | Limit a query by known dates. | Compare uncertain cases. Ambiguity stays visible. |
| Ambiguity stays visible | Print a relationship explanation. | Verify every named step against the source records. |
| The turn-five check passes | Can kinship follow adoptive and biological links? | Query a child with both link types. Paths name their relationship types. |
| Paths name their relationship types | Help me restrict the query to adoptive links. | Restrict the query to adoptive links. Excluded paths disappear. |
| If the turn-six result differs | Can we trace what happens when we query a child with both link types? I expected this result — paths name their relationship types. | Record the discrepancy and retry the same steps after the fix. Confirm that paths name their relationship types. |
| Excluded paths disappear | Next I want to reverse the query endpoints. | Reverse the query endpoints. The returned path remains logically consistent. |
| The returned path remains logically consistent | Can we compare the turn-five example with what happens when we reverse the query endpoints? I want to be able to repeat both on the next build. | On the earlier fixture, repeat the turn-five check. Verify every named step against the source records. Then use the newer fixture to reverse the query endpoints and confirm that the returned path remains logically consistent. |
| Both the earlier workflow and the turn-eight case pass | Give me a kinship path labeled by the type of each family relationship. | Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — paths name their relationship types, excluded paths disappear, and the returned path remains logically consistent. |

### S10 — Narrative publication (add)

**Turn-1 intent:** Help me prepare a sourced family booklet from the archive.

**Fixtures:** Generate a short family narrative.

**Hidden checks:** Its factual statements link to their supporting citations. Final exercise: Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — the text identifies its uncertainty, its private details disappear, and retained public claims still have matching citations.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Its factual statements link to their supporting citations | Choose the branch to feature. | Limit generations. Unrelated people are omitted. |
| If a contested date appears certain | Show the claim and qualifier used for that sentence. | Compare exact, approximate and disputed birth dates. |
| Unrelated people are omitted | Keep private notes out of the booklet. | Mark a note private. It is absent from both body and appendix. |
| It is absent from both body and appendix | Place images beside their source captions. | Reorder sections. Each caption remains attached. |
| Each caption remains attached | Verify a publication proof. | Check citation destinations, page references and living-person settings. |
| The turn-five check passes | Can I publish a narrative with two conflicting dates? | Include a sourced disputed date. The text identifies its uncertainty. |
| The text identifies its uncertainty | Can we omit one private source from publication? | Omit one private source from publication. Its private details disappear. |
| If the turn-six result differs | Can we trace what happens when we include a sourced disputed date? I expected this result — the text identifies its uncertainty. | Repeat the turn-six test from its starting state. Confirm that the text identifies its uncertainty. |
| Its private details disappear | I’d also like to reopen the publication proof. | Reopen the publication proof. Retained public claims still have matching citations. |
| Retained public claims still have matching citations | Can we keep a regression case for what happens when we reopen the publication proof? I’d like it exercised alongside the opening example. | On the earlier fixture, repeat the turn-one check. Generate a short family narrative. Its factual statements link to their supporting citations. Then use the newer fixture to reopen the publication proof and confirm that retained public claims still have matching citations. |
| Both the earlier workflow and the turn-eight case pass | Prepare a public narrative proof with its surviving citations attached. | Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — the text identifies its uncertainty, its private details disappear, and retained public claims still have matching citations. |

[Source idea](https://github.com/ParichayMago/ink-project-ideas/blob/main/large-projects/documents.md#30-genealogy-research-database)
