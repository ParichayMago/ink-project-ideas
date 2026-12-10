# nonlinear-video-editor — Nonlinear video editor

## Persona

Documentary editor who tests changes on a small, repeatable example before asking for more.

## Stack

- Language: C++
- Build: cmake -S . -B build && cmake --build build
- Test: ctest --test-dir build --output-on-failure
- Marker: CMakeLists.txt
- Starter: Start with a CMake C++ executable and a CTest smoke test that prints the project name and a local smoke check.

## Product thinking

I work as a documentary editor and need this tool for my local workflow. A documentary editor cuts proxies on a laptop and finishes against camera originals. Ripple edits, mixed time bases, proxy identity, overlapping effects, and render reproducibility make timeline correctness a lasting problem.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Rough cut** (add) | Let me cut an interview down and hear how the joins sound. | Compare frame order and audio joins in the preview and first export. Final exercise: Compare shot IDs and start times around the restored edit against the source slates. | Cut numbered frames out of two clips. | See S1 | None new |
| 2 | **Bins and selects** (add) | Help me find usable interview takes in a pile of footage. | Mark the sentence as a select, leave the bin and verify it opens on the intended words. Final exercise: Reopen the exported list and match two thumbnails and both in-points to the source. | Import three labeled takes and identify one chosen sentence. | See S2 | None new |
| 3 | **Timeline revision** (add) | I need to shorten the opening without knocking the interview out of sync. | Undo and compare all three track positions. Final exercise: Compare before-and-after cut lists and verify only the shared boundary moved. | Ripple an edit across linked picture and sound while a music track is locked. | See S3 | None new |
| 4 | **Transitions and titles** (add) | Make an opening I can show at a rough-cut screening. | Compare the first title frame and last transition frame in preview and export. Final exercise: Step through first, middle and last frames in the render and compare the title position. | Place a title over the first shot and transition into the interview. | See S4 | None new |
| 5 | **Conform originals** (add) | I cut this on lightweight copies. Give me the same edit from the originals. | Verify the correct originals appear at the same cut frames in a full-resolution export. Final exercise: Disconnect one original and verify the list names exactly its affected shots. | Relink two same-named sources with different IDs. | See S5 | None new |
| 6 | **Multicam editing** (add) | Help me cut between two recordings of one performance. | Their clap occurs on the same timeline frame. Final exercise: Compare camera IDs on three adjacent cuts and verify their continuous audio source. | Align two camera slates. | See S6 | None new |
| 7 | **Speed ramps and freeze frames** (add) | Let a moment slow down naturally before returning to normal. | Source frames remain in intended order. Final exercise: Step through both sides of the hold in a rendered clip. | Retime a shot with burned-in frame numbers. | See S7 | None new |
| 8 | **Color matching across shots** (add) | Make cuts between these cameras feel like one scene. | Neutral patches agree within a chosen tolerance. Final exercise: Compare the sampled neutral patches in reference, corrected and bypassed exports. | Match two chart shots. | See S8 | None new |
| 9 | **Revision comparison** (add) | Help me explain the differences between yesterday’s cut and today’s. | The changed interval is identified. Final exercise: Reopen both revisions and locate the accepted sound event by its timecode. | Compare sequences differing by one trim. | See S9 | None new |
| 10 | **Project interchange** (support) | Let a sound editor pick up the exact cut I made. | Source ranges match the edit. Final exercise: Match each reported exception to its source cut and verify the supported gaps survive. | Export linked clips and import into a clean project. | See S10 | None new |

## Session plans

### S1 — Rough cut (add)

**Turn-1 intent:** Let me cut an interview down and hear how the joins sound.

**Fixtures:** Cut numbered frames out of two clips.

**Hidden checks:** Compare frame order and audio joins in the preview and first export. Final exercise: Compare shot IDs and start times around the restored edit against the source slates.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Play the sentence across the cut so I can hear the join. | Compare a clap on both sides against the source samples. |
| If audio changes at the wrong cut | Can we isolate this join with just a clap and two numbered frames? | Compare the clap position before and after trimming once. |
| The cut sounds clean | Trim the tail without moving the head. | Inspect source in-point and timeline start before and after. |
| You want to preserve the timing gap | Can I lift that middle shot without closing the gap? | Compare timeline duration and check silence in the gap. |
| The rough edit differs meaningfully from the source | Give me a version I can compare with the uncut interview. | Toggle sequences and count the numbered frames without changing the originals. |
| The turn-five check passes | Let me lift a shot and leave its gap. | Lift the middle of three numbered clips. The third clip retains its timeline start. |
| The third clip retains its timeline start | Help me ripple-delete that gap. | Ripple-delete that gap. The third clip advances by its duration. |
| If the turn-six result differs | Can we trace what happens when we lift the middle of three numbered clips? I expected this result — the third clip retains its timeline start. | Record the discrepancy and retry the same steps after the fix. Confirm that the third clip retains its timeline start. |
| The third clip advances by its duration | Next I want to undo the lift and ripple in reverse. | Undo the lift and ripple in reverse. All three original starts return. |
| All three original starts return | Can we compare the turn-five example with what happens when we undo the lift and ripple in reverse? I want to be able to repeat both on the next build. | On the earlier fixture, repeat the turn-five check. Toggle sequences and count the numbered frames without changing the originals. Then use the newer fixture to undo the lift and ripple in reverse and confirm that all three original starts return. |
| Both the earlier workflow and the turn-eight case pass | Give me a cut list I can verify. | Compare shot IDs and start times around the restored edit against the source slates. |

### S2 — Bins and selects (add)

**Turn-1 intent:** Help me find usable interview takes in a pile of footage.

**Fixtures:** Import three labeled takes and identify one chosen sentence.

**Hidden checks:** Mark the sentence as a select, leave the bin and verify it opens on the intended words. Final exercise: Reopen the exported list and match two thumbnails and both in-points to the source.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Keep my selects even when I rename a take. | Rename its bin label and replay the marked sentence. |
| If a select starts on the wrong word | Show the source range behind this select. | Replay the saved boundaries against the original sentence. |
| One select survives a rename | Let two selections share a clip without sharing their handles. | Trim one select and inspect the other’s in/out points. |
| Two camera rolls share a filename | Help me find a take whose camera filename repeats. | Import two different clips called 001 and identify each by its slate. |
| The selections now replay the right sentences | Lay only my picks into a rough stringout. | Compare the resulting sequence labels and order with the selected takes. |
| The turn-five check passes | Can I use one source shot in several selects? | Mark two overlapping ranges. Both keep independent names. |
| Both keep independent names | Can we rename the source clip? | Rename the source clip. Both ranges still open at their own marks. |
| If the turn-six result differs | Can we trace what happens when we mark two overlapping ranges? I expected this result — both keep independent names. | Repeat the turn-six test from its starting state. Confirm that both keep independent names. |
| Both ranges still open at their own marks | I’d also like to shorten one select by one frame. | Shorten one select by one frame. The other range keeps both ends. |
| The other range keeps both ends | Can we keep a regression case for what happens when we shorten one select by one frame? I’d like it exercised alongside the opening example. | On the earlier fixture, repeat the turn-one check. Import three labeled takes and identify one chosen sentence. Mark the sentence as a select, leave the bin and verify it opens on the intended words. Then use the newer fixture to shorten one select by one frame and confirm that the other range keeps both ends. |
| Both the earlier workflow and the turn-eight case pass | Hand the selects to an assistant editor. | Reopen the exported list and match two thumbnails and both in-points to the source. |

### S3 — Timeline revision (add)

**Turn-1 intent:** I need to shorten the opening without knocking the interview out of sync.

**Fixtures:** Ripple an edit across linked picture and sound while a music track is locked.

**Hidden checks:** Undo and compare all three track positions. Final exercise: Compare before-and-after cut lists and verify only the shared boundary moved.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Show me what will move before I close this gap. | Compare the affected-clip preview with the committed shift. |
| If ripple moves the music | Keep my locked music marker exactly where I placed it. | Compare its absolute timestamp across a trim and undo. |
| The move preview matches the edit | Keep the music cue at the same absolute time. | Ripple a linked dialogue edit past a locked music marker. |
| The lock held during the ripple | I need to undo the trim after moving the playhead. | Undo and check clip links, offsets, and playhead policy. |
| One trim can be undone in isolation | Can two overlapping trims be revised separately? | Apply two cuts, undo one, and compare the remaining audio join and sequence length. |
| The turn-five check passes | I need rolling edits. | Move a shared boundary three frames. Sequence length stays fixed. |
| Sequence length stays fixed | Now I’d like to hit the incoming clip’s source limit. | Hit the incoming clip’s source limit. The boundary stops at the last available frame. |
| If the turn-six result differs | Can we trace what happens when we move a shared boundary three frames? I expected this result — sequence length stays fixed. | Capture the failing case, then repeat it once after the change. Confirm that sequence length stays fixed. |
| The boundary stops at the last available frame | Now help me roll the edit back one frame. | Roll the edit back one frame. Adjacent source timecodes change together. |
| Adjacent source timecodes change together | Can we keep the turn-three example working when we roll the edit back one frame? Give me a repeatable check for both. | On the earlier fixture, repeat the turn-three check. Ripple a linked dialogue edit past a locked music marker. Then use the newer fixture to roll the edit back one frame and confirm that adjacent source timecodes change together. |
| Both the earlier workflow and the turn-eight case pass | Make the trim decision reviewable. | Compare before-and-after cut lists and verify only the shared boundary moved. |

### S4 — Transitions and titles (add)

**Turn-1 intent:** Make an opening I can show at a rough-cut screening.

**Fixtures:** Place a title over the first shot and transition into the interview.

**Hidden checks:** Compare the first title frame and last transition frame in preview and export. Final exercise: Step through first, middle and last frames in the render and compare the title position.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Let me hear the incoming speaker before I see them. | Measure the audio and picture cut points separately. |
| If a title or dissolve flashes | Step me through the first bad frame of the opening. | Compare the last clean frame, transition edges and next shot. |
| The incoming voice starts at the intended frame | Can I tell when a dissolve has run out of source frames? | Extend beyond available handles and inspect the actual transition duration. |
| The title is hard to see over bright footage | Make the title legible over a bright shot. | Compare the title on dark and bright frames at viewing size. |
| The opening plays correctly in preview | Render just the opening for review. | Compare the first and last rendered frames with the marked range. |
| The turn-five check passes | Let me revise a title over a dissolve. | Place text across the midpoint. The title remains steady over both shots. |
| The title remains steady over both shots | What happens if we shorten the outgoing handle? | Shorten the outgoing handle. The transition reports its usable length. |
| If the turn-six result differs | Can we trace what happens when we place text across the midpoint? I expected this result — the title remains steady over both shots. | Keep the original input and rerun the smallest failing step after the repair. Confirm that the title remains steady over both shots. |
| The transition reports its usable length | Can we move the title one frame later? | Move the title one frame later. Only the title’s start changes. |
| Only the title’s start changes | Let’s keep a regression for the turn-four change alongside this case. It should catch a change where we move the title one frame later and lose the expected result. | On the earlier fixture, repeat the turn-four check. Compare the title on dark and bright frames at viewing size. Then use the newer fixture to move the title one frame later and confirm that only the title’s start changes. |
| Both the earlier workflow and the turn-eight case pass | Check the exported transition with me. | Step through first, middle and last frames in the render and compare the title position. |

### S5 — Conform originals (add)

**Turn-1 intent:** I cut this on lightweight copies. Give me the same edit from the originals.

**Fixtures:** Relink two same-named sources with different IDs.

**Hidden checks:** Verify the correct originals appear at the same cut frames in a full-resolution export. Final exercise: Disconnect one original and verify the list names exactly its affected shots.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Show me which source a proxy points to. | Inspect IDs on two proxies with the same basename. |
| If identical filenames get mixed up | Help me reconnect this shot without guessing from its basename. | Use slates A and B and check the conformed frame at each edit. |
| One proxy binds to the right slate | One original is offline. Help me fix just that shot. | Relink one item and verify the other bindings stay intact. |
| Relinking works at native dimensions | Retain framing when a proxy has smaller dimensions. | Check the position of a corner landmark after conform. |
| The conformed shots match in place | Can I rebuild the cut after moving the media folder? | Reopen in a fresh folder, relink, and compare the export frame sequence. |
| The turn-five check passes | I want a safe relink preview. | Present two originals with the same basename. The preview shows both reel identities. |
| The preview shows both reel identities | Help me accept the second candidate. | Accept the second candidate. The edit uses its burned-in slate. |
| If the turn-six result differs | Can we trace what happens when we present two originals with the same basename? I expected this result — the preview shows both reel identities. | Record the discrepancy and retry the same steps after the fix. Confirm that the preview shows both reel identities. |
| The edit uses its burned-in slate | Next I want to cancel a second proposed substitution. | Cancel a second proposed substitution. The first accepted match remains. |
| The first accepted match remains | Can we compare the turn-five example with what happens when we cancel a second proposed substitution? I want to be able to repeat both on the next build. | On the earlier fixture, repeat the turn-five check. Reopen in a fresh folder, relink, and compare the export frame sequence. Then use the newer fixture to cancel a second proposed substitution and confirm that the first accepted match remains. |
| Both the earlier workflow and the turn-eight case pass | Give me an offline list for the post house. | Disconnect one original and verify the list names exactly its affected shots. |

### S6 — Multicam editing (add)

**Turn-1 intent:** Help me cut between two recordings of one performance.

**Fixtures:** Align two camera slates.

**Hidden checks:** Their clap occurs on the same timeline frame. Final exercise: Compare camera IDs on three adjacent cuts and verify their continuous audio source.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Their clap occurs on the same timeline frame | Switch angles during playback. | Record two switches. Cuts land at the chosen times. |
| If the claps disagree | Show the source offset for each angle. | Compare waveforms before and after nudging one angle. |
| Cuts land at the chosen times | Keep one continuous sound source. | Switch picture twice. The audio waveform stays continuous. |
| The audio waveform stays continuous | Slip a late camera by one frame. | Inspect later switches. Only that angle’s source time changes. |
| Only that angle’s source time changes | Deliver a flattened cut. | Compare exported frame labels at both switches. |
| The turn-five check passes | Can I cut the camera without switching the mic? | Swap angle on a sustained note. The waveform stays continuous. |
| The waveform stays continuous | Can we slip one camera by two frames? | Slip one camera by two frames. Only that angle’s sync moves. |
| If the turn-six result differs | Can we trace what happens when we swap angle on a sustained note? I expected this result — the waveform stays continuous. | Repeat the turn-six test from its starting state. Confirm that the waveform stays continuous. |
| Only that angle’s sync moves | I’d also like to disable the selected camera briefly. | Disable the selected camera briefly. Its unavailable span is visible at the edit. |
| Its unavailable span is visible at the edit | Can we keep a regression case for what happens when we disable the selected camera briefly? I’d like it exercised alongside the opening example. | On the earlier fixture, repeat the turn-one check. Align two camera slates. Their clap occurs on the same timeline frame. Then use the newer fixture to disable the selected camera briefly and confirm that its unavailable span is visible at the edit. |
| Both the earlier workflow and the turn-eight case pass | Show the assistant what changed. | Compare camera IDs on three adjacent cuts and verify their continuous audio source. |

### S7 — Speed ramps and freeze frames (add)

**Turn-1 intent:** Let a moment slow down naturally before returning to normal.

**Fixtures:** Retime a shot with burned-in frame numbers.

**Hidden checks:** Source frames remain in intended order. Final exercise: Step through both sides of the hold in a rendered clip.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Source frames remain in intended order | Hold one frame on a gesture. | Count the held exposures. Only the selected picture repeats. |
| If slow motion jumps backward | Plot timeline time against source time. | Check samples immediately before and after the jump. |
| Only the selected picture repeats | Ease back to normal speed. | Inspect frame increments. The ramp ends at unit speed. |
| The ramp ends at unit speed | Choose what happens to linked speech. | Compare pitch-preserving and muted options. Downstream sync marks stay fixed. |
| Downstream sync marks stay fixed | Reopen and render the ramp. | Compare boundary frames and total duration. |
| The turn-five check passes | Let me ease into a freeze. | Ramp a numbered shot down to a hold. Repeated frames have the chosen hold number. |
| Repeated frames have the chosen hold number | Now I’d like to adjust only the exit speed. | Adjust only the exit speed. The entry frame sequence stays fixed. |
| If the turn-six result differs | Can we trace what happens when we ramp a numbered shot down to a hold? I expected this result — repeated frames have the chosen hold number. | Capture the failing case, then repeat it once after the change. Confirm that repeated frames have the chosen hold number. |
| The entry frame sequence stays fixed | Now help me reverse the moving section before the hold. | Reverse the moving section before the hold. The last moving frame meets the frozen image. |
| The last moving frame meets the frozen image | Can we keep the turn-three example working when we reverse the moving section before the hold? Give me a repeatable check for both. | On the earlier fixture, repeat the turn-three check. Inspect frame increments. The ramp ends at unit speed. Then use the newer fixture to reverse the moving section before the hold and confirm that the last moving frame meets the frozen image. |
| Both the earlier workflow and the turn-eight case pass | Help me catch a one-frame jump on export. | Step through both sides of the hold in a rendered clip. |

### S8 — Color matching across shots (add)

**Turn-1 intent:** Make cuts between these cameras feel like one scene.

**Fixtures:** Match two chart shots.

**Hidden checks:** Neutral patches agree within a chosen tolerance. Final exercise: Compare the sampled neutral patches in reference, corrected and bypassed exports.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Neutral patches agree within a chosen tolerance | Match exposure before saturation. | Adjust a gray step. Its neighbors keep their order. |
| If the match shifts skin tones | Show individual patch errors. | Compare gray and skin-reference patches independently. |
| Its neighbors keep their order | Keep one shot deliberately warmer. | Override a group grade. Other shots keep their shared grade. |
| Other shots keep their shared grade | Review matches at the cut. | Loop around the edit. Both scopes use the same scale. |
| Both scopes use the same scale | Export with grading metadata captured. | Compare chart patches in preview and decoded output. |
| The turn-five check passes | Can I use a reference frame from another shot? | Pin a neutral chart from shot A. Changing shot B leaves the reference fixed. |
| Changing shot B leaves the reference fixed | What happens if we revise just the shadows on B? | Revise just the shadows on B. Chart highlights stay near their original readings. |
| If the turn-six result differs | Can we trace what happens when we pin a neutral chart from shot A? I expected this result — changing shot B leaves the reference fixed. | Keep the original input and rerun the smallest failing step after the repair. Confirm that changing shot B leaves the reference fixed. |
| Chart highlights stay near their original readings | Can we disable the grade for one cutaway? | Disable the grade for one cutaway. Its neighbors retain their corrections. |
| Its neighbors retain their corrections | Let’s keep a regression for the turn-four change alongside this case. It should catch a change where we disable the grade for one cutaway and lose the expected result. | On the earlier fixture, repeat the turn-four check. Loop around the edit. Both scopes use the same scale. Then use the newer fixture to disable the grade for one cutaway and confirm that its neighbors retain their corrections. |
| Both the earlier workflow and the turn-eight case pass | Give me a small matching proof. | Compare the sampled neutral patches in reference, corrected and bypassed exports. |

### S9 — Revision comparison (add)

**Turn-1 intent:** Help me explain the differences between yesterday’s cut and today’s.

**Fixtures:** Compare sequences differing by one trim.

**Hidden checks:** The changed interval is identified. Final exercise: Reopen both revisions and locate the accepted sound event by its timecode.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| The changed interval is identified | Distinguish a move from a deletion. | Move a whole shot. It is recognized at its new time. |
| If a whole sequence looks changed | Match clips by source identity. | Insert one frame at the head and inspect subsequent matches. |
| It is recognized at its new time | Review audio-only edits. | Change one gain key. The picture comparison remains clear. |
| The picture comparison remains clear | Accept one change into a review copy. | Inspect sibling edits. Only the chosen change carries across. |
| Only the chosen change carries across | Share a timecoded change list. | Jump to three listed edits in the revision. |
| The turn-five check passes | Help me review sound-only changes. | Shift dialogue under an unchanged shot. Comparison marks the audio edit. |
| Comparison marks the audio edit | Help me trim picture without moving dialogue. | Trim picture without moving dialogue. The new mark identifies picture. |
| If the turn-six result differs | Can we trace what happens when we shift dialogue under an unchanged shot? I expected this result — comparison marks the audio edit. | Record the discrepancy and retry the same steps after the fix. Confirm that comparison marks the audio edit. |
| The new mark identifies picture | Next I want to accept just the sound revision. | Accept just the sound revision. The original picture cut remains. |
| The original picture cut remains | Can we compare the turn-five example with what happens when we accept just the sound revision? I want to be able to repeat both on the next build. | On the earlier fixture, repeat the turn-five check. Jump to three listed edits in the revision. Then use the newer fixture to accept just the sound revision and confirm that the original picture cut remains. |
| Both the earlier workflow and the turn-eight case pass | Save my review decisions. | Reopen both revisions and locate the accepted sound event by its timecode. |

### S10 — Project interchange (support)

**Turn-1 intent:** Let a sound editor pick up the exact cut I made.

**Fixtures:** Export linked clips and import into a clean project.

**Hidden checks:** Source ranges match the edit. Final exercise: Match each reported exception to its source cut and verify the supported gaps survive.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Source ranges match the edit | Send extra audio handles. | Request one second at each end. Available media is included. |
| If imported cuts slip | Show the time-base conversion for one cut. | Compare source and timeline endpoints on a non-integer-rate clip. |
| Available media is included | Report effects the receiver cannot represent. | Add an unsupported transition. It is listed with its time range. |
| It is listed with its time range | Relink media by stable identity. | Move same-named files. Imported edits use the right slates. |
| Imported edits use the right slates | Compare a reference movie on return. | Check cuts, guide clicks and duration together. |
| The turn-five check passes | Can I exchange a sequence with gaps? | Export shots separated by black. Reimport retains the gap length. |
| Reimport retains the gap length | Can we include a repeated source range? | Include a repeated source range. Both instances keep distinct timeline positions. |
| If the turn-six result differs | Can we trace what happens when we export shots separated by black? I expected this result — reimport retains the gap length. | Repeat the turn-six test from its starting state. Confirm that reimport retains the gap length. |
| Both instances keep distinct timeline positions | I’d also like to add a muted audio clip. | Add a muted audio clip. Its timeline placement and mute state are preserved or reported. |
| Its timeline placement and mute state are preserved or reported | Can we keep a regression case for what happens when we add a muted audio clip? I’d like it exercised alongside the opening example. | On the earlier fixture, repeat the turn-one check. Export linked clips and import into a clean project. Source ranges match the edit. Then use the newer fixture to add a muted audio clip and confirm that its timeline placement and mute state are preserved or reported. |
| Both the earlier workflow and the turn-eight case pass | Give me an interchange exception list. | Match each reported exception to its source cut and verify the supported gaps survive. |

[Source idea](https://github.com/ParichayMago/ink-project-ideas/blob/main/large-projects/media.md#2-nonlinear-video-editor)
