# Documents, publishing, and knowledge tools

[Browse all 50 projects](README.md) · [How to choose a follow-up](README.md#using-a-milestone)

## 21. Reflowable ebook reader

A reader can change type size, follow footnotes, and keep annotations across editions and devices.

**Engineering depth.** Pagination, bidirectional shaping, accessibility order, and stable text anchors all depend on the layout engine.

**Milestones** — [Reading layout](#211-reading-layout) · [Library and reading position](#212-library-and-reading-position) · [Navigation and notes](#213-navigation-and-notes) · [Accessible reading controls](#214-accessible-reading-controls) · [Edition changes](#215-edition-changes)

### 21.1 Reading layout

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Make this illustrated chapter comfortable at several text sizes. | Reflow the same chapter in a narrow and wide window. Verify text order, image captions, and reachability of every paragraph. |
| 2 | If the opening check passes | Keep my sentence visible when I enlarge the text. | Resize inside a long paragraph and locate the same sentence. |
| 2 | If a paragraph disappears at a narrow width | Help me find the first word lost during reflow. | Compare the full reading order at wide and narrow widths. |
| 3 | The reading position survives resizing | Let images shrink gracefully on a narrow page. | Check a tall illustration and its caption at two widths. |
| 4 | The illustration fits at narrow widths | Handle a word that is wider than the column. | Inspect the next line and verify no characters disappear. |
| 5 | The long word stays readable | Reopen at the same passage with a different font. | Compare the surrounding words rather than the page number. |

### 21.2 Library and reading position

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help me keep several books and editions straight while I read. | Import two editions with the same title and open different chapters. Close and reopen both editions and match each to its own chapter. |
| 2 | If the opening check passes | Show me which edition I’m holding. | Compare author, edition and cover for both entries. |
| 2 | If one edition inherits the other’s place | Keep reading history attached to the correct book. | Reopen same-titled editions at their distinct saved sentences. |
| 3 | Both editions can be identified | Remember my place in each book independently. | Close both and reopen in reverse order. |
| 4 | Their reading positions stay independent | Let me relocate a book without losing its history. | Rename the file and reconnect the original entry. |
| 5 | Relocating a file preserves its entry | Handle duplicate imports sensibly. | Import the same bytes twice and inspect edition and progress counts. |

### 21.3 Navigation and notes

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | I want to follow a footnote and land back on the sentence I left. | Highlight a repeated phrase in its second occurrence, follow a note and return, then resize. Verify the same occurrence is selected. |
| 2 | If the opening check passes | Let me go back through two nested notes. | Follow note A to B and return twice. |
| 2 | If Back lands on the wrong repeated phrase | Restore the exact source occurrence of the footnote link. | Follow the second occurrence, return and compare surrounding words. |
| 3 | Nested Back returns correctly | Highlight a phrase that crosses a page break. | Reflow and compare the selected words. |
| 4 | The highlight survives repagination | Search my notes by the words I actually marked. | Add two similar notes and inspect which passage opens. |
| 5 | Note search returns the right passage | Export notes with enough context to find them again. | Match the quote and surrounding text in a separate reader. |

### 21.4 Accessible reading controls

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | I want to navigate this book comfortably without seeing the whole page. | Navigate a chapter using its heading structure and reading order. Count headings reached by keyboard and confirm the next text belongs to the expected section. |
| 2 | If the opening check passes | Skip from one heading to the next. | Check nested heading levels and the next paragraph reached. |
| 2 | If keyboard navigation gets trapped in a note | Return focus to the passage that opened it. | Enter and leave the note twice using only the keyboard. |
| 3 | Heading jumps reach the intended text | Let me read image descriptions in context. | Compare an illustration with alt text and a decorative one. |
| 4 | Image descriptions follow reading order | Follow a link and return using the keyboard. | Check focus lands at the original link. |
| 5 | Focus returns to the source link | Keep my reading controls when I switch books. | Verify the settings and a sensible initial focus in a second book. |

### 21.5 Edition changes

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help me bring my notes to a revised copy of the book. | Insert a paragraph before one highlight and delete another highlighted passage. Check the first relocates and the unresolved one is surfaced. |
| 2 | If the opening check passes | Show me the old and new surroundings of a migrated note. | Inspect a phrase moved between paragraphs. |
| 2 | If a migrated note finds two plausible passages | Show both matches before moving the highlight. | Duplicate the same sentence in two chapters and inspect context. |
| 3 | The migrated context is understandable | Ask me about two equally good matches. | Duplicate the annotated phrase and inspect both candidates. |
| 4 | Repeated wording yields more than one candidate | Keep unresolved notes recoverable. | Delete the source sentence and reopen the migration review. |
| 5 | Unresolved notes remain accessible | Undo a mistaken match without losing the note. | Verify original quote, position and replacement anchor. |

## 22. Desktop publishing suite

A magazine designer lays out long, illustrated issues across linked pages and prepares print-ready files.

**Engineering depth.** Text flow, typography, anchored objects, bleeds, and print color interact across an entire publication.

**Milestones** — [Linked spreads](#221-linked-spreads) · [Styles and typography](#222-styles-and-typography) · [Master pages and figures](#223-master-pages-and-figures) · [Long-issue navigation](#224-long-issue-navigation) · [Press proof](#225-press-proof)

### 22.1 Linked spreads

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Lay this article across two spreads and show me where the text runs out of room. | Add a paragraph in the first frame. Read across the frame chain, count all paragraphs once, and inspect the overset indicator. |
| 2 | If the opening check passes | Keep paragraphs connected as the first frame fills. | Move a frame boundary and count each paragraph once. |
| 2 | If text repeats between frames | Show where the next frame starts reading from the story. | Count the boundary words and paragraphs across a forced spill. |
| 3 | Each paragraph appears once | Show where overflow begins. | Shrink the final frame and identify the first hidden word. |
| 4 | The start of overflow is visible | Let me insert a frame between two others. | Verify reading order before and after insertion. |
| 5 | Inserting a frame preserves reading order | Undo the frame edit without rewriting the article. | Compare source text and frame sequence. |

### 22.2 Styles and typography

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | I want the magazine to look consistent without styling every paragraph by hand. | Apply a heading and body style across two spreads. Edit one shared style and check both spreads plus one intentional local override. |
| 2 | If the opening check passes | Change the body style once. | Inspect every inheriting paragraph and one local override. |
| 2 | If one style edit changes my exception | Show the inherited and locally overridden properties separately. | Change the base size and inspect an overridden size and an inherited color. |
| 3 | Inherited and overridden styles are distinguishable | Make a pull quote distinct from the article style. | Edit the quote and check adjacent body text. |
| 4 | The quote has its own formatting | Help me find an accidental override. | Change one size locally and locate the difference. |
| 5 | Local overrides are identifiable | Reopen the issue with a missing font. | Inspect the substitution notice and which paragraphs reflow. |

### 22.3 Master pages and figures

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | I need an illustration to stay with its paragraph as the article changes. | Insert a page ahead of an anchored figure. Verify its caption, page number, master-page elements, and wrap. |
| 2 | If the opening check passes | Keep the caption with its figure when text moves. | Add two paragraphs before the anchor. |
| 2 | If the picture and caption split apart | Keep their attachment visible when the anchor moves. | Push the figure across a spread and check both items’ pages. |
| 3 | Figure and caption stay together | Override one master item on one page. | Change the master and compare inherited and overridden pages. |
| 4 | A page override behaves predictably | Show when a figure pushes text off the spread. | Enlarge the figure and inspect the overflow location. |
| 5 | Overset pictures and text are identifiable | Undo a spread insertion. | Verify anchors, page numbering and master assignment. |

### 22.4 Long-issue navigation

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | I need to move sections around in a growing issue. | Create two named sections and move one ahead of the other. Check section labels, physical page order and destination of a moved heading. |
| 2 | If the opening check passes | Start the front matter with its own numbering. | Inspect labels versus physical page order. |
| 2 | If the contents list jumps to the old section | Trace its entry to the moved heading. | Reorder two sections and follow both links in the regenerated list. |
| 3 | Section labels and physical pages are clear | Keep a cross-reference correct after reordering. | Check its visible page number and destination. |
| 4 | Cross-references follow reordered headings | Build a contents page from section headings. | Insert a section and verify the regenerated order. |
| 5 | The contents page reflects the issue order | Omit one spread from a review proof. | Compare review page count with the intact source issue. |

### 22.5 Press proof

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Give me a proof I can check before this goes to print. | Reopen the export in another reader. Inspect trim and bleed boxes, embedded fonts, image resolution at placed size, and missing assets. |
| 2 | If the opening check passes | Show me the image at its effective print resolution. | Place one image twice at different scales and compare warnings. |
| 2 | If exported text shifts on another machine | Identify which font the exported page actually uses. | Inspect embedded font information and compare a known line break. |
| 3 | Placed image resolution is clear | Let me see bleed beyond the trim edge. | Inspect a full-bleed patch at all four corners. |
| 4 | Bleed extends to the intended edges | Find fonts that would be substituted in the proof. | Use a missing font fixture and inspect the preflight. |
| 5 | Preflight lists the missing or substituted fonts | Export the corrected issue and repeat preflight. | Check page boxes, expected fonts and image coverage externally. |

## 23. Variable typeface editor

A type designer draws compatible masters, builds variable fonts, and inspects real text.

**Engineering depth.** Contour correspondence, interpolation, shaping rules, kerning, and export formats constrain each other.

**Milestones** — [Draw a small alphabet](#231-draw-a-small-alphabet) · [Spacing and kerning](#232-spacing-and-kerning) · [Interpolate masters](#233-interpolate-masters) · [Diacritics and components](#234-diacritics-and-components) · [Shape and deliver](#235-shape-and-deliver)

### 23.1 Draw a small alphabet

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Let me draw a few glyphs and see them together in a word. | Enter a word with repeated glyphs, modify one outline and its advance width, and inspect every occurrence and spacing. |
| 2 | If the opening check passes | Let me set a baseline and advance independently. | Move an outline and check that spacing behaves as chosen. |
| 2 | If changing spacing changes the outline | Keep the advance edit separate from the contour edit. | Compare node coordinates and the next letter’s origin. |
| 3 | Neighbor spacing changes predictably | Give me smooth handles at this curved join. | Inspect continuity at a large zoom. |
| 4 | The curve is smooth at large zoom | Edit a repeated letter in context. | Compare all appearances and neighboring spacing. |
| 5 | A shared outline updates all occurrences | Save and reopen an unfinished glyph. | Check contour order, nodes and advance width. |

### 23.2 Spacing and kerning

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | This word looks uneven even though the letters are individually fine. | Set up a proof containing AV, VA and straight-sided letters. Compare the gaps in AV and VA at the same font size before and after a pair adjustment. |
| 2 | If the opening check passes | Change a sidebearing without disturbing outlines. | Inspect glyph bounds and advance in the proof. |
| 2 | If fixing AV also shifts VA | Show which pair or class adjustment is winning. | Compare both pairs against their unkerned distances. |
| 3 | Sidebearing edits leave outlines unchanged | Adjust the AV pair independently of VA. | Compare measured pair distances. |
| 4 | Direction-specific pairs behave separately | Group similar letters for spacing. | Add a class member and inspect a deliberate exception. |
| 5 | Class exceptions stay in effect | Print a spacing proof at reading size. | Compare problematic pairs against the editor’s rendering. |

### 23.3 Interpolate masters

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | I want a weight slider that doesn’t make the letter twist inside out. | Interpolate at both endpoints and the midpoint. Reverse one contour in a copy and check for an actionable compatibility warning. |
| 2 | If the opening check passes | Show me which contours correspond between masters. | Select a counter and find its matching outline. |
| 2 | If the midpoint outline crosses itself | Help me match the starting points and directions of the two contours. | Inspect the midpoint and endpoints after repairing one counter. |
| 3 | Master correspondence is visible | Help me repair a mismatched start point. | Rotate point order and inspect the midpoint shape. |
| 4 | The repaired midpoint looks sensible | Check interpolation at more than the default weight. | Compare quarter and three-quarter positions for crossings. |
| 5 | Interior axis positions interpolate cleanly | Keep the axis endpoints exactly the drawn masters. | Compare exported endpoint outlines with both sources. |

### 23.4 Diacritics and components

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | I need accented letters that stay consistent as the alphabet changes. | Build an accented glyph from a base and mark. Move the base and compare mark position with its intended anchor at both weights. |
| 2 | If the opening check passes | Move the anchor once on the base. | Inspect several dependent composites. |
| 2 | If an accent stays behind the base | Follow the mark attachment in each master. | Move a base anchor and inspect the composite at both axis endpoints. |
| 3 | Attached marks follow their anchors | Handle a stacked pair of accents. | Check separation and anchor attachment at both master weights. |
| 4 | Stacked accents remain distinct | Keep a special-case accent adjustable. | Edit one composite and inspect other glyphs. |
| 5 | An exceptional composite can be edited independently | Reopen a font with nested components. | Compare composed bounds and detect a deliberately circular reference. |

### 23.5 Shape and deliver

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | I need the exported font to behave like the proof window. | Install the export in a separate renderer. Compare a kerning pair, a ligature, and three axis positions using the same text and size. |
| 2 | If the opening check passes | Let me turn the ligature on and off in the proof. | Compare glyph sequence and total advances. |
| 2 | If the installed font ignores the ligature | Show whether its shaping rule reached the exported font. | Shape the same word with the feature explicitly enabled and disabled. |
| 3 | The ligature switch works | Export only the axes that are ready. | Inspect the resulting font’s axis names, ranges and defaults. |
| 4 | The exported axes have the intended bounds | Make a compact proof for another designer. | Include ligature, kerning exception and accented glyph at three weights. |
| 5 | The proof includes the difficult cases | Reopen the installed font in a separate shaping engine. | Compare glyph IDs or names, clusters and advances with the proof. |

## 24. Spreadsheet calculation engine

An analyst edits large workbooks and traces the impact of a single formula change.

**Engineering depth.** Incremental dependency graphs, reference rewriting, cycles, sparse storage, and undo are tightly coupled.

**Milestones** — [Calculate a sheet](#241-calculate-a-sheet) · [Functions and ranges](#242-functions-and-ranges) · [Structural edits](#243-structural-edits) · [Import and interchange](#244-import-and-interchange) · [Scale and recover](#245-scale-and-recover)

### 24.1 Calculate a sheet

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Give me a grid where I can build a budget and follow a total back to its inputs. | Create a diamond-shaped dependency and change its shared input. Verify both branches and the total refresh correctly. |
| 2 | If the opening check passes | Trace this total back to its inputs. | Select a diamond dependency and identify the shared input once. |
| 2 | If the total updates only one branch | Trace the dirty cells from their shared input. | Recalculate the diamond both incrementally and from scratch. |
| 3 | Both branches point to the right input | Fill a formula across a row. | Compare references and computed totals in the new cells. |
| 4 | Filled formulas read the right cells | Show an error without hiding unaffected values. | Introduce division by zero in one branch and inspect its dependents. |
| 5 | Errors affect only the downstream cells | Undo a range paste as one edit. | Match formulas and values with the prior sheet. |

### 24.2 Functions and ranges

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | I need summaries that stay useful when a table contains blanks and awkward values. | Compare a short range containing zero, a blank and text. For values 0 and 6 plus one blank and one text cell, verify the stated numeric-only average is 3. |
| 2 | If the opening check passes | Show how the sum and average treat this row. | Check both against the documented type rules. |
| 2 | If an empty cell changes the wrong summary | Show how the range classifies blank, zero and text. | Compare counts and denominator against the fixture entries. |
| 3 | Blank and zero behave as documented | Include an error cell in a range. | Inspect the reported source and unrelated aggregates. |
| 4 | A range error can be traced | Let me select a range on another sheet. | Rename that sheet and verify dependents. |
| 5 | Cross-sheet references survive renaming | Expand the range when I add a line item. | Compare the displayed formula and total after insertion. |

### 24.3 Structural edits

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | I keep inserting rows in a sheet full of mixed references. Make that predictable. | Copy a formula with relative, absolute and mixed references, insert a row, then undo. Compare formulas and values at every step. |
| 2 | If the opening check passes | Copy a mixed reference both down and right. | Inspect each anchored coordinate. |
| 2 | If a mixed reference moves on the wrong axis | Show the formula before and after copying one cell. | Copy down and right separately and inspect anchored coordinates. |
| 3 | Anchored coordinates copy correctly | Move a block that another formula points to. | Check the reference target under the selected move policy. |
| 4 | Moving a block has a clear reference policy | Delete a referenced row and explain the result. | Inspect the affected formula and a neighboring valid one. |
| 5 | Deleted references are identifiable | Undo the entire structural sequence. | Compare sheet dimensions, referenced cells and calculated values. |

### 24.4 Import and interchange

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help me bring a messy budget into the workbook and hand it back cleanly. | Load a quoted CSV containing dates, leading zeros and embedded commas. Round-trip the input with an independent CSV parser and compare fields and record counts. |
| 2 | If the opening check passes | Keep account IDs as text. | Inspect leading zeros before and after reopening. |
| 2 | If account codes lose their leading zeros | Keep the imported field type under my control. | Round-trip two distinct codes that differ only by leading zeros. |
| 3 | IDs retain their leading zeros | Let me preview decimal and date conventions. | Import an ambiguous amount and date under two chosen locales. |
| 4 | Locale-sensitive values can be previewed | Preserve embedded newlines in descriptions. | Export and count records with an independent CSV reader. |
| 5 | Embedded newlines survive export | Distinguish formulas from literal text. | Round-trip a cell beginning with an equals sign under the chosen import mode. |

### 24.5 Scale and recover

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | I want a long-running workbook to reopen with trustworthy totals. | Edit one cell in a long dependency chain with an unrelated sheet. Compare incremental results with a full rebuild and surface a deliberate cycle. |
| 2 | If the opening check passes | Show what actually recalculated after one edit. | Compare touched nodes on dependent and independent sheets. |
| 2 | If reopening changes a calculated value | Compare the stored formula with the fresh dependency graph. | Recalculate fully and locate the first differing cell. |
| 3 | The recalculation footprint is visible | Help me find the shortest visible cycle. | Insert a loop and inspect the reported path. |
| 4 | The cycle path is identifiable | Persist formulas through an interrupted save. | Interrupt a copy and reopen the last complete workbook. |
| 5 | A failed save leaves a complete workbook | Compare incremental and full recalculation after random edits. | Use a fixed edit sequence and check all affected values. |

## 25. Paginated word processor

An editor revises book-length manuscripts with tracked changes, footnotes, and cross-references.

**Engineering depth.** Logical text positions, visual pages, revision histories, and accessibility order change at different times.

**Milestones** — [Long document editing](#251-long-document-editing) · [Styles and outlines](#252-styles-and-outlines) · [Review and reconcile](#253-review-and-reconcile) · [Figures and captions](#254-figures-and-captions) · [Footnotes and export](#255-footnotes-and-export)

### 25.1 Long document editing

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help me write chapters that stay navigable as pages move around. | Insert a page of text before a bookmarked heading. Verify outline navigation, selection, and undo reach the same words. |
| 2 | If the opening check passes | Make chapter navigation survive a long paste. | Jump to the bookmarked heading and inspect surrounding text. |
| 2 | If my bookmark slips after a paste | Anchor it to the heading I bookmarked. | Insert text ahead of the heading, resize and revisit it. |
| 3 | The bookmark follows the heading | Keep selection stable through a page reflow. | Resize while a phrase spanning lines is selected. |
| 4 | The same words stay selected after reflow | Split a paragraph without losing its style. | Inspect both new paragraphs and undo. |
| 5 | Splitting preserves paragraph formatting | Reopen at my editing position. | Compare the caret’s neighboring words and heading. |

### 25.2 Styles and outlines

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | I want a manuscript structure I can reorganize as I write. | Create two chapters with nested headings and body text. Move one chapter and check its child headings and text come with it. |
| 2 | If the opening check passes | Move an entire section with its children. | Verify chapter order and paragraph contents. |
| 2 | If moving a chapter leaves its children behind | Show which paragraphs belong to the selected outline section. | Move a section containing two nested headings and check their order. |
| 3 | The moved section includes its children | Change a heading level without rewriting its text. | Check the outline and generated numbering. |
| 4 | Heading levels drive the outline correctly | Make a one-off title style exception. | Change the base style and inspect inherited versus local formatting. |
| 5 | A local title override survives style changes | Rebuild the contents list after a move. | Compare entries and destinations with the new outline. |

### 25.3 Review and reconcile

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Two editors touched the same sentence. Let me decide what to keep. | Apply overlapping insertion and deletion suggestions. Accept one, reject the other, and compare the result with the expected sentence. |
| 2 | If the opening check passes | Let me see what each editor changed in context. | Attribute overlapping changes to the correct author. |
| 2 | If accepting one edit removes the other author’s words | Show the overlapping spans before resolving them. | Accept and reject in both orders on copies and inspect the resulting sentence. |
| 3 | The authors’ edits are distinguishable | Accept just part of a review session. | Check pending and resolved counts and the resulting sentence. |
| 4 | Partial review leaves the right pending changes | Preserve a comment anchored across two edits. | Accept a deletion and inspect the reanchoring policy. |
| 5 | A surviving comment remains reachable | Undo a review decision after saving a copy. | Compare text and suggestion state with the prior revision. |

### 25.4 Figures and captions

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | I want the manuscript’s figures and citations to survive editing. | Insert two captioned figures and reference the second in prose. Swap the figures and confirm the reference still names and opens the same figure. |
| 2 | If the opening check passes | Move a figure past another. | Check caption numbering and the in-text reference. |
| 2 | If a cross-reference still points to the old figure | Retain target identity when its printed number changes. | Swap figure order and follow the updated reference. |
| 3 | Figure numbers follow figure order | Keep a caption on the same page as its figure. | Push it near a page boundary and inspect layout. |
| 4 | The caption stays with the image | Explain a reference to a deleted figure. | Remove the target and inspect unresolved links. |
| 5 | A removed target yields a visible unresolved reference | Restore a figure and update all references. | Check visible numbering and navigation after undo. |

### 25.5 Footnotes and export

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | I need the PDF page references and footnotes to agree with the manuscript. | Move a long footnote across a page boundary. Check numbering, click-back links and the printed cross-reference after reflow. |
| 2 | If the opening check passes | Make a long note continue legibly on the next page. | Inspect continuation marks and body text around the split. |
| 2 | If clicking a printed footnote lands on its neighbor | Show the anchor written into the exported page. | Follow consecutive notes across a page boundary and return. |
| 3 | A long footnote continues legibly | Keep note numbering consistent across a section break. | Insert a note before the break and compare both sections. |
| 4 | Section numbering is consistent | Let me inspect the destination of each printed link. | Follow and return from two references in the exported document. |
| 5 | Printed links reach their intended notes | Re-export after changing the page size. | Compare printed cross-references with actual PDF destinations. |

## 26. PDF renderer and annotation editor

A reviewer opens complex drawings, marks them up, and exchanges revisions with other readers.

**Engineering depth.** Page transforms, embedded fonts, transparency, incremental saves, and annotation appearance must line up.

**Milestones** — [Page rendering](#261-page-rendering) · [Document navigation and search](#262-document-navigation-and-search) · [Precise annotations](#263-precise-annotations) · [Forms and review stamps](#264-forms-and-review-stamps) · [Revision handling](#265-revision-handling)

### 26.1 Page rendering

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Let me inspect this technical drawing at any zoom. | Render a fixture with vectors, embedded text, transparency and a rotated crop box. Compare landmarks and layering with a reference render. |
| 2 | If the opening check passes | Zoom a technical line drawing without moving the selected feature. | Compare marked page coordinates at two zooms. |
| 2 | If the cropped page is rotated around the wrong point | Trace one labeled corner into the rendered view. | Compare all four corners of a known rotated crop box. |
| 3 | The zoomed landmark stays fixed | Show rotated and cropped pages upright. | Render distinct corner labels and inspect all four. |
| 4 | Corners render in the correct orientation | Tell me where a font substitution changed the page. | Open a fixture with one unavailable font and inspect the warning. |
| 5 | Font substitution can be identified | Save a reference image of this view. | Compare visible landmarks and transparency against an independent render. |

### 26.2 Document navigation and search

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help me find a specific detail in a thick drawing set. | Search for a repeated part label across three pages. Visit each result in order and match its page and bounds to the visible label. |
| 2 | If the opening check passes | Jump between exact occurrences on the same page. | Verify each highlighted bounding box. |
| 2 | If both hits highlight the same occurrence | Keep page-space bounds for each text match. | Step forward and backward between two identical labels. |
| 3 | Repeated occurrences have distinct highlights | Let me navigate by drawing label instead of physical page number. | Use repeated page labels in two sections and inspect destinations. |
| 4 | Duplicate page labels can be disambiguated | Keep a return path after following a callout link. | Follow two links and go back twice. |
| 5 | Link history returns to the original detail | Remember a view of one drawing. | Reopen and compare zoom, page and visible detail. |

### 26.3 Precise annotations

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | I want my callout to point to the same bolt after I rotate the page. | Place a callout at a known point, rotate and zoom, then reopen. Verify the anchor in page coordinates and the independent reader’s display. |
| 2 | If the opening check passes | Move the arrow tip without moving the note box. | Inspect both endpoints in page coordinates. |
| 2 | If the arrow moves when I rotate the sheet | Store the annotation tip against the intended page point. | Rotate twice and measure its distance to the bolt in a second reader. |
| 3 | The arrow tip stays attached | Place the same callout on a rotated sheet. | Open externally and measure its target. |
| 4 | The rotated-sheet callout is stable | Let me edit an annotation through two incremental saves. | Check a fresh reader shows the latest appearance once. |
| 5 | Repeated saves show one current annotation | Undo a misplaced highlight. | Compare page contents, remaining annotations and original source bytes. |

### 26.4 Forms and review stamps

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | I need to fill a review sheet and mark who approved it. | Fill a labeled field and place one dated approval stamp. Reopen the sheet independently and compare field value, visible text and stamp position. |
| 2 | If the opening check passes | Keep two fields with different names independent. | Edit each and reopen in another reader. |
| 2 | If a saved field looks empty in another reader | Keep its visible appearance consistent with its field value. | Inspect the stored value and rendered appearance after reopening. |
| 3 | Editing one field leaves the other intact | Respect a field that was marked read-only. | Attempt an edit and inspect its saved value. |
| 4 | Read-only fields are respected | Keep the stamp aligned when the page rotates. | Compare its bounding box to the printed approval box. |
| 5 | The approval stamp stays registered | Give me an editable copy and a flattened review copy. | Verify visible appearance in both and field editability in only the intended copy. |

### 26.5 Revision handling

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | I receive updated drawings and need to see which comments still apply. | Reorder two pages and replace a third. Check callouts on unchanged pages, surface uncertain matches, and verify the source revision still opens. |
| 2 | If the opening check passes | Match old and new pages with identical titles. | Use distinct landmarks to inspect ambiguous matches. |
| 2 | If all comments shift after a page insertion | Match the old sheet to the new drawing before carrying comments. | Insert a page ahead of an unchanged sheet and compare its callout coordinates. |
| 3 | The page match is unambiguous | Keep comments from a removed page available. | Remove its sheet and locate its unresolved notes. |
| 4 | Removed sheets’ notes remain recoverable | Compare the versions at the same drawing point. | Inspect a deliberately shifted feature at matched zoom. |
| 5 | The difference can be inspected at matched scale | Export the reviewed revision separately. | Verify the new page order, carried comments and untouched original. |

## 27. Local full-text search engine

A researcher indexes a large offline library and can jump from a hit to its original passage.

**Engineering depth.** Incremental extraction, ranking, index segments, cancellations, and stable document identities require more than a search box.

**Milestones** — [Index and retrieve](#271-index-and-retrieve) · [Filtering and query language](#272-filtering-and-query-language) · [Incremental updates](#273-incremental-updates) · [Document extraction](#274-document-extraction) · [Explain and recover](#275-explain-and-recover)

### 27.1 Index and retrieve

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help me find a quoted phrase across a folder of mixed documents. | Include an exact phrase, a reversed phrase, and the phrase split over a line. Check match policy and passage navigation. |
| 2 | If the opening check passes | Show the exact passage behind each hit. | Open the second occurrence in a document with repeated text. |
| 2 | If a hit opens on the wrong phrase | Map the normalized index position back to the original passage. | Find the second occurrence after a line break and verify the highlight. |
| 3 | Each hit opens the right passage | Highlight a phrase wrapping onto another line. | Compare normalized search text with original offsets. |
| 4 | A wrapped phrase highlights the intended characters | Keep filenames distinguishable when titles match. | Open results from identically named files in separate paths. |
| 5 | Same-titled files can be distinguished | Rebuild once and compare the hit list. | Check ordered document IDs and occurrence counts. |

### 27.2 Filtering and query language

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help me narrow a noisy search without losing the terms I care about. | Search a fixture with two file types and several shared terms. Cross folder and type filters with the phrase and compare matching IDs with the fixture list. |
| 2 | If the opening check passes | Filter results to one folder. | Include the same basename outside it and verify exclusion. |
| 2 | If a folder filter leaks hits | Compare the selected path with each matching document’s complete path. | Query identically named documents in sibling folders. |
| 3 | The folder filter excludes its sibling | Let me combine a quoted phrase and an omitted term. | Compare hits against a hand-labeled mini corpus. |
| 4 | Phrase and exclusion terms combine correctly | Explain a malformed query without discarding the text. | Enter an unfinished quote, repair it and rerun. |
| 5 | An incomplete query can be repaired | Save this search as the corpus grows. | Add one matching and one nonmatching file and reopen it. |

### 27.3 Incremental updates

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | I rename and revise these files constantly. Keep search results current. | Rename one file, replace a second, and delete a third. Confirm no duplicates or stale passages and compare with a fresh index. |
| 2 | If the opening check passes | Show which files are waiting to be indexed. | Queue a changed and unchanged folder and inspect progress. |
| 2 | If old terms survive an edit | Show which indexed version produced that hit. | Shorten the document, reindex and compare old and new phrase results. |
| 3 | The pending updates are visible | Detect a rename followed immediately by an edit. | Compare IDs and latest snippets. |
| 4 | Rename-plus-edit resolves to one current document | Remove stale passages after a document shrinks. | Replace a long file with a shorter version and repeat its old query. |
| 5 | The shortened file’s stale terms disappear | Resume a paused update and compare the index. | Check paths and hits against a fresh rebuild. |

### 27.4 Document extraction

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | I want scanned and text-based files searchable in the same library. | Index a clean text page and an image-only page containing the same known heading. Find the heading in both versions and inspect where each hit opens. |
| 2 | If the opening check passes | Identify which text came from recognition. | Inspect source labels for both results. |
| 2 | If a scan is listed but never searchable | Show whether text extraction or recognition produced any words. | Compare a known heading in the image-only and selectable-text versions. |
| 3 | Extraction provenance is visible | Help me inspect a low-confidence word. | Find its page region and compare against the original image. |
| 4 | A suspect recognized word links to its image | Avoid counting a PDF’s OCR layer twice. | Index a page with visible text and matching hidden text. |
| 5 | Previously recognized text is indexed once | Re-extract one updated file. | Check its revised terms appear once and neighboring documents keep their IDs. |

### 27.5 Explain and recover

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Why was this document ranked first, and will the index survive an interruption? | Inspect matched fields for two competing hits, interrupt a rebuild, reopen, and compare final results to an uninterrupted index. |
| 2 | If the opening check passes | Show which term moved this result up. | Compare two documents that differ in one matching field. |
| 2 | If results disappear after an interrupted rebuild | Keep the most recent complete index queryable. | Stop before activation and compare results before and after restart. |
| 3 | Field contributions explain the top hit | Make equal-score ordering predictable. | Rebuild and inspect tie order for equal-ranked files. |
| 4 | Ties have a repeatable order | Keep searching available during an index rebuild. | Query before, during and after an interrupted rebuild. |
| 5 | A valid index remains available during rebuilding | Reopen after recovery and compare results. | Match hit counts, ordering and passage destinations with a clean index. |

## 28. Translation workbench

A translator revises long manuals while preserving formatting tags, terminology, and approved translations.

**Engineering depth.** Segment alignment, translation memory, placeholder constraints, and source revisions can silently corrupt deliverables.

**Milestones** — [Segment and translate](#281-segment-and-translate) · [Glossary and terminology](#282-glossary-and-terminology) · [Translation memory](#283-translation-memory) · [Quality review](#284-quality-review) · [Revised source](#285-revised-source)

### 28.1 Segment and translate

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Put the source and my translation side by side without losing inline markup. | Translate a paragraph containing bold text and a numbered placeholder. Export and check markup nesting and placeholder identity. |
| 2 | If the opening check passes | Keep punctuation next to its inline tag. | Export and inspect a phrase spanning bold and plain text. |
| 2 | If a translated document loses a placeholder | Show which token disappeared on the way back to the file. | Round-trip a sentence with two numbered placeholders in reversed grammatical order. |
| 3 | Inline punctuation survives export | Let me split a segment where a sentence was misidentified. | Compare both source spans and reconstructed text. |
| 4 | A bad segment break can be corrected | Help me restore a missing placeholder. | Remove one numbered placeholder and verify the warning clears after repair. |
| 5 | Missing placeholders can be restored | Resume translation at the first unfinished segment. | Reopen and check approval and cursor position. |

### 28.2 Glossary and terminology

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help a team use the same words throughout a manual. | Enter an approved term, a forbidden variant and two matching source sentences. Compare the suggestion for each sentence and the warning on the forbidden form. |
| 2 | If the opening check passes | Show the term while I translate its sentence. | Inspect matches with and without punctuation. |
| 2 | If an approved term matches the middle of unrelated words | Expose the glossary’s matching boundaries. | Compare an exact term with a longer word containing it. |
| 3 | Glossary hits appear in context | Distinguish a product name from the ordinary word. | Add a case-sensitive glossary entry and compare occurrences. |
| 4 | Case distinguishes the intended sense | Let me justify a one-time exception. | Approve an exception and verify another occurrence still warns. |
| 5 | A local exception does not mute other findings | Share a glossary revision. | Reopen it in a second profile and compare term IDs and notes. |

### 28.3 Translation memory

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | This manual repeats itself with tiny changes. Help me reuse approved wording. | Approve one segment, then compare an exact duplicate and a near match with a changed number. Verify provenance and the highlighted difference. |
| 2 | If the opening check passes | Show where an exact match originally came from. | Inspect source document and approval state. |
| 2 | If a near match looks approved automatically | Keep the changed number and approval decision visible. | Compare exact and altered-quantity segments in the approval queue. |
| 3 | The approved source can be traced | Highlight just the number that changed. | Compare a near match with an altered quantity. |
| 4 | A changed number stands out | Let me edit a proposal without rewriting its source entry. | Accept with changes and inspect the two records. |
| 5 | An edited proposal leaves its source entry intact | Resolve two approved translations of the same text. | Check selection and provenance after reopening. |

### 28.4 Quality review

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | I want a review pass that catches the mistakes readers notice. | Introduce a missing unit, unmatched tag and duplicated space in separate segments. Locate all three seeded findings and verify a clean neighboring segment has none. |
| 2 | If the opening check passes | Separate structural problems from style suggestions. | Inspect the severity and cause of each finding. |
| 2 | If the quality report flags the same issue twice | Link findings to the precise segment and rule. | Rerun checks twice on one misplaced unit and count findings. |
| 3 | Severity and cause are distinguishable | Jump to the exact token in a long segment. | Navigate from a finding and check the selected text. |
| 4 | A finding selects the right token | Record a reviewed exception for one finding. | Rerun checks and verify the other two remain open. |
| 5 | Exceptions remain scoped to one finding | Export the review report. | Compare segments, severities and exception notes with the live review. |

### 28.5 Revised source

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | A new manual arrived halfway through. Show me what actually needs another pass. | Insert, split and edit three source segments. Check retained approvals, the review queue, and the rebuilt document’s order. |
| 2 | If the opening check passes | Keep approvals on unchanged paragraphs. | Insert a new paragraph before an approved one and verify its identity. |
| 2 | If unchanged translations get orphaned by an insertion | Compare segment identity across the two source revisions. | Insert a paragraph and inspect the next three translations. |
| 3 | Approvals survive a source insertion | Show where one source segment became two. | Inspect proposed alignments and approval requirements. |
| 4 | Split segments are flagged for review | Let me resolve ambiguous repeated sentences. | Check the chosen translation stays with its intended section. |
| 5 | Repeated wording can be aligned explicitly | Rebuild the revised manual. | Compare ordered text, inline tags, updated numbers and outstanding approvals. |

## 29. Diagram editor with automatic layout

An engineer maintains large diagrams whose labels and manually positioned regions survive automatic layout.

**Engineering depth.** Port constraints, orthogonal routing, nested groups, incremental layout, and stable identities affect readability.

**Milestones** — [Draw and connect](#291-draw-and-connect) · [Groups and reusable symbols](#292-groups-and-reusable-symbols) · [Automatic layout](#293-automatic-layout) · [Large-diagram navigation](#294-large-diagram-navigation) · [Round-trip and print](#295-round-trip-and-print)

### 29.1 Draw and connect

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | I need to rearrange a process diagram without losing what each arrow connects to. | Move two nodes that have similarly named ports. Verify endpoint identities and that arrows point the right way. |
| 2 | If the opening check passes | Let me move a node by its label. | Check incident endpoints and arrow directions. |
| 2 | If an arrow changes destination after a move | Keep its endpoint bound to the chosen node and port. | Move two identically labeled ports past each other and trace each edge. |
| 3 | Edges follow the moved node | Give two ports the same caption on different nodes. | Reconnect one edge and inspect actual port IDs. |
| 4 | Same-named ports remain distinguishable | Keep manual bends when I move a nearby node. | Compare bend coordinates on unrelated edges. |
| 5 | Unrelated manual bends survive the move | Undo a node deletion with several edges. | Verify restored endpoints and ordering. |

### 29.2 Groups and reusable symbols

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help me organize a large diagram into pieces I can reuse. | Make a group with an internal connection and an exposed port. Collapse and expand the group and compare the outside edge and both internal endpoints. |
| 2 | If the opening check passes | Collapse a group without losing its outside edges. | Expand and compare endpoints. |
| 2 | If collapsing a group loses its links | Show how outside ports map to collapsed and expanded nodes. | Collapse and expand a nested group twice and compare endpoints. |
| 3 | Collapsing the group preserves its links | Edit a symbol shared by two instances. | Check both shapes and their independent positions. |
| 4 | Shared symbols update their instances | Detach just one symbol instance. | Change the detached shape and inspect the original. |
| 5 | The detached instance is independently editable | Copy a nested group between diagrams. | Check internal IDs, exposed ports and source links. |

### 29.3 Automatic layout

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Untangle this crowded group while leaving the rest of the drawing where I put it. | Pin two nodes and lay out a nested group. Compare pinned coordinates, crossings, and edges routed through unrelated nodes. |
| 2 | If the opening check passes | Route around a pinned obstacle. | Check edge intersections and pinned coordinates. |
| 2 | If auto-layout shifts locked nodes | Limit the solve to movable parts of the selected group. | Compare world coordinates of pinned and outside nodes. |
| 3 | Routes avoid pinned obstacles | Keep ports on their assigned sides. | Lay out a loop and inspect each attachment. |
| 4 | Ports stay on their assigned sides | Show me what the layout changed before I commit. | Compare proposed and original positions, then cancel. |
| 5 | You can inspect a proposed layout before committing | Undo a local layout without moving other groups. | Compare node positions and bend points outside the selection. |

### 29.4 Large-diagram navigation

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help me find my way through a diagram I didn’t draw. | Locate an identically named step inside one of two subsystems. Inspect the selected node’s full group path when it opens. |
| 2 | If the opening check passes | Follow an edge into a collapsed subsystem. | Check the opened node and return path. |
| 2 | If navigation opens the wrong matching name | Show the group path for each candidate. | Navigate to identical names in different collapsed subsystems. |
| 3 | Following a link opens the right group | Keep a bookmark on an important branch. | Move the group and revisit the bookmarked node. |
| 4 | A bookmarked node survives a move | Show only paths between two selected steps. | Compare highlighted membership with a hand-traced graph. |
| 5 | The two-node path can be isolated | Bring the surrounding context back. | Clear the focus and inspect the previous zoom and selection. |

### 29.5 Round-trip and print

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Give my teammate an editable diagram and a clean printable version. | Reopen the source and inspect a vector export independently. Match labels, edge direction, group bounds, and text extents at print scale. |
| 2 | If the opening check passes | Give a reviewer a readable poster across several sheets. | Check scale and registration on a tiled proof. |
| 2 | If the vector export clips a label | Include the actual text extent when calculating bounds. | Render long labels near every page edge in another viewer. |
| 3 | The tiled proof assembles correctly | Keep arrows visible at a clipped page boundary. | Inspect outgoing connectors and continuation labels. |
| 4 | Cross-page arrows remain identifiable | Warn about a missing typeface before export. | Open in a clean profile and compare measured labels. |
| 5 | Font substitutions are visible before export | Reimport the editable source after review. | Match IDs, group hierarchy, port directions and manual bends. |

## 30. Genealogy research database

A family historian reconciles conflicting sources while preserving evidence for competing claims.

**Engineering depth.** Identity merges, uncertain dates, multiple parent relationships, citation lineage, and interchange make simple trees inadequate.

**Milestones** — [Evidence-backed people](#301-evidence-backed-people) · [Relationships and timelines](#302-relationships-and-timelines) · [Merge and undo](#303-merge-and-undo) · [Source archive](#304-source-archive) · [Exchange and audit](#305-exchange-and-audit)

### 30.1 Evidence-backed people

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | These two records might describe the same person. Help me keep the evidence straight. | Enter two people sharing a name but with different birth claims. Trace each claim to its own source. |
| 2 | If the opening check passes | Keep alternate spellings attached to one record. | Search by both spellings and compare the person ID. |
| 2 | If two same-named people became one entry | Keep identity separate from display spelling. | Open both records and follow their distinct source citations. |
| 3 | Alternate spellings find one identity | Let two sources disagree about a birth date. | Inspect both claims and source citations. |
| 4 | Competing dates remain distinct claims | Show me the original transcription beside a normalized value. | Compare the source phrase with its searchable date. |
| 5 | A transcription can be compared to its normalized date | Reopen a record with an uncertain year. | Verify uncertainty and both sources survived. |

### 30.2 Relationships and timelines

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | I want to see a family’s story even when dates and parentage are uncertain. | Add a biological and adoptive relationship with different events. Follow both relationships to the intended adults and check their distinct event types and dates. |
| 2 | If the opening check passes | Show each relationship in its own context. | Traverse both parents and inspect relationship types. |
| 2 | If an adoption appears as a birth relationship | Carry the relationship type into the timeline and family view. | Follow both parent links and compare the stated type. |
| 3 | Both parentage types remain clear | Put an approximate event on the timeline. | Compare its displayed range with an exact date. |
| 4 | Uncertain events show a range | Flag an implausible event without deleting it. | Enter an event predating a parent’s birth and inspect its sources. |
| 5 | Questionable events retain their source evidence | Follow a family through a remarriage. | Verify spouses, children and household dates on the timeline. |

### 30.3 Merge and undo

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | I want to try a merge without losing the disagreement between records. | Merge the two people, preserve both claims, and undo. Check relationship counts, source links, and original IDs. |
| 2 | If the opening check passes | Preview what a merge will combine. | Inspect duplicate and distinct sources before committing. |
| 2 | If a merge discards a competing birth date | Keep both claims and their evidence until I choose. | Merge, inspect both citations and undo to the two original people. |
| 3 | The merge preview preserves distinct sources | Keep a disputed parent link during a merge. | Check both claims remain attributable. |
| 4 | Disputed relationships retain attribution | Help me split two people I merged too early. | Reassign a citation and verify the correct person retains it. |
| 5 | A citation can be reassigned on split | Undo and compare the two original records. | Check stable IDs, dates and relationship counts. |

### 30.4 Source archive

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | I want to trace every conclusion back to the exact place in my records. | Link two claims to different regions of one scanned page. Open each citation from its claim and verify it highlights the corresponding region. |
| 2 | If the opening check passes | Highlight the cited region on the original scan. | Follow both links and inspect coordinates. |
| 2 | If a citation points at the wrong scanned region | Show the image version and coordinates it references. | Follow two distinct source regions before and after replacing a scan. |
| 3 | Both citations locate their source regions | Replace a low-quality image without losing its citations. | Check the mapped region or a visible relinking request. |
| 4 | A replacement scan can be reconciled | Keep transcript edits separate from the original image. | Revise a transcription and compare the file hash. |
| 5 | Transcription edits preserve the image | Find claims whose source is missing. | Move one scan and verify only its dependents report a missing source. |

### 30.5 Exchange and audit

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Share one branch of the family with another researcher. | Export and reimport a chosen branch, including adoption and an approximate date. Verify supported relationships and explicit reporting of any lossy fields. |
| 2 | If the opening check passes | Choose which branch and living-person details to share. | Inspect the exported subset against the selection. |
| 2 | If a shared branch drops approximate dates | Show which dates the target format could represent. | Reimport an exact date, a range and an approximate year and compare. |
| 3 | The exported branch has the intended members | Preserve unknown dates during interchange. | Compare an empty date, a range and an approximate year. |
| 4 | Uncertain dates survive the round trip | Tell me which fields the destination cannot represent. | Inspect a deliberately unsupported custom field. |
| 5 | Interchange losses are identified | Import into a clean database and follow the evidence. | Compare source links, relationship types and the chosen branch boundaries. |
