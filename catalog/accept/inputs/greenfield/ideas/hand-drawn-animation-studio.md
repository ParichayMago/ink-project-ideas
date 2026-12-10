# hand-drawn-animation-studio — Hand-drawn animation studio

## Persona

Animation director who tests changes on a small, repeatable example before asking for more.

## Stack

- Language: C++
- Build: cmake -S . -B build && cmake --build build
- Test: ctest --test-dir build --output-on-failure
- Marker: CMakeLists.txt
- Starter: Start with a CMake C++ executable and a CTest smoke test that prints the project name and a local smoke check.

## Product thinking

I work as an animation director and need this tool for my local workflow. An animator manages drawings, exposure sheets, camera moves, and sound in a single shot. Held drawings share identity across frames while audio, keyframes, onion skins, and exports run on distinct timelines.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Exposure sheet** (add) | Let me draw a short action and hold a pose without copying the artwork. | Check all three exposures change and the next drawing stays independent. Final exercise: Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — B occupies all three exposures, the next drawing moves one frame, and the blank also shifts back one frame. | Make a drawing last three frames and edit it once. | See S1 | None new |
| 2 | **Layers and cels** (add) | I want a character to move without repainting the background. | Check the character’s new coordinates and compare background pixels with the original. Final exercise: Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — both instances show the drawing, an edit changes only that instance, and both instances again share the same drawing. | Put two distinct drawings on separate layers and move one. | See S2 | None new |
| 3 | **Timing pass** (add) | I want to retime the gesture against this clap. | Check marker alignment, onion-skin order, and undo. Final exercise: Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — the airborne poses keep their original spacing, its timeline number stays fixed, and every pose starts at its original frame. | Insert two exposures before the gesture while keeping audio fixed. | See S3 | None new |
| 4 | **Pencil test playback** (add) | Help me judge whether the motion reads at normal speed. | Count eight displayed exposures per loop and verify the held drawing occupies both assigned frames. Final exercise: Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — the cadence matches the exposure sheet, frame order remains intact, and the first exposure plays once per loop. | Loop a numbered eight-frame action with one two-frame hold. | See S4 | None new |
| 5 | **Camera and delivery** (add) | Pan across the scene and give me the exact frames I previewed. | Compare midpoint framing, held poses, total frame count, and sound alignment in the export. Final exercise: Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — the camera passes the end position then settles, preceding framing stays fixed, and its first and last frame numbers match the selected span. | Use a visible grid and two camera keys. | See S5 | None new |
| 6 | **Paint and fill** (add) | Help me color hand-drawn frames quickly without losing pencil character. | The closed shape fills to the intended boundary. Final exercise: Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — both change when the swatch changes, the fill preview shows the leak, and the background stays untouched. | Fill a closed shape beside a broken one. | See S6 | None new |
| 7 | **Registration and cleanup** (add) | Help me steady scanned drawings while keeping the motion the artist intended. | Fixed marks coincide while the drawn subject moves. Final exercise: Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — the holes overlay, the drawing keeps its corrected position, and its stored alignment stays inspectable. | Align frames using peg marks. | See S7 | None new |
| 8 | **Lip synchronization** (add) | Help me fit mouth drawings to a recorded line. | The first pose change lands near its marked onset. Final exercise: Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — the neighboring mouth poses stay fixed, the cue offset is visible, and the next consonant keeps its own pose. | Assign labeled mouth poses to three sounds. | See S8 | None new |
| 9 | **Cutout rigging** (add) | Let me move a hinged character without redrawing every pose. | The hinge stays connected. Final exercise: Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — the root stays still, the source elbow keeps its angle, and it follows wrist rotation through playback. | Rotate a forearm around an elbow. | See S9 | None new |
| 10 | **Shot assembly** (add) | I want to screen a sequence of animated shots as a whole. | Playback follows the reel order. Final exercise: Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — its new duration is reported, the edit exposes the timing conflict, and the downstream cue returns to its old frame. | Arrange three numbered shots. | See S10 | None new |

## Session plans

### S1 — Exposure sheet (add)

**Turn-1 intent:** Let me draw a short action and hold a pose without copying the artwork.

**Fixtures:** Make a drawing last three frames and edit it once.

**Hidden checks:** Check all three exposures change and the next drawing stays independent. Final exercise: Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — B occupies all three exposures, the next drawing moves one frame, and the blank also shifts back one frame.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Let me distinguish a held drawing from a new one. | Duplicate one exposure as a new drawing and change one stroke. |
| If editing a hold changes just one frame | Let me see which exposures share a drawing. | Edit the held cel and compare three exposures with the independent fourth. |
| Shared and independent cels behave distinctly | Can I scrub a hold without losing my drawing selection? | Step across its three frames and verify the shared ID. |
| Scrubbing preserves the selected drawing | Make the neighboring drawings easy to compare. | Toggle onion skins and confirm the prior distinct drawing appears. |
| Onion skins distinguish adjacent drawings | Save a shot with an empty exposure. | Reopen and check the blank, held and independent exposures. |
| The turn-five check passes | Let me insert a held exposure. | Hold drawing B for three frames. B occupies all three exposures. |
| B occupies all three exposures | Now I’d like to insert a blank after the hold. | Insert a blank after the hold. The next drawing moves one frame. |
| If the turn-six result differs | Can we trace what happens when we hold drawing B for three frames? I expected this result — B occupies all three exposures. | Capture the failing case, then repeat it once after the change. Confirm that B occupies all three exposures. |
| The next drawing moves one frame | Now help me shorten the hold by one. | Shorten the hold by one. The blank also shifts back one frame. |
| The blank also shifts back one frame | Can we keep the turn-three example working when we shorten the hold by one? Give me a repeatable check for both. | On the earlier fixture, repeat the turn-three check. Step across its three frames and verify the shared ID. Then use the newer fixture to shorten the hold by one and confirm that the blank also shifts back one frame. |
| Both the earlier workflow and the turn-eight case pass | Give the timing assistant a numbered exposure sheet for the hold. | Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — B occupies all three exposures, the next drawing moves one frame, and the blank also shifts back one frame. |

### S2 — Layers and cels (add)

**Turn-1 intent:** I want a character to move without repainting the background.

**Fixtures:** Put two distinct drawings on separate layers and move one.

**Hidden checks:** Check the character’s new coordinates and compare background pixels with the original. Final exercise: Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — both instances show the drawing, an edit changes only that instance, and both instances again share the same drawing.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Lock the background while I draw. | Try editing both layers and compare their pixels. |
| If a background changes with a character | Help me identify the active cel and layer before drawing. | Paint a test mark, hide the character and inspect the background. |
| The background stays protected | Let me reorder a front arm over the character. | Inspect an overlap pixel before and after reordering. |
| Foreground overlap is correct | Keep a reusable prop linked across poses. | Edit the shared prop and verify the intended instances. |
| The prop updates the intended instances | Hide the sketch layer for a clean review. | Compare the clean preview with sketch visibility restored. |
| The turn-five check passes | Can the same cel appear in two shots? | Reuse a cel in a second layer. Both instances show the drawing. |
| Both instances show the drawing | What happens if we make one instance independent? | Make one instance independent. An edit changes only that instance. |
| If the turn-six result differs | Can we trace what happens when we reuse a cel in a second layer? I expected this result — both instances show the drawing. | Keep the original input and rerun the smallest failing step after the repair. Confirm that both instances show the drawing. |
| An edit changes only that instance | Can we relink it to the original? | Relink it to the original. Both instances again share the same drawing. |
| Both instances again share the same drawing | Let’s keep a regression for the turn-four change alongside this case. It should catch a change where we relink it to the original and lose the expected result. | On the earlier fixture, repeat the turn-four check. Edit the shared prop and verify the intended instances. Then use the newer fixture to relink it to the original and confirm that both instances again share the same drawing. |
| Both the earlier workflow and the turn-eight case pass | Let me see which cel instances still share the same drawing. | Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — both instances show the drawing, an edit changes only that instance, and both instances again share the same drawing. |

### S3 — Timing pass (add)

**Turn-1 intent:** I want to retime the gesture against this clap.

**Fixtures:** Insert two exposures before the gesture while keeping audio fixed.

**Hidden checks:** Check marker alignment, onion-skin order, and undo. Final exercise: Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — the airborne poses keep their original spacing, its timeline number stays fixed, and every pose starts at its original frame.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Let me hear a tiny bit of sound as I scrub. | Locate the clap by stepping on both sides of it. |
| If the clap moves with the retime | Keep the sound anchored while I shift drawings. | Count exposure positions against the same audio sample before and after. |
| The clap is identifiable while scrubbing | Slide just the character timing two frames later. | Compare the soundtrack marker and the fixed background hold. |
| The fixed soundtrack stays put | Can an inserted hold span the beat? | Count exposures between the gesture and clap after insertion. |
| The new timing works but a drawing still needs revision | Recover yesterday’s timing without losing a drawing fix. | Compare timing revisions using the same updated cel. |
| The turn-five check passes | Let me retime just the anticipation. | Stretch three exposures before a jump. The airborne poses keep their original spacing. |
| The airborne poses keep their original spacing | Help me pin the landing frame. | Pin the landing frame. Its timeline number stays fixed. |
| If the turn-six result differs | Can we trace what happens when we stretch three exposures before a jump? I expected this result — the airborne poses keep their original spacing. | Record the discrepancy and retry the same steps after the fix. Confirm that the airborne poses keep their original spacing. |
| Its timeline number stays fixed | Next I want to undo the stretch. | Undo the stretch. Every pose starts at its original frame. |
| Every pose starts at its original frame | Can we compare the turn-five example with what happens when we undo the stretch? I want to be able to repeat both on the next build. | On the earlier fixture, repeat the turn-five check. Compare timing revisions using the same updated cel. Then use the newer fixture to undo the stretch and confirm that every pose starts at its original frame. |
| Both the earlier workflow and the turn-eight case pass | Give me a pencil test with the landing frame marked. | Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — the airborne poses keep their original spacing, its timeline number stays fixed, and every pose starts at its original frame. |

### S4 — Pencil test playback (add)

**Turn-1 intent:** Help me judge whether the motion reads at normal speed.

**Fixtures:** Loop a numbered eight-frame action with one two-frame hold.

**Hidden checks:** Count eight displayed exposures per loop and verify the held drawing occupies both assigned frames. Final exercise: Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — the cadence matches the exposure sheet, frame order remains intact, and the first exposure plays once per loop.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Let me loop just the anticipation and landing. | Compare loop endpoints against exposure numbers. |
| If a held frame looks like playback stutter | Distinguish a deliberate hold from a missed preview frame. | Compare exposure numbers, expected duration and reported drops. |
| The loop has the intended endpoints | Play the action on ones and twos for comparison. | Measure duration and displayed drawings under each choice. |
| The held poses read correctly | Tell me when choppy preview is hiding a drawing. | Induce slow rendering and inspect dropped-frame reporting. |
| Missed previews are distinguishable from deliberate holds | Give me a small review movie. | Reopen independently and compare holds and shot duration. |
| The turn-five check passes | Can I compare ones and twos in playback? | Alternate one-frame and two-frame holds. The cadence matches the exposure sheet. |
| The cadence matches the exposure sheet | Can we drop preview resolution? | Drop preview resolution. Frame order remains intact. |
| If the turn-six result differs | Can we trace what happens when we alternate one-frame and two-frame holds? I expected this result — the cadence matches the exposure sheet. | Repeat the turn-six test from its starting state. Confirm that the cadence matches the exposure sheet. |
| Frame order remains intact | I’d also like to loop around the cadence change. | Loop around the cadence change. The first exposure plays once per loop. |
| The first exposure plays once per loop | Can we keep a regression case for what happens when we loop around the cadence change? I’d like it exercised alongside the opening example. | On the earlier fixture, repeat the turn-one check. Loop a numbered eight-frame action with one two-frame hold. Count eight displayed exposures per loop and verify the held drawing occupies both assigned frames. Then use the newer fixture to loop around the cadence change and confirm that the first exposure plays once per loop. |
| Both the earlier workflow and the turn-eight case pass | Can I inspect one full loop at both preview resolutions? | Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — the cadence matches the exposure sheet, frame order remains intact, and the first exposure plays once per loop. |

### S5 — Camera and delivery (add)

**Turn-1 intent:** Pan across the scene and give me the exact frames I previewed.

**Fixtures:** Use a visible grid and two camera keys.

**Hidden checks:** Compare midpoint framing, held poses, total frame count, and sound alignment in the export. Final exercise: Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — the camera passes the end position then settles, preceding framing stays fixed, and its first and last frame numbers match the selected span.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Ease into the end of this camera pan. | Compare intermediate grid positions to a linear pan. |
| If the camera export jumps | Show the camera transform on the first mismatching frame. | Compare an identifiable grid corner in preview and export around the jump. |
| The pan’s midpoint looks right | Let me see what falls just outside the camera. | Inspect edge landmarks while toggling the framing guide. |
| The framing guide exposes the edges | Render with a transparent background. | Check alpha on empty and painted pixels in one frame. |
| The local render matches the intended layers | Export on another machine with the same camera move. | Compare first, middle and last frames and the clap timestamp. |
| The turn-five check passes | Can a camera overshoot a stop? | Place a key beyond the final framing. The camera passes the end position then settles. |
| The camera passes the end position then settles | Now I’d like to move only the settle key. | Move only the settle key. Preceding framing stays fixed. |
| If the turn-six result differs | Can we trace what happens when we place a key beyond the final framing? I expected this result — the camera passes the end position then settles. | Capture the failing case, then repeat it once after the change. Confirm that the camera passes the end position then settles. |
| Preceding framing stays fixed | Now help me render just the overshoot. | Render just the overshoot. Its first and last frame numbers match the selected span. |
| Its first and last frame numbers match the selected span | Can we keep the turn-three example working when we render just the overshoot? Give me a repeatable check for both. | On the earlier fixture, repeat the turn-three check. Inspect edge landmarks while toggling the framing guide. Then use the newer fixture to render just the overshoot and confirm that its first and last frame numbers match the selected span. |
| Both the earlier workflow and the turn-eight case pass | Give editorial a clip with the overshoot and settle frames labeled. | Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — the camera passes the end position then settles, preceding framing stays fixed, and its first and last frame numbers match the selected span. |

### S6 — Paint and fill (add)

**Turn-1 intent:** Help me color hand-drawn frames quickly without losing pencil character.

**Fixtures:** Fill a closed shape beside a broken one.

**Hidden checks:** The closed shape fills to the intended boundary. Final exercise: Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — both change when the swatch changes, the fill preview shows the leak, and the background stays untouched.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| The closed shape fills to the intended boundary | Keep color on a separate layer. | Hide the ink. The paint remains independently editable. |
| If color leaks across a pencil gap | Show the gap that connected the regions. | Compare a closed outline and one with a single opening. |
| The paint remains independently editable | Fill paired regions across several cels. | Inspect one intentionally changed outline. Ambiguous fills are surfaced. |
| Ambiguous fills are surfaced | Recolor a recurring palette entry. | Change one swatch. Linked regions update consistently. |
| Linked regions update consistently | Export a paint-only pass. | Compare alpha and region edges on three frames. |
| The turn-five check passes | Let me recolor a shared swatch. | Fill two closed regions with one swatch. Both change when the swatch changes. |
| Both change when the swatch changes | What happens if we leave one contour open? | Leave one contour open. The fill preview shows the leak. |
| If the turn-six result differs | Can we trace what happens when we fill two closed regions with one swatch? I expected this result — both change when the swatch changes. | Keep the original input and rerun the smallest failing step after the repair. Confirm that both change when the swatch changes. |
| The fill preview shows the leak | Can we close the gap and refill? | Close the gap and refill. The background stays untouched. |
| The background stays untouched | Let’s keep a regression for the turn-four change alongside this case. It should catch a change where we close the gap and refill and lose the expected result. | On the earlier fixture, repeat the turn-four check. Change one swatch. Linked regions update consistently. Then use the newer fixture to close the gap and refill and confirm that the background stays untouched. |
| Both the earlier workflow and the turn-eight case pass | Give the painter a sheet of the recolored and leaking regions. | Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — both change when the swatch changes, the fill preview shows the leak, and the background stays untouched. |

### S7 — Registration and cleanup (add)

**Turn-1 intent:** Help me steady scanned drawings while keeping the motion the artist intended.

**Fixtures:** Align frames using peg marks.

**Hidden checks:** Fixed marks coincide while the drawn subject moves. Final exercise: Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — the holes overlay, the drawing keeps its corrected position, and its stored alignment stays inspectable.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Fixed marks coincide while the drawn subject moves | Repair one misdetected peg. | Override its location. Neighboring frames retain their transforms. |
| If alignment follows the character | Let me select registration marks explicitly. | Compare mark positions and subject motion separately. |
| Neighboring frames retain their transforms | Remove scan borders. | Inspect the common crop. All useful drawing regions remain visible. |
| All useful drawing regions remain visible | Compare raw and registered onions. | Toggle on a held pose. Registration jitter is distinguishable from a new stroke. |
| Registration jitter is distinguishable from a new stroke | Save a cleanup pass. | Reopen and replay with untouched scans available. |
| The turn-five check passes | Can I compare a shaky sequence to peg marks? | Align three scans by two peg holes. The holes overlay. |
| The holes overlay | Help me hide the registration layer. | Hide the registration layer. The drawing keeps its corrected position. |
| If the turn-six result differs | Can we trace what happens when we align three scans by two peg holes? I expected this result — the holes overlay. | Record the discrepancy and retry the same steps after the fix. Confirm that the holes overlay. |
| The drawing keeps its corrected position | Next I want to replace the middle scan. | Replace the middle scan. Its stored alignment stays inspectable. |
| Its stored alignment stays inspectable | Can we compare the turn-five example with what happens when we replace the middle scan? I want to be able to repeat both on the next build. | On the earlier fixture, repeat the turn-five check. Reopen and replay with untouched scans available. Then use the newer fixture to replace the middle scan and confirm that its stored alignment stays inspectable. |
| Both the earlier workflow and the turn-eight case pass | Make a before-and-after strip with the peg marks visible. | Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — the holes overlay, the drawing keeps its corrected position, and its stored alignment stays inspectable. |

### S8 — Lip synchronization (add)

**Turn-1 intent:** Help me fit mouth drawings to a recorded line.

**Fixtures:** Assign labeled mouth poses to three sounds.

**Hidden checks:** The first pose change lands near its marked onset. Final exercise: Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — the neighboring mouth poses stay fixed, the cue offset is visible, and the next consonant keeps its own pose.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| The first pose change lands near its marked onset | Hold a vowel without duplicating artwork. | Extend its exposure. Only the intended vowel length changes. |
| If mouth cues slip | Show exposure time beside audio samples. | Compare a clap and a pose change at two frame rates. |
| Only the intended vowel length changes | Move one consonant earlier. | Step around the edit. Neighboring words remain anchored. |
| Neighboring words remain anchored | Reuse a mouth library on another character. | Inspect pose mapping. Missing drawings are identified. |
| Missing drawings are identified | Render the spoken line. | Check three cue onsets against the independent audio track. |
| The turn-five check passes | Let me correct a single mouth cue. | Substitute a closed mouth at a plosive. The neighboring mouth poses stay fixed. |
| The neighboring mouth poses stay fixed | Can we shift audio one frame? | Shift audio one frame. The cue offset is visible. |
| If the turn-six result differs | Can we trace what happens when we substitute a closed mouth at a plosive? I expected this result — the neighboring mouth poses stay fixed. | Repeat the turn-six test from its starting state. Confirm that the neighboring mouth poses stay fixed. |
| The cue offset is visible | I’d also like to hold the vowel for three exposures. | Hold the vowel for three exposures. The next consonant keeps its own pose. |
| The next consonant keeps its own pose | Can we keep a regression case for what happens when we hold the vowel for three exposures? I’d like it exercised alongside the opening example. | On the earlier fixture, repeat the turn-one check. Assign labeled mouth poses to three sounds. The first pose change lands near its marked onset. Then use the newer fixture to hold the vowel for three exposures and confirm that the next consonant keeps its own pose. |
| Both the earlier workflow and the turn-eight case pass | Can the voice director review just the plosive and its neighboring vowel? | Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — the neighboring mouth poses stay fixed, the cue offset is visible, and the next consonant keeps its own pose. |

### S9 — Cutout rigging (add)

**Turn-1 intent:** Let me move a hinged character without redrawing every pose.

**Fixtures:** Rotate a forearm around an elbow.

**Hidden checks:** The hinge stays connected. Final exercise: Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — the root stays still, the source elbow keeps its angle, and it follows wrist rotation through playback.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| The hinge stays connected | Mirror a limb pose. | Compare paired joints. Handedness follows the character’s centerline. |
| If the hand slides away | Show parent and local pivots. | Rotate each joint independently and compare the shared anchor. |
| Handedness follows the character’s centerline | Interpolate between two poses. | Inspect the middle frame. Connected lengths stay consistent. |
| Connected lengths stay consistent | Break one cel free for an extreme pose. | Edit the detached frame. The rigged sequence around it remains intact. |
| The rigged sequence around it remains intact | Reopen the posed shot. | Compare pivots, timing and selected frame silhouettes. |
| The turn-five check passes | Can I mirror an arm without flipping the torso? | Mirror one arm chain. The root stays still. |
| The root stays still | Now I’d like to bend the copied elbow. | Bend the copied elbow. The source elbow keeps its angle. |
| If the turn-six result differs | Can we trace what happens when we mirror one arm chain? I expected this result — the root stays still. | Capture the failing case, then repeat it once after the change. Confirm that the root stays still. |
| The source elbow keeps its angle | Now help me reparent a prop to the wrist. | Reparent a prop to the wrist. It follows wrist rotation through playback. |
| It follows wrist rotation through playback | Can we keep the turn-three example working when we reparent a prop to the wrist? Give me a repeatable check for both. | On the earlier fixture, repeat the turn-three check. Inspect the middle frame. Connected lengths stay consistent. Then use the newer fixture to reparent a prop to the wrist and confirm that it follows wrist rotation through playback. |
| Both the earlier workflow and the turn-eight case pass | Give me a short pose test showing the wrist and its prop. | Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — the root stays still, the source elbow keeps its angle, and it follows wrist rotation through playback. |

### S10 — Shot assembly (add)

**Turn-1 intent:** I want to screen a sequence of animated shots as a whole.

**Fixtures:** Arrange three numbered shots.

**Hidden checks:** Playback follows the reel order. Final exercise: Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — its new duration is reported, the edit exposes the timing conflict, and the downstream cue returns to its old frame.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Playback follows the reel order | Replace one shot with a revision. | Inspect reel duration. Downstream cuts follow the chosen timing policy. |
| If a shot gains a frame at the join | Show how its exposure count maps to reel time. | Count the final and initial frames across a cut. |
| Downstream cuts follow the chosen timing policy | Keep a soundtrack across the edit. | Slip one shot. A fixed audio marker stays put. |
| A fixed audio marker stays put | Export review notes by shot. | Mark both sides of a cut. Each note retains its local frame. |
| Each note retains its local frame | Render the complete reel. | Compare shot order, duration and sound sync against the assembly. |
| The turn-five check passes | Can a revised shot grow by two frames? | Replace a shot with a longer cut. Its new duration is reported. |
| Its new duration is reported | What happens if we preserve a downstream cue? | Preserve a downstream cue. The edit exposes the timing conflict. |
| If the turn-six result differs | Can we trace what happens when we replace a shot with a longer cut? I expected this result — its new duration is reported. | Keep the original input and rerun the smallest failing step after the repair. Confirm that its new duration is reported. |
| The edit exposes the timing conflict | Can we trim the revised tail? | Trim the revised tail. The downstream cue returns to its old frame. |
| The downstream cue returns to its old frame | Let’s keep a regression for the turn-four change alongside this case. It should catch a change where we trim the revised tail and lose the expected result. | On the earlier fixture, repeat the turn-four check. Mark both sides of a cut. Each note retains its local frame. Then use the newer fixture to trim the revised tail and confirm that the downstream cue returns to its old frame. |
| Both the earlier workflow and the turn-eight case pass | Make a shot list showing which cue the longer take would displace. | Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — its new duration is reported, the edit exposes the timing conflict, and the downstream cue returns to its old frame. |

[Source idea](https://github.com/ParichayMago/ink-project-ideas/blob/main/large-projects/media.md#8-hand-drawn-animation-studio)
