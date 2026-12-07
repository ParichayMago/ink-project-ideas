# Documents, publishing, and knowledge tools

[Browse all 50 projects](README.md) · [How to choose a follow-up](README.md#using-a-milestone)

## 21. Reflowable ebook reader

A reader can change type size, follow footnotes, and keep annotations across editions and devices.

**Engineering depth.** Pagination, bidirectional shaping, accessibility order, and stable text anchors all depend on the layout engine.

**Milestones** — [Reading layout](#211-reading-layout) · [Library and reading position](#212-library-and-reading-position) · [Navigation and notes](#213-navigation-and-notes) · [Accessible reading controls](#214-accessible-reading-controls) · [Edition changes](#215-edition-changes) · [Fixed-layout spreads](#216-fixed-layout-spreads) · [Dictionary and lookup](#217-dictionary-and-lookup) · [Read-aloud synchronization](#218-read-aloud-synchronization) · [Side-by-side reading](#219-side-by-side-reading) · [Library synchronization](#2110-library-synchronization)

### 21.1 Reading layout

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Make this illustrated chapter comfortable at several text sizes. | Reflow the same chapter in a narrow and wide window. Verify text order, image captions, and reachability of every paragraph. |
| 2 | If the opening check passes | Keep my sentence visible when I enlarge the text. | Resize inside a long paragraph and locate the same sentence. |
| 2 | If a paragraph disappears at a narrow width | Help me find the first word lost during reflow. | Compare the full reading order at wide and narrow widths. |
| 3 | The reading position survives resizing | Let images shrink gracefully on a narrow page. | Check a tall illustration and its caption at two widths. |
| 4 | The illustration fits at narrow widths | Handle a word that is wider than the column. | Inspect the next line and verify no characters disappear. |
| 5 | The long word stays readable | Reopen at the same passage with a different font. | Compare the surrounding words rather than the page number. |
| 6 | The turn-five check passes | Can the reader handle a long unbroken word? | Narrow a page containing a long identifier. The word remains accessible. |
| 7 | The word remains accessible | What happens if we enlarge the text one step? | Enlarge the text one step. Neighboring words stay in reading order. |
| 7 | If the turn-six result differs | Can we trace what happens when we narrow a page containing a long identifier? I expected this result — the word remains accessible. | Keep the original input and rerun the smallest failing step after the repair. Confirm that the word remains accessible. |
| 8 | Neighboring words stay in reading order | Can we widen the page again? | Widen the page again. The paragraph reflows without missing text. |
| 9 | The paragraph reflows without missing text | Let’s keep a regression for the turn-four change alongside this case. It should catch a change where we widen the page again and lose the expected result. | On the earlier fixture, repeat the turn-four check. Inspect the next line and verify no characters disappear. Then use the newer fixture to widen the page again and confirm that the paragraph reflows without missing text. |
| 10 | Both the earlier workflow and the turn-eight case pass | Give me a small reading sample I can try at three widths. | Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — the word remains accessible, neighboring words stay in reading order, and the paragraph reflows without missing text. |

### 21.2 Library and reading position

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help me keep several books and editions straight while I read. | Import two editions with the same title and open different chapters. Close and reopen both editions and match each to its own chapter. |
| 2 | If the opening check passes | Show me which edition I’m holding. | Compare author, edition and cover for both entries. |
| 2 | If one edition inherits the other’s place | Keep reading history attached to the correct book. | Reopen same-titled editions at their distinct saved sentences. |
| 3 | Both editions can be identified | Remember my place in each book independently. | Close both and reopen in reverse order. |
| 4 | Their reading positions stay independent | Let me relocate a book without losing its history. | Rename the file and reconnect the original entry. |
| 5 | Relocating a file preserves its entry | Handle duplicate imports sensibly. | Import the same bytes twice and inspect edition and progress counts. |
| 6 | The turn-five check passes | Let me keep separate places in two editions. | Stop each edition at a different passage. Each has its own bookmark. |
| 7 | Each has its own bookmark | Help me rename one library entry. | Rename one library entry. Its position survives. |
| 7 | If the turn-six result differs | Can we trace what happens when we stop each edition at a different passage? I expected this result — each has its own bookmark. | Record the discrepancy and retry the same steps after the fix. Confirm that each has its own bookmark. |
| 8 | Its position survives | Next I want to open the editions in reverse order. | Open the editions in reverse order. Each resumes on its marked passage. |
| 9 | Each resumes on its marked passage | Can we compare the turn-five example with what happens when we open the editions in reverse order? I want to be able to repeat both on the next build. | On the earlier fixture, repeat the turn-five check. Import the same bytes twice and inspect edition and progress counts. Then use the newer fixture to open the editions in reverse order and confirm that each resumes on its marked passage. |
| 10 | Both the earlier workflow and the turn-eight case pass | Let me hand off two edition-specific reading positions. | Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — each has its own bookmark, its position survives, and each resumes on its marked passage. |

### 21.3 Navigation and notes

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | I want to follow a footnote and land back on the sentence I left. | Highlight a repeated phrase in its second occurrence, follow a note and return, then resize. Verify the same occurrence is selected. |
| 2 | If the opening check passes | Let me go back through two nested notes. | Follow note A to B and return twice. |
| 2 | If Back lands on the wrong repeated phrase | Restore the exact source occurrence of the footnote link. | Follow the second occurrence, return and compare surrounding words. |
| 3 | Nested Back returns correctly | Highlight a phrase that crosses a page break. | Reflow and compare the selected words. |
| 4 | The highlight survives repagination | Search my notes by the words I actually marked. | Add two similar notes and inspect which passage opens. |
| 5 | Note search returns the right passage | Export notes with enough context to find them again. | Match the quote and surrounding text in a separate reader. |
| 6 | The turn-five check passes | Can I annotate repeated text accurately? | Highlight the second of two identical lines. The note anchors to the second line. |
| 7 | The note anchors to the second line | Can we change the font size? | Change the font size. The note follows the same occurrence. |
| 7 | If the turn-six result differs | Can we trace what happens when we highlight the second of two identical lines? I expected this result — the note anchors to the second line. | Repeat the turn-six test from its starting state. Confirm that the note anchors to the second line. |
| 8 | The note follows the same occurrence | I’d also like to export the annotation. | Export the annotation. Its surrounding excerpt identifies the intended line. |
| 9 | Its surrounding excerpt identifies the intended line | Can we keep a regression case for what happens when we export the annotation? I’d like it exercised alongside the opening example. | On the earlier fixture, repeat the turn-one check. Highlight a repeated phrase in its second occurrence, follow a note and return, then resize. Verify the same occurrence is selected. Then use the newer fixture to export the annotation and confirm that its surrounding excerpt identifies the intended line. |
| 10 | Both the earlier workflow and the turn-eight case pass | Export a note that distinguishes the second repeated line. | Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — the note anchors to the second line, the note follows the same occurrence, and its surrounding excerpt identifies the intended line. |

### 21.4 Accessible reading controls

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | I want to navigate this book comfortably without seeing the whole page. | Navigate a chapter using its heading structure and reading order. Count headings reached by keyboard and confirm the next text belongs to the expected section. |
| 2 | If the opening check passes | Skip from one heading to the next. | Check nested heading levels and the next paragraph reached. |
| 2 | If keyboard navigation gets trapped in a note | Return focus to the passage that opened it. | Enter and leave the note twice using only the keyboard. |
| 3 | Heading jumps reach the intended text | Let me read image descriptions in context. | Compare an illustration with alt text and a decorative one. |
| 4 | Image descriptions follow reading order | Follow a link and return using the keyboard. | Check focus lands at the original link. |
| 5 | Focus returns to the source link | Keep my reading controls when I switch books. | Verify the settings and a sensible initial focus in a second book. |
| 6 | The turn-five check passes | Let me read at high magnification. | Enlarge text until a paragraph spans screens. Every line remains reachable. |
| 7 | Every line remains reachable | Now I’d like to navigate to the next heading by keyboard. | Navigate to the next heading by keyboard. Focus lands on that heading. |
| 7 | If the turn-six result differs | Can we trace what happens when we enlarge text until a paragraph spans screens? I expected this result — every line remains reachable. | Capture the failing case, then repeat it once after the change. Confirm that every line remains reachable. |
| 8 | Focus lands on that heading | Now help me reduce magnification again. | Reduce magnification again. The focused passage remains visible. |
| 9 | The focused passage remains visible | Can we keep the turn-three example working when we reduce magnification again? Give me a repeatable check for both. | On the earlier fixture, repeat the turn-three check. Compare an illustration with alt text and a decorative one. Then use the newer fixture to reduce magnification again and confirm that the focused passage remains visible. |
| 10 | Both the earlier workflow and the turn-eight case pass | Give me a keyboard tour that ends back at my reading position. | Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — every line remains reachable, focus lands on that heading, and the focused passage remains visible. |

### 21.5 Edition changes

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help me bring my notes to a revised copy of the book. | Insert a paragraph before one highlight and delete another highlighted passage. Check the first relocates and the unresolved one is surfaced. |
| 2 | If the opening check passes | Show me the old and new surroundings of a migrated note. | Inspect a phrase moved between paragraphs. |
| 2 | If a migrated note finds two plausible passages | Show both matches before moving the highlight. | Duplicate the same sentence in two chapters and inspect context. |
| 3 | The migrated context is understandable | Ask me about two equally good matches. | Duplicate the annotated phrase and inspect both candidates. |
| 4 | Repeated wording yields more than one candidate | Keep unresolved notes recoverable. | Delete the source sentence and reopen the migration review. |
| 5 | Unresolved notes remain accessible | Undo a mistaken match without losing the note. | Verify original quote, position and replacement anchor. |
| 6 | The turn-five check passes | Can I recover a note whose passage moved chapters? | Move a unique paragraph in a revised edition. Its annotation finds the new location or requests review. |
| 7 | Its annotation finds the new location or requests review | What happens if we duplicate that passage elsewhere? | Duplicate that passage elsewhere. Ambiguous matches are surfaced. |
| 7 | If the turn-six result differs | Can we trace what happens when we move a unique paragraph in a revised edition? I expected this result — its annotation finds the new location or requests review. | Keep the original input and rerun the smallest failing step after the repair. Confirm that its annotation finds the new location or requests review. |
| 8 | Ambiguous matches are surfaced | Can we choose the correct occurrence? | Choose the correct occurrence. Reopening returns to that occurrence. |
| 9 | Reopening returns to that occurrence | Let’s keep a regression for the turn-four change alongside this case. It should catch a change where we choose the correct occurrence and lose the expected result. | On the earlier fixture, repeat the turn-four check. Delete the source sentence and reopen the migration review. Then use the newer fixture to choose the correct occurrence and confirm that reopening returns to that occurrence. |
| 10 | Both the earlier workflow and the turn-eight case pass | Save a reanchoring decision I can verify in the revised chapter. | Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — its annotation finds the new location or requests review, ambiguous matches are surfaced, and reopening returns to that occurrence. |

### 21.6 Fixed-layout spreads

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | I want to read an illustrated book without losing its page composition. | Open a labeled two-page spread. The gutter joins the correct edges. |
| 2 | The gutter joins the correct edges | Show one panel at a time. | Advance through four marked panels. The reading order follows the publication. |
| 2 | If pages reverse unexpectedly | Explain the publication’s reading progression. | Compare left-bound and right-bound copies. |
| 3 | The reading order follows the publication | Zoom without crossing the gutter accidentally. | Pan at a page boundary. The selected page stays stable. |
| 4 | The selected page stays stable | Rotate a device mid-spread. | Compare panel position. The current panel stays selected. |
| 5 | The current panel stays selected | Restore a fixed-layout bookmark. | Reopen and inspect spread, zoom and focus. |
| 6 | The turn-five check passes | Let the cover stand alone. | Open a fixed-layout book with a single cover. It appears alone. |
| 7 | It appears alone | Help me advance to the first two-page illustration. | Advance to the first two-page illustration. Its halves meet in order. |
| 7 | If the turn-six result differs | Can we trace what happens when we open a fixed-layout book with a single cover? I expected this result — it appears alone. | Record the discrepancy and retry the same steps after the fix. Confirm that it appears alone. |
| 8 | Its halves meet in order | Next I want to switch reading direction. | Switch reading direction. The spread follows the declared binding. |
| 9 | The spread follows the declared binding | Can we compare the turn-five example with what happens when we switch reading direction? I want to be able to repeat both on the next build. | On the earlier fixture, repeat the turn-five check. Reopen and inspect spread, zoom and focus. Then use the newer fixture to switch reading direction and confirm that the spread follows the declared binding. |
| 10 | Both the earlier workflow and the turn-eight case pass | Give me a spread proof starting with the single cover. | Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — it appears alone, its halves meet in order, and the spread follows the declared binding. |

### 21.7 Dictionary and lookup

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help me understand unfamiliar words while staying in the book. | Install a tiny offline glossary. A selected term opens its matching entry. |
| 2 | A selected term opens its matching entry | Handle a hyphenated line break. | Select its two fragments. The intended word is queried. |
| 2 | If lookup selects neighboring punctuation | Show the normalized lookup text. | Try a term at a sentence boundary. |
| 3 | The intended word is queried | Choose dictionaries by passage language. | Mark two language spans. Each uses the correct glossary. |
| 4 | Each uses the correct glossary | Save a word with its reading context. | Revisit it later. The source phrase opens. |
| 5 | The source phrase opens | Move the vocabulary list to a fresh profile. | Compare lemmas, notes and source anchors. |
| 6 | The turn-five check passes | Can lookup ignore punctuation? | Select a word beside a comma. The lookup term excludes the comma. |
| 7 | The lookup term excludes the comma | Can we select a hyphenated proper name? | Select a hyphenated proper name. The intended compound remains visible. |
| 7 | If the turn-six result differs | Can we trace what happens when we select a word beside a comma? I expected this result — the lookup term excludes the comma. | Repeat the turn-six test from its starting state. Confirm that the lookup term excludes the comma. |
| 8 | The intended compound remains visible | I’d also like to return from a missing entry. | Return from a missing entry. The original selection remains in place. |
| 9 | The original selection remains in place | Can we keep a regression case for what happens when we return from a missing entry? I’d like it exercised alongside the opening example. | On the earlier fixture, repeat the turn-one check. Install a tiny offline glossary. A selected term opens its matching entry. Then use the newer fixture to return from a missing entry and confirm that the original selection remains in place. |
| 10 | Both the earlier workflow and the turn-eight case pass | Give me a lookup example that returns to the selected compound. | Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — the lookup term excludes the comma, the intended compound remains visible, and the original selection remains in place. |

### 21.8 Read-aloud synchronization

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Let me listen to a chapter and follow the words on screen. | Play a chapter with timed narration. Its highlighted sentence follows the recording. |
| 2 | Its highlighted sentence follows the recording | Jump from text to narration. | Select a later sentence. Audio begins at its mapped interval. |
| 2 | If highlights start early | Show the active sentence’s audio range. | Step across two sentence boundaries. |
| 3 | Audio begins at its mapped interval | Change narration speed. | Compare source timestamps. Text stays aligned. |
| 4 | Text stays aligned | Skip a footnote while listening. | Resume the body. Narration returns to the next sentence. |
| 5 | Narration returns to the next sentence | Reopen a listening session. | Compare voice, speed and active phrase. |
| 6 | The turn-five check passes | Let me slow the narrator mid-sentence. | Change speed during a marked sentence. Highlighting stays with the spoken words. |
| 7 | Highlighting stays with the spoken words | Now I’d like to pause on a paragraph boundary. | Pause on a paragraph boundary. Resume begins at the saved spoken position. |
| 7 | If the turn-six result differs | Can we trace what happens when we change speed during a marked sentence? I expected this result — highlighting stays with the spoken words. | Capture the failing case, then repeat it once after the change. Confirm that highlighting stays with the spoken words. |
| 8 | Resume begins at the saved spoken position | Now help me skip back one sentence. | Skip back one sentence. Voice and highlight restart together. |
| 9 | Voice and highlight restart together | Can we keep the turn-three example working when we skip back one sentence? Give me a repeatable check for both. | On the earlier fixture, repeat the turn-three check. Compare source timestamps. Text stays aligned. Then use the newer fixture to skip back one sentence and confirm that voice and highlight restart together. |
| 10 | Both the earlier workflow and the turn-eight case pass | Save a spoken excerpt that starts and stops at sentence boundaries. | Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — highlighting stays with the spoken words, resume begins at the saved spoken position, and voice and highlight restart together. |

### 21.9 Side-by-side reading

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help me read a translation beside its original. | Pair two short chapters. Linked paragraph selections open their counterparts. |
| 2 | Linked paragraph selections open their counterparts | Allow one paragraph to match two. | Link split translations. Both ranges are highlighted. |
| 2 | If repeated paragraphs match incorrectly | Show surrounding passages for each candidate. | Verify a duplicate sentence in two chapters. |
| 3 | Both ranges are highlighted | Scroll either pane independently. | Relock at a known pair. Both panes return to aligned text. |
| 4 | Both panes return to aligned text | Mark a missing translation. | Inspect the gap. Later pairs keep their matches. |
| 5 | Later pairs keep their matches | Export a bilingual reading list. | Follow samples from both sides in a new profile. |
| 6 | The turn-five check passes | Can two translations scroll independently? | Pin a passage on the left. Scrolling right leaves it in place. |
| 7 | Scrolling right leaves it in place | What happens if we link matching chapter starts? | Link matching chapter starts. Both panes reach the same chapter. |
| 7 | If the turn-six result differs | Can we trace what happens when we pin a passage on the left? I expected this result — scrolling right leaves it in place. | Keep the original input and rerun the smallest failing step after the repair. Confirm that scrolling right leaves it in place. |
| 8 | Both panes reach the same chapter | Can we unlink before changing font size? | Unlink before changing font size. The pinned pane keeps its passage. |
| 9 | The pinned pane keeps its passage | Let’s keep a regression for the turn-four change alongside this case. It should catch a change where we unlink before changing font size and lose the expected result. | On the earlier fixture, repeat the turn-four check. Inspect the gap. Later pairs keep their matches. Then use the newer fixture to unlink before changing font size and confirm that the pinned pane keeps its passage. |
| 10 | Both the earlier workflow and the turn-eight case pass | Let me hand off two matched passages with the left side pinned. | Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — scrolling right leaves it in place, both panes reach the same chapter, and the pinned pane keeps its passage. |

### 21.10 Library synchronization

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | I read on two offline devices and want a sensible place to resume. | Move progress between two local profiles. The confirmed position transfers. |
| 2 | The confirmed position transfers | Merge independent bookmarks. | Add one on each copy. Both survive. |
| 2 | If page number changes with font size | Sync the passage anchor instead. | Reflow on the receiving device and locate its surrounding sentence. |
| 3 | Both survive | Keep deliberate rereading distinct from furthest progress. | Move back a chapter. Both positions remain identifiable. |
| 4 | Both positions remain identifiable | Resolve simultaneous note edits. | Compare source revisions. Both texts remain recoverable. |
| 5 | Both texts remain recoverable | Repeat sync after reconnecting. | Check counts, positions and absence of duplicate notes. |
| 6 | The turn-five check passes | Can two devices keep competing bookmarks? | Edit two distinct bookmarks offline. Both survive synchronization. |
| 7 | Both survive synchronization | Help me change one bookmark on both devices. | Change one bookmark on both devices. Competing changes are visible. |
| 7 | If the turn-six result differs | Can we trace what happens when we edit two distinct bookmarks offline? I expected this result — both survive synchronization. | Record the discrepancy and retry the same steps after the fix. Confirm that both survive synchronization. |
| 8 | Competing changes are visible | Next I want to repeat synchronization after resolution. | Repeat synchronization after resolution. The chosen position remains stable. |
| 9 | The chosen position remains stable | Can we compare the turn-five example with what happens when we repeat synchronization after resolution? I want to be able to repeat both on the next build. | On the earlier fixture, repeat the turn-five check. Check counts, positions and absence of duplicate notes. Then use the newer fixture to repeat synchronization after resolution and confirm that the chosen position remains stable. |
| 10 | Both the earlier workflow and the turn-eight case pass | Show the two-device bookmark decisions after a second synchronization. | Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — both survive synchronization, competing changes are visible, and the chosen position remains stable. |

## 22. Desktop publishing suite

A magazine designer lays out long, illustrated issues across linked pages and prepares print-ready files.

**Engineering depth.** Text flow, typography, anchored objects, bleeds, and print color interact across an entire publication.

**Milestones** — [Linked spreads](#221-linked-spreads) · [Styles and typography](#222-styles-and-typography) · [Master pages and figures](#223-master-pages-and-figures) · [Long-issue navigation](#224-long-issue-navigation) · [Press proof](#225-press-proof) · [Baseline grids](#226-baseline-grids) · [Tables spanning pages](#227-tables-spanning-pages) · [Color separations](#228-color-separations) · [Variable-data printing](#229-variable-data-printing) · [Production packages](#2210-production-packages)

### 22.1 Linked spreads

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Lay this article across two spreads and show me where the text runs out of room. | Add a paragraph in the first frame. Read across the frame chain, count all paragraphs once, and inspect the overset indicator. |
| 2 | If the opening check passes | Keep paragraphs connected as the first frame fills. | Move a frame boundary and count each paragraph once. |
| 2 | If text repeats between frames | Show where the next frame starts reading from the story. | Count the boundary words and paragraphs across a forced spill. |
| 3 | Each paragraph appears once | Show where overflow begins. | Shrink the final frame and identify the first hidden word. |
| 4 | The start of overflow is visible | Let me insert a frame between two others. | Verify reading order before and after insertion. |
| 5 | Inserting a frame preserves reading order | Undo the frame edit without rewriting the article. | Compare source text and frame sequence. |
| 6 | The turn-five check passes | Can a spread start on a left-hand page? | Insert a single opening page. Facing page order stays visible. |
| 7 | Facing page order stays visible | Help me insert a blank before the feature. | Insert a blank before the feature. The feature changes side. |
| 7 | If the turn-six result differs | Can we trace what happens when we insert a single opening page? I expected this result — facing page order stays visible. | Record the discrepancy and retry the same steps after the fix. Confirm that facing page order stays visible. |
| 8 | The feature changes side | Next I want to remove the blank. | Remove the blank. The original spread pairing returns. |
| 9 | The original spread pairing returns | Can we compare the turn-five example with what happens when we remove the blank? I want to be able to repeat both on the next build. | On the earlier fixture, repeat the turn-five check. Compare source text and frame sequence. Then use the newer fixture to remove the blank and confirm that the original spread pairing returns. |
| 10 | Both the earlier workflow and the turn-eight case pass | Make me a foldout proof showing which page falls on each side. | Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — facing page order stays visible, the feature changes side, and the original spread pairing returns. |

### 22.2 Styles and typography

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | I want the magazine to look consistent without styling every paragraph by hand. | Apply a heading and body style across two spreads. Edit one shared style and check both spreads plus one intentional local override. |
| 2 | If the opening check passes | Change the body style once. | Inspect every inheriting paragraph and one local override. |
| 2 | If one style edit changes my exception | Show the inherited and locally overridden properties separately. | Change the base size and inspect an overridden size and an inherited color. |
| 3 | Inherited and overridden styles are distinguishable | Make a pull quote distinct from the article style. | Edit the quote and check adjacent body text. |
| 4 | The quote has its own formatting | Help me find an accidental override. | Change one size locally and locate the difference. |
| 5 | Local overrides are identifiable | Reopen the issue with a missing font. | Inspect the substitution notice and which paragraphs reflow. |
| 6 | The turn-five check passes | Let me find local style exceptions. | Italicize one phrase over a paragraph style. It appears as an override. |
| 7 | It appears as an override | Can we change the paragraph’s base size? | Change the paragraph’s base size. The local italics survive. |
| 7 | If the turn-six result differs | Can we trace what happens when we italicize one phrase over a paragraph style? I expected this result — it appears as an override. | Repeat the turn-six test from its starting state. Confirm that it appears as an override. |
| 8 | The local italics survive | I’d also like to clear that phrase’s override. | Clear that phrase’s override. Only inherited styling remains. |
| 9 | Only inherited styling remains | Can we keep a regression case for what happens when we clear that phrase’s override? I’d like it exercised alongside the opening example. | On the earlier fixture, repeat the turn-one check. Apply a heading and body style across two spreads. Edit one shared style and check both spreads plus one intentional local override. Then use the newer fixture to clear that phrase’s override and confirm that only inherited styling remains. |
| 10 | Both the earlier workflow and the turn-eight case pass | Give the editor a list of the intentional local style exceptions. | Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — it appears as an override, the local italics survive, and only inherited styling remains. |

### 22.3 Master pages and figures

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | I need an illustration to stay with its paragraph as the article changes. | Insert a page ahead of an anchored figure. Verify its caption, page number, master-page elements, and wrap. |
| 2 | If the opening check passes | Keep the caption with its figure when text moves. | Add two paragraphs before the anchor. |
| 2 | If the picture and caption split apart | Keep their attachment visible when the anchor moves. | Push the figure across a spread and check both items’ pages. |
| 3 | Figure and caption stay together | Override one master item on one page. | Change the master and compare inherited and overridden pages. |
| 4 | A page override behaves predictably | Show when a figure pushes text off the spread. | Enlarge the figure and inspect the overflow location. |
| 5 | Overset pictures and text are identifiable | Undo a spread insertion. | Verify anchors, page numbering and master assignment. |
| 6 | The turn-five check passes | Can a figure override its master on one page? | Move a master figure locally. Other pages keep its original position. |
| 7 | Other pages keep its original position | Now I’d like to edit the master caption. | Edit the master caption. Inheriting captions update. |
| 7 | If the turn-six result differs | Can we trace what happens when we move a master figure locally? I expected this result — other pages keep its original position. | Capture the failing case, then repeat it once after the change. Confirm that other pages keep its original position. |
| 8 | Inheriting captions update | Now help me reset the local placement. | Reset the local placement. The figure returns to its master position. |
| 9 | The figure returns to its master position | Can we keep the turn-three example working when we reset the local placement? Give me a repeatable check for both. | On the earlier fixture, repeat the turn-three check. Change the master and compare inherited and overridden pages. Then use the newer fixture to reset the local placement and confirm that the figure returns to its master position. |
| 10 | Both the earlier workflow and the turn-eight case pass | Show a production assistant which figure properties still inherit. | Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — other pages keep its original position, inheriting captions update, and the figure returns to its master position. |

### 22.4 Long-issue navigation

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | I need to move sections around in a growing issue. | Create two named sections and move one ahead of the other. Check section labels, physical page order and destination of a moved heading. |
| 2 | If the opening check passes | Start the front matter with its own numbering. | Inspect labels versus physical page order. |
| 2 | If the contents list jumps to the old section | Trace its entry to the moved heading. | Reorder two sections and follow both links in the regenerated list. |
| 3 | Section labels and physical pages are clear | Keep a cross-reference correct after reordering. | Check its visible page number and destination. |
| 4 | Cross-references follow reordered headings | Build a contents page from section headings. | Insert a section and verify the regenerated order. |
| 5 | The contents page reflects the issue order | Omit one spread from a review proof. | Compare review page count with the intact source issue. |
| 6 | The turn-five check passes | Let me follow a story across nonadjacent pages. | Link pages two and five. Overflow appears on page five. |
| 7 | Overflow appears on page five | What happens if we insert a page between them? | Insert a page between them. Story order stays intact. |
| 7 | If the turn-six result differs | Can we trace what happens when we link pages two and five? I expected this result — overflow appears on page five. | Keep the original input and rerun the smallest failing step after the repair. Confirm that overflow appears on page five. |
| 8 | Story order stays intact | Can we unlink the final frame? | Unlink the final frame. Remaining overset text is identified. |
| 9 | Remaining overset text is identified | Let’s keep a regression for the turn-four change alongside this case. It should catch a change where we unlink the final frame and lose the expected result. | On the earlier fixture, repeat the turn-four check. Insert a section and verify the regenerated order. Then use the newer fixture to unlink the final frame and confirm that remaining overset text is identified. |
| 10 | Both the earlier workflow and the turn-eight case pass | Give me a story map from its opening to the final linked frame. | Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — overflow appears on page five, story order stays intact, and remaining overset text is identified. |

### 22.5 Press proof

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Give me a proof I can check before this goes to print. | Reopen the export in another reader. Inspect trim and bleed boxes, embedded fonts, image resolution at placed size, and missing assets. |
| 2 | If the opening check passes | Show me the image at its effective print resolution. | Place one image twice at different scales and compare warnings. |
| 2 | If exported text shifts on another machine | Identify which font the exported page actually uses. | Inspect embedded font information and compare a known line break. |
| 3 | Placed image resolution is clear | Let me see bleed beyond the trim edge. | Inspect a full-bleed patch at all four corners. |
| 4 | Bleed extends to the intended edges | Find fonts that would be substituted in the proof. | Use a missing font fixture and inspect the preflight. |
| 5 | Preflight lists the missing or substituted fonts | Export the corrected issue and repeat preflight. | Check page boxes, expected fonts and image coverage externally. |
| 6 | The turn-five check passes | Can we proof an image at final scale? | Double an image’s placed width. Effective resolution halves. |
| 7 | Effective resolution halves | Help me replace it with a double-resolution source. | Replace it with a double-resolution source. Physical placement stays fixed. |
| 7 | If the turn-six result differs | Can we trace what happens when we double an image’s placed width? I expected this result — effective resolution halves. | Record the discrepancy and retry the same steps after the fix. Confirm that effective resolution halves. |
| 8 | Physical placement stays fixed | Next I want to export the proof. | Export the proof. The printed image box matches its stated dimensions. |
| 9 | The printed image box matches its stated dimensions | Can we compare the turn-five example with what happens when we export the proof? I want to be able to repeat both on the next build. | On the earlier fixture, repeat the turn-five check. Check page boxes, expected fonts and image coverage externally. Then use the newer fixture to export the proof and confirm that the printed image box matches its stated dimensions. |
| 10 | Both the earlier workflow and the turn-eight case pass | Prepare a press proof with the placed size and effective image resolution. | Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — effective resolution halves, physical placement stays fixed, and the printed image box matches its stated dimensions. |

### 22.6 Baseline grids

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Give a magazine spread a consistent rhythm across columns. | Align two columns with different styles. Corresponding body baselines share a grid. |
| 2 | Corresponding body baselines share a grid | Let a heading escape the grid. | Override its style. Following body text realigns. |
| 2 | If text drifts below the grid | Show line origins and baseline offsets. | Compare the first and last lines across columns. |
| 3 | Following body text realigns | Compare two grid spacings. | Change the step. Overset text is reported. |
| 4 | Overset text is reported | Align captions across facing pages. | Inspect page origins. Their baselines share the chosen reference. |
| 5 | Their baselines share the chosen reference | Print a grid proof. | Measure several baselines independently. |
| 6 | The turn-five check passes | Can a sidebar use a different baseline? | Apply a local grid inside one frame. Its lines snap locally. |
| 7 | Its lines snap locally | Can we move the frame down one grid step? | Move the frame down one grid step. Body text outside stays fixed. |
| 7 | If the turn-six result differs | Can we trace what happens when we apply a local grid inside one frame? I expected this result — its lines snap locally. | Repeat the turn-six test from its starting state. Confirm that its lines snap locally. |
| 8 | Body text outside stays fixed | I’d also like to return to the document grid. | Return to the document grid. Sidebar baselines match adjacent body lines. |
| 9 | Sidebar baselines match adjacent body lines | Can we keep a regression case for what happens when we return to the document grid? I’d like it exercised alongside the opening example. | On the earlier fixture, repeat the turn-one check. Align two columns with different styles. Corresponding body baselines share a grid. Then use the newer fixture to return to the document grid and confirm that sidebar baselines match adjacent body lines. |
| 10 | Both the earlier workflow and the turn-eight case pass | Show the sidebar and body baselines on the same spread. | Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — its lines snap locally, body text outside stays fixed, and sidebar baselines match adjacent body lines. |

### 22.7 Tables spanning pages

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help me lay out a price list that runs for several pages. | Flow a numbered table across pages. Each row occurs once in order. |
| 2 | Each row occurs once in order | Repeat column headers. | Inspect later pages. The heading repeats without becoming data. |
| 2 | If a row repeats at the break | Show the consumed row range per frame. | Compare the last row before the break with the next page. |
| 3 | The heading repeats without becoming data | Keep one row unbroken. | Enlarge a cell. Its row moves or flags overflow explicitly. |
| 4 | Its row moves or flags overflow explicitly | Align decimal values. | Compare values of different widths. Decimal marks line up. |
| 5 | Decimal marks line up | Export the table proof. | Check the first, final and page-boundary rows. |
| 6 | The turn-five check passes | Can a table carry its header past two breaks? | Flow one table across three pages. Every continuation repeats the header. |
| 7 | Every continuation repeats the header | Now I’d like to enlarge a row near a break. | Enlarge a row near a break. Row ordering remains continuous. |
| 7 | If the turn-six result differs | Can we trace what happens when we flow one table across three pages? I expected this result — every continuation repeats the header. | Capture the failing case, then repeat it once after the change. Confirm that every continuation repeats the header. |
| 8 | Row ordering remains continuous | Now help me shorten the table to one page. | Shorten the table to one page. No continuation header remains. |
| 9 | No continuation header remains | Can we keep the turn-three example working when we shorten the table to one page? Give me a repeatable check for both. | On the earlier fixture, repeat the turn-three check. Enlarge a cell. Its row moves or flags overflow explicitly. Then use the newer fixture to shorten the table to one page and confirm that no continuation header remains. |
| 10 | Both the earlier workflow and the turn-eight case pass | Give me a three-page proof with the repeated headers marked. | Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — every continuation repeats the header, row ordering remains continuous, and no continuation header remains. |

### 22.8 Color separations

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help me review exactly which inks this issue will use. | Create a spot-color patch beside a process patch. They appear on the intended plates. |
| 2 | They appear on the intended plates | Overprint a black label. | Compare knockout and overprint. The underlying plate coverage differs. |
| 2 | If the spot color becomes process | Trace its swatch through output. | Inspect the separation list in an independent reader. |
| 3 | The underlying plate coverage differs | Rename a shared spot swatch. | Check page elements. All use the same updated plate. |
| 4 | All use the same updated plate | Flag excessive ink coverage. | Test a known solid build. The flagged region matches the threshold. |
| 5 | The flagged region matches the threshold | Deliver separated proofs. | Compare plate names and registration marks across pages. |
| 6 | The turn-five check passes | Let me see an accidental spot plate. | Create a near-identical named spot ink. Separations list two spot plates. |
| 7 | Separations list two spot plates | What happens if we merge the intended aliases? | Merge the intended aliases. Both objects use one plate. |
| 7 | If the turn-six result differs | Can we trace what happens when we create a near-identical named spot ink? I expected this result — separations list two spot plates. | Keep the original input and rerun the smallest failing step after the repair. Confirm that separations list two spot plates. |
| 8 | Both objects use one plate | Can we toggle just the black plate? | Toggle just the black plate. Spot-only patches remain unaffected. |
| 9 | Spot-only patches remain unaffected | Let’s keep a regression for the turn-four change alongside this case. It should catch a change where we toggle just the black plate and lose the expected result. | On the earlier fixture, repeat the turn-four check. Test a known solid build. The flagged region matches the threshold. Then use the newer fixture to toggle just the black plate and confirm that spot-only patches remain unaffected. |
| 10 | Both the earlier workflow and the turn-eight case pass | Make a plate-by-plate proof after the spot inks are merged. | Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — separations list two spot plates, both objects use one plate, and spot-only patches remain unaffected. |

### 22.9 Variable-data printing

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Build personalized invitations from one carefully laid out design. | Merge three distinct recipient records. Three correctly named proofs result. |
| 2 | Three correctly named proofs result | Handle an unusually long name. | Preview the record. Overflow or fitting is explicit. |
| 2 | If names cross records | Show which row feeds each frame. | Compare repeated surnames with different addresses. |
| 3 | Overflow or fitting is explicit | Skip an optional address line. | Use a missing field. No stray blank paragraph remains. |
| 4 | No stray blank paragraph remains | Include a record-specific image. | Inspect two same-named assets. Each recipient gets the correct picture. |
| 5 | Each recipient gets the correct picture | Reprint one record independently. | Compare it with its page in the full run. |
| 6 | The turn-five check passes | Can empty fields collapse cleanly? | Merge a record lacking a second address line. The address has no blank gap. |
| 7 | The address has no blank gap | Help me merge a very long surname. | Merge a very long surname. Overflow is reported against that record. |
| 7 | If the turn-six result differs | Can we trace what happens when we merge a record lacking a second address line? I expected this result — the address has no blank gap. | Record the discrepancy and retry the same steps after the fix. Confirm that the address has no blank gap. |
| 8 | Overflow is reported against that record | Next I want to reorder the input records. | Reorder the input records. Each proof keeps its own recipient data. |
| 9 | Each proof keeps its own recipient data | Can we compare the turn-five example with what happens when we reorder the input records? I want to be able to repeat both on the next build. | On the earlier fixture, repeat the turn-five check. Compare it with its page in the full run. Then use the newer fixture to reorder the input records and confirm that each proof keeps its own recipient data. |
| 10 | Both the earlier workflow and the turn-eight case pass | Give me proof sheets for the empty address and the long surname. | Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — the address has no blank gap, overflow is reported against that record, and each proof keeps its own recipient data. |

### 22.10 Production packages

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help me hand a complete issue to another layout artist. | Package a spread and open it in a clean profile. Required assets resolve. |
| 2 | Required assets resolve | Identify restricted or missing fonts. | Inspect the inventory. Unresolved resources are reported. |
| 2 | If a placed image disappears | Show which relative path the package expects. | Move the bundle to a different parent folder. |
| 3 | Unresolved resources are reported | Include only used images. | Add an unused asset. It is distinguishable from required files. |
| 4 | It is distinguishable from required files | Pin the correct image revision. | Replace a same-named file. A mismatch is visible. |
| 5 | A mismatch is visible | Produce the handoff proof. | Compare rendered spreads, links and manifest checksums. |
| 6 | The turn-five check passes | Can production relink a renamed image? | Package two images sharing a basename. Both remain distinct. |
| 7 | Both remain distinct | Can we relocate the package? | Relocate the package. Both images resolve within it. |
| 7 | If the turn-six result differs | Can we trace what happens when we package two images sharing a basename? I expected this result — both remain distinct. | Repeat the turn-six test from its starting state. Confirm that both remain distinct. |
| 8 | Both images resolve within it | I’d also like to remove one image in a test copy. | Remove one image in a test copy. Preflight identifies only the missing link. |
| 9 | Preflight identifies only the missing link | Can we keep a regression case for what happens when we remove one image in a test copy? I’d like it exercised alongside the opening example. | On the earlier fixture, repeat the turn-one check. Package a spread and open it in a clean profile. Required assets resolve. Then use the newer fixture to remove one image in a test copy and confirm that preflight identifies only the missing link. |
| 10 | Both the earlier workflow and the turn-eight case pass | Prepare the issue package so another designer can locate both same-named images. | Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — both remain distinct, both images resolve within it, and preflight identifies only the missing link. |

## 23. Variable typeface editor

A type designer draws compatible masters, builds variable fonts, and inspects real text.

**Engineering depth.** Contour correspondence, interpolation, shaping rules, kerning, and export formats constrain each other.

**Milestones** — [Draw a small alphabet](#231-draw-a-small-alphabet) · [Spacing and kerning](#232-spacing-and-kerning) · [Interpolate masters](#233-interpolate-masters) · [Diacritics and components](#234-diacritics-and-components) · [Shape and deliver](#235-shape-and-deliver) · [Glyph construction tools](#236-glyph-construction-tools) · [OpenType feature authoring](#237-opentype-feature-authoring) · [Small-size rendering](#238-small-size-rendering) · [Multiscript marks](#239-multiscript-marks) · [Font family QA](#2310-font-family-qa)

### 23.1 Draw a small alphabet

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Let me draw a few glyphs and see them together in a word. | Enter a word with repeated glyphs, modify one outline and its advance width, and inspect every occurrence and spacing. |
| 2 | If the opening check passes | Let me set a baseline and advance independently. | Move an outline and check that spacing behaves as chosen. |
| 2 | If changing spacing changes the outline | Keep the advance edit separate from the contour edit. | Compare node coordinates and the next letter’s origin. |
| 3 | Neighbor spacing changes predictably | Give me smooth handles at this curved join. | Inspect continuity at a large zoom. |
| 4 | The curve is smooth at large zoom | Edit a repeated letter in context. | Compare all appearances and neighboring spacing. |
| 5 | A shared outline updates all occurrences | Save and reopen an unfinished glyph. | Check contour order, nodes and advance width. |
| 6 | The turn-five check passes | Can a counter survive path edits? | Draw an O with an inner contour. The counter is open in the filled preview. |
| 7 | The counter is open in the filled preview | Can we reverse only the inner contour? | Reverse only the inner contour. Winding changes are visible in the fill. |
| 7 | If the turn-six result differs | Can we trace what happens when we draw an O with an inner contour? I expected this result — the counter is open in the filled preview. | Repeat the turn-six test from its starting state. Confirm that the counter is open in the filled preview. |
| 8 | Winding changes are visible in the fill | I’d also like to undo the reversal. | Undo the reversal. The open counter returns. |
| 9 | The open counter returns | Can we keep a regression case for what happens when we undo the reversal? I’d like it exercised alongside the opening example. | On the earlier fixture, repeat the turn-one check. Enter a word with repeated glyphs, modify one outline and its advance width, and inspect every occurrence and spacing. Then use the newer fixture to undo the reversal and confirm that the open counter returns. |
| 10 | Both the earlier workflow and the turn-eight case pass | Give me a specimen that exposes the counter winding under fill. | Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — the counter is open in the filled preview, winding changes are visible in the fill, and the open counter returns. |

### 23.2 Spacing and kerning

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | This word looks uneven even though the letters are individually fine. | Set up a proof containing AV, VA and straight-sided letters. Compare the gaps in AV and VA at the same font size before and after a pair adjustment. |
| 2 | If the opening check passes | Change a sidebearing without disturbing outlines. | Inspect glyph bounds and advance in the proof. |
| 2 | If fixing AV also shifts VA | Show which pair or class adjustment is winning. | Compare both pairs against their unkerned distances. |
| 3 | Sidebearing edits leave outlines unchanged | Adjust the AV pair independently of VA. | Compare measured pair distances. |
| 4 | Direction-specific pairs behave separately | Group similar letters for spacing. | Add a class member and inspect a deliberate exception. |
| 5 | Class exceptions stay in effect | Print a spacing proof at reading size. | Compare problematic pairs against the editor’s rendering. |
| 6 | The turn-five check passes | Let me compare a pair in context. | Kern AV between two neutral letters. Only the target pair spacing changes. |
| 7 | Only the target pair spacing changes | Now I’d like to switch to a word containing VA. | Switch to a word containing VA. The reverse pair stays independent. |
| 7 | If the turn-six result differs | Can we trace what happens when we kern AV between two neutral letters? I expected this result — only the target pair spacing changes. | Capture the failing case, then repeat it once after the change. Confirm that only the target pair spacing changes. |
| 8 | The reverse pair stays independent | Now help me remove the AV exception. | Remove the AV exception. Class spacing resumes. |
| 9 | Class spacing resumes | Can we keep the turn-three example working when we remove the AV exception? Give me a repeatable check for both. | On the earlier fixture, repeat the turn-three check. Compare measured pair distances. Then use the newer fixture to remove the AV exception and confirm that class spacing resumes. |
| 10 | Both the earlier workflow and the turn-eight case pass | Show me the kerned pair in at least two neutral contexts. | Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — only the target pair spacing changes, the reverse pair stays independent, and class spacing resumes. |

### 23.3 Interpolate masters

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | I want a weight slider that doesn’t make the letter twist inside out. | Interpolate at both endpoints and the midpoint. Reverse one contour in a copy and check for an actionable compatibility warning. |
| 2 | If the opening check passes | Show me which contours correspond between masters. | Select a counter and find its matching outline. |
| 2 | If the midpoint outline crosses itself | Help me match the starting points and directions of the two contours. | Inspect the midpoint and endpoints after repairing one counter. |
| 3 | Master correspondence is visible | Help me repair a mismatched start point. | Rotate point order and inspect the midpoint shape. |
| 4 | The repaired midpoint looks sensible | Check interpolation at more than the default weight. | Compare quarter and three-quarter positions for crossings. |
| 5 | Interior axis positions interpolate cleanly | Keep the axis endpoints exactly the drawn masters. | Compare exported endpoint outlines with both sources. |
| 6 | The turn-five check passes | Can I inspect a master incompatibility? | Add one point on only one master. The contour mismatch is identified. |
| 7 | The contour mismatch is identified | What happens if we add a corresponding point on the other? | Add a corresponding point on the other. Interpolation becomes available. |
| 7 | If the turn-six result differs | Can we trace what happens when we add one point on only one master? I expected this result — the contour mismatch is identified. | Keep the original input and rerun the smallest failing step after the repair. Confirm that the contour mismatch is identified. |
| 8 | Interpolation becomes available | Can we sample the midpoint? | Sample the midpoint. Corresponding landmarks fall between both masters. |
| 9 | Corresponding landmarks fall between both masters | Let’s keep a regression for the turn-four change alongside this case. It should catch a change where we sample the midpoint and lose the expected result. | On the earlier fixture, repeat the turn-four check. Compare quarter and three-quarter positions for crossings. Then use the newer fixture to sample the midpoint and confirm that corresponding landmarks fall between both masters. |
| 10 | Both the earlier workflow and the turn-eight case pass | Give me a midpoint specimen with corresponding landmarks visible. | Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — the contour mismatch is identified, interpolation becomes available, and corresponding landmarks fall between both masters. |

### 23.4 Diacritics and components

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | I need accented letters that stay consistent as the alphabet changes. | Build an accented glyph from a base and mark. Move the base and compare mark position with its intended anchor at both weights. |
| 2 | If the opening check passes | Move the anchor once on the base. | Inspect several dependent composites. |
| 2 | If an accent stays behind the base | Follow the mark attachment in each master. | Move a base anchor and inspect the composite at both axis endpoints. |
| 3 | Attached marks follow their anchors | Handle a stacked pair of accents. | Check separation and anchor attachment at both master weights. |
| 4 | Stacked accents remain distinct | Keep a special-case accent adjustable. | Edit one composite and inspect other glyphs. |
| 5 | An exceptional composite can be edited independently | Reopen a font with nested components. | Compare composed bounds and detect a deliberately circular reference. |
| 6 | The turn-five check passes | Let me stack two accents. | Attach an acute above a base and a dot below. Both anchors are used. |
| 7 | Both anchors are used | Help me move only the top anchor. | Move only the top anchor. The acute moves alone. |
| 7 | If the turn-six result differs | Can we trace what happens when we attach an acute above a base and a dot below? I expected this result — both anchors are used. | Record the discrepancy and retry the same steps after the fix. Confirm that both anchors are used. |
| 8 | The acute moves alone | Next I want to substitute another base glyph. | Substitute another base glyph. Each accent resolves against that base. |
| 9 | Each accent resolves against that base | Can we compare the turn-five example with what happens when we substitute another base glyph? I want to be able to repeat both on the next build. | On the earlier fixture, repeat the turn-five check. Compare composed bounds and detect a deliberately circular reference. Then use the newer fixture to substitute another base glyph and confirm that each accent resolves against that base. |
| 10 | Both the earlier workflow and the turn-eight case pass | Show the top and bottom mark anchors on both bases. | Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — both anchors are used, the acute moves alone, and each accent resolves against that base. |

### 23.5 Shape and deliver

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | I need the exported font to behave like the proof window. | Install the export in a separate renderer. Compare a kerning pair, a ligature, and three axis positions using the same text and size. |
| 2 | If the opening check passes | Let me turn the ligature on and off in the proof. | Compare glyph sequence and total advances. |
| 2 | If the installed font ignores the ligature | Show whether its shaping rule reached the exported font. | Shape the same word with the feature explicitly enabled and disabled. |
| 3 | The ligature switch works | Export only the axes that are ready. | Inspect the resulting font’s axis names, ranges and defaults. |
| 4 | The exported axes have the intended bounds | Make a compact proof for another designer. | Include ligature, kerning exception and accented glyph at three weights. |
| 5 | The proof includes the difficult cases | Reopen the installed font in a separate shaping engine. | Compare glyph IDs or names, clusters and advances with the proof. |
| 6 | The turn-five check passes | Can I test a ligature next to punctuation? | Shape fi followed by a comma. The ligature consumes two letters only. |
| 7 | The ligature consumes two letters only | Can we disable the ligature feature? | Disable the ligature feature. Two letter glyphs return. |
| 7 | If the turn-six result differs | Can we trace what happens when we shape fi followed by a comma? I expected this result — the ligature consumes two letters only. | Repeat the turn-six test from its starting state. Confirm that the ligature consumes two letters only. |
| 8 | Two letter glyphs return | I’d also like to copy the original text from the specimen. | Copy the original text from the specimen. Its character sequence stays intact. |
| 9 | Its character sequence stays intact | Can we keep a regression case for what happens when we copy the original text from the specimen? I’d like it exercised alongside the opening example. | On the earlier fixture, repeat the turn-one check. Install the export in a separate renderer. Compare a kerning pair, a ligature, and three axis positions using the same text and size. Then use the newer fixture to copy the original text from the specimen and confirm that its character sequence stays intact. |
| 10 | Both the earlier workflow and the turn-eight case pass | Give me a text sample I can shape with ligatures on and off. | Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — the ligature consumes two letters only, two letter glyphs return, and its character sequence stays intact. |

### 23.6 Glyph construction tools

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help a designer build families of related outlines efficiently. | Derive two glyphs from a common stem. A shared edit updates both. |
| 2 | A shared edit updates both | Round a corner by a measured amount. | Inspect neighboring edges. The radius remains tangent. |
| 2 | If a shared edit flattens local details | Show shared and local geometry separately. | Compare the common stem and unique terminals. |
| 3 | The radius remains tangent | Overlap two shapes deliberately. | Union them. The silhouette stays intact. |
| 4 | The silhouette stays intact | Keep contour winding consistent. | Inspect nested counters. Holes remain open. |
| 5 | Holes remain open | Reopen editable construction history. | Change one source shape and compare all dependents. |
| 6 | The turn-five check passes | Let me snap handles without moving nodes. | Constrain one tangent horizontally. The node coordinates stay fixed. |
| 7 | The node coordinates stay fixed | Now I’d like to shorten just that handle. | Shorten just that handle. The opposite node stays fixed. |
| 7 | If the turn-six result differs | Can we trace what happens when we constrain one tangent horizontally? I expected this result — the node coordinates stay fixed. | Capture the failing case, then repeat it once after the change. Confirm that the node coordinates stay fixed. |
| 8 | The opposite node stays fixed | Now help me undo the constraint and resize. | Undo the constraint and resize. The original curve returns. |
| 9 | The original curve returns | Can we keep the turn-three example working when we undo the constraint and resize? Give me a repeatable check for both. | On the earlier fixture, repeat the turn-three check. Union them. The silhouette stays intact. Then use the newer fixture to undo the constraint and resize and confirm that the original curve returns. |
| 10 | Both the earlier workflow and the turn-eight case pass | Make a curve comparison that leaves the original node positions visible. | Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — the node coordinates stay fixed, the opposite node stays fixed, and the original curve returns. |

### 23.7 OpenType feature authoring

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | I want the typeface to choose contextually appropriate letterforms. | Define a contextual alternate. Only its intended context substitutes. |
| 2 | Only its intended context substitutes | Add a discretionary ligature. | Toggle the feature. Default spelling is recoverable. |
| 2 | If ordinary words acquire the alternate | Show the exact matching glyph sequence. | Compare positive and negative text fixtures. |
| 3 | Default spelling is recoverable | Control rule ordering. | Use overlapping rules. The documented priority is visible. |
| 4 | The documented priority is visible | Test a mixed-script word. | Compare each script run. Unrelated glyphs remain unchanged. |
| 5 | Unrelated glyphs remain unchanged | Export and shape externally. | Compare glyph sequences and cluster boundaries. |
| 6 | The turn-five check passes | Can features interact in a known order? | Apply a substitution before a ligature rule. The expected glyph sequence appears. |
| 7 | The expected glyph sequence appears | What happens if we reverse the test rules? | Reverse the test rules. The trace reveals the changed matching step. |
| 7 | If the turn-six result differs | Can we trace what happens when we apply a substitution before a ligature rule? I expected this result — the expected glyph sequence appears. | Keep the original input and rerun the smallest failing step after the repair. Confirm that the expected glyph sequence appears. |
| 8 | The trace reveals the changed matching step | Can we disable one feature? | Disable one feature. Its substitutions are absent from the trace. |
| 9 | Its substitutions are absent from the trace | Let’s keep a regression for the turn-four change alongside this case. It should catch a change where we disable one feature and lose the expected result. | On the earlier fixture, repeat the turn-four check. Compare each script run. Unrelated glyphs remain unchanged. Then use the newer fixture to disable one feature and confirm that its substitutions are absent from the trace. |
| 10 | Both the earlier workflow and the turn-eight case pass | Show me a shaping trace for the two competing rule orders. | Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — the expected glyph sequence appears, the trace reveals the changed matching step, and its substitutions are absent from the trace. |

### 23.8 Small-size rendering

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Make this type readable at low pixel sizes. | Render a stem ladder at three small sizes. Stroke widths can be compared per size. |
| 2 | Stroke widths can be compared per size | Tune a horizontal feature separately. | Inspect baseline rows. The adjustment affects the selected height. |
| 2 | If one stem vanishes | Show its alignment relative to the pixel grid. | Compare hinted and unhinted grayscale renders. |
| 3 | The adjustment affects the selected height | Compare dark and light backgrounds. | Hold scale fixed. Rendering differences remain attributable. |
| 4 | Rendering differences remain attributable | Keep large-size outlines intact. | Zoom back in. Original geometry remains unchanged. |
| 5 | Original geometry remains unchanged | Export a size proof. | Compare reference words at each exact pixel size. |
| 6 | The turn-five check passes | Can I compare a glyph across pixel sizes? | Rasterize a stem at adjacent sizes. Both bitmaps identify their pixel size. |
| 7 | Both bitmaps identify their pixel size | Help me shift the origin half a pixel. | Shift the origin half a pixel. Coverage changes are visible. |
| 7 | If the turn-six result differs | Can we trace what happens when we rasterize a stem at adjacent sizes? I expected this result — both bitmaps identify their pixel size. | Record the discrepancy and retry the same steps after the fix. Confirm that both bitmaps identify their pixel size. |
| 8 | Coverage changes are visible | Next I want to restore the original origin. | Restore the original origin. The first bitmap is reproduced. |
| 9 | The first bitmap is reproduced | Can we compare the turn-five example with what happens when we restore the original origin? I want to be able to repeat both on the next build. | On the earlier fixture, repeat the turn-five check. Compare reference words at each exact pixel size. Then use the newer fixture to restore the original origin and confirm that the first bitmap is reproduced. |
| 10 | Both the earlier workflow and the turn-eight case pass | Give me a pixel specimen labeled by size and subpixel origin. | Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — both bitmaps identify their pixel size, coverage changes are visible, and the first bitmap is reproduced. |

### 23.9 Multiscript marks

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Let me design a script whose combining marks need careful positioning. | Attach two distinct marks to a base. They sit on the intended anchors. |
| 2 | They sit on the intended anchors | Handle alternate base forms. | Change the contextual glyph. The mark follows its new base. |
| 2 | If marks stack at the same point | Show mark-to-base and mark-to-mark anchors. | Compare one-mark and two-mark clusters. |
| 3 | The mark follows its new base | Inspect right-to-left runs. | Mix punctuation and digits. Cluster order remains readable. |
| 4 | Cluster order remains readable | Fit line metrics to tall combinations. | Test a tall stack. It avoids unintended clipping. |
| 5 | It avoids unintended clipping | Proof in another shaper. | Compare positions and advances of named clusters. |
| 6 | The turn-five check passes | Let me place a mark in right-to-left text. | Shape a short marked run. The mark attaches to its intended base. |
| 7 | The mark attaches to its intended base | Can we insert neutral punctuation? | Insert neutral punctuation. The mark stays with the same base. |
| 7 | If the turn-six result differs | Can we trace what happens when we shape a short marked run? I expected this result — the mark attaches to its intended base. | Repeat the turn-six test from its starting state. Confirm that the mark attaches to its intended base. |
| 8 | The mark stays with the same base | I’d also like to add a second mark. | Add a second mark. Both positions remain inspectable in glyph order. |
| 9 | Both positions remain inspectable in glyph order | Can we keep a regression case for what happens when we add a second mark? I’d like it exercised alongside the opening example. | On the earlier fixture, repeat the turn-one check. Attach two distinct marks to a base. They sit on the intended anchors. Then use the newer fixture to add a second mark and confirm that both positions remain inspectable in glyph order. |
| 10 | Both the earlier workflow and the turn-eight case pass | Prepare a marked right-to-left specimen with the base glyph identified. | Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — the mark attaches to its intended base, the mark stays with the same base, and both positions remain inspectable in glyph order. |

### 23.10 Font family QA

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help me spot regressions across a type family before publishing. | Build a gallery across masters and axes. Each labeled cell renders its requested instance. |
| 2 | Each labeled cell renders its requested instance | Detect incompatible metrics. | Modify one master advance. The affected glyph is listed. |
| 2 | If cells appear identical | Display applied axis coordinates. | Compare the two endpoint outline signatures. |
| 3 | The affected glyph is listed | Compare releases visually. | Change one contour. Its proof cell is highlighted. |
| 4 | Its proof cell is highlighted | Audit character coverage. | Remove a mapping. The missing code point is identified. |
| 5 | The missing code point is identified | Prepare a release specimen. | Match exported axes, glyph count and selected proofs to the approved build. |
| 6 | The turn-five check passes | Help me find inconsistent family metrics. | Compare two weights of the same line. Baseline differences are measurable. |
| 7 | Baseline differences are measurable | Now I’d like to change the bold ascender. | Change the bold ascender. The report names the affected weight. |
| 7 | If the turn-six result differs | Can we trace what happens when we compare two weights of the same line? I expected this result — baseline differences are measurable. | Capture the failing case, then repeat it once after the change. Confirm that baseline differences are measurable. |
| 8 | The report names the affected weight | Now help me restore matched metrics. | Restore matched metrics. The line-height discrepancy clears. |
| 9 | The line-height discrepancy clears | Can we keep the turn-three example working when we restore matched metrics? Give me a repeatable check for both. | On the earlier fixture, repeat the turn-three check. Change one contour. Its proof cell is highlighted. Then use the newer fixture to restore matched metrics and confirm that the line-height discrepancy clears. |
| 10 | Both the earlier workflow and the turn-eight case pass | Give me a family report that flags the one inconsistent ascender. | Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — baseline differences are measurable, the report names the affected weight, and the line-height discrepancy clears. |

## 24. Spreadsheet calculation engine

An analyst edits large workbooks and traces the impact of a single formula change.

**Engineering depth.** Incremental dependency graphs, reference rewriting, cycles, sparse storage, and undo are tightly coupled.

**Milestones** — [Calculate a sheet](#241-calculate-a-sheet) · [Functions and ranges](#242-functions-and-ranges) · [Structural edits](#243-structural-edits) · [Import and interchange](#244-import-and-interchange) · [Scale and recover](#245-scale-and-recover) · [Array formulas](#246-array-formulas) · [Pivot summaries](#247-pivot-summaries) · [Chart engine](#248-chart-engine) · [What-if analysis](#249-what-if-analysis) · [Collaborative reconciliation](#2410-collaborative-reconciliation)

### 24.1 Calculate a sheet

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Give me a grid where I can build a budget and follow a total back to its inputs. | Create a diamond-shaped dependency and change its shared input. Verify both branches and the total refresh correctly. |
| 2 | If the opening check passes | Trace this total back to its inputs. | Select a diamond dependency and identify the shared input once. |
| 2 | If the total updates only one branch | Trace the dirty cells from their shared input. | Recalculate the diamond both incrementally and from scratch. |
| 3 | Both branches point to the right input | Fill a formula across a row. | Compare references and computed totals in the new cells. |
| 4 | Filled formulas read the right cells | Show an error without hiding unaffected values. | Introduce division by zero in one branch and inspect its dependents. |
| 5 | Errors affect only the downstream cells | Undo a range paste as one edit. | Match formulas and values with the prior sheet. |
| 6 | The turn-five check passes | Can I inspect an error inside a chain? | Divide one input by zero. Dependent cells display a traceable error. |
| 7 | Dependent cells display a traceable error | Now I’d like to correct the divisor. | Correct the divisor. All affected totals recalculate. |
| 7 | If the turn-six result differs | Can we trace what happens when we divide one input by zero? I expected this result — dependent cells display a traceable error. | Capture the failing case, then repeat it once after the change. Confirm that dependent cells display a traceable error. |
| 8 | All affected totals recalculate | Now help me undo the correction. | Undo the correction. The same dependency chain reports the error. |
| 9 | The same dependency chain reports the error | Can we keep the turn-three example working when we undo the correction? Give me a repeatable check for both. | On the earlier fixture, repeat the turn-three check. Compare references and computed totals in the new cells. Then use the newer fixture to undo the correction and confirm that the same dependency chain reports the error. |
| 10 | Both the earlier workflow and the turn-eight case pass | Show me the error chain from input cell to final total. | Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — dependent cells display a traceable error, all affected totals recalculate, and the same dependency chain reports the error. |

### 24.2 Functions and ranges

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | I need summaries that stay useful when a table contains blanks and awkward values. | Compare a short range containing zero, a blank and text. For values 0 and 6 plus one blank and one text cell, verify the stated numeric-only average is 3. |
| 2 | If the opening check passes | Show how the sum and average treat this row. | Check both against the documented type rules. |
| 2 | If an empty cell changes the wrong summary | Show how the range classifies blank, zero and text. | Compare counts and denominator against the fixture entries. |
| 3 | Blank and zero behave as documented | Include an error cell in a range. | Inspect the reported source and unrelated aggregates. |
| 4 | A range error can be traced | Let me select a range on another sheet. | Rename that sheet and verify dependents. |
| 5 | Cross-sheet references survive renaming | Expand the range when I add a line item. | Compare the displayed formula and total after insertion. |
| 6 | The turn-five check passes | Let me compare empty cells with zero. | Average one blank and two known numbers. The blank follows the documented averaging rule. |
| 7 | The blank follows the documented averaging rule | What happens if we replace the blank with zero? | Replace the blank with zero. The mean includes zero. |
| 7 | If the turn-six result differs | Can we trace what happens when we average one blank and two known numbers? I expected this result — the blank follows the documented averaging rule. | Keep the original input and rerun the smallest failing step after the repair. Confirm that the blank follows the documented averaging rule. |
| 8 | The mean includes zero | Can we clear it again? | Clear it again. The original mean returns. |
| 9 | The original mean returns | Let’s keep a regression for the turn-four change alongside this case. It should catch a change where we clear it again and lose the expected result. | On the earlier fixture, repeat the turn-four check. Rename that sheet and verify dependents. Then use the newer fixture to clear it again and confirm that the original mean returns. |
| 10 | Both the earlier workflow and the turn-eight case pass | Make a little workbook distinguishing a blank average input from zero. | Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — the blank follows the documented averaging rule, the mean includes zero, and the original mean returns. |

### 24.3 Structural edits

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | I keep inserting rows in a sheet full of mixed references. Make that predictable. | Copy a formula with relative, absolute and mixed references, insert a row, then undo. Compare formulas and values at every step. |
| 2 | If the opening check passes | Copy a mixed reference both down and right. | Inspect each anchored coordinate. |
| 2 | If a mixed reference moves on the wrong axis | Show the formula before and after copying one cell. | Copy down and right separately and inspect anchored coordinates. |
| 3 | Anchored coordinates copy correctly | Move a block that another formula points to. | Check the reference target under the selected move policy. |
| 4 | Moving a block has a clear reference policy | Delete a referenced row and explain the result. | Inspect the affected formula and a neighboring valid one. |
| 5 | Deleted references are identifiable | Undo the entire structural sequence. | Compare sheet dimensions, referenced cells and calculated values. |
| 6 | The turn-five check passes | Can a formula follow a moved range? | Cut a referenced input block to another sheet. Dependent formulas follow the moved cells. |
| 7 | Dependent formulas follow the moved cells | Help me duplicate the block separately. | Duplicate the block separately. Original formulas keep their targets. |
| 7 | If the turn-six result differs | Can we trace what happens when we cut a referenced input block to another sheet? I expected this result — dependent formulas follow the moved cells. | Record the discrepancy and retry the same steps after the fix. Confirm that dependent formulas follow the moved cells. |
| 8 | Original formulas keep their targets | Next I want to undo the move. | Undo the move. Original addresses and values return. |
| 9 | Original addresses and values return | Can we compare the turn-five example with what happens when we undo the move? I want to be able to repeat both on the next build. | On the earlier fixture, repeat the turn-five check. Compare sheet dimensions, referenced cells and calculated values. Then use the newer fixture to undo the move and confirm that original addresses and values return. |
| 10 | Both the earlier workflow and the turn-eight case pass | Give me a moved-range example I can follow across sheets. | Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — dependent formulas follow the moved cells, original formulas keep their targets, and original addresses and values return. |

### 24.4 Import and interchange

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help me bring a messy budget into the workbook and hand it back cleanly. | Load a quoted CSV containing dates, leading zeros and embedded commas. Round-trip the input with an independent CSV parser and compare fields and record counts. |
| 2 | If the opening check passes | Keep account IDs as text. | Inspect leading zeros before and after reopening. |
| 2 | If account codes lose their leading zeros | Keep the imported field type under my control. | Round-trip two distinct codes that differ only by leading zeros. |
| 3 | IDs retain their leading zeros | Let me preview decimal and date conventions. | Import an ambiguous amount and date under two chosen locales. |
| 4 | Locale-sensitive values can be previewed | Preserve embedded newlines in descriptions. | Export and count records with an independent CSV reader. |
| 5 | Embedded newlines survive export | Distinguish formulas from literal text. | Round-trip a cell beginning with an equals sign under the chosen import mode. |
| 6 | The turn-five check passes | Can I import quoted line breaks? | Load a CSV with a multiline quoted field. It becomes one cell. |
| 7 | It becomes one cell | Can we add doubled quotes inside that field? | Add doubled quotes inside that field. One literal quote is decoded per pair. |
| 7 | If the turn-six result differs | Can we trace what happens when we load a CSV with a multiline quoted field? I expected this result — it becomes one cell. | Repeat the turn-six test from its starting state. Confirm that it becomes one cell. |
| 8 | One literal quote is decoded per pair | I’d also like to export and reimport. | Export and reimport. Field text and row count match. |
| 9 | Field text and row count match | Can we keep a regression case for what happens when we export and reimport? I’d like it exercised alongside the opening example. | On the earlier fixture, repeat the turn-one check. Load a quoted CSV containing dates, leading zeros and embedded commas. Round-trip the input with an independent CSV parser and compare fields and record counts. Then use the newer fixture to export and reimport and confirm that field text and row count match. |
| 10 | Both the earlier workflow and the turn-eight case pass | Give me a round-trip fixture with literal quotes and line breaks. | Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — it becomes one cell, one literal quote is decoded per pair, and field text and row count match. |

### 24.5 Scale and recover

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | I want a long-running workbook to reopen with trustworthy totals. | Edit one cell in a long dependency chain with an unrelated sheet. Compare incremental results with a full rebuild and surface a deliberate cycle. |
| 2 | If the opening check passes | Show what actually recalculated after one edit. | Compare touched nodes on dependent and independent sheets. |
| 2 | If reopening changes a calculated value | Compare the stored formula with the fresh dependency graph. | Recalculate fully and locate the first differing cell. |
| 3 | The recalculation footprint is visible | Help me find the shortest visible cycle. | Insert a loop and inspect the reported path. |
| 4 | The cycle path is identifiable | Persist formulas through an interrupted save. | Interrupt a copy and reopen the last complete workbook. |
| 5 | A failed save leaves a complete workbook | Compare incremental and full recalculation after random edits. | Use a fixed edit sequence and check all affected values. |
| 6 | The turn-five check passes | Let me recover edits across multiple sheets. | Edit the same address on two sheets. Both sheets keep distinct values. |
| 7 | Both sheets keep distinct values | Now I’d like to interrupt after a saved recovery point. | Interrupt after a saved recovery point. Both saved values reappear. |
| 7 | If the turn-six result differs | Can we trace what happens when we edit the same address on two sheets? I expected this result — both sheets keep distinct values. | Capture the failing case, then repeat it once after the change. Confirm that both sheets keep distinct values. |
| 8 | Both saved values reappear | Now help me recalculate the recovered workbook. | Recalculate the recovered workbook. Cross-sheet totals match the recovered inputs. |
| 9 | Cross-sheet totals match the recovered inputs | Can we keep the turn-three example working when we recalculate the recovered workbook? Give me a repeatable check for both. | On the earlier fixture, repeat the turn-three check. Insert a loop and inspect the reported path. Then use the newer fixture to recalculate the recovered workbook and confirm that cross-sheet totals match the recovered inputs. |
| 10 | Both the earlier workflow and the turn-eight case pass | Save a recovery fixture with distinct values at the same address. | Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — both sheets keep distinct values, both saved values reappear, and cross-sheet totals match the recovered inputs. |

### 24.6 Array formulas

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help me calculate whole columns with one formula. | Return a three-value array. Values occupy three consecutive cells. |
| 2 | Values occupy three consecutive cells | Resize a spill dynamically. | Shorten the source. Stale tail cells clear. |
| 2 | If spill overwrites an input | Show the blocking cell before expanding. | Occupy the middle cell and compare its original contents. |
| 3 | Stale tail cells clear | Reference the whole spill. | Change its shape. The dependent total follows. |
| 4 | The dependent total follows | Combine row and column arrays. | Check boundary entries. Broadcasting follows documented rules. |
| 5 | Broadcasting follows documented rules | Reopen the array workbook. | Compare formulas, spill bounds and calculated values. |
| 6 | The turn-five check passes | Can a spilled array shrink? | Shorten a source list. Surplus spill cells clear. |
| 7 | Surplus spill cells clear | What happens if we type into its former tail? | Type into its former tail. The new cell is editable. |
| 7 | If the turn-six result differs | Can we trace what happens when we shorten a source list? I expected this result — surplus spill cells clear. | Keep the original input and rerun the smallest failing step after the repair. Confirm that surplus spill cells clear. |
| 8 | The new cell is editable | Can we regrow the array into that cell? | Regrow the array into that cell. The obstruction is identified without losing its value. |
| 9 | The obstruction is identified without losing its value | Let’s keep a regression for the turn-four change alongside this case. It should catch a change where we regrow the array into that cell and lose the expected result. | On the earlier fixture, repeat the turn-four check. Check boundary entries. Broadcasting follows documented rules. Then use the newer fixture to regrow the array into that cell and confirm that the obstruction is identified without losing its value. |
| 10 | Both the earlier workflow and the turn-eight case pass | Show me the first cell preventing the array from regrowing. | Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — surplus spill cells clear, the new cell is editable, and the obstruction is identified without losing its value. |

### 24.7 Pivot summaries

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Let me explore sales by region and month without rebuilding formulas. | Summarize a hand-counted table. Group totals add to the grand total. |
| 2 | Group totals add to the grand total | Switch sum to count. | Add one blank amount. The stated counting rule holds. |
| 2 | If repeated labels merge unrelated groups | Show each grouping key. | Compare same-named regions under different countries. |
| 3 | The stated counting rule holds | Filter the source data. | Exclude one month. Subtotals and grand total agree. |
| 4 | Subtotals and grand total agree | Drill into a cell. | Inspect contributing rows. Each belongs to the selected group. |
| 5 | Each belongs to the selected group | Refresh after appending data. | Compare results with a newly built summary. |
| 6 | The turn-five check passes | Let me distinguish blank groups from zero. | Pivot labels including a blank and numeric zero. Separate groups are identifiable. |
| 7 | Separate groups are identifiable | Help me filter one group. | Filter one group. Its rows leave the subtotal. |
| 7 | If the turn-six result differs | Can we trace what happens when we pivot labels including a blank and numeric zero? I expected this result — separate groups are identifiable. | Record the discrepancy and retry the same steps after the fix. Confirm that separate groups are identifiable. |
| 8 | Its rows leave the subtotal | Next I want to refresh after editing a label. | Refresh after editing a label. Group counts reconcile with source rows. |
| 9 | Group counts reconcile with source rows | Can we compare the turn-five example with what happens when we refresh after editing a label? I want to be able to repeat both on the next build. | On the earlier fixture, repeat the turn-five check. Compare results with a newly built summary. Then use the newer fixture to refresh after editing a label and confirm that group counts reconcile with source rows. |
| 10 | Both the earlier workflow and the turn-eight case pass | Give me a pivot proof reconciling the blank group with zero. | Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — separate groups are identifiable, its rows leave the subtotal, and group counts reconcile with source rows. |

### 24.8 Chart engine

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | I want a chart that stays trustworthy as the underlying sheet changes. | Plot a marked series. Plotted values match their source cells. |
| 2 | Plotted values match their source cells | Toggle a series independently. | Hide one line. Other scales follow the chosen policy. |
| 2 | If the chart shifts a category | Show labels paired with values. | Insert an empty row and compare the first and last points. |
| 3 | Other scales follow the chosen policy | Handle missing observations. | Compare a blank with zero. Their marks differ as intended. |
| 4 | Their marks differ as intended | Change a range via row insertion. | Inspect chart references. New data is included correctly. |
| 5 | New data is included correctly | Export a vector proof. | Measure marker positions and compare category order. |
| 6 | The turn-five check passes | Can a chart show a real gap? | Chart a missing observation between two values. The chosen missing-value policy is visible. |
| 7 | The chosen missing-value policy is visible | Can we replace the blank with zero? | Replace the blank with zero. A real zero point appears. |
| 7 | If the turn-six result differs | Can we trace what happens when we chart a missing observation between two values? I expected this result — the chosen missing-value policy is visible. | Repeat the turn-six test from its starting state. Confirm that the chosen missing-value policy is visible. |
| 8 | A real zero point appears | I’d also like to reorder the source rows. | Reorder the source rows. Category labels remain paired with their values. |
| 9 | Category labels remain paired with their values | Can we keep a regression case for what happens when we reorder the source rows? I’d like it exercised alongside the opening example. | On the earlier fixture, repeat the turn-one check. Plot a marked series. Plotted values match their source cells. Then use the newer fixture to reorder the source rows and confirm that category labels remain paired with their values. |
| 10 | Both the earlier workflow and the turn-eight case pass | Give me a chart proof with one missing point and one real zero. | Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — the chosen missing-value policy is visible, a real zero point appears, and category labels remain paired with their values. |

### 24.9 What-if analysis

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help me understand which input changes this budget’s result. | Vary one input across known values. The result table matches manual recalculation. |
| 2 | The result table matches manual recalculation | Sweep a second input. | Count result cells. Every requested pair appears once. |
| 2 | If scenarios change the base workbook | Keep trial values isolated. | Close a trial and inspect original inputs. |
| 3 | Every requested pair appears once | Seek a target value. | Use a simple linear model. The returned input reaches tolerance. |
| 4 | The returned input reaches tolerance | Explain an unreachable target. | Constrain the allowed range. The report shows the boundary result. |
| 5 | The report shows the boundary result | Save and rerun the scenarios. | Compare assumptions and outputs after reopening. |
| 6 | The turn-five check passes | Let two scenarios share a baseline. | Vary one input on two scenario copies. Each result records its own assumption. |
| 7 | Each result records its own assumption | Now I’d like to edit the shared baseline. | Edit the shared baseline. Any stale result is identifiable. |
| 7 | If the turn-six result differs | Can we trace what happens when we vary one input on two scenario copies? I expected this result — each result records its own assumption. | Capture the failing case, then repeat it once after the change. Confirm that each result records its own assumption. |
| 8 | Any stale result is identifiable | Now help me restore one scenario. | Restore one scenario. Its recorded inputs reproduce its result. |
| 9 | Its recorded inputs reproduce its result | Can we keep the turn-three example working when we restore one scenario? Give me a repeatable check for both. | On the earlier fixture, repeat the turn-three check. Use a simple linear model. The returned input reaches tolerance. Then use the newer fixture to restore one scenario and confirm that its recorded inputs reproduce its result. |
| 10 | Both the earlier workflow and the turn-eight case pass | Give me a scenario sheet listing the assumptions behind each result. | Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — each result records its own assumption, any stale result is identifiable, and its recorded inputs reproduce its result. |

### 24.10 Collaborative reconciliation

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Two colleagues edited copies of a workbook offline. Help me combine them. | Merge edits to separate cells. Both values and their formulas survive. |
| 2 | Both values and their formulas survive | Resolve a shared-cell conflict. | Inspect both versions. The chosen value propagates. |
| 2 | If a row insertion misaligns edits | Track original cells through structural changes. | Insert before a referenced row in only one copy. |
| 3 | The chosen value propagates | Keep format edits separate from values. | Merge different properties. Both intended changes appear. |
| 4 | Both intended changes appear | Preview recalculated effects. | Compare affected totals. Untouched sheets stay stable. |
| 5 | Untouched sheets stay stable | Replay the merge from saved decisions. | Compare cell contents, formulas and sheet structure. |
| 6 | The turn-five check passes | Can we merge independent edits in one row? | Change two separate cells on separate copies. Both changes can coexist. |
| 7 | Both changes can coexist | What happens if we edit the same formula differently? | Edit the same formula differently. The conflict names that cell. |
| 7 | If the turn-six result differs | Can we trace what happens when we change two separate cells on separate copies? I expected this result — both changes can coexist. | Keep the original input and rerun the smallest failing step after the repair. Confirm that both changes can coexist. |
| 8 | The conflict names that cell | Can we choose one formula? | Choose one formula. A dependent total uses the selected version. |
| 9 | A dependent total uses the selected version | Let’s keep a regression for the turn-four change alongside this case. It should catch a change where we choose one formula and lose the expected result. | On the earlier fixture, repeat the turn-four check. Compare affected totals. Untouched sheets stay stable. Then use the newer fixture to choose one formula and confirm that a dependent total uses the selected version. |
| 10 | Both the earlier workflow and the turn-eight case pass | Prepare a conflict review showing the formula selected for the total. | Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — both changes can coexist, the conflict names that cell, and a dependent total uses the selected version. |

## 25. Paginated word processor

An editor revises book-length manuscripts with tracked changes, footnotes, and cross-references.

**Engineering depth.** Logical text positions, visual pages, revision histories, and accessibility order change at different times.

**Milestones** — [Long document editing](#251-long-document-editing) · [Styles and outlines](#252-styles-and-outlines) · [Review and reconcile](#253-review-and-reconcile) · [Figures and captions](#254-figures-and-captions) · [Footnotes and export](#255-footnotes-and-export) · [Bibliographies](#256-bibliographies) · [Indexes and concordance](#257-indexes-and-concordance) · [Master documents](#258-master-documents) · [Document comparison](#259-document-comparison) · [Accessible structure](#2510-accessible-structure)

### 25.1 Long document editing

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help me write chapters that stay navigable as pages move around. | Insert a page of text before a bookmarked heading. Verify outline navigation, selection, and undo reach the same words. |
| 2 | If the opening check passes | Make chapter navigation survive a long paste. | Jump to the bookmarked heading and inspect surrounding text. |
| 2 | If my bookmark slips after a paste | Anchor it to the heading I bookmarked. | Insert text ahead of the heading, resize and revisit it. |
| 3 | The bookmark follows the heading | Keep selection stable through a page reflow. | Resize while a phrase spanning lines is selected. |
| 4 | The same words stay selected after reflow | Split a paragraph without losing its style. | Inspect both new paragraphs and undo. |
| 5 | Splitting preserves paragraph formatting | Reopen at my editing position. | Compare the caret’s neighboring words and heading. |
| 6 | The turn-five check passes | Let me select across a section break. | Replace words on both sides of a break. Surrounding text keeps its order. |
| 7 | Surrounding text keeps its order | What happens if we undo the replacement? | Undo the replacement. Both original passages return. |
| 7 | If the turn-six result differs | Can we trace what happens when we replace words on both sides of a break? I expected this result — surrounding text keeps its order. | Keep the original input and rerun the smallest failing step after the repair. Confirm that surrounding text keeps its order. |
| 8 | Both original passages return | Can we redo after scrolling away? | Redo after scrolling away. The same range is replaced. |
| 9 | The same range is replaced | Let’s keep a regression for the turn-four change alongside this case. It should catch a change where we redo after scrolling away and lose the expected result. | On the earlier fixture, repeat the turn-four check. Inspect both new paragraphs and undo. Then use the newer fixture to redo after scrolling away and confirm that the same range is replaced. |
| 10 | Both the earlier workflow and the turn-eight case pass | Give me a before-and-after excerpt around the section break. | Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — surrounding text keeps its order, both original passages return, and the same range is replaced. |

### 25.2 Styles and outlines

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | I want a manuscript structure I can reorganize as I write. | Create two chapters with nested headings and body text. Move one chapter and check its child headings and text come with it. |
| 2 | If the opening check passes | Move an entire section with its children. | Verify chapter order and paragraph contents. |
| 2 | If moving a chapter leaves its children behind | Show which paragraphs belong to the selected outline section. | Move a section containing two nested headings and check their order. |
| 3 | The moved section includes its children | Change a heading level without rewriting its text. | Check the outline and generated numbering. |
| 4 | Heading levels drive the outline correctly | Make a one-off title style exception. | Change the base style and inspect inherited versus local formatting. |
| 5 | A local title override survives style changes | Rebuild the contents list after a move. | Compare entries and destinations with the new outline. |
| 6 | The turn-five check passes | Can I rename a style used in nested headings? | Rename the second-level heading style. Its paragraphs retain outline level two. |
| 7 | Its paragraphs retain outline level two | Help me promote one heading. | Promote one heading. Its descendants remain discoverable. |
| 7 | If the turn-six result differs | Can we trace what happens when we rename the second-level heading style? I expected this result — its paragraphs retain outline level two. | Record the discrepancy and retry the same steps after the fix. Confirm that its paragraphs retain outline level two. |
| 8 | Its descendants remain discoverable | Next I want to collapse the parent. | Collapse the parent. Only its subordinate material is hidden. |
| 9 | Only its subordinate material is hidden | Can we compare the turn-five example with what happens when we collapse the parent? I want to be able to repeat both on the next build. | On the earlier fixture, repeat the turn-five check. Compare entries and destinations with the new outline. Then use the newer fixture to collapse the parent and confirm that only its subordinate material is hidden. |
| 10 | Both the earlier workflow and the turn-eight case pass | Show me a folded outline after the style rename and promotion. | Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — its paragraphs retain outline level two, its descendants remain discoverable, and only its subordinate material is hidden. |

### 25.3 Review and reconcile

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Two editors touched the same sentence. Let me decide what to keep. | Apply overlapping insertion and deletion suggestions. Accept one, reject the other, and compare the result with the expected sentence. |
| 2 | If the opening check passes | Let me see what each editor changed in context. | Attribute overlapping changes to the correct author. |
| 2 | If accepting one edit removes the other author’s words | Show the overlapping spans before resolving them. | Accept and reject in both orders on copies and inspect the resulting sentence. |
| 3 | The authors’ edits are distinguishable | Accept just part of a review session. | Check pending and resolved counts and the resulting sentence. |
| 4 | Partial review leaves the right pending changes | Preserve a comment anchored across two edits. | Accept a deletion and inspect the reanchoring policy. |
| 5 | A surviving comment remains reachable | Undo a review decision after saving a copy. | Compare text and suggestion state with the prior revision. |
| 6 | The turn-five check passes | Can two reviewers edit adjacent words? | Track changes to neighboring words. Each change keeps its author. |
| 7 | Each change keeps its author | Can we accept only the second? | Accept only the second. The first stays pending. |
| 7 | If the turn-six result differs | Can we trace what happens when we track changes to neighboring words? I expected this result — each change keeps its author. | Repeat the turn-six test from its starting state. Confirm that each change keeps its author. |
| 8 | The first stays pending | I’d also like to reject the first afterward. | Reject the first afterward. The final sentence contains just the accepted edit. |
| 9 | The final sentence contains just the accepted edit | Can we keep a regression case for what happens when we reject the first afterward? I’d like it exercised alongside the opening example. | On the earlier fixture, repeat the turn-one check. Apply overlapping insertion and deletion suggestions. Accept one, reject the other, and compare the result with the expected sentence. Then use the newer fixture to reject the first afterward and confirm that the final sentence contains just the accepted edit. |
| 10 | Both the earlier workflow and the turn-eight case pass | Prepare a clean sentence and its two-author change history. | Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — each change keeps its author, the first stays pending, and the final sentence contains just the accepted edit. |

### 25.4 Figures and captions

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | I want the manuscript’s figures and citations to survive editing. | Insert two captioned figures and reference the second in prose. Swap the figures and confirm the reference still names and opens the same figure. |
| 2 | If the opening check passes | Move a figure past another. | Check caption numbering and the in-text reference. |
| 2 | If a cross-reference still points to the old figure | Retain target identity when its printed number changes. | Swap figure order and follow the updated reference. |
| 3 | Figure numbers follow figure order | Keep a caption on the same page as its figure. | Push it near a page boundary and inspect layout. |
| 4 | The caption stays with the image | Explain a reference to a deleted figure. | Remove the target and inspect unresolved links. |
| 5 | A removed target yields a visible unresolved reference | Restore a figure and update all references. | Check visible numbering and navigation after undo. |
| 6 | The turn-five check passes | Can a caption follow a moved figure? | Move a captioned image past another. Numbering follows its new order. |
| 7 | Numbering follows its new order | Now I’d like to update a cross-reference. | Update a cross-reference. It points to the moved image. |
| 7 | If the turn-six result differs | Can we trace what happens when we move a captioned image past another? I expected this result — numbering follows its new order. | Capture the failing case, then repeat it once after the change. Confirm that numbering follows its new order. |
| 8 | It points to the moved image | Now help me undo the move. | Undo the move. Figure order and references return together. |
| 9 | Figure order and references return together | Can we keep the turn-three example working when we undo the move? Give me a repeatable check for both. | On the earlier fixture, repeat the turn-three check. Push it near a page boundary and inspect layout. Then use the newer fixture to undo the move and confirm that figure order and references return together. |
| 10 | Both the earlier workflow and the turn-eight case pass | Give me a cross-reference proof after the figure changes position. | Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — numbering follows its new order, it points to the moved image, and figure order and references return together. |

### 25.5 Footnotes and export

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | I need the PDF page references and footnotes to agree with the manuscript. | Move a long footnote across a page boundary. Check numbering, click-back links and the printed cross-reference after reflow. |
| 2 | If the opening check passes | Make a long note continue legibly on the next page. | Inspect continuation marks and body text around the split. |
| 2 | If clicking a printed footnote lands on its neighbor | Show the anchor written into the exported page. | Follow consecutive notes across a page boundary and return. |
| 3 | A long footnote continues legibly | Keep note numbering consistent across a section break. | Insert a note before the break and compare both sections. |
| 4 | Section numbering is consistent | Let me inspect the destination of each printed link. | Follow and return from two references in the exported document. |
| 5 | Printed links reach their intended notes | Re-export after changing the page size. | Compare printed cross-references with actual PDF destinations. |
| 6 | The turn-five check passes | Can a footnote split across a page? | Add a note longer than the remaining page space. Its continuation is indicated. |
| 7 | Its continuation is indicated | What happens if we shorten the note? | Shorten the note. Continuation disappears when it fits. |
| 7 | If the turn-six result differs | Can we trace what happens when we add a note longer than the remaining page space? I expected this result — its continuation is indicated. | Keep the original input and rerun the smallest failing step after the repair. Confirm that its continuation is indicated. |
| 8 | Continuation disappears when it fits | Can we export the pages? | Export the pages. The reference and note share the intended marker. |
| 9 | The reference and note share the intended marker | Let’s keep a regression for the turn-four change alongside this case. It should catch a change where we export the pages and lose the expected result. | On the earlier fixture, repeat the turn-four check. Follow and return from two references in the exported document. Then use the newer fixture to export the pages and confirm that the reference and note share the intended marker. |
| 10 | Both the earlier workflow and the turn-eight case pass | Make a two-page proof of the split footnote. | Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — its continuation is indicated, continuation disappears when it fits, and the reference and note share the intended marker. |

### 25.6 Bibliographies

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help me manage citations across a long manuscript. | Cite two works by the same author. Both map to distinct bibliography entries. |
| 2 | Both map to distinct bibliography entries | Switch citation styles. | Render author-date and numeric styles. Source identity survives. |
| 2 | If a citation opens the wrong work | Inspect source IDs behind the formatted text. | Compare two same-year papers. |
| 3 | Source identity survives | Cite several works together. | Reorder the group. Brackets and separators follow the style. |
| 4 | Brackets and separators follow the style | Remove an unused work. | Regenerate the list. Cited records remain intact. |
| 5 | Cited records remain intact | Export a final proof. | Match in-text citations with bibliography destinations. |
| 6 | The turn-five check passes | Let me cite two works from one author and year. | Add both records. Their citations are distinguishable. |
| 7 | Their citations are distinguishable | Help me remove one citation. | Remove one citation. Remaining references recompute consistently. |
| 7 | If the turn-six result differs | Can we trace what happens when we add both records? I expected this result — their citations are distinguishable. | Record the discrepancy and retry the same steps after the fix. Confirm that their citations are distinguishable. |
| 8 | Remaining references recompute consistently | Next I want to cite it again elsewhere. | Cite it again elsewhere. Both references resolve to the intended works. |
| 9 | Both references resolve to the intended works | Can we compare the turn-five example with what happens when we cite it again elsewhere? I want to be able to repeat both on the next build. | On the earlier fixture, repeat the turn-five check. Match in-text citations with bibliography destinations. Then use the newer fixture to cite it again elsewhere and confirm that both references resolve to the intended works. |
| 10 | Both the earlier workflow and the turn-eight case pass | Give me a bibliography proof for the two same-year works. | Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — their citations are distinguishable, remaining references recompute consistently, and both references resolve to the intended works. |

### 25.7 Indexes and concordance

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | I want a back-of-book index I can maintain while revising. | Mark repeated terms in two chapters. Entries list their current pages. |
| 2 | Entries list their current pages | Create a subentry. | Inspect nesting. The main entry remains separately identifiable. |
| 2 | If page numbers go stale | Rebuild entries after changing pagination. | Insert a page before a marked passage. |
| 3 | The main entry remains separately identifiable | Add a cross-reference. | Regenerate. The referenced entry is reachable. |
| 4 | The referenced entry is reachable | Mark a range spanning pages. | Reflow the text. Both ends follow their passages. |
| 5 | Both ends follow their passages | Print the index. | Compare named terms and page ranges with the exported manuscript. |
| 6 | The turn-five check passes | Can an index entry span several pages? | Mark a term from page two through four. The index displays a range. |
| 7 | The index displays a range | Can we insert a page inside the span? | Insert a page inside the span. The range endpoint updates. |
| 7 | If the turn-six result differs | Can we trace what happens when we mark a term from page two through four? I expected this result — the index displays a range. | Repeat the turn-six test from its starting state. Confirm that the index displays a range. |
| 8 | The range endpoint updates | I’d also like to remove the range end marker. | Remove the range end marker. The incomplete entry is identified. |
| 9 | The incomplete entry is identified | Can we keep a regression case for what happens when we remove the range end marker? I’d like it exercised alongside the opening example. | On the earlier fixture, repeat the turn-one check. Mark repeated terms in two chapters. Entries list their current pages. Then use the newer fixture to remove the range end marker and confirm that the incomplete entry is identified. |
| 10 | Both the earlier workflow and the turn-eight case pass | Show me the index range before and after the inserted page. | Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — the index displays a range, the range endpoint updates, and the incomplete entry is identified. |

### 25.8 Master documents

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help several authors work on chapters of the same book. | Assemble three chapter files. The book reads in the selected order. |
| 2 | The book reads in the selected order | Update one chapter in place. | Refresh the book. Other chapter revisions stay pinned. |
| 2 | If a chapter pulls the wrong styles | Show how local styles map to book styles. | Open two chapters with conflicting same-named styles. |
| 3 | Other chapter revisions stay pinned | Follow a cross-chapter link. | Reorder chapters. The destination remains correct. |
| 4 | The destination remains correct | Work with an unavailable chapter. | Open offline. Missing content is identified. |
| 5 | Missing content is identified | Produce a complete proof. | Check chapter boundaries, numbering and references. |
| 6 | The turn-five check passes | Let sections live in different folders. | Link two chapters with identical filenames. Both resolve to their intended text. |
| 7 | Both resolve to their intended text | Now I’d like to relocate one chapter. | Relocate one chapter. The other remains linked. |
| 7 | If the turn-six result differs | Can we trace what happens when we link two chapters with identical filenames? I expected this result — both resolve to their intended text. | Capture the failing case, then repeat it once after the change. Confirm that both resolve to their intended text. |
| 8 | The other remains linked | Now help me relink only the moved chapter. | Relink only the moved chapter. Both appear once in master order. |
| 9 | Both appear once in master order | Can we keep the turn-three example working when we relink only the moved chapter? Give me a repeatable check for both. | On the earlier fixture, repeat the turn-three check. Reorder chapters. The destination remains correct. Then use the newer fixture to relink only the moved chapter and confirm that both appear once in master order. |
| 10 | Both the earlier workflow and the turn-eight case pass | Give the editor a master file that can distinguish both chapter paths. | Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — both resolve to their intended text, the other remains linked, and both appear once in master order. |

### 25.9 Document comparison

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Show me what changed between two manuscripts with no tracking history. | Compare versions with one moved paragraph. The move can be reviewed as a unit. |
| 2 | The move can be reviewed as a unit | Separate formatting from wording. | Restyle a heading. Its text stays out of word-change counts. |
| 2 | If a rewrite appears as a delete-all | Show matched paragraph anchors. | Compare identical text with different wrapping. |
| 3 | Its text stays out of word-change counts | Inspect a footnote edit. | Compare references. The change is attached to the right note. |
| 4 | The change is attached to the right note | Accept selected changes into a copy. | Review two independent edits. Only the chosen edit transfers. |
| 5 | Only the chosen edit transfers | Export a revision summary. | Cross-check changed passages against both source versions. |
| 6 | The turn-five check passes | Can I compare moved paragraphs with small edits? | Move a labeled paragraph and change one word. Review exposes both differences. |
| 7 | Review exposes both differences | What happens if we accept only the wording on a copy? | Accept only the wording on a copy. The comparison records the chosen resolution. |
| 7 | If the turn-six result differs | Can we trace what happens when we move a labeled paragraph and change one word? I expected this result — review exposes both differences. | Keep the original input and rerun the smallest failing step after the repair. Confirm that review exposes both differences. |
| 8 | The comparison records the chosen resolution | Can we compare the final copy again? | Compare the final copy again. Remaining differences match unresolved edits. |
| 9 | Remaining differences match unresolved edits | Let’s keep a regression for the turn-four change alongside this case. It should catch a change where we compare the final copy again and lose the expected result. | On the earlier fixture, repeat the turn-four check. Review two independent edits. Only the chosen edit transfers. Then use the newer fixture to compare the final copy again and confirm that remaining differences match unresolved edits. |
| 10 | Both the earlier workflow and the turn-eight case pass | Prepare a review copy showing the move and wording decisions separately. | Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — review exposes both differences, the comparison records the chosen resolution, and remaining differences match unresolved edits. |

### 25.10 Accessible structure

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help me make this manuscript legible in a screen reader as well as in print. | Navigate an illustrated chapter by headings. Reading order matches the intended narrative. |
| 2 | Reading order matches the intended narrative | Mark a decorative image. | Inspect the reading sequence. Decoration is skipped. |
| 2 | If a caption comes before its figure | Expose the semantic order. | Traverse the figure, description and next paragraph. |
| 3 | Decoration is skipped | Define table header relationships. | Read a data cell. The correct headers accompany it. |
| 4 | The correct headers accompany it | Find hierarchy gaps. | Skip a heading level. The audit identifies the exact passage. |
| 5 | The audit identifies the exact passage | Export a tagged document. | Verify navigation, language and alternate text independently. |
| 6 | The turn-five check passes | Let me navigate an accessible table. | Assign row and column headers. A data cell exposes both headers. |
| 7 | A data cell exposes both headers | Help me merge two heading cells. | Merge two heading cells. Header associations stay inspectable. |
| 7 | If the turn-six result differs | Can we trace what happens when we assign row and column headers? I expected this result — a data cell exposes both headers. | Record the discrepancy and retry the same steps after the fix. Confirm that a data cell exposes both headers. |
| 8 | Header associations stay inspectable | Next I want to export tagged content. | Export tagged content. The exported cell retains its intended headers. |
| 9 | The exported cell retains its intended headers | Can we compare the turn-five example with what happens when we export tagged content? I want to be able to repeat both on the next build. | On the earlier fixture, repeat the turn-five check. Verify navigation, language and alternate text independently. Then use the newer fixture to export tagged content and confirm that the exported cell retains its intended headers. |
| 10 | Both the earlier workflow and the turn-eight case pass | Let me read the exported table by its row and column headings. | Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — a data cell exposes both headers, header associations stay inspectable, and the exported cell retains its intended headers. |

## 26. PDF renderer and annotation editor

A reviewer opens complex drawings, marks them up, and exchanges revisions with other readers.

**Engineering depth.** Page transforms, embedded fonts, transparency, incremental saves, and annotation appearance must line up.

**Milestones** — [Page rendering](#261-page-rendering) · [Document navigation and search](#262-document-navigation-and-search) · [Precise annotations](#263-precise-annotations) · [Forms and review stamps](#264-forms-and-review-stamps) · [Revision handling](#265-revision-handling) · [Text extraction](#266-text-extraction) · [Color and print separations](#267-color-and-print-separations) · [Page assembly](#268-page-assembly) · [Large-file access](#269-large-file-access) · [Review layers](#2610-review-layers)

### 26.1 Page rendering

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Let me inspect this technical drawing at any zoom. | Render a fixture with vectors, embedded text, transparency and a rotated crop box. Compare landmarks and layering with a reference render. |
| 2 | If the opening check passes | Zoom a technical line drawing without moving the selected feature. | Compare marked page coordinates at two zooms. |
| 2 | If the cropped page is rotated around the wrong point | Trace one labeled corner into the rendered view. | Compare all four corners of a known rotated crop box. |
| 3 | The zoomed landmark stays fixed | Show rotated and cropped pages upright. | Render distinct corner labels and inspect all four. |
| 4 | Corners render in the correct orientation | Tell me where a font substitution changed the page. | Open a fixture with one unavailable font and inspect the warning. |
| 5 | Font substitution can be identified | Save a reference image of this view. | Compare visible landmarks and transparency against an independent render. |
| 6 | The turn-five check passes | Can I inspect a rotated page with a crop box? | Rotate a cropped page by a quarter turn. All four labeled crop corners remain correct. |
| 7 | All four labeled crop corners remain correct | Help me zoom around one corner. | Zoom around one corner. Its label remains under the target. |
| 7 | If the turn-six result differs | Can we trace what happens when we rotate a cropped page by a quarter turn? I expected this result — all four labeled crop corners remain correct. | Record the discrepancy and retry the same steps after the fix. Confirm that all four labeled crop corners remain correct. |
| 8 | Its label remains under the target | Next I want to reset rotation. | Reset rotation. The original crop orientation returns. |
| 9 | The original crop orientation returns | Can we compare the turn-five example with what happens when we reset rotation? I want to be able to repeat both on the next build. | On the earlier fixture, repeat the turn-five check. Compare visible landmarks and transparency against an independent render. Then use the newer fixture to reset rotation and confirm that the original crop orientation returns. |
| 10 | Both the earlier workflow and the turn-eight case pass | Give me a page proof with all four rotated crop corners labeled. | Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — all four labeled crop corners remain correct, its label remains under the target, and the original crop orientation returns. |

### 26.2 Document navigation and search

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help me find a specific detail in a thick drawing set. | Search for a repeated part label across three pages. Visit each result in order and match its page and bounds to the visible label. |
| 2 | If the opening check passes | Jump between exact occurrences on the same page. | Verify each highlighted bounding box. |
| 2 | If both hits highlight the same occurrence | Keep page-space bounds for each text match. | Step forward and backward between two identical labels. |
| 3 | Repeated occurrences have distinct highlights | Let me navigate by drawing label instead of physical page number. | Use repeated page labels in two sections and inspect destinations. |
| 4 | Duplicate page labels can be disambiguated | Keep a return path after following a callout link. | Follow two links and go back twice. |
| 5 | Link history returns to the original detail | Remember a view of one drawing. | Reopen and compare zoom, page and visible detail. |
| 6 | The turn-five check passes | Let search span a line break. | Find a phrase split across lines. One match covers both pieces. |
| 7 | One match covers both pieces | Can we rotate the page? | Rotate the page. Highlights follow the matching text. |
| 7 | If the turn-six result differs | Can we trace what happens when we find a phrase split across lines? I expected this result — one match covers both pieces. | Repeat the turn-six test from its starting state. Confirm that one match covers both pieces. |
| 8 | Highlights follow the matching text | I’d also like to revisit the hit after another search. | Revisit the hit after another search. The correct page and phrase return. |
| 9 | The correct page and phrase return | Can we keep a regression case for what happens when we revisit the hit after another search? I’d like it exercised alongside the opening example. | On the earlier fixture, repeat the turn-one check. Search for a repeated part label across three pages. Visit each result in order and match its page and bounds to the visible label. Then use the newer fixture to revisit the hit after another search and confirm that the correct page and phrase return. |
| 10 | Both the earlier workflow and the turn-eight case pass | Show me the phrase hit on both lines at the rotated orientation. | Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — one match covers both pieces, highlights follow the matching text, and the correct page and phrase return. |

### 26.3 Precise annotations

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | I want my callout to point to the same bolt after I rotate the page. | Place a callout at a known point, rotate and zoom, then reopen. Verify the anchor in page coordinates and the independent reader’s display. |
| 2 | If the opening check passes | Move the arrow tip without moving the note box. | Inspect both endpoints in page coordinates. |
| 2 | If the arrow moves when I rotate the sheet | Store the annotation tip against the intended page point. | Rotate twice and measure its distance to the bolt in a second reader. |
| 3 | The arrow tip stays attached | Place the same callout on a rotated sheet. | Open externally and measure its target. |
| 4 | The rotated-sheet callout is stable | Let me edit an annotation through two incremental saves. | Check a fresh reader shows the latest appearance once. |
| 5 | Repeated saves show one current annotation | Undo a misplaced highlight. | Compare page contents, remaining annotations and original source bytes. |
| 6 | The turn-five check passes | Can a markup survive page rotation? | Draw a rectangle around a word. Its bounds enclose that word. |
| 7 | Its bounds enclose that word | Now I’d like to rotate the page ninety degrees. | Rotate the page ninety degrees. The markup stays on the word. |
| 7 | If the turn-six result differs | Can we trace what happens when we draw a rectangle around a word? I expected this result — its bounds enclose that word. | Capture the failing case, then repeat it once after the change. Confirm that its bounds enclose that word. |
| 8 | The markup stays on the word | Now help me export and reopen the annotation. | Export and reopen the annotation. Its corners still register with the word. |
| 9 | Its corners still register with the word | Can we keep the turn-three example working when we export and reopen the annotation? Give me a repeatable check for both. | On the earlier fixture, repeat the turn-three check. Open externally and measure its target. Then use the newer fixture to export and reopen the annotation and confirm that its corners still register with the word. |
| 10 | Both the earlier workflow and the turn-eight case pass | Prepare an annotation proof at two rotations of the same word. | Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — its bounds enclose that word, the markup stays on the word, and its corners still register with the word. |

### 26.4 Forms and review stamps

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | I need to fill a review sheet and mark who approved it. | Fill a labeled field and place one dated approval stamp. Reopen the sheet independently and compare field value, visible text and stamp position. |
| 2 | If the opening check passes | Keep two fields with different names independent. | Edit each and reopen in another reader. |
| 2 | If a saved field looks empty in another reader | Keep its visible appearance consistent with its field value. | Inspect the stored value and rendered appearance after reopening. |
| 3 | Editing one field leaves the other intact | Respect a field that was marked read-only. | Attempt an edit and inspect its saved value. |
| 4 | Read-only fields are respected | Keep the stamp aligned when the page rotates. | Compare its bounding box to the printed approval box. |
| 5 | The approval stamp stays registered | Give me an editable copy and a flattened review copy. | Verify visible appearance in both and field editability in only the intended copy. |
| 6 | The turn-five check passes | Can identical field names share one value? | Fill one of two linked widgets. Both show the shared value. |
| 7 | Both show the shared value | What happens if we clear the form? | Clear the form. Both widgets clear together. |
| 7 | If the turn-six result differs | Can we trace what happens when we fill one of two linked widgets? I expected this result — both show the shared value. | Keep the original input and rerun the smallest failing step after the repair. Confirm that both show the shared value. |
| 8 | Both widgets clear together | Can we apply a review stamp beside a widget? | Apply a review stamp beside a widget. Editing the field leaves the stamp alone. |
| 9 | Editing the field leaves the stamp alone | Let’s keep a regression for the turn-four change alongside this case. It should catch a change where we apply a review stamp beside a widget and lose the expected result. | On the earlier fixture, repeat the turn-four check. Compare its bounding box to the printed approval box. Then use the newer fixture to apply a review stamp beside a widget and confirm that editing the field leaves the stamp alone. |
| 10 | Both the earlier workflow and the turn-eight case pass | Give me a form where I can verify the linked widgets and independent stamp. | Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — both show the shared value, both widgets clear together, and editing the field leaves the stamp alone. |

### 26.5 Revision handling

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | I receive updated drawings and need to see which comments still apply. | Reorder two pages and replace a third. Check callouts on unchanged pages, surface uncertain matches, and verify the source revision still opens. |
| 2 | If the opening check passes | Match old and new pages with identical titles. | Use distinct landmarks to inspect ambiguous matches. |
| 2 | If all comments shift after a page insertion | Match the old sheet to the new drawing before carrying comments. | Insert a page ahead of an unchanged sheet and compare its callout coordinates. |
| 3 | The page match is unambiguous | Keep comments from a removed page available. | Remove its sheet and locate its unresolved notes. |
| 4 | Removed sheets’ notes remain recoverable | Compare the versions at the same drawing point. | Inspect a deliberately shifted feature at matched zoom. |
| 5 | The difference can be inspected at matched scale | Export the reviewed revision separately. | Verify the new page order, carried comments and untouched original. |
| 6 | The turn-five check passes | Can I tell revisions apart on one page? | Append a changed annotation. The revision list identifies the updated object. |
| 7 | The revision list identifies the updated object | Help me inspect the earlier revision. | Inspect the earlier revision. The annotation shows its earlier text. |
| 7 | If the turn-six result differs | Can we trace what happens when we append a changed annotation? I expected this result — the revision list identifies the updated object. | Record the discrepancy and retry the same steps after the fix. Confirm that the revision list identifies the updated object. |
| 8 | The annotation shows its earlier text | Next I want to return to the latest revision. | Return to the latest revision. The revised text returns. |
| 9 | The revised text returns | Can we compare the turn-five example with what happens when we return to the latest revision? I want to be able to repeat both on the next build. | On the earlier fixture, repeat the turn-five check. Verify the new page order, carried comments and untouched original. Then use the newer fixture to return to the latest revision and confirm that the revised text returns. |
| 10 | Both the earlier workflow and the turn-eight case pass | Make a revision comparison centered on just the changed annotation. | Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — the revision list identifies the updated object, the annotation shows its earlier text, and the revised text returns. |

### 26.6 Text extraction

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | I need reliable text from PDFs with columns and unusual fonts. | Extract a two-column numbered page. Sentence order follows the chosen reading order. |
| 2 | Sentence order follows the chosen reading order | Copy text spanning line breaks. | Compare the clipboard. Word boundaries remain correct. |
| 2 | If letters map to the wrong characters | Show glyph codes and Unicode mappings. | Inspect a known ligature in two fonts. |
| 3 | Word boundaries remain correct | Handle rotated labels. | Select vertical text. Characters retain the intended order. |
| 4 | Characters retain the intended order | Surface uncertain mappings. | Remove the mapping table. The fallback is identifiable. |
| 5 | The fallback is identifiable | Export text with page coordinates. | Match selected strings to their original page regions. |
| 6 | The turn-five check passes | Can a two-column page extract in reading order? | Extract two labeled columns. Each column’s sentence stays together. |
| 7 | Each column’s sentence stays together | Can we add a spanning title? | Add a spanning title. It appears once in the expected position. |
| 7 | If the turn-six result differs | Can we trace what happens when we extract two labeled columns? I expected this result — each column’s sentence stays together. | Repeat the turn-six test from its starting state. Confirm that each column’s sentence stays together. |
| 8 | It appears once in the expected position | I’d also like to select only the right column. | Select only the right column. The extraction excludes left-column text. |
| 9 | The extraction excludes left-column text | Can we keep a regression case for what happens when we select only the right column? I’d like it exercised alongside the opening example. | On the earlier fixture, repeat the turn-one check. Extract a two-column numbered page. Sentence order follows the chosen reading order. Then use the newer fixture to select only the right column and confirm that the extraction excludes left-column text. |
| 10 | Both the earlier workflow and the turn-eight case pass | Export the two-column passage with its title in reading order. | Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — each column’s sentence stays together, it appears once in the expected position, and the extraction excludes left-column text. |

### 26.7 Color and print separations

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Let a reviewer inspect how a PDF will print on different plates. | Open spot and process patches. Each appears on the intended separation. |
| 2 | Each appears on the intended separation | Show me the difference when a patch overprints the one below it. | Compare overlapping patches. Knockout and overprint differ visibly. |
| 2 | If a spot color disappears | Trace its alternate color and separation name. | Toggle the named plate on a reference patch. |
| 3 | Knockout and overprint differ visibly | Proof a chosen profile. | Sample a neutral strip. The profile is identified. |
| 4 | The profile is identified | Preview ink coverage. | Inspect a known composite patch. The sum matches its component values. |
| 5 | The sum matches its component values | Export a separation report. | Compare named inks and page usage with an independent reader. |
| 6 | The turn-five check passes | Let me identify overprinting spot ink. | Inspect a spot patch over process color. Both relevant plates show coverage. |
| 7 | Both relevant plates show coverage | Now I’d like to turn off the spot plate. | Turn off the spot plate. The process patch remains. |
| 7 | If the turn-six result differs | Can we trace what happens when we inspect a spot patch over process color? I expected this result — both relevant plates show coverage. | Capture the failing case, then repeat it once after the change. Confirm that both relevant plates show coverage. |
| 8 | The process patch remains | Now help me export a separation preview. | Export a separation preview. Its labels and patches agree with the inspector. |
| 9 | Its labels and patches agree with the inspector | Can we keep the turn-three example working when we export a separation preview? Give me a repeatable check for both. | On the earlier fixture, repeat the turn-three check. Sample a neutral strip. The profile is identified. Then use the newer fixture to export a separation preview and confirm that its labels and patches agree with the inspector. |
| 10 | Both the earlier workflow and the turn-eight case pass | Give print production a labeled spot-over-process separation proof. | Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — both relevant plates show coverage, the process patch remains, and its labels and patches agree with the inspector. |

### 26.8 Page assembly

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help me build a review packet from several drawing sets. | Merge labeled pages from two files. Output order matches the selected list. |
| 2 | Output order matches the selected list | Remove a sheet with a bookmark. | Inspect navigation. The orphan destination is handled explicitly. |
| 2 | If page resources collide | Identify resource ownership after copying. | Combine pages with same-named but different fonts. |
| 3 | The orphan destination is handled explicitly | Rotate one imported page. | Compare bounds. Other sheets retain their orientations. |
| 4 | Other sheets retain their orientations | Keep links inside an imported section. | Move the section. Internal destinations follow their pages. |
| 5 | Internal destinations follow their pages | Save the packet separately. | Open it independently and verify both source files retain their hashes. |
| 6 | The turn-five check passes | Can bookmarks survive page insertion? | Insert a page before a bookmarked chapter. The bookmark still targets that chapter. |
| 7 | The bookmark still targets that chapter | What happens if we duplicate the chapter page? | Duplicate the chapter page. The original destination stays identifiable. |
| 7 | If the turn-six result differs | Can we trace what happens when we insert a page before a bookmarked chapter? I expected this result — the bookmark still targets that chapter. | Keep the original input and rerun the smallest failing step after the repair. Confirm that the bookmark still targets that chapter. |
| 8 | The original destination stays identifiable | Can we remove the inserted page? | Remove the inserted page. Original page numbering returns. |
| 9 | Original page numbering returns | Let’s keep a regression for the turn-four change alongside this case. It should catch a change where we remove the inserted page and lose the expected result. | On the earlier fixture, repeat the turn-four check. Move the section. Internal destinations follow their pages. Then use the newer fixture to remove the inserted page and confirm that original page numbering returns. |
| 10 | Both the earlier workflow and the turn-eight case pass | Make me an assembled copy with a verifiable chapter bookmark. | Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — the bookmark still targets that chapter, the original destination stays identifiable, and original page numbering returns. |

### 26.9 Large-file access

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Let me inspect a huge drawing set before every page has loaded. | Open a large local fixture. The first requested page becomes readable with bounded memory. |
| 2 | The first requested page becomes readable with bounded memory | Jump directly to a distant sheet. | Time the jump. Unrelated page images stay unloaded. |
| 2 | If opening one page decodes the whole file | Show which objects were loaded. | Compare object counts for one page and ten. |
| 3 | Unrelated page images stay unloaded | Cancel a slow thumbnail batch. | Inspect active work. Foreground page rendering continues. |
| 4 | Foreground page rendering continues | Bound the image cache. | Revisit evicted pages. Pixels match fresh renders. |
| 5 | Pixels match fresh renders | Reopen after closing the large file. | Compare process memory and first-page output across runs. |
| 6 | The turn-five check passes | Can I jump near the end before everything loads? | Open a large local test PDF through a counted reader. Early reads are visible. |
| 7 | Early reads are visible | Help me jump to its last indexed page. | Jump to its last indexed page. The requested page resolves. |
| 7 | If the turn-six result differs | Can we trace what happens when we open a large local test PDF through a counted reader? I expected this result — early reads are visible. | Record the discrepancy and retry the same steps after the fix. Confirm that early reads are visible. |
| 8 | The requested page resolves | Next I want to revisit the same page. | Revisit the same page. Repeated reads or cache hits are distinguishable. |
| 9 | Repeated reads or cache hits are distinguishable | Can we compare the turn-five example with what happens when we revisit the same page? I want to be able to repeat both on the next build. | On the earlier fixture, repeat the turn-five check. Compare process memory and first-page output across runs. Then use the newer fixture to revisit the same page and confirm that repeated reads or cache hits are distinguishable. |
| 10 | Both the earlier workflow and the turn-eight case pass | Show which reads were needed to reach and revisit the last page. | Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — early reads are visible, the requested page resolves, and repeated reads or cache hits are distinguishable. |

### 26.10 Review layers

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help several disciplines mark the same sheets without obscuring each other. | Put two annotations in named review groups. Each group can be isolated. |
| 2 | Each group can be isolated | Assign printing separately from visibility. | Export a proof. Screen-only notes are excluded. |
| 2 | If hiding one group hides both | Show annotation-to-group membership. | Toggle groups containing overlapping marks. |
| 3 | Screen-only notes are excluded | Lock an approved layer. | Try moving its callout. Editable layers still accept changes. |
| 4 | Editable layers still accept changes | Import another reviewer’s similarly named group. | Inspect origin and IDs. Existing notes keep their ownership. |
| 5 | Existing notes keep their ownership | Let another reviewer open the finished PDF in a different reader. | Compare visible appearances, group names and print behavior. |
| 6 | The turn-five check passes | Let two reviewers hide their own marks. | Create marks on two review layers. Both are visible initially. |
| 7 | Both are visible initially | Can we hide just one layer? | Hide just one layer. The other reviewer’s marks survive. |
| 7 | If the turn-six result differs | Can we trace what happens when we create marks on two review layers? I expected this result — both are visible initially. | Repeat the turn-six test from its starting state. Confirm that both are visible initially. |
| 8 | The other reviewer’s marks survive | I’d also like to export visible marks only. | Export visible marks only. The hidden marks are absent from that review copy. |
| 9 | The hidden marks are absent from that review copy | Can we keep a regression case for what happens when we export visible marks only? I’d like it exercised alongside the opening example. | On the earlier fixture, repeat the turn-one check. Put two annotations in named review groups. Each group can be isolated. Then use the newer fixture to export visible marks only and confirm that the hidden marks are absent from that review copy. |
| 10 | Both the earlier workflow and the turn-eight case pass | Give me a visible-only review copy with one reviewer’s marks hidden. | Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — both are visible initially, the other reviewer’s marks survive, and the hidden marks are absent from that review copy. |

## 27. Local full-text search engine

A researcher indexes a large offline library and can jump from a hit to its original passage.

**Engineering depth.** Incremental extraction, ranking, index segments, cancellations, and stable document identities require more than a search box.

**Milestones** — [Index and retrieve](#271-index-and-retrieve) · [Filtering and query language](#272-filtering-and-query-language) · [Incremental updates](#273-incremental-updates) · [Document extraction](#274-document-extraction) · [Explain and recover](#275-explain-and-recover) · [Linguistic analysis](#276-linguistic-analysis) · [Facets and aggregations](#277-facets-and-aggregations) · [Near-duplicate discovery](#278-near-duplicate-discovery) · [Index portability](#279-index-portability) · [Ranking evaluation](#2710-ranking-evaluation)

### 27.1 Index and retrieve

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help me find a quoted phrase across a folder of mixed documents. | Include an exact phrase, a reversed phrase, and the phrase split over a line. Check match policy and passage navigation. |
| 2 | If the opening check passes | Show the exact passage behind each hit. | Open the second occurrence in a document with repeated text. |
| 2 | If a hit opens on the wrong phrase | Map the normalized index position back to the original passage. | Find the second occurrence after a line break and verify the highlight. |
| 3 | Each hit opens the right passage | Highlight a phrase wrapping onto another line. | Compare normalized search text with original offsets. |
| 4 | A wrapped phrase highlights the intended characters | Keep filenames distinguishable when titles match. | Open results from identically named files in separate paths. |
| 5 | Same-titled files can be distinguished | Rebuild once and compare the hit list. | Check ordered document IDs and occurrence counts. |
| 6 | The turn-five check passes | Can I distinguish a title hit from body text? | Index two files containing the same rare word. Both files are returned. |
| 7 | Both files are returned | Can we place the word only in one title? | Place the word only in one title. The title occurrence is identifiable. |
| 7 | If the turn-six result differs | Can we trace what happens when we index two files containing the same rare word? I expected this result — both files are returned. | Repeat the turn-six test from its starting state. Confirm that both files are returned. |
| 8 | The title occurrence is identifiable | I’d also like to remove the body occurrence. | Remove the body occurrence. Only the title document matches. |
| 9 | Only the title document matches | Can we keep a regression case for what happens when we remove the body occurrence? I’d like it exercised alongside the opening example. | On the earlier fixture, repeat the turn-one check. Include an exact phrase, a reversed phrase, and the phrase split over a line. Check match policy and passage navigation. Then use the newer fixture to remove the body occurrence and confirm that only the title document matches. |
| 10 | Both the earlier workflow and the turn-eight case pass | Give me a two-document query that distinguishes title and body matches. | Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — both files are returned, the title occurrence is identifiable, and only the title document matches. |

### 27.2 Filtering and query language

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help me narrow a noisy search without losing the terms I care about. | Search a fixture with two file types and several shared terms. Cross folder and type filters with the phrase and compare matching IDs with the fixture list. |
| 2 | If the opening check passes | Filter results to one folder. | Include the same basename outside it and verify exclusion. |
| 2 | If a folder filter leaks hits | Compare the selected path with each matching document’s complete path. | Query identically named documents in sibling folders. |
| 3 | The folder filter excludes its sibling | Let me combine a quoted phrase and an omitted term. | Compare hits against a hand-labeled mini corpus. |
| 4 | Phrase and exclusion terms combine correctly | Explain a malformed query without discarding the text. | Enter an unfinished quote, repair it and rerun. |
| 5 | An incomplete query can be repaired | Save this search as the corpus grows. | Add one matching and one nonmatching file and reopen it. |
| 6 | The turn-five check passes | Can I search a literal filter-like phrase? | Quote text containing a colon. The phrase is searched literally. |
| 7 | The phrase is searched literally | Now I’d like to remove its quotes. | Remove its quotes. Recognized filter syntax is distinguishable. |
| 7 | If the turn-six result differs | Can we trace what happens when we quote text containing a colon? I expected this result — the phrase is searched literally. | Capture the failing case, then repeat it once after the change. Confirm that the phrase is searched literally. |
| 8 | Recognized filter syntax is distinguishable | Now help me combine the literal with a date filter. | Combine the literal with a date filter. Only matching dated documents remain. |
| 9 | Only matching dated documents remain | Can we keep the turn-three example working when we combine the literal with a date filter? Give me a repeatable check for both. | On the earlier fixture, repeat the turn-three check. Compare hits against a hand-labeled mini corpus. Then use the newer fixture to combine the literal with a date filter and confirm that only matching dated documents remain. |
| 10 | Both the earlier workflow and the turn-eight case pass | Save a query whose quoted colon survives the date filter. | Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — the phrase is searched literally, recognized filter syntax is distinguishable, and only matching dated documents remain. |

### 27.3 Incremental updates

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | I rename and revise these files constantly. Keep search results current. | Rename one file, replace a second, and delete a third. Confirm no duplicates or stale passages and compare with a fresh index. |
| 2 | If the opening check passes | Show which files are waiting to be indexed. | Queue a changed and unchanged folder and inspect progress. |
| 2 | If old terms survive an edit | Show which indexed version produced that hit. | Shorten the document, reindex and compare old and new phrase results. |
| 3 | The pending updates are visible | Detect a rename followed immediately by an edit. | Compare IDs and latest snippets. |
| 4 | Rename-plus-edit resolves to one current document | Remove stale passages after a document shrinks. | Replace a long file with a shorter version and repeat its old query. |
| 5 | The shortened file’s stale terms disappear | Resume a paused update and compare the index. | Check paths and hits against a fresh rebuild. |
| 6 | The turn-five check passes | What if a file is renamed while indexing? | Rename an indexed file. The old path leaves results. |
| 7 | The old path leaves results | What happens if we edit its contents after renaming? | Edit its contents after renaming. Changed terms appear at the new path. |
| 7 | If the turn-six result differs | Can we trace what happens when we rename an indexed file? I expected this result — the old path leaves results. | Keep the original input and rerun the smallest failing step after the repair. Confirm that the old path leaves results. |
| 8 | Changed terms appear at the new path | Can we rescan without changes? | Rescan without changes. The result count stays stable. |
| 9 | The result count stays stable | Let’s keep a regression for the turn-four change alongside this case. It should catch a change where we rescan without changes and lose the expected result. | On the earlier fixture, repeat the turn-four check. Replace a long file with a shorter version and repeat its old query. Then use the newer fixture to rescan without changes and confirm that the result count stays stable. |
| 10 | Both the earlier workflow and the turn-eight case pass | Show the old and new paths through the incremental rescan. | Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — the old path leaves results, changed terms appear at the new path, and the result count stays stable. |

### 27.4 Document extraction

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | I want scanned and text-based files searchable in the same library. | Index a clean text page and an image-only page containing the same known heading. Find the heading in both versions and inspect where each hit opens. |
| 2 | If the opening check passes | Identify which text came from recognition. | Inspect source labels for both results. |
| 2 | If a scan is listed but never searchable | Show whether text extraction or recognition produced any words. | Compare a known heading in the image-only and selectable-text versions. |
| 3 | Extraction provenance is visible | Help me inspect a low-confidence word. | Find its page region and compare against the original image. |
| 4 | A suspect recognized word links to its image | Avoid counting a PDF’s OCR layer twice. | Index a page with visible text and matching hidden text. |
| 5 | Previously recognized text is indexed once | Re-extract one updated file. | Check its revised terms appear once and neighboring documents keep their IDs. |
| 6 | The turn-five check passes | Can I preserve page numbers in extracted text? | Index a phrase repeated on two numbered pages. Both locations are distinguishable. |
| 7 | Both locations are distinguishable | Help me insert a page before the second. | Insert a page before the second. The second location shifts. |
| 7 | If the turn-six result differs | Can we trace what happens when we index a phrase repeated on two numbered pages? I expected this result — both locations are distinguishable. | Record the discrepancy and retry the same steps after the fix. Confirm that both locations are distinguishable. |
| 8 | The second location shifts | Next I want to reopen a search hit. | Reopen a search hit. The viewer lands on the matching page. |
| 9 | The viewer lands on the matching page | Can we compare the turn-five example with what happens when we reopen a search hit? I want to be able to repeat both on the next build. | On the earlier fixture, repeat the turn-five check. Check its revised terms appear once and neighboring documents keep their IDs. Then use the newer fixture to reopen a search hit and confirm that the viewer lands on the matching page. |
| 10 | Both the earlier workflow and the turn-eight case pass | Give me a hit list that opens both occurrences on their correct pages. | Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — both locations are distinguishable, the second location shifts, and the viewer lands on the matching page. |

### 27.5 Explain and recover

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Why was this document ranked first, and will the index survive an interruption? | Inspect matched fields for two competing hits, interrupt a rebuild, reopen, and compare final results to an uninterrupted index. |
| 2 | If the opening check passes | Show which term moved this result up. | Compare two documents that differ in one matching field. |
| 2 | If results disappear after an interrupted rebuild | Keep the most recent complete index queryable. | Stop before activation and compare results before and after restart. |
| 3 | Field contributions explain the top hit | Make equal-score ordering predictable. | Rebuild and inspect tie order for equal-ranked files. |
| 4 | Ties have a repeatable order | Keep searching available during an index rebuild. | Query before, during and after an interrupted rebuild. |
| 5 | A valid index remains available during rebuilding | Reopen after recovery and compare results. | Match hit counts, ordering and passage destinations with a clean index. |
| 6 | The turn-five check passes | Let me inspect a stale hit. | Change an indexed source without refreshing. Its indexed revision is identifiable. |
| 7 | Its indexed revision is identifiable | Can we refresh just that document? | Refresh just that document. Obsolete terms disappear. |
| 7 | If the turn-six result differs | Can we trace what happens when we change an indexed source without refreshing? I expected this result — its indexed revision is identifiable. | Repeat the turn-six test from its starting state. Confirm that its indexed revision is identifiable. |
| 8 | Obsolete terms disappear | I’d also like to rebuild the whole index. | Rebuild the whole index. The refreshed query returns the same IDs. |
| 9 | The refreshed query returns the same IDs | Can we keep a regression case for what happens when we rebuild the whole index? I’d like it exercised alongside the opening example. | On the earlier fixture, repeat the turn-one check. Inspect matched fields for two competing hits, interrupt a rebuild, reopen, and compare final results to an uninterrupted index. Then use the newer fixture to rebuild the whole index and confirm that the refreshed query returns the same IDs. |
| 10 | Both the earlier workflow and the turn-eight case pass | Give me a reproducible stale-hit case and its refreshed result. | Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — its indexed revision is identifiable, obsolete terms disappear, and the refreshed query returns the same IDs. |

### 27.6 Linguistic analysis

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | I want search to understand the languages in my library. | Search inflected and exact forms in a labeled corpus. Results follow the selected analyzer. |
| 2 | Results follow the selected analyzer | Respect script-specific word boundaries. | Search a short unspaced phrase. Highlighted spans map to source text. |
| 2 | If a name loses its accents unexpectedly | Show the tokens used for matching. | Compare exact and folded forms side by side. |
| 3 | Highlighted spans map to source text | Keep phrase order after stemming. | Reverse two terms. The reversed document is distinguishable. |
| 4 | The reversed document is distinguishable | Choose a language for an ambiguous document. | Reindex one file. Other documents keep their previous tokens. |
| 5 | Other documents keep their previous tokens | Export an analyzer regression set. | Compare expected matches and offsets after rebuilding. |
| 6 | The turn-five check passes | Can one corpus contain multiple languages? | Index equivalent inflections in two languages. Each document names its analyzer. |
| 7 | Each document names its analyzer | Now I’d like to change one document’s language. | Change one document’s language. Its tokens are recomputed. |
| 7 | If the turn-six result differs | Can we trace what happens when we index equivalent inflections in two languages? I expected this result — each document names its analyzer. | Capture the failing case, then repeat it once after the change. Confirm that each document names its analyzer. |
| 8 | Its tokens are recomputed | Now help me disable stemming for a comparison. | Disable stemming for a comparison. Exact forms remain discoverable. |
| 9 | Exact forms remain discoverable | Can we keep the turn-three example working when we disable stemming for a comparison? Give me a repeatable check for both. | On the earlier fixture, repeat the turn-three check. Reverse two terms. The reversed document is distinguishable. Then use the newer fixture to disable stemming for a comparison and confirm that exact forms remain discoverable. |
| 10 | Both the earlier workflow and the turn-eight case pass | Show me analyzer tokens for the same passage under both language settings. | Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — each document names its analyzer, its tokens are recomputed, and exact forms remain discoverable. |

### 27.7 Facets and aggregations

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help me understand a large result set before opening individual documents. | Group hits by author and type. Bucket counts match a known corpus. |
| 2 | Bucket counts match a known corpus | Combine two facets. | Apply both filters. Result IDs match their intersection. |
| 2 | If facet counts exceed distinct documents | Show how multi-valued fields contribute. | Compare a two-author work with a single-author work. |
| 3 | Result IDs match their intersection | Handle missing metadata. | Inspect the unknown bucket. Its count is explicit. |
| 4 | Its count is explicit | Drill down and return. | Remove one filter. Prior ordering and selections recover. |
| 5 | Prior ordering and selections recover | Save a faceted query. | Add a matching file and compare counts after refresh. |
| 6 | The turn-five check passes | Can facets count documents with multiple tags? | Index one document with two tags. Each tag counts it once. |
| 7 | Each tag counts it once | What happens if we select both tags? | Select both tags. Total hits follow the displayed union or intersection rule. |
| 7 | If the turn-six result differs | Can we trace what happens when we index one document with two tags? I expected this result — each tag counts it once. | Keep the original input and rerun the smallest failing step after the repair. Confirm that each tag counts it once. |
| 8 | Total hits follow the displayed union or intersection rule | Can we remove one tag at source? | Remove one tag at source. Refreshed facet totals reflect the removal. |
| 9 | Refreshed facet totals reflect the removal | Let’s keep a regression for the turn-four change alongside this case. It should catch a change where we remove one tag at source and lose the expected result. | On the earlier fixture, repeat the turn-four check. Remove one filter. Prior ordering and selections recover. Then use the newer fixture to remove one tag at source and confirm that refreshed facet totals reflect the removal. |
| 10 | Both the earlier workflow and the turn-eight case pass | Make a facet example whose counts I can reconcile back to individual IDs. | Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — each tag counts it once, total hits follow the displayed union or intersection rule, and refreshed facet totals reflect the removal. |

### 27.8 Near-duplicate discovery

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help me distinguish editions and true copies in search results. | Index two byte-identical files and one edited copy. Exact and near matches are distinguishable. |
| 2 | Exact and near matches are distinguishable | Keep one representative per group. | Expand a result. All paths stay accessible. |
| 2 | If different editions collapse together | Show why they were grouped. | Compare a changed paragraph with a whitespace-only edit. |
| 3 | All paths stay accessible | Adjust similarity sensitivity. | Change the threshold. Borderline grouping changes visibly. |
| 4 | Borderline grouping changes visibly | Handle a document that belongs to two candidate clusters. | Inspect the choice. The overlap is explained. |
| 5 | The overlap is explained | Rebuild duplicate groups. | Compare stable identities and retained paths. |
| 6 | The turn-five check passes | Can I compare duplicates with reordered headers? | Index two copies with swapped header lines. Their similarity is inspectable. |
| 7 | Their similarity is inspectable | Help me add an unrelated short document. | Add an unrelated short document. It stays outside the candidate pair at the chosen threshold. |
| 7 | If the turn-six result differs | Can we trace what happens when we index two copies with swapped header lines? I expected this result — their similarity is inspectable. | Record the discrepancy and retry the same steps after the fix. Confirm that their similarity is inspectable. |
| 8 | It stays outside the candidate pair at the chosen threshold | Next I want to change the threshold. | Change the threshold. Borderline candidates move consistently. |
| 9 | Borderline candidates move consistently | Can we compare the turn-five example with what happens when we change the threshold? I want to be able to repeat both on the next build. | On the earlier fixture, repeat the turn-five check. Compare stable identities and retained paths. Then use the newer fixture to change the threshold and confirm that borderline candidates move consistently. |
| 10 | Both the earlier workflow and the turn-eight case pass | Give me a labeled pair on either side of the duplicate threshold. | Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — their similarity is inspectable, it stays outside the candidate pair at the chosen threshold, and borderline candidates move consistently. |

### 27.9 Index portability

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | I want to carry a searchable archive onto an offline field laptop. | Copy an index bundle to a fresh profile. Sample queries produce the same document IDs. |
| 2 | Sample queries produce the same document IDs | Include selected document previews. | Open offline. Bundled previews remain available. |
| 2 | If results point to old absolute paths | Show the archive root mapping. | Relocate the bundle and open a selected passage. |
| 3 | Bundled previews remain available | Check archive integrity. | Damage a disposable segment. The bad segment is identified. |
| 4 | The bad segment is identified | Update one portable snapshot. | Compare segment inventory. Unchanged content is reused. |
| 5 | Unchanged content is reused | Restore the previous snapshot. | Compare result ordering and hit offsets for saved queries. |
| 6 | The turn-five check passes | Can I move an index to a renamed corpus root? | Package an index with relative document paths. Paths can be rebound. |
| 7 | Paths can be rebound | Can we reopen at another root? | Reopen at another root. Hits resolve to the relocated files. |
| 7 | If the turn-six result differs | Can we trace what happens when we package an index with relative document paths? I expected this result — paths can be rebound. | Repeat the turn-six test from its starting state. Confirm that paths can be rebound. |
| 8 | Hits resolve to the relocated files | I’d also like to remove one file after moving. | Remove one file after moving. The missing hit is identifiable. |
| 9 | The missing hit is identifiable | Can we keep a regression case for what happens when we remove one file after moving? I’d like it exercised alongside the opening example. | On the earlier fixture, repeat the turn-one check. Copy an index bundle to a fresh profile. Sample queries produce the same document IDs. Then use the newer fixture to remove one file after moving and confirm that the missing hit is identifiable. |
| 10 | Both the earlier workflow and the turn-eight case pass | Package a relocatable index with one intentionally missing fixture document. | Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — paths can be rebound, hits resolve to the relocated files, and the missing hit is identifiable. |

### 27.10 Ranking evaluation

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help me tell whether a ranking change helps readers find the right material. | Judge three queries against labeled relevant files. Per-query positions are reproducible. |
| 2 | Per-query positions are reproducible | Compare two scoring profiles. | Run an identical corpus. Only the scoring rules differ. |
| 2 | If scores look better while the best hit vanishes | Show per-query rank changes. | Inspect a query with a deliberately demoted relevant hit. |
| 3 | Only the scoring rules differ | Separate navigational from broad queries. | Inspect grouped metrics. Distinct failure patterns stay visible. |
| 4 | Distinct failure patterns stay visible | Add a difficult phrase query. | Save its relevance labels. Later runs include it. |
| 5 | Later runs include it | Export a regression report. | Recompute one metric from ranked IDs and labels. |
| 6 | The turn-five check passes | Let me score a query with tied results. | Label two relevant documents. The evaluation lists both judgments. |
| 7 | The evaluation lists both judgments | Now I’d like to reverse a tied result pair. | Reverse a tied result pair. The scoring tie rule is visible. |
| 7 | If the turn-six result differs | Can we trace what happens when we label two relevant documents? I expected this result — the evaluation lists both judgments. | Capture the failing case, then repeat it once after the change. Confirm that the evaluation lists both judgments. |
| 8 | The scoring tie rule is visible | Now help me add an irrelevant result ahead of both. | Add an irrelevant result ahead of both. Rank-sensitive quality falls. |
| 9 | Rank-sensitive quality falls | Can we keep the turn-three example working when we add an irrelevant result ahead of both? Give me a repeatable check for both. | On the earlier fixture, repeat the turn-three check. Inspect grouped metrics. Distinct failure patterns stay visible. Then use the newer fixture to add an irrelevant result ahead of both and confirm that rank-sensitive quality falls. |
| 10 | Both the earlier workflow and the turn-eight case pass | Give me a judged result list showing the effect of one early irrelevant hit. | Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — the evaluation lists both judgments, the scoring tie rule is visible, and rank-sensitive quality falls. |

## 28. Translation workbench

A translator revises long manuals while preserving formatting tags, terminology, and approved translations.

**Engineering depth.** Segment alignment, translation memory, placeholder constraints, and source revisions can silently corrupt deliverables.

**Milestones** — [Segment and translate](#281-segment-and-translate) · [Glossary and terminology](#282-glossary-and-terminology) · [Translation memory](#283-translation-memory) · [Quality review](#284-quality-review) · [Revised source](#285-revised-source) · [Bilingual file interchange](#286-bilingual-file-interchange) · [Terminology extraction](#287-terminology-extraction) · [Batch concordance](#288-batch-concordance) · [Offline review reconciliation](#289-offline-review-reconciliation) · [Project planning and leverage](#2810-project-planning-and-leverage)

### 28.1 Segment and translate

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Put the source and my translation side by side without losing inline markup. | Translate a paragraph containing bold text and a numbered placeholder. Export and check markup nesting and placeholder identity. |
| 2 | If the opening check passes | Keep punctuation next to its inline tag. | Export and inspect a phrase spanning bold and plain text. |
| 2 | If a translated document loses a placeholder | Show which token disappeared on the way back to the file. | Round-trip a sentence with two numbered placeholders in reversed grammatical order. |
| 3 | Inline punctuation survives export | Let me split a segment where a sentence was misidentified. | Compare both source spans and reconstructed text. |
| 4 | A bad segment break can be corrected | Help me restore a missing placeholder. | Remove one numbered placeholder and verify the warning clears after repair. |
| 5 | Missing placeholders can be restored | Resume translation at the first unfinished segment. | Reopen and check approval and cursor position. |
| 6 | The turn-five check passes | Can I split a segment then change my mind? | Split one bilingual segment. Both halves keep source order. |
| 7 | Both halves keep source order | Now I’d like to translate only the second half. | Translate only the second half. The first stays unfinished. |
| 7 | If the turn-six result differs | Can we trace what happens when we split one bilingual segment? I expected this result — both halves keep source order. | Capture the failing case, then repeat it once after the change. Confirm that both halves keep source order. |
| 8 | The first stays unfinished | Now help me merge them again. | Merge them again. Translated text remains associated with its source span. |
| 9 | Translated text remains associated with its source span | Can we keep the turn-three example working when we merge them again? Give me a repeatable check for both. | On the earlier fixture, repeat the turn-three check. Compare both source spans and reconstructed text. Then use the newer fixture to merge them again and confirm that translated text remains associated with its source span. |
| 10 | Both the earlier workflow and the turn-eight case pass | Give the reviewer a segment history across the split and merge. | Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — both halves keep source order, the first stays unfinished, and translated text remains associated with its source span. |

### 28.2 Glossary and terminology

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help a team use the same words throughout a manual. | Enter an approved term, a forbidden variant and two matching source sentences. Compare the suggestion for each sentence and the warning on the forbidden form. |
| 2 | If the opening check passes | Show the term while I translate its sentence. | Inspect matches with and without punctuation. |
| 2 | If an approved term matches the middle of unrelated words | Expose the glossary’s matching boundaries. | Compare an exact term with a longer word containing it. |
| 3 | Glossary hits appear in context | Distinguish a product name from the ordinary word. | Add a case-sensitive glossary entry and compare occurrences. |
| 4 | Case distinguishes the intended sense | Let me justify a one-time exception. | Approve an exception and verify another occurrence still warns. |
| 5 | A local exception does not mute other findings | Share a glossary revision. | Reopen it in a second profile and compare term IDs and notes. |
| 6 | The turn-five check passes | Can a term have a forbidden translation? | Mark an outdated translation as forbidden. Its use raises a terminology issue. |
| 7 | Its use raises a terminology issue | What happens if we substitute the preferred term? | Substitute the preferred term. The issue clears. |
| 7 | If the turn-six result differs | Can we trace what happens when we mark an outdated translation as forbidden? I expected this result — its use raises a terminology issue. | Keep the original input and rerun the smallest failing step after the repair. Confirm that its use raises a terminology issue. |
| 8 | The issue clears | Can we leave the same word inside a protected code span? | Leave the same word inside a protected code span. Handling follows the project’s protection rule. |
| 9 | Handling follows the project’s protection rule | Let’s keep a regression for the turn-four change alongside this case. It should catch a change where we leave the same word inside a protected code span and lose the expected result. | On the earlier fixture, repeat the turn-four check. Approve an exception and verify another occurrence still warns. Then use the newer fixture to leave the same word inside a protected code span and confirm that handling follows the project’s protection rule. |
| 10 | Both the earlier workflow and the turn-eight case pass | Save a glossary check showing the preferred term in running text. | Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — its use raises a terminology issue, the issue clears, and handling follows the project’s protection rule. |

### 28.3 Translation memory

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | This manual repeats itself with tiny changes. Help me reuse approved wording. | Approve one segment, then compare an exact duplicate and a near match with a changed number. Verify provenance and the highlighted difference. |
| 2 | If the opening check passes | Show where an exact match originally came from. | Inspect source document and approval state. |
| 2 | If a near match looks approved automatically | Keep the changed number and approval decision visible. | Compare exact and altered-quantity segments in the approval queue. |
| 3 | The approved source can be traced | Highlight just the number that changed. | Compare a near match with an altered quantity. |
| 4 | A changed number stands out | Let me edit a proposal without rewriting its source entry. | Accept with changes and inspect the two records. |
| 5 | An edited proposal leaves its source entry intact | Resolve two approved translations of the same text. | Check selection and provenance after reopening. |
| 6 | The turn-five check passes | Can context distinguish matching sentences? | Reuse one source sentence in two contexts. Both translations are identifiable. |
| 7 | Both translations are identifiable | Help me choose the context-specific match. | Choose the context-specific match. Only the active segment changes. |
| 7 | If the turn-six result differs | Can we trace what happens when we reuse one source sentence in two contexts? I expected this result — both translations are identifiable. | Record the discrepancy and retry the same steps after the fix. Confirm that both translations are identifiable. |
| 8 | Only the active segment changes | Next I want to revisit the other context. | Revisit the other context. Its saved translation remains available. |
| 9 | Its saved translation remains available | Can we compare the turn-five example with what happens when we revisit the other context? I want to be able to repeat both on the next build. | On the earlier fixture, repeat the turn-five check. Check selection and provenance after reopening. Then use the newer fixture to revisit the other context and confirm that its saved translation remains available. |
| 10 | Both the earlier workflow and the turn-eight case pass | Show me both memory matches with enough context to choose correctly. | Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — both translations are identifiable, only the active segment changes, and its saved translation remains available. |

### 28.4 Quality review

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | I want a review pass that catches the mistakes readers notice. | Introduce a missing unit, unmatched tag and duplicated space in separate segments. Locate all three seeded findings and verify a clean neighboring segment has none. |
| 2 | If the opening check passes | Separate structural problems from style suggestions. | Inspect the severity and cause of each finding. |
| 2 | If the quality report flags the same issue twice | Link findings to the precise segment and rule. | Rerun checks twice on one misplaced unit and count findings. |
| 3 | Severity and cause are distinguishable | Jump to the exact token in a long segment. | Navigate from a finding and check the selected text. |
| 4 | A finding selects the right token | Record a reviewed exception for one finding. | Rerun checks and verify the other two remain open. |
| 5 | Exceptions remain scoped to one finding | Export the review report. | Compare segments, severities and exception notes with the live review. |
| 6 | The turn-five check passes | Can review ignore one intentional mismatch? | Waive a number warning on one segment. Its waiver records the segment. |
| 7 | Its waiver records the segment | Can we introduce the same mismatch elsewhere? | Introduce the same mismatch elsewhere. The new occurrence is flagged. |
| 7 | If the turn-six result differs | Can we trace what happens when we waive a number warning on one segment? I expected this result — its waiver records the segment. | Repeat the turn-six test from its starting state. Confirm that its waiver records the segment. |
| 8 | The new occurrence is flagged | I’d also like to edit the waived source. | Edit the waived source. Its earlier waiver can be reviewed. |
| 9 | Its earlier waiver can be reviewed | Can we keep a regression case for what happens when we edit the waived source? I’d like it exercised alongside the opening example. | On the earlier fixture, repeat the turn-one check. Introduce a missing unit, unmatched tag and duplicated space in separate segments. Locate all three seeded findings and verify a clean neighboring segment has none. Then use the newer fixture to edit the waived source and confirm that its earlier waiver can be reviewed. |
| 10 | Both the earlier workflow and the turn-eight case pass | Give me a QA report distinguishing the waived and new number issues. | Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — its waiver records the segment, the new occurrence is flagged, and its earlier waiver can be reviewed. |

### 28.5 Revised source

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | A new manual arrived halfway through. Show me what actually needs another pass. | Insert, split and edit three source segments. Check retained approvals, the review queue, and the rebuilt document’s order. |
| 2 | If the opening check passes | Keep approvals on unchanged paragraphs. | Insert a new paragraph before an approved one and verify its identity. |
| 2 | If unchanged translations get orphaned by an insertion | Compare segment identity across the two source revisions. | Insert a paragraph and inspect the next three translations. |
| 3 | Approvals survive a source insertion | Show where one source segment became two. | Inspect proposed alignments and approval requirements. |
| 4 | Split segments are flagged for review | Let me resolve ambiguous repeated sentences. | Check the chosen translation stays with its intended section. |
| 5 | Repeated wording can be aligned explicitly | Rebuild the revised manual. | Compare ordered text, inline tags, updated numbers and outstanding approvals. |
| 6 | The turn-five check passes | Let me identify a source split during revision. | Replace one sentence with two. The old translation remains traceable. |
| 7 | The old translation remains traceable | Now I’d like to translate the first new sentence. | Translate the first new sentence. The second remains independently pending. |
| 7 | If the turn-six result differs | Can we trace what happens when we replace one sentence with two? I expected this result — the old translation remains traceable. | Capture the failing case, then repeat it once after the change. Confirm that the old translation remains traceable. |
| 8 | The second remains independently pending | Now help me merge the source sentences again. | Merge the source sentences again. Conflicting translations are surfaced for review. |
| 9 | Conflicting translations are surfaced for review | Can we keep the turn-three example working when we merge the source sentences again? Give me a repeatable check for both. | On the earlier fixture, repeat the turn-three check. Inspect proposed alignments and approval requirements. Then use the newer fixture to merge the source sentences again and confirm that conflicting translations are surfaced for review. |
| 10 | Both the earlier workflow and the turn-eight case pass | Make a revision map between the old sentence and both new segments. | Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — the old translation remains traceable, the second remains independently pending, and conflicting translations are surfaced for review. |

### 28.6 Bilingual file interchange

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help a translator take a job into another desktop editor and bring it back. | Round-trip three tagged segments. Source, target and IDs survive. |
| 2 | Source, target and IDs survive | Preserve locked segments. | Edit the exchange copy. Protected content is reported or retained. |
| 2 | If returned translations map to the wrong rows | Match stable segment IDs. | Reorder the intermediate file and reimport. |
| 3 | Protected content is reported or retained | Carry review states. | Mark one fuzzy and one approved. Both states round-trip. |
| 4 | Both states round-trip | Flag unsupported inline elements. | Include a nested tag. The limitation points to its segment. |
| 5 | The limitation points to its segment | Rebuild the source-format document. | Compare paragraph order and placeholders independently. |
| 6 | The turn-five check passes | Can inline placeholders survive exchange? | Export a segment with two distinct placeholders. Both IDs appear. |
| 7 | Both IDs appear | What happens if we reorder the placeholders in translation? | Reorder the placeholders in translation. Reimport preserves their identities. |
| 7 | If the turn-six result differs | Can we trace what happens when we export a segment with two distinct placeholders? I expected this result — both IDs appear. | Keep the original input and rerun the smallest failing step after the repair. Confirm that both IDs appear. |
| 8 | Reimport preserves their identities | Can we drop one placeholder in a test copy? | Drop one placeholder in a test copy. Import flags the affected segment. |
| 9 | Import flags the affected segment | Let’s keep a regression for the turn-four change alongside this case. It should catch a change where we drop one placeholder in a test copy and lose the expected result. | On the earlier fixture, repeat the turn-four check. Include a nested tag. The limitation points to its segment. Then use the newer fixture to drop one placeholder in a test copy and confirm that import flags the affected segment. |
| 10 | Both the earlier workflow and the turn-eight case pass | Give me an interchange fixture where the two placeholders change order. | Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — both IDs appear, reimport preserves their identities, and import flags the affected segment. |

### 28.7 Terminology extraction

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help me discover recurring terms before beginning a technical translation. | Analyze a manual with planted terms. Repeated candidate phrases can be traced to occurrences. |
| 2 | Repeated candidate phrases can be traced to occurrences | Merge inflected forms. | Review candidate examples. Their original surfaces stay visible. |
| 2 | If boilerplate dominates | Show count and distribution across sections. | Compare a footer with a repeated technical term. |
| 3 | Their original surfaces stay visible | Exclude common phrases. | Add a stop entry. Unrelated candidates retain counts. |
| 4 | Unrelated candidates retain counts | Promote a candidate into a glossary. | Translate it in context. Its approved term is suggested. |
| 5 | Its approved term is suggested | Export the term list. | Compare entries, provenance and example sentences. |
| 6 | The turn-five check passes | Can I distinguish a term from a common fragment? | Extract repeated noun phrases from a tiny corpus. Source occurrences back each candidate. |
| 7 | Source occurrences back each candidate | Help me exclude one phrase. | Exclude one phrase. Its component words stay independently reviewable. |
| 7 | If the turn-six result differs | Can we trace what happens when we extract repeated noun phrases from a tiny corpus? I expected this result — source occurrences back each candidate. | Record the discrepancy and retry the same steps after the fix. Confirm that source occurrences back each candidate. |
| 8 | Its component words stay independently reviewable | Next I want to add a new source occurrence. | Add a new source occurrence. Its candidate frequency updates. |
| 9 | Its candidate frequency updates | Can we compare the turn-five example with what happens when we add a new source occurrence? I want to be able to repeat both on the next build. | On the earlier fixture, repeat the turn-five check. Compare entries, provenance and example sentences. Then use the newer fixture to add a new source occurrence and confirm that its candidate frequency updates. |
| 10 | Both the earlier workflow and the turn-eight case pass | Give the terminologist concordance lines backing the candidate count. | Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — source occurrences back each candidate, its component words stay independently reviewable, and its candidate frequency updates. |

### 28.8 Batch concordance

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Let me see how a phrase was translated across several past projects. | Search parallel archives. Each source match opens its paired target. |
| 2 | Each source match opens its paired target | Filter by client or subject. | Apply a project filter. Only eligible examples remain. |
| 2 | If a target comes from the next segment | Trace pair IDs through the result list. | Check repeated text with different translations. |
| 3 | Only eligible examples remain | Compare variants around a phrase. | Inspect adjacent context. Each example stays in its own document. |
| 4 | Each example stays in its own document | Pin a preferred precedent. | Reopen the current segment. The pinned source is reachable. |
| 5 | The pinned source is reachable | Share a concordance packet. | Verify quotations and project attribution after import. |
| 6 | The turn-five check passes | Let me search for an inflected term in context. | Query a stem across two files. Matching segments name their files. |
| 7 | Matching segments name their files | Can we restrict search to approved segments? | Restrict search to approved segments. Drafts disappear. |
| 7 | If the turn-six result differs | Can we trace what happens when we query a stem across two files? I expected this result — matching segments name their files. | Repeat the turn-six test from its starting state. Confirm that matching segments name their files. |
| 8 | Drafts disappear | I’d also like to open a result from the second file. | Open a result from the second file. Its surrounding segments belong to that file. |
| 9 | Its surrounding segments belong to that file | Can we keep a regression case for what happens when we open a result from the second file? I’d like it exercised alongside the opening example. | On the earlier fixture, repeat the turn-one check. Search parallel archives. Each source match opens its paired target. Then use the newer fixture to open a result from the second file and confirm that its surrounding segments belong to that file. |
| 10 | Both the earlier workflow and the turn-eight case pass | Save a concordance search that opens the second file in context. | Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — matching segments name their files, drafts disappear, and its surrounding segments belong to that file. |

### 28.9 Offline review reconciliation

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Two reviewers edited the same translation package. Help me combine their decisions. | Merge independent segment edits. Both approved revisions survive. |
| 2 | Both approved revisions survive | Inspect competing translations together. | Choose one target. The other remains in history. |
| 2 | If a reviewer’s approval masks changed wording | Bind approval to the reviewed text version. | Change one approved target then merge. |
| 3 | The other remains in history | Merge independent comments. | Reorder the segments. Each comment follows its source ID. |
| 4 | Each comment follows its source ID | Handle source text revised during review. | Inspect stale approvals. Changed segments return to review. |
| 5 | Changed segments return to review | Reimport the same review package. | Confirm no duplicate edits or comments. |
| 6 | The turn-five check passes | Can I accept a reviewer’s punctuation only? | Import independent punctuation and terminology edits. Both changes are identifiable. |
| 7 | Both changes are identifiable | Now I’d like to accept just punctuation. | Accept just punctuation. The term decision stays open. |
| 7 | If the turn-six result differs | Can we trace what happens when we import independent punctuation and terminology edits? I expected this result — both changes are identifiable. | Capture the failing case, then repeat it once after the change. Confirm that both changes are identifiable. |
| 8 | The term decision stays open | Now help me import the same review again. | Import the same review again. The accepted punctuation is not duplicated. |
| 9 | The accepted punctuation is not duplicated | Can we keep the turn-three example working when we import the same review again? Give me a repeatable check for both. | On the earlier fixture, repeat the turn-three check. Reorder the segments. Each comment follows its source ID. Then use the newer fixture to import the same review again and confirm that the accepted punctuation is not duplicated. |
| 10 | Both the earlier workflow and the turn-eight case pass | Show the punctuation decision beside the unresolved terminology edit. | Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — both changes are identifiable, the term decision stays open, and the accepted punctuation is not duplicated. |

### 28.10 Project planning and leverage

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help me estimate a translation job from the material already approved. | Analyze a small job against known memory. Exact, fuzzy and new segments have separate counts. |
| 2 | Exact, fuzzy and new segments have separate counts | Change the fuzzy threshold. | Compare both estimates. Borderline segments move predictably. |
| 2 | If repeats inflate the workload | Show first occurrences and repetitions. | Count repeated words on a hand-labeled fixture. |
| 3 | Borderline segments move predictably | Exclude nontranslatable content. | Lock a code block. Its word count is separated. |
| 4 | Its word count is separated | Update progress as approvals arrive. | Approve two segments. Outstanding work decreases by the expected amount. |
| 5 | Outstanding work decreases by the expected amount | Export an auditable estimate. | Recompute totals from the segment-level breakdown. |
| 6 | The turn-five check passes | Can I estimate a repeated segment only once? | Analyze a file containing identical segments. Repetitions are broken out. |
| 7 | Repetitions are broken out | What happens if we add an approved exact memory match? | Add an approved exact memory match. Its leverage category updates. |
| 7 | If the turn-six result differs | Can we trace what happens when we analyze a file containing identical segments? I expected this result — repetitions are broken out. | Keep the original input and rerun the smallest failing step after the repair. Confirm that repetitions are broken out. |
| 8 | Its leverage category updates | Can we remove that memory entry? | Remove that memory entry. The baseline counts return. |
| 9 | The baseline counts return | Let’s keep a regression for the turn-four change alongside this case. It should catch a change where we remove that memory entry and lose the expected result. | On the earlier fixture, repeat the turn-four check. Approve two segments. Outstanding work decreases by the expected amount. Then use the newer fixture to remove that memory entry and confirm that the baseline counts return. |
| 10 | Both the earlier workflow and the turn-eight case pass | Give me a leverage report that reconciles repetitions and exact matches. | Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — repetitions are broken out, its leverage category updates, and the baseline counts return. |

## 29. Diagram editor with automatic layout

An engineer maintains large diagrams whose labels and manually positioned regions survive automatic layout.

**Engineering depth.** Port constraints, orthogonal routing, nested groups, incremental layout, and stable identities affect readability.

**Milestones** — [Draw and connect](#291-draw-and-connect) · [Groups and reusable symbols](#292-groups-and-reusable-symbols) · [Automatic layout](#293-automatic-layout) · [Large-diagram navigation](#294-large-diagram-navigation) · [Round-trip and print](#295-round-trip-and-print) · [Swimlane diagrams](#296-swimlane-diagrams) · [Data-bound diagrams](#297-data-bound-diagrams) · [Graph analysis](#298-graph-analysis) · [Versioned diagram review](#299-versioned-diagram-review) · [Orthogonal bus routing](#2910-orthogonal-bus-routing)

### 29.1 Draw and connect

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | I need to rearrange a process diagram without losing what each arrow connects to. | Move two nodes that have similarly named ports. Verify endpoint identities and that arrows point the right way. |
| 2 | If the opening check passes | Let me move a node by its label. | Check incident endpoints and arrow directions. |
| 2 | If an arrow changes destination after a move | Keep its endpoint bound to the chosen node and port. | Move two identically labeled ports past each other and trace each edge. |
| 3 | Edges follow the moved node | Give two ports the same caption on different nodes. | Reconnect one edge and inspect actual port IDs. |
| 4 | Same-named ports remain distinguishable | Keep manual bends when I move a nearby node. | Compare bend coordinates on unrelated edges. |
| 5 | Unrelated manual bends survive the move | Undo a node deletion with several edges. | Verify restored endpoints and ordering. |
| 6 | The turn-five check passes | Can an arrow stay attached after a shape changes? | Replace a square with a longer rectangle. Its connector remains attached. |
| 7 | Its connector remains attached | What happens if we drag the target past the source? | Drag the target past the source. The arrowhead stays on the target. |
| 7 | If the turn-six result differs | Can we trace what happens when we replace a square with a longer rectangle? I expected this result — its connector remains attached. | Keep the original input and rerun the smallest failing step after the repair. Confirm that its connector remains attached. |
| 8 | The arrowhead stays on the target | Can we undo the shape change? | Undo the shape change. Original anchor positions return. |
| 9 | Original anchor positions return | Let’s keep a regression for the turn-four change alongside this case. It should catch a change where we undo the shape change and lose the expected result. | On the earlier fixture, repeat the turn-four check. Compare bend coordinates on unrelated edges. Then use the newer fixture to undo the shape change and confirm that original anchor positions return. |
| 10 | Both the earlier workflow and the turn-eight case pass | Show me a connection proof after moving the destination across the source. | Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — its connector remains attached, the arrowhead stays on the target, and original anchor positions return. |

### 29.2 Groups and reusable symbols

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help me organize a large diagram into pieces I can reuse. | Make a group with an internal connection and an exposed port. Collapse and expand the group and compare the outside edge and both internal endpoints. |
| 2 | If the opening check passes | Collapse a group without losing its outside edges. | Expand and compare endpoints. |
| 2 | If collapsing a group loses its links | Show how outside ports map to collapsed and expanded nodes. | Collapse and expand a nested group twice and compare endpoints. |
| 3 | Collapsing the group preserves its links | Edit a symbol shared by two instances. | Check both shapes and their independent positions. |
| 4 | Shared symbols update their instances | Detach just one symbol instance. | Change the detached shape and inspect the original. |
| 5 | The detached instance is independently editable | Copy a nested group between diagrams. | Check internal IDs, exposed ports and source links. |
| 6 | The turn-five check passes | Can one symbol instance override a label? | Label two instances differently. Both retain the symbol geometry. |
| 7 | Both retain the symbol geometry | Help me edit the master outline. | Edit the master outline. Both outlines update. |
| 7 | If the turn-six result differs | Can we trace what happens when we label two instances differently? I expected this result — both retain the symbol geometry. | Record the discrepancy and retry the same steps after the fix. Confirm that both retain the symbol geometry. |
| 8 | Both outlines update | Next I want to reset one local label. | Reset one local label. Only that instance returns to the master label. |
| 9 | Only that instance returns to the master label | Can we compare the turn-five example with what happens when we reset one local label? I want to be able to repeat both on the next build. | On the earlier fixture, repeat the turn-five check. Check internal IDs, exposed ports and source links. Then use the newer fixture to reset one local label and confirm that only that instance returns to the master label. |
| 10 | Both the earlier workflow and the turn-eight case pass | Give me a symbol sheet distinguishing local labels from shared geometry. | Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — both retain the symbol geometry, both outlines update, and only that instance returns to the master label. |

### 29.3 Automatic layout

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Untangle this crowded group while leaving the rest of the drawing where I put it. | Pin two nodes and lay out a nested group. Compare pinned coordinates, crossings, and edges routed through unrelated nodes. |
| 2 | If the opening check passes | Route around a pinned obstacle. | Check edge intersections and pinned coordinates. |
| 2 | If auto-layout shifts locked nodes | Limit the solve to movable parts of the selected group. | Compare world coordinates of pinned and outside nodes. |
| 3 | Routes avoid pinned obstacles | Keep ports on their assigned sides. | Lay out a loop and inspect each attachment. |
| 4 | Ports stay on their assigned sides | Show me what the layout changed before I commit. | Compare proposed and original positions, then cancel. |
| 5 | You can inspect a proposed layout before committing | Undo a local layout without moving other groups. | Compare node positions and bend points outside the selection. |
| 6 | The turn-five check passes | Can I pin a node during layout? | Lock one node and run layout. Its coordinates stay fixed. |
| 7 | Its coordinates stay fixed | Can we add a disconnected cluster? | Add a disconnected cluster. The pinned node still stays put. |
| 7 | If the turn-six result differs | Can we trace what happens when we lock one node and run layout? I expected this result — its coordinates stay fixed. | Repeat the turn-six test from its starting state. Confirm that its coordinates stay fixed. |
| 8 | The pinned node still stays put | I’d also like to unpin and rerun. | Unpin and rerun. The node becomes eligible for movement. |
| 9 | The node becomes eligible for movement | Can we keep a regression case for what happens when we unpin and rerun? I’d like it exercised alongside the opening example. | On the earlier fixture, repeat the turn-one check. Pin two nodes and lay out a nested group. Compare pinned coordinates, crossings, and edges routed through unrelated nodes. Then use the newer fixture to unpin and rerun and confirm that the node becomes eligible for movement. |
| 10 | Both the earlier workflow and the turn-eight case pass | Save the pinned-node layout with its reference position visible. | Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — its coordinates stay fixed, the pinned node still stays put, and the node becomes eligible for movement. |

### 29.4 Large-diagram navigation

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help me find my way through a diagram I didn’t draw. | Locate an identically named step inside one of two subsystems. Inspect the selected node’s full group path when it opens. |
| 2 | If the opening check passes | Follow an edge into a collapsed subsystem. | Check the opened node and return path. |
| 2 | If navigation opens the wrong matching name | Show the group path for each candidate. | Navigate to identical names in different collapsed subsystems. |
| 3 | Following a link opens the right group | Keep a bookmark on an important branch. | Move the group and revisit the bookmarked node. |
| 4 | A bookmarked node survives a move | Show only paths between two selected steps. | Compare highlighted membership with a hand-traced graph. |
| 5 | The two-node path can be isolated | Bring the surrounding context back. | Clear the focus and inspect the previous zoom and selection. |
| 6 | The turn-five check passes | Let me return to a crowded corner. | Bookmark a zoomed selection. Its object and viewport are recorded. |
| 7 | Its object and viewport are recorded | Now I’d like to rename the selected node. | Rename the selected node. The bookmark still finds it. |
| 7 | If the turn-six result differs | Can we trace what happens when we bookmark a zoomed selection? I expected this result — its object and viewport are recorded. | Capture the failing case, then repeat it once after the change. Confirm that its object and viewport are recorded. |
| 8 | The bookmark still finds it | Now help me delete the node in a copy. | Delete the node in a copy. The missing bookmark target is identified. |
| 9 | The missing bookmark target is identified | Can we keep the turn-three example working when we delete the node in a copy? Give me a repeatable check for both. | On the earlier fixture, repeat the turn-three check. Move the group and revisit the bookmarked node. Then use the newer fixture to delete the node in a copy and confirm that the missing bookmark target is identified. |
| 10 | Both the earlier workflow and the turn-eight case pass | Let me share a view centered on the renamed node. | Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — its object and viewport are recorded, the bookmark still finds it, and the missing bookmark target is identified. |

### 29.5 Round-trip and print

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Give my teammate an editable diagram and a clean printable version. | Reopen the source and inspect a vector export independently. Match labels, edge direction, group bounds, and text extents at print scale. |
| 2 | If the opening check passes | Give a reviewer a readable poster across several sheets. | Check scale and registration on a tiled proof. |
| 2 | If the vector export clips a label | Include the actual text extent when calculating bounds. | Render long labels near every page edge in another viewer. |
| 3 | The tiled proof assembles correctly | Keep arrows visible at a clipped page boundary. | Inspect outgoing connectors and continuation labels. |
| 4 | Cross-page arrows remain identifiable | Warn about a missing typeface before export. | Open in a clean profile and compare measured labels. |
| 5 | Font substitutions are visible before export | Reimport the editable source after review. | Match IDs, group hierarchy, port directions and manual bends. |
| 6 | The turn-five check passes | Can an off-page connector survive exchange? | Link shapes on separate sheets. Both ends identify their destinations. |
| 7 | Both ends identify their destinations | What happens if we reorder the sheets? | Reorder the sheets. The link still resolves. |
| 7 | If the turn-six result differs | Can we trace what happens when we link shapes on separate sheets? I expected this result — both ends identify their destinations. | Keep the original input and rerun the smallest failing step after the repair. Confirm that both ends identify their destinations. |
| 8 | The link still resolves | Can we print the sheets? | Print the sheets. References match the new printed page order. |
| 9 | References match the new printed page order | Let’s keep a regression for the turn-four change alongside this case. It should catch a change where we print the sheets and lose the expected result. | On the earlier fixture, repeat the turn-four check. Open in a clean profile and compare measured labels. Then use the newer fixture to print the sheets and confirm that references match the new printed page order. |
| 10 | Both the earlier workflow and the turn-eight case pass | Give the printer both sheets with matching off-page references. | Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — both ends identify their destinations, the link still resolves, and references match the new printed page order. |

### 29.6 Swimlane diagrams

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help me describe a workflow that moves between teams. | Place nodes in two lanes. Each node has one identifiable owner. |
| 2 | Each node has one identifiable owner | Resize a lane around its tasks. | Compare neighboring lanes. Their ownership stays intact. |
| 2 | If moving a lane leaves its tasks behind | Show lane membership separately from coordinates. | Move a lane with one internal and one crossing edge. |
| 3 | Their ownership stays intact | Move a task to a different team. | Inspect its crossing edges. Endpoint IDs remain stable. |
| 4 | Endpoint IDs remain stable | Collapse a whole phase. | Expand it again. Ordering and labels return. |
| 5 | Ordering and labels return | Export a lane diagram. | Inspect titles, crossing arrows and group bounds. |
| 6 | The turn-five check passes | Let me move a task across lanes. | Drag one task to another lane. Its lane membership changes. |
| 7 | Its lane membership changes | Help me move the destination lane. | Move the destination lane. The task moves with it. |
| 7 | If the turn-six result differs | Can we trace what happens when we drag one task to another lane? I expected this result — its lane membership changes. | Record the discrepancy and retry the same steps after the fix. Confirm that its lane membership changes. |
| 8 | The task moves with it | Next I want to undo the transfer. | Undo the transfer. The original lane owns it again. |
| 9 | The original lane owns it again | Can we compare the turn-five example with what happens when we undo the transfer? I want to be able to repeat both on the next build. | On the earlier fixture, repeat the turn-five check. Inspect titles, crossing arrows and group bounds. Then use the newer fixture to undo the transfer and confirm that the original lane owns it again. |
| 10 | Both the earlier workflow and the turn-eight case pass | Show the lane membership of the transferred task before and after undo. | Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — its lane membership changes, the task moves with it, and the original lane owns it again. |

### 29.7 Data-bound diagrams

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | I want the drawing to reflect a changing local inventory. | Import a three-record table. Each record creates the intended labeled node. |
| 2 | Each record creates the intended labeled node | Map a numeric status to color. | Change the value. Only matching nodes restyle. |
| 2 | If updating a label creates a duplicate | Use a stable record key. | Rename one item and compare node IDs. |
| 3 | Only matching nodes restyle | Handle a removed record. | Preview refresh. Manual notes remain recoverable. |
| 4 | Manual notes remain recoverable | Keep hand-positioned nodes fixed. | Refresh the data. Selected coordinates remain unchanged. |
| 5 | Selected coordinates remain unchanged | Reopen without the data source. | Distinguish cached records from a fresh import. |
| 6 | The turn-five check passes | Can a renamed data key preserve a shape? | Bind a stable row ID to one shape. Its label reflects the row. |
| 7 | Its label reflects the row | Can we edit only the display name? | Edit only the display name. The same shape updates. |
| 7 | If the turn-six result differs | Can we trace what happens when we bind a stable row ID to one shape? I expected this result — its label reflects the row. | Repeat the turn-six test from its starting state. Confirm that its label reflects the row. |
| 8 | The same shape updates | I’d also like to remove its data row. | Remove its data row. The missing binding is identifiable. |
| 9 | The missing binding is identifiable | Can we keep a regression case for what happens when we remove its data row? I’d like it exercised alongside the opening example. | On the earlier fixture, repeat the turn-one check. Import a three-record table. Each record creates the intended labeled node. Then use the newer fixture to remove its data row and confirm that the missing binding is identifiable. |
| 10 | Both the earlier workflow and the turn-eight case pass | Give me a binding report that names the missing data row. | Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — its label reflects the row, the same shape updates, and the missing binding is identifiable. |

### 29.8 Graph analysis

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help me find bottlenecks and loops in a diagram somebody else drew. | Analyze a graph with one directed cycle. Its members are identified. |
| 2 | Its members are identified | Show unreachable steps. | Choose a starting node. A disconnected component stays marked. |
| 2 | If a loop disappears when nodes are grouped | Trace logical edges beneath group boundaries. | Compare results before and after collapsing a group. |
| 3 | A disconnected component stays marked | Find the shortest connection. | Compare two known paths. The reported path uses the chosen weight. |
| 4 | The reported path uses the chosen weight | Explain a bottleneck score. | Remove one bridge edge. The ranking change can be traced. |
| 5 | The ranking change can be traced | Save an analysis overlay. | Reopen and verify the underlying document is still editable. |
| 6 | The turn-five check passes | Can I explain why a node is unreachable? | Isolate one component. Its nodes are absent from a source traversal. |
| 7 | Its nodes are absent from a source traversal | Now I’d like to add one directed bridge. | Add one directed bridge. Downstream nodes become reachable. |
| 7 | If the turn-six result differs | Can we trace what happens when we isolate one component? I expected this result — its nodes are absent from a source traversal. | Capture the failing case, then repeat it once after the change. Confirm that its nodes are absent from a source traversal. |
| 8 | Downstream nodes become reachable | Now help me reverse the bridge. | Reverse the bridge. Reachability changes with direction. |
| 9 | Reachability changes with direction | Can we keep the turn-three example working when we reverse the bridge? Give me a repeatable check for both. | On the earlier fixture, repeat the turn-three check. Compare two known paths. The reported path uses the chosen weight. Then use the newer fixture to reverse the bridge and confirm that reachability changes with direction. |
| 10 | Both the earlier workflow and the turn-eight case pass | Give me a directed traversal showing which nodes depend on the bridge. | Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — its nodes are absent from a source traversal, downstream nodes become reachable, and reachability changes with direction. |

### 29.9 Versioned diagram review

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help teammates discuss the exact changes in a complex map. | Compare revisions with a moved node and changed edge. Geometry and topology changes are distinguished. |
| 2 | Geometry and topology changes are distinguished | Attach feedback to an edge. | Reroute it. Its comment stays on the same logical edge. |
| 2 | If everything looks changed after layout | Match stable node and port IDs. | Compare identical topology at different coordinates. |
| 3 | Its comment stays on the same logical edge | Approve a subset of edits. | Merge into a copy. Unapproved changes remain pending. |
| 4 | Unapproved changes remain pending | Surface two conflicting rewires. | Inspect both endpoint pairs. Neither is silently discarded. |
| 5 | Neither is silently discarded | Export a review record. | Match issue IDs and revisions to the final drawing. |
| 6 | The turn-five check passes | Can two comments survive a shape move? | Annotate one object in two revisions. Both comments retain their anchor. |
| 7 | Both comments retain their anchor | What happens if we accept only the position change? | Accept only the position change. Text comments remain reviewable. |
| 7 | If the turn-six result differs | Can we trace what happens when we annotate one object in two revisions? I expected this result — both comments retain their anchor. | Keep the original input and rerun the smallest failing step after the repair. Confirm that both comments retain their anchor. |
| 8 | Text comments remain reviewable | Can we reopen the merged diagram? | Reopen the merged diagram. The comments point to the moved shape. |
| 9 | The comments point to the moved shape | Let’s keep a regression for the turn-four change alongside this case. It should catch a change where we reopen the merged diagram and lose the expected result. | On the earlier fixture, repeat the turn-four check. Inspect both endpoint pairs. Neither is silently discarded. Then use the newer fixture to reopen the merged diagram and confirm that the comments point to the moved shape. |
| 10 | Both the earlier workflow and the turn-eight case pass | Prepare a review drawing with both comments anchored to the moved object. | Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — both comments retain their anchor, text comments remain reviewable, and the comments point to the moved shape. |

### 29.10 Orthogonal bus routing

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help me show several related connections without a tangle of parallel arrows. | Bundle three labeled edges. Each can be traced from source to destination. |
| 2 | Each can be traced from source to destination | Keep a manual trunk waypoint. | Move an endpoint. The trunk respects its pinned point. |
| 2 | If the bundle hides which edge branches | Highlight one logical route. | Follow a member through the shared trunk. |
| 3 | The trunk respects its pinned point | Separate two bundles at a crossing. | Inspect the bridge symbol. Connectivity remains unchanged. |
| 4 | Connectivity remains unchanged | Split a member out of the bundle. | Compare route count. Other members retain their endpoints. |
| 5 | Other members retain their endpoints | Print at a reduced scale. | Trace all three connections using labels and branching marks. |
| 6 | The turn-five check passes | Let me branch wires off a shared bus. | Route three signals on a common spine. Each branch remains labeled. |
| 7 | Each branch remains labeled | Help me reorder two branch labels. | Reorder two branch labels. Connectivity follows signal identity. |
| 7 | If the turn-six result differs | Can we trace what happens when we route three signals on a common spine? I expected this result — each branch remains labeled. | Record the discrepancy and retry the same steps after the fix. Confirm that each branch remains labeled. |
| 8 | Connectivity follows signal identity | Next I want to move the spine sideways. | Move the spine sideways. All three taps stay connected. |
| 9 | All three taps stay connected | Can we compare the turn-five example with what happens when we move the spine sideways? I want to be able to repeat both on the next build. | On the earlier fixture, repeat the turn-five check. Trace all three connections using labels and branching marks. Then use the newer fixture to move the spine sideways and confirm that all three taps stay connected. |
| 10 | Both the earlier workflow and the turn-eight case pass | Give me a connectivity list for the three relocated bus taps. | Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — each branch remains labeled, connectivity follows signal identity, and all three taps stay connected. |

## 30. Genealogy research database

A family historian reconciles conflicting sources while preserving evidence for competing claims.

**Engineering depth.** Identity merges, uncertain dates, multiple parent relationships, citation lineage, and interchange make simple trees inadequate.

**Milestones** — [Evidence-backed people](#301-evidence-backed-people) · [Relationships and timelines](#302-relationships-and-timelines) · [Merge and undo](#303-merge-and-undo) · [Source archive](#304-source-archive) · [Exchange and audit](#305-exchange-and-audit) · [Historical place authorities](#306-historical-place-authorities) · [Research task planning](#307-research-task-planning) · [Record linkage](#308-record-linkage) · [Kinship queries](#309-kinship-queries) · [Narrative publication](#3010-narrative-publication)

### 30.1 Evidence-backed people

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | These two records might describe the same person. Help me keep the evidence straight. | Enter two people sharing a name but with different birth claims. Trace each claim to its own source. |
| 2 | If the opening check passes | Keep alternate spellings attached to one record. | Search by both spellings and compare the person ID. |
| 2 | If two same-named people became one entry | Keep identity separate from display spelling. | Open both records and follow their distinct source citations. |
| 3 | Alternate spellings find one identity | Let two sources disagree about a birth date. | Inspect both claims and source citations. |
| 4 | Competing dates remain distinct claims | Show me the original transcription beside a normalized value. | Compare the source phrase with its searchable date. |
| 5 | A transcription can be compared to its normalized date | Reopen a record with an uncertain year. | Verify uncertainty and both sources survived. |
| 6 | The turn-five check passes | Can two people share a name and birth year? | Enter two people with separate source records. Their identities remain distinct. |
| 7 | Their identities remain distinct | Help me attach a census record to the second. | Attach a census record to the second. Only that person gains the citation. |
| 7 | If the turn-six result differs | Can we trace what happens when we enter two people with separate source records? I expected this result — their identities remain distinct. | Record the discrepancy and retry the same steps after the fix. Confirm that their identities remain distinct. |
| 8 | Only that person gains the citation | Next I want to rename the first person. | Rename the first person. The second person’s evidence stays linked. |
| 9 | The second person’s evidence stays linked | Can we compare the turn-five example with what happens when we rename the first person? I want to be able to repeat both on the next build. | On the earlier fixture, repeat the turn-five check. Verify uncertainty and both sources survived. Then use the newer fixture to rename the first person and confirm that the second person’s evidence stays linked. |
| 10 | Both the earlier workflow and the turn-eight case pass | Give me two short evidence cards that distinguish these namesakes. | Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — their identities remain distinct, only that person gains the citation, and the second person’s evidence stays linked. |

### 30.2 Relationships and timelines

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | I want to see a family’s story even when dates and parentage are uncertain. | Add a biological and adoptive relationship with different events. Follow both relationships to the intended adults and check their distinct event types and dates. |
| 2 | If the opening check passes | Show each relationship in its own context. | Traverse both parents and inspect relationship types. |
| 2 | If an adoption appears as a birth relationship | Carry the relationship type into the timeline and family view. | Follow both parent links and compare the stated type. |
| 3 | Both parentage types remain clear | Put an approximate event on the timeline. | Compare its displayed range with an exact date. |
| 4 | Uncertain events show a range | Flag an implausible event without deleting it. | Enter an event predating a parent’s birth and inspect its sources. |
| 5 | Questionable events retain their source evidence | Follow a family through a remarriage. | Verify spouses, children and household dates on the timeline. |
| 6 | The turn-five check passes | Can uncertain dates appear on the timeline? | Record a birth as a date range. Uncertainty is visible. |
| 7 | Uncertainty is visible | Can we add an event entirely before the range? | Add an event entirely before the range. Ordering is unambiguous. |
| 7 | If the turn-six result differs | Can we trace what happens when we record a birth as a date range? I expected this result — uncertainty is visible. | Repeat the turn-six test from its starting state. Confirm that uncertainty is visible. |
| 8 | Ordering is unambiguous | I’d also like to add an overlapping event. | Add an overlapping event. The view preserves the uncertainty. |
| 9 | The view preserves the uncertainty | Can we keep a regression case for what happens when we add an overlapping event? I’d like it exercised alongside the opening example. | On the earlier fixture, repeat the turn-one check. Add a biological and adoptive relationship with different events. Follow both relationships to the intended adults and check their distinct event types and dates. Then use the newer fixture to add an overlapping event and confirm that the view preserves the uncertainty. |
| 10 | Both the earlier workflow and the turn-eight case pass | Give me a timeline that leaves the overlapping dates visibly uncertain. | Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — uncertainty is visible, ordering is unambiguous, and the view preserves the uncertainty. |

### 30.3 Merge and undo

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | I want to try a merge without losing the disagreement between records. | Merge the two people, preserve both claims, and undo. Check relationship counts, source links, and original IDs. |
| 2 | If the opening check passes | Preview what a merge will combine. | Inspect duplicate and distinct sources before committing. |
| 2 | If a merge discards a competing birth date | Keep both claims and their evidence until I choose. | Merge, inspect both citations and undo to the two original people. |
| 3 | The merge preview preserves distinct sources | Keep a disputed parent link during a merge. | Check both claims remain attributable. |
| 4 | Disputed relationships retain attribution | Help me split two people I merged too early. | Reassign a citation and verify the correct person retains it. |
| 5 | A citation can be reassigned on split | Undo and compare the two original records. | Check stable IDs, dates and relationship counts. |
| 6 | The turn-five check passes | Let me preview a merge with conflicting facts. | Merge two candidate records in preview. Both birth claims remain inspectable. |
| 7 | Both birth claims remain inspectable | Now I’d like to keep both claims with their citations. | Keep both claims with their citations. Each retains its provenance. |
| 7 | If the turn-six result differs | Can we trace what happens when we merge two candidate records in preview? I expected this result — both birth claims remain inspectable. | Capture the failing case, then repeat it once after the change. Confirm that both birth claims remain inspectable. |
| 8 | Each retains its provenance | Now help me undo the completed merge. | Undo the completed merge. Both original people and links return. |
| 9 | Both original people and links return | Can we keep the turn-three example working when we undo the completed merge? Give me a repeatable check for both. | On the earlier fixture, repeat the turn-three check. Check both claims remain attributable. Then use the newer fixture to undo the completed merge and confirm that both original people and links return. |
| 10 | Both the earlier workflow and the turn-eight case pass | Show what happens to both conflicting birth citations through merge and undo. | Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — both birth claims remain inspectable, each retains its provenance, and both original people and links return. |

### 30.4 Source archive

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | I want to trace every conclusion back to the exact place in my records. | Link two claims to different regions of one scanned page. Open each citation from its claim and verify it highlights the corresponding region. |
| 2 | If the opening check passes | Highlight the cited region on the original scan. | Follow both links and inspect coordinates. |
| 2 | If a citation points at the wrong scanned region | Show the image version and coordinates it references. | Follow two distinct source regions before and after replacing a scan. |
| 3 | Both citations locate their source regions | Replace a low-quality image without losing its citations. | Check the mapped region or a visible relinking request. |
| 4 | A replacement scan can be reconciled | Keep transcript edits separate from the original image. | Revise a transcription and compare the file hash. |
| 5 | Transcription edits preserve the image | Find claims whose source is missing. | Move one scan and verify only its dependents report a missing source. |
| 6 | The turn-five check passes | Can one archive image support two claims? | Cite two regions on one scan. Each claim opens its own region. |
| 7 | Each claim opens its own region | What happens if we rename the scan? | Rename the scan. Region links remain resolvable. |
| 7 | If the turn-six result differs | Can we trace what happens when we cite two regions on one scan? I expected this result — each claim opens its own region. | Keep the original input and rerun the smallest failing step after the repair. Confirm that each claim opens its own region. |
| 8 | Region links remain resolvable | Can we replace it with a differently sized copy? | Replace it with a differently sized copy. Any invalid regions are identifiable. |
| 9 | Any invalid regions are identifiable | Let’s keep a regression for the turn-four change alongside this case. It should catch a change where we replace it with a differently sized copy and lose the expected result. | On the earlier fixture, repeat the turn-four check. Revise a transcription and compare the file hash. Then use the newer fixture to replace it with a differently sized copy and confirm that any invalid regions are identifiable. |
| 10 | Both the earlier workflow and the turn-eight case pass | Make an archive reference that opens each claim’s exact scan region. | Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — each claim opens its own region, region links remain resolvable, and any invalid regions are identifiable. |

### 30.5 Exchange and audit

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Share one branch of the family with another researcher. | Export and reimport a chosen branch, including adoption and an approximate date. Verify supported relationships and explicit reporting of any lossy fields. |
| 2 | If the opening check passes | Choose which branch and living-person details to share. | Inspect the exported subset against the selection. |
| 2 | If a shared branch drops approximate dates | Show which dates the target format could represent. | Reimport an exact date, a range and an approximate year and compare. |
| 3 | The exported branch has the intended members | Preserve unknown dates during interchange. | Compare an empty date, a range and an approximate year. |
| 4 | Uncertain dates survive the round trip | Tell me which fields the destination cannot represent. | Inspect a deliberately unsupported custom field. |
| 5 | Interchange losses are identified | Import into a clean database and follow the evidence. | Compare source links, relationship types and the chosen branch boundaries. |
| 6 | The turn-five check passes | Can I round-trip an approximate date? | Export an approximate birth year. The uncertainty marker survives reimport. |
| 7 | The uncertainty marker survives reimport | Help me include an unsourced note. | Include an unsourced note. It stays separate from citations. |
| 7 | If the turn-six result differs | Can we trace what happens when we export an approximate birth year? I expected this result — the uncertainty marker survives reimport. | Record the discrepancy and retry the same steps after the fix. Confirm that the uncertainty marker survives reimport. |
| 8 | It stays separate from citations | Next I want to export a second time. | Export a second time. Person count and uncertainty markers remain stable. |
| 9 | Person count and uncertainty markers remain stable | Can we compare the turn-five example with what happens when we export a second time? I want to be able to repeat both on the next build. | On the earlier fixture, repeat the turn-five check. Compare source links, relationship types and the chosen branch boundaries. Then use the newer fixture to export a second time and confirm that person count and uncertainty markers remain stable. |
| 10 | Both the earlier workflow and the turn-eight case pass | Give me an exchange sample that preserves the approximate birth year. | Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — the uncertainty marker survives reimport, it stays separate from citations, and person count and uncertainty markers remain stable. |

### 30.6 Historical place authorities

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help me distinguish places that shared a name or changed jurisdiction. | Enter two identically named towns. Events retain distinct place identities. |
| 2 | Events retain distinct place identities | Add a former spelling. | Search both names. They resolve to one selected place. |
| 2 | If a historic event uses the modern county | Show jurisdiction by date. | Query the same place before and after its boundary change. |
| 3 | They resolve to one selected place | Record an uncertain location. | Attach a bounded area. Precision stays visible. |
| 4 | Precision stays visible | Merge duplicate place records. | Inspect existing citations. Each keeps its source wording. |
| 5 | Each keeps its source wording | Export a dated gazetteer. | Check names, dates and identifiers against the fixture. |
| 6 | The turn-five check passes | Can a place change jurisdictions? | Give a town two dated parent regions. Each period shows the relevant parent. |
| 7 | Each period shows the relevant parent | Can we date an event on the transition? | Date an event on the transition. Boundary handling is visible. |
| 7 | If the turn-six result differs | Can we trace what happens when we give a town two dated parent regions? I expected this result — each period shows the relevant parent. | Repeat the turn-six test from its starting state. Confirm that each period shows the relevant parent. |
| 8 | Boundary handling is visible | I’d also like to search an obsolete place name. | Search an obsolete place name. The historical venue remains discoverable. |
| 9 | The historical venue remains discoverable | Can we keep a regression case for what happens when we search an obsolete place name? I’d like it exercised alongside the opening example. | On the earlier fixture, repeat the turn-one check. Enter two identically named towns. Events retain distinct place identities. Then use the newer fixture to search an obsolete place name and confirm that the historical venue remains discoverable. |
| 10 | Both the earlier workflow and the turn-eight case pass | Give me an event summary under each of the town’s historic jurisdictions. | Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — each period shows the relevant parent, boundary handling is visible, and the historical venue remains discoverable. |

### 30.7 Research task planning

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help me decide what evidence would resolve a disputed relationship. | Attach a question to two competing claims. Both claims remain visible in the task. |
| 2 | Both claims remain visible in the task | Record a negative search. | Enter repository and date range. Its limits remain visible. |
| 2 | If completing a task marks a claim proven | Separate research status from evidence. | Close the task and inspect both confidence assessments. |
| 3 | Its limits remain visible | Assign a follow-up source. | Reorder tasks. The citation stays attached. |
| 4 | The citation stays attached | Reopen a question after new evidence. | Compare task history. Earlier findings remain accessible. |
| 5 | Earlier findings remain accessible | Share a research log. | Trace each action to its people, sources and dates. |
| 6 | The turn-five check passes | Let me track two competing research hypotheses. | Attach separate tasks to one question. Both retain their supporting evidence. |
| 7 | Both retain their supporting evidence | Now I’d like to close one task as inconclusive. | Close one task as inconclusive. The other stays open. |
| 7 | If the turn-six result differs | Can we trace what happens when we attach separate tasks to one question? I expected this result — both retain their supporting evidence. | Capture the failing case, then repeat it once after the change. Confirm that both retain their supporting evidence. |
| 8 | The other stays open | Now help me add a new citation. | Add a new citation. It can be linked to the relevant hypothesis. |
| 9 | It can be linked to the relevant hypothesis | Can we keep the turn-three example working when we add a new citation? Give me a repeatable check for both. | On the earlier fixture, repeat the turn-three check. Reorder tasks. The citation stays attached. Then use the newer fixture to add a new citation and confirm that it can be linked to the relevant hypothesis. |
| 10 | Both the earlier workflow and the turn-eight case pass | Give me a research log separating the open hypothesis from the inconclusive one. | Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — both retain their supporting evidence, the other stays open, and it can be linked to the relevant hypothesis. |

### 30.8 Record linkage

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help me find plausible matches across two historical registers. | Match a known pair with a spelling variation. Reasons for the suggestion are visible. |
| 2 | Reasons for the suggestion are visible | Adjust an uncertain birth-year window. | Review candidate changes. Excluded pairs have an explanation. |
| 2 | If people with common surnames dominate | Show each field’s contribution. | Compare similar names with incompatible dates or locations. |
| 3 | Excluded pairs have an explanation | Reject one plausible match. | Rerun linkage. The rejection persists without merging records. |
| 4 | The rejection persists without merging records | Preserve ambiguous alternatives. | Inspect a two-candidate case. Neither becomes a confirmed identity automatically. |
| 5 | Neither becomes a confirmed identity automatically | Export reviewed matches. | Compare decisions, source IDs and unreviewed pairs. |
| 6 | The turn-five check passes | Can a near match stay explicitly rejected? | Reject two similar census records as a pair. The decision is recorded. |
| 7 | The decision is recorded | What happens if we rerun matching unchanged? | Rerun matching unchanged. The pair stays resolved. |
| 7 | If the turn-six result differs | Can we trace what happens when we reject two similar census records as a pair? I expected this result — the decision is recorded. | Keep the original input and rerun the smallest failing step after the repair. Confirm that the decision is recorded. |
| 8 | The pair stays resolved | Can we revise a material fact? | Revise a material fact. The earlier decision and new evidence are distinguishable. |
| 9 | The earlier decision and new evidence are distinguishable | Let’s keep a regression for the turn-four change alongside this case. It should catch a change where we revise a material fact and lose the expected result. | On the earlier fixture, repeat the turn-four check. Inspect a two-candidate case. Neither becomes a confirmed identity automatically. Then use the newer fixture to revise a material fact and confirm that the earlier decision and new evidence are distinguishable. |
| 10 | Both the earlier workflow and the turn-eight case pass | Show me why the rejected census pair came up for review again. | Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — the decision is recorded, the pair stays resolved, and the earlier decision and new evidence are distinguishable. |

### 30.9 Kinship queries

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help me explain how two people in this collection are connected. | Select two cousins in a synthetic family. A traceable path joins them. |
| 2 | A traceable path joins them | Include or exclude adoptive links. | Compare the two paths. Relationship types are explicit. |
| 2 | If the path loops through the same person | Show visited people and relationship edges. | Test a pedigree with a shared ancestor on two branches. |
| 3 | Relationship types are explicit | List multiple valid connections. | Inspect pedigree collapse. Shared ancestors remain distinct from duplicate people. |
| 4 | Shared ancestors remain distinct from duplicate people | Limit a query by known dates. | Compare uncertain cases. Ambiguity stays visible. |
| 5 | Ambiguity stays visible | Print a relationship explanation. | Verify every named step against the source records. |
| 6 | The turn-five check passes | Can kinship follow adoptive and biological links? | Query a child with both link types. Paths name their relationship types. |
| 7 | Paths name their relationship types | Help me restrict the query to adoptive links. | Restrict the query to adoptive links. Excluded paths disappear. |
| 7 | If the turn-six result differs | Can we trace what happens when we query a child with both link types? I expected this result — paths name their relationship types. | Record the discrepancy and retry the same steps after the fix. Confirm that paths name their relationship types. |
| 8 | Excluded paths disappear | Next I want to reverse the query endpoints. | Reverse the query endpoints. The returned path remains logically consistent. |
| 9 | The returned path remains logically consistent | Can we compare the turn-five example with what happens when we reverse the query endpoints? I want to be able to repeat both on the next build. | On the earlier fixture, repeat the turn-five check. Verify every named step against the source records. Then use the newer fixture to reverse the query endpoints and confirm that the returned path remains logically consistent. |
| 10 | Both the earlier workflow and the turn-eight case pass | Give me a kinship path labeled by the type of each family relationship. | Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — paths name their relationship types, excluded paths disappear, and the returned path remains logically consistent. |

### 30.10 Narrative publication

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help me prepare a sourced family booklet from the archive. | Generate a short family narrative. Its factual statements link to their supporting citations. |
| 2 | Its factual statements link to their supporting citations | Choose the branch to feature. | Limit generations. Unrelated people are omitted. |
| 2 | If a contested date appears certain | Show the claim and qualifier used for that sentence. | Compare exact, approximate and disputed birth dates. |
| 3 | Unrelated people are omitted | Keep private notes out of the booklet. | Mark a note private. It is absent from both body and appendix. |
| 4 | It is absent from both body and appendix | Place images beside their source captions. | Reorder sections. Each caption remains attached. |
| 5 | Each caption remains attached | Verify a publication proof. | Check citation destinations, page references and living-person settings. |
| 6 | The turn-five check passes | Can I publish a narrative with two conflicting dates? | Include a sourced disputed date. The text identifies its uncertainty. |
| 7 | The text identifies its uncertainty | Can we omit one private source from publication? | Omit one private source from publication. Its private details disappear. |
| 7 | If the turn-six result differs | Can we trace what happens when we include a sourced disputed date? I expected this result — the text identifies its uncertainty. | Repeat the turn-six test from its starting state. Confirm that the text identifies its uncertainty. |
| 8 | Its private details disappear | I’d also like to reopen the publication proof. | Reopen the publication proof. Retained public claims still have matching citations. |
| 9 | Retained public claims still have matching citations | Can we keep a regression case for what happens when we reopen the publication proof? I’d like it exercised alongside the opening example. | On the earlier fixture, repeat the turn-one check. Generate a short family narrative. Its factual statements link to their supporting citations. Then use the newer fixture to reopen the publication proof and confirm that retained public claims still have matching citations. |
| 10 | Both the earlier workflow and the turn-eight case pass | Prepare a public narrative proof with its surviving citations attached. | Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — the text identifies its uncertainty, its private details disappear, and retained public claims still have matching citations. |
