# pdf-renderer-and-annotation-editor — PDF renderer and annotation editor

## Persona

Document reviewer who tests changes on a small, repeatable example before asking for more.

## Stack

- Language: Rust
- Build: cargo build --offline
- Test: cargo test --offline
- Marker: Cargo.toml
- Starter: Start with a Cargo binary with src/main.rs that prints the project name and a local smoke check.

## Product thinking

I work as a document reviewer and need this tool for my local workflow. A reviewer opens complex drawings, marks them up, and exchanges revisions with other readers. Page transforms, embedded fonts, transparency, incremental saves, and annotation appearance must line up.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Page rendering** (add) | Let me inspect this technical drawing at any zoom. | Compare landmarks and layering with a reference render. Final exercise: Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — all four labeled crop corners remain correct, its label remains under the target, and the original crop orientation returns. | Render a fixture with vectors, embedded text, transparency and a rotated crop box. | See S1 | None new |
| 2 | **Document navigation and search** (add) | Help me find a specific detail in a thick drawing set. | Visit each result in order and match its page and bounds to the visible label. Final exercise: Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — one match covers both pieces, highlights follow the matching text, and the correct page and phrase return. | Search for a repeated part label across three pages. | See S2 | None new |
| 3 | **Precise annotations** (add) | I want my callout to point to the same bolt after I rotate the page. | Verify the anchor in page coordinates and the independent reader’s display. Final exercise: Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — its bounds enclose that word, the markup stays on the word, and its corners still register with the word. | Place a callout at a known point, rotate and zoom, then reopen. | See S3 | None new |
| 4 | **Forms and review stamps** (add) | I need to fill a review sheet and mark who approved it. | Reopen the sheet independently and compare field value, visible text and stamp position. Final exercise: Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — both show the shared value, both widgets clear together, and editing the field leaves the stamp alone. | Fill a labeled field and place one dated approval stamp. | See S4 | None new |
| 5 | **Revision handling** (add) | I receive updated drawings and need to see which comments still apply. | Check callouts on unchanged pages, surface uncertain matches, and verify the source revision still opens. Final exercise: Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — the revision list identifies the updated object, the annotation shows its earlier text, and the revised text returns. | Reorder two pages and replace a third. | See S5 | None new |
| 6 | **Text extraction** (add) | I need reliable text from PDFs with columns and unusual fonts. | Sentence order follows the chosen reading order. Final exercise: Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — each column’s sentence stays together, it appears once in the expected position, and the extraction excludes left-column text. | Extract a two-column numbered page. | See S6 | None new |
| 7 | **Color and print separations** (add) | Let a reviewer inspect how a PDF will print on different plates. | Each appears on the intended separation. Final exercise: Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — both relevant plates show coverage, the process patch remains, and its labels and patches agree with the inspector. | Open spot and process patches. | See S7 | None new |
| 8 | **Page assembly** (add) | Help me build a review packet from several drawing sets. | Output order matches the selected list. Final exercise: Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — the bookmark still targets that chapter, the original destination stays identifiable, and original page numbering returns. | Merge labeled pages from two files. | See S8 | None new |
| 9 | **Large-file access** (optimise) | Let me inspect a huge drawing set before every page has loaded. | The first requested page becomes readable with bounded memory. Final exercise: Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — early reads are visible, the requested page resolves, and repeated reads or cache hits are distinguishable. | Open a large local fixture. | See S9 | None new |
| 10 | **Review layers** (add) | Help several disciplines mark the same sheets without obscuring each other. | Each group can be isolated. Final exercise: Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — both are visible initially, the other reviewer’s marks survive, and the hidden marks are absent from that review copy. | Put two annotations in named review groups. | See S10 | None new |

## Session plans

### S1 — Page rendering (add)

**Turn-1 intent:** Let me inspect this technical drawing at any zoom.

**Fixtures:** Render a fixture with vectors, embedded text, transparency and a rotated crop box.

**Hidden checks:** Compare landmarks and layering with a reference render. Final exercise: Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — all four labeled crop corners remain correct, its label remains under the target, and the original crop orientation returns.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Zoom a technical line drawing without moving the selected feature. | Compare marked page coordinates at two zooms. |
| If the cropped page is rotated around the wrong point | Trace one labeled corner into the rendered view. | Compare all four corners of a known rotated crop box. |
| The zoomed landmark stays fixed | Show rotated and cropped pages upright. | Render distinct corner labels and inspect all four. |
| Corners render in the correct orientation | Tell me where a font substitution changed the page. | Open a fixture with one unavailable font and inspect the warning. |
| Font substitution can be identified | Save a reference image of this view. | Compare visible landmarks and transparency against an independent render. |
| The turn-five check passes | Can I inspect a rotated page with a crop box? | Rotate a cropped page by a quarter turn. All four labeled crop corners remain correct. |
| All four labeled crop corners remain correct | Help me zoom around one corner. | Zoom around one corner. Its label remains under the target. |
| If the turn-six result differs | Can we trace what happens when we rotate a cropped page by a quarter turn? I expected this result — all four labeled crop corners remain correct. | Record the discrepancy and retry the same steps after the fix. Confirm that all four labeled crop corners remain correct. |
| Its label remains under the target | Next I want to reset rotation. | Reset rotation. The original crop orientation returns. |
| The original crop orientation returns | Can we compare the turn-five example with what happens when we reset rotation? I want to be able to repeat both on the next build. | On the earlier fixture, repeat the turn-five check. Compare visible landmarks and transparency against an independent render. Then use the newer fixture to reset rotation and confirm that the original crop orientation returns. |
| Both the earlier workflow and the turn-eight case pass | Give me a page proof with all four rotated crop corners labeled. | Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — all four labeled crop corners remain correct, its label remains under the target, and the original crop orientation returns. |

### S2 — Document navigation and search (add)

**Turn-1 intent:** Help me find a specific detail in a thick drawing set.

**Fixtures:** Search for a repeated part label across three pages.

**Hidden checks:** Visit each result in order and match its page and bounds to the visible label. Final exercise: Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — one match covers both pieces, highlights follow the matching text, and the correct page and phrase return.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Jump between exact occurrences on the same page. | Verify each highlighted bounding box. |
| If both hits highlight the same occurrence | Keep page-space bounds for each text match. | Step forward and backward between two identical labels. |
| Repeated occurrences have distinct highlights | Let me navigate by drawing label instead of physical page number. | Use repeated page labels in two sections and inspect destinations. |
| Duplicate page labels can be disambiguated | Keep a return path after following a callout link. | Follow two links and go back twice. |
| Link history returns to the original detail | Remember a view of one drawing. | Reopen and compare zoom, page and visible detail. |
| The turn-five check passes | Let search span a line break. | Find a phrase split across lines. One match covers both pieces. |
| One match covers both pieces | Can we rotate the page? | Rotate the page. Highlights follow the matching text. |
| If the turn-six result differs | Can we trace what happens when we find a phrase split across lines? I expected this result — one match covers both pieces. | Repeat the turn-six test from its starting state. Confirm that one match covers both pieces. |
| Highlights follow the matching text | I’d also like to revisit the hit after another search. | Revisit the hit after another search. The correct page and phrase return. |
| The correct page and phrase return | Can we keep a regression case for what happens when we revisit the hit after another search? I’d like it exercised alongside the opening example. | On the earlier fixture, repeat the turn-one check. Search for a repeated part label across three pages. Visit each result in order and match its page and bounds to the visible label. Then use the newer fixture to revisit the hit after another search and confirm that the correct page and phrase return. |
| Both the earlier workflow and the turn-eight case pass | Show me the phrase hit on both lines at the rotated orientation. | Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — one match covers both pieces, highlights follow the matching text, and the correct page and phrase return. |

### S3 — Precise annotations (add)

**Turn-1 intent:** I want my callout to point to the same bolt after I rotate the page.

**Fixtures:** Place a callout at a known point, rotate and zoom, then reopen.

**Hidden checks:** Verify the anchor in page coordinates and the independent reader’s display. Final exercise: Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — its bounds enclose that word, the markup stays on the word, and its corners still register with the word.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Move the arrow tip without moving the note box. | Inspect both endpoints in page coordinates. |
| If the arrow moves when I rotate the sheet | Store the annotation tip against the intended page point. | Rotate twice and measure its distance to the bolt in a second reader. |
| The arrow tip stays attached | Place the same callout on a rotated sheet. | Open externally and measure its target. |
| The rotated-sheet callout is stable | Let me edit an annotation through two incremental saves. | Check a fresh reader shows the latest appearance once. |
| Repeated saves show one current annotation | Undo a misplaced highlight. | Compare page contents, remaining annotations and original source bytes. |
| The turn-five check passes | Can a markup survive page rotation? | Draw a rectangle around a word. Its bounds enclose that word. |
| Its bounds enclose that word | Now I’d like to rotate the page ninety degrees. | Rotate the page ninety degrees. The markup stays on the word. |
| If the turn-six result differs | Can we trace what happens when we draw a rectangle around a word? I expected this result — its bounds enclose that word. | Capture the failing case, then repeat it once after the change. Confirm that its bounds enclose that word. |
| The markup stays on the word | Now help me export and reopen the annotation. | Export and reopen the annotation. Its corners still register with the word. |
| Its corners still register with the word | Can we keep the turn-three example working when we export and reopen the annotation? Give me a repeatable check for both. | On the earlier fixture, repeat the turn-three check. Open externally and measure its target. Then use the newer fixture to export and reopen the annotation and confirm that its corners still register with the word. |
| Both the earlier workflow and the turn-eight case pass | Prepare an annotation proof at two rotations of the same word. | Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — its bounds enclose that word, the markup stays on the word, and its corners still register with the word. |

### S4 — Forms and review stamps (add)

**Turn-1 intent:** I need to fill a review sheet and mark who approved it.

**Fixtures:** Fill a labeled field and place one dated approval stamp.

**Hidden checks:** Reopen the sheet independently and compare field value, visible text and stamp position. Final exercise: Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — both show the shared value, both widgets clear together, and editing the field leaves the stamp alone.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Keep two fields with different names independent. | Edit each and reopen in another reader. |
| If a saved field looks empty in another reader | Keep its visible appearance consistent with its field value. | Inspect the stored value and rendered appearance after reopening. |
| Editing one field leaves the other intact | Respect a field that was marked read-only. | Attempt an edit and inspect its saved value. |
| Read-only fields are respected | Keep the stamp aligned when the page rotates. | Compare its bounding box to the printed approval box. |
| The approval stamp stays registered | Give me an editable copy and a flattened review copy. | Verify visible appearance in both and field editability in only the intended copy. |
| The turn-five check passes | Can identical field names share one value? | Fill one of two linked widgets. Both show the shared value. |
| Both show the shared value | What happens if we clear the form? | Clear the form. Both widgets clear together. |
| If the turn-six result differs | Can we trace what happens when we fill one of two linked widgets? I expected this result — both show the shared value. | Keep the original input and rerun the smallest failing step after the repair. Confirm that both show the shared value. |
| Both widgets clear together | Can we apply a review stamp beside a widget? | Apply a review stamp beside a widget. Editing the field leaves the stamp alone. |
| Editing the field leaves the stamp alone | Let’s keep a regression for the turn-four change alongside this case. It should catch a change where we apply a review stamp beside a widget and lose the expected result. | On the earlier fixture, repeat the turn-four check. Compare its bounding box to the printed approval box. Then use the newer fixture to apply a review stamp beside a widget and confirm that editing the field leaves the stamp alone. |
| Both the earlier workflow and the turn-eight case pass | Give me a form where I can verify the linked widgets and independent stamp. | Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — both show the shared value, both widgets clear together, and editing the field leaves the stamp alone. |

### S5 — Revision handling (add)

**Turn-1 intent:** I receive updated drawings and need to see which comments still apply.

**Fixtures:** Reorder two pages and replace a third.

**Hidden checks:** Check callouts on unchanged pages, surface uncertain matches, and verify the source revision still opens. Final exercise: Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — the revision list identifies the updated object, the annotation shows its earlier text, and the revised text returns.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Match old and new pages with identical titles. | Use distinct landmarks to inspect ambiguous matches. |
| If all comments shift after a page insertion | Match the old sheet to the new drawing before carrying comments. | Insert a page ahead of an unchanged sheet and compare its callout coordinates. |
| The page match is unambiguous | Keep comments from a removed page available. | Remove its sheet and locate its unresolved notes. |
| Removed sheets’ notes remain recoverable | Compare the versions at the same drawing point. | Inspect a deliberately shifted feature at matched zoom. |
| The difference can be inspected at matched scale | Export the reviewed revision separately. | Verify the new page order, carried comments and untouched original. |
| The turn-five check passes | Can I tell revisions apart on one page? | Append a changed annotation. The revision list identifies the updated object. |
| The revision list identifies the updated object | Help me inspect the earlier revision. | Inspect the earlier revision. The annotation shows its earlier text. |
| If the turn-six result differs | Can we trace what happens when we append a changed annotation? I expected this result — the revision list identifies the updated object. | Record the discrepancy and retry the same steps after the fix. Confirm that the revision list identifies the updated object. |
| The annotation shows its earlier text | Next I want to return to the latest revision. | Return to the latest revision. The revised text returns. |
| The revised text returns | Can we compare the turn-five example with what happens when we return to the latest revision? I want to be able to repeat both on the next build. | On the earlier fixture, repeat the turn-five check. Verify the new page order, carried comments and untouched original. Then use the newer fixture to return to the latest revision and confirm that the revised text returns. |
| Both the earlier workflow and the turn-eight case pass | Make a revision comparison centered on just the changed annotation. | Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — the revision list identifies the updated object, the annotation shows its earlier text, and the revised text returns. |

### S6 — Text extraction (add)

**Turn-1 intent:** I need reliable text from PDFs with columns and unusual fonts.

**Fixtures:** Extract a two-column numbered page.

**Hidden checks:** Sentence order follows the chosen reading order. Final exercise: Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — each column’s sentence stays together, it appears once in the expected position, and the extraction excludes left-column text.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Sentence order follows the chosen reading order | Copy text spanning line breaks. | Compare the clipboard. Word boundaries remain correct. |
| If letters map to the wrong characters | Show glyph codes and Unicode mappings. | Inspect a known ligature in two fonts. |
| Word boundaries remain correct | Handle rotated labels. | Select vertical text. Characters retain the intended order. |
| Characters retain the intended order | Surface uncertain mappings. | Remove the mapping table. The fallback is identifiable. |
| The fallback is identifiable | Export text with page coordinates. | Match selected strings to their original page regions. |
| The turn-five check passes | Can a two-column page extract in reading order? | Extract two labeled columns. Each column’s sentence stays together. |
| Each column’s sentence stays together | Can we add a spanning title? | Add a spanning title. It appears once in the expected position. |
| If the turn-six result differs | Can we trace what happens when we extract two labeled columns? I expected this result — each column’s sentence stays together. | Repeat the turn-six test from its starting state. Confirm that each column’s sentence stays together. |
| It appears once in the expected position | I’d also like to select only the right column. | Select only the right column. The extraction excludes left-column text. |
| The extraction excludes left-column text | Can we keep a regression case for what happens when we select only the right column? I’d like it exercised alongside the opening example. | On the earlier fixture, repeat the turn-one check. Extract a two-column numbered page. Sentence order follows the chosen reading order. Then use the newer fixture to select only the right column and confirm that the extraction excludes left-column text. |
| Both the earlier workflow and the turn-eight case pass | Export the two-column passage with its title in reading order. | Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — each column’s sentence stays together, it appears once in the expected position, and the extraction excludes left-column text. |

### S7 — Color and print separations (add)

**Turn-1 intent:** Let a reviewer inspect how a PDF will print on different plates.

**Fixtures:** Open spot and process patches.

**Hidden checks:** Each appears on the intended separation. Final exercise: Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — both relevant plates show coverage, the process patch remains, and its labels and patches agree with the inspector.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Each appears on the intended separation | Show me the difference when a patch overprints the one below it. | Compare overlapping patches. Knockout and overprint differ visibly. |
| If a spot color disappears | Trace its alternate color and separation name. | Toggle the named plate on a reference patch. |
| Knockout and overprint differ visibly | Proof a chosen profile. | Sample a neutral strip. The profile is identified. |
| The profile is identified | Preview ink coverage. | Inspect a known composite patch. The sum matches its component values. |
| The sum matches its component values | Export a separation report. | Compare named inks and page usage with an independent reader. |
| The turn-five check passes | Let me identify overprinting spot ink. | Inspect a spot patch over process color. Both relevant plates show coverage. |
| Both relevant plates show coverage | Now I’d like to turn off the spot plate. | Turn off the spot plate. The process patch remains. |
| If the turn-six result differs | Can we trace what happens when we inspect a spot patch over process color? I expected this result — both relevant plates show coverage. | Capture the failing case, then repeat it once after the change. Confirm that both relevant plates show coverage. |
| The process patch remains | Now help me export a separation preview. | Export a separation preview. Its labels and patches agree with the inspector. |
| Its labels and patches agree with the inspector | Can we keep the turn-three example working when we export a separation preview? Give me a repeatable check for both. | On the earlier fixture, repeat the turn-three check. Sample a neutral strip. The profile is identified. Then use the newer fixture to export a separation preview and confirm that its labels and patches agree with the inspector. |
| Both the earlier workflow and the turn-eight case pass | Give print production a labeled spot-over-process separation proof. | Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — both relevant plates show coverage, the process patch remains, and its labels and patches agree with the inspector. |

### S8 — Page assembly (add)

**Turn-1 intent:** Help me build a review packet from several drawing sets.

**Fixtures:** Merge labeled pages from two files.

**Hidden checks:** Output order matches the selected list. Final exercise: Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — the bookmark still targets that chapter, the original destination stays identifiable, and original page numbering returns.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Output order matches the selected list | Remove a sheet with a bookmark. | Inspect navigation. The orphan destination is handled explicitly. |
| If page resources collide | Identify resource ownership after copying. | Combine pages with same-named but different fonts. |
| The orphan destination is handled explicitly | Rotate one imported page. | Compare bounds. Other sheets retain their orientations. |
| Other sheets retain their orientations | Keep links inside an imported section. | Move the section. Internal destinations follow their pages. |
| Internal destinations follow their pages | Save the packet separately. | Open it independently and verify both source files retain their hashes. |
| The turn-five check passes | Can bookmarks survive page insertion? | Insert a page before a bookmarked chapter. The bookmark still targets that chapter. |
| The bookmark still targets that chapter | What happens if we duplicate the chapter page? | Duplicate the chapter page. The original destination stays identifiable. |
| If the turn-six result differs | Can we trace what happens when we insert a page before a bookmarked chapter? I expected this result — the bookmark still targets that chapter. | Keep the original input and rerun the smallest failing step after the repair. Confirm that the bookmark still targets that chapter. |
| The original destination stays identifiable | Can we remove the inserted page? | Remove the inserted page. Original page numbering returns. |
| Original page numbering returns | Let’s keep a regression for the turn-four change alongside this case. It should catch a change where we remove the inserted page and lose the expected result. | On the earlier fixture, repeat the turn-four check. Move the section. Internal destinations follow their pages. Then use the newer fixture to remove the inserted page and confirm that original page numbering returns. |
| Both the earlier workflow and the turn-eight case pass | Make me an assembled copy with a verifiable chapter bookmark. | Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — the bookmark still targets that chapter, the original destination stays identifiable, and original page numbering returns. |

### S9 — Large-file access (optimise)

**Turn-1 intent:** Let me inspect a huge drawing set before every page has loaded.

**Fixtures:** Open a large local fixture.

**Hidden checks:** The first requested page becomes readable with bounded memory. Final exercise: Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — early reads are visible, the requested page resolves, and repeated reads or cache hits are distinguishable.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| The first requested page becomes readable with bounded memory | Jump directly to a distant sheet. | Time the jump. Unrelated page images stay unloaded. |
| If opening one page decodes the whole file | Show which objects were loaded. | Compare object counts for one page and ten. |
| Unrelated page images stay unloaded | Cancel a slow thumbnail batch. | Inspect active work. Foreground page rendering continues. |
| Foreground page rendering continues | Bound the image cache. | Revisit evicted pages. Pixels match fresh renders. |
| Pixels match fresh renders | Reopen after closing the large file. | Compare process memory and first-page output across runs. |
| The turn-five check passes | Can I jump near the end before everything loads? | Open a large local test PDF through a counted reader. Early reads are visible. |
| Early reads are visible | Help me jump to its last indexed page. | Jump to its last indexed page. The requested page resolves. |
| If the turn-six result differs | Can we trace what happens when we open a large local test PDF through a counted reader? I expected this result — early reads are visible. | Record the discrepancy and retry the same steps after the fix. Confirm that early reads are visible. |
| The requested page resolves | Next I want to revisit the same page. | Revisit the same page. Repeated reads or cache hits are distinguishable. |
| Repeated reads or cache hits are distinguishable | Can we compare the turn-five example with what happens when we revisit the same page? I want to be able to repeat both on the next build. | On the earlier fixture, repeat the turn-five check. Compare process memory and first-page output across runs. Then use the newer fixture to revisit the same page and confirm that repeated reads or cache hits are distinguishable. |
| Both the earlier workflow and the turn-eight case pass | Show which reads were needed to reach and revisit the last page. | Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — early reads are visible, the requested page resolves, and repeated reads or cache hits are distinguishable. |

### S10 — Review layers (add)

**Turn-1 intent:** Help several disciplines mark the same sheets without obscuring each other.

**Fixtures:** Put two annotations in named review groups.

**Hidden checks:** Each group can be isolated. Final exercise: Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — both are visible initially, the other reviewer’s marks survive, and the hidden marks are absent from that review copy.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Each group can be isolated | Assign printing separately from visibility. | Export a proof. Screen-only notes are excluded. |
| If hiding one group hides both | Show annotation-to-group membership. | Toggle groups containing overlapping marks. |
| Screen-only notes are excluded | Lock an approved layer. | Try moving its callout. Editable layers still accept changes. |
| Editable layers still accept changes | Import another reviewer’s similarly named group. | Inspect origin and IDs. Existing notes keep their ownership. |
| Existing notes keep their ownership | Let another reviewer open the finished PDF in a different reader. | Compare visible appearances, group names and print behavior. |
| The turn-five check passes | Let two reviewers hide their own marks. | Create marks on two review layers. Both are visible initially. |
| Both are visible initially | Can we hide just one layer? | Hide just one layer. The other reviewer’s marks survive. |
| If the turn-six result differs | Can we trace what happens when we create marks on two review layers? I expected this result — both are visible initially. | Repeat the turn-six test from its starting state. Confirm that both are visible initially. |
| The other reviewer’s marks survive | I’d also like to export visible marks only. | Export visible marks only. The hidden marks are absent from that review copy. |
| The hidden marks are absent from that review copy | Can we keep a regression case for what happens when we export visible marks only? I’d like it exercised alongside the opening example. | On the earlier fixture, repeat the turn-one check. Put two annotations in named review groups. Each group can be isolated. Then use the newer fixture to export visible marks only and confirm that the hidden marks are absent from that review copy. |
| Both the earlier workflow and the turn-eight case pass | Give me a visible-only review copy with one reviewer’s marks hidden. | Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — both are visible initially, the other reviewer’s marks survive, and the hidden marks are absent from that review copy. |

[Source idea](https://github.com/ParichayMago/ink-project-ideas/blob/main/large-projects/documents.md#26-pdf-renderer-and-annotation-editor)
