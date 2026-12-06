# Documents, publishing, and knowledge tools

[Browse all 50 projects](README.md)

## 21. Reflowable ebook reader

A reader can change type size, follow footnotes, and keep annotations across editions and devices.

**Engineering depth.** Pagination, bidirectional shaping, accessibility order, and stable text anchors all depend on the layout engine.

| Milestone | Example opening prompt | What to check after the response |
| --- | --- | --- |
| 1. Reading layout | Make this illustrated chapter comfortable at several text sizes. | Reflow the same chapter in a narrow and wide window. Verify text order, image captions, and reachability of every paragraph. |
| 2. Navigation and notes | I want to follow a footnote and land back on the sentence I left. | Highlight a repeated phrase in its second occurrence, follow a note and return, then resize. Verify the same occurrence is selected. |
| 3. Edition changes | Help me bring my notes to a revised copy of the book. | Insert a paragraph before one highlight and delete another highlighted passage. Check the first relocates and the unresolved one is surfaced. |

## 22. Desktop publishing suite

A magazine designer lays out long, illustrated issues across linked pages and prepares print-ready files.

**Engineering depth.** Text flow, typography, anchored objects, bleeds, and print color interact across an entire publication.

| Milestone | Example opening prompt | What to check after the response |
| --- | --- | --- |
| 1. Linked spreads | Lay this article across two spreads and show me where the text runs out of room. | Add a paragraph in the first frame. Read across the frame chain, count all paragraphs once, and inspect the overset indicator. |
| 2. Master pages and figures | I need an illustration to stay with its paragraph as the article changes. | Insert a page ahead of an anchored figure. Verify its caption, page number, master-page elements, and wrap. |
| 3. Press proof | Give me a proof I can check before this goes to print. | Reopen the export in another reader. Inspect trim and bleed boxes, embedded fonts, image resolution at placed size, and missing assets. |

## 23. Variable typeface editor

A type designer draws compatible masters, builds variable fonts, and inspects real text.

**Engineering depth.** Contour correspondence, interpolation, shaping rules, kerning, and export formats constrain each other.

| Milestone | Example opening prompt | What to check after the response |
| --- | --- | --- |
| 1. Draw a small alphabet | Let me draw a few glyphs and see them together in a word. | Enter a word with repeated glyphs, modify one outline and its advance width, and inspect every occurrence and spacing. |
| 2. Interpolate masters | I want a weight slider that doesn’t make the letter twist inside out. | Interpolate at both endpoints and the midpoint. Reverse one contour in a copy and check for an actionable compatibility warning. |
| 3. Shape and deliver | I need the exported font to behave like the proof window. | Install the export in a separate renderer. Compare a kerning pair, a ligature, and three axis positions using the same text and size. |

## 24. Spreadsheet calculation engine

An analyst edits large workbooks and traces the impact of a single formula change.

**Engineering depth.** Incremental dependency graphs, reference rewriting, cycles, sparse storage, and undo are tightly coupled.

| Milestone | Example opening prompt | What to check after the response |
| --- | --- | --- |
| 1. Calculate a sheet | Give me a grid where I can build a budget and follow a total back to its inputs. | Create a diamond-shaped dependency and change its shared input. Verify both branches and the total refresh correctly. |
| 2. Structural edits | I keep inserting rows in a sheet full of mixed references. Make that predictable. | Copy a formula with relative, absolute and mixed references, insert a row, then undo. Compare formulas and values at every step. |
| 3. Scale and recover | I want a long-running workbook to reopen with trustworthy totals. | Edit one cell in a long dependency chain with an unrelated sheet. Compare incremental results with a full rebuild and surface a deliberate cycle. |

## 25. Paginated word processor

An editor revises book-length manuscripts with tracked changes, footnotes, and cross-references.

**Engineering depth.** Logical text positions, visual pages, revision histories, and accessibility order change at different times.

| Milestone | Example opening prompt | What to check after the response |
| --- | --- | --- |
| 1. Long document editing | Help me write chapters that stay navigable as pages move around. | Insert a page of text before a bookmarked heading. Verify outline navigation, selection, and undo reach the same words. |
| 2. Review and reconcile | Two editors touched the same sentence. Let me decide what to keep. | Apply overlapping insertion and deletion suggestions. Accept one, reject the other, and compare the result with the expected sentence. |
| 3. Footnotes and export | I need the PDF page references and footnotes to agree with the manuscript. | Move a long footnote across a page boundary. Check numbering, click-back links and the printed cross-reference after reflow. |

## 26. PDF renderer and annotation editor

A reviewer opens complex drawings, marks them up, and exchanges revisions with other readers.

**Engineering depth.** Page transforms, embedded fonts, transparency, incremental saves, and annotation appearance must line up.

| Milestone | Example opening prompt | What to check after the response |
| --- | --- | --- |
| 1. Page rendering | Let me inspect this technical drawing at any zoom. | Render a fixture with vectors, embedded text, transparency and a rotated crop box. Compare landmarks and layering with a reference render. |
| 2. Precise annotations | I want my callout to point to the same bolt after I rotate the page. | Place a callout at a known point, rotate and zoom, then reopen. Verify the anchor in page coordinates and the independent reader’s display. |
| 3. Revision handling | I receive updated drawings and need to see which comments still apply. | Reorder two pages and replace a third. Check callouts on unchanged pages, surface uncertain matches, and verify the source revision still opens. |

## 27. Local full-text search engine

A researcher indexes a large offline library and can jump from a hit to its original passage.

**Engineering depth.** Incremental extraction, ranking, index segments, cancellations, and stable document identities require more than a search box.

| Milestone | Example opening prompt | What to check after the response |
| --- | --- | --- |
| 1. Index and retrieve | Help me find a quoted phrase across a folder of mixed documents. | Include an exact phrase, a reversed phrase, and the phrase split over a line. Check match policy and passage navigation. |
| 2. Incremental updates | I rename and revise these files constantly. Keep search results current. | Rename one file, replace a second, and delete a third. Confirm no duplicates or stale passages and compare with a fresh index. |
| 3. Explain and recover | Why was this document ranked first, and will the index survive an interruption? | Inspect matched fields for two competing hits, interrupt a rebuild, reopen, and compare final results to an uninterrupted index. |

## 28. Translation workbench

A translator revises long manuals while preserving formatting tags, terminology, and approved translations.

**Engineering depth.** Segment alignment, translation memory, placeholder constraints, and source revisions can silently corrupt deliverables.

| Milestone | Example opening prompt | What to check after the response |
| --- | --- | --- |
| 1. Segment and translate | Put the source and my translation side by side without losing inline markup. | Translate a paragraph containing bold text and a numbered placeholder. Export and check markup nesting and placeholder identity. |
| 2. Translation memory | This manual repeats itself with tiny changes. Help me reuse approved wording. | Approve one segment, then compare an exact duplicate and a near match with a changed number. Verify provenance and the highlighted difference. |
| 3. Revised source | A new manual arrived halfway through. Show me what actually needs another pass. | Insert, split and edit three source segments. Check retained approvals, the review queue, and the rebuilt document’s order. |

## 29. Diagram editor with automatic layout

An engineer maintains large diagrams whose labels and manually positioned regions survive automatic layout.

**Engineering depth.** Port constraints, orthogonal routing, nested groups, incremental layout, and stable identities affect readability.

| Milestone | Example opening prompt | What to check after the response |
| --- | --- | --- |
| 1. Draw and connect | I need to rearrange a process diagram without losing what each arrow connects to. | Move two nodes that have similarly named ports. Verify endpoint identities and that arrows point the right way. |
| 2. Automatic layout | Untangle this crowded group while leaving the rest of the drawing where I put it. | Pin two nodes and lay out a nested group. Compare pinned coordinates, crossings, and edges routed through unrelated nodes. |
| 3. Round-trip and print | Give my teammate an editable diagram and a clean printable version. | Reopen the source and inspect a vector export independently. Match labels, edge direction, group bounds, and text extents at print scale. |

## 30. Genealogy research database

A family historian reconciles conflicting sources while preserving evidence for competing claims.

**Engineering depth.** Identity merges, uncertain dates, multiple parent relationships, citation lineage, and interchange make simple trees inadequate.

| Milestone | Example opening prompt | What to check after the response |
| --- | --- | --- |
| 1. Evidence-backed people | These two records might describe the same person. Help me keep the evidence straight. | Enter two people sharing a name but with different birth claims. Trace each claim to its own source. |
| 2. Merge and undo | I want to try a merge without losing the disagreement between records. | Merge the two people, preserve both claims, and undo. Check relationship counts, source links, and original IDs. |
| 3. Exchange and audit | Share one branch of the family with another researcher. | Export and reimport a chosen branch, including adoption and an approximate date. Verify supported relationships and explicit reporting of any lossy fields. |
