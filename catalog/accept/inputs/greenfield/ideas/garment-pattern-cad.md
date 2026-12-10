# garment-pattern-cad — Garment pattern CAD

## Persona

Garment pattern maker who tests changes on a small, repeatable example before asking for more.

## Stack

- Language: Python
- Build: python3 -m compileall -q src
- Test: python3 -m unittest discover -s tests
- Marker: pyproject.toml
- Starter: Start with a pyproject.toml, src/main.py, and a unittest folder that prints the project name and a local smoke check.

## Product thinking

I work as a garment pattern maker and need this tool for my local workflow. A pattern maker drafts, grades, and tiles sewing patterns for different sizes. Curve offsets, sewn-edge matching, grading rules, and physical print scale make edits interdependent.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Draft a block** (add) | Let me draft a bodice from measurements and inspect the sewn edges. | Change one width and check edge lengths, mirrored pieces, and a fixed reference point. Final exercise: Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — the piece width equals one quarter plus its chosen ease, the recorded body measurement stays fixed, and the physical width matches the metric draft. | Draft a simple measured outline. | See S1 | None new |
| 2 | **Darts and allowances** (add) | Help me turn the fitted shape into pieces someone can cut. | Compare closed seam shape and dart intake against the marked original. Final exercise: Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — its total intake is preserved, its legs meet, and allowance tracks the revised stitching line. | Open and close one dart and inspect the sewn edge. | See S2 | None new |
| 3 | **Grade and true** (add) | Add another size and help me find seams that will no longer match. | Compare sewn lengths with any specified ease and check notch placement. Final exercise: Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — segment lengths are visible, only its segment discrepancy changes, and the absolute discrepancy stays equal. | Set a known grading rule and intentionally mismatch a side seam. | See S3 | None new |
| 4 | **Fabric layout** (add) | I want to estimate fabric before I commit to cutting. | Measure the occupied width and inspect any piece that protrudes beyond the roll. Final exercise: Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — all placed arrows point the same direction, its nap still faces the chosen end, and overflowing pieces are identified. | Arrange two labeled pieces on a roll of known width. | See S4 | None new |
| 5 | **Tile a pattern** (add) | I need to tape this together from ordinary paper at the right scale. | Verify the scale square, registration marks, and curve continuity. Final exercise: Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — the assembled outline has one notch, neighboring registration marks still pair, and the calibration square measures its stated length. | Reconstruct a two-page seam on a printed or measured PDF proof. | See S5 | None new |
| 6 | **Measurement sets** (add) | I want to fit the same pattern to several people. | Each drafted outline reflects its own measurements. Final exercise: Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — their derived widths are distinct, the other client’s piece is unchanged, and its revised width returns. | Apply two labeled measurement sets. | See S6 | None new |
| 7 | **Sleeves and armholes** (add) | Help me fit a sleeve into an armhole without guessing where to ease it. | Measured lengths and ease difference are visible. Final exercise: Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — their lengths are reported separately, the ease split changes, and segment totals equal the full cap length. | Pair a sleeve cap with an armhole. | See S7 | None new |
| 8 | **Pleats and folds** (add) | Help me design a pleat and see the finished width before cutting. | Its modeled intake matches the reduction in width. Final exercise: Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — its two fold lines are distinct, finished width reduces by its intake, and the cutting width returns. | Fold one marked pleat. | See S8 | None new |
| 9 | **Plaid matching** (add) | I want checks to meet across a seam when I lay pieces on patterned fabric. | Marked seam points meet the same stripe. Final exercise: Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — the sewn seam preview aligns, alignment returns, and the preview shows the mismatch. | Lay two pieces against a striped repeat. | See S9 | None new |
| 10 | **Pattern revision handoff** (add) | Help a sample maker tell exactly what changed after a fitting. | The altered outline is visible. Final exercise: Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — other cuffs stay unchanged, only the M cuff differs, and its revision and size appear together. | Compare two revisions differing at one side seam. | See S10 | None new |

## Session plans

### S1 — Draft a block (add)

**Turn-1 intent:** Let me draft a bodice from measurements and inspect the sewn edges.

**Fixtures:** Draft a simple measured outline.

**Hidden checks:** Change one width and check edge lengths, mirrored pieces, and a fixed reference point. Final exercise: Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — the piece width equals one quarter plus its chosen ease, the recorded body measurement stays fixed, and the physical width matches the metric draft.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Move the shoulder point without changing the center line. | Measure the center length and shoulder angle. |
| If the two sewn edges disagree | Measure between the same pair of seam notches on both pieces. | Compare stitch-line lengths with the chosen ease value. |
| Fixed reference dimensions hold | Distinguish stitch lines from cut edges. | Measure both on a straight seam with known allowance. |
| Sewn and cut edges are distinguishable | Let me label matching notches. | Compare notch order on the two sewn edges. |
| The matching notches line up | Recover the original measurements after an edit. | Undo and compare the drafted outline. |
| The turn-five check passes | Can I draft with a half-body measurement? | Draw a quarter-chest width from a full measurement. The piece width equals one quarter plus its chosen ease. |
| The piece width equals one quarter plus its chosen ease | What happens if we change only ease? | Change only ease. The recorded body measurement stays fixed. |
| If the turn-six result differs | Can we trace what happens when we draw a quarter-chest width from a full measurement? I expected this result — the piece width equals one quarter plus its chosen ease. | Keep the original input and rerun the smallest failing step after the repair. Confirm that the piece width equals one quarter plus its chosen ease. |
| The recorded body measurement stays fixed | Can we switch to inches? | Switch to inches. The physical width matches the metric draft. |
| The physical width matches the metric draft | Let’s keep a regression for the turn-four change alongside this case. It should catch a change where we switch to inches and lose the expected result. | On the earlier fixture, repeat the turn-four check. Compare notch order on the two sewn edges. Then use the newer fixture to switch to inches and confirm that the physical width matches the metric draft. |
| Both the earlier workflow and the turn-eight case pass | Give me a block measurement sheet separating body width from ease. | Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — the piece width equals one quarter plus its chosen ease, the recorded body measurement stays fixed, and the physical width matches the metric draft. |

### S2 — Darts and allowances (add)

**Turn-1 intent:** Help me turn the fitted shape into pieces someone can cut.

**Fixtures:** Open and close one dart and inspect the sewn edge.

**Hidden checks:** Compare closed seam shape and dart intake against the marked original. Final exercise: Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — its total intake is preserved, its legs meet, and allowance tracks the revised stitching line.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Rotate the dart to a different seam. | Compare intake and closed outline. |
| If closing the dart changes its intake | Trace the rotated dart legs on the closed outline. | Measure both legs and the sewn outline before and after rotating. |
| The rotated dart closes cleanly | Widen the allowance along only one edge. | Measure offsets on that edge and its neighbors. |
| Different edges have different allowances | Make tight concave corners cuttable. | Zoom in and inspect offset intersections. |
| Concave offsets form printable corners | Print a scaled sample of the dart. | Measure leg lengths and match the intended notch pair. |
| The turn-five check passes | Let me move a dart without changing intake. | Pivot a side dart toward the shoulder. Its total intake is preserved. |
| Its total intake is preserved | Help me close the relocated dart. | Close the relocated dart. Its legs meet. |
| If the turn-six result differs | Can we trace what happens when we pivot a side dart toward the shoulder? I expected this result — its total intake is preserved. | Record the discrepancy and retry the same steps after the fix. Confirm that its total intake is preserved. |
| Its legs meet | Next I want to add seam allowance afterward. | Add seam allowance afterward. Allowance tracks the revised stitching line. |
| Allowance tracks the revised stitching line | Can we compare the turn-five example with what happens when we add seam allowance afterward? I want to be able to repeat both on the next build. | On the earlier fixture, repeat the turn-five check. Measure leg lengths and match the intended notch pair. Then use the newer fixture to add seam allowance afterward and confirm that allowance tracks the revised stitching line. |
| Both the earlier workflow and the turn-eight case pass | Make a stitching-line overlay for the original and rotated dart. | Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — its total intake is preserved, its legs meet, and allowance tracks the revised stitching line. |

### S3 — Grade and true (add)

**Turn-1 intent:** Add another size and help me find seams that will no longer match.

**Fixtures:** Set a known grading rule and intentionally mismatch a side seam.

**Hidden checks:** Compare sewn lengths with any specified ease and check notch placement. Final exercise: Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — segment lengths are visible, only its segment discrepancy changes, and the absolute discrepancy stays equal.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Grade only the chosen size. | Check the base outline stays fixed. |
| If grading shifts the base size | Keep the measurement rule separate from its result on each size. | Grade one size and overlay the original base outline. |
| Base and graded sizes stay distinct | Show excess length between consecutive notches. | Compare each interval on the paired seams. |
| The mismatched seam interval is located | Keep intended ease when I true a seam. | Measure the requested difference after correction. |
| Intended ease is preserved | Undo the grading change across related pieces. | Compare outlines and seam-length report. |
| The turn-five check passes | Can I check a graded seam between notches? | Walk two seams from matching notches. Segment lengths are visible. |
| Segment lengths are visible | Can we change ease in one size? | Change ease in one size. Only its segment discrepancy changes. |
| If the turn-six result differs | Can we trace what happens when we walk two seams from matching notches? I expected this result — segment lengths are visible. | Repeat the turn-six test from its starting state. Confirm that segment lengths are visible. |
| Only its segment discrepancy changes | I’d also like to reverse the walking direction. | Reverse the walking direction. The absolute discrepancy stays equal. |
| The absolute discrepancy stays equal | Can we keep a regression case for what happens when we reverse the walking direction? I’d like it exercised alongside the opening example. | On the earlier fixture, repeat the turn-one check. Set a known grading rule and intentionally mismatch a side seam. Compare sewn lengths with any specified ease and check notch placement. Then use the newer fixture to reverse the walking direction and confirm that the absolute discrepancy stays equal. |
| Both the earlier workflow and the turn-eight case pass | Give me notch-to-notch seam lengths for the affected sizes. | Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — segment lengths are visible, only its segment discrepancy changes, and the absolute discrepancy stays equal. |

### S4 — Fabric layout (add)

**Turn-1 intent:** I want to estimate fabric before I commit to cutting.

**Fixtures:** Arrange two labeled pieces on a roll of known width.

**Hidden checks:** Measure the occupied width and inspect any piece that protrudes beyond the roll. Final exercise: Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — all placed arrows point the same direction, its nap still faces the chosen end, and overflowing pieces are identified.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Keep the grainline parallel to the selvage. | Rotate a piece and inspect its permitted angles. |
| If pieces appear to fit only on screen | Check the layout in physical roll units. | Compare true roll width and the widest crosswise span including allowances. |
| Grain constraints are visible | Let me work with a folded piece. | Place its fold edge and check projected fabric width. |
| The folded piece fits its usable width | Flag an overlap hidden by matching outlines. | Stack two pieces and inspect the conflict region. |
| Overlaps can be detected | Save two arrangements for comparison. | Compare used length and verify both contain all required pieces. |
| The turn-five check passes | Let me cut directional fabric. | Mark a one-way nap. All placed arrows point the same direction. |
| All placed arrows point the same direction | Now I’d like to allow a mirrored pair. | Allow a mirrored pair. Its nap still faces the chosen end. |
| If the turn-six result differs | Can we trace what happens when we mark a one-way nap? I expected this result — all placed arrows point the same direction. | Capture the failing case, then repeat it once after the change. Confirm that all placed arrows point the same direction. |
| Its nap still faces the chosen end | Now help me shorten the fabric length. | Shorten the fabric length. Overflowing pieces are identified. |
| Overflowing pieces are identified | Can we keep the turn-three example working when we shorten the fabric length? Give me a repeatable check for both. | On the earlier fixture, repeat the turn-three check. Place its fold edge and check projected fabric width. Then use the newer fixture to shorten the fabric length and confirm that overflowing pieces are identified. |
| Both the earlier workflow and the turn-eight case pass | Print a cutting layout with the nap arrows visible on every piece. | Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — all placed arrows point the same direction, its nap still faces the chosen end, and overflowing pieces are identified. |

### S5 — Tile a pattern (add)

**Turn-1 intent:** I need to tape this together from ordinary paper at the right scale.

**Fixtures:** Reconstruct a two-page seam on a printed or measured PDF proof.

**Hidden checks:** Verify the scale square, registration marks, and curve continuity. Final exercise: Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — the assembled outline has one notch, neighboring registration marks still pair, and the calibration square measures its stated length.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Choose a page size without changing pattern scale. | Compare the scale square on A4 and Letter proofs. |
| If the taped pages do not line up | Show where page scaling or overlap entered the tiled output. | Measure the scale square and align a curve crossing two sheets. |
| Pattern scale holds on two paper sizes | Show which neighboring pages meet. | Reassemble a four-page corner from registration marks. |
| Adjacent sheets register | Keep size labels legible where outlines overlap. | Inspect a nested-size junction at print scale. |
| Size labels remain readable at print scale | Reprint only one damaged sheet. | Compare its marks and geometry against the original sheet. |
| The turn-five check passes | Can I tile a piece crossing four pages? | Place a notch at a four-page junction. The assembled outline has one notch. |
| The assembled outline has one notch | What happens if we change overlap width? | Change overlap width. Neighboring registration marks still pair. |
| If the turn-six result differs | Can we trace what happens when we place a notch at a four-page junction? I expected this result — the assembled outline has one notch. | Keep the original input and rerun the smallest failing step after the repair. Confirm that the assembled outline has one notch. |
| Neighboring registration marks still pair | Can we print at actual size? | Print at actual size. The calibration square measures its stated length. |
| The calibration square measures its stated length | Let’s keep a regression for the turn-four change alongside this case. It should catch a change where we print at actual size and lose the expected result. | On the earlier fixture, repeat the turn-four check. Inspect a nested-size junction at print scale. Then use the newer fixture to print at actual size and confirm that the calibration square measures its stated length. |
| Both the earlier workflow and the turn-eight case pass | Give me a four-tile assembly proof around that notch. | Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — the assembled outline has one notch, neighboring registration marks still pair, and the calibration square measures its stated length. |

### S6 — Measurement sets (add)

**Turn-1 intent:** I want to fit the same pattern to several people.

**Fixtures:** Apply two labeled measurement sets.

**Hidden checks:** Each drafted outline reflects its own measurements. Final exercise: Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — their derived widths are distinct, the other client’s piece is unchanged, and its revised width returns.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Each drafted outline reflects its own measurements | Record units per import. | Import inch and centimeter equivalents. Resulting lengths agree. |
| If one profile changes another | Show which values are shared. | Edit one waist measurement and reopen both profiles. |
| Resulting lengths agree | Flag a missing required measurement. | Remove one value. The dependent pieces are identified. |
| The dependent pieces are identified | Keep a deliberate ease override. | Update body dimensions. The override remains visible. |
| The override remains visible | Compare the fitted sets. | Export a table of body, ease and finished dimensions. |
| The turn-five check passes | Can two clients share a block? | Create two measurement profiles. Their derived widths are distinct. |
| Their derived widths are distinct | Help me change one waist value. | Change one waist value. The other client’s piece is unchanged. |
| If the turn-six result differs | Can we trace what happens when we create two measurement profiles? I expected this result — their derived widths are distinct. | Record the discrepancy and retry the same steps after the fix. Confirm that their derived widths are distinct. |
| The other client’s piece is unchanged | Next I want to return to the first profile. | Return to the first profile. Its revised width returns. |
| Its revised width returns | Can we compare the turn-five example with what happens when we return to the first profile? I want to be able to repeat both on the next build. | On the earlier fixture, repeat the turn-five check. Export a table of body, ease and finished dimensions. Then use the newer fixture to return to the first profile and confirm that its revised width returns. |
| Both the earlier workflow and the turn-eight case pass | Make a size comparison that uses each client’s own measurements. | Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — their derived widths are distinct, the other client’s piece is unchanged, and its revised width returns. |

### S7 — Sleeves and armholes (add)

**Turn-1 intent:** Help me fit a sleeve into an armhole without guessing where to ease it.

**Fixtures:** Pair a sleeve cap with an armhole.

**Hidden checks:** Measured lengths and ease difference are visible. Final exercise: Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — their lengths are reported separately, the ease split changes, and segment totals equal the full cap length.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Measured lengths and ease difference are visible | Divide ease between notches. | Measure each interval. Segment allowances add to the total. |
| If the cap is measured along the cut edge | Highlight the sewing paths. | Compare both seam lines with offsets hidden. |
| Segment allowances add to the total | Adjust cap height. | Recalculate. Cuff length stays fixed. |
| Cuff length stays fixed | Distinguish front and back. | Mirror the piece. Notch identity remains clear. |
| Notch identity remains clear | Print a matched proof. | Walk the printed seam between marked notches. |
| The turn-five check passes | Let me distribute sleeve ease between cap notches. | Compare the front and back cap segments. Their lengths are reported separately. |
| Their lengths are reported separately | Can we move a cap notch? | Move a cap notch. The ease split changes. |
| If the turn-six result differs | Can we trace what happens when we compare the front and back cap segments? I expected this result — their lengths are reported separately. | Repeat the turn-six test from its starting state. Confirm that their lengths are reported separately. |
| The ease split changes | I’d also like to walk the whole cap. | Walk the whole cap. Segment totals equal the full cap length. |
| Segment totals equal the full cap length | Can we keep a regression case for what happens when we walk the whole cap? I’d like it exercised alongside the opening example. | On the earlier fixture, repeat the turn-one check. Pair a sleeve cap with an armhole. Measured lengths and ease difference are visible. Then use the newer fixture to walk the whole cap and confirm that segment totals equal the full cap length. |
| Both the earlier workflow and the turn-eight case pass | Label the front and back sleeve ease on one fitting sheet. | Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — their lengths are reported separately, the ease split changes, and segment totals equal the full cap length. |

### S8 — Pleats and folds (add)

**Turn-1 intent:** Help me design a pleat and see the finished width before cutting.

**Fixtures:** Fold one marked pleat.

**Hidden checks:** Its modeled intake matches the reduction in width. Final exercise: Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — its two fold lines are distinct, finished width reduces by its intake, and the cutting width returns.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Its modeled intake matches the reduction in width | Repeat the pleat across a panel. | Count repetitions. Finished width matches the sum of intakes. |
| If the fold opens the wrong way | Show mountain and valley directions. | Check the visible face on a paper mock-up. |
| Finished width matches the sum of intakes | Try an inverted pleat. | Compare edge positions. The center stays marked. |
| The center stays marked | Add an allowance after folding. | Reopen the pattern. Fold lines and cut lines remain distinct. |
| Fold lines and cut lines remain distinct | Export cutting and pressing marks. | Compare the two outputs against the unfolded piece. |
| The turn-five check passes | Can I print folded and unfolded pleats? | Mark a box pleat. Its two fold lines are distinct. |
| Its two fold lines are distinct | Now I’d like to close the pleat in preview. | Close the pleat in preview. Finished width reduces by its intake. |
| If the turn-six result differs | Can we trace what happens when we mark a box pleat? I expected this result — its two fold lines are distinct. | Capture the failing case, then repeat it once after the change. Confirm that its two fold lines are distinct. |
| Finished width reduces by its intake | Now help me reopen the preview. | Reopen the preview. The cutting width returns. |
| The cutting width returns | Can we keep the turn-three example working when we reopen the preview? Give me a repeatable check for both. | On the earlier fixture, repeat the turn-three check. Compare edge positions. The center stays marked. Then use the newer fixture to reopen the preview and confirm that the cutting width returns. |
| Both the earlier workflow and the turn-eight case pass | Give me the cut width and finished width on the pleat proof. | Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — its two fold lines are distinct, finished width reduces by its intake, and the cutting width returns. |

### S9 — Plaid matching (add)

**Turn-1 intent:** I want checks to meet across a seam when I lay pieces on patterned fabric.

**Fixtures:** Lay two pieces against a striped repeat.

**Hidden checks:** Marked seam points meet the same stripe. Final exercise: Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — the sewn seam preview aligns, alignment returns, and the preview shows the mismatch.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Marked seam points meet the same stripe | Set unequal horizontal and vertical repeats. | Inspect the layout. Each axis uses its own interval. |
| If marks match at cut edges only | Align using the sewn seam. | Compare stripe phase at paired stitch notches. |
| Each axis uses its own interval | Lock one visible seam match. | Nudge the second piece. The conflict is detectable. |
| The conflict is detectable | Compare fabric usage with matches enabled. | Inspect two layouts. Length and unresolved matches are reported. |
| Length and unresolved matches are reported | Make a cutter’s placement sheet. | Measure repeat offsets on both pieces. |
| The turn-five check passes | Let me match a stripe across a seam. | Place corresponding notches on one stripe. The sewn seam preview aligns. |
| The sewn seam preview aligns | What happens if we shift one piece by one full repeat? | Shift one piece by one full repeat. Alignment returns. |
| If the turn-six result differs | Can we trace what happens when we place corresponding notches on one stripe? I expected this result — the sewn seam preview aligns. | Keep the original input and rerun the smallest failing step after the repair. Confirm that the sewn seam preview aligns. |
| Alignment returns | Can we shift by half a repeat? | Shift by half a repeat. The preview shows the mismatch. |
| The preview shows the mismatch | Let’s keep a regression for the turn-four change alongside this case. It should catch a change where we shift by half a repeat and lose the expected result. | On the earlier fixture, repeat the turn-four check. Inspect two layouts. Length and unresolved matches are reported. Then use the newer fixture to shift by half a repeat and confirm that the preview shows the mismatch. |
| Both the earlier workflow and the turn-eight case pass | Show the intended meeting stripe on both sides of the seam. | Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — the sewn seam preview aligns, alignment returns, and the preview shows the mismatch. |

### S10 — Pattern revision handoff (add)

**Turn-1 intent:** Help a sample maker tell exactly what changed after a fitting.

**Fixtures:** Compare two revisions differing at one side seam.

**Hidden checks:** The altered outline is visible. Final exercise: Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — other cuffs stay unchanged, only the M cuff differs, and its revision and size appear together.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| The altered outline is visible | Explain which measurements changed. | Alter ease only. Body measurements remain distinct. |
| If the whole pattern looks shifted | Align revisions by a fixed construction point. | Compare a translated but otherwise identical piece. |
| Body measurements remain distinct | Carry feedback on a notch forward. | Move that notch. The note follows its identity. |
| The note follows its identity | Mark a superseded piece. | Assemble a revision packet. The replacement is unambiguous. |
| The replacement is unambiguous | Verify the packet in a fresh workspace. | Compare size, revision, seam lengths and included piece IDs. |
| The turn-five check passes | Give me a revision for one size only. | Revise the cuff for size M. Other cuffs stay unchanged. |
| Other cuffs stay unchanged | Help me compare the old and new stitching lines. | Compare the old and new stitching lines. Only the M cuff differs. |
| If the turn-six result differs | Can we trace what happens when we revise the cuff for size M? I expected this result — other cuffs stay unchanged. | Record the discrepancy and retry the same steps after the fix. Confirm that other cuffs stay unchanged. |
| Only the M cuff differs | Next I want to print the revised piece. | Print the revised piece. Its revision and size appear together. |
| Its revision and size appear together | Can we compare the turn-five example with what happens when we print the revised piece? I want to be able to repeat both on the next build. | On the earlier fixture, repeat the turn-five check. Compare size, revision, seam lengths and included piece IDs. Then use the newer fixture to print the revised piece and confirm that its revision and size appear together. |
| Both the earlier workflow and the turn-eight case pass | Give the cutter a replacement sheet for the revised size-M cuff. | Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — other cuffs stay unchanged, only the M cuff differs, and its revision and size appear together. |

[Source idea](https://github.com/ParichayMago/ink-project-ideas/blob/main/large-projects/design-engineering.md#17-garment-pattern-cad)
