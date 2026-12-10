# variable-typeface-editor — Variable typeface editor

## Persona

Type designer who tests changes on a small, repeatable example before asking for more.

## Stack

- Language: C++
- Build: cmake -S . -B build && cmake --build build
- Test: ctest --test-dir build --output-on-failure
- Marker: CMakeLists.txt
- Starter: Start with a CMake C++ executable and a CTest smoke test that prints the project name and a local smoke check.

## Product thinking

I work as a type designer and need this tool for my local workflow. A type designer draws compatible masters, builds variable fonts, and inspects real text. Contour correspondence, interpolation, shaping rules, kerning, and export formats constrain each other.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Draw a small alphabet** (add) | Let me draw a few glyphs and see them together in a word. | Enter a word with repeated glyphs, modify one outline and its advance width, and inspect every occurrence and spacing. Final exercise: Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — the counter is open in the filled preview, winding changes are visible in the fill, and the open counter returns. | Enter a word with repeated glyphs, modify one outline and its advance width, and inspect every occurrence and spacing. | See S1 | None new |
| 2 | **Spacing and kerning** (add) | This word looks uneven even though the letters are individually fine. | Compare the gaps in AV and VA at the same font size before and after a pair adjustment. Final exercise: Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — only the target pair spacing changes, the reverse pair stays independent, and class spacing resumes. | Set up a proof containing AV, VA and straight-sided letters. | See S2 | None new |
| 3 | **Interpolate masters** (add) | I want a weight slider that doesn’t make the letter twist inside out. | Reverse one contour in a copy and check for an actionable compatibility warning. Final exercise: Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — the contour mismatch is identified, interpolation becomes available, and corresponding landmarks fall between both masters. | Interpolate at both endpoints and the midpoint. | See S3 | None new |
| 4 | **Diacritics and components** (add) | I need accented letters that stay consistent as the alphabet changes. | Move the base and compare mark position with its intended anchor at both weights. Final exercise: Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — both anchors are used, the acute moves alone, and each accent resolves against that base. | Build an accented glyph from a base and mark. | See S4 | None new |
| 5 | **Shape and deliver** (add) | I need the exported font to behave like the proof window. | Compare a kerning pair, a ligature, and three axis positions using the same text and size. Final exercise: Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — the ligature consumes two letters only, two letter glyphs return, and its character sequence stays intact. | Install the export in a separate renderer. | See S5 | None new |
| 6 | **Glyph construction tools** (add) | Help a designer build families of related outlines efficiently. | A shared edit updates both. Final exercise: Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — the node coordinates stay fixed, the opposite node stays fixed, and the original curve returns. | Derive two glyphs from a common stem. | See S6 | None new |
| 7 | **OpenType feature authoring** (add) | I want the typeface to choose contextually appropriate letterforms. | Only its intended context substitutes. Final exercise: Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — the expected glyph sequence appears, the trace reveals the changed matching step, and its substitutions are absent from the trace. | Define a contextual alternate. | See S7 | None new |
| 8 | **Small-size rendering** (add) | Make this type readable at low pixel sizes. | Stroke widths can be compared per size. Final exercise: Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — both bitmaps identify their pixel size, coverage changes are visible, and the first bitmap is reproduced. | Render a stem ladder at three small sizes. | See S8 | None new |
| 9 | **Multiscript marks** (add) | Let me design a script whose combining marks need careful positioning. | They sit on the intended anchors. Final exercise: Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — the mark attaches to its intended base, the mark stays with the same base, and both positions remain inspectable in glyph order. | Attach two distinct marks to a base. | See S9 | None new |
| 10 | **Font family QA** (add) | Help me spot regressions across a type family before publishing. | Each labeled cell renders its requested instance. Final exercise: Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — baseline differences are measurable, the report names the affected weight, and the line-height discrepancy clears. | Build a gallery across masters and axes. | See S10 | None new |

## Session plans

### S1 — Draw a small alphabet (add)

**Turn-1 intent:** Let me draw a few glyphs and see them together in a word.

**Fixtures:** Enter a word with repeated glyphs, modify one outline and its advance width, and inspect every occurrence and spacing.

**Hidden checks:** Enter a word with repeated glyphs, modify one outline and its advance width, and inspect every occurrence and spacing. Final exercise: Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — the counter is open in the filled preview, winding changes are visible in the fill, and the open counter returns.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Let me set a baseline and advance independently. | Move an outline and check that spacing behaves as chosen. |
| If changing spacing changes the outline | Keep the advance edit separate from the contour edit. | Compare node coordinates and the next letter’s origin. |
| Neighbor spacing changes predictably | Give me smooth handles at this curved join. | Inspect continuity at a large zoom. |
| The curve is smooth at large zoom | Edit a repeated letter in context. | Compare all appearances and neighboring spacing. |
| A shared outline updates all occurrences | Save and reopen an unfinished glyph. | Check contour order, nodes and advance width. |
| The turn-five check passes | Can a counter survive path edits? | Draw an O with an inner contour. The counter is open in the filled preview. |
| The counter is open in the filled preview | Can we reverse only the inner contour? | Reverse only the inner contour. Winding changes are visible in the fill. |
| If the turn-six result differs | Can we trace what happens when we draw an O with an inner contour? I expected this result — the counter is open in the filled preview. | Repeat the turn-six test from its starting state. Confirm that the counter is open in the filled preview. |
| Winding changes are visible in the fill | I’d also like to undo the reversal. | Undo the reversal. The open counter returns. |
| The open counter returns | Can we keep a regression case for what happens when we undo the reversal? I’d like it exercised alongside the opening example. | On the earlier fixture, repeat the turn-one check. Enter a word with repeated glyphs, modify one outline and its advance width, and inspect every occurrence and spacing. Then use the newer fixture to undo the reversal and confirm that the open counter returns. |
| Both the earlier workflow and the turn-eight case pass | Give me a specimen that exposes the counter winding under fill. | Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — the counter is open in the filled preview, winding changes are visible in the fill, and the open counter returns. |

### S2 — Spacing and kerning (add)

**Turn-1 intent:** This word looks uneven even though the letters are individually fine.

**Fixtures:** Set up a proof containing AV, VA and straight-sided letters.

**Hidden checks:** Compare the gaps in AV and VA at the same font size before and after a pair adjustment. Final exercise: Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — only the target pair spacing changes, the reverse pair stays independent, and class spacing resumes.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Change a sidebearing without disturbing outlines. | Inspect glyph bounds and advance in the proof. |
| If fixing AV also shifts VA | Show which pair or class adjustment is winning. | Compare both pairs against their unkerned distances. |
| Sidebearing edits leave outlines unchanged | Adjust the AV pair independently of VA. | Compare measured pair distances. |
| Direction-specific pairs behave separately | Group similar letters for spacing. | Add a class member and inspect a deliberate exception. |
| Class exceptions stay in effect | Print a spacing proof at reading size. | Compare problematic pairs against the editor’s rendering. |
| The turn-five check passes | Let me compare a pair in context. | Kern AV between two neutral letters. Only the target pair spacing changes. |
| Only the target pair spacing changes | Now I’d like to switch to a word containing VA. | Switch to a word containing VA. The reverse pair stays independent. |
| If the turn-six result differs | Can we trace what happens when we kern AV between two neutral letters? I expected this result — only the target pair spacing changes. | Capture the failing case, then repeat it once after the change. Confirm that only the target pair spacing changes. |
| The reverse pair stays independent | Now help me remove the AV exception. | Remove the AV exception. Class spacing resumes. |
| Class spacing resumes | Can we keep the turn-three example working when we remove the AV exception? Give me a repeatable check for both. | On the earlier fixture, repeat the turn-three check. Compare measured pair distances. Then use the newer fixture to remove the AV exception and confirm that class spacing resumes. |
| Both the earlier workflow and the turn-eight case pass | Show me the kerned pair in at least two neutral contexts. | Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — only the target pair spacing changes, the reverse pair stays independent, and class spacing resumes. |

### S3 — Interpolate masters (add)

**Turn-1 intent:** I want a weight slider that doesn’t make the letter twist inside out.

**Fixtures:** Interpolate at both endpoints and the midpoint.

**Hidden checks:** Reverse one contour in a copy and check for an actionable compatibility warning. Final exercise: Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — the contour mismatch is identified, interpolation becomes available, and corresponding landmarks fall between both masters.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Show me which contours correspond between masters. | Select a counter and find its matching outline. |
| If the midpoint outline crosses itself | Help me match the starting points and directions of the two contours. | Inspect the midpoint and endpoints after repairing one counter. |
| Master correspondence is visible | Help me repair a mismatched start point. | Rotate point order and inspect the midpoint shape. |
| The repaired midpoint looks sensible | Check interpolation at more than the default weight. | Compare quarter and three-quarter positions for crossings. |
| Interior axis positions interpolate cleanly | Keep the axis endpoints exactly the drawn masters. | Compare exported endpoint outlines with both sources. |
| The turn-five check passes | Can I inspect a master incompatibility? | Add one point on only one master. The contour mismatch is identified. |
| The contour mismatch is identified | What happens if we add a corresponding point on the other? | Add a corresponding point on the other. Interpolation becomes available. |
| If the turn-six result differs | Can we trace what happens when we add one point on only one master? I expected this result — the contour mismatch is identified. | Keep the original input and rerun the smallest failing step after the repair. Confirm that the contour mismatch is identified. |
| Interpolation becomes available | Can we sample the midpoint? | Sample the midpoint. Corresponding landmarks fall between both masters. |
| Corresponding landmarks fall between both masters | Let’s keep a regression for the turn-four change alongside this case. It should catch a change where we sample the midpoint and lose the expected result. | On the earlier fixture, repeat the turn-four check. Compare quarter and three-quarter positions for crossings. Then use the newer fixture to sample the midpoint and confirm that corresponding landmarks fall between both masters. |
| Both the earlier workflow and the turn-eight case pass | Give me a midpoint specimen with corresponding landmarks visible. | Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — the contour mismatch is identified, interpolation becomes available, and corresponding landmarks fall between both masters. |

### S4 — Diacritics and components (add)

**Turn-1 intent:** I need accented letters that stay consistent as the alphabet changes.

**Fixtures:** Build an accented glyph from a base and mark.

**Hidden checks:** Move the base and compare mark position with its intended anchor at both weights. Final exercise: Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — both anchors are used, the acute moves alone, and each accent resolves against that base.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Move the anchor once on the base. | Inspect several dependent composites. |
| If an accent stays behind the base | Follow the mark attachment in each master. | Move a base anchor and inspect the composite at both axis endpoints. |
| Attached marks follow their anchors | Handle a stacked pair of accents. | Check separation and anchor attachment at both master weights. |
| Stacked accents remain distinct | Keep a special-case accent adjustable. | Edit one composite and inspect other glyphs. |
| An exceptional composite can be edited independently | Reopen a font with nested components. | Compare composed bounds and detect a deliberately circular reference. |
| The turn-five check passes | Let me stack two accents. | Attach an acute above a base and a dot below. Both anchors are used. |
| Both anchors are used | Help me move only the top anchor. | Move only the top anchor. The acute moves alone. |
| If the turn-six result differs | Can we trace what happens when we attach an acute above a base and a dot below? I expected this result — both anchors are used. | Record the discrepancy and retry the same steps after the fix. Confirm that both anchors are used. |
| The acute moves alone | Next I want to substitute another base glyph. | Substitute another base glyph. Each accent resolves against that base. |
| Each accent resolves against that base | Can we compare the turn-five example with what happens when we substitute another base glyph? I want to be able to repeat both on the next build. | On the earlier fixture, repeat the turn-five check. Compare composed bounds and detect a deliberately circular reference. Then use the newer fixture to substitute another base glyph and confirm that each accent resolves against that base. |
| Both the earlier workflow and the turn-eight case pass | Show the top and bottom mark anchors on both bases. | Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — both anchors are used, the acute moves alone, and each accent resolves against that base. |

### S5 — Shape and deliver (add)

**Turn-1 intent:** I need the exported font to behave like the proof window.

**Fixtures:** Install the export in a separate renderer.

**Hidden checks:** Compare a kerning pair, a ligature, and three axis positions using the same text and size. Final exercise: Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — the ligature consumes two letters only, two letter glyphs return, and its character sequence stays intact.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Let me turn the ligature on and off in the proof. | Compare glyph sequence and total advances. |
| If the installed font ignores the ligature | Show whether its shaping rule reached the exported font. | Shape the same word with the feature explicitly enabled and disabled. |
| The ligature switch works | Export only the axes that are ready. | Inspect the resulting font’s axis names, ranges and defaults. |
| The exported axes have the intended bounds | Make a compact proof for another designer. | Include ligature, kerning exception and accented glyph at three weights. |
| The proof includes the difficult cases | Reopen the installed font in a separate shaping engine. | Compare glyph IDs or names, clusters and advances with the proof. |
| The turn-five check passes | Can I test a ligature next to punctuation? | Shape fi followed by a comma. The ligature consumes two letters only. |
| The ligature consumes two letters only | Can we disable the ligature feature? | Disable the ligature feature. Two letter glyphs return. |
| If the turn-six result differs | Can we trace what happens when we shape fi followed by a comma? I expected this result — the ligature consumes two letters only. | Repeat the turn-six test from its starting state. Confirm that the ligature consumes two letters only. |
| Two letter glyphs return | I’d also like to copy the original text from the specimen. | Copy the original text from the specimen. Its character sequence stays intact. |
| Its character sequence stays intact | Can we keep a regression case for what happens when we copy the original text from the specimen? I’d like it exercised alongside the opening example. | On the earlier fixture, repeat the turn-one check. Install the export in a separate renderer. Compare a kerning pair, a ligature, and three axis positions using the same text and size. Then use the newer fixture to copy the original text from the specimen and confirm that its character sequence stays intact. |
| Both the earlier workflow and the turn-eight case pass | Give me a text sample I can shape with ligatures on and off. | Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — the ligature consumes two letters only, two letter glyphs return, and its character sequence stays intact. |

### S6 — Glyph construction tools (add)

**Turn-1 intent:** Help a designer build families of related outlines efficiently.

**Fixtures:** Derive two glyphs from a common stem.

**Hidden checks:** A shared edit updates both. Final exercise: Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — the node coordinates stay fixed, the opposite node stays fixed, and the original curve returns.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| A shared edit updates both | Round a corner by a measured amount. | Inspect neighboring edges. The radius remains tangent. |
| If a shared edit flattens local details | Show shared and local geometry separately. | Compare the common stem and unique terminals. |
| The radius remains tangent | Overlap two shapes deliberately. | Union them. The silhouette stays intact. |
| The silhouette stays intact | Keep contour winding consistent. | Inspect nested counters. Holes remain open. |
| Holes remain open | Reopen editable construction history. | Change one source shape and compare all dependents. |
| The turn-five check passes | Let me snap handles without moving nodes. | Constrain one tangent horizontally. The node coordinates stay fixed. |
| The node coordinates stay fixed | Now I’d like to shorten just that handle. | Shorten just that handle. The opposite node stays fixed. |
| If the turn-six result differs | Can we trace what happens when we constrain one tangent horizontally? I expected this result — the node coordinates stay fixed. | Capture the failing case, then repeat it once after the change. Confirm that the node coordinates stay fixed. |
| The opposite node stays fixed | Now help me undo the constraint and resize. | Undo the constraint and resize. The original curve returns. |
| The original curve returns | Can we keep the turn-three example working when we undo the constraint and resize? Give me a repeatable check for both. | On the earlier fixture, repeat the turn-three check. Union them. The silhouette stays intact. Then use the newer fixture to undo the constraint and resize and confirm that the original curve returns. |
| Both the earlier workflow and the turn-eight case pass | Make a curve comparison that leaves the original node positions visible. | Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — the node coordinates stay fixed, the opposite node stays fixed, and the original curve returns. |

### S7 — OpenType feature authoring (add)

**Turn-1 intent:** I want the typeface to choose contextually appropriate letterforms.

**Fixtures:** Define a contextual alternate.

**Hidden checks:** Only its intended context substitutes. Final exercise: Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — the expected glyph sequence appears, the trace reveals the changed matching step, and its substitutions are absent from the trace.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Only its intended context substitutes | Add a discretionary ligature. | Toggle the feature. Default spelling is recoverable. |
| If ordinary words acquire the alternate | Show the exact matching glyph sequence. | Compare positive and negative text fixtures. |
| Default spelling is recoverable | Control rule ordering. | Use overlapping rules. The documented priority is visible. |
| The documented priority is visible | Test a mixed-script word. | Compare each script run. Unrelated glyphs remain unchanged. |
| Unrelated glyphs remain unchanged | Export and shape externally. | Compare glyph sequences and cluster boundaries. |
| The turn-five check passes | Can features interact in a known order? | Apply a substitution before a ligature rule. The expected glyph sequence appears. |
| The expected glyph sequence appears | What happens if we reverse the test rules? | Reverse the test rules. The trace reveals the changed matching step. |
| If the turn-six result differs | Can we trace what happens when we apply a substitution before a ligature rule? I expected this result — the expected glyph sequence appears. | Keep the original input and rerun the smallest failing step after the repair. Confirm that the expected glyph sequence appears. |
| The trace reveals the changed matching step | Can we disable one feature? | Disable one feature. Its substitutions are absent from the trace. |
| Its substitutions are absent from the trace | Let’s keep a regression for the turn-four change alongside this case. It should catch a change where we disable one feature and lose the expected result. | On the earlier fixture, repeat the turn-four check. Compare each script run. Unrelated glyphs remain unchanged. Then use the newer fixture to disable one feature and confirm that its substitutions are absent from the trace. |
| Both the earlier workflow and the turn-eight case pass | Show me a shaping trace for the two competing rule orders. | Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — the expected glyph sequence appears, the trace reveals the changed matching step, and its substitutions are absent from the trace. |

### S8 — Small-size rendering (add)

**Turn-1 intent:** Make this type readable at low pixel sizes.

**Fixtures:** Render a stem ladder at three small sizes.

**Hidden checks:** Stroke widths can be compared per size. Final exercise: Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — both bitmaps identify their pixel size, coverage changes are visible, and the first bitmap is reproduced.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Stroke widths can be compared per size | Tune a horizontal feature separately. | Inspect baseline rows. The adjustment affects the selected height. |
| If one stem vanishes | Show its alignment relative to the pixel grid. | Compare hinted and unhinted grayscale renders. |
| The adjustment affects the selected height | Compare dark and light backgrounds. | Hold scale fixed. Rendering differences remain attributable. |
| Rendering differences remain attributable | Keep large-size outlines intact. | Zoom back in. Original geometry remains unchanged. |
| Original geometry remains unchanged | Export a size proof. | Compare reference words at each exact pixel size. |
| The turn-five check passes | Can I compare a glyph across pixel sizes? | Rasterize a stem at adjacent sizes. Both bitmaps identify their pixel size. |
| Both bitmaps identify their pixel size | Help me shift the origin half a pixel. | Shift the origin half a pixel. Coverage changes are visible. |
| If the turn-six result differs | Can we trace what happens when we rasterize a stem at adjacent sizes? I expected this result — both bitmaps identify their pixel size. | Record the discrepancy and retry the same steps after the fix. Confirm that both bitmaps identify their pixel size. |
| Coverage changes are visible | Next I want to restore the original origin. | Restore the original origin. The first bitmap is reproduced. |
| The first bitmap is reproduced | Can we compare the turn-five example with what happens when we restore the original origin? I want to be able to repeat both on the next build. | On the earlier fixture, repeat the turn-five check. Compare reference words at each exact pixel size. Then use the newer fixture to restore the original origin and confirm that the first bitmap is reproduced. |
| Both the earlier workflow and the turn-eight case pass | Give me a pixel specimen labeled by size and subpixel origin. | Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — both bitmaps identify their pixel size, coverage changes are visible, and the first bitmap is reproduced. |

### S9 — Multiscript marks (add)

**Turn-1 intent:** Let me design a script whose combining marks need careful positioning.

**Fixtures:** Attach two distinct marks to a base.

**Hidden checks:** They sit on the intended anchors. Final exercise: Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — the mark attaches to its intended base, the mark stays with the same base, and both positions remain inspectable in glyph order.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| They sit on the intended anchors | Handle alternate base forms. | Change the contextual glyph. The mark follows its new base. |
| If marks stack at the same point | Show mark-to-base and mark-to-mark anchors. | Compare one-mark and two-mark clusters. |
| The mark follows its new base | Inspect right-to-left runs. | Mix punctuation and digits. Cluster order remains readable. |
| Cluster order remains readable | Fit line metrics to tall combinations. | Test a tall stack. It avoids unintended clipping. |
| It avoids unintended clipping | Proof in another shaper. | Compare positions and advances of named clusters. |
| The turn-five check passes | Let me place a mark in right-to-left text. | Shape a short marked run. The mark attaches to its intended base. |
| The mark attaches to its intended base | Can we insert neutral punctuation? | Insert neutral punctuation. The mark stays with the same base. |
| If the turn-six result differs | Can we trace what happens when we shape a short marked run? I expected this result — the mark attaches to its intended base. | Repeat the turn-six test from its starting state. Confirm that the mark attaches to its intended base. |
| The mark stays with the same base | I’d also like to add a second mark. | Add a second mark. Both positions remain inspectable in glyph order. |
| Both positions remain inspectable in glyph order | Can we keep a regression case for what happens when we add a second mark? I’d like it exercised alongside the opening example. | On the earlier fixture, repeat the turn-one check. Attach two distinct marks to a base. They sit on the intended anchors. Then use the newer fixture to add a second mark and confirm that both positions remain inspectable in glyph order. |
| Both the earlier workflow and the turn-eight case pass | Prepare a marked right-to-left specimen with the base glyph identified. | Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — the mark attaches to its intended base, the mark stays with the same base, and both positions remain inspectable in glyph order. |

### S10 — Font family QA (add)

**Turn-1 intent:** Help me spot regressions across a type family before publishing.

**Fixtures:** Build a gallery across masters and axes.

**Hidden checks:** Each labeled cell renders its requested instance. Final exercise: Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — baseline differences are measurable, the report names the affected weight, and the line-height discrepancy clears.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Each labeled cell renders its requested instance | Detect incompatible metrics. | Modify one master advance. The affected glyph is listed. |
| If cells appear identical | Display applied axis coordinates. | Compare the two endpoint outline signatures. |
| The affected glyph is listed | Compare releases visually. | Change one contour. Its proof cell is highlighted. |
| Its proof cell is highlighted | Audit character coverage. | Remove a mapping. The missing code point is identified. |
| The missing code point is identified | Prepare a release specimen. | Match exported axes, glyph count and selected proofs to the approved build. |
| The turn-five check passes | Help me find inconsistent family metrics. | Compare two weights of the same line. Baseline differences are measurable. |
| Baseline differences are measurable | Now I’d like to change the bold ascender. | Change the bold ascender. The report names the affected weight. |
| If the turn-six result differs | Can we trace what happens when we compare two weights of the same line? I expected this result — baseline differences are measurable. | Capture the failing case, then repeat it once after the change. Confirm that baseline differences are measurable. |
| The report names the affected weight | Now help me restore matched metrics. | Restore matched metrics. The line-height discrepancy clears. |
| The line-height discrepancy clears | Can we keep the turn-three example working when we restore matched metrics? Give me a repeatable check for both. | On the earlier fixture, repeat the turn-three check. Change one contour. Its proof cell is highlighted. Then use the newer fixture to restore matched metrics and confirm that the line-height discrepancy clears. |
| Both the earlier workflow and the turn-eight case pass | Give me a family report that flags the one inconsistent ascender. | Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — baseline differences are measurable, the report names the affected weight, and the line-height discrepancy clears. |

[Source idea](https://github.com/ParichayMago/ink-project-ideas/blob/main/large-projects/documents.md#23-variable-typeface-editor)
