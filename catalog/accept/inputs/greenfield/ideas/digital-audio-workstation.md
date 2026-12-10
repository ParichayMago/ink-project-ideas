# digital-audio-workstation — Digital audio workstation

## Persona

Recording engineer who tests changes on a small, repeatable example before asking for more.

## Stack

- Language: C++
- Build: cmake -S . -B build && cmake --build build
- Test: ctest --test-dir build --output-on-failure
- Marker: CMakeLists.txt
- Starter: Start with a CMake C++ executable and a CTest smoke test that prints the project name and a local smoke check.

## Product thinking

I work as a recording engineer and need this tool for my local workflow. A musician records, edits, automates, and mixes a multitrack session. Real-time scheduling, latency compensation, tempo maps, nondestructive edits, and offline bounce must agree.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Multitrack take** (add) | I want to record a second part while hearing the first. | Measure its recorded position on both tracks after compensating the declared device latency. Final exercise: Solo the edited track and match the three audible regions to their source takes. | Use a loopback click at a known offset. | See S1 | None new |
| 2 | **Routing and buses** (add) | I want the drum tracks to behave like one section of the mix. | Mute the group and verify both tones disappear while an unrelated tone remains. Final exercise: Trace one test tone to both outputs and match the two paths to the sheet. | Route two distinguishable tones through one group and listen to its output. | See S2 | None new |
| 3 | **Musical edits** (add) | Let me change tempo halfway through without losing the groove. | Verify their intended anchors through a tempo change and undo. Final exercise: Render both grooves against one click and inspect the offbeat transient positions. | Put one region on a beat grid and another on an absolute clock. | See S3 | None new |
| 4 | **Automation lanes** (add) | I want a mix to breathe over the course of a verse. | Measure gain on the same source sample before, at and after the marked fade. Final exercise: Compare fader position and rendered tone level before, during and after the override. | Draw a fade on one sustained tone and listen to two points along it. | See S4 | None new |
| 5 | **Mixdown** (add) | I want the exported mix to match the fader moves I hear. | Compare transition positions and decoded samples between playback capture and bounce. Final exercise: Bounce twice from the same settings and compare duration, peak and tail length. | Automate a mute and gain ramp on known signals. | See S5 | None new |
| 6 | **MIDI recording** (add) | Let me play a keyboard part and edit the performance afterward. | Pitch and order match the performance. Final exercise: Reimport the MIDI and compare pedal events and sounding note ends. | Record three known notes. | See S6 | None new |
| 7 | **Latency compensation** (add) | Help parallel tracks arrive together through different effect chains. | Compensated attacks coincide. Final exercise: Read the reported sample delay and compare it with the two uncompensated peaks. | Mix duplicate impulses with a delayed effect path. | See S7 | None new |
| 8 | **Take comping** (add) | Help me assemble a vocal performance from several takes. | The chosen readings play in sequence. Final exercise: Match each boundary and take label to the audible edit in the bounce. | Choose phrases from two labeled recordings. | See S8 | None new |
| 9 | **Tempo extraction** (add) | Let a freely played recording guide the session grid. | Grid lines meet the chosen transients. Final exercise: Run a click over the final eight bars and measure drift at the last downbeat. | Mark four downbeats in an uneven take. | See S9 | None new |
| 10 | **Stems and delivery versions** (add) | Help me give a mixer separate stems that add back to my mix. | Their sum matches the reference within tolerance. Final exercise: Match version name, sample rate and exact sample count with each rendered file. | Export two linear buses. | See S10 | None new |

## Session plans

### S1 — Multitrack take (add)

**Turn-1 intent:** I want to record a second part while hearing the first.

**Fixtures:** Use a loopback click at a known offset.

**Hidden checks:** Measure its recorded position on both tracks after compensating the declared device latency. Final exercise: Solo the edited track and match the three audible regions to their source takes.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Let me punch in over just the missed bar. | Record between two markers and inspect neighboring samples. |
| If the second take lands late | Help me separate recording delay from what I heard in the monitor. | Compare a recorded loopback impulse with the project click. |
| The punch-in boundaries are clean | Can I choose between two takes without moving either? | Switch takes at a click and compare alignment. |
| Monitoring is the remaining obstacle | Make monitoring usable when I mute the armed track. | Record a short loop and distinguish input monitor from recorded playback. |
| Both takes are audible and aligned | Get me back to the first take after a restart. | Reopen and inspect selected take, offsets and unaffected source recordings. |
| The turn-five check passes | Let me punch into the middle of a take. | Record over two marked bars. Playback outside the marks stays intact. |
| Playback outside the marks stays intact | Can we punch in on the first beat? | Punch in on the first beat. The first transient lands inside the take. |
| If the turn-six result differs | Can we trace what happens when we record over two marked bars? I expected this result — playback outside the marks stays intact. | Repeat the turn-six test from its starting state. Confirm that playback outside the marks stays intact. |
| The first transient lands inside the take | I’d also like to undo only the new pass. | Undo only the new pass. The original two bars play again. |
| The original two bars play again | Can we keep a regression case for what happens when we undo only the new pass? I’d like it exercised alongside the opening example. | On the earlier fixture, repeat the turn-one check. Use a loopback click at a known offset. Measure its recorded position on both tracks after compensating the declared device latency. Then use the newer fixture to undo only the new pass and confirm that the original two bars play again. |
| Both the earlier workflow and the turn-eight case pass | Show which audio the comp uses. | Solo the edited track and match the three audible regions to their source takes. |

### S2 — Routing and buses (add)

**Turn-1 intent:** I want the drum tracks to behave like one section of the mix.

**Fixtures:** Route two distinguishable tones through one group and listen to its output.

**Hidden checks:** Mute the group and verify both tones disappear while an unrelated tone remains. Final exercise: Trace one test tone to both outputs and match the two paths to the sheet.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Turn down the group while keeping the drum balance. | Measure both output levels before and after a group gain change. |
| If only one source reaches the group | Show where the missing tone stops in the signal path. | Solo each input and measure the bus before and after its fader. |
| Both tones follow the group fader | Let me keep some dry signal with a parallel effect. | Bypass the return and compare the dry channel level. |
| A muted group is hard to diagnose | Can you show me why this bus went silent? | Mute its parent, inspect the routing, then restore it. |
| Solo tests confirm the intended routing | Save that routing with the session. | Reopen and test each bus with one input sounding at a time. |
| The turn-five check passes | Can I hear a pre-fader cue mix? | Lower the main fader on a sustained tone. The pre-fader send remains audible. |
| The pre-fader send remains audible | Now I’d like to switch the send to post-fader. | Switch the send to post-fader. Its level follows the fader. |
| If the turn-six result differs | Can we trace what happens when we lower the main fader on a sustained tone? I expected this result — the pre-fader send remains audible. | Capture the failing case, then repeat it once after the change. Confirm that the pre-fader send remains audible. |
| Its level follows the fader | Now help me mute only the cue return. | Mute only the cue return. The main mix keeps playing. |
| The main mix keeps playing | Can we keep the turn-three example working when we mute only the cue return? Give me a repeatable check for both. | On the earlier fixture, repeat the turn-three check. Bypass the return and compare the dry channel level. Then use the newer fixture to mute only the cue return and confirm that the main mix keeps playing. |
| Both the earlier workflow and the turn-eight case pass | Give me a routing sheet for soundcheck. | Trace one test tone to both outputs and match the two paths to the sheet. |

### S3 — Musical edits (add)

**Turn-1 intent:** Let me change tempo halfway through without losing the groove.

**Fixtures:** Put one region on a beat grid and another on an absolute clock.

**Hidden checks:** Verify their intended anchors through a tempo change and undo. Final exercise: Render both grooves against one click and inspect the offbeat transient positions.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Let a clip follow the downbeat when the tempo changes. | Change 120 to 90 BPM and compare its beat and wall-clock anchors. |
| If both regions shift together | Let this spoken cue keep time with picture when the tempo changes. | Record its sample position before and after changing BPM. |
| Beat-locked regions follow the change | I want this voice cue pinned to the picture instead. | Repeat the tempo edit and inspect the cue timestamp. |
| The voice cue stays at its picture time | Let me split a bar right at the tempo boundary. | Play both halves and check for duplicate or missing clicks. |
| The split plays cleanly across the boundary | Make the edit reversible as one musical decision. | Undo and compare the tempo map and both anchor types. |
| The turn-five check passes | Make a phrase follow the groove of another. | Align four notes to a swung guide. The offbeats inherit the guide delay. |
| The offbeats inherit the guide delay | What happens if we reduce groove strength halfway? | Reduce groove strength halfway. Offbeats land between straight and swung positions. |
| If the turn-six result differs | Can we trace what happens when we align four notes to a swung guide? I expected this result — the offbeats inherit the guide delay. | Keep the original input and rerun the smallest failing step after the repair. Confirm that the offbeats inherit the guide delay. |
| Offbeats land between straight and swung positions | Can we protect the opening downbeat? | Protect the opening downbeat. Its original timestamp stays fixed. |
| Its original timestamp stays fixed | Let’s keep a regression for the turn-four change alongside this case. It should catch a change where we protect the opening downbeat and lose the expected result. | On the earlier fixture, repeat the turn-four check. Play both halves and check for duplicate or missing clicks. Then use the newer fixture to protect the opening downbeat and confirm that its original timestamp stays fixed. |
| Both the earlier workflow and the turn-eight case pass | Let me compare takes by ear. | Render both grooves against one click and inspect the offbeat transient positions. |

### S4 — Automation lanes (add)

**Turn-1 intent:** I want a mix to breathe over the course of a verse.

**Fixtures:** Draw a fade on one sustained tone and listen to two points along it.

**Hidden checks:** Measure gain on the same source sample before, at and after the marked fade. Final exercise: Compare fader position and rendered tone level before, during and after the override.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Let me move one breakpoint without shifting its neighbors. | Inspect timestamps immediately either side of the edit. |
| If the fade misses its beat | Show the rendered sample where the gain starts changing. | Place the ramp on a known click and compare its start in the bounce. |
| Moving one breakpoint leaves its neighbors alone | I need a sudden mute as well as a gradual fade. | Bounce the step and ramp and compare their shapes. |
| The ramp and mute sound distinct | Can I listen without the automation and bring it back? | Toggle twice and measure the restored gain at the same sample. |
| Bypass restores the intended curve | Copy that move to the next verse. | Compare the copied curve shape and its offset from each verse marker. |
| The turn-five check passes | Can I touch a fader just for a phrase? | Override a ramp for one bar. The original curve resumes afterward. |
| The original curve resumes afterward | Help me release the fader between beats. | Release the fader between beats. The return follows the chosen release time. |
| If the turn-six result differs | Can we trace what happens when we override a ramp for one bar? I expected this result — the original curve resumes afterward. | Record the discrepancy and retry the same steps after the fix. Confirm that the original curve resumes afterward. |
| The return follows the chosen release time | Next I want to undo that pass. | Undo that pass. The earlier automation points return. |
| The earlier automation points return | Can we compare the turn-five example with what happens when we undo that pass? I want to be able to repeat both on the next build. | On the earlier fixture, repeat the turn-five check. Compare the copied curve shape and its offset from each verse marker. Then use the newer fixture to undo that pass and confirm that the earlier automation points return. |
| Both the earlier workflow and the turn-eight case pass | Help me check the written pass. | Compare fader position and rendered tone level before, during and after the override. |

### S5 — Mixdown (add)

**Turn-1 intent:** I want the exported mix to match the fader moves I hear.

**Fixtures:** Automate a mute and gain ramp on known signals.

**Hidden checks:** Compare transition positions and decoded samples between playback capture and bounce. Final exercise: Bounce twice from the same settings and compare duration, peak and tail length.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Let me render just a marked chorus. | Match the output length to the selected sample interval. |
| If bounce and playback disagree | Narrow it down to one track and one gain change. | Compare the transition sample and peak in both paths. |
| The marked range renders correctly | Give the reverb tail time to finish. | Compare tail energy with and without the chosen extension. |
| The tail is audible in the export | Can I tell if the bounce clips? | Mix two known signals above the target peak and inspect flagged sample positions. |
| The mix is ready to render away from the studio | Recreate the mix without my audio device plugged in. | Compare two offline renders with identical deterministic effects and settings. |
| The turn-five check passes | Can I deliver a mix with its reverb tail? | End playback on a snare hit. The export includes the decaying tail. |
| The export includes the decaying tail | Can we mute the reverb return? | Mute the reverb return. The dry export ends without that tail. |
| If the turn-six result differs | Can we trace what happens when we end playback on a snare hit? I expected this result — the export includes the decaying tail. | Repeat the turn-six test from its starting state. Confirm that the export includes the decaying tail. |
| The dry export ends without that tail | I’d also like to export a selected range with a tail. | Export a selected range with a tail. Audio before the range stays excluded. |
| Audio before the range stays excluded | Can we keep a regression case for what happens when we export a selected range with a tail? I’d like it exercised alongside the opening example. | On the earlier fixture, repeat the turn-one check. Automate a mute and gain ramp on known signals. Compare transition positions and decoded samples between playback capture and bounce. Then use the newer fixture to export a selected range with a tail and confirm that audio before the range stays excluded. |
| Both the earlier workflow and the turn-eight case pass | Give mastering a repeatable mix recipe. | Bounce twice from the same settings and compare duration, peak and tail length. |

### S6 — MIDI recording (add)

**Turn-1 intent:** Let me play a keyboard part and edit the performance afterward.

**Fixtures:** Record three known notes.

**Hidden checks:** Pitch and order match the performance. Final exercise: Reimport the MIDI and compare pedal events and sounding note ends.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Pitch and order match the performance | Nudge one note late. | Move only its start. Adjacent notes stay fixed. |
| If notes remain held | Show the note-off paired with each note-on. | Inspect overlapping repetitions of one pitch. |
| Adjacent notes stay fixed | Quantize gently rather than rigidly. | Compare 0%, partial and full strength. Timing moves toward the grid. |
| Timing moves toward the grid | Preserve pedal expression. | Record pedal-up mid-chord. Held notes release at the intended tick. |
| Held notes release at the intended tick | Export the performance. | Reimport and compare pitches, durations and controllers. |
| The turn-five check passes | I want sustain pedal in recorded takes. | Release a key with pedal down. The note sounds until pedal release. |
| The note sounds until pedal release | Now I’d like to punch out while the pedal is down. | Punch out while the pedal is down. Playback ends without a stuck note. |
| If the turn-six result differs | Can we trace what happens when we release a key with pedal down? I expected this result — the note sounds until pedal release. | Capture the failing case, then repeat it once after the change. Confirm that the note sounds until pedal release. |
| Playback ends without a stuck note | Now help me quantize notes while keeping pedal events fixed. | Quantize notes while keeping pedal events fixed. Pedal release retains its original tick. |
| Pedal release retains its original tick | Can we keep the turn-three example working when we quantize notes while keeping pedal events fixed? Give me a repeatable check for both. | On the earlier fixture, repeat the turn-three check. Compare 0%, partial and full strength. Timing moves toward the grid. Then use the newer fixture to quantize notes while keeping pedal events fixed and confirm that pedal release retains its original tick. |
| Both the earlier workflow and the turn-eight case pass | Let me hand the performance to another synth. | Reimport the MIDI and compare pedal events and sounding note ends. |

### S7 — Latency compensation (add)

**Turn-1 intent:** Help parallel tracks arrive together through different effect chains.

**Fixtures:** Mix duplicate impulses with a delayed effect path.

**Hidden checks:** Compensated attacks coincide. Final exercise: Read the reported sample delay and compare it with the two uncompensated peaks.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Compensated attacks coincide | Add another delayed bus. | Compare wet and dry peaks. Nested routing stays aligned. |
| If the sum has two peaks | Separate reported delay from actual delay. | Measure a bypassed effect and a known fixed-delay fixture. |
| Nested routing stays aligned | Change block size while stopped. | Replay at two sizes. Measured alignment holds. |
| Measured alignment holds | Give a recording path low latency. | Arm one track. Monitoring delay is reported separately. |
| Monitoring delay is reported separately | Compare bounce and live capture. | Measure sample alignment at three routing points. |
| The turn-five check passes | Can we account for latency on a parallel bus? | Sum a click with its delayed copy. The compensated peaks align. |
| The compensated peaks align | What happens if we bypass the delayed processor while stopped? | Bypass the delayed processor while stopped. Alignment is recomputed on restart. |
| If the turn-six result differs | Can we trace what happens when we sum a click with its delayed copy? I expected this result — the compensated peaks align. | Keep the original input and rerun the smallest failing step after the repair. Confirm that the compensated peaks align. |
| Alignment is recomputed on restart | Can we change buffer size between passes? | Change buffer size between passes. The two rendered transients still coincide. |
| The two rendered transients still coincide | Let’s keep a regression for the turn-four change alongside this case. It should catch a change where we change buffer size between passes and lose the expected result. | On the earlier fixture, repeat the turn-four check. Arm one track. Monitoring delay is reported separately. Then use the newer fixture to change buffer size between passes and confirm that the two rendered transients still coincide. |
| Both the earlier workflow and the turn-eight case pass | Show which path sets the compensation. | Read the reported sample delay and compare it with the two uncompensated peaks. |

### S8 — Take comping (add)

**Turn-1 intent:** Help me assemble a vocal performance from several takes.

**Fixtures:** Choose phrases from two labeled recordings.

**Hidden checks:** The chosen readings play in sequence. Final exercise: Match each boundary and take label to the audible edit in the bounce.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| The chosen readings play in sequence | Move the comp boundary by ear. | Slide a join. Both underlying takes remain intact. |
| If a phrase uses the wrong take | Show source identity under the comp lane. | Solo either side of its split. |
| Both underlying takes remain intact | Smooth a breath at the join. | Compare two crossfade lengths. The syllable onset stays put. |
| The syllable onset stays put | Audition an alternate phrase temporarily. | Release audition. The approved choice returns. |
| The approved choice returns | Reopen the comp after relocating audio. | Check selected takes, cuts and crossfades. |
| The turn-five check passes | Let me audition two comp boundaries. | Switch takes during a held vowel. Both takes meet at one edit. |
| Both takes meet at one edit | Help me drag a boundary across a breath. | Drag a boundary across a breath. The breath follows the chosen take. |
| If the turn-six result differs | Can we trace what happens when we switch takes during a held vowel? I expected this result — both takes meet at one edit. | Record the discrepancy and retry the same steps after the fix. Confirm that both takes meet at one edit. |
| The breath follows the chosen take | Next I want to undo the boundary drag. | Undo the boundary drag. The original breath assignment returns. |
| The original breath assignment returns | Can we compare the turn-five example with what happens when we undo the boundary drag? I want to be able to repeat both on the next build. | On the earlier fixture, repeat the turn-five check. Check selected takes, cuts and crossfades. Then use the newer fixture to undo the boundary drag and confirm that the original breath assignment returns. |
| Both the earlier workflow and the turn-eight case pass | Export a comp decision sheet. | Match each boundary and take label to the audible edit in the bounce. |

### S9 — Tempo extraction (add)

**Turn-1 intent:** Let a freely played recording guide the session grid.

**Fixtures:** Mark four downbeats in an uneven take.

**Hidden checks:** Grid lines meet the chosen transients. Final exercise: Run a click over the final eight bars and measure drift at the last downbeat.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Grid lines meet the chosen transients | Add a missed beat without doubling tempo. | Insert one marker. Neighboring bar numbers remain sensible. |
| If the grid shifts existing audio | Keep the reference recording anchored. | Compare source sample positions before and after mapping. |
| Neighboring bar numbers remain sensible | Refine a gradual accelerando. | Compare interior beats. Phase error falls between anchors. |
| Phase error falls between anchors | Try another meter for the bridge. | Change the signature. Elapsed audio time is preserved. |
| Elapsed audio time is preserved | Export the map to a new session. | Compare downbeat sample positions. |
| The turn-five check passes | Can a tempo map skip a pickup? | Mark the first full downbeat after a pickup. Bar one starts there. |
| Bar one starts there | Can we add a late accent between beats? | Add a late accent between beats. The map keeps its established pulse. |
| If the turn-six result differs | Can we trace what happens when we mark the first full downbeat after a pickup? I expected this result — bar one starts there. | Repeat the turn-six test from its starting state. Confirm that bar one starts there. |
| The map keeps its established pulse | I’d also like to move a disputed downbeat. | Move a disputed downbeat. Only its neighboring tempo intervals change. |
| Only its neighboring tempo intervals change | Can we keep a regression case for what happens when we move a disputed downbeat? I’d like it exercised alongside the opening example. | On the earlier fixture, repeat the turn-one check. Mark four downbeats in an uneven take. Grid lines meet the chosen transients. Then use the newer fixture to move a disputed downbeat and confirm that only its neighboring tempo intervals change. |
| Both the earlier workflow and the turn-eight case pass | Check the map against the ending. | Run a click over the final eight bars and measure drift at the last downbeat. |

### S10 — Stems and delivery versions (add)

**Turn-1 intent:** Help me give a mixer separate stems that add back to my mix.

**Fixtures:** Export two linear buses.

**Hidden checks:** Their sum matches the reference within tolerance. Final exercise: Match version name, sample rate and exact sample count with each rendered file.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Their sum matches the reference within tolerance | Include identical start times. | Place silence before one entrance. Stems align without manual nudging. |
| If stems double a shared return | Trace which exports contain the return. | Solo the return and inspect every stem. |
| Stems align without manual nudging | Handle a nonlinear master explicitly. | Enable a limiter. The delivery report identifies the affected comparison. |
| The delivery report identifies the affected comparison | Print an instrumental version. | Mute the vocal group. Shared effects follow the chosen routing. |
| Shared effects follow the chosen routing | Recreate the delivery from saved settings. | Compare stem count, names and alignment. |
| The turn-five check passes | Help me deliver instrumental and vocal mixes. | Mute the lead in one version. The instrumental contains no lead vocal. |
| The instrumental contains no lead vocal | Now I’d like to keep its shared effect return audible. | Keep its shared effect return audible. Unrelated instrument reflections remain. |
| If the turn-six result differs | Can we trace what happens when we mute the lead in one version? I expected this result — the instrumental contains no lead vocal. | Capture the failing case, then repeat it once after the change. Confirm that the instrumental contains no lead vocal. |
| Unrelated instrument reflections remain | Now help me change only the instrumental ending. | Change only the instrumental ending. The full mix retains its original duration. |
| The full mix retains its original duration | Can we keep the turn-three example working when we change only the instrumental ending? Give me a repeatable check for both. | On the earlier fixture, repeat the turn-three check. Enable a limiter. The delivery report identifies the affected comparison. Then use the newer fixture to change only the instrumental ending and confirm that the full mix retains its original duration. |
| Both the earlier workflow and the turn-eight case pass | Give me a delivery manifest. | Match version name, sample rate and exact sample count with each rendered file. |

[Source idea](https://github.com/ParichayMago/ink-project-ideas/blob/main/large-projects/media.md#3-digital-audio-workstation)
