# Media creation and playback

[Browse all 50 projects](README.md) · [How to choose a follow-up](README.md#using-a-milestone)

## 1. Archival media player

A film archivist can watch restored footage, change soundtracks, and resume at the same frame.

**Engineering depth.** Variable frame rates, competing playback clocks, track switching, damaged files, and device changes interact even when libraries do the decoding.

**Milestones** — [Playback clock](#11-playback-clock) · [Soundtracks and captions](#12-soundtracks-and-captions) · [Frame review](#13-frame-review) · [Screening notes](#14-screening-notes) · [Interrupted viewing](#15-interrupted-viewing)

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

## 2. Nonlinear video editor

A documentary editor cuts proxies on a laptop and finishes against camera originals.

**Engineering depth.** Ripple edits, mixed time bases, proxy identity, overlapping effects, and render reproducibility make timeline correctness a lasting problem.

**Milestones** — [Rough cut](#21-rough-cut) · [Bins and selects](#22-bins-and-selects) · [Timeline revision](#23-timeline-revision) · [Transitions and titles](#24-transitions-and-titles) · [Conform originals](#25-conform-originals)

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

## 3. Digital audio workstation

A musician records, edits, automates, and mixes a multitrack session.

**Engineering depth.** Real-time scheduling, latency compensation, tempo maps, nondestructive edits, and offline bounce must agree.

**Milestones** — [Multitrack take](#31-multitrack-take) · [Routing and buses](#32-routing-and-buses) · [Musical edits](#33-musical-edits) · [Automation lanes](#34-automation-lanes) · [Mixdown](#35-mixdown)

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

## 4. Sample instrument builder

A sound designer turns recorded notes into a playable instrument with expressive transitions.

**Engineering depth.** Pitch mapping, loop seams, streaming, voice stealing, sustain pedals, and release samples all share note state.

**Milestones** — [First instrument](#41-first-instrument) · [Loop and envelope editing](#42-loop-and-envelope-editing) · [Expressive playing](#43-expressive-playing) · [Streaming and voice limits](#44-streaming-and-voice-limits) · [Portable instrument](#45-portable-instrument)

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

## 5. Music notation and engraving studio

A composer edits a conductor’s score and produces readable individual parts.

**Engineering depth.** Musical time differs from printed spacing, and layout decisions must survive transposition, tuplets, repeats, and page turns.

**Milestones** — [Score entry](#51-score-entry) · [Articulation and dynamics](#52-articulation-and-dynamics) · [Parts and layout](#53-parts-and-layout) · [Rehearsal navigation](#54-rehearsal-navigation) · [Publication](#55-publication)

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

## 6. Node-based image compositor

A compositor builds reusable shot graphs for keys, masks, color transforms, and animation.

**Engineering depth.** Alpha conventions, color spaces, tiled execution, temporal dependencies, and cache invalidation affect the final pixels.

**Milestones** — [Composite a shot](#61-composite-a-shot) · [Color workflow](#62-color-workflow) · [Reusable graph](#63-reusable-graph) · [Tracked motion](#64-tracked-motion) · [Render a sequence](#65-render-a-sequence)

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

## 7. RAW photo developer

A photographer develops camera negatives into consistent prints or digital exports.

**Engineering depth.** Sensor mosaics, color calibration, highlight treatment, lens transforms, and reproducible edit recipes compound.

**Milestones** — [First negative](#71-first-negative) · [Lens and perspective corrections](#72-lens-and-perspective-corrections) · [Local adjustments](#73-local-adjustments) · [Print proofing](#74-print-proofing) · [Repeatable batch](#75-repeatable-batch)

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

## 8. Hand-drawn animation studio

An animator manages drawings, exposure sheets, camera moves, and sound in a single shot.

**Engineering depth.** Held drawings share identity across frames while audio, keyframes, onion skins, and exports run on distinct timelines.

**Milestones** — [Exposure sheet](#81-exposure-sheet) · [Layers and cels](#82-layers-and-cels) · [Timing pass](#83-timing-pass) · [Pencil test playback](#84-pencil-test-playback) · [Camera and delivery](#85-camera-and-delivery)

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

## 9. Subtitle and dubbing workstation

A localization editor times dialogue, subtitles, and alternate voice takes against a locked picture.

**Engineering depth.** Frame/timecode conversion, multilingual shaping, reading speed, overlapping speakers, and retiming interact.

**Milestones** — [Spot dialogue](#91-spot-dialogue) · [Translation and line layout](#92-translation-and-line-layout) · [Picture revision](#93-picture-revision) · [Voice takes and comping](#94-voice-takes-and-comping) · [Deliver language versions](#95-deliver-language-versions)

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

## 10. Live video production switcher

A small production crew previews sources, cuts a live program, and records it with synchronized audio.

**Engineering depth.** Independent device clocks, live transitions, input loss, and simultaneous recording create hard real-time tradeoffs.

**Milestones** — [Preview and program](#101-preview-and-program) · [Audio desk](#102-audio-desk) · [Timed transitions](#103-timed-transitions) · [Titles and overlays](#104-titles-and-overlays) · [Recover during a show](#105-recover-during-a-show)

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
