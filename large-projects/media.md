# Media creation and playback

[Browse all 50 projects](README.md) · [How to choose a follow-up](README.md#using-a-milestone)

## 1. Archival media player

A film archivist can watch restored footage, change soundtracks, and resume at the same frame.

**Engineering depth.** Variable frame rates, competing playback clocks, track switching, damaged files, and device changes interact even when libraries do the decoding.

**Milestones** — [Playback clock](#11-playback-clock) · [Soundtracks and captions](#12-soundtracks-and-captions) · [Frame review](#13-frame-review) · [Screening notes](#14-screening-notes) · [Interrupted viewing](#15-interrupted-viewing) · [Reel playlists](#16-reel-playlists) · [Damaged media recovery](#17-damaged-media-recovery) · [Projection and display calibration](#18-projection-and-display-calibration) · [Side-by-side restoration review](#19-side-by-side-restoration-review) · [Screening accessibility](#110-screening-accessibility)

### 1.1 Playback clock

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | I want to watch a local film and know the picture and sound stay together. | Play a clip with a flash and click at the start and end. Measure the offset at both markers to expose drift. |
| 2 | If the opening check passes | Can I see which stream is getting ahead? | Read the offset at the first and last flash. |
| 2 | If the final click drifts | Help me find where the picture first falls behind the sound. | Compare flash-to-click offsets at the first, middle and last marker. |
| 3 | Offsets agree at normal speed | Let me watch the same reel at half speed. | Two marked frames take twice as long and retain their order. |
| 4 | The screening needs speed changes | Let me return to normal speed by ear. If there’s a pop, smooth out the transition. | Record a sustained tone across both speed changes and listen at the switch. |
| 5 | Seeking works but you haven’t crossed silence | Play straight through a quiet gap. | Check the next flash against its click after ten seconds of silence. |

### 1.2 Soundtracks and captions

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | I have a multilingual print. Help me follow the right performance. | Load a clip with two spoken-language tracks and one caption track. Switch between the two labeled voices at one cue and verify the subtitle stays on that cue. |
| 2 | If the opening check passes | Let me audition each voice at the same line. | Swap twice during one exchange and compare the displayed language with the voice. |
| 2 | If the wrong voice plays | Show me which stream is actually sounding when I select French. | Use tracks saying their own language and listen after switching twice. |
| 3 | The selected voice is audible | Can I correct subtitles that arrive late? | Shift a marked caption by half a second and step across both edges. |
| 4 | The captioned clip works | Leave the captions off on this silent reel. | Change to a clip without subtitles and inspect the track controls. |
| 5 | You have another reel with different track ordering | Remember my language preference when the tracks change order. | Open two clips with reversed audio stream indexes and listen to the selected line. |

### 1.3 Frame review

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | I need to land on the exact frame where this cut happens. | Seek to a numbered frame between keyframes in a variable-frame-rate clip. Step back and forward and compare its number and timestamp. |
| 2 | If the opening check passes | Let me move one frame either way. | Compare the burned-in numbers through three steps forward and back. |
| 2 | If seeking lands on a nearby keyframe | Can you reach the numbered frame I picked from either direction? | Seek forward and backward to the same non-keyframe and read its number. |
| 3 | Single-frame stepping is exact | That cut is close to a keyframe. Can we inspect both sides? | Land just before and just after it by timestamp and compare displayed frames. |
| 4 | You can identify the cut by eye | Give me a way to mark the exact cut I picked. | Jump away and back to the saved marker on a variable-rate shot. |
| 5 | The saved cut can be recalled | Can I copy a still of what I’m actually seeing? | Compare the exported frame number with the paused display after a reverse step. |

### 1.4 Screening notes

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help me collect the moments I want to discuss after the screening. | Mark two distinct scenes and return to each. Recall the notes in reverse order and match the visible scene to each label. |
| 2 | If the opening check passes | Let me distinguish two notes at the same instant. | Give both different labels and reopen each. |
| 2 | If both notes jump to one scene | Keep the saved time tied to the note I clicked. | Mark opposite ends of the reel and recall each in reverse order. |
| 3 | Two labeled notes recall correctly | Can I adjust a note that landed one frame late? | Move just one note and check its neighbor stays put. |
| 4 | A point note cannot describe the shot | I'd like a note to cover a whole shot. | Mark in and out across a cut and replay only that span. |
| 5 | Reviewers need the notes outside the player | Give the editor my notes in reel order. | Add notes out of order and verify exported timestamps and labels. |

### 1.5 Interrupted viewing

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Let me pick up this screening tomorrow with the commentary and captions I chose. | Quit mid-scene, reopen, and verify frame, track language, subtitle offset, and volume. Unplug the audio device and check the clock after recovery. |
| 2 | If the opening check passes | What happens if the commentary track disappears? | Replace a test copy with one lacking commentary and inspect the fallback language. |
| 2 | If resume picks the wrong edition | Help the player tell my two cuts apart. | Stop same-named copies at different scenes, restart, and check both. |
| 3 | A missing track has a usable fallback | Can I resume two editions with the same filename independently? | Stop each version at a different frame and reopen both. |
| 4 | You want a clean screening after testing resume | Let me choose whether to resume or start tonight’s screening fresh. | Start over once and verify the other edition’s position. |
| 5 | Resume survives an ordinary close | Close during a seek and recover gracefully. | Reopen and find a confirmed playable frame within the reel bounds. |

### 1.6 Reel playlists

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help me run an evening of shorts without hunting for files between screenings. | Queue three labeled clips. The slates appear in queue order. |
| 2 | The slates appear in queue order | Let me rearrange the remaining program live. | Move the last reel forward during playback. The current reel keeps playing. |
| 2 | If a reel is skipped | Show which item advanced the queue. | Play two same-named clips from different folders and identify each slate. |
| 3 | The current reel keeps playing | Give each reel its own start mark. | Trim just the second item. Its first visible frame matches the mark. |
| 4 | Its first visible frame matches the mark | Pause for an intermission. | Leave the queue paused between reels. The next film waits for Go. |
| 5 | The next film waits for Go | Reopen tomorrow’s program. | Compare order, trims and intermission markers. |

### 1.7 Damaged media recovery

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help me watch the usable parts of a damaged recording. | Use a copy with one missing packet. The player reports the affected time range. |
| 2 | The player reports the affected time range | Let me jump past the damaged region. | Seek to a known good frame. Its number is readable. |
| 2 | If playback hangs at the gap | Show the last decoded timestamp before the stall. | Compare the clean copy with the damaged one immediately around the gap. |
| 3 | Its number is readable | Distinguish muted audio from missing audio. | Compare silence and a broken stream. Their statuses differ. |
| 4 | Their statuses differ | Keep review notes usable after the gap. | Place markers on both sides. Each opens on its original timestamp. |
| 5 | Each opens on its original timestamp | Share a short fault report. | Match its affected stream and interval to the fixture. |

### 1.8 Projection and display calibration

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help a projectionist check the image before the audience arrives. | Display a labeled test frame. All four corners are visible in the chosen output. |
| 2 | All four corners are visible in the chosen output | Let me set the right aspect for anamorphic footage. | Show a reference circle. The circle stays round. |
| 2 | If the edges are cropped | Show the active image rectangle. | Compare the source grid with the projector preview. |
| 3 | The circle stays round | Keep controls off the audience output. | Move the operator window. Only the operator sees its controls. |
| 4 | Only the operator sees its controls | Check near-black detail. | Display a stepped ramp. Distinguishable steps match the selected range. |
| 5 | Distinguishable steps match the selected range | Recall settings per screen. | Reconnect two outputs and compare their calibration profiles. |

### 1.9 Side-by-side restoration review

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Let me judge two restorations of the same scene. | Load two numbered copies. Corresponding frames can be viewed together. |
| 2 | Corresponding frames can be viewed together | Try a moving wipe. | Sweep across a marked object. Its outline stays registered. |
| 2 | If versions start a frame apart | Let me align on a visible cut. | Compare counters at the alignment mark and later in the shot. |
| 3 | Its outline stays registered | Let one version start with a longer leader. | Set a constant offset. The same scene stays aligned. |
| 4 | The same scene stays aligned | Blink between versions without changing scale. | Toggle on a fine detail. Zoom and position hold. |
| 5 | Zoom and position hold | Save the comparison for another archivist. | Reopen and verify both version IDs, offset and view. |

### 1.10 Screening accessibility

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help me run a screening from the keyboard with the picture filling the room. | Play and pause without a pointer. The film stays fullscreen. |
| 2 | The film stays fullscreen | Make transport controls distinguishable by touch or sound. | Navigate forward without watching the UI. Each control announces its role. |
| 2 | If focus disappears after fullscreen | Return keyboard control to playback. | Enter and exit fullscreen twice and activate Pause each time. |
| 3 | Each control announces its role | Give captions a high-contrast style. | Try white and dark shots. Both remain readable. |
| 4 | Both remain readable | Keep descriptions on a separate listening output. | Monitor two labeled tracks. The main mix stays intact. |
| 5 | The main mix stays intact | Recall an accessible screening setup. | Restart and verify caption style, routing and focus. |

## 2. Nonlinear video editor

A documentary editor cuts proxies on a laptop and finishes against camera originals.

**Engineering depth.** Ripple edits, mixed time bases, proxy identity, overlapping effects, and render reproducibility make timeline correctness a lasting problem.

**Milestones** — [Rough cut](#21-rough-cut) · [Bins and selects](#22-bins-and-selects) · [Timeline revision](#23-timeline-revision) · [Transitions and titles](#24-transitions-and-titles) · [Conform originals](#25-conform-originals) · [Multicam editing](#26-multicam-editing) · [Speed ramps and freeze frames](#27-speed-ramps-and-freeze-frames) · [Color matching across shots](#28-color-matching-across-shots) · [Revision comparison](#29-revision-comparison) · [Project interchange](#210-project-interchange)

### 2.1 Rough cut

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Let me cut an interview down and hear how the joins sound. | Cut numbered frames out of two clips. Compare frame order and audio joins in the preview and first export. |
| 2 | If the opening check passes | Play the sentence across the cut so I can hear the join. | Compare a clap on both sides against the source samples. |
| 2 | If audio changes at the wrong cut | Can we isolate this join with just a clap and two numbered frames? | Compare the clap position before and after trimming once. |
| 3 | The cut sounds clean | Trim the tail without moving the head. | Inspect source in-point and timeline start before and after. |
| 4 | You want to preserve the timing gap | Can I lift that middle shot without closing the gap? | Compare timeline duration and check silence in the gap. |
| 5 | The rough edit differs meaningfully from the source | Give me a version I can compare with the uncut interview. | Toggle sequences and count the numbered frames without changing the originals. |

### 2.2 Bins and selects

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help me find usable interview takes in a pile of footage. | Import three labeled takes and identify one chosen sentence. Mark the sentence as a select, leave the bin and verify it opens on the intended words. |
| 2 | If the opening check passes | Keep my selects even when I rename a take. | Rename its bin label and replay the marked sentence. |
| 2 | If a select starts on the wrong word | Show the source range behind this select. | Replay the saved boundaries against the original sentence. |
| 3 | One select survives a rename | Let two selections share a clip without sharing their handles. | Trim one select and inspect the other’s in/out points. |
| 4 | Two camera rolls share a filename | Help me find a take whose camera filename repeats. | Import two different clips called 001 and identify each by its slate. |
| 5 | The selections now replay the right sentences | Lay only my picks into a rough stringout. | Compare the resulting sequence labels and order with the selected takes. |

### 2.3 Timeline revision

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | I need to shorten the opening without knocking the interview out of sync. | Ripple an edit across linked picture and sound while a music track is locked. Undo and compare all three track positions. |
| 2 | If the opening check passes | Show me what will move before I close this gap. | Compare the affected-clip preview with the committed shift. |
| 2 | If ripple moves the music | Keep my locked music marker exactly where I placed it. | Compare its absolute timestamp across a trim and undo. |
| 3 | The move preview matches the edit | Keep the music cue at the same absolute time. | Ripple a linked dialogue edit past a locked music marker. |
| 4 | The lock held during the ripple | I need to undo the trim after moving the playhead. | Undo and check clip links, offsets, and playhead policy. |
| 5 | One trim can be undone in isolation | Can two overlapping trims be revised separately? | Apply two cuts, undo one, and compare the remaining audio join and sequence length. |

### 2.4 Transitions and titles

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Make an opening I can show at a rough-cut screening. | Place a title over the first shot and transition into the interview. Compare the first title frame and last transition frame in preview and export. |
| 2 | If the opening check passes | Let me hear the incoming speaker before I see them. | Measure the audio and picture cut points separately. |
| 2 | If a title or dissolve flashes | Step me through the first bad frame of the opening. | Compare the last clean frame, transition edges and next shot. |
| 3 | The incoming voice starts at the intended frame | Can I tell when a dissolve has run out of source frames? | Extend beyond available handles and inspect the actual transition duration. |
| 4 | The title is hard to see over bright footage | Make the title legible over a bright shot. | Compare the title on dark and bright frames at viewing size. |
| 5 | The opening plays correctly in preview | Render just the opening for review. | Compare the first and last rendered frames with the marked range. |

### 2.5 Conform originals

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | I cut this on lightweight copies. Give me the same edit from the originals. | Relink two same-named sources with different IDs. Verify the correct originals appear at the same cut frames in a full-resolution export. |
| 2 | If the opening check passes | Show me which source a proxy points to. | Inspect IDs on two proxies with the same basename. |
| 2 | If identical filenames get mixed up | Help me reconnect this shot without guessing from its basename. | Use slates A and B and check the conformed frame at each edit. |
| 3 | One proxy binds to the right slate | One original is offline. Help me fix just that shot. | Relink one item and verify the other bindings stay intact. |
| 4 | Relinking works at native dimensions | Retain framing when a proxy has smaller dimensions. | Check the position of a corner landmark after conform. |
| 5 | The conformed shots match in place | Can I rebuild the cut after moving the media folder? | Reopen in a fresh folder, relink, and compare the export frame sequence. |

### 2.6 Multicam editing

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help me cut between two recordings of one performance. | Align two camera slates. Their clap occurs on the same timeline frame. |
| 2 | Their clap occurs on the same timeline frame | Switch angles during playback. | Record two switches. Cuts land at the chosen times. |
| 2 | If the claps disagree | Show the source offset for each angle. | Compare waveforms before and after nudging one angle. |
| 3 | Cuts land at the chosen times | Keep one continuous sound source. | Switch picture twice. The audio waveform stays continuous. |
| 4 | The audio waveform stays continuous | Slip a late camera by one frame. | Inspect later switches. Only that angle’s source time changes. |
| 5 | Only that angle’s source time changes | Deliver a flattened cut. | Compare exported frame labels at both switches. |

### 2.7 Speed ramps and freeze frames

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Let a moment slow down naturally before returning to normal. | Retime a shot with burned-in frame numbers. Source frames remain in intended order. |
| 2 | Source frames remain in intended order | Hold one frame on a gesture. | Count the held exposures. Only the selected picture repeats. |
| 2 | If slow motion jumps backward | Plot timeline time against source time. | Check samples immediately before and after the jump. |
| 3 | Only the selected picture repeats | Ease back to normal speed. | Inspect frame increments. The ramp ends at unit speed. |
| 4 | The ramp ends at unit speed | Choose what happens to linked speech. | Compare pitch-preserving and muted options. Downstream sync marks stay fixed. |
| 5 | Downstream sync marks stay fixed | Reopen and render the ramp. | Compare boundary frames and total duration. |

### 2.8 Color matching across shots

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Make cuts between these cameras feel like one scene. | Match two chart shots. Neutral patches agree within a chosen tolerance. |
| 2 | Neutral patches agree within a chosen tolerance | Match exposure before saturation. | Adjust a gray step. Its neighbors keep their order. |
| 2 | If the match shifts skin tones | Show individual patch errors. | Compare gray and skin-reference patches independently. |
| 3 | Its neighbors keep their order | Keep one shot deliberately warmer. | Override a group grade. Other shots keep their shared grade. |
| 4 | Other shots keep their shared grade | Review matches at the cut. | Loop around the edit. Both scopes use the same scale. |
| 5 | Both scopes use the same scale | Export with grading metadata captured. | Compare chart patches in preview and decoded output. |

### 2.9 Revision comparison

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help me explain the differences between yesterday’s cut and today’s. | Compare sequences differing by one trim. The changed interval is identified. |
| 2 | The changed interval is identified | Distinguish a move from a deletion. | Move a whole shot. It is recognized at its new time. |
| 2 | If a whole sequence looks changed | Match clips by source identity. | Insert one frame at the head and inspect subsequent matches. |
| 3 | It is recognized at its new time | Review audio-only edits. | Change one gain key. The picture comparison remains clear. |
| 4 | The picture comparison remains clear | Accept one change into a review copy. | Inspect sibling edits. Only the chosen change carries across. |
| 5 | Only the chosen change carries across | Share a timecoded change list. | Jump to three listed edits in the revision. |

### 2.10 Project interchange

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Let a sound editor pick up the exact cut I made. | Export linked clips and import into a clean project. Source ranges match the edit. |
| 2 | Source ranges match the edit | Send extra audio handles. | Request one second at each end. Available media is included. |
| 2 | If imported cuts slip | Show the time-base conversion for one cut. | Compare source and timeline endpoints on a non-integer-rate clip. |
| 3 | Available media is included | Report effects the receiver cannot represent. | Add an unsupported transition. It is listed with its time range. |
| 4 | It is listed with its time range | Relink media by stable identity. | Move same-named files. Imported edits use the right slates. |
| 5 | Imported edits use the right slates | Compare a reference movie on return. | Check cuts, guide clicks and duration together. |

## 3. Digital audio workstation

A musician records, edits, automates, and mixes a multitrack session.

**Engineering depth.** Real-time scheduling, latency compensation, tempo maps, nondestructive edits, and offline bounce must agree.

**Milestones** — [Multitrack take](#31-multitrack-take) · [Routing and buses](#32-routing-and-buses) · [Musical edits](#33-musical-edits) · [Automation lanes](#34-automation-lanes) · [Mixdown](#35-mixdown) · [MIDI recording](#36-midi-recording) · [Latency compensation](#37-latency-compensation) · [Take comping](#38-take-comping) · [Tempo extraction](#39-tempo-extraction) · [Stems and delivery versions](#310-stems-and-delivery-versions)

### 3.1 Multitrack take

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | I want to record a second part while hearing the first. | Use a loopback click at a known offset. Measure its recorded position on both tracks after compensating the declared device latency. |
| 2 | If the opening check passes | Let me punch in over just the missed bar. | Record between two markers and inspect neighboring samples. |
| 2 | If the second take lands late | Help me separate recording delay from what I heard in the monitor. | Compare a recorded loopback impulse with the project click. |
| 3 | The punch-in boundaries are clean | Can I choose between two takes without moving either? | Switch takes at a click and compare alignment. |
| 4 | Monitoring is the remaining obstacle | Make monitoring usable when I mute the armed track. | Record a short loop and distinguish input monitor from recorded playback. |
| 5 | Both takes are audible and aligned | Get me back to the first take after a restart. | Reopen and inspect selected take, offsets and unaffected source recordings. |

### 3.2 Routing and buses

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | I want the drum tracks to behave like one section of the mix. | Route two distinguishable tones through one group and listen to its output. Mute the group and verify both tones disappear while an unrelated tone remains. |
| 2 | If the opening check passes | Turn down the group while keeping the drum balance. | Measure both output levels before and after a group gain change. |
| 2 | If only one source reaches the group | Show where the missing tone stops in the signal path. | Solo each input and measure the bus before and after its fader. |
| 3 | Both tones follow the group fader | Let me keep some dry signal with a parallel effect. | Bypass the return and compare the dry channel level. |
| 4 | A muted group is hard to diagnose | Can you show me why this bus went silent? | Mute its parent, inspect the routing, then restore it. |
| 5 | Solo tests confirm the intended routing | Save that routing with the session. | Reopen and test each bus with one input sounding at a time. |

### 3.3 Musical edits

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Let me change tempo halfway through without losing the groove. | Put one region on a beat grid and another on an absolute clock. Verify their intended anchors through a tempo change and undo. |
| 2 | If the opening check passes | Let a clip follow the downbeat when the tempo changes. | Change 120 to 90 BPM and compare its beat and wall-clock anchors. |
| 2 | If both regions shift together | Let this spoken cue keep time with picture when the tempo changes. | Record its sample position before and after changing BPM. |
| 3 | Beat-locked regions follow the change | I want this voice cue pinned to the picture instead. | Repeat the tempo edit and inspect the cue timestamp. |
| 4 | The voice cue stays at its picture time | Let me split a bar right at the tempo boundary. | Play both halves and check for duplicate or missing clicks. |
| 5 | The split plays cleanly across the boundary | Make the edit reversible as one musical decision. | Undo and compare the tempo map and both anchor types. |

### 3.4 Automation lanes

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | I want a mix to breathe over the course of a verse. | Draw a fade on one sustained tone and listen to two points along it. Measure gain on the same source sample before, at and after the marked fade. |
| 2 | If the opening check passes | Let me move one breakpoint without shifting its neighbors. | Inspect timestamps immediately either side of the edit. |
| 2 | If the fade misses its beat | Show the rendered sample where the gain starts changing. | Place the ramp on a known click and compare its start in the bounce. |
| 3 | Moving one breakpoint leaves its neighbors alone | I need a sudden mute as well as a gradual fade. | Bounce the step and ramp and compare their shapes. |
| 4 | The ramp and mute sound distinct | Can I listen without the automation and bring it back? | Toggle twice and measure the restored gain at the same sample. |
| 5 | Bypass restores the intended curve | Copy that move to the next verse. | Compare the copied curve shape and its offset from each verse marker. |

### 3.5 Mixdown

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | I want the exported mix to match the fader moves I hear. | Automate a mute and gain ramp on known signals. Compare transition positions and decoded samples between playback capture and bounce. |
| 2 | If the opening check passes | Let me render just a marked chorus. | Match the output length to the selected sample interval. |
| 2 | If bounce and playback disagree | Narrow it down to one track and one gain change. | Compare the transition sample and peak in both paths. |
| 3 | The marked range renders correctly | Give the reverb tail time to finish. | Compare tail energy with and without the chosen extension. |
| 4 | The tail is audible in the export | Can I tell if the bounce clips? | Mix two known signals above the target peak and inspect flagged sample positions. |
| 5 | The mix is ready to render away from the studio | Recreate the mix without my audio device plugged in. | Compare two offline renders with identical deterministic effects and settings. |

### 3.6 MIDI recording

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Let me play a keyboard part and edit the performance afterward. | Record three known notes. Pitch and order match the performance. |
| 2 | Pitch and order match the performance | Nudge one note late. | Move only its start. Adjacent notes stay fixed. |
| 2 | If notes remain held | Show the note-off paired with each note-on. | Inspect overlapping repetitions of one pitch. |
| 3 | Adjacent notes stay fixed | Quantize gently rather than rigidly. | Compare 0%, partial and full strength. Timing moves toward the grid. |
| 4 | Timing moves toward the grid | Preserve pedal expression. | Record pedal-up mid-chord. Held notes release at the intended tick. |
| 5 | Held notes release at the intended tick | Export the performance. | Reimport and compare pitches, durations and controllers. |

### 3.7 Latency compensation

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help parallel tracks arrive together through different effect chains. | Mix duplicate impulses with a delayed effect path. Compensated attacks coincide. |
| 2 | Compensated attacks coincide | Add another delayed bus. | Compare wet and dry peaks. Nested routing stays aligned. |
| 2 | If the sum has two peaks | Separate reported delay from actual delay. | Measure a bypassed effect and a known fixed-delay fixture. |
| 3 | Nested routing stays aligned | Change block size while stopped. | Replay at two sizes. Measured alignment holds. |
| 4 | Measured alignment holds | Give a recording path low latency. | Arm one track. Monitoring delay is reported separately. |
| 5 | Monitoring delay is reported separately | Compare bounce and live capture. | Measure sample alignment at three routing points. |

### 3.8 Take comping

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help me assemble a vocal performance from several takes. | Choose phrases from two labeled recordings. The chosen readings play in sequence. |
| 2 | The chosen readings play in sequence | Move the comp boundary by ear. | Slide a join. Both underlying takes remain intact. |
| 2 | If a phrase uses the wrong take | Show source identity under the comp lane. | Solo either side of its split. |
| 3 | Both underlying takes remain intact | Smooth a breath at the join. | Compare two crossfade lengths. The syllable onset stays put. |
| 4 | The syllable onset stays put | Audition an alternate phrase temporarily. | Release audition. The approved choice returns. |
| 5 | The approved choice returns | Reopen the comp after relocating audio. | Check selected takes, cuts and crossfades. |

### 3.9 Tempo extraction

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Let a freely played recording guide the session grid. | Mark four downbeats in an uneven take. Grid lines meet the chosen transients. |
| 2 | Grid lines meet the chosen transients | Add a missed beat without doubling tempo. | Insert one marker. Neighboring bar numbers remain sensible. |
| 2 | If the grid shifts existing audio | Keep the reference recording anchored. | Compare source sample positions before and after mapping. |
| 3 | Neighboring bar numbers remain sensible | Refine a gradual accelerando. | Compare interior beats. Phase error falls between anchors. |
| 4 | Phase error falls between anchors | Try another meter for the bridge. | Change the signature. Elapsed audio time is preserved. |
| 5 | Elapsed audio time is preserved | Export the map to a new session. | Compare downbeat sample positions. |

### 3.10 Stems and delivery versions

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help me give a mixer separate stems that add back to my mix. | Export two linear buses. Their sum matches the reference within tolerance. |
| 2 | Their sum matches the reference within tolerance | Include identical start times. | Place silence before one entrance. Stems align without manual nudging. |
| 2 | If stems double a shared return | Trace which exports contain the return. | Solo the return and inspect every stem. |
| 3 | Stems align without manual nudging | Handle a nonlinear master explicitly. | Enable a limiter. The delivery report identifies the affected comparison. |
| 4 | The delivery report identifies the affected comparison | Print an instrumental version. | Mute the vocal group. Shared effects follow the chosen routing. |
| 5 | Shared effects follow the chosen routing | Recreate the delivery from saved settings. | Compare stem count, names and alignment. |

## 4. Sample instrument builder

A sound designer turns recorded notes into a playable instrument with expressive transitions.

**Engineering depth.** Pitch mapping, loop seams, streaming, voice stealing, sustain pedals, and release samples all share note state.

**Milestones** — [First instrument](#41-first-instrument) · [Loop and envelope editing](#42-loop-and-envelope-editing) · [Expressive playing](#43-expressive-playing) · [Streaming and voice limits](#44-streaming-and-voice-limits) · [Portable instrument](#45-portable-instrument) · [Articulation switching](#46-articulation-switching) · [Modulation matrix](#47-modulation-matrix) · [Mic positions and round robins](#48-mic-positions-and-round-robins) · [Tuning systems](#49-tuning-systems) · [Instrument maintenance](#410-instrument-maintenance)

### 4.1 First instrument

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Make these few recorded notes playable across a keyboard. | Map labeled root samples to adjacent zones. Play root and boundary notes and verify which sample and pitch each uses. |
| 2 | If the opening check passes | Let me hear where the next sample takes over. | Play notes either side of each key boundary and identify the root sample. |
| 2 | If the wrong root sample sounds | Show me why this key belongs to that zone. | Trigger the last key in one zone and first key in the next. |
| 3 | Boundary keys select the right sample | Tune one sample without shifting the whole keyboard. | Compare root pitch for the edited zone and its neighbor. |
| 4 | A gap in the map is audible | What should an unmapped note sound like? | Play a gap and inspect the documented fallback or silence. |
| 5 | The map plays correctly in memory | Save this keyboard map and reopen it. | Check root key, ranges and pitch on three marked notes. |

### 4.2 Loop and envelope editing

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help me sustain a short recording like a playable note. | Hold a key longer than its source and listen to the loop. Listen past the source’s original end and check the note releases on key-up. |
| 2 | If the opening check passes | Let me audition the exact join. | Compare several repeats at the marked endpoints. |
| 2 | If a sustained note clicks | Let me hear the seam in isolation before changing the envelope. | Compare a hard join and a short overlap at equal level. |
| 3 | The join repeats steadily | I want the release to fade even when I let go inside the loop. | Release at two positions and check envelope continuity. |
| 4 | Release timing sounds natural | Can I hear whether a crossfade helps? | Toggle the blend twice and compare seam energy at matched volume. |
| 5 | A second zone needs different loop points | Keep the loop edits separate for adjacent zones. | Change one zone, save, and recheck both sets of loop points. |

### 4.3 Expressive playing

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Soft notes and hard notes should sound like different performances. | Cross a velocity boundary, alternate repeated notes, and hold the sustain pedal. Inspect source selection and that every held voice releases. |
| 2 | If the opening check passes | Let a soft repeated note alternate performances. | Trigger the same key four times at fixed velocity and record sample IDs. |
| 2 | If notes hang after pedal-up | Show which event still owns that voice. | Release keys and pedal in opposite orders and count remaining voices. |
| 3 | Repeated notes alternate correctly | Help me soften the obvious velocity boundary. | Sweep velocities around the split and compare level and timbre. |
| 4 | The velocity crossing sounds acceptable | Can a sustained chord release one note at a time? | Lift one key before pedal-up and inspect the active voices. |
| 5 | Individual note releases work | Reset the pedal during playback without a stuck note. | Hold several notes, release all, and verify silence after the envelopes. |

### 4.4 Streaming and voice limits

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | I want a large instrument to keep playing on a smaller machine. | Play long samples under a deliberately small cache budget. Compare a marked note onset with its event time under cold and warm cache conditions. |
| 2 | If the opening check passes | Make the start of each note immediate. | Compare cold and warm onset positions against their MIDI events. |
| 2 | If dense chords miss their attacks | Tell me which voice or disk read was late. | Compare note-on times and onset samples in cold and warm runs. |
| 3 | The attack timing is measurable | Choose which note to retire when all voices are busy. | Exceed the limit by one and identify the retired voice. |
| 4 | Delayed attacks remain under load | Help me tell disk starvation from intentional voice stealing. | Induce each separately and inspect counts and audio gaps. |
| 5 | Stealing and starvation can be told apart | Repeat the same dense passage after changing cache size. | Compare onset errors and peak memory at both sizes. |

### 4.5 Portable instrument

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | I need this instrument to open on a second machine and survive a dense chord. | Move the bundle, clear cached paths, and exceed the chosen voice limit. Check missing assets, stuck voices, and audible cutoffs. |
| 2 | If the opening check passes | Tell me which source recordings the patch needs. | Compare the manifest with samples played by keys and releases. |
| 2 | If the bundle opens silently | Help me find the first unresolved zone and reconnect only that recording. | Move the bundle, relink one zone and play it plus an unaffected neighbor. |
| 3 | The manifest accounts for the samples | Resolve two samples with the same filename. | Load them from separate zones and listen for their distinctive tones. |
| 4 | Same-named recordings resolve correctly | Help me repair a pack missing one sample. | Remove one asset, relink it, then replay affected and unaffected keys. |
| 5 | A repaired pack plays locally | Move this pack to a clean profile. | Compare root mappings, loops and a fixed performance with the original. |

### 4.6 Articulation switching

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help a performer move between different playing styles in one patch. | Map two labeled articulations. Each produces its own sample family. |
| 2 | Each produces its own sample family | Keep the last style latched. | Play a short phrase. Each note uses the selected style. |
| 2 | If switch notes sound as music | Separate control keys from playable keys. | Record a key switch followed by a held note. |
| 3 | Each note uses the selected style | Try a momentary switch. | Release the modifier. The previous style returns. |
| 4 | The previous style returns | Change style while a note sustains. | Inspect an active voice. Its release uses the declared policy. |
| 5 | Its release uses the declared policy | Reopen the instrument and repeat the phrase. | Compare articulation sequence and note count. |

### 4.7 Modulation matrix

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Let me make an instrument respond to a performer’s gestures. | Route a controller to a filter. A full sweep changes the measured cutoff. |
| 2 | A full sweep changes the measured cutoff | Give velocity a second destination. | Compare soft and loud notes. Both destinations respond. |
| 2 | If the sweep runs backward | Show polarity and destination range. | Check values at controller minimum, center and maximum. |
| 3 | Both destinations respond | Combine two controllers predictably. | Sweep each alone and together. Combined values respect bounds. |
| 4 | Combined values respect bounds | Smooth abrupt gestures. | Send a step. The destination approaches the target over the chosen interval. |
| 5 | The destination approaches the target over the chosen interval | Save and replay the gesture. | Compare destination curves and audible transitions. |

### 4.8 Mic positions and round robins

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Let a player blend close and room microphones without losing the performance. | Load paired mic recordings. The same strike sounds on both channels. |
| 2 | The same strike sounds on both channels | Blend at intermediate levels. | Sweep the room mix. Close and room stay time-aligned. |
| 2 | If mic takes mismatch | Show recording group and round-robin index. | Trigger repeated strikes and compare labels between microphones. |
| 3 | Close and room stay time-aligned | Skip one missing alternate cleanly. | Remove a room variant. The fallback is visible. |
| 4 | The fallback is visible | Reset alternation for repeatable demos. | Replay fixed notes. The mic-pair sequence repeats. |
| 5 | The mic-pair sequence repeats | Export the blended demo. | Compare channel balance and attack positions. |

### 4.9 Tuning systems

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help me play a piece whose scale doesn’t fit standard equal temperament. | Load a small custom tuning. A reference interval has its intended frequency ratio. |
| 2 | A reference interval has its intended frequency ratio | Map an irregular repeating scale. | Play across its boundary. Intervals follow the declared cycle. |
| 2 | If notes shift by an octave | Show root note and reference frequency. | Measure two labeled roots an octave apart. |
| 3 | Intervals follow the declared cycle | Leave percussion zones untuned. | Apply a tuning change. Percussion samples retain their pitch. |
| 4 | Percussion samples retain their pitch | Compare concert-pitch references. | Change the reference frequency. All tuned zones scale consistently. |
| 5 | All tuned zones scale consistently | Reopen a portable tuning preset. | Measure three notes against stored ratios. |

### 4.10 Instrument maintenance

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help me revise a released patch without ruining old sessions. | Load a saved performance against a revised instrument. Obsolete mappings are identifiable. |
| 2 | Obsolete mappings are identifiable | Replace one recording intentionally. | Compare untouched zones. Only the selected source changes. |
| 2 | If a zone silently points elsewhere | Trace the old and new asset identities. | Swap two same-named recordings and inspect the migration. |
| 3 | Only the selected source changes | Keep old articulations callable. | Reopen a previous preset. Unmapped controls are explained. |
| 4 | Unmapped controls are explained | Compare voice use between releases. | Play a dense passage. Per-release peaks are available. |
| 5 | Per-release peaks are available | Package both revisions side by side. | Reopen the old performance with its original release. |

## 5. Music notation and engraving studio

A composer edits a conductor’s score and produces readable individual parts.

**Engineering depth.** Musical time differs from printed spacing, and layout decisions must survive transposition, tuplets, repeats, and page turns.

**Milestones** — [Score entry](#51-score-entry) · [Articulation and dynamics](#52-articulation-and-dynamics) · [Parts and layout](#53-parts-and-layout) · [Rehearsal navigation](#54-rehearsal-navigation) · [Publication](#55-publication) · [Percussion notation](#56-percussion-notation) · [Guitar tablature](#57-guitar-tablature) · [Complex meters](#58-complex-meters) · [Lyrics and verses](#59-lyrics-and-verses) · [Score interchange](#510-score-interchange)

### 5.1 Score entry

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help me put this two-voice phrase on paper and hear it back. | Enter a triplet against straight eighths. Count beats in the measure and compare simultaneous notes in playback. |
| 2 | If the opening check passes | Let me move a note between voices without changing its beat. | Compare onset and measure total in both voices. |
| 2 | If voices disagree on the downbeat | Show where each voice finishes the bar. | Count a three-note triplet against two equal notes of the same total length. |
| 3 | Voices line up on the same beat | Make an incomplete measure easy to notice. | Remove one eighth and inspect its staff and playback gap. |
| 4 | A phrase crosses the barline | Can I tie a note across the barline? | Listen for one attack across the tie and check the printed tie ends. |
| 5 | Ties play as intended | Let me undo the rhythm edit cleanly. | Compare beam groups, durations and bar totals after undo. |

### 5.2 Articulation and dynamics

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | I want the score to show how this phrase should be played. | Add two contrasting markings and inspect the printed phrase. Check each symbol’s attachment against its intended staff, voice and beat. |
| 2 | If the opening check passes | Let the crescendo span a line break. | Force a break inside it and inspect both continuation marks. |
| 2 | If a marking jumps staves | Keep it attached to the event I selected through a layout change. | Force a system break and compare staff, voice and beat. |
| 3 | The marking survives a system break | Put an accent on one voice only. | Check the other voice at the same onset. |
| 4 | The phrase mixes equal and changing pitches | Can I distinguish a slur from a tie here? | Use equal-pitch and changing-pitch examples and compare notation and attacks. |
| 5 | Marks attach to the right notes | Move the phrase and keep its markings attached. | Transpose the selection and verify marking endpoints. |

### 5.3 Parts and layout

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | My clarinet player needs a readable part when the score changes. | Extract a B-flat clarinet part. Change one concert-pitch note, then check written pitch, rests, and the corresponding sounding note. |
| 2 | If the opening check passes | Show concert and written pitch side by side. | Inspect a concert C and the corresponding written D for B-flat clarinet. |
| 2 | If the part sounds a tone off | Trace one written note back to its concert pitch. | Compare written D on B-flat clarinet with sounding concert C. |
| 3 | Written and concert pitches agree | Move a page break in just the extracted part. | Verify the conductor score keeps its original break. |
| 4 | The part has a long rest before entry | Collapse empty measures without hiding the entrance. | Count rests before the first played note. |
| 5 | The extracted part is readable | Rehearse from the printed part after a score revision. | Edit one pitch in the score and compare the sounding note and part. |

### 5.4 Rehearsal navigation

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help a group restart from the same place in a complicated score. | Add two rehearsal marks and jump to each during playback. Compare the first sounding beat at each mark with the printed measure. |
| 2 | If the opening check passes | Name the marks so players can call them out. | Rename one and compare score and part labels. |
| 2 | If a rehearsal mark opens the wrong bar | Follow that mark through the repeat structure. | Jump by mark in score and part and compare the first sounding beat. |
| 3 | Marks jump to the intended bars | Can I start at the second pass through a repeat? | Use a numbered ending and check the sounded sequence. |
| 4 | A player rests through the cue | Keep a cue visible through a multimeasure rest. | Inspect the extracted resting part at the marked entrance. |
| 5 | The mark survives repeat playback | Move the rehearsal start after inserting a bar. | Compare the labeled downbeat across playback and parts. |

### 5.5 Publication

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help me fit a rehearsal edit without breaking the whole booklet. | Add a bar before a repeat. Inspect measure numbers, repeat playback, collisions, and page turns in the exported score and part. |
| 2 | If the opening check passes | Warn me about a collision before I print. | Compress a crowded bar and inspect the flagged objects. |
| 2 | If parts and score print different numbers | Find the first bar where their numbering separates. | Count through the inserted bar and the repeat in both outputs. |
| 3 | The collision can be found | Give a page turn some breathing room. | Move a system break and check the resting time before the next entrance. |
| 4 | A page turn or repeat now lands awkwardly | Check a printed part against the score one last time. | Compare the rehearsal marks and measure counts on both PDFs. |
| 5 | The score and part agree at rehearsal marks | Package a revised part without disturbing the others. | Compare page count and contents of an unaffected part across exports. |

### 5.6 Percussion notation

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help me write a drum part whose staff and playback agree. | Enter kick and snare on named staff positions. Each plays the intended instrument. |
| 2 | Each plays the intended instrument | Add open and closed hi-hat. | Alternate noteheads. Their sounds remain distinct. |
| 2 | If noteheads trigger the wrong drum | Show the staff-to-sound mapping. | Compare two lines with identical rhythmic values. |
| 3 | Their sounds remain distinct | Use independent hands and feet. | Inspect stems and beams. Simultaneous voices stay legible. |
| 4 | Simultaneous voices stay legible | Change kits for one section. | Play across the boundary. Mapping switches at the intended bar. |
| 5 | Mapping switches at the intended bar | Export a percussion part. | Compare staff legend and sounded sequence. |

### 5.7 Guitar tablature

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Let a guitarist read the same phrase as notes and fingering. | Enter one scale. Fret and string combinations produce the written pitches. |
| 2 | Fret and string combinations produce the written pitches | Choose another fingering for one note. | Move to an equivalent string. Concert pitch stays fixed. |
| 2 | If one fret sounds wrong | Show the tuning used for that string. | Check an open string and its twelfth fret. |
| 3 | Concert pitch stays fixed | Add a capo. | Compare written position and sounding pitch. The interval matches the capo. |
| 4 | The interval matches the capo | Keep a passage playable in one hand position. | Inspect a suggested fingering. Stretches outside the constraint are marked. |
| 5 | Stretches outside the constraint are marked | Print synchronized staff and tab. | Check bar alignment and repeat signs. |

### 5.8 Complex meters

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help me notate a phrase whose pulse groups keep changing. | Alternate 5/8 and 7/8. Bar totals match both meters. |
| 2 | Bar totals match both meters | Keep a pickup short. | Add an anacrusis. Following bar numbers stay correct. |
| 2 | If the barline cuts through the pulse | Show how each beat group is counted. | Compare 2+3 and 3+2 groupings. |
| 3 | Following bar numbers stay correct | Nest a tuplet in one group. | Compare exact durations. Its enclosing beat remains complete. |
| 4 | Its enclosing beat remains complete | Beam according to the player’s grouping. | Swap group order. Note onsets stay unchanged. |
| 5 | Note onsets stay unchanged | Export and reimport the phrase. | Compare meters, beam groups and playback length. |

### 5.9 Lyrics and verses

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | I need singers to see how words fit the melody. | Enter two verses on a repeated tune. Syllables attach to the intended notes. |
| 2 | Syllables attach to the intended notes | Extend one syllable over several notes. | Add a melisma. The next word stays on its onset. |
| 2 | If lyrics shift after a rest | Keep syllable anchors on sounding notes. | Inspect the first word following the rest. |
| 3 | The next word stays on its onset | Break the system mid-word. | Inspect joining hyphens. Reading continues naturally. |
| 4 | Reading continues naturally | Change only verse two. | Compare verse one. Its text and alignment hold. |
| 5 | Its text and alignment hold | Print a vocal part. | Check verse order, extenders and repeated endings. |

### 5.10 Score interchange

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help me exchange a score without losing what the musicians need. | Round-trip a short score. Pitches and measure durations agree. |
| 2 | Pitches and measure durations agree | Carry transposing parts through exchange. | Inspect written and concert pitches. Both match the source. |
| 2 | If notes move between voices | Show how the importer matched each event. | Check a two-voice bar before and after. |
| 3 | Both match the source | Preserve repeats with alternate endings. | Follow playback order. Each ending occurs on its intended pass. |
| 4 | Each ending occurs on its intended pass | Report unsupported engraving details. | Include one custom mark. Its loss is explicitly identified. |
| 5 | Its loss is explicitly identified | Generate a side-by-side proof. | Compare page samples and a machine-readable list of musical differences. |

## 6. Node-based image compositor

A compositor builds reusable shot graphs for keys, masks, color transforms, and animation.

**Engineering depth.** Alpha conventions, color spaces, tiled execution, temporal dependencies, and cache invalidation affect the final pixels.

**Milestones** — [Composite a shot](#61-composite-a-shot) · [Color workflow](#62-color-workflow) · [Reusable graph](#63-reusable-graph) · [Tracked motion](#64-tracked-motion) · [Render a sequence](#65-render-a-sequence) · [Keying and spill removal](#66-keying-and-spill-removal) · [Rotoscoping](#67-rotoscoping) · [Deep compositing](#68-deep-compositing) · [Lens distortion workflow](#69-lens-distortion-workflow) · [Render diagnostics](#610-render-diagnostics)

### 6.1 Composite a shot

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Put this translucent subject over two backgrounds so I can inspect its edges. | Composite a known half-alpha red patch over black and white. Compare numeric samples under the declared color-space convention. |
| 2 | If the opening check passes | Let me inspect the alpha at one edge pixel. | Compare source and composite samples at known opacity. |
| 2 | If edges turn dark on white | Show me where this half-transparent pixel changes representation. | Compare source alpha and composite RGB over white and black. |
| 3 | Alpha samples match the reference | Put the same foreground over a checkerboard. | Inspect fringe behavior on light and dark squares. |
| 4 | The foreground is composited correctly | Make a soft mask editable without changing the source. | Feather a hard edge and recheck the original alpha plane. |
| 5 | The editable mask gives the intended edge | Export one reference frame with transparency. | Reopen and compare transparent, half-alpha and opaque samples. |

### 6.2 Color workflow

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | I’d like shots from different sources to look consistent in the same composite. | Compare two labeled gray patches encoded in different declared spaces. After conversion into the same working space, equivalent neutral patches should read the same within the chosen tolerance. |
| 2 | If the opening check passes | Show where the input transform happens. | Inspect a known sample before and after conversion. |
| 2 | If two gray patches look different | Identify the input and viewing transforms applied to each patch. | Compare working values after decoding both declared source spaces. |
| 3 | Input transforms agree on gray | Let me bypass only the viewing transform. | Check the numeric working-space sample while toggling the display. |
| 4 | A source arrives with no profile | Help me identify a clip with missing color metadata. | Import a stripped copy and explicitly assign the intended space. |
| 5 | The assignments are explicit | Take this composite through an export and back. | Compare decoded reference patches under the same viewing transform. |

### 6.3 Reusable graph

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | I want the same mask to drive several branches, and scrubbing should stay responsive. | Share a mask between two branches, then change one upstream keyframe. Verify both dependent outputs refresh and an independent branch stays cached. |
| 2 | If the opening check passes | Let me reuse the mask with different opacity on each branch. | Edit one branch amount and compare both outputs. |
| 2 | If the mask goes stale in one branch | Trace what was invalidated when I changed this one key. | Compare cached and freshly rendered pixels in both branches. |
| 3 | The two opacity settings are independent | Show me which nodes changed on this frame. | Move one mask key and inspect evaluated nodes. |
| 4 | Dependency refresh works after an edit | Can I disconnect a branch and reconnect it cleanly? | Compare its output with the pre-disconnect reference. |
| 5 | The branch can be reconnected cleanly | Freeze the mask while I try a foreground change. | Verify the foreground refreshes and the frozen mask stays at the chosen frame. |

### 6.4 Tracked motion

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help a graphic follow a moving landmark in this shot. | Use a synthetic translating marker with known coordinates. Compare the offset from graphic to marker on the first, middle and last frames. |
| 2 | If the opening check passes | Let me correct a single bad tracking point. | Inspect the points on adjacent frames. |
| 2 | If the graphic drifts | Show the tracked point separately from the graphic’s own offset. | Compare both positions against the known marker on three frames. |
| 3 | The correction stays local to its frame | What happens when the landmark disappears briefly? | Hide it for three frames and check confidence and reacquisition. |
| 4 | Tracking resumes after an occlusion | I want the graphic offset from the marker. | Apply a constant offset and compare three frame positions. |
| 5 | The offset stays attached across the shot | Export just the movement for another shot. | Reload the track and compare frame times and positions. |

### 6.5 Render a sequence

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Let me render the same shot on another machine overnight. | Reopen a portable graph and render frames out of order. Compare decoded pixels with a sequential render, including motion across tile boundaries. |
| 2 | If the opening check passes | Show me which frames are actually finished. | Stop midway and compare completed frames with decodable files. |
| 2 | If a tiled render has a seam | Narrow this down to a crop crossing one tile edge. | Compare that crop pixel by pixel with a full-frame render. |
| 3 | Completed outputs are distinguishable | Resume without overwriting my approved frame. | Preserve one existing output and verify its hash. |
| 4 | Approved frames survive resume | Let me crop a render that crosses a tile edge. | Compare the crop with the matching pixels in a full-frame render. |
| 5 | The crop agrees with the full-frame reference | Hand the job to another machine with relative assets. | Render boundary frames from a relocated bundle and compare pixels. |

### 6.6 Keying and spill removal

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help me separate a subject filmed against a colored screen. | Key a synthetic patch behind a soft edge. Background alpha falls while the edge remains graded. |
| 2 | Background alpha falls while the edge remains graded | Remove spill from the retained foreground. | Compare neutral patches. Their color stays stable. |
| 2 | If hair edges disappear | Show the matte before despill. | Inspect three transparency levels at the boundary. |
| 3 | Their color stays stable | Protect a similarly colored prop. | Add a holdout mask. The prop remains opaque. |
| 4 | The prop remains opaque | Follow the matte through motion. | Scrub a moving soft edge. Transparency stays attached. |
| 5 | Transparency stays attached | Hand off foreground and matte separately. | Recombine externally and inspect the same edge pixels. |

### 6.7 Rotoscoping

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Let me isolate a moving object where no clean key exists. | Outline a moving polygon at two times. The interpolated mask covers its midpoint. |
| 2 | The interpolated mask covers its midpoint | Refine a corner on just one frame. | Inspect neighboring keys. Their shapes remain intact. |
| 2 | If the shape twists | Show correspondence between contour points. | Compare point order at both keyframes. |
| 3 | Their shapes remain intact | Add a hole for a moving handle. | Composite over a checkerboard. The handle opening stays transparent. |
| 4 | The handle opening stays transparent | Give a fast edge directional softness. | Compare feather widths. Softness follows the selected edge. |
| 5 | Softness follows the selected edge | Export the animated matte. | Compare mask area and centroid at three marked frames. |

### 6.8 Deep compositing

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help me combine image layers that pass in front of and behind one another. | Stack known depth samples. The nearest opaque sample wins. |
| 2 | The nearest opaque sample wins | Handle partial transmission. | Combine two translucent samples. Accumulated alpha matches the reference. |
| 2 | If depth order flips | Show the samples sorted at one pixel. | Reverse input order and compare the result. |
| 3 | Accumulated alpha matches the reference | Insert an object between two depths. | Compare adjacent pixels. Only the occluded layers change. |
| 4 | Only the occluded layers change | Explain the memory cost of dense pixels. | Increase sample count. The reported storage follows the actual records. |
| 5 | The reported storage follows the actual records | Flatten the result for delivery. | Compare flattened colors against a direct reference sum. |

### 6.9 Lens distortion workflow

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help me composite into a plate shot through a visibly curved lens. | Use a marked distorted grid. A registered insert follows its landmarks. |
| 2 | A registered insert follows its landmarks | Keep overscan available. | Undistort the grid. Edge content remains reachable. |
| 2 | If the insert bows the wrong way | Show which transform removes and reapplies distortion. | Check corner displacements in each direction. |
| 3 | Edge content remains reachable | Insert a straight graphic in working space. | Redistort the shot. It follows the plate’s curvature. |
| 4 | It follows the plate’s curvature | Compare two lens profiles. | Switch profiles. Tracked reference points reveal the difference. |
| 5 | Tracked reference points reveal the difference | Render with saved calibration. | Reopen and measure errors at center and corners. |

### 6.10 Render diagnostics

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help me find why one shot renders differently on another machine. | Compare two deterministic render runs. The first differing node or frame is identifiable. |
| 2 | The first differing node or frame is identifiable | Record dependency versions. | Change a single asset. Its dependent nodes are identifiable. |
| 2 | If everything is marked different | Normalize metadata separately from pixels. | Compare identical pixels with different output timestamps. |
| 3 | Its dependent nodes are identifiable | Isolate a failing frame. | Render one frame with dependencies. It matches that frame in sequence. |
| 4 | It matches that frame in sequence | Show cache savings per node. | Repeat with one key changed. Reuse counts follow dependency paths. |
| 5 | Reuse counts follow dependency paths | Package a minimal diagnostic shot. | Reproduce the reported difference in a fresh directory. |

## 7. RAW photo developer

A photographer develops camera negatives into consistent prints or digital exports.

**Engineering depth.** Sensor mosaics, color calibration, highlight treatment, lens transforms, and reproducible edit recipes compound.

**Milestones** — [First negative](#71-first-negative) · [Lens and perspective corrections](#72-lens-and-perspective-corrections) · [Local adjustments](#73-local-adjustments) · [Print proofing](#74-print-proofing) · [Repeatable batch](#75-repeatable-batch) · [Noise reduction](#76-noise-reduction) · [HDR exposure merge](#77-hdr-exposure-merge) · [Panorama stitching](#78-panorama-stitching) · [Camera profiling](#79-camera-profiling) · [Library and edit history](#710-library-and-edit-history)

### 7.1 First negative

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Give me a usable starting image from this sensor mosaic. | Load a synthetic mosaic and a neutral target with known black level. Inspect orientation, clipped values, and neutral gray after white balance. |
| 2 | If the opening check passes | Help me see which highlights actually clipped. | Compare values on a synthetic ramp near sensor white. |
| 2 | If neutral gray is tinted | Trace the neutral patch from mosaic values to displayed RGB. | Inspect known black-level subtraction and the gray patch after white balance. |
| 3 | Clipped patches are identifiable | Can I neutralize a gray patch without washing out nearby color? | Sample gray and two colored patches before and after. |
| 4 | The neutral patch now balances | Let me turn the development off for comparison. | Toggle twice and inspect orientation and restored controls. |
| 5 | The look can be toggled repeatably | Keep the sensor file untouched when I save my look. | Compare its hash and reopen the recipe. |

### 7.2 Lens and perspective corrections

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | I want this photograph’s straight lines to look straight. | Load a photographed or synthetic distorted grid. Measure the deviation of one near-edge grid line before and after correcting it. |
| 2 | If the opening check passes | Let me align a tilted horizon. | Rotate against a marked horizontal and inspect the resulting crop. |
| 2 | If straight lines bend the wrong way | Help me tell whether the correction direction is reversed. | Compare grid deviation in the center and corners before and after. |
| 3 | The horizon can be leveled | Correct the bowed grid without stretching its center too far. | Compare line deviation near corners and center. |
| 4 | The lines straighten near the corners | Can I see what the automatic crop throws away? | Toggle cropped and full corrected bounds on the same landmarks. |
| 5 | The crop gives the intended framing | Reapply the correction to a portrait-oriented frame. | Check corner order and line orientation after export. |

### 7.3 Local adjustments

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Lift the subject without moving the mask when I crop or rotate. | Put a mask over a marked feature, rotate and crop, then undo. Compare the edited region against the same sensor coordinates. |
| 2 | If the opening check passes | Show exactly where this brush adjustment applies. | Toggle its mask overlay and inspect an untouched neighbor. |
| 2 | If the brush slides after cropping | Keep my painted mask pinned to the source landmark. | Crop, rotate and undo while measuring its center in sensor coordinates. |
| 3 | The overlay shows the right area | Let me soften its edge without moving its center. | Compare a gradient across the mask and location of peak adjustment. |
| 4 | The mask edge is smooth | Keep two overlapping masks independently adjustable. | Change one and inspect points inside one versus both. |
| 5 | Overlapping edits remain independent | Undo a crop after painting and keep the mask registered. | Compare its center to a fixed feature in original sensor coordinates. |

### 7.4 Print proofing

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | I want to know what this photo will look like on paper. | Preview a gray ramp and saturated patches with a named output profile. Check the selected profile appears in the proof and changing it affects the appropriate patches. |
| 2 | If the opening check passes | Show which colors the chosen paper can’t reproduce. | Compare the warning on neutral and out-of-gamut patches. |
| 2 | If proofing changes the original edit | Let me isolate what belongs only to the print preview. | Toggle proofing and compare the underlying working-space samples. |
| 3 | The proof identifies out-of-gamut patches | Let me compare two profiles at the same magnification. | Switch profiles while watching one patch and crop location. |
| 4 | Both profile previews are comparable | Keep proofing separate from my original development. | Turn proofing off and compare the working pixels. |
| 5 | Proofing leaves the working image intact | Export a proof another viewer can interpret. | Reopen it and check the embedded profile and reference patch values. |

### 7.5 Repeatable batch

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | I want a contact sheet and final exports for a whole shoot. | Apply one recipe to mixed orientations. Reopen the recipe and compare output dimensions, color profile, and decoded pixels for selected frames. |
| 2 | If the opening check passes | Batch just the selected exposures. | Mark three of five inputs and count outputs. |
| 2 | If portrait exports come out sideways | Show where orientation was applied in the batch. | Render asymmetric corner marks and check dimensions and rotation metadata. |
| 3 | Only selected frames are processed | Keep portrait shots from inheriting a landscape crop by accident. | Compare a mixed-orientation pair and inspect the selected crop policy. |
| 4 | Mixed orientations look correct | Tell me which source failed without discarding the completed photos. | Include a missing RAW and count complete outputs and errors. |
| 5 | A failed source leaves a readable batch report | Rerun the batch after moving its input directory. | Relink and compare a sample of decoded images and naming order. |

### 7.6 Noise reduction

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | I want cleaner shadows without erasing real texture. | Process a noisy flat patch beside fine lines. Noise falls while the lines remain separable. |
| 2 | Noise falls while the lines remain separable | Tune color noise separately. | Examine neutral shadows. Color speckles decrease without shifting neutral gray. |
| 2 | If texture disappears | Let me compare isolated noise and detail patches. | Inspect variance and line contrast independently. |
| 3 | Color speckles decrease without shifting neutral gray | Match noise strength to exposure. | Compare dark and bright patches. Adjustments differ where intended. |
| 4 | Adjustments differ where intended | Keep an untouched reference visible. | Toggle at fixed zoom. The same pixels remain under the cursor. |
| 5 | The same pixels remain under the cursor | Export a test crop. | Compare detail and noise statistics with the preview. |

### 7.7 HDR exposure merge

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help me combine bracketed negatives into one flexible image. | Merge three labeled exposures. Previously clipped detail becomes visible from an unsaturated source. |
| 2 | Previously clipped detail becomes visible from an unsaturated source | Align slight camera movement. | Compare a marked corner. Stationary features coincide. |
| 2 | If the merge shifts brightness | Show exposure normalization per input. | Compare a common unsaturated patch. |
| 3 | Stationary features coincide | Handle a moving subject. | Choose one exposure for that region. Doubled edges disappear. |
| 4 | Doubled edges disappear | Adjust the display mapping after merging. | Change the preview curve. Underlying scene values remain unchanged. |
| 5 | Underlying scene values remain unchanged | Save the merged negative. | Reopen and inspect highlight values and source provenance. |

### 7.8 Panorama stitching

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help me assemble overlapping photos into a believable panorama. | Match two overlapping grid images. Shared landmarks coincide at the seam. |
| 2 | Shared landmarks coincide at the seam | Add a third view. | Compare pairwise overlaps. The middle view stays aligned to both. |
| 2 | If the seam doubles a landmark | Show matched correspondences. | Reject one bad pair and inspect alignment error. |
| 3 | The middle view stays aligned to both | Choose a seam away from a moving person. | Inspect the overlap. Exactly one person remains visible. |
| 4 | Exactly one person remains visible | Level the horizon after stitching. | Measure horizon height. The final crop contains continuous content. |
| 5 | The final crop contains continuous content | Export a large panorama in tiles. | Compare neighboring tile edges to the full preview. |

### 7.9 Camera profiling

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help me match two cameras photographing the same target. | Develop a labeled chart from both cameras. Differences can be measured patch by patch. |
| 2 | Differences can be measured patch by patch | Fit a profile from selected patches. | Hold back validation patches. Their errors are reported separately. |
| 2 | If neutral patches diverge | Check white balance before fitting color. | Compare normalized grays at several brightnesses. |
| 3 | Their errors are reported separately | Keep the profile tied to its illuminant. | Apply under a different light. The mismatch is visible. |
| 4 | The mismatch is visible | Compare profiles at the same exposure. | Toggle without moving the crop. Chart measurements remain aligned. |
| 5 | Chart measurements remain aligned | Share the profile with a second installation. | Compare resulting chart values under the same settings. |

### 7.10 Library and edit history

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help me find and revisit the exact version of a photograph I printed. | Make two edits of one RAW. Both versions remain independently reopenable. |
| 2 | Both versions remain independently reopenable | Rate a shoot without duplicating sources. | Filter by rating. Results map back to original negatives. |
| 2 | If a revision overwrites its sibling | Trace the recipe identity. | Change one crop and inspect both revisions. |
| 3 | Results map back to original negatives | Search by capture date across timezones. | Compare boundary photos. The selected convention is explicit. |
| 4 | The selected convention is explicit | Find missing originals after a drive move. | Relink by verified identity. Edits return to the correct images. |
| 5 | Edits return to the correct images | Recreate a historical print recipe. | Compare crop, profile and decoded export with its saved proof. |

## 8. Hand-drawn animation studio

An animator manages drawings, exposure sheets, camera moves, and sound in a single shot.

**Engineering depth.** Held drawings share identity across frames while audio, keyframes, onion skins, and exports run on distinct timelines.

**Milestones** — [Exposure sheet](#81-exposure-sheet) · [Layers and cels](#82-layers-and-cels) · [Timing pass](#83-timing-pass) · [Pencil test playback](#84-pencil-test-playback) · [Camera and delivery](#85-camera-and-delivery) · [Paint and fill](#86-paint-and-fill) · [Registration and cleanup](#87-registration-and-cleanup) · [Lip synchronization](#88-lip-synchronization) · [Cutout rigging](#89-cutout-rigging) · [Shot assembly](#810-shot-assembly)

### 8.1 Exposure sheet

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Let me draw a short action and hold a pose without copying the artwork. | Make a drawing last three frames and edit it once. Check all three exposures change and the next drawing stays independent. |
| 2 | If the opening check passes | Let me distinguish a held drawing from a new one. | Duplicate one exposure as a new drawing and change one stroke. |
| 2 | If editing a hold changes just one frame | Let me see which exposures share a drawing. | Edit the held cel and compare three exposures with the independent fourth. |
| 3 | Shared and independent cels behave distinctly | Can I scrub a hold without losing my drawing selection? | Step across its three frames and verify the shared ID. |
| 4 | Scrubbing preserves the selected drawing | Make the neighboring drawings easy to compare. | Toggle onion skins and confirm the prior distinct drawing appears. |
| 5 | Onion skins distinguish adjacent drawings | Save a shot with an empty exposure. | Reopen and check the blank, held and independent exposures. |

### 8.2 Layers and cels

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | I want a character to move without repainting the background. | Put two distinct drawings on separate layers and move one. Check the character’s new coordinates and compare background pixels with the original. |
| 2 | If the opening check passes | Lock the background while I draw. | Try editing both layers and compare their pixels. |
| 2 | If a background changes with a character | Help me identify the active cel and layer before drawing. | Paint a test mark, hide the character and inspect the background. |
| 3 | The background stays protected | Let me reorder a front arm over the character. | Inspect an overlap pixel before and after reordering. |
| 4 | Foreground overlap is correct | Keep a reusable prop linked across poses. | Edit the shared prop and verify the intended instances. |
| 5 | The prop updates the intended instances | Hide the sketch layer for a clean review. | Compare the clean preview with sketch visibility restored. |

### 8.3 Timing pass

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | I want to retime the gesture against this clap. | Insert two exposures before the gesture while keeping audio fixed. Check marker alignment, onion-skin order, and undo. |
| 2 | If the opening check passes | Let me hear a tiny bit of sound as I scrub. | Locate the clap by stepping on both sides of it. |
| 2 | If the clap moves with the retime | Keep the sound anchored while I shift drawings. | Count exposure positions against the same audio sample before and after. |
| 3 | The clap is identifiable while scrubbing | Slide just the character timing two frames later. | Compare the soundtrack marker and the fixed background hold. |
| 4 | The fixed soundtrack stays put | Can an inserted hold span the beat? | Count exposures between the gesture and clap after insertion. |
| 5 | The new timing works but a drawing still needs revision | Recover yesterday’s timing without losing a drawing fix. | Compare timing revisions using the same updated cel. |

### 8.4 Pencil test playback

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help me judge whether the motion reads at normal speed. | Loop a numbered eight-frame action with one two-frame hold. Count eight displayed exposures per loop and verify the held drawing occupies both assigned frames. |
| 2 | If the opening check passes | Let me loop just the anticipation and landing. | Compare loop endpoints against exposure numbers. |
| 2 | If a held frame looks like playback stutter | Distinguish a deliberate hold from a missed preview frame. | Compare exposure numbers, expected duration and reported drops. |
| 3 | The loop has the intended endpoints | Play the action on ones and twos for comparison. | Measure duration and displayed drawings under each choice. |
| 4 | The held poses read correctly | Tell me when choppy preview is hiding a drawing. | Induce slow rendering and inspect dropped-frame reporting. |
| 5 | Missed previews are distinguishable from deliberate holds | Give me a small review movie. | Reopen independently and compare holds and shot duration. |

### 8.5 Camera and delivery

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Pan across the scene and give me the exact frames I previewed. | Use a visible grid and two camera keys. Compare midpoint framing, held poses, total frame count, and sound alignment in the export. |
| 2 | If the opening check passes | Ease into the end of this camera pan. | Compare intermediate grid positions to a linear pan. |
| 2 | If the camera export jumps | Show the camera transform on the first mismatching frame. | Compare an identifiable grid corner in preview and export around the jump. |
| 3 | The pan’s midpoint looks right | Let me see what falls just outside the camera. | Inspect edge landmarks while toggling the framing guide. |
| 4 | The framing guide exposes the edges | Render with a transparent background. | Check alpha on empty and painted pixels in one frame. |
| 5 | The local render matches the intended layers | Export on another machine with the same camera move. | Compare first, middle and last frames and the clap timestamp. |

### 8.6 Paint and fill

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help me color hand-drawn frames quickly without losing pencil character. | Fill a closed shape beside a broken one. The closed shape fills to the intended boundary. |
| 2 | The closed shape fills to the intended boundary | Keep color on a separate layer. | Hide the ink. The paint remains independently editable. |
| 2 | If color leaks across a pencil gap | Show the gap that connected the regions. | Compare a closed outline and one with a single opening. |
| 3 | The paint remains independently editable | Fill paired regions across several cels. | Inspect one intentionally changed outline. Ambiguous fills are surfaced. |
| 4 | Ambiguous fills are surfaced | Recolor a recurring palette entry. | Change one swatch. Linked regions update consistently. |
| 5 | Linked regions update consistently | Export a paint-only pass. | Compare alpha and region edges on three frames. |

### 8.7 Registration and cleanup

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help me steady scanned drawings while keeping the motion the artist intended. | Align frames using peg marks. Fixed marks coincide while the drawn subject moves. |
| 2 | Fixed marks coincide while the drawn subject moves | Repair one misdetected peg. | Override its location. Neighboring frames retain their transforms. |
| 2 | If alignment follows the character | Let me select registration marks explicitly. | Compare mark positions and subject motion separately. |
| 3 | Neighboring frames retain their transforms | Remove scan borders. | Inspect the common crop. All useful drawing regions remain visible. |
| 4 | All useful drawing regions remain visible | Compare raw and registered onions. | Toggle on a held pose. Registration jitter is distinguishable from a new stroke. |
| 5 | Registration jitter is distinguishable from a new stroke | Save a cleanup pass. | Reopen and replay with untouched scans available. |

### 8.8 Lip synchronization

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help me fit mouth drawings to a recorded line. | Assign labeled mouth poses to three sounds. The first pose change lands near its marked onset. |
| 2 | The first pose change lands near its marked onset | Hold a vowel without duplicating artwork. | Extend its exposure. Only the intended vowel length changes. |
| 2 | If mouth cues slip | Show exposure time beside audio samples. | Compare a clap and a pose change at two frame rates. |
| 3 | Only the intended vowel length changes | Move one consonant earlier. | Step around the edit. Neighboring words remain anchored. |
| 4 | Neighboring words remain anchored | Reuse a mouth library on another character. | Inspect pose mapping. Missing drawings are identified. |
| 5 | Missing drawings are identified | Render the spoken line. | Check three cue onsets against the independent audio track. |

### 8.9 Cutout rigging

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Let me move a hinged character without redrawing every pose. | Rotate a forearm around an elbow. The hinge stays connected. |
| 2 | The hinge stays connected | Mirror a limb pose. | Compare paired joints. Handedness follows the character’s centerline. |
| 2 | If the hand slides away | Show parent and local pivots. | Rotate each joint independently and compare the shared anchor. |
| 3 | Handedness follows the character’s centerline | Interpolate between two poses. | Inspect the middle frame. Connected lengths stay consistent. |
| 4 | Connected lengths stay consistent | Break one cel free for an extreme pose. | Edit the detached frame. The rigged sequence around it remains intact. |
| 5 | The rigged sequence around it remains intact | Reopen the posed shot. | Compare pivots, timing and selected frame silhouettes. |

### 8.10 Shot assembly

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | I want to screen a sequence of animated shots as a whole. | Arrange three numbered shots. Playback follows the reel order. |
| 2 | Playback follows the reel order | Replace one shot with a revision. | Inspect reel duration. Downstream cuts follow the chosen timing policy. |
| 2 | If a shot gains a frame at the join | Show how its exposure count maps to reel time. | Count the final and initial frames across a cut. |
| 3 | Downstream cuts follow the chosen timing policy | Keep a soundtrack across the edit. | Slip one shot. A fixed audio marker stays put. |
| 4 | A fixed audio marker stays put | Export review notes by shot. | Mark both sides of a cut. Each note retains its local frame. |
| 5 | Each note retains its local frame | Render the complete reel. | Compare shot order, duration and sound sync against the assembly. |

## 9. Subtitle and dubbing workstation

A localization editor times dialogue, subtitles, and alternate voice takes against a locked picture.

**Engineering depth.** Frame/timecode conversion, multilingual shaping, reading speed, overlapping speakers, and retiming interact.

**Milestones** — [Spot dialogue](#91-spot-dialogue) · [Translation and line layout](#92-translation-and-line-layout) · [Picture revision](#93-picture-revision) · [Voice takes and comping](#94-voice-takes-and-comping) · [Deliver language versions](#95-deliver-language-versions) · [Caption positioning](#96-caption-positioning) · [Timed song lyrics](#97-timed-song-lyrics) · [Audio description](#98-audio-description) · [Reviewer handoff](#99-reviewer-handoff) · [Caption conformance](#910-caption-conformance)

### 9.1 Spot dialogue

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help me subtitle a conversation where two people interrupt each other. | Set overlapping speaker cues and step across their boundaries. Check exactly when each caption appears and clears. |
| 2 | If the opening check passes | Let me hear just the cue I’m timing. | Loop one line and check the first and last audible words. |
| 2 | If an overlapping line vanishes | Show both speakers at the moment their cues overlap. | Step through each start and end and inspect visible cue IDs. |
| 3 | Looping isolates the intended line | Keep the two speakers distinguishable in an overlap. | Step through start and end of the shared interval. |
| 4 | The two speakers remain distinguishable | Help me spot captions too short to read. | Add identical text at two durations and compare warnings. |
| 5 | The warning matches the cue length | Move a cue by one picture frame. | Confirm its displayed time and rendered first frame agree. |

### 9.2 Translation and line layout

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | I want subtitles that read naturally in different languages. | Preview a long line and a short reply in two languages. Check the long line’s breaks and the short reply’s speaker and cue boundaries in each language. |
| 2 | If the opening check passes | Let me choose a line break that respects the sentence. | Export then reopen and inspect the chosen break. |
| 2 | If a line wraps differently after export | Keep my chosen break when this translation is reopened. | Reopen in a second reader and compare the two displayed lines. |
| 3 | Chosen breaks survive export | Show mixed-direction text with names and numbers. | Compare letter order, number order and punctuation on a known phrase. |
| 4 | Mixed-direction text reads correctly | Warn me when a translation overruns the safe area. | Resize the picture and test a deliberately long word. |
| 5 | The safe-area warning is useful | Keep line edits isolated to one language. | Reopen both tracks and compare the unedited text. |

### 9.3 Picture revision

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | The editor inserted a shot in the middle. Move only the affected dialogue. | Insert two seconds after a cue. Preserve earlier timing, shift later cues, and surface the cue that straddles the edit for review. |
| 2 | If the opening check passes | Show the cues that straddle the inserted shot. | Place cues before, across and after the insertion and inspect classification. |
| 2 | If an earlier cue shifted | Show which side of the inserted shot that cue was attached to. | Compare three marked cues before, across and after the edit. |
| 3 | The straddling cues are identifiable | Let me pin a cue to the old music beat. | Shift later dialogue and verify the pinned cue time. |
| 4 | Pinned cues stay with the music | What if the edit removes the entire line? | Delete its picture range and inspect the unresolved cue. |
| 5 | Removed lines remain reviewable | Undo the reconform and compare both language tracks. | Check cue count, text and timing against the pre-edit version. |

### 9.4 Voice takes and comping

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | I want to choose the best reading of each line against picture. | Record or import two labeled takes for one cue. Play each take against the same marked picture frame and verify which one was selected. |
| 2 | If the opening check passes | Switch takes at the same picture position. | Compare audible labels and playhead location. |
| 2 | If the wrong take is heard | Show the selected source and its trim for just this cue. | Swap labeled voices, replay and inspect the chosen ID after reopening. |
| 3 | Switching takes leaves picture fixed | Let me trim a breath without shortening the cue. | Inspect source handles and unchanged cue boundaries. |
| 4 | Trimming preserves the cue | I need to hear the original quietly while reviewing the dub. | Change guide level and check the exported selected voice separately. |
| 5 | The guide can be monitored separately | Keep an alternate reading available after approval. | Reopen the project and audition both the approved and alternate take. |

### 9.5 Deliver language versions

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | I need captions and selected voice takes for two languages. | Export both versions with distinct speaker names and one right-to-left line. Reopen independently and check text, frame boundaries, and chosen takes. |
| 2 | If the opening check passes | Export only the language the mixer requested. | Inspect speech and captions in both language versions. |
| 2 | If the two language deliveries get mixed | Show exactly which captions and voice tracks feed this export. | Open both output files and check the spoken and printed test lines. |
| 3 | The requested language is present | Can I validate captions after frame-rate conversion? | Use marked start/end frames and compare timing in another reader. |
| 4 | Timing survives conversion | Help me find a cue with no approved take. | Leave one unresolved and inspect the delivery report. |
| 5 | The outstanding takes are identifiable | Rebuild a revised delivery without renumbering everything. | Edit one cue, export again and compare unaffected IDs and timecodes. |

### 9.6 Caption positioning

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Let me keep dialogue readable around important on-screen text. | Place a subtitle over a labeled sign. Both can be read in the revised placement. |
| 2 | Both can be read in the revised placement | Handle simultaneous speakers. | Position two cues. Both remain inside the chosen safe area. |
| 2 | If moving one cue moves them all | Separate cue placement from track defaults. | Compare a positioned cue and its unpositioned neighbor. |
| 3 | Both remain inside the chosen safe area | Adapt to a vertical crop. | Preview the same cues. Any collision is visible. |
| 4 | Any collision is visible | Let me reuse a placement for a recurring speaker. | Change one exception. Other speakers retain their positions. |
| 5 | Other speakers retain their positions | Export positioned subtitles. | Reopen in a compatible renderer and compare four marked frames. |

### 9.7 Timed song lyrics

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help me highlight the words of a song in time with the performance. | Mark three sung syllables. Highlights advance in vocal order. |
| 2 | Highlights advance in vocal order | Stretch a held final syllable. | Adjust its end. Earlier syllables keep their starts. |
| 2 | If the highlight starts early | Expose the cue and syllable time origins. | Step around the first syllable after a long lead-in. |
| 3 | Earlier syllables keep their starts | Split a word across notes. | Inspect highlighting. The written word stays legible. |
| 4 | The written word stays legible | Slow playback for spotting. | Return to normal speed. Stored source times remain constant. |
| 5 | Stored source times remain constant | Export a karaoke preview. | Compare three highlight boundaries with the waveform. |

### 9.8 Audio description

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help me place spoken descriptions where they won’t cover the dialogue. | Place a description in a marked gap. Its start and end fit between speakers. |
| 2 | Its start and end fit between speakers | Duck background sound under the description. | Compare levels. The main mix recovers afterward. |
| 2 | If a line overlaps speech | Show the actual spoken duration against the gap. | Check both endpoints using the selected take. |
| 3 | The main mix recovers afterward | Offer a shorter alternate reading. | Switch takes. Neighboring dialogue stays anchored. |
| 4 | Neighboring dialogue stays anchored | Keep the descriptive mix separate. | Export main and described tracks. Only the latter contains the description. |
| 5 | Only the latter contains the description | Review a whole reel for conflicts. | Compare flagged overlaps against deliberately crowded cues. |

### 9.9 Reviewer handoff

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help a translator and a voice director discuss the same exact cue. | Attach two comments to a cue. Both reviewers reach the same text and picture time. |
| 2 | Both reviewers reach the same text and picture time | Reply to one concern without resolving others. | Inspect open counts. The unrelated comment remains open. |
| 2 | If feedback attaches to another cue | Show the stable cue identifier. | Insert a cue before the commented one and reopen feedback. |
| 3 | The unrelated comment remains open | Mark a proposed translation change. | Compare text versions. Timing remains unchanged. |
| 4 | Timing remains unchanged | Bring back reviews made offline. | Merge two comment sets. Independent replies survive. |
| 5 | Independent replies survive | Send a clean sign-off report. | Compare open and resolved items with the approved version. |

### 9.10 Caption conformance

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help me find the few captions that will fail a delivery specification. | Apply a chosen profile to seeded cues. A known duration violation is located. |
| 2 | A known duration violation is located | Check reading speed separately from length. | Use equal text at two durations. Only the faster cue crosses the chosen limit. |
| 2 | If valid cues are rejected | Show the threshold and time units used. | Compare a cue exactly on the boundary and one frame below. |
| 3 | Only the faster cue crosses the chosen limit | Handle overlapping captions by language. | Check two independent tracks. Overlaps are evaluated within the profile’s scope. |
| 4 | Overlaps are evaluated within the profile’s scope | Waive one intentional exception. | Rerun validation. Other violations are still reported. |
| 5 | Other violations are still reported | Deliver a machine-readable report. | Match every result to cue ID, language and checked version. |

## 10. Live video production switcher

A small production crew previews sources, cuts a live program, and records it with synchronized audio.

**Engineering depth.** Independent device clocks, live transitions, input loss, and simultaneous recording create hard real-time tradeoffs.

**Milestones** — [Preview and program](#101-preview-and-program) · [Audio desk](#102-audio-desk) · [Timed transitions](#103-timed-transitions) · [Titles and overlays](#104-titles-and-overlays) · [Recover during a show](#105-recover-during-a-show) · [Replay buffer](#106-replay-buffer) · [Remote guest feeds](#107-remote-guest-feeds) · [ISO camera recordings](#108-iso-camera-recordings) · [Scene macros](#109-scene-macros) · [Multi-format outputs](#1010-multi-format-outputs)

### 10.1 Preview and program

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | I want to line up the next camera without putting it on air. | Use two generated feeds with visible counters. Change preview several times and verify the recorded program changes only on a cut. |
| 2 | If the opening check passes | Give me an unmistakable preview indicator. | Swap sources in preview and inspect the program recorder. |
| 2 | If preview leaks onto program | Separate the operator’s selection from the source being recorded. | Change preview three times and look for any recorded cut before Take. |
| 3 | Preview changes are isolated | Can I cut on a specific count? | Cut between two visible counters and identify the first new program frame. |
| 4 | The cut lands on the intended count | Make repeated presses on the active camera harmless. | Press the active source twice and look for dropped or duplicated frames. |
| 5 | Repeated presses keep the feed stable | Record a short rehearsal and check the cuts. | Reopen it and compare its source order with the operator log. |

### 10.2 Audio desk

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | I want the audience to hear the right microphones as cameras change. | Feed distinct tones into two audio channels and monitor the program mix. Cut cameras and listen to which tones remain on program at each cut. |
| 2 | If the opening check passes | Let me listen to one source privately. | Solo it in headphones and measure the unchanged program mix. |
| 2 | If headphones mute the program feed | Keep the monitoring mix independent from the on-air mix. | Solo one tone privately and measure both channels of the recording. |
| 3 | Headphone solo leaves program intact | Follow one camera’s sound on a cut. | Compare pre-cut and post-cut tone identities. |
| 4 | Camera-follow audio changes correctly | Keep the presenter live across every shot. | Cut between silent cameras and inspect continuity of the presenter channel. |
| 5 | The presenter stays live through cuts | Restore the mix after changing the output device. | Reconnect a sink and compare routing and level settings. |

### 10.3 Timed transitions

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Let me dissolve between cameras while keeping the host’s microphone live. | Record a one-second dissolve between solid colors. Inspect start, midpoint, end, and the uninterrupted audio tone. |
| 2 | If the opening check passes | Give me a visible countdown to the end of the dissolve. | Compare the indicator with frames in a recorded transition. |
| 2 | If a dissolve briefly goes black | Step through the handoff between the two source clocks. | Inspect every recorded frame between two identifiable solid colors. |
| 3 | The countdown matches the recorded frames | Can I cancel before taking a transition to air? | Prepare then cancel and inspect program frames and sound. |
| 4 | Cancellation leaves program clean | Let me choose whether a second cut interrupts a dissolve. | Trigger a cut mid-transition and inspect the documented result. |
| 5 | The interruption behavior is clear | Match a repeated transition to the first take. | Compare duration and midpoint levels on two runs. |

### 10.4 Titles and overlays

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help me put a guest’s name on air without disturbing the camera feed. | Put a lower third over one camera and then cut underneath it. Verify the name stays on program across the cut and disappears only when taken off. |
| 2 | If the opening check passes | Preview the next name privately. | Change text off air and inspect recorded program frames. |
| 2 | If edited titles appear on air early | Let me revise the next graphic before I take it live. | Edit a guest name in preview and inspect program frames up to the take. |
| 3 | The next name can be prepared off air | Bring it in cleanly over a bright shot. | Check its entry frames and legibility on bright and dark sources. |
| 4 | The lower third reads over both backgrounds | Keep two guests’ graphics independent. | Change one name and verify the other preset. |
| 5 | The presets remain independent | Let me take everything off air in one action. | Record the removal and confirm the underlying picture and audio continue. |

### 10.5 Recover during a show

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | One camera drops out mid-show. Keep the recording usable. | Disconnect a simulated input, restore it with a shifted clock, and inspect fallback frames, file readability and A/V alignment after recovery. |
| 2 | If the opening check passes | Tell me which input disappeared. | Drop one of two generated feeds and inspect the operator warning. |
| 2 | If the recording stops when an input drops | Keep program time running through a missing source. | Disconnect one feed mid-recording and open the finished file through the gap. |
| 3 | The failed input is identifiable | Let me choose a holding image while we reconnect. | Measure the fallback period and inspect recorded audio. |
| 4 | The holding image keeps program stable | Bring the recovered input back in preview first. | Verify program stays on fallback until a deliberate take. |
| 5 | The recovered feed is ready in preview | Close the recording after a second dropout. | Open it independently and check seekability, duration and end-of-show sound. |

### 10.6 Replay buffer

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Let me replay a moment from just before I noticed it. | Capture a rolling feed with frame counters. A replay includes frames preceding the trigger. |
| 2 | A replay includes frames preceding the trigger | Trim the replay while live stays visible. | Adjust the in-point. Program remains live until Take. |
| 2 | If replay begins at the trigger | Show the oldest retained counter. | Trigger halfway through a known buffer and inspect its available range. |
| 3 | Program remains live until Take | Slow the replay down. | Compare source counters. Their order remains continuous. |
| 4 | Their order remains continuous | Return directly to the live camera. | Take live again. Replay cannot accidentally restart. |
| 5 | Replay cannot accidentally restart | Save a highlight independently. | Reopen it and compare the first and last source counters. |

### 10.7 Remote guest feeds

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help me bring a guest on air when their connection is uneven. | Feed timestamped video with simulated jitter. The guest remains intelligible and timing is measurable. |
| 2 | The guest remains intelligible and timing is measurable | Set the latency budget for a conversation. | Change the target. Measured delay changes in the declared direction. |
| 2 | If audio drifts on recovery | Trace timestamps through the jitter buffer. | Compare a click and flash before and after an injected stall. |
| 3 | Measured delay changes in the declared direction | Prepare a holding shot for long outages. | Stop the guest feed. The output switches according to the selected policy. |
| 4 | The output switches according to the selected policy | Return the guest in preview. | Restore input. Program changes only on a deliberate take. |
| 5 | Program changes only on a deliberate take | Review the guest segment afterward. | Compare dropped frames, concealed gaps and recorded duration. |

### 10.8 ISO camera recordings

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Let me recut a live show using the original camera views. | Record two inputs plus program. All three files have identifiable sources. |
| 2 | All three files have identifiable sources | Keep isolated audio with each camera. | Mute program audio. The isolated recordings keep their own tracks. |
| 2 | If one camera starts late | Expose start offsets against the show clock. | Compare a common slate in all files. |
| 3 | The isolated recordings keep their own tracks | Rotate a recording file mid-show. | Compare adjacent segments. Counters continue across the join. |
| 4 | Counters continue across the join | Mark a take in every recording. | Inspect the event. Each timestamp maps to the same show instant. |
| 5 | Each timestamp maps to the same show instant | Rebuild one cut from the isolated files. | Match the recorded program at its marked switch. |

### 10.9 Scene macros

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help one operator run a repeatable show opening. | Save a camera, title and audio sequence. One rehearsal executes the intended order. |
| 2 | One rehearsal executes the intended order | Pause for a manual cue. | Hold before the title. Later actions wait. |
| 2 | If a macro skips a step | Show readiness and execution time per action. | Delay one source and inspect the first affected action. |
| 3 | Later actions wait | Cancel a sequence already in progress. | Inspect program state. Queued actions stop consistently. |
| 4 | Queued actions stop consistently | Run an alternate ending. | Compare the two paths. Their shared opening remains identical. |
| 5 | Their shared opening remains identical | Reopen the show on a clean setup. | Rebind devices and replay the opening against its event log. |

### 10.10 Multi-format outputs

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help me send a stage screen and a recording different versions of the same show. | Route a clean feed and a titled feed. Only the chosen output carries graphics. |
| 2 | Only the chosen output carries graphics | Give the stage screen its own crop. | Inspect a border chart. The archive retains its full frame. |
| 2 | If titles leak to the clean feed | Trace the overlay branch for each destination. | Toggle one title while recording both outputs. |
| 3 | The archive retains its full frame | Choose independent audio mixes. | Speak over the main feed. The clean recording follows its assigned mix. |
| 4 | The clean recording follows its assigned mix | Disconnect one destination while recording. | Inspect the other output. Its timestamps continue. |
| 5 | Its timestamps continue | Recall a complete routing preset. | Compare crops, title visibility and audio channels for both destinations. |
