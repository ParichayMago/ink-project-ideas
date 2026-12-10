# archival-media-player — Archival media player

## Persona

Film archivist who tests changes on a small, repeatable example before asking for more.

## Stack

- Language: C++
- Build: cmake -S . -B build && cmake --build build
- Test: ctest --test-dir build --output-on-failure
- Marker: CMakeLists.txt
- Starter: Start with a CMake C++ executable and a CTest smoke test that prints the project name and a local smoke check.

## Product thinking

I work as a film archivist and need this tool for my local workflow. A film archivist can watch restored footage, change soundtracks, and resume at the same frame. Variable frame rates, competing playback clocks, track switching, damaged files, and device changes interact even when libraries do the decoding.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Playback clock** (add) | I want to watch a local film and know the picture and sound stay together. | Measure the offset at both markers to expose drift. Final exercise: Check the offset at three numbered claps against a recording of the screen and audio. | Play a clip with a flash and click at the start and end. | See S1 | None new |
| 2 | **Soundtracks and captions** (add) | I have a multilingual print. Help me follow the right performance. | Switch between the two labeled voices at one cue and verify the subtitle stays on that cue. Final exercise: Read the displayed reason and listen to the first spoken track ID after each change. | Load a clip with two spoken-language tracks and one caption track. | See S2 | None new |
| 3 | **Frame review** (add) | I need to land on the exact frame where this cut happens. | Step back and forward and compare its number and timestamp. Final exercise: Open both stills and match their frame IDs to the two labels. | Seek to a numbered frame between keyframes in a variable-frame-rate clip. | See S3 | None new |
| 4 | **Screening notes** (add) | Help me collect the moments I want to discuss after the screening. | Recall the notes in reverse order and match the visible scene to each label. Final exercise: Count that author’s notes in the export and seek to its earliest and latest entries. | Mark two distinct scenes and return to each. | See S4 | None new |
| 5 | **Interrupted viewing** (reliability) | Let me pick up this screening tomorrow with the commentary and captions I chose. | Unplug the audio device and check the clock after recovery. Final exercise: Compare the offered thumbnail and time with the frame reached after accepting. | Quit mid-scene, reopen, and verify frame, track language, subtitle offset, and volume. | See S5 | None new |
| 6 | **Reel playlists** (add) | Help me run an evening of shorts without hunting for files between screenings. | The slates appear in queue order. Final exercise: Time both excerpts and compare their sum with the printed duration. | Queue three labeled clips. | See S6 | None new |
| 7 | **Damaged media recovery** (reliability) | Help me watch the usable parts of a damaged recording. | The player reports the affected time range. Final exercise: Match the recorded gap endpoints with the two surviving neighboring frames. | Use a copy with one missing packet. | See S7 | None new |
| 8 | **Projection and display calibration** (add) | Help a projectionist check the image before the audience arrives. | All four corners are visible in the chosen output. Final exercise: Reopen the saved setup and compare three labeled patches against its reference chart. | Display a labeled test frame. | See S8 | None new |
| 9 | **Side-by-side restoration review** (add) | Let me judge two restorations of the same scene. | Corresponding frames can be viewed together. Final exercise: Reopen it and read both source timecodes at the marked gesture. | Load two numbered copies. | See S9 | None new |
| 10 | **Screening accessibility** (add) | Help me run a screening from the keyboard with the picture filling the room. | The film stays fullscreen. Final exercise: Relaunch and reach pause, caption size and track selection with the keyboard. | Play and pause without a pointer. | See S10 | None new |

## Session plans

### S1 — Playback clock (add)

**Turn-1 intent:** I want to watch a local film and know the picture and sound stay together.

**Fixtures:** Play a clip with a flash and click at the start and end.

**Hidden checks:** Measure the offset at both markers to expose drift. Final exercise: Check the offset at three numbered claps against a recording of the screen and audio.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Can I see which stream is getting ahead? | Read the offset at the first and last flash. |
| If the final click drifts | Help me find where the picture first falls behind the sound. | Compare flash-to-click offsets at the first, middle and last marker. |
| Offsets agree at normal speed | Let me watch the same reel at half speed. | Two marked frames take twice as long and retain their order. |
| The screening needs speed changes | Let me return to normal speed by ear. If there’s a pop, smooth out the transition. | Record a sustained tone across both speed changes and listen at the switch. |
| Seeking works but you haven’t crossed silence | Play straight through a quiet gap. | Check the next flash against its click after ten seconds of silence. |
| The turn-five check passes | Can I change audio outputs during a screening? | Switch outputs at a marked clap. The next clap meets its flash. |
| The next clap meets its flash | What happens if we unplug during silence? | Unplug during silence. The next spoken line stays aligned. |
| If the turn-six result differs | Can we trace what happens when we switch outputs at a marked clap? I expected this result — the next clap meets its flash. | Keep the original input and rerun the smallest failing step after the repair. Confirm that the next clap meets its flash. |
| The next spoken line stays aligned | Can we switch back halfway through a shot? | Switch back halfway through a shot. Picture time keeps advancing. |
| Picture time keeps advancing | Let’s keep a regression for the turn-four change alongside this case. It should catch a change where we switch back halfway through a shot and lose the expected result. | On the earlier fixture, repeat the turn-four check. Record a sustained tone across both speed changes and listen at the switch. Then use the newer fixture to switch back halfway through a shot and confirm that picture time keeps advancing. |
| Both the earlier workflow and the turn-eight case pass | Give the projectionist a sync readout. | Check the offset at three numbered claps against a recording of the screen and audio. |

### S2 — Soundtracks and captions (add)

**Turn-1 intent:** I have a multilingual print. Help me follow the right performance.

**Fixtures:** Load a clip with two spoken-language tracks and one caption track.

**Hidden checks:** Switch between the two labeled voices at one cue and verify the subtitle stays on that cue. Final exercise: Read the displayed reason and listen to the first spoken track ID after each change.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Let me audition each voice at the same line. | Swap twice during one exchange and compare the displayed language with the voice. |
| If the wrong voice plays | Show me which stream is actually sounding when I select French. | Use tracks saying their own language and listen after switching twice. |
| The selected voice is audible | Can I correct subtitles that arrive late? | Shift a marked caption by half a second and step across both edges. |
| The captioned clip works | Leave the captions off on this silent reel. | Change to a clip without subtitles and inspect the track controls. |
| You have another reel with different track ordering | Remember my language preference when the tracks change order. | Open two clips with reversed audio stream indexes and listen to the selected line. |
| The turn-five check passes | Can I prefer the director’s commentary for this print? | Select commentary and reopen the reel. The same speaker returns. |
| The same speaker returns | Help me open another print without commentary. | Open another print without commentary. A labeled main track plays. |
| If the turn-six result differs | Can we trace what happens when we select commentary and reopen the reel? I expected this result — the same speaker returns. | Record the discrepancy and retry the same steps after the fix. Confirm that the same speaker returns. |
| A labeled main track plays | Next I want to return to a print with two English tracks. | Return to a print with two English tracks. The commentary label identifies the right voice. |
| The commentary label identifies the right voice | Can we compare the turn-five example with what happens when we return to a print with two English tracks? I want to be able to repeat both on the next build. | On the earlier fixture, repeat the turn-five check. Open two clips with reversed audio stream indexes and listen to the selected line. Then use the newer fixture to return to a print with two English tracks and confirm that the commentary label identifies the right voice. |
| Both the earlier workflow and the turn-eight case pass | Make track fallback easy to understand. | Read the displayed reason and listen to the first spoken track ID after each change. |

### S3 — Frame review (add)

**Turn-1 intent:** I need to land on the exact frame where this cut happens.

**Fixtures:** Seek to a numbered frame between keyframes in a variable-frame-rate clip.

**Hidden checks:** Step back and forward and compare its number and timestamp. Final exercise: Open both stills and match their frame IDs to the two labels.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Let me move one frame either way. | Compare the burned-in numbers through three steps forward and back. |
| If seeking lands on a nearby keyframe | Can you reach the numbered frame I picked from either direction? | Seek forward and backward to the same non-keyframe and read its number. |
| Single-frame stepping is exact | That cut is close to a keyframe. Can we inspect both sides? | Land just before and just after it by timestamp and compare displayed frames. |
| You can identify the cut by eye | Give me a way to mark the exact cut I picked. | Jump away and back to the saved marker on a variable-rate shot. |
| The saved cut can be recalled | Can I copy a still of what I’m actually seeing? | Compare the exported frame number with the paused display after a reverse step. |
| The turn-five check passes | Let me compare adjacent frames as stills. | Freeze on a burned-in 47. The reference shows 47. |
| The reference shows 47 | Can we step across the cut? | Step across the cut. The reference stays on 47. |
| If the turn-six result differs | Can we trace what happens when we freeze on a burned-in 47? I expected this result — the reference shows 47. | Repeat the turn-six test from its starting state. Confirm that the reference shows 47. |
| The reference stays on 47 | I’d also like to compare two frames with identical pixels but different times. | Compare two frames with identical pixels but different times. The time labels distinguish them. |
| The time labels distinguish them | Can we keep a regression case for what happens when we compare two frames with identical pixels but different times? I’d like it exercised alongside the opening example. | On the earlier fixture, repeat the turn-one check. Seek to a numbered frame between keyframes in a variable-frame-rate clip. Step back and forward and compare its number and timestamp. Then use the newer fixture to compare two frames with identical pixels but different times and confirm that the time labels distinguish them. |
| Both the earlier workflow and the turn-eight case pass | Export my chosen pair for discussion. | Open both stills and match their frame IDs to the two labels. |

### S4 — Screening notes (add)

**Turn-1 intent:** Help me collect the moments I want to discuss after the screening.

**Fixtures:** Mark two distinct scenes and return to each.

**Hidden checks:** Recall the notes in reverse order and match the visible scene to each label. Final exercise: Count that author’s notes in the export and seek to its earliest and latest entries.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Let me distinguish two notes at the same instant. | Give both different labels and reopen each. |
| If both notes jump to one scene | Keep the saved time tied to the note I clicked. | Mark opposite ends of the reel and recall each in reverse order. |
| Two labeled notes recall correctly | Can I adjust a note that landed one frame late? | Move just one note and check its neighbor stays put. |
| A point note cannot describe the shot | I'd like a note to cover a whole shot. | Mark in and out across a cut and replay only that span. |
| Reviewers need the notes outside the player | Give the editor my notes in reel order. | Add notes out of order and verify exported timestamps and labels. |
| The turn-five check passes | Could two archivists annotate one reel? | Import two notes on one timestamp. Both authors remain identifiable. |
| Both authors remain identifiable | Now I’d like to import the same notes again. | Import the same notes again. The note count stays fixed. |
| If the turn-six result differs | Can we trace what happens when we import two notes on one timestamp? I expected this result — both authors remain identifiable. | Capture the failing case, then repeat it once after the change. Confirm that both authors remain identifiable. |
| The note count stays fixed | Now help me correct one author’s range end. | Correct one author’s range end. The other note keeps its original range. |
| The other note keeps its original range | Can we keep the turn-three example working when we correct one author’s range end? Give me a repeatable check for both. | On the earlier fixture, repeat the turn-three check. Move just one note and check its neighbor stays put. Then use the newer fixture to correct one author’s range end and confirm that the other note keeps its original range. |
| Both the earlier workflow and the turn-eight case pass | Give me a review copy for one author. | Count that author’s notes in the export and seek to its earliest and latest entries. |

### S5 — Interrupted viewing (reliability)

**Turn-1 intent:** Let me pick up this screening tomorrow with the commentary and captions I chose.

**Fixtures:** Quit mid-scene, reopen, and verify frame, track language, subtitle offset, and volume.

**Hidden checks:** Unplug the audio device and check the clock after recovery. Final exercise: Compare the offered thumbnail and time with the frame reached after accepting.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | What happens if the commentary track disappears? | Replace a test copy with one lacking commentary and inspect the fallback language. |
| If resume picks the wrong edition | Help the player tell my two cuts apart. | Stop same-named copies at different scenes, restart, and check both. |
| A missing track has a usable fallback | Can I resume two editions with the same filename independently? | Stop each version at a different frame and reopen both. |
| You want a clean screening after testing resume | Let me choose whether to resume or start tonight’s screening fresh. | Start over once and verify the other edition’s position. |
| Resume survives an ordinary close | Close during a seek and recover gracefully. | Reopen and find a confirmed playable frame within the reel bounds. |
| The turn-five check passes | Help me return after an unexpected closure. | Close playback on a known chapter. Reopening offers the last saved position. |
| Reopening offers the last saved position | What happens if we dismiss the offer once? | Dismiss the offer once. Playback starts at the beginning. |
| If the turn-six result differs | Can we trace what happens when we close playback on a known chapter? I expected this result — reopening offers the last saved position. | Keep the original input and rerun the smallest failing step after the repair. Confirm that reopening offers the last saved position. |
| Playback starts at the beginning | Can we replace the file with a shorter cut? | Replace the file with a shorter cut. The remembered position stays within the new duration. |
| The remembered position stays within the new duration | Let’s keep a regression for the turn-four change alongside this case. It should catch a change where we replace the file with a shorter cut and lose the expected result. | On the earlier fixture, repeat the turn-four check. Start over once and verify the other edition’s position. Then use the newer fixture to replace the file with a shorter cut and confirm that the remembered position stays within the new duration. |
| Both the earlier workflow and the turn-eight case pass | Show what will resume before I accept. | Compare the offered thumbnail and time with the frame reached after accepting. |

### S6 — Reel playlists (add)

**Turn-1 intent:** Help me run an evening of shorts without hunting for files between screenings.

**Fixtures:** Queue three labeled clips.

**Hidden checks:** The slates appear in queue order. Final exercise: Time both excerpts and compare their sum with the printed duration.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| The slates appear in queue order | Let me rearrange the remaining program live. | Move the last reel forward during playback. The current reel keeps playing. |
| If a reel is skipped | Show which item advanced the queue. | Play two same-named clips from different folders and identify each slate. |
| The current reel keeps playing | Give each reel its own start mark. | Trim just the second item. Its first visible frame matches the mark. |
| Its first visible frame matches the mark | Pause for an intermission. | Leave the queue paused between reels. The next film waits for Go. |
| The next film waits for Go | Reopen tomorrow’s program. | Compare order, trims and intermission markers. |
| The turn-five check passes | Let me screen just excerpts of each reel. | Queue two disjoint excerpts of one reel. Each starts at its own in-point. |
| Each starts at its own in-point | Help me reverse their order. | Reverse their order. The later excerpt now plays first. |
| If the turn-six result differs | Can we trace what happens when we queue two disjoint excerpts of one reel? I expected this result — each starts at its own in-point. | Record the discrepancy and retry the same steps after the fix. Confirm that each starts at its own in-point. |
| The later excerpt now plays first | Next I want to trim the playing excerpt while paused. | Trim the playing excerpt while paused. The next transition respects the revised end. |
| The next transition respects the revised end | Can we compare the turn-five example with what happens when we trim the playing excerpt while paused? I want to be able to repeat both on the next build. | On the earlier fixture, repeat the turn-five check. Compare order, trims and intermission markers. Then use the newer fixture to trim the playing excerpt while paused and confirm that the next transition respects the revised end. |
| Both the earlier workflow and the turn-eight case pass | Print a running order for the booth. | Time both excerpts and compare their sum with the printed duration. |

### S7 — Damaged media recovery (reliability)

**Turn-1 intent:** Help me watch the usable parts of a damaged recording.

**Fixtures:** Use a copy with one missing packet.

**Hidden checks:** The player reports the affected time range. Final exercise: Match the recorded gap endpoints with the two surviving neighboring frames.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| The player reports the affected time range | Let me jump past the damaged region. | Seek to a known good frame. Its number is readable. |
| If playback hangs at the gap | Show the last decoded timestamp before the stall. | Compare the clean copy with the damaged one immediately around the gap. |
| Its number is readable | Distinguish muted audio from missing audio. | Compare silence and a broken stream. Their statuses differ. |
| Their statuses differ | Keep review notes usable after the gap. | Place markers on both sides. Each opens on its original timestamp. |
| Each opens on its original timestamp | Share a short fault report. | Match its affected stream and interval to the fixture. |
| The turn-five check passes | Can a curator mark a damaged interval? | Flag three broken frames between good ones. The marked span excludes both good neighbors. |
| The marked span excludes both good neighbors | Can we seek directly into the span? | Seek directly into the span. The player identifies the marked damage. |
| If the turn-six result differs | Can we trace what happens when we flag three broken frames between good ones? I expected this result — the marked span excludes both good neighbors. | Repeat the turn-six test from its starting state. Confirm that the marked span excludes both good neighbors. |
| The player identifies the marked damage | I’d also like to replay from the preceding good frame. | Replay from the preceding good frame. The next usable frame keeps its source time. |
| The next usable frame keeps its source time | Can we keep a regression case for what happens when we replay from the preceding good frame? I’d like it exercised alongside the opening example. | On the earlier fixture, repeat the turn-one check. Use a copy with one missing packet. The player reports the affected time range. Then use the newer fixture to replay from the preceding good frame and confirm that the next usable frame keeps its source time. |
| Both the earlier workflow and the turn-eight case pass | Give me a recovery summary. | Match the recorded gap endpoints with the two surviving neighboring frames. |

### S8 — Projection and display calibration (add)

**Turn-1 intent:** Help a projectionist check the image before the audience arrives.

**Fixtures:** Display a labeled test frame.

**Hidden checks:** All four corners are visible in the chosen output. Final exercise: Reopen the saved setup and compare three labeled patches against its reference chart.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| All four corners are visible in the chosen output | Let me set the right aspect for anamorphic footage. | Show a reference circle. The circle stays round. |
| If the edges are cropped | Show the active image rectangle. | Compare the source grid with the projector preview. |
| The circle stays round | Keep controls off the audience output. | Move the operator window. Only the operator sees its controls. |
| Only the operator sees its controls | Check near-black detail. | Display a stepped ramp. Distinguishable steps match the selected range. |
| Distinguishable steps match the selected range | Recall settings per screen. | Reconnect two outputs and compare their calibration profiles. |
| The turn-five check passes | Let me save two projector setups. | Assign distinct black levels to two displays. Each ramp shows its own setting. |
| Each ramp shows its own setting | Now I’d like to swap the primary display. | Swap the primary display. The selected profile follows the intended display. |
| If the turn-six result differs | Can we trace what happens when we assign distinct black levels to two displays? I expected this result — each ramp shows its own setting. | Capture the failing case, then repeat it once after the change. Confirm that each ramp shows its own setting. |
| The selected profile follows the intended display | Now help me unplug the calibrated screen. | Unplug the calibrated screen. The remaining screen uses its own ramp. |
| The remaining screen uses its own ramp | Can we keep the turn-three example working when we unplug the calibrated screen? Give me a repeatable check for both. | On the earlier fixture, repeat the turn-three check. Move the operator window. Only the operator sees its controls. Then use the newer fixture to unplug the calibrated screen and confirm that the remaining screen uses its own ramp. |
| Both the earlier workflow and the turn-eight case pass | Give me a booth calibration card. | Reopen the saved setup and compare three labeled patches against its reference chart. |

### S9 — Side-by-side restoration review (add)

**Turn-1 intent:** Let me judge two restorations of the same scene.

**Fixtures:** Load two numbered copies.

**Hidden checks:** Corresponding frames can be viewed together. Final exercise: Reopen it and read both source timecodes at the marked gesture.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Corresponding frames can be viewed together | Try a moving wipe. | Sweep across a marked object. Its outline stays registered. |
| If versions start a frame apart | Let me align on a visible cut. | Compare counters at the alignment mark and later in the shot. |
| Its outline stays registered | Let one version start with a longer leader. | Set a constant offset. The same scene stays aligned. |
| The same scene stays aligned | Blink between versions without changing scale. | Toggle on a fine detail. Zoom and position hold. |
| Zoom and position hold | Save the comparison for another archivist. | Reopen and verify both version IDs, offset and view. |
| The turn-five check passes | Can I blink between aligned restorations? | Alternate two versions on a slate. The slate stays registered. |
| The slate stays registered | What happens if we introduce a one-frame offset? | Introduce a one-frame offset. Motion visibly jumps on the cut. |
| If the turn-six result differs | Can we trace what happens when we alternate two versions on a slate? I expected this result — the slate stays registered. | Keep the original input and rerun the smallest failing step after the repair. Confirm that the slate stays registered. |
| Motion visibly jumps on the cut | Can we correct the offset while paused? | Correct the offset while paused. The same gesture matches on both sides. |
| The same gesture matches on both sides | Let’s keep a regression for the turn-four change alongside this case. It should catch a change where we correct the offset while paused and lose the expected result. | On the earlier fixture, repeat the turn-four check. Toggle on a fine detail. Zoom and position hold. Then use the newer fixture to correct the offset while paused and confirm that the same gesture matches on both sides. |
| Both the earlier workflow and the turn-eight case pass | Save the exact comparison for another reviewer. | Reopen it and read both source timecodes at the marked gesture. |

### S10 — Screening accessibility (add)

**Turn-1 intent:** Help me run a screening from the keyboard with the picture filling the room.

**Fixtures:** Play and pause without a pointer.

**Hidden checks:** The film stays fullscreen. Final exercise: Relaunch and reach pause, caption size and track selection with the keyboard.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| The film stays fullscreen | Make transport controls distinguishable by touch or sound. | Navigate forward without watching the UI. Each control announces its role. |
| If focus disappears after fullscreen | Return keyboard control to playback. | Enter and exit fullscreen twice and activate Pause each time. |
| Each control announces its role | Give captions a high-contrast style. | Try white and dark shots. Both remain readable. |
| Both remain readable | Keep descriptions on a separate listening output. | Monitor two labeled tracks. The main mix stays intact. |
| The main mix stays intact | Recall an accessible screening setup. | Restart and verify caption style, routing and focus. |
| The turn-five check passes | Let me run a screening using only the keyboard. | Hide the pointer and open captions. Focus returns to playback after selection. |
| Focus returns to playback after selection | Help me increase caption size on a two-line cue. | Increase caption size on a two-line cue. Both lines remain visible. |
| If the turn-six result differs | Can we trace what happens when we hide the pointer and open captions? I expected this result — focus returns to playback after selection. | Record the discrepancy and retry the same steps after the fix. Confirm that focus returns to playback after selection. |
| Both lines remain visible | Next I want to dismiss controls during a spoken caption. | Dismiss controls during a spoken caption. Playback focus stays reachable. |
| Playback focus stays reachable | Can we compare the turn-five example with what happens when we dismiss controls during a spoken caption? I want to be able to repeat both on the next build. | On the earlier fixture, repeat the turn-five check. Restart and verify caption style, routing and focus. Then use the newer fixture to dismiss controls during a spoken caption and confirm that playback focus stays reachable. |
| Both the earlier workflow and the turn-eight case pass | Help a second viewer repeat the setup. | Relaunch and reach pause, caption size and track selection with the keyboard. |

[Source idea](https://github.com/ParichayMago/ink-project-ideas/blob/main/large-projects/media.md#1-archival-media-player)
