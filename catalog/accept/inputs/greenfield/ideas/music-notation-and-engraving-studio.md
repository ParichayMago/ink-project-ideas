# music-notation-and-engraving-studio — Music notation and engraving studio

## Persona

Music engraver who tests changes on a small, repeatable example before asking for more.

## Stack

- Language: C++
- Build: cmake -S . -B build && cmake --build build
- Test: ctest --test-dir build --output-on-failure
- Marker: CMakeLists.txt
- Starter: Start with a CMake C++ executable and a CTest smoke test that prints the project name and a local smoke check.

## Product thinking

I work as a music engraver and need this tool for my local workflow. A composer edits a conductor’s score and produces readable individual parts. Musical time differs from printed spacing, and layout decisions must survive transposition, tuplets, repeats, and page turns.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Score entry** (add) | Help me put this two-voice phrase on paper and hear it back. | Count beats in the measure and compare simultaneous notes in playback. Final exercise: Compare the first three sounded beats with the printed pickup and bar numbers. | Enter a triplet against straight eighths. | See S1 | None new |
| 2 | **Articulation and dynamics** (add) | I want the score to show how this phrase should be played. | Check each symbol’s attachment against its intended staff, voice and beat. Final exercise: Compare both voice assignments in the conductor score with the sounding accents. | Add two contrasting markings and inspect the printed phrase. | See S2 | None new |
| 3 | **Parts and layout** (add) | My clarinet player needs a readable part when the score changes. | Change one concert-pitch note, then check written pitch, rests, and the corresponding sounding note. Final exercise: Time the rest at rehearsal tempo and locate the turn on the printed pages. | Extract a B-flat clarinet part. | See S3 | None new |
| 4 | **Rehearsal navigation** (add) | Help a group restart from the same place in a complicated score. | Compare the first sounding beat at each mark with the printed measure. Final exercise: Compare the exported bar sequence with a manual traversal through both endings. | Add two rehearsal marks and jump to each during playback. | See S4 | None new |
| 5 | **Publication** (add) | Help me fit a rehearsal edit without breaking the whole booklet. | Inspect measure numbers, repeat playback, collisions, and page turns in the exported score and part. Final exercise: Fold the proof and verify that score pages read consecutively from cover to end. | Add a bar before a repeat. | See S5 | None new |
| 6 | **Percussion notation** (add) | Help me write a drum part whose staff and playback agree. | Each plays the intended instrument. Final exercise: Play one note for every printed symbol and match the sound to its name. | Enter kick and snare on named staff positions. | See S6 | None new |
| 7 | **Guitar tablature** (add) | Let a guitarist read the same phrase as notes and fingering. | Fret and string combinations produce the written pitches. Final exercise: Check each printed fret and string against tuning, capo and the sounding notes. | Enter one scale. | See S7 | None new |
| 8 | **Complex meters** (add) | Help me notate a phrase whose pulse groups keep changing. | Bar totals match both meters. Final exercise: Count accents and compare beam breaks with each staff’s grouping. | Alternate 5/8 and 7/8. | See S8 | None new |
| 9 | **Lyrics and verses** (add) | I need singers to see how words fit the melody. | Syllables attach to the intended notes. Final exercise: Read both verses across the system break and line up each syllable with its note. | Enter two verses on a repeated tune. | See S9 | None new |
| 10 | **Score interchange** (support) | Help me exchange a score without losing what the musicians need. | Pitches and measure durations agree. Final exercise: Match measure count, grace order and sounding pitch at three marked bars. | Round-trip a short score. | See S10 | None new |

## Session plans

### S1 — Score entry (add)

**Turn-1 intent:** Help me put this two-voice phrase on paper and hear it back.

**Fixtures:** Enter a triplet against straight eighths.

**Hidden checks:** Count beats in the measure and compare simultaneous notes in playback. Final exercise: Compare the first three sounded beats with the printed pickup and bar numbers.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Let me move a note between voices without changing its beat. | Compare onset and measure total in both voices. |
| If voices disagree on the downbeat | Show where each voice finishes the bar. | Count a three-note triplet against two equal notes of the same total length. |
| Voices line up on the same beat | Make an incomplete measure easy to notice. | Remove one eighth and inspect its staff and playback gap. |
| A phrase crosses the barline | Can I tie a note across the barline? | Listen for one attack across the tie and check the printed tie ends. |
| Ties play as intended | Let me undo the rhythm edit cleanly. | Compare beam groups, durations and bar totals after undo. |
| The turn-five check passes | Let me write a pickup bar. | Enter one beat before a four-beat bar. The following downbeat carries bar one. |
| The following downbeat carries bar one | What happens if we insert a rest before the pickup note? | Insert a rest before the pickup note. The pickup’s declared length stays visible. |
| If the turn-six result differs | Can we trace what happens when we enter one beat before a four-beat bar? I expected this result — the following downbeat carries bar one. | Keep the original input and rerun the smallest failing step after the repair. Confirm that the following downbeat carries bar one. |
| The pickup’s declared length stays visible | Can we copy the pickup into another voice? | Copy the pickup into another voice. Measure alignment between voices holds. |
| Measure alignment between voices holds | Let’s keep a regression for the turn-four change alongside this case. It should catch a change where we copy the pickup into another voice and lose the expected result. | On the earlier fixture, repeat the turn-four check. Listen for one attack across the tie and check the printed tie ends. Then use the newer fixture to copy the pickup into another voice and confirm that measure alignment between voices holds. |
| Both the earlier workflow and the turn-eight case pass | Give the accompanist a count-in proof. | Compare the first three sounded beats with the printed pickup and bar numbers. |

### S2 — Articulation and dynamics (add)

**Turn-1 intent:** I want the score to show how this phrase should be played.

**Fixtures:** Add two contrasting markings and inspect the printed phrase.

**Hidden checks:** Check each symbol’s attachment against its intended staff, voice and beat. Final exercise: Compare both voice assignments in the conductor score with the sounding accents.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Let the crescendo span a line break. | Force a break inside it and inspect both continuation marks. |
| If a marking jumps staves | Keep it attached to the event I selected through a layout change. | Force a system break and compare staff, voice and beat. |
| The marking survives a system break | Put an accent on one voice only. | Check the other voice at the same onset. |
| The phrase mixes equal and changing pitches | Can I distinguish a slur from a tie here? | Use equal-pitch and changing-pitch examples and compare notation and attacks. |
| Marks attach to the right notes | Move the phrase and keep its markings attached. | Transpose the selection and verify marking endpoints. |
| The turn-five check passes | Can one staff carry two independent dynamics? | Mark two voices piano and forte. Playback distinguishes their levels. |
| Playback distinguishes their levels | Help me add a hairpin to the lower voice. | Add a hairpin to the lower voice. The upper voice keeps its level. |
| If the turn-six result differs | Can we trace what happens when we mark two voices piano and forte? I expected this result — playback distinguishes their levels. | Record the discrepancy and retry the same steps after the fix. Confirm that playback distinguishes their levels. |
| The upper voice keeps its level | Next I want to hide the upper voice in its part. | Hide the upper voice in its part. The lower marking remains legible. |
| The lower marking remains legible | Can we compare the turn-five example with what happens when we hide the upper voice in its part? I want to be able to repeat both on the next build. | On the earlier fixture, repeat the turn-five check. Transpose the selection and verify marking endpoints. Then use the newer fixture to hide the upper voice in its part and confirm that the lower marking remains legible. |
| Both the earlier workflow and the turn-eight case pass | Print a rehearsal excerpt. | Compare both voice assignments in the conductor score with the sounding accents. |

### S3 — Parts and layout (add)

**Turn-1 intent:** My clarinet player needs a readable part when the score changes.

**Fixtures:** Extract a B-flat clarinet part.

**Hidden checks:** Change one concert-pitch note, then check written pitch, rests, and the corresponding sounding note. Final exercise: Time the rest at rehearsal tempo and locate the turn on the printed pages.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Show concert and written pitch side by side. | Inspect a concert C and the corresponding written D for B-flat clarinet. |
| If the part sounds a tone off | Trace one written note back to its concert pitch. | Compare written D on B-flat clarinet with sounding concert C. |
| Written and concert pitches agree | Move a page break in just the extracted part. | Verify the conductor score keeps its original break. |
| The part has a long rest before entry | Collapse empty measures without hiding the entrance. | Count rests before the first played note. |
| The extracted part is readable | Rehearse from the printed part after a score revision. | Edit one pitch in the score and compare the sounding note and part. |
| The turn-five check passes | Can page turns avoid held notes? | Request a turn during a long rest. The new page begins within the rest. |
| The new page begins within the rest | Can we shorten that rest by a bar? | Shorten that rest by a bar. The turn warning reflects the new gap. |
| If the turn-six result differs | Can we trace what happens when we request a turn during a long rest? I expected this result — the new page begins within the rest. | Repeat the turn-six test from its starting state. Confirm that the new page begins within the rest. |
| The turn warning reflects the new gap | I’d also like to lock a different system break. | Lock a different system break. The locked break survives part reflow. |
| The locked break survives part reflow | Can we keep a regression case for what happens when we lock a different system break? I’d like it exercised alongside the opening example. | On the earlier fixture, repeat the turn-one check. Extract a B-flat clarinet part. Change one concert-pitch note, then check written pitch, rests, and the corresponding sounding note. Then use the newer fixture to lock a different system break and confirm that the locked break survives part reflow. |
| Both the earlier workflow and the turn-eight case pass | Give the player a page-turn proof. | Time the rest at rehearsal tempo and locate the turn on the printed pages. |

### S4 — Rehearsal navigation (add)

**Turn-1 intent:** Help a group restart from the same place in a complicated score.

**Fixtures:** Add two rehearsal marks and jump to each during playback.

**Hidden checks:** Compare the first sounding beat at each mark with the printed measure. Final exercise: Compare the exported bar sequence with a manual traversal through both endings.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Name the marks so players can call them out. | Rename one and compare score and part labels. |
| If a rehearsal mark opens the wrong bar | Follow that mark through the repeat structure. | Jump by mark in score and part and compare the first sounding beat. |
| Marks jump to the intended bars | Can I start at the second pass through a repeat? | Use a numbered ending and check the sounded sequence. |
| A player rests through the cue | Keep a cue visible through a multimeasure rest. | Inspect the extracted resting part at the marked entrance. |
| The mark survives repeat playback | Move the rehearsal start after inserting a bar. | Compare the labeled downbeat across playback and parts. |
| The turn-five check passes | Let me navigate first and second endings. | Play twice through a repeat. Each pass takes its numbered ending. |
| Each pass takes its numbered ending | Now I’d like to start playback inside the repeat. | Start playback inside the repeat. The current pass is identifiable. |
| If the turn-six result differs | Can we trace what happens when we play twice through a repeat? I expected this result — each pass takes its numbered ending. | Capture the failing case, then repeat it once after the change. Confirm that each pass takes its numbered ending. |
| The current pass is identifiable | Now help me jump back to a rehearsal mark after the endings. | Jump back to a rehearsal mark after the endings. Playback resumes from its written bar. |
| Playback resumes from its written bar | Can we keep the turn-three example working when we jump back to a rehearsal mark after the endings? Give me a repeatable check for both. | On the earlier fixture, repeat the turn-three check. Use a numbered ending and check the sounded sequence. Then use the newer fixture to jump back to a rehearsal mark after the endings and confirm that playback resumes from its written bar. |
| Both the earlier workflow and the turn-eight case pass | Produce the performed-bar order. | Compare the exported bar sequence with a manual traversal through both endings. |

### S5 — Publication (add)

**Turn-1 intent:** Help me fit a rehearsal edit without breaking the whole booklet.

**Fixtures:** Add a bar before a repeat.

**Hidden checks:** Inspect measure numbers, repeat playback, collisions, and page turns in the exported score and part. Final exercise: Fold the proof and verify that score pages read consecutively from cover to end.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Warn me about a collision before I print. | Compress a crowded bar and inspect the flagged objects. |
| If parts and score print different numbers | Find the first bar where their numbering separates. | Count through the inserted bar and the repeat in both outputs. |
| The collision can be found | Give a page turn some breathing room. | Move a system break and check the resting time before the next entrance. |
| A page turn or repeat now lands awkwardly | Check a printed part against the score one last time. | Compare the rehearsal marks and measure counts on both PDFs. |
| The score and part agree at rehearsal marks | Package a revised part without disturbing the others. | Compare page count and contents of an unaffected part across exports. |
| The turn-five check passes | I need a booklet proof. | Impose eight pages on two sheets. Page one faces page eight on the outer sheet. |
| Page one faces page eight on the outer sheet | What happens if we add a ninth page? | Add a ninth page. Blank pages are explicitly accounted for. |
| If the turn-six result differs | Can we trace what happens when we impose eight pages on two sheets? I expected this result — page one faces page eight on the outer sheet. | Keep the original input and rerun the smallest failing step after the repair. Confirm that page one faces page eight on the outer sheet. |
| Blank pages are explicitly accounted for | Can we change the binding edge? | Change the binding edge. The imposed spreads mirror correctly. |
| The imposed spreads mirror correctly | Let’s keep a regression for the turn-four change alongside this case. It should catch a change where we change the binding edge and lose the expected result. | On the earlier fixture, repeat the turn-four check. Compare the rehearsal marks and measure counts on both PDFs. Then use the newer fixture to change the binding edge and confirm that the imposed spreads mirror correctly. |
| Both the earlier workflow and the turn-eight case pass | Give the printer a folded mockup. | Fold the proof and verify that score pages read consecutively from cover to end. |

### S6 — Percussion notation (add)

**Turn-1 intent:** Help me write a drum part whose staff and playback agree.

**Fixtures:** Enter kick and snare on named staff positions.

**Hidden checks:** Each plays the intended instrument. Final exercise: Play one note for every printed symbol and match the sound to its name.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Each plays the intended instrument | Add open and closed hi-hat. | Alternate noteheads. Their sounds remain distinct. |
| If noteheads trigger the wrong drum | Show the staff-to-sound mapping. | Compare two lines with identical rhythmic values. |
| Their sounds remain distinct | Use independent hands and feet. | Inspect stems and beams. Simultaneous voices stay legible. |
| Simultaneous voices stay legible | Change kits for one section. | Play across the boundary. Mapping switches at the intended bar. |
| Mapping switches at the intended bar | Export a percussion part. | Compare staff legend and sounded sequence. |
| The turn-five check passes | Can two percussion instruments share a staff line? | Assign distinct noteheads on one line. Both sounds remain distinguishable. |
| Both sounds remain distinguishable | Help me transpose the staff display. | Transpose the staff display. The two percussion mappings remain intact. |
| If the turn-six result differs | Can we trace what happens when we assign distinct noteheads on one line? I expected this result — both sounds remain distinguishable. | Record the discrepancy and retry the same steps after the fix. Confirm that both sounds remain distinguishable. |
| The two percussion mappings remain intact | Next I want to export just the snare part. | Export just the snare part. The cymbal notes stay excluded. |
| The cymbal notes stay excluded | Can we compare the turn-five example with what happens when we export just the snare part? I want to be able to repeat both on the next build. | On the earlier fixture, repeat the turn-five check. Compare staff legend and sounded sequence. Then use the newer fixture to export just the snare part and confirm that the cymbal notes stay excluded. |
| Both the earlier workflow and the turn-eight case pass | Give the percussionist a legend. | Play one note for every printed symbol and match the sound to its name. |

### S7 — Guitar tablature (add)

**Turn-1 intent:** Let a guitarist read the same phrase as notes and fingering.

**Fixtures:** Enter one scale.

**Hidden checks:** Fret and string combinations produce the written pitches. Final exercise: Check each printed fret and string against tuning, capo and the sounding notes.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Fret and string combinations produce the written pitches | Choose another fingering for one note. | Move to an equivalent string. Concert pitch stays fixed. |
| If one fret sounds wrong | Show the tuning used for that string. | Check an open string and its twelfth fret. |
| Concert pitch stays fixed | Add a capo. | Compare written position and sounding pitch. The interval matches the capo. |
| The interval matches the capo | Keep a passage playable in one hand position. | Inspect a suggested fingering. Stretches outside the constraint are marked. |
| Stretches outside the constraint are marked | Print synchronized staff and tab. | Check bar alignment and repeat signs. |
| The turn-five check passes | Can I mark the string for a harmonic? | Place one pitch on two possible strings. The selected string prints in tab. |
| The selected string prints in tab | Can we change the capo position? | Change the capo position. Displayed frets update against the sounding pitch. |
| If the turn-six result differs | Can we trace what happens when we place one pitch on two possible strings? I expected this result — the selected string prints in tab. | Repeat the turn-six test from its starting state. Confirm that the selected string prints in tab. |
| Displayed frets update against the sounding pitch | I’d also like to lock one fingering before revoicing. | Lock one fingering before revoicing. The locked string stays selected. |
| The locked string stays selected | Can we keep a regression case for what happens when we lock one fingering before revoicing? I’d like it exercised alongside the opening example. | On the earlier fixture, repeat the turn-one check. Enter one scale. Fret and string combinations produce the written pitches. Then use the newer fixture to lock one fingering before revoicing and confirm that the locked string stays selected. |
| Both the earlier workflow and the turn-eight case pass | Make a playable four-bar proof. | Check each printed fret and string against tuning, capo and the sounding notes. |

### S8 — Complex meters (add)

**Turn-1 intent:** Help me notate a phrase whose pulse groups keep changing.

**Fixtures:** Alternate 5/8 and 7/8.

**Hidden checks:** Bar totals match both meters. Final exercise: Count accents and compare beam breaks with each staff’s grouping.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Bar totals match both meters | Keep a pickup short. | Add an anacrusis. Following bar numbers stay correct. |
| If the barline cuts through the pulse | Show how each beat group is counted. | Compare 2+3 and 3+2 groupings. |
| Following bar numbers stay correct | Nest a tuplet in one group. | Compare exact durations. Its enclosing beat remains complete. |
| Its enclosing beat remains complete | Beam according to the player’s grouping. | Swap group order. Note onsets stay unchanged. |
| Note onsets stay unchanged | Export and reimport the phrase. | Compare meters, beam groups and playback length. |
| The turn-five check passes | Can adjacent staves use different beat groups? | Group one 7/8 bar as 2+2+3. Beams follow those three groups. |
| Beams follow those three groups | Now I’d like to group the neighboring staff as 3+2+2. | Group the neighboring staff as 3+2+2. Both barlines still align. |
| If the turn-six result differs | Can we trace what happens when we group one 7/8 bar as 2+2+3? I expected this result — beams follow those three groups. | Capture the failing case, then repeat it once after the change. Confirm that beams follow those three groups. |
| Both barlines still align | Now help me tie a note across a group boundary. | Tie a note across a group boundary. Playback remains continuous. |
| Playback remains continuous | Can we keep the turn-three example working when we tie a note across a group boundary? Give me a repeatable check for both. | On the earlier fixture, repeat the turn-three check. Compare exact durations. Its enclosing beat remains complete. Then use the newer fixture to tie a note across a group boundary and confirm that playback remains continuous. |
| Both the earlier workflow and the turn-eight case pass | Show the conductor both beat patterns. | Count accents and compare beam breaks with each staff’s grouping. |

### S9 — Lyrics and verses (add)

**Turn-1 intent:** I need singers to see how words fit the melody.

**Fixtures:** Enter two verses on a repeated tune.

**Hidden checks:** Syllables attach to the intended notes. Final exercise: Read both verses across the system break and line up each syllable with its note.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Syllables attach to the intended notes | Extend one syllable over several notes. | Add a melisma. The next word stays on its onset. |
| If lyrics shift after a rest | Keep syllable anchors on sounding notes. | Inspect the first word following the rest. |
| The next word stays on its onset | Break the system mid-word. | Inspect joining hyphens. Reading continues naturally. |
| Reading continues naturally | Change only verse two. | Compare verse one. Its text and alignment hold. |
| Its text and alignment hold | Print a vocal part. | Check verse order, extenders and repeated endings. |
| The turn-five check passes | Let me carry a syllable over a tied note. | Add a melisma across the tie. The next syllable waits for its own note. |
| The next syllable waits for its own note | What happens if we insert another verse below? | Insert another verse below. Its hyphens remain independent. |
| If the turn-six result differs | Can we trace what happens when we add a melisma across the tie? I expected this result — the next syllable waits for its own note. | Keep the original input and rerun the smallest failing step after the repair. Confirm that the next syllable waits for its own note. |
| Its hyphens remain independent | Can we move the target note to the next system? | Move the target note to the next system. The continuation stays visible. |
| The continuation stays visible | Let’s keep a regression for the turn-four change alongside this case. It should catch a change where we move the target note to the next system and lose the expected result. | On the earlier fixture, repeat the turn-four check. Compare verse one. Its text and alignment hold. Then use the newer fixture to move the target note to the next system and confirm that the continuation stays visible. |
| Both the earlier workflow and the turn-eight case pass | Give the singer a lyric proof. | Read both verses across the system break and line up each syllable with its note. |

### S10 — Score interchange (support)

**Turn-1 intent:** Help me exchange a score without losing what the musicians need.

**Fixtures:** Round-trip a short score.

**Hidden checks:** Pitches and measure durations agree. Final exercise: Match measure count, grace order and sounding pitch at three marked bars.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Pitches and measure durations agree | Carry transposing parts through exchange. | Inspect written and concert pitches. Both match the source. |
| If notes move between voices | Show how the importer matched each event. | Check a two-voice bar before and after. |
| Both match the source | Preserve repeats with alternate endings. | Follow playback order. Each ending occurs on its intended pass. |
| Each ending occurs on its intended pass | Report unsupported engraving details. | Include one custom mark. Its loss is explicitly identified. |
| Its loss is explicitly identified | Generate a side-by-side proof. | Compare page samples and a machine-readable list of musical differences. |
| The turn-five check passes | Can grace notes survive exchange? | Round-trip a grace pair before a chord. Both lead into the same chord. |
| Both lead into the same chord | Help me include a transposing part. | Include a transposing part. Written and concert pitches remain distinguishable. |
| If the turn-six result differs | Can we trace what happens when we round-trip a grace pair before a chord? I expected this result — both lead into the same chord. | Record the discrepancy and retry the same steps after the fix. Confirm that both lead into the same chord. |
| Written and concert pitches remain distinguishable | Next I want to add an unsupported engraving mark. | Add an unsupported engraving mark. The exchange report names its location. |
| The exchange report names its location | Can we compare the turn-five example with what happens when we add an unsupported engraving mark? I want to be able to repeat both on the next build. | On the earlier fixture, repeat the turn-five check. Compare page samples and a machine-readable list of musical differences. Then use the newer fixture to add an unsupported engraving mark and confirm that the exchange report names its location. |
| Both the earlier workflow and the turn-eight case pass | Let me compare the exchanged score. | Match measure count, grace order and sounding pitch at three marked bars. |

[Source idea](https://github.com/ParichayMago/ink-project-ideas/blob/main/large-projects/media.md#5-music-notation-and-engraving-studio)
