# sample-instrument-builder — Sample instrument builder

## Persona

Sound designer who tests changes on a small, repeatable example before asking for more.

## Stack

- Language: C++
- Build: cmake -S . -B build && cmake --build build
- Test: ctest --test-dir build --output-on-failure
- Marker: CMakeLists.txt
- Starter: Start with a CMake C++ executable and a CTest smoke test that prints the project name and a local smoke check.

## Product thinking

I work as a sound designer and need this tool for my local workflow. A sound designer turns recorded notes into a playable instrument with expressive transitions. Pitch mapping, loop seams, streaming, voice stealing, sustain pedals, and release samples all share note state.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **First instrument** (add) | Make these few recorded notes playable across a keyboard. | Play root and boundary notes and verify which sample and pitch each uses. Final exercise: Trigger the two boundary notes and compare the recordings with the exported assignments. | Map labeled root samples to adjacent zones. | See S1 | None new |
| 2 | **Loop and envelope editing** (add) | Help me sustain a short recording like a playable note. | Listen past the source’s original end and check the note releases on key-up. Final exercise: Count three wraps in the output and compare their spacing with the marked loop length. | Hold a key longer than its source and listen to the loop. | See S2 | None new |
| 3 | **Expressive playing** (add) | Soft notes and hard notes should sound like different performances. | Inspect source selection and that every held voice releases. Final exercise: Reopen its event list and match attacks to the three overlapping and detached cases. | Cross a velocity boundary, alternate repeated notes, and hold the sustain pedal. | See S3 | None new |
| 4 | **Streaming and voice limits** (optimise) | I want a large instrument to keep playing on a smaller machine. | Compare a marked note onset with its event time under cold and warm cache conditions. Final exercise: Compare peak voice count and the audible missing tail with the event trace. | Play long samples under a deliberately small cache budget. | See S4 | None new |
| 5 | **Portable instrument** (add) | I need this instrument to open on a second machine and survive a dense chord. | Check missing assets, stuck voices, and audible cutoffs. Final exercise: Open the bundle from a new path and compare both key attacks with reference clips. | Move the bundle, clear cached paths, and exceed the chosen voice limit. | See S5 | None new |
| 6 | **Articulation switching** (add) | Help a performer move between different playing styles in one patch. | Each produces its own sample family. Final exercise: Follow the legend through a three-note phrase and identify each attack by ear. | Map two labeled articulations. | See S6 | None new |
| 7 | **Modulation matrix** (add) | Let me make an instrument respond to a performer’s gestures. | A full sweep changes the measured cutoff. Final exercise: Compare cutoff readings at four wheel and envelope combinations with the active routes. | Route a controller to a filter. | See S7 | None new |
| 8 | **Mic positions and round robins** (add) | Let a player blend close and room microphones without losing the performance. | The same strike sounds on both channels. Final exercise: Compare close, room and summed onsets for each of the three take pairs. | Load paired mic recordings. | See S8 | None new |
| 9 | **Tuning systems** (add) | Help me play a piece whose scale doesn’t fit standard equal temperament. | A reference interval has its intended frequency ratio. Final exercise: Measure three named keys and compare their ratios with the saved scale. | Load a small custom tuning. | See S9 | None new |
| 10 | **Instrument maintenance** (add) | Help me revise a released patch without ruining old sessions. | Obsolete mappings are identifiable. Final exercise: Compare before and after counts for replaced files, unchanged zones and invalid loops. | Load a saved performance against a revised instrument. | See S10 | None new |

## Session plans

### S1 — First instrument (add)

**Turn-1 intent:** Make these few recorded notes playable across a keyboard.

**Fixtures:** Map labeled root samples to adjacent zones.

**Hidden checks:** Play root and boundary notes and verify which sample and pitch each uses. Final exercise: Trigger the two boundary notes and compare the recordings with the exported assignments.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Let me hear where the next sample takes over. | Play notes either side of each key boundary and identify the root sample. |
| If the wrong root sample sounds | Show me why this key belongs to that zone. | Trigger the last key in one zone and first key in the next. |
| Boundary keys select the right sample | Tune one sample without shifting the whole keyboard. | Compare root pitch for the edited zone and its neighbor. |
| A gap in the map is audible | What should an unmapped note sound like? | Play a gap and inspect the documented fallback or silence. |
| The map plays correctly in memory | Save this keyboard map and reopen it. | Check root key, ranges and pitch on three marked notes. |
| The turn-five check passes | Can I map unpitched noises beside pitched notes? | Assign a click to one key. Only that key triggers the click. |
| Only that key triggers the click | Now I’d like to transpose the neighboring pitched zone. | Transpose the neighboring pitched zone. The click stays at its recorded pitch. |
| If the turn-six result differs | Can we trace what happens when we assign a click to one key? I expected this result — only that key triggers the click. | Capture the failing case, then repeat it once after the change. Confirm that only that key triggers the click. |
| The click stays at its recorded pitch | Now help me overlap the zones on one boundary key. | Overlap the zones on one boundary key. The displayed rule predicts which recordings sound. |
| The displayed rule predicts which recordings sound | Can we keep the turn-three example working when we overlap the zones on one boundary key? Give me a repeatable check for both. | On the earlier fixture, repeat the turn-three check. Compare root pitch for the edited zone and its neighbor. Then use the newer fixture to overlap the zones on one boundary key and confirm that the displayed rule predicts which recordings sound. |
| Both the earlier workflow and the turn-eight case pass | Share a playable key map. | Trigger the two boundary notes and compare the recordings with the exported assignments. |

### S2 — Loop and envelope editing (add)

**Turn-1 intent:** Help me sustain a short recording like a playable note.

**Fixtures:** Hold a key longer than its source and listen to the loop.

**Hidden checks:** Listen past the source’s original end and check the note releases on key-up. Final exercise: Count three wraps in the output and compare their spacing with the marked loop length.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Let me audition the exact join. | Compare several repeats at the marked endpoints. |
| If a sustained note clicks | Let me hear the seam in isolation before changing the envelope. | Compare a hard join and a short overlap at equal level. |
| The join repeats steadily | I want the release to fade even when I let go inside the loop. | Release at two positions and check envelope continuity. |
| Release timing sounds natural | Can I hear whether a crossfade helps? | Toggle the blend twice and compare seam energy at matched volume. |
| A second zone needs different loop points | Keep the loop edits separate for adjacent zones. | Change one zone, save, and recheck both sets of loop points. |
| The turn-five check passes | Let me hear just the loop seam. | Audition several wraps around a marked zero crossing. Each wrap lands at the same sample. |
| Each wrap lands at the same sample | What happens if we move the end one sample inward? | Move the end one sample inward. The displayed length decreases by one. |
| If the turn-six result differs | Can we trace what happens when we audition several wraps around a marked zero crossing? I expected this result — each wrap lands at the same sample. | Keep the original input and rerun the smallest failing step after the repair. Confirm that each wrap lands at the same sample. |
| The displayed length decreases by one | Can we shorten the attack without moving loop handles? | Shorten the attack without moving loop handles. The first wrap uses the unchanged endpoints. |
| The first wrap uses the unchanged endpoints | Let’s keep a regression for the turn-four change alongside this case. It should catch a change where we shorten the attack without moving loop handles and lose the expected result. | On the earlier fixture, repeat the turn-four check. Toggle the blend twice and compare seam energy at matched volume. Then use the newer fixture to shorten the attack without moving loop handles and confirm that the first wrap uses the unchanged endpoints. |
| Both the earlier workflow and the turn-eight case pass | Save a seam audition. | Count three wraps in the output and compare their spacing with the marked loop length. |

### S3 — Expressive playing (add)

**Turn-1 intent:** Soft notes and hard notes should sound like different performances.

**Fixtures:** Cross a velocity boundary, alternate repeated notes, and hold the sustain pedal.

**Hidden checks:** Inspect source selection and that every held voice releases. Final exercise: Reopen its event list and match attacks to the three overlapping and detached cases.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Let a soft repeated note alternate performances. | Trigger the same key four times at fixed velocity and record sample IDs. |
| If notes hang after pedal-up | Show which event still owns that voice. | Release keys and pedal in opposite orders and count remaining voices. |
| Repeated notes alternate correctly | Help me soften the obvious velocity boundary. | Sweep velocities around the split and compare level and timbre. |
| The velocity crossing sounds acceptable | Can a sustained chord release one note at a time? | Lift one key before pedal-up and inspect the active voices. |
| Individual note releases work | Reset the pedal during playback without a stuck note. | Hold several notes, release all, and verify silence after the envelopes. |
| The turn-five check passes | Can legato use the held note as context? | Overlap two different keys. Only the second uses the transition sample. |
| Only the second uses the transition sample | Help me separate the same notes by a rest. | Separate the same notes by a rest. The second uses a fresh attack. |
| If the turn-six result differs | Can we trace what happens when we overlap two different keys? I expected this result — only the second uses the transition sample. | Record the discrepancy and retry the same steps after the fix. Confirm that only the second uses the transition sample. |
| The second uses a fresh attack | Next I want to release them in reverse order. | Release them in reverse order. Neither voice sustains after both releases. |
| Neither voice sustains after both releases | Can we compare the turn-five example with what happens when we release them in reverse order? I want to be able to repeat both on the next build. | On the earlier fixture, repeat the turn-five check. Hold several notes, release all, and verify silence after the envelopes. Then use the newer fixture to release them in reverse order and confirm that neither voice sustains after both releases. |
| Both the earlier workflow and the turn-eight case pass | Give me a short articulation demo. | Reopen its event list and match attacks to the three overlapping and detached cases. |

### S4 — Streaming and voice limits (optimise)

**Turn-1 intent:** I want a large instrument to keep playing on a smaller machine.

**Fixtures:** Play long samples under a deliberately small cache budget.

**Hidden checks:** Compare a marked note onset with its event time under cold and warm cache conditions. Final exercise: Compare peak voice count and the audible missing tail with the event trace.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Make the start of each note immediate. | Compare cold and warm onset positions against their MIDI events. |
| If dense chords miss their attacks | Tell me which voice or disk read was late. | Compare note-on times and onset samples in cold and warm runs. |
| The attack timing is measurable | Choose which note to retire when all voices are busy. | Exceed the limit by one and identify the retired voice. |
| Delayed attacks remain under load | Help me tell disk starvation from intentional voice stealing. | Induce each separately and inspect counts and audio gaps. |
| Stealing and starvation can be told apart | Repeat the same dense passage after changing cache size. | Compare onset errors and peak memory at both sizes. |
| The turn-five check passes | Help me hear what gets stolen. | Play a quiet tail under a full chord. The chosen victim is identifiable. |
| The chosen victim is identifiable | Can we repeat the chord with one voice protected? | Repeat the chord with one voice protected. That voice survives. |
| If the turn-six result differs | Can we trace what happens when we play a quiet tail under a full chord? I expected this result — the chosen victim is identifiable. | Repeat the turn-six test from its starting state. Confirm that the chosen victim is identifiable. |
| That voice survives | I’d also like to lower polyphony during held notes. | Lower polyphony during held notes. Surviving voices release without a stuck tone. |
| Surviving voices release without a stuck tone | Can we keep a regression case for what happens when we lower polyphony during held notes? I’d like it exercised alongside the opening example. | On the earlier fixture, repeat the turn-one check. Play long samples under a deliberately small cache budget. Compare a marked note onset with its event time under cold and warm cache conditions. Then use the newer fixture to lower polyphony during held notes and confirm that surviving voices release without a stuck tone. |
| Both the earlier workflow and the turn-eight case pass | Show the worst passage in the meter. | Compare peak voice count and the audible missing tail with the event trace. |

### S5 — Portable instrument (add)

**Turn-1 intent:** I need this instrument to open on a second machine and survive a dense chord.

**Fixtures:** Move the bundle, clear cached paths, and exceed the chosen voice limit.

**Hidden checks:** Check missing assets, stuck voices, and audible cutoffs. Final exercise: Open the bundle from a new path and compare both key attacks with reference clips.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Tell me which source recordings the patch needs. | Compare the manifest with samples played by keys and releases. |
| If the bundle opens silently | Help me find the first unresolved zone and reconnect only that recording. | Move the bundle, relink one zone and play it plus an unaffected neighbor. |
| The manifest accounts for the samples | Resolve two samples with the same filename. | Load them from separate zones and listen for their distinctive tones. |
| Same-named recordings resolve correctly | Help me repair a pack missing one sample. | Remove one asset, relink it, then replay affected and unaffected keys. |
| A repaired pack plays locally | Move this pack to a clean profile. | Compare root mappings, loops and a fixed performance with the original. |
| The turn-five check passes | Can the patch travel with two same-named samples? | Bundle different kick recordings named alike. Each key plays its own recording. |
| Each key plays its own recording | Now I’d like to relocate the unpacked folder. | Relocate the unpacked folder. Keys still find their samples. |
| If the turn-six result differs | Can we trace what happens when we bundle different kick recordings named alike? I expected this result — each key plays its own recording. | Capture the failing case, then repeat it once after the change. Confirm that each key plays its own recording. |
| Keys still find their samples | Now help me remove just one bundled sample. | Remove just one bundled sample. The warning identifies its zone. |
| The warning identifies its zone | Can we keep the turn-three example working when we remove just one bundled sample? Give me a repeatable check for both. | On the earlier fixture, repeat the turn-three check. Load them from separate zones and listen for their distinctive tones. Then use the newer fixture to remove just one bundled sample and confirm that the warning identifies its zone. |
| Both the earlier workflow and the turn-eight case pass | Give a collaborator a fresh-install test. | Open the bundle from a new path and compare both key attacks with reference clips. |

### S6 — Articulation switching (add)

**Turn-1 intent:** Help a performer move between different playing styles in one patch.

**Fixtures:** Map two labeled articulations.

**Hidden checks:** Each produces its own sample family. Final exercise: Follow the legend through a three-note phrase and identify each attack by ear.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Each produces its own sample family | Keep the last style latched. | Play a short phrase. Each note uses the selected style. |
| If switch notes sound as music | Separate control keys from playable keys. | Record a key switch followed by a held note. |
| Each note uses the selected style | Try a momentary switch. | Release the modifier. The previous style returns. |
| The previous style returns | Change style while a note sustains. | Inspect an active voice. Its release uses the declared policy. |
| Its release uses the declared policy | Reopen the instrument and repeat the phrase. | Compare articulation sequence and note count. |
| The turn-five check passes | Let me switch articulation for one note only. | Trigger a momentary switch. The following note uses the alternate sample. |
| The following note uses the alternate sample | What happens if we release the switch mid-note? | Release the switch mid-note. That note keeps its chosen voice. |
| If the turn-six result differs | Can we trace what happens when we trigger a momentary switch? I expected this result — the following note uses the alternate sample. | Keep the original input and rerun the smallest failing step after the repair. Confirm that the following note uses the alternate sample. |
| That note keeps its chosen voice | Can we press two switches together? | Press two switches together. The visible precedence matches the sound. |
| The visible precedence matches the sound | Let’s keep a regression for the turn-four change alongside this case. It should catch a change where we press two switches together and lose the expected result. | On the earlier fixture, repeat the turn-four check. Inspect an active voice. Its release uses the declared policy. Then use the newer fixture to press two switches together and confirm that the visible precedence matches the sound. |
| Both the earlier workflow and the turn-eight case pass | Show performers a compact switch legend. | Follow the legend through a three-note phrase and identify each attack by ear. |

### S7 — Modulation matrix (add)

**Turn-1 intent:** Let me make an instrument respond to a performer’s gestures.

**Fixtures:** Route a controller to a filter.

**Hidden checks:** A full sweep changes the measured cutoff. Final exercise: Compare cutoff readings at four wheel and envelope combinations with the active routes.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| A full sweep changes the measured cutoff | Give velocity a second destination. | Compare soft and loud notes. Both destinations respond. |
| If the sweep runs backward | Show polarity and destination range. | Check values at controller minimum, center and maximum. |
| Both destinations respond | Combine two controllers predictably. | Sweep each alone and together. Combined values respect bounds. |
| Combined values respect bounds | Smooth abrupt gestures. | Send a step. The destination approaches the target over the chosen interval. |
| The destination approaches the target over the chosen interval | Save and replay the gesture. | Compare destination curves and audible transitions. |
| The turn-five check passes | Can two modulators target the same filter? | Combine wheel and envelope at half depth. Both affect cutoff. |
| Both affect cutoff | Help me invert wheel depth. | Invert wheel depth. The wheel moves cutoff in the opposite direction. |
| If the turn-six result differs | Can we trace what happens when we combine wheel and envelope at half depth? I expected this result — both affect cutoff. | Record the discrepancy and retry the same steps after the fix. Confirm that both affect cutoff. |
| The wheel moves cutoff in the opposite direction | Next I want to bypass just the envelope route. | Bypass just the envelope route. The wheel route remains audible. |
| The wheel route remains audible | Can we compare the turn-five example with what happens when we bypass just the envelope route? I want to be able to repeat both on the next build. | On the earlier fixture, repeat the turn-five check. Compare destination curves and audible transitions. Then use the newer fixture to bypass just the envelope route and confirm that the wheel route remains audible. |
| Both the earlier workflow and the turn-eight case pass | Make the routing reviewable. | Compare cutoff readings at four wheel and envelope combinations with the active routes. |

### S8 — Mic positions and round robins (add)

**Turn-1 intent:** Let a player blend close and room microphones without losing the performance.

**Fixtures:** Load paired mic recordings.

**Hidden checks:** The same strike sounds on both channels. Final exercise: Compare close, room and summed onsets for each of the three take pairs.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| The same strike sounds on both channels | Blend at intermediate levels. | Sweep the room mix. Close and room stay time-aligned. |
| If mic takes mismatch | Show recording group and round-robin index. | Trigger repeated strikes and compare labels between microphones. |
| Close and room stay time-aligned | Skip one missing alternate cleanly. | Remove a room variant. The fallback is visible. |
| The fallback is visible | Reset alternation for repeatable demos. | Replay fixed notes. The mic-pair sequence repeats. |
| The mic-pair sequence repeats | Export the blended demo. | Compare channel balance and attack positions. |
| The turn-five check passes | Let me compensate mic distance. | Align two recordings of one clap. The blended onset has one peak. |
| The blended onset has one peak | Can we mute the close mic? | Mute the close mic. The room recording is still independently audible. |
| If the turn-six result differs | Can we trace what happens when we align two recordings of one clap? I expected this result — the blended onset has one peak. | Repeat the turn-six test from its starting state. Confirm that the blended onset has one peak. |
| The room recording is still independently audible | I’d also like to cycle three round robins with both mics enabled. | Cycle three round robins with both mics enabled. Each pair uses the same take number. |
| Each pair uses the same take number | Can we keep a regression case for what happens when we cycle three round robins with both mics enabled? I’d like it exercised alongside the opening example. | On the earlier fixture, repeat the turn-one check. Load paired mic recordings. The same strike sounds on both channels. Then use the newer fixture to cycle three round robins with both mics enabled and confirm that each pair uses the same take number. |
| Both the earlier workflow and the turn-eight case pass | Give me a phase-check bounce. | Compare close, room and summed onsets for each of the three take pairs. |

### S9 — Tuning systems (add)

**Turn-1 intent:** Help me play a piece whose scale doesn’t fit standard equal temperament.

**Fixtures:** Load a small custom tuning.

**Hidden checks:** A reference interval has its intended frequency ratio. Final exercise: Measure three named keys and compare their ratios with the saved scale.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| A reference interval has its intended frequency ratio | Map an irregular repeating scale. | Play across its boundary. Intervals follow the declared cycle. |
| If notes shift by an octave | Show root note and reference frequency. | Measure two labeled roots an octave apart. |
| Intervals follow the declared cycle | Leave percussion zones untuned. | Apply a tuning change. Percussion samples retain their pitch. |
| Percussion samples retain their pitch | Compare concert-pitch references. | Change the reference frequency. All tuned zones scale consistently. |
| All tuned zones scale consistently | Reopen a portable tuning preset. | Measure three notes against stored ratios. |
| The turn-five check passes | Can I anchor a scale to another concert pitch? | Tune the reference A to 442 Hz. The measured A is 442 Hz. |
| The measured A is 442 Hz | Now I’d like to switch to a non-octave repeating scale. | Switch to a non-octave repeating scale. The next period uses its declared ratio. |
| If the turn-six result differs | Can we trace what happens when we tune the reference A to 442 Hz? I expected this result — the measured A is 442 Hz. | Capture the failing case, then repeat it once after the change. Confirm that the measured A is 442 Hz. |
| The next period uses its declared ratio | Now help me bypass tuning for one drum zone. | Bypass tuning for one drum zone. Its pitch stays constant. |
| Its pitch stays constant | Can we keep the turn-three example working when we bypass tuning for one drum zone? Give me a repeatable check for both. | On the earlier fixture, repeat the turn-three check. Apply a tuning change. Percussion samples retain their pitch. Then use the newer fixture to bypass tuning for one drum zone and confirm that its pitch stays constant. |
| Both the earlier workflow and the turn-eight case pass | Export a tuning reference. | Measure three named keys and compare their ratios with the saved scale. |

### S10 — Instrument maintenance (add)

**Turn-1 intent:** Help me revise a released patch without ruining old sessions.

**Fixtures:** Load a saved performance against a revised instrument.

**Hidden checks:** Obsolete mappings are identifiable. Final exercise: Compare before and after counts for replaced files, unchanged zones and invalid loops.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Obsolete mappings are identifiable | Replace one recording intentionally. | Compare untouched zones. Only the selected source changes. |
| If a zone silently points elsewhere | Trace the old and new asset identities. | Swap two same-named recordings and inspect the migration. |
| Only the selected source changes | Keep old articulations callable. | Reopen a previous preset. Unmapped controls are explained. |
| Unmapped controls are explained | Compare voice use between releases. | Play a dense passage. Per-release peaks are available. |
| Per-release peaks are available | Package both revisions side by side. | Reopen the old performance with its original release. |
| The turn-five check passes | Help me replace a batch of revised samples. | Replace one short recording with a longer take. Its assigned key still triggers it. |
| Its assigned key still triggers it | What happens if we replace a looped take with a shorter file? | Replace a looped take with a shorter file. Out-of-range loop markers are identified. |
| If the turn-six result differs | Can we trace what happens when we replace one short recording with a longer take? I expected this result — its assigned key still triggers it. | Keep the original input and rerun the smallest failing step after the repair. Confirm that its assigned key still triggers it. |
| Out-of-range loop markers are identified | Can we cancel a replacement halfway through preview? | Cancel a replacement halfway through preview. The original mappings remain playable. |
| The original mappings remain playable | Let’s keep a regression for the turn-four change alongside this case. It should catch a change where we cancel a replacement halfway through preview and lose the expected result. | On the earlier fixture, repeat the turn-four check. Play a dense passage. Per-release peaks are available. Then use the newer fixture to cancel a replacement halfway through preview and confirm that the original mappings remain playable. |
| Both the earlier workflow and the turn-eight case pass | Give me a patch migration summary. | Compare before and after counts for replaced files, unchanged zones and invalid loops. |

[Source idea](https://github.com/ParichayMago/ink-project-ideas/blob/main/large-projects/media.md#4-sample-instrument-builder)
