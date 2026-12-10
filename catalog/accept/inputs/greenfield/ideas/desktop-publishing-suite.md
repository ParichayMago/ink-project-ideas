# desktop-publishing-suite — Desktop publishing suite

## Persona

Publication designer who tests changes on a small, repeatable example before asking for more.

## Stack

- Language: C++
- Build: cmake -S . -B build && cmake --build build
- Test: ctest --test-dir build --output-on-failure
- Marker: CMakeLists.txt
- Starter: Start with a CMake C++ executable and a CTest smoke test that prints the project name and a local smoke check.

## Product thinking

I work as a publication designer and need this tool for my local workflow. A magazine designer lays out long, illustrated issues across linked pages and prepares print-ready files. Text flow, typography, anchored objects, bleeds, and print color interact across an entire publication.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Linked spreads** (add) | Lay this article across two spreads and show me where the text runs out of room. | Read across the frame chain, count all paragraphs once, and inspect the overset indicator. Final exercise: Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — facing page order stays visible, the feature changes side, and the original spread pairing returns. | Add a paragraph in the first frame. | See S1 | None new |
| 2 | **Styles and typography** (add) | I want the magazine to look consistent without styling every paragraph by hand. | Edit one shared style and check both spreads plus one intentional local override. Final exercise: Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — it appears as an override, the local italics survive, and only inherited styling remains. | Apply a heading and body style across two spreads. | See S2 | None new |
| 3 | **Master pages and figures** (add) | I need an illustration to stay with its paragraph as the article changes. | Verify its caption, page number, master-page elements, and wrap. Final exercise: Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — other pages keep its original position, inheriting captions update, and the figure returns to its master position. | Insert a page ahead of an anchored figure. | See S3 | None new |
| 4 | **Long-issue navigation** (add) | I need to move sections around in a growing issue. | Check section labels, physical page order and destination of a moved heading. Final exercise: Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — overflow appears on page five, story order stays intact, and remaining overset text is identified. | Create two named sections and move one ahead of the other. | See S4 | None new |
| 5 | **Press proof** (add) | Give me a proof I can check before this goes to print. | Inspect trim and bleed boxes, embedded fonts, image resolution at placed size, and missing assets. Final exercise: Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — effective resolution halves, physical placement stays fixed, and the printed image box matches its stated dimensions. | Reopen the export in another reader. | See S5 | None new |
| 6 | **Baseline grids** (add) | Give a magazine spread a consistent rhythm across columns. | Corresponding body baselines share a grid. Final exercise: Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — its lines snap locally, body text outside stays fixed, and sidebar baselines match adjacent body lines. | Align two columns with different styles. | See S6 | None new |
| 7 | **Tables spanning pages** (add) | Help me lay out a price list that runs for several pages. | Each row occurs once in order. Final exercise: Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — every continuation repeats the header, row ordering remains continuous, and no continuation header remains. | Flow a numbered table across pages. | See S7 | None new |
| 8 | **Color separations** (add) | Help me review exactly which inks this issue will use. | They appear on the intended plates. Final exercise: Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — separations list two spot plates, both objects use one plate, and spot-only patches remain unaffected. | Create a spot-color patch beside a process patch. | See S8 | None new |
| 9 | **Variable-data printing** (add) | Build personalized invitations from one carefully laid out design. | Three correctly named proofs result. Final exercise: Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — the address has no blank gap, overflow is reported against that record, and each proof keeps its own recipient data. | Merge three distinct recipient records. | See S9 | None new |
| 10 | **Production packages** (add) | Help me hand a complete issue to another layout artist. | Required assets resolve. Final exercise: Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — both remain distinct, both images resolve within it, and preflight identifies only the missing link. | Package a spread and open it in a clean profile. | See S10 | None new |

## Session plans

### S1 — Linked spreads (add)

**Turn-1 intent:** Lay this article across two spreads and show me where the text runs out of room.

**Fixtures:** Add a paragraph in the first frame.

**Hidden checks:** Read across the frame chain, count all paragraphs once, and inspect the overset indicator. Final exercise: Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — facing page order stays visible, the feature changes side, and the original spread pairing returns.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Keep paragraphs connected as the first frame fills. | Move a frame boundary and count each paragraph once. |
| If text repeats between frames | Show where the next frame starts reading from the story. | Count the boundary words and paragraphs across a forced spill. |
| Each paragraph appears once | Show where overflow begins. | Shrink the final frame and identify the first hidden word. |
| The start of overflow is visible | Let me insert a frame between two others. | Verify reading order before and after insertion. |
| Inserting a frame preserves reading order | Undo the frame edit without rewriting the article. | Compare source text and frame sequence. |
| The turn-five check passes | Can a spread start on a left-hand page? | Insert a single opening page. Facing page order stays visible. |
| Facing page order stays visible | Help me insert a blank before the feature. | Insert a blank before the feature. The feature changes side. |
| If the turn-six result differs | Can we trace what happens when we insert a single opening page? I expected this result — facing page order stays visible. | Record the discrepancy and retry the same steps after the fix. Confirm that facing page order stays visible. |
| The feature changes side | Next I want to remove the blank. | Remove the blank. The original spread pairing returns. |
| The original spread pairing returns | Can we compare the turn-five example with what happens when we remove the blank? I want to be able to repeat both on the next build. | On the earlier fixture, repeat the turn-five check. Compare source text and frame sequence. Then use the newer fixture to remove the blank and confirm that the original spread pairing returns. |
| Both the earlier workflow and the turn-eight case pass | Make me a foldout proof showing which page falls on each side. | Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — facing page order stays visible, the feature changes side, and the original spread pairing returns. |

### S2 — Styles and typography (add)

**Turn-1 intent:** I want the magazine to look consistent without styling every paragraph by hand.

**Fixtures:** Apply a heading and body style across two spreads.

**Hidden checks:** Edit one shared style and check both spreads plus one intentional local override. Final exercise: Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — it appears as an override, the local italics survive, and only inherited styling remains.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Change the body style once. | Inspect every inheriting paragraph and one local override. |
| If one style edit changes my exception | Show the inherited and locally overridden properties separately. | Change the base size and inspect an overridden size and an inherited color. |
| Inherited and overridden styles are distinguishable | Make a pull quote distinct from the article style. | Edit the quote and check adjacent body text. |
| The quote has its own formatting | Help me find an accidental override. | Change one size locally and locate the difference. |
| Local overrides are identifiable | Reopen the issue with a missing font. | Inspect the substitution notice and which paragraphs reflow. |
| The turn-five check passes | Let me find local style exceptions. | Italicize one phrase over a paragraph style. It appears as an override. |
| It appears as an override | Can we change the paragraph’s base size? | Change the paragraph’s base size. The local italics survive. |
| If the turn-six result differs | Can we trace what happens when we italicize one phrase over a paragraph style? I expected this result — it appears as an override. | Repeat the turn-six test from its starting state. Confirm that it appears as an override. |
| The local italics survive | I’d also like to clear that phrase’s override. | Clear that phrase’s override. Only inherited styling remains. |
| Only inherited styling remains | Can we keep a regression case for what happens when we clear that phrase’s override? I’d like it exercised alongside the opening example. | On the earlier fixture, repeat the turn-one check. Apply a heading and body style across two spreads. Edit one shared style and check both spreads plus one intentional local override. Then use the newer fixture to clear that phrase’s override and confirm that only inherited styling remains. |
| Both the earlier workflow and the turn-eight case pass | Give the editor a list of the intentional local style exceptions. | Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — it appears as an override, the local italics survive, and only inherited styling remains. |

### S3 — Master pages and figures (add)

**Turn-1 intent:** I need an illustration to stay with its paragraph as the article changes.

**Fixtures:** Insert a page ahead of an anchored figure.

**Hidden checks:** Verify its caption, page number, master-page elements, and wrap. Final exercise: Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — other pages keep its original position, inheriting captions update, and the figure returns to its master position.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Keep the caption with its figure when text moves. | Add two paragraphs before the anchor. |
| If the picture and caption split apart | Keep their attachment visible when the anchor moves. | Push the figure across a spread and check both items’ pages. |
| Figure and caption stay together | Override one master item on one page. | Change the master and compare inherited and overridden pages. |
| A page override behaves predictably | Show when a figure pushes text off the spread. | Enlarge the figure and inspect the overflow location. |
| Overset pictures and text are identifiable | Undo a spread insertion. | Verify anchors, page numbering and master assignment. |
| The turn-five check passes | Can a figure override its master on one page? | Move a master figure locally. Other pages keep its original position. |
| Other pages keep its original position | Now I’d like to edit the master caption. | Edit the master caption. Inheriting captions update. |
| If the turn-six result differs | Can we trace what happens when we move a master figure locally? I expected this result — other pages keep its original position. | Capture the failing case, then repeat it once after the change. Confirm that other pages keep its original position. |
| Inheriting captions update | Now help me reset the local placement. | Reset the local placement. The figure returns to its master position. |
| The figure returns to its master position | Can we keep the turn-three example working when we reset the local placement? Give me a repeatable check for both. | On the earlier fixture, repeat the turn-three check. Change the master and compare inherited and overridden pages. Then use the newer fixture to reset the local placement and confirm that the figure returns to its master position. |
| Both the earlier workflow and the turn-eight case pass | Show a production assistant which figure properties still inherit. | Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — other pages keep its original position, inheriting captions update, and the figure returns to its master position. |

### S4 — Long-issue navigation (add)

**Turn-1 intent:** I need to move sections around in a growing issue.

**Fixtures:** Create two named sections and move one ahead of the other.

**Hidden checks:** Check section labels, physical page order and destination of a moved heading. Final exercise: Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — overflow appears on page five, story order stays intact, and remaining overset text is identified.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Start the front matter with its own numbering. | Inspect labels versus physical page order. |
| If the contents list jumps to the old section | Trace its entry to the moved heading. | Reorder two sections and follow both links in the regenerated list. |
| Section labels and physical pages are clear | Keep a cross-reference correct after reordering. | Check its visible page number and destination. |
| Cross-references follow reordered headings | Build a contents page from section headings. | Insert a section and verify the regenerated order. |
| The contents page reflects the issue order | Omit one spread from a review proof. | Compare review page count with the intact source issue. |
| The turn-five check passes | Let me follow a story across nonadjacent pages. | Link pages two and five. Overflow appears on page five. |
| Overflow appears on page five | What happens if we insert a page between them? | Insert a page between them. Story order stays intact. |
| If the turn-six result differs | Can we trace what happens when we link pages two and five? I expected this result — overflow appears on page five. | Keep the original input and rerun the smallest failing step after the repair. Confirm that overflow appears on page five. |
| Story order stays intact | Can we unlink the final frame? | Unlink the final frame. Remaining overset text is identified. |
| Remaining overset text is identified | Let’s keep a regression for the turn-four change alongside this case. It should catch a change where we unlink the final frame and lose the expected result. | On the earlier fixture, repeat the turn-four check. Insert a section and verify the regenerated order. Then use the newer fixture to unlink the final frame and confirm that remaining overset text is identified. |
| Both the earlier workflow and the turn-eight case pass | Give me a story map from its opening to the final linked frame. | Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — overflow appears on page five, story order stays intact, and remaining overset text is identified. |

### S5 — Press proof (add)

**Turn-1 intent:** Give me a proof I can check before this goes to print.

**Fixtures:** Reopen the export in another reader.

**Hidden checks:** Inspect trim and bleed boxes, embedded fonts, image resolution at placed size, and missing assets. Final exercise: Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — effective resolution halves, physical placement stays fixed, and the printed image box matches its stated dimensions.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Show me the image at its effective print resolution. | Place one image twice at different scales and compare warnings. |
| If exported text shifts on another machine | Identify which font the exported page actually uses. | Inspect embedded font information and compare a known line break. |
| Placed image resolution is clear | Let me see bleed beyond the trim edge. | Inspect a full-bleed patch at all four corners. |
| Bleed extends to the intended edges | Find fonts that would be substituted in the proof. | Use a missing font fixture and inspect the preflight. |
| Preflight lists the missing or substituted fonts | Export the corrected issue and repeat preflight. | Check page boxes, expected fonts and image coverage externally. |
| The turn-five check passes | Can we proof an image at final scale? | Double an image’s placed width. Effective resolution halves. |
| Effective resolution halves | Help me replace it with a double-resolution source. | Replace it with a double-resolution source. Physical placement stays fixed. |
| If the turn-six result differs | Can we trace what happens when we double an image’s placed width? I expected this result — effective resolution halves. | Record the discrepancy and retry the same steps after the fix. Confirm that effective resolution halves. |
| Physical placement stays fixed | Next I want to export the proof. | Export the proof. The printed image box matches its stated dimensions. |
| The printed image box matches its stated dimensions | Can we compare the turn-five example with what happens when we export the proof? I want to be able to repeat both on the next build. | On the earlier fixture, repeat the turn-five check. Check page boxes, expected fonts and image coverage externally. Then use the newer fixture to export the proof and confirm that the printed image box matches its stated dimensions. |
| Both the earlier workflow and the turn-eight case pass | Prepare a press proof with the placed size and effective image resolution. | Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — effective resolution halves, physical placement stays fixed, and the printed image box matches its stated dimensions. |

### S6 — Baseline grids (add)

**Turn-1 intent:** Give a magazine spread a consistent rhythm across columns.

**Fixtures:** Align two columns with different styles.

**Hidden checks:** Corresponding body baselines share a grid. Final exercise: Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — its lines snap locally, body text outside stays fixed, and sidebar baselines match adjacent body lines.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Corresponding body baselines share a grid | Let a heading escape the grid. | Override its style. Following body text realigns. |
| If text drifts below the grid | Show line origins and baseline offsets. | Compare the first and last lines across columns. |
| Following body text realigns | Compare two grid spacings. | Change the step. Overset text is reported. |
| Overset text is reported | Align captions across facing pages. | Inspect page origins. Their baselines share the chosen reference. |
| Their baselines share the chosen reference | Print a grid proof. | Measure several baselines independently. |
| The turn-five check passes | Can a sidebar use a different baseline? | Apply a local grid inside one frame. Its lines snap locally. |
| Its lines snap locally | Can we move the frame down one grid step? | Move the frame down one grid step. Body text outside stays fixed. |
| If the turn-six result differs | Can we trace what happens when we apply a local grid inside one frame? I expected this result — its lines snap locally. | Repeat the turn-six test from its starting state. Confirm that its lines snap locally. |
| Body text outside stays fixed | I’d also like to return to the document grid. | Return to the document grid. Sidebar baselines match adjacent body lines. |
| Sidebar baselines match adjacent body lines | Can we keep a regression case for what happens when we return to the document grid? I’d like it exercised alongside the opening example. | On the earlier fixture, repeat the turn-one check. Align two columns with different styles. Corresponding body baselines share a grid. Then use the newer fixture to return to the document grid and confirm that sidebar baselines match adjacent body lines. |
| Both the earlier workflow and the turn-eight case pass | Show the sidebar and body baselines on the same spread. | Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — its lines snap locally, body text outside stays fixed, and sidebar baselines match adjacent body lines. |

### S7 — Tables spanning pages (add)

**Turn-1 intent:** Help me lay out a price list that runs for several pages.

**Fixtures:** Flow a numbered table across pages.

**Hidden checks:** Each row occurs once in order. Final exercise: Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — every continuation repeats the header, row ordering remains continuous, and no continuation header remains.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Each row occurs once in order | Repeat column headers. | Inspect later pages. The heading repeats without becoming data. |
| If a row repeats at the break | Show the consumed row range per frame. | Compare the last row before the break with the next page. |
| The heading repeats without becoming data | Keep one row unbroken. | Enlarge a cell. Its row moves or flags overflow explicitly. |
| Its row moves or flags overflow explicitly | Align decimal values. | Compare values of different widths. Decimal marks line up. |
| Decimal marks line up | Export the table proof. | Check the first, final and page-boundary rows. |
| The turn-five check passes | Can a table carry its header past two breaks? | Flow one table across three pages. Every continuation repeats the header. |
| Every continuation repeats the header | Now I’d like to enlarge a row near a break. | Enlarge a row near a break. Row ordering remains continuous. |
| If the turn-six result differs | Can we trace what happens when we flow one table across three pages? I expected this result — every continuation repeats the header. | Capture the failing case, then repeat it once after the change. Confirm that every continuation repeats the header. |
| Row ordering remains continuous | Now help me shorten the table to one page. | Shorten the table to one page. No continuation header remains. |
| No continuation header remains | Can we keep the turn-three example working when we shorten the table to one page? Give me a repeatable check for both. | On the earlier fixture, repeat the turn-three check. Enlarge a cell. Its row moves or flags overflow explicitly. Then use the newer fixture to shorten the table to one page and confirm that no continuation header remains. |
| Both the earlier workflow and the turn-eight case pass | Give me a three-page proof with the repeated headers marked. | Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — every continuation repeats the header, row ordering remains continuous, and no continuation header remains. |

### S8 — Color separations (add)

**Turn-1 intent:** Help me review exactly which inks this issue will use.

**Fixtures:** Create a spot-color patch beside a process patch.

**Hidden checks:** They appear on the intended plates. Final exercise: Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — separations list two spot plates, both objects use one plate, and spot-only patches remain unaffected.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| They appear on the intended plates | Overprint a black label. | Compare knockout and overprint. The underlying plate coverage differs. |
| If the spot color becomes process | Trace its swatch through output. | Inspect the separation list in an independent reader. |
| The underlying plate coverage differs | Rename a shared spot swatch. | Check page elements. All use the same updated plate. |
| All use the same updated plate | Flag excessive ink coverage. | Test a known solid build. The flagged region matches the threshold. |
| The flagged region matches the threshold | Deliver separated proofs. | Compare plate names and registration marks across pages. |
| The turn-five check passes | Let me see an accidental spot plate. | Create a near-identical named spot ink. Separations list two spot plates. |
| Separations list two spot plates | What happens if we merge the intended aliases? | Merge the intended aliases. Both objects use one plate. |
| If the turn-six result differs | Can we trace what happens when we create a near-identical named spot ink? I expected this result — separations list two spot plates. | Keep the original input and rerun the smallest failing step after the repair. Confirm that separations list two spot plates. |
| Both objects use one plate | Can we toggle just the black plate? | Toggle just the black plate. Spot-only patches remain unaffected. |
| Spot-only patches remain unaffected | Let’s keep a regression for the turn-four change alongside this case. It should catch a change where we toggle just the black plate and lose the expected result. | On the earlier fixture, repeat the turn-four check. Test a known solid build. The flagged region matches the threshold. Then use the newer fixture to toggle just the black plate and confirm that spot-only patches remain unaffected. |
| Both the earlier workflow and the turn-eight case pass | Make a plate-by-plate proof after the spot inks are merged. | Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — separations list two spot plates, both objects use one plate, and spot-only patches remain unaffected. |

### S9 — Variable-data printing (add)

**Turn-1 intent:** Build personalized invitations from one carefully laid out design.

**Fixtures:** Merge three distinct recipient records.

**Hidden checks:** Three correctly named proofs result. Final exercise: Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — the address has no blank gap, overflow is reported against that record, and each proof keeps its own recipient data.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Three correctly named proofs result | Handle an unusually long name. | Preview the record. Overflow or fitting is explicit. |
| If names cross records | Show which row feeds each frame. | Compare repeated surnames with different addresses. |
| Overflow or fitting is explicit | Skip an optional address line. | Use a missing field. No stray blank paragraph remains. |
| No stray blank paragraph remains | Include a record-specific image. | Inspect two same-named assets. Each recipient gets the correct picture. |
| Each recipient gets the correct picture | Reprint one record independently. | Compare it with its page in the full run. |
| The turn-five check passes | Can empty fields collapse cleanly? | Merge a record lacking a second address line. The address has no blank gap. |
| The address has no blank gap | Help me merge a very long surname. | Merge a very long surname. Overflow is reported against that record. |
| If the turn-six result differs | Can we trace what happens when we merge a record lacking a second address line? I expected this result — the address has no blank gap. | Record the discrepancy and retry the same steps after the fix. Confirm that the address has no blank gap. |
| Overflow is reported against that record | Next I want to reorder the input records. | Reorder the input records. Each proof keeps its own recipient data. |
| Each proof keeps its own recipient data | Can we compare the turn-five example with what happens when we reorder the input records? I want to be able to repeat both on the next build. | On the earlier fixture, repeat the turn-five check. Compare it with its page in the full run. Then use the newer fixture to reorder the input records and confirm that each proof keeps its own recipient data. |
| Both the earlier workflow and the turn-eight case pass | Give me proof sheets for the empty address and the long surname. | Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — the address has no blank gap, overflow is reported against that record, and each proof keeps its own recipient data. |

### S10 — Production packages (add)

**Turn-1 intent:** Help me hand a complete issue to another layout artist.

**Fixtures:** Package a spread and open it in a clean profile.

**Hidden checks:** Required assets resolve. Final exercise: Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — both remain distinct, both images resolve within it, and preflight identifies only the missing link.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Required assets resolve | Identify restricted or missing fonts. | Inspect the inventory. Unresolved resources are reported. |
| If a placed image disappears | Show which relative path the package expects. | Move the bundle to a different parent folder. |
| Unresolved resources are reported | Include only used images. | Add an unused asset. It is distinguishable from required files. |
| It is distinguishable from required files | Pin the correct image revision. | Replace a same-named file. A mismatch is visible. |
| A mismatch is visible | Produce the handoff proof. | Compare rendered spreads, links and manifest checksums. |
| The turn-five check passes | Can production relink a renamed image? | Package two images sharing a basename. Both remain distinct. |
| Both remain distinct | Can we relocate the package? | Relocate the package. Both images resolve within it. |
| If the turn-six result differs | Can we trace what happens when we package two images sharing a basename? I expected this result — both remain distinct. | Repeat the turn-six test from its starting state. Confirm that both remain distinct. |
| Both images resolve within it | I’d also like to remove one image in a test copy. | Remove one image in a test copy. Preflight identifies only the missing link. |
| Preflight identifies only the missing link | Can we keep a regression case for what happens when we remove one image in a test copy? I’d like it exercised alongside the opening example. | On the earlier fixture, repeat the turn-one check. Package a spread and open it in a clean profile. Required assets resolve. Then use the newer fixture to remove one image in a test copy and confirm that preflight identifies only the missing link. |
| Both the earlier workflow and the turn-eight case pass | Prepare the issue package so another designer can locate both same-named images. | Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — both remain distinct, both images resolve within it, and preflight identifies only the missing link. |

[Source idea](https://github.com/ParichayMago/ink-project-ideas/blob/main/large-projects/documents.md#22-desktop-publishing-suite)
