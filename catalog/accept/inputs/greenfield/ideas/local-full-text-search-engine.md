# local-full-text-search-engine — Local full-text search engine

## Persona

Research librarian who tests changes on a small, repeatable example before asking for more.

## Stack

- Language: Rust
- Build: cargo build --offline
- Test: cargo test --offline
- Marker: Cargo.toml
- Starter: Start with a Cargo binary with src/main.rs that prints the project name and a local smoke check.

## Product thinking

I work as a research librarian and need this tool for my local workflow. A researcher indexes a large offline library and can jump from a hit to its original passage. Incremental extraction, ranking, index segments, cancellations, and stable document identities require more than a search box.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Index and retrieve** (add) | Help me find a quoted phrase across a folder of mixed documents. | Check match policy and passage navigation. Final exercise: Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — both files are returned, the title occurrence is identifiable, and only the title document matches. | Include an exact phrase, a reversed phrase, and the phrase split over a line. | See S1 | None new |
| 2 | **Filtering and query language** (add) | Help me narrow a noisy search without losing the terms I care about. | Cross folder and type filters with the phrase and compare matching IDs with the fixture list. Final exercise: Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — the phrase is searched literally, recognized filter syntax is distinguishable, and only matching dated documents remain. | Search a fixture with two file types and several shared terms. | See S2 | None new |
| 3 | **Incremental updates** (optimise) | I rename and revise these files constantly. Keep search results current. | Confirm no duplicates or stale passages and compare with a fresh index. Final exercise: Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — the old path leaves results, changed terms appear at the new path, and the result count stays stable. | Rename one file, replace a second, and delete a third. | See S3 | None new |
| 4 | **Document extraction** (add) | I want scanned and text-based files searchable in the same library. | Find the heading in both versions and inspect where each hit opens. Final exercise: Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — both locations are distinguishable, the second location shifts, and the viewer lands on the matching page. | Index a clean text page and an image-only page containing the same known heading. | See S4 | None new |
| 5 | **Explain and recover** (reliability) | Why was this document ranked first, and will the index survive an interruption? | Inspect matched fields for two competing hits, interrupt a rebuild, reopen, and compare final results to an uninterrupted index. Final exercise: Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — its indexed revision is identifiable, obsolete terms disappear, and the refreshed query returns the same IDs. | Inspect matched fields for two competing hits, interrupt a rebuild, reopen, and compare final results to an uninterrupted index. | See S5 | None new |
| 6 | **Linguistic analysis** (add) | I want search to understand the languages in my library. | Results follow the selected analyzer. Final exercise: Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — each document names its analyzer, its tokens are recomputed, and exact forms remain discoverable. | Search inflected and exact forms in a labeled corpus. | See S6 | None new |
| 7 | **Facets and aggregations** (add) | Help me understand a large result set before opening individual documents. | Bucket counts match a known corpus. Final exercise: Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — each tag counts it once, total hits follow the displayed union or intersection rule, and refreshed facet totals reflect the removal. | Group hits by author and type. | See S7 | None new |
| 8 | **Near-duplicate discovery** (add) | Help me distinguish editions and true copies in search results. | Exact and near matches are distinguishable. Final exercise: Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — their similarity is inspectable, it stays outside the candidate pair at the chosen threshold, and borderline candidates move consistently. | Index two byte-identical files and one edited copy. | See S8 | None new |
| 9 | **Index portability** (add) | I want to carry a searchable archive onto an offline field laptop. | Sample queries produce the same document IDs. Final exercise: Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — paths can be rebound, hits resolve to the relocated files, and the missing hit is identifiable. | Copy an index bundle to a fresh profile. | See S9 | None new |
| 10 | **Ranking evaluation** (add) | Help me tell whether a ranking change helps readers find the right material. | Per-query positions are reproducible. Final exercise: Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — the evaluation lists both judgments, the scoring tie rule is visible, and rank-sensitive quality falls. | Judge three queries against labeled relevant files. | See S10 | None new |

## Session plans

### S1 — Index and retrieve (add)

**Turn-1 intent:** Help me find a quoted phrase across a folder of mixed documents.

**Fixtures:** Include an exact phrase, a reversed phrase, and the phrase split over a line.

**Hidden checks:** Check match policy and passage navigation. Final exercise: Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — both files are returned, the title occurrence is identifiable, and only the title document matches.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Show the exact passage behind each hit. | Open the second occurrence in a document with repeated text. |
| If a hit opens on the wrong phrase | Map the normalized index position back to the original passage. | Find the second occurrence after a line break and verify the highlight. |
| Each hit opens the right passage | Highlight a phrase wrapping onto another line. | Compare normalized search text with original offsets. |
| A wrapped phrase highlights the intended characters | Keep filenames distinguishable when titles match. | Open results from identically named files in separate paths. |
| Same-titled files can be distinguished | Rebuild once and compare the hit list. | Check ordered document IDs and occurrence counts. |
| The turn-five check passes | Can I distinguish a title hit from body text? | Index two files containing the same rare word. Both files are returned. |
| Both files are returned | Can we place the word only in one title? | Place the word only in one title. The title occurrence is identifiable. |
| If the turn-six result differs | Can we trace what happens when we index two files containing the same rare word? I expected this result — both files are returned. | Repeat the turn-six test from its starting state. Confirm that both files are returned. |
| The title occurrence is identifiable | I’d also like to remove the body occurrence. | Remove the body occurrence. Only the title document matches. |
| Only the title document matches | Can we keep a regression case for what happens when we remove the body occurrence? I’d like it exercised alongside the opening example. | On the earlier fixture, repeat the turn-one check. Include an exact phrase, a reversed phrase, and the phrase split over a line. Check match policy and passage navigation. Then use the newer fixture to remove the body occurrence and confirm that only the title document matches. |
| Both the earlier workflow and the turn-eight case pass | Give me a two-document query that distinguishes title and body matches. | Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — both files are returned, the title occurrence is identifiable, and only the title document matches. |

### S2 — Filtering and query language (add)

**Turn-1 intent:** Help me narrow a noisy search without losing the terms I care about.

**Fixtures:** Search a fixture with two file types and several shared terms.

**Hidden checks:** Cross folder and type filters with the phrase and compare matching IDs with the fixture list. Final exercise: Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — the phrase is searched literally, recognized filter syntax is distinguishable, and only matching dated documents remain.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Filter results to one folder. | Include the same basename outside it and verify exclusion. |
| If a folder filter leaks hits | Compare the selected path with each matching document’s complete path. | Query identically named documents in sibling folders. |
| The folder filter excludes its sibling | Let me combine a quoted phrase and an omitted term. | Compare hits against a hand-labeled mini corpus. |
| Phrase and exclusion terms combine correctly | Explain a malformed query without discarding the text. | Enter an unfinished quote, repair it and rerun. |
| An incomplete query can be repaired | Save this search as the corpus grows. | Add one matching and one nonmatching file and reopen it. |
| The turn-five check passes | Can I search a literal filter-like phrase? | Quote text containing a colon. The phrase is searched literally. |
| The phrase is searched literally | Now I’d like to remove its quotes. | Remove its quotes. Recognized filter syntax is distinguishable. |
| If the turn-six result differs | Can we trace what happens when we quote text containing a colon? I expected this result — the phrase is searched literally. | Capture the failing case, then repeat it once after the change. Confirm that the phrase is searched literally. |
| Recognized filter syntax is distinguishable | Now help me combine the literal with a date filter. | Combine the literal with a date filter. Only matching dated documents remain. |
| Only matching dated documents remain | Can we keep the turn-three example working when we combine the literal with a date filter? Give me a repeatable check for both. | On the earlier fixture, repeat the turn-three check. Compare hits against a hand-labeled mini corpus. Then use the newer fixture to combine the literal with a date filter and confirm that only matching dated documents remain. |
| Both the earlier workflow and the turn-eight case pass | Save a query whose quoted colon survives the date filter. | Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — the phrase is searched literally, recognized filter syntax is distinguishable, and only matching dated documents remain. |

### S3 — Incremental updates (optimise)

**Turn-1 intent:** I rename and revise these files constantly. Keep search results current.

**Fixtures:** Rename one file, replace a second, and delete a third.

**Hidden checks:** Confirm no duplicates or stale passages and compare with a fresh index. Final exercise: Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — the old path leaves results, changed terms appear at the new path, and the result count stays stable.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Show which files are waiting to be indexed. | Queue a changed and unchanged folder and inspect progress. |
| If old terms survive an edit | Show which indexed version produced that hit. | Shorten the document, reindex and compare old and new phrase results. |
| The pending updates are visible | Detect a rename followed immediately by an edit. | Compare IDs and latest snippets. |
| Rename-plus-edit resolves to one current document | Remove stale passages after a document shrinks. | Replace a long file with a shorter version and repeat its old query. |
| The shortened file’s stale terms disappear | Resume a paused update and compare the index. | Check paths and hits against a fresh rebuild. |
| The turn-five check passes | What if a file is renamed while indexing? | Rename an indexed file. The old path leaves results. |
| The old path leaves results | What happens if we edit its contents after renaming? | Edit its contents after renaming. Changed terms appear at the new path. |
| If the turn-six result differs | Can we trace what happens when we rename an indexed file? I expected this result — the old path leaves results. | Keep the original input and rerun the smallest failing step after the repair. Confirm that the old path leaves results. |
| Changed terms appear at the new path | Can we rescan without changes? | Rescan without changes. The result count stays stable. |
| The result count stays stable | Let’s keep a regression for the turn-four change alongside this case. It should catch a change where we rescan without changes and lose the expected result. | On the earlier fixture, repeat the turn-four check. Replace a long file with a shorter version and repeat its old query. Then use the newer fixture to rescan without changes and confirm that the result count stays stable. |
| Both the earlier workflow and the turn-eight case pass | Show the old and new paths through the incremental rescan. | Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — the old path leaves results, changed terms appear at the new path, and the result count stays stable. |

### S4 — Document extraction (add)

**Turn-1 intent:** I want scanned and text-based files searchable in the same library.

**Fixtures:** Index a clean text page and an image-only page containing the same known heading.

**Hidden checks:** Find the heading in both versions and inspect where each hit opens. Final exercise: Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — both locations are distinguishable, the second location shifts, and the viewer lands on the matching page.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Identify which text came from recognition. | Inspect source labels for both results. |
| If a scan is listed but never searchable | Show whether text extraction or recognition produced any words. | Compare a known heading in the image-only and selectable-text versions. |
| Extraction provenance is visible | Help me inspect a low-confidence word. | Find its page region and compare against the original image. |
| A suspect recognized word links to its image | Avoid counting a PDF’s OCR layer twice. | Index a page with visible text and matching hidden text. |
| Previously recognized text is indexed once | Re-extract one updated file. | Check its revised terms appear once and neighboring documents keep their IDs. |
| The turn-five check passes | Can I preserve page numbers in extracted text? | Index a phrase repeated on two numbered pages. Both locations are distinguishable. |
| Both locations are distinguishable | Help me insert a page before the second. | Insert a page before the second. The second location shifts. |
| If the turn-six result differs | Can we trace what happens when we index a phrase repeated on two numbered pages? I expected this result — both locations are distinguishable. | Record the discrepancy and retry the same steps after the fix. Confirm that both locations are distinguishable. |
| The second location shifts | Next I want to reopen a search hit. | Reopen a search hit. The viewer lands on the matching page. |
| The viewer lands on the matching page | Can we compare the turn-five example with what happens when we reopen a search hit? I want to be able to repeat both on the next build. | On the earlier fixture, repeat the turn-five check. Check its revised terms appear once and neighboring documents keep their IDs. Then use the newer fixture to reopen a search hit and confirm that the viewer lands on the matching page. |
| Both the earlier workflow and the turn-eight case pass | Give me a hit list that opens both occurrences on their correct pages. | Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — both locations are distinguishable, the second location shifts, and the viewer lands on the matching page. |

### S5 — Explain and recover (reliability)

**Turn-1 intent:** Why was this document ranked first, and will the index survive an interruption?

**Fixtures:** Inspect matched fields for two competing hits, interrupt a rebuild, reopen, and compare final results to an uninterrupted index.

**Hidden checks:** Inspect matched fields for two competing hits, interrupt a rebuild, reopen, and compare final results to an uninterrupted index. Final exercise: Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — its indexed revision is identifiable, obsolete terms disappear, and the refreshed query returns the same IDs.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Show which term moved this result up. | Compare two documents that differ in one matching field. |
| If results disappear after an interrupted rebuild | Keep the most recent complete index queryable. | Stop before activation and compare results before and after restart. |
| Field contributions explain the top hit | Make equal-score ordering predictable. | Rebuild and inspect tie order for equal-ranked files. |
| Ties have a repeatable order | Keep searching available during an index rebuild. | Query before, during and after an interrupted rebuild. |
| A valid index remains available during rebuilding | Reopen after recovery and compare results. | Match hit counts, ordering and passage destinations with a clean index. |
| The turn-five check passes | Let me inspect a stale hit. | Change an indexed source without refreshing. Its indexed revision is identifiable. |
| Its indexed revision is identifiable | Can we refresh just that document? | Refresh just that document. Obsolete terms disappear. |
| If the turn-six result differs | Can we trace what happens when we change an indexed source without refreshing? I expected this result — its indexed revision is identifiable. | Repeat the turn-six test from its starting state. Confirm that its indexed revision is identifiable. |
| Obsolete terms disappear | I’d also like to rebuild the whole index. | Rebuild the whole index. The refreshed query returns the same IDs. |
| The refreshed query returns the same IDs | Can we keep a regression case for what happens when we rebuild the whole index? I’d like it exercised alongside the opening example. | On the earlier fixture, repeat the turn-one check. Inspect matched fields for two competing hits, interrupt a rebuild, reopen, and compare final results to an uninterrupted index. Then use the newer fixture to rebuild the whole index and confirm that the refreshed query returns the same IDs. |
| Both the earlier workflow and the turn-eight case pass | Give me a reproducible stale-hit case and its refreshed result. | Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — its indexed revision is identifiable, obsolete terms disappear, and the refreshed query returns the same IDs. |

### S6 — Linguistic analysis (add)

**Turn-1 intent:** I want search to understand the languages in my library.

**Fixtures:** Search inflected and exact forms in a labeled corpus.

**Hidden checks:** Results follow the selected analyzer. Final exercise: Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — each document names its analyzer, its tokens are recomputed, and exact forms remain discoverable.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Results follow the selected analyzer | Respect script-specific word boundaries. | Search a short unspaced phrase. Highlighted spans map to source text. |
| If a name loses its accents unexpectedly | Show the tokens used for matching. | Compare exact and folded forms side by side. |
| Highlighted spans map to source text | Keep phrase order after stemming. | Reverse two terms. The reversed document is distinguishable. |
| The reversed document is distinguishable | Choose a language for an ambiguous document. | Reindex one file. Other documents keep their previous tokens. |
| Other documents keep their previous tokens | Export an analyzer regression set. | Compare expected matches and offsets after rebuilding. |
| The turn-five check passes | Can one corpus contain multiple languages? | Index equivalent inflections in two languages. Each document names its analyzer. |
| Each document names its analyzer | Now I’d like to change one document’s language. | Change one document’s language. Its tokens are recomputed. |
| If the turn-six result differs | Can we trace what happens when we index equivalent inflections in two languages? I expected this result — each document names its analyzer. | Capture the failing case, then repeat it once after the change. Confirm that each document names its analyzer. |
| Its tokens are recomputed | Now help me disable stemming for a comparison. | Disable stemming for a comparison. Exact forms remain discoverable. |
| Exact forms remain discoverable | Can we keep the turn-three example working when we disable stemming for a comparison? Give me a repeatable check for both. | On the earlier fixture, repeat the turn-three check. Reverse two terms. The reversed document is distinguishable. Then use the newer fixture to disable stemming for a comparison and confirm that exact forms remain discoverable. |
| Both the earlier workflow and the turn-eight case pass | Show me analyzer tokens for the same passage under both language settings. | Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — each document names its analyzer, its tokens are recomputed, and exact forms remain discoverable. |

### S7 — Facets and aggregations (add)

**Turn-1 intent:** Help me understand a large result set before opening individual documents.

**Fixtures:** Group hits by author and type.

**Hidden checks:** Bucket counts match a known corpus. Final exercise: Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — each tag counts it once, total hits follow the displayed union or intersection rule, and refreshed facet totals reflect the removal.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Bucket counts match a known corpus | Combine two facets. | Apply both filters. Result IDs match their intersection. |
| If facet counts exceed distinct documents | Show how multi-valued fields contribute. | Compare a two-author work with a single-author work. |
| Result IDs match their intersection | Handle missing metadata. | Inspect the unknown bucket. Its count is explicit. |
| Its count is explicit | Drill down and return. | Remove one filter. Prior ordering and selections recover. |
| Prior ordering and selections recover | Save a faceted query. | Add a matching file and compare counts after refresh. |
| The turn-five check passes | Can facets count documents with multiple tags? | Index one document with two tags. Each tag counts it once. |
| Each tag counts it once | What happens if we select both tags? | Select both tags. Total hits follow the displayed union or intersection rule. |
| If the turn-six result differs | Can we trace what happens when we index one document with two tags? I expected this result — each tag counts it once. | Keep the original input and rerun the smallest failing step after the repair. Confirm that each tag counts it once. |
| Total hits follow the displayed union or intersection rule | Can we remove one tag at source? | Remove one tag at source. Refreshed facet totals reflect the removal. |
| Refreshed facet totals reflect the removal | Let’s keep a regression for the turn-four change alongside this case. It should catch a change where we remove one tag at source and lose the expected result. | On the earlier fixture, repeat the turn-four check. Remove one filter. Prior ordering and selections recover. Then use the newer fixture to remove one tag at source and confirm that refreshed facet totals reflect the removal. |
| Both the earlier workflow and the turn-eight case pass | Make a facet example whose counts I can reconcile back to individual IDs. | Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — each tag counts it once, total hits follow the displayed union or intersection rule, and refreshed facet totals reflect the removal. |

### S8 — Near-duplicate discovery (add)

**Turn-1 intent:** Help me distinguish editions and true copies in search results.

**Fixtures:** Index two byte-identical files and one edited copy.

**Hidden checks:** Exact and near matches are distinguishable. Final exercise: Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — their similarity is inspectable, it stays outside the candidate pair at the chosen threshold, and borderline candidates move consistently.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Exact and near matches are distinguishable | Keep one representative per group. | Expand a result. All paths stay accessible. |
| If different editions collapse together | Show why they were grouped. | Compare a changed paragraph with a whitespace-only edit. |
| All paths stay accessible | Adjust similarity sensitivity. | Change the threshold. Borderline grouping changes visibly. |
| Borderline grouping changes visibly | Handle a document that belongs to two candidate clusters. | Inspect the choice. The overlap is explained. |
| The overlap is explained | Rebuild duplicate groups. | Compare stable identities and retained paths. |
| The turn-five check passes | Can I compare duplicates with reordered headers? | Index two copies with swapped header lines. Their similarity is inspectable. |
| Their similarity is inspectable | Help me add an unrelated short document. | Add an unrelated short document. It stays outside the candidate pair at the chosen threshold. |
| If the turn-six result differs | Can we trace what happens when we index two copies with swapped header lines? I expected this result — their similarity is inspectable. | Record the discrepancy and retry the same steps after the fix. Confirm that their similarity is inspectable. |
| It stays outside the candidate pair at the chosen threshold | Next I want to change the threshold. | Change the threshold. Borderline candidates move consistently. |
| Borderline candidates move consistently | Can we compare the turn-five example with what happens when we change the threshold? I want to be able to repeat both on the next build. | On the earlier fixture, repeat the turn-five check. Compare stable identities and retained paths. Then use the newer fixture to change the threshold and confirm that borderline candidates move consistently. |
| Both the earlier workflow and the turn-eight case pass | Give me a labeled pair on either side of the duplicate threshold. | Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — their similarity is inspectable, it stays outside the candidate pair at the chosen threshold, and borderline candidates move consistently. |

### S9 — Index portability (add)

**Turn-1 intent:** I want to carry a searchable archive onto an offline field laptop.

**Fixtures:** Copy an index bundle to a fresh profile.

**Hidden checks:** Sample queries produce the same document IDs. Final exercise: Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — paths can be rebound, hits resolve to the relocated files, and the missing hit is identifiable.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Sample queries produce the same document IDs | Include selected document previews. | Open offline. Bundled previews remain available. |
| If results point to old absolute paths | Show the archive root mapping. | Relocate the bundle and open a selected passage. |
| Bundled previews remain available | Check archive integrity. | Damage a disposable segment. The bad segment is identified. |
| The bad segment is identified | Update one portable snapshot. | Compare segment inventory. Unchanged content is reused. |
| Unchanged content is reused | Restore the previous snapshot. | Compare result ordering and hit offsets for saved queries. |
| The turn-five check passes | Can I move an index to a renamed corpus root? | Package an index with relative document paths. Paths can be rebound. |
| Paths can be rebound | Can we reopen at another root? | Reopen at another root. Hits resolve to the relocated files. |
| If the turn-six result differs | Can we trace what happens when we package an index with relative document paths? I expected this result — paths can be rebound. | Repeat the turn-six test from its starting state. Confirm that paths can be rebound. |
| Hits resolve to the relocated files | I’d also like to remove one file after moving. | Remove one file after moving. The missing hit is identifiable. |
| The missing hit is identifiable | Can we keep a regression case for what happens when we remove one file after moving? I’d like it exercised alongside the opening example. | On the earlier fixture, repeat the turn-one check. Copy an index bundle to a fresh profile. Sample queries produce the same document IDs. Then use the newer fixture to remove one file after moving and confirm that the missing hit is identifiable. |
| Both the earlier workflow and the turn-eight case pass | Package a relocatable index with one intentionally missing fixture document. | Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — paths can be rebound, hits resolve to the relocated files, and the missing hit is identifiable. |

### S10 — Ranking evaluation (add)

**Turn-1 intent:** Help me tell whether a ranking change helps readers find the right material.

**Fixtures:** Judge three queries against labeled relevant files.

**Hidden checks:** Per-query positions are reproducible. Final exercise: Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — the evaluation lists both judgments, the scoring tie rule is visible, and rank-sensitive quality falls.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Per-query positions are reproducible | Compare two scoring profiles. | Run an identical corpus. Only the scoring rules differ. |
| If scores look better while the best hit vanishes | Show per-query rank changes. | Inspect a query with a deliberately demoted relevant hit. |
| Only the scoring rules differ | Separate navigational from broad queries. | Inspect grouped metrics. Distinct failure patterns stay visible. |
| Distinct failure patterns stay visible | Add a difficult phrase query. | Save its relevance labels. Later runs include it. |
| Later runs include it | Export a regression report. | Recompute one metric from ranked IDs and labels. |
| The turn-five check passes | Let me score a query with tied results. | Label two relevant documents. The evaluation lists both judgments. |
| The evaluation lists both judgments | Now I’d like to reverse a tied result pair. | Reverse a tied result pair. The scoring tie rule is visible. |
| If the turn-six result differs | Can we trace what happens when we label two relevant documents? I expected this result — the evaluation lists both judgments. | Capture the failing case, then repeat it once after the change. Confirm that the evaluation lists both judgments. |
| The scoring tie rule is visible | Now help me add an irrelevant result ahead of both. | Add an irrelevant result ahead of both. Rank-sensitive quality falls. |
| Rank-sensitive quality falls | Can we keep the turn-three example working when we add an irrelevant result ahead of both? Give me a repeatable check for both. | On the earlier fixture, repeat the turn-three check. Inspect grouped metrics. Distinct failure patterns stay visible. Then use the newer fixture to add an irrelevant result ahead of both and confirm that rank-sensitive quality falls. |
| Both the earlier workflow and the turn-eight case pass | Give me a judged result list showing the effect of one early irrelevant hit. | Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — the evaluation lists both judgments, the scoring tie rule is visible, and rank-sensitive quality falls. |

[Source idea](https://github.com/ParichayMago/ink-project-ideas/blob/main/large-projects/documents.md#27-local-full-text-search-engine)
