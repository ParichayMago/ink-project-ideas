# Media creation and playback

[Browse all 50 projects](README.md)

## 1. Archival media player

A film archivist can watch restored footage, change soundtracks, and resume at the same frame.

**Engineering depth.** Variable frame rates, competing playback clocks, track switching, damaged files, and device changes interact even when libraries do the decoding.

| Milestone | Example opening prompt | What to check after the response |
| --- | --- | --- |
| 1. Playback clock | I want to watch a local film and know the picture and sound stay together. | Play a clip with a flash and click at the start and end. Measure the offset at both markers to expose drift. |
| 2. Frame review | I need to land on the exact frame where this cut happens. | Seek to a numbered frame between keyframes in a variable-frame-rate clip. Step back and forward and compare its number and timestamp. |
| 3. Interrupted viewing | Let me pick up this screening tomorrow with the commentary and captions I chose. | Quit mid-scene, reopen, and verify frame, track language, subtitle offset, and volume. Unplug the audio device and check the clock after recovery. |

## 2. Nonlinear video editor

A documentary editor cuts proxies on a laptop and finishes against camera originals.

**Engineering depth.** Ripple edits, mixed time bases, proxy identity, overlapping effects, and render reproducibility make timeline correctness a lasting problem.

| Milestone | Example opening prompt | What to check after the response |
| --- | --- | --- |
| 1. Rough cut | Let me cut an interview down and hear how the joins sound. | Cut numbered frames out of two clips. Compare frame order and audio joins in the preview and first export. |
| 2. Timeline revision | I need to shorten the opening without knocking the interview out of sync. | Ripple an edit across linked picture and sound while a music track is locked. Undo and compare all three track positions. |
| 3. Conform originals | I cut this on lightweight copies. Give me the same edit from the originals. | Relink two same-named sources with different IDs. Verify the correct originals appear at the same cut frames in a full-resolution export. |

## 3. Digital audio workstation

A musician records, edits, automates, and mixes a multitrack session.

**Engineering depth.** Real-time scheduling, latency compensation, tempo maps, nondestructive edits, and offline bounce must agree.

| Milestone | Example opening prompt | What to check after the response |
| --- | --- | --- |
| 1. Multitrack take | I want to record a second part while hearing the first. | Use a loopback click at a known offset. Measure its recorded position on both tracks after compensating the declared device latency. |
| 2. Musical edits | Let me change tempo halfway through without losing the groove. | Put one region on a beat grid and another on an absolute clock. Verify their intended anchors through a tempo change and undo. |
| 3. Mixdown | I want the exported mix to match the fader moves I hear. | Automate a mute and gain ramp on known signals. Compare transition positions and decoded samples between playback capture and bounce. |

## 4. Sample instrument builder

A sound designer turns recorded notes into a playable instrument with expressive transitions.

**Engineering depth.** Pitch mapping, loop seams, streaming, voice stealing, sustain pedals, and release samples all share note state.

| Milestone | Example opening prompt | What to check after the response |
| --- | --- | --- |
| 1. First instrument | Make these few recorded notes playable across a keyboard. | Map labeled root samples to adjacent zones. Play root and boundary notes and verify which sample and pitch each uses. |
| 2. Expressive playing | Soft notes and hard notes should sound like different performances. | Cross a velocity boundary, alternate repeated notes, and hold the sustain pedal. Inspect source selection and that every held voice releases. |
| 3. Portable instrument | I need this instrument to open on a second machine and survive a dense chord. | Move the bundle, clear cached paths, and exceed the chosen voice limit. Check missing assets, stuck voices, and audible cutoffs. |

## 5. Music notation and engraving studio

A composer edits a conductor’s score and produces readable individual parts.

**Engineering depth.** Musical time differs from printed spacing, and layout decisions must survive transposition, tuplets, repeats, and page turns.

| Milestone | Example opening prompt | What to check after the response |
| --- | --- | --- |
| 1. Score entry | Help me put this two-voice phrase on paper and hear it back. | Enter a triplet against straight eighths. Count beats in the measure and compare simultaneous notes in playback. |
| 2. Parts and layout | My clarinet player needs a readable part when the score changes. | Extract a B-flat clarinet part. Change one concert-pitch note, then check written pitch, rests, and the corresponding sounding note. |
| 3. Publication | Help me fit a rehearsal edit without breaking the whole booklet. | Add a bar before a repeat. Inspect measure numbers, repeat playback, collisions, and page turns in the exported score and part. |

## 6. Node-based image compositor

A compositor builds reusable shot graphs for keys, masks, color transforms, and animation.

**Engineering depth.** Alpha conventions, color spaces, tiled execution, temporal dependencies, and cache invalidation affect the final pixels.

| Milestone | Example opening prompt | What to check after the response |
| --- | --- | --- |
| 1. Composite a shot | Put this translucent subject over two backgrounds so I can inspect its edges. | Composite a known half-alpha red patch over black and white. Compare numeric samples under the declared color-space convention. |
| 2. Reusable graph | I want the same mask to drive several branches, and scrubbing should stay responsive. | Share a mask between two branches, then change one upstream keyframe. Verify both dependent outputs refresh and an independent branch stays cached. |
| 3. Render a sequence | Let me render the same shot on another machine overnight. | Reopen a portable graph and render frames out of order. Compare decoded pixels with a sequential render, including motion across tile boundaries. |

## 7. RAW photo developer

A photographer develops camera negatives into consistent prints or digital exports.

**Engineering depth.** Sensor mosaics, color calibration, highlight treatment, lens transforms, and reproducible edit recipes compound.

| Milestone | Example opening prompt | What to check after the response |
| --- | --- | --- |
| 1. First negative | Give me a usable starting image from this sensor mosaic. | Load a synthetic mosaic and a neutral target with known black level. Inspect orientation, clipped values, and neutral gray after white balance. |
| 2. Local adjustments | Lift the subject without moving the mask when I crop or rotate. | Put a mask over a marked feature, rotate and crop, then undo. Compare the edited region against the same sensor coordinates. |
| 3. Repeatable batch | I want a contact sheet and final exports for a whole shoot. | Apply one recipe to mixed orientations. Reopen the recipe and compare output dimensions, color profile, and decoded pixels for selected frames. |

## 8. Hand-drawn animation studio

An animator manages drawings, exposure sheets, camera moves, and sound in a single shot.

**Engineering depth.** Held drawings share identity across frames while audio, keyframes, onion skins, and exports run on distinct timelines.

| Milestone | Example opening prompt | What to check after the response |
| --- | --- | --- |
| 1. Exposure sheet | Let me draw a short action and hold a pose without copying the artwork. | Make a drawing last three frames and edit it once. Check all three exposures change and the next drawing stays independent. |
| 2. Timing pass | I want to retime the gesture against this clap. | Insert two exposures before the gesture while keeping audio fixed. Check marker alignment, onion-skin order, and undo. |
| 3. Camera and delivery | Pan across the scene and give me the exact frames I previewed. | Use a visible grid and two camera keys. Compare midpoint framing, held poses, total frame count, and sound alignment in the export. |

## 9. Subtitle and dubbing workstation

A localization editor times dialogue, subtitles, and alternate voice takes against a locked picture.

**Engineering depth.** Frame/timecode conversion, multilingual shaping, reading speed, overlapping speakers, and retiming interact.

| Milestone | Example opening prompt | What to check after the response |
| --- | --- | --- |
| 1. Spot dialogue | Help me subtitle a conversation where two people interrupt each other. | Set overlapping speaker cues and step across their boundaries. Check exactly when each caption appears and clears. |
| 2. Picture revision | The editor inserted a shot in the middle. Move only the affected dialogue. | Insert two seconds after a cue. Preserve earlier timing, shift later cues, and surface the cue that straddles the edit for review. |
| 3. Deliver language versions | I need captions and selected voice takes for two languages. | Export both versions with distinct speaker names and one right-to-left line. Reopen independently and check text, frame boundaries, and chosen takes. |

## 10. Live video production switcher

A small production crew previews sources, cuts a live program, and records it with synchronized audio.

**Engineering depth.** Independent device clocks, live transitions, input loss, and simultaneous recording create hard real-time tradeoffs.

| Milestone | Example opening prompt | What to check after the response |
| --- | --- | --- |
| 1. Preview and program | I want to line up the next camera without putting it on air. | Use two generated feeds with visible counters. Change preview several times and verify the recorded program changes only on a cut. |
| 2. Timed transitions | Let me dissolve between cameras while keeping the host’s microphone live. | Record a one-second dissolve between solid colors. Inspect start, midpoint, end, and the uninterrupted audio tone. |
| 3. Recover during a show | One camera drops out mid-show. Keep the recording usable. | Disconnect a simulated input, restore it with a shifted clock, and inspect fallback frames, file readability and A/V alignment after recovery. |
