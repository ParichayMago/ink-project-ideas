# reflowable-ebook-reader — Reflowable ebook reader

## Persona

Ebook reader who tests changes on a small, repeatable example before asking for more.

## Stack

- Language: Rust
- Build: cargo build --offline
- Test: cargo test --offline
- Marker: Cargo.toml
- Starter: Start with a Cargo binary with src/main.rs that prints the project name and a local smoke check.

## Product thinking

I work as an ebook reader and need this tool for my local workflow. A reader can change type size, follow footnotes, and keep annotations across editions and devices. Pagination, bidirectional shaping, accessibility order, and stable text anchors all depend on the layout engine.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Reading layout** (add) | Make this illustrated chapter comfortable at several text sizes. | Verify text order, image captions, and reachability of every paragraph. Final exercise: Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — the word remains accessible, neighboring words stay in reading order, and the paragraph reflows without missing text. | Reflow the same chapter in a narrow and wide window. | See S1 | None new |
| 2 | **Library and reading position** (add) | Help me keep several books and editions straight while I read. | Close and reopen both editions and match each to its own chapter. Final exercise: Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — each has its own bookmark, its position survives, and each resumes on its marked passage. | Import two editions with the same title and open different chapters. | See S2 | None new |
| 3 | **Navigation and notes** (add) | I want to follow a footnote and land back on the sentence I left. | Verify the same occurrence is selected. Final exercise: Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — the note anchors to the second line, the note follows the same occurrence, and its surrounding excerpt identifies the intended line. | Highlight a repeated phrase in its second occurrence, follow a note and return, then resize. | See S3 | None new |
| 4 | **Accessible reading controls** (add) | I want to navigate this book comfortably without seeing the whole page. | Count headings reached by keyboard and confirm the next text belongs to the expected section. Final exercise: Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — every line remains reachable, focus lands on that heading, and the focused passage remains visible. | Navigate a chapter using its heading structure and reading order. | See S4 | None new |
| 5 | **Edition changes** (add) | Help me bring my notes to a revised copy of the book. | Check the first relocates and the unresolved one is surfaced. Final exercise: Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — its annotation finds the new location or requests review, ambiguous matches are surfaced, and reopening returns to that occurrence. | Insert a paragraph before one highlight and delete another highlighted passage. | See S5 | None new |
| 6 | **Fixed-layout spreads** (add) | I want to read an illustrated book without losing its page composition. | The gutter joins the correct edges. Final exercise: Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — it appears alone, its halves meet in order, and the spread follows the declared binding. | Open a labeled two-page spread. | See S6 | None new |
| 7 | **Dictionary and lookup** (add) | Help me understand unfamiliar words while staying in the book. | A selected term opens its matching entry. Final exercise: Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — the lookup term excludes the comma, the intended compound remains visible, and the original selection remains in place. | Install a tiny offline glossary. | See S7 | None new |
| 8 | **Read-aloud synchronization** (add) | Let me listen to a chapter and follow the words on screen. | Its highlighted sentence follows the recording. Final exercise: Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — highlighting stays with the spoken words, resume begins at the saved spoken position, and voice and highlight restart together. | Play a chapter with timed narration. | See S8 | None new |
| 9 | **Side-by-side reading** (add) | Help me read a translation beside its original. | Linked paragraph selections open their counterparts. Final exercise: Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — scrolling right leaves it in place, both panes reach the same chapter, and the pinned pane keeps its passage. | Pair two short chapters. | See S9 | None new |
| 10 | **Library synchronization** (add) | I read on two offline devices and want a sensible place to resume. | The confirmed position transfers. Final exercise: Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — both survive synchronization, competing changes are visible, and the chosen position remains stable. | Move progress between two local profiles. | See S10 | None new |

## Session plans

### S1 — Reading layout (add)

**Turn-1 intent:** Make this illustrated chapter comfortable at several text sizes.

**Fixtures:** Reflow the same chapter in a narrow and wide window.

**Hidden checks:** Verify text order, image captions, and reachability of every paragraph. Final exercise: Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — the word remains accessible, neighboring words stay in reading order, and the paragraph reflows without missing text.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Keep my sentence visible when I enlarge the text. | Resize inside a long paragraph and locate the same sentence. |
| If a paragraph disappears at a narrow width | Help me find the first word lost during reflow. | Compare the full reading order at wide and narrow widths. |
| The reading position survives resizing | Let images shrink gracefully on a narrow page. | Check a tall illustration and its caption at two widths. |
| The illustration fits at narrow widths | Handle a word that is wider than the column. | Inspect the next line and verify no characters disappear. |
| The long word stays readable | Reopen at the same passage with a different font. | Compare the surrounding words rather than the page number. |
| The turn-five check passes | Can the reader handle a long unbroken word? | Narrow a page containing a long identifier. The word remains accessible. |
| The word remains accessible | What happens if we enlarge the text one step? | Enlarge the text one step. Neighboring words stay in reading order. |
| If the turn-six result differs | Can we trace what happens when we narrow a page containing a long identifier? I expected this result — the word remains accessible. | Keep the original input and rerun the smallest failing step after the repair. Confirm that the word remains accessible. |
| Neighboring words stay in reading order | Can we widen the page again? | Widen the page again. The paragraph reflows without missing text. |
| The paragraph reflows without missing text | Let’s keep a regression for the turn-four change alongside this case. It should catch a change where we widen the page again and lose the expected result. | On the earlier fixture, repeat the turn-four check. Inspect the next line and verify no characters disappear. Then use the newer fixture to widen the page again and confirm that the paragraph reflows without missing text. |
| Both the earlier workflow and the turn-eight case pass | Give me a small reading sample I can try at three widths. | Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — the word remains accessible, neighboring words stay in reading order, and the paragraph reflows without missing text. |

### S2 — Library and reading position (add)

**Turn-1 intent:** Help me keep several books and editions straight while I read.

**Fixtures:** Import two editions with the same title and open different chapters.

**Hidden checks:** Close and reopen both editions and match each to its own chapter. Final exercise: Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — each has its own bookmark, its position survives, and each resumes on its marked passage.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Show me which edition I’m holding. | Compare author, edition and cover for both entries. |
| If one edition inherits the other’s place | Keep reading history attached to the correct book. | Reopen same-titled editions at their distinct saved sentences. |
| Both editions can be identified | Remember my place in each book independently. | Close both and reopen in reverse order. |
| Their reading positions stay independent | Let me relocate a book without losing its history. | Rename the file and reconnect the original entry. |
| Relocating a file preserves its entry | Handle duplicate imports sensibly. | Import the same bytes twice and inspect edition and progress counts. |
| The turn-five check passes | Let me keep separate places in two editions. | Stop each edition at a different passage. Each has its own bookmark. |
| Each has its own bookmark | Help me rename one library entry. | Rename one library entry. Its position survives. |
| If the turn-six result differs | Can we trace what happens when we stop each edition at a different passage? I expected this result — each has its own bookmark. | Record the discrepancy and retry the same steps after the fix. Confirm that each has its own bookmark. |
| Its position survives | Next I want to open the editions in reverse order. | Open the editions in reverse order. Each resumes on its marked passage. |
| Each resumes on its marked passage | Can we compare the turn-five example with what happens when we open the editions in reverse order? I want to be able to repeat both on the next build. | On the earlier fixture, repeat the turn-five check. Import the same bytes twice and inspect edition and progress counts. Then use the newer fixture to open the editions in reverse order and confirm that each resumes on its marked passage. |
| Both the earlier workflow and the turn-eight case pass | Let me hand off two edition-specific reading positions. | Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — each has its own bookmark, its position survives, and each resumes on its marked passage. |

### S3 — Navigation and notes (add)

**Turn-1 intent:** I want to follow a footnote and land back on the sentence I left.

**Fixtures:** Highlight a repeated phrase in its second occurrence, follow a note and return, then resize.

**Hidden checks:** Verify the same occurrence is selected. Final exercise: Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — the note anchors to the second line, the note follows the same occurrence, and its surrounding excerpt identifies the intended line.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Let me go back through two nested notes. | Follow note A to B and return twice. |
| If Back lands on the wrong repeated phrase | Restore the exact source occurrence of the footnote link. | Follow the second occurrence, return and compare surrounding words. |
| Nested Back returns correctly | Highlight a phrase that crosses a page break. | Reflow and compare the selected words. |
| The highlight survives repagination | Search my notes by the words I actually marked. | Add two similar notes and inspect which passage opens. |
| Note search returns the right passage | Export notes with enough context to find them again. | Match the quote and surrounding text in a separate reader. |
| The turn-five check passes | Can I annotate repeated text accurately? | Highlight the second of two identical lines. The note anchors to the second line. |
| The note anchors to the second line | Can we change the font size? | Change the font size. The note follows the same occurrence. |
| If the turn-six result differs | Can we trace what happens when we highlight the second of two identical lines? I expected this result — the note anchors to the second line. | Repeat the turn-six test from its starting state. Confirm that the note anchors to the second line. |
| The note follows the same occurrence | I’d also like to export the annotation. | Export the annotation. Its surrounding excerpt identifies the intended line. |
| Its surrounding excerpt identifies the intended line | Can we keep a regression case for what happens when we export the annotation? I’d like it exercised alongside the opening example. | On the earlier fixture, repeat the turn-one check. Highlight a repeated phrase in its second occurrence, follow a note and return, then resize. Verify the same occurrence is selected. Then use the newer fixture to export the annotation and confirm that its surrounding excerpt identifies the intended line. |
| Both the earlier workflow and the turn-eight case pass | Export a note that distinguishes the second repeated line. | Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — the note anchors to the second line, the note follows the same occurrence, and its surrounding excerpt identifies the intended line. |

### S4 — Accessible reading controls (add)

**Turn-1 intent:** I want to navigate this book comfortably without seeing the whole page.

**Fixtures:** Navigate a chapter using its heading structure and reading order.

**Hidden checks:** Count headings reached by keyboard and confirm the next text belongs to the expected section. Final exercise: Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — every line remains reachable, focus lands on that heading, and the focused passage remains visible.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Skip from one heading to the next. | Check nested heading levels and the next paragraph reached. |
| If keyboard navigation gets trapped in a note | Return focus to the passage that opened it. | Enter and leave the note twice using only the keyboard. |
| Heading jumps reach the intended text | Let me read image descriptions in context. | Compare an illustration with alt text and a decorative one. |
| Image descriptions follow reading order | Follow a link and return using the keyboard. | Check focus lands at the original link. |
| Focus returns to the source link | Keep my reading controls when I switch books. | Verify the settings and a sensible initial focus in a second book. |
| The turn-five check passes | Let me read at high magnification. | Enlarge text until a paragraph spans screens. Every line remains reachable. |
| Every line remains reachable | Now I’d like to navigate to the next heading by keyboard. | Navigate to the next heading by keyboard. Focus lands on that heading. |
| If the turn-six result differs | Can we trace what happens when we enlarge text until a paragraph spans screens? I expected this result — every line remains reachable. | Capture the failing case, then repeat it once after the change. Confirm that every line remains reachable. |
| Focus lands on that heading | Now help me reduce magnification again. | Reduce magnification again. The focused passage remains visible. |
| The focused passage remains visible | Can we keep the turn-three example working when we reduce magnification again? Give me a repeatable check for both. | On the earlier fixture, repeat the turn-three check. Compare an illustration with alt text and a decorative one. Then use the newer fixture to reduce magnification again and confirm that the focused passage remains visible. |
| Both the earlier workflow and the turn-eight case pass | Give me a keyboard tour that ends back at my reading position. | Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — every line remains reachable, focus lands on that heading, and the focused passage remains visible. |

### S5 — Edition changes (add)

**Turn-1 intent:** Help me bring my notes to a revised copy of the book.

**Fixtures:** Insert a paragraph before one highlight and delete another highlighted passage.

**Hidden checks:** Check the first relocates and the unresolved one is surfaced. Final exercise: Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — its annotation finds the new location or requests review, ambiguous matches are surfaced, and reopening returns to that occurrence.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Show me the old and new surroundings of a migrated note. | Inspect a phrase moved between paragraphs. |
| If a migrated note finds two plausible passages | Show both matches before moving the highlight. | Duplicate the same sentence in two chapters and inspect context. |
| The migrated context is understandable | Ask me about two equally good matches. | Duplicate the annotated phrase and inspect both candidates. |
| Repeated wording yields more than one candidate | Keep unresolved notes recoverable. | Delete the source sentence and reopen the migration review. |
| Unresolved notes remain accessible | Undo a mistaken match without losing the note. | Verify original quote, position and replacement anchor. |
| The turn-five check passes | Can I recover a note whose passage moved chapters? | Move a unique paragraph in a revised edition. Its annotation finds the new location or requests review. |
| Its annotation finds the new location or requests review | What happens if we duplicate that passage elsewhere? | Duplicate that passage elsewhere. Ambiguous matches are surfaced. |
| If the turn-six result differs | Can we trace what happens when we move a unique paragraph in a revised edition? I expected this result — its annotation finds the new location or requests review. | Keep the original input and rerun the smallest failing step after the repair. Confirm that its annotation finds the new location or requests review. |
| Ambiguous matches are surfaced | Can we choose the correct occurrence? | Choose the correct occurrence. Reopening returns to that occurrence. |
| Reopening returns to that occurrence | Let’s keep a regression for the turn-four change alongside this case. It should catch a change where we choose the correct occurrence and lose the expected result. | On the earlier fixture, repeat the turn-four check. Delete the source sentence and reopen the migration review. Then use the newer fixture to choose the correct occurrence and confirm that reopening returns to that occurrence. |
| Both the earlier workflow and the turn-eight case pass | Save a reanchoring decision I can verify in the revised chapter. | Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — its annotation finds the new location or requests review, ambiguous matches are surfaced, and reopening returns to that occurrence. |

### S6 — Fixed-layout spreads (add)

**Turn-1 intent:** I want to read an illustrated book without losing its page composition.

**Fixtures:** Open a labeled two-page spread.

**Hidden checks:** The gutter joins the correct edges. Final exercise: Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — it appears alone, its halves meet in order, and the spread follows the declared binding.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| The gutter joins the correct edges | Show one panel at a time. | Advance through four marked panels. The reading order follows the publication. |
| If pages reverse unexpectedly | Explain the publication’s reading progression. | Compare left-bound and right-bound copies. |
| The reading order follows the publication | Zoom without crossing the gutter accidentally. | Pan at a page boundary. The selected page stays stable. |
| The selected page stays stable | Rotate a device mid-spread. | Compare panel position. The current panel stays selected. |
| The current panel stays selected | Restore a fixed-layout bookmark. | Reopen and inspect spread, zoom and focus. |
| The turn-five check passes | Let the cover stand alone. | Open a fixed-layout book with a single cover. It appears alone. |
| It appears alone | Help me advance to the first two-page illustration. | Advance to the first two-page illustration. Its halves meet in order. |
| If the turn-six result differs | Can we trace what happens when we open a fixed-layout book with a single cover? I expected this result — it appears alone. | Record the discrepancy and retry the same steps after the fix. Confirm that it appears alone. |
| Its halves meet in order | Next I want to switch reading direction. | Switch reading direction. The spread follows the declared binding. |
| The spread follows the declared binding | Can we compare the turn-five example with what happens when we switch reading direction? I want to be able to repeat both on the next build. | On the earlier fixture, repeat the turn-five check. Reopen and inspect spread, zoom and focus. Then use the newer fixture to switch reading direction and confirm that the spread follows the declared binding. |
| Both the earlier workflow and the turn-eight case pass | Give me a spread proof starting with the single cover. | Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — it appears alone, its halves meet in order, and the spread follows the declared binding. |

### S7 — Dictionary and lookup (add)

**Turn-1 intent:** Help me understand unfamiliar words while staying in the book.

**Fixtures:** Install a tiny offline glossary.

**Hidden checks:** A selected term opens its matching entry. Final exercise: Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — the lookup term excludes the comma, the intended compound remains visible, and the original selection remains in place.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| A selected term opens its matching entry | Handle a hyphenated line break. | Select its two fragments. The intended word is queried. |
| If lookup selects neighboring punctuation | Show the normalized lookup text. | Try a term at a sentence boundary. |
| The intended word is queried | Choose dictionaries by passage language. | Mark two language spans. Each uses the correct glossary. |
| Each uses the correct glossary | Save a word with its reading context. | Revisit it later. The source phrase opens. |
| The source phrase opens | Move the vocabulary list to a fresh profile. | Compare lemmas, notes and source anchors. |
| The turn-five check passes | Can lookup ignore punctuation? | Select a word beside a comma. The lookup term excludes the comma. |
| The lookup term excludes the comma | Can we select a hyphenated proper name? | Select a hyphenated proper name. The intended compound remains visible. |
| If the turn-six result differs | Can we trace what happens when we select a word beside a comma? I expected this result — the lookup term excludes the comma. | Repeat the turn-six test from its starting state. Confirm that the lookup term excludes the comma. |
| The intended compound remains visible | I’d also like to return from a missing entry. | Return from a missing entry. The original selection remains in place. |
| The original selection remains in place | Can we keep a regression case for what happens when we return from a missing entry? I’d like it exercised alongside the opening example. | On the earlier fixture, repeat the turn-one check. Install a tiny offline glossary. A selected term opens its matching entry. Then use the newer fixture to return from a missing entry and confirm that the original selection remains in place. |
| Both the earlier workflow and the turn-eight case pass | Give me a lookup example that returns to the selected compound. | Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — the lookup term excludes the comma, the intended compound remains visible, and the original selection remains in place. |

### S8 — Read-aloud synchronization (add)

**Turn-1 intent:** Let me listen to a chapter and follow the words on screen.

**Fixtures:** Play a chapter with timed narration.

**Hidden checks:** Its highlighted sentence follows the recording. Final exercise: Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — highlighting stays with the spoken words, resume begins at the saved spoken position, and voice and highlight restart together.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Its highlighted sentence follows the recording | Jump from text to narration. | Select a later sentence. Audio begins at its mapped interval. |
| If highlights start early | Show the active sentence’s audio range. | Step across two sentence boundaries. |
| Audio begins at its mapped interval | Change narration speed. | Compare source timestamps. Text stays aligned. |
| Text stays aligned | Skip a footnote while listening. | Resume the body. Narration returns to the next sentence. |
| Narration returns to the next sentence | Reopen a listening session. | Compare voice, speed and active phrase. |
| The turn-five check passes | Let me slow the narrator mid-sentence. | Change speed during a marked sentence. Highlighting stays with the spoken words. |
| Highlighting stays with the spoken words | Now I’d like to pause on a paragraph boundary. | Pause on a paragraph boundary. Resume begins at the saved spoken position. |
| If the turn-six result differs | Can we trace what happens when we change speed during a marked sentence? I expected this result — highlighting stays with the spoken words. | Capture the failing case, then repeat it once after the change. Confirm that highlighting stays with the spoken words. |
| Resume begins at the saved spoken position | Now help me skip back one sentence. | Skip back one sentence. Voice and highlight restart together. |
| Voice and highlight restart together | Can we keep the turn-three example working when we skip back one sentence? Give me a repeatable check for both. | On the earlier fixture, repeat the turn-three check. Compare source timestamps. Text stays aligned. Then use the newer fixture to skip back one sentence and confirm that voice and highlight restart together. |
| Both the earlier workflow and the turn-eight case pass | Save a spoken excerpt that starts and stops at sentence boundaries. | Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — highlighting stays with the spoken words, resume begins at the saved spoken position, and voice and highlight restart together. |

### S9 — Side-by-side reading (add)

**Turn-1 intent:** Help me read a translation beside its original.

**Fixtures:** Pair two short chapters.

**Hidden checks:** Linked paragraph selections open their counterparts. Final exercise: Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — scrolling right leaves it in place, both panes reach the same chapter, and the pinned pane keeps its passage.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Linked paragraph selections open their counterparts | Allow one paragraph to match two. | Link split translations. Both ranges are highlighted. |
| If repeated paragraphs match incorrectly | Show surrounding passages for each candidate. | Verify a duplicate sentence in two chapters. |
| Both ranges are highlighted | Scroll either pane independently. | Relock at a known pair. Both panes return to aligned text. |
| Both panes return to aligned text | Mark a missing translation. | Inspect the gap. Later pairs keep their matches. |
| Later pairs keep their matches | Export a bilingual reading list. | Follow samples from both sides in a new profile. |
| The turn-five check passes | Can two translations scroll independently? | Pin a passage on the left. Scrolling right leaves it in place. |
| Scrolling right leaves it in place | What happens if we link matching chapter starts? | Link matching chapter starts. Both panes reach the same chapter. |
| If the turn-six result differs | Can we trace what happens when we pin a passage on the left? I expected this result — scrolling right leaves it in place. | Keep the original input and rerun the smallest failing step after the repair. Confirm that scrolling right leaves it in place. |
| Both panes reach the same chapter | Can we unlink before changing font size? | Unlink before changing font size. The pinned pane keeps its passage. |
| The pinned pane keeps its passage | Let’s keep a regression for the turn-four change alongside this case. It should catch a change where we unlink before changing font size and lose the expected result. | On the earlier fixture, repeat the turn-four check. Inspect the gap. Later pairs keep their matches. Then use the newer fixture to unlink before changing font size and confirm that the pinned pane keeps its passage. |
| Both the earlier workflow and the turn-eight case pass | Let me hand off two matched passages with the left side pinned. | Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — scrolling right leaves it in place, both panes reach the same chapter, and the pinned pane keeps its passage. |

### S10 — Library synchronization (add)

**Turn-1 intent:** I read on two offline devices and want a sensible place to resume.

**Fixtures:** Move progress between two local profiles.

**Hidden checks:** The confirmed position transfers. Final exercise: Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — both survive synchronization, competing changes are visible, and the chosen position remains stable.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| The confirmed position transfers | Merge independent bookmarks. | Add one on each copy. Both survive. |
| If page number changes with font size | Sync the passage anchor instead. | Reflow on the receiving device and locate its surrounding sentence. |
| Both survive | Keep deliberate rereading distinct from furthest progress. | Move back a chapter. Both positions remain identifiable. |
| Both positions remain identifiable | Resolve simultaneous note edits. | Compare source revisions. Both texts remain recoverable. |
| Both texts remain recoverable | Repeat sync after reconnecting. | Check counts, positions and absence of duplicate notes. |
| The turn-five check passes | Can two devices keep competing bookmarks? | Edit two distinct bookmarks offline. Both survive synchronization. |
| Both survive synchronization | Help me change one bookmark on both devices. | Change one bookmark on both devices. Competing changes are visible. |
| If the turn-six result differs | Can we trace what happens when we edit two distinct bookmarks offline? I expected this result — both survive synchronization. | Record the discrepancy and retry the same steps after the fix. Confirm that both survive synchronization. |
| Competing changes are visible | Next I want to repeat synchronization after resolution. | Repeat synchronization after resolution. The chosen position remains stable. |
| The chosen position remains stable | Can we compare the turn-five example with what happens when we repeat synchronization after resolution? I want to be able to repeat both on the next build. | On the earlier fixture, repeat the turn-five check. Check counts, positions and absence of duplicate notes. Then use the newer fixture to repeat synchronization after resolution and confirm that the chosen position remains stable. |
| Both the earlier workflow and the turn-eight case pass | Show the two-device bookmark decisions after a second synchronization. | Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — both survive synchronization, competing changes are visible, and the chosen position remains stable. |

[Source idea](https://github.com/ParichayMago/ink-project-ideas/blob/main/large-projects/documents.md#21-reflowable-ebook-reader)
