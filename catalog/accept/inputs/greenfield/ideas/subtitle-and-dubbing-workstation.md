# subtitle-and-dubbing-workstation — Subtitle and dubbing workstation

## Persona

Localization editor who tests changes on a small, repeatable example before asking for more.

## Stack

- Language: Python
- Build: python3 -m compileall -q src
- Test: python3 -m unittest discover -s tests
- Marker: pyproject.toml
- Starter: Start with a pyproject.toml, src/main.py, and a unittest folder that prints the project name and a local smoke check.

## Product thinking

I work as a localization editor and need this tool for my local workflow. A localization editor times dialogue, subtitles, and alternate voice takes against a locked picture. Frame/timecode conversion, multilingual shaping, reading speed, overlapping speakers, and retiming interact.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Spot dialogue** (add) | Help me subtitle a conversation where two people interrupt each other. | Check exactly when each caption appears and clears. Final exercise: Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — cue timing follows the word, both text pieces have distinct spans, and playback never displays both halves twice. | Set overlapping speaker cues and step across their boundaries. | See S1 | None new |
| 2 | **Translation and line layout** (add) | I want subtitles that read naturally in different languages. | Check the long line’s breaks and the short reply’s speaker and cue boundaries in each language. Final exercise: Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — its protected name stays together, an overlong name is flagged, and the warning clears without changing the name. | Preview a long line and a short reply in two languages. | See S2 | None new |
| 3 | **Picture revision** (add) | The editor inserted a shot in the middle. Move only the affected dialogue. | Preserve earlier timing, shift later cues, and surface the cue that straddles the edit for review. Final exercise: Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — both are marked for review, its cue finds its old footage, and following cues keep their revised timing. | Insert two seconds after a cue. | See S3 | None new |
| 4 | **Voice takes and comping** (add) | I want to choose the best reading of each line against picture. | Play each take against the same marked picture frame and verify which one was selected. Final exercise: Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — playback contains one breath, its audio moves under the fixed picture, and the source takes remain available. | Record or import two labeled takes for one cue. | See S4 | None new |
| 5 | **Deliver language versions** (add) | I need captions and selected voice takes for two languages. | Reopen independently and check text, frame boundaries, and chosen takes. Final exercise: Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — the fallback is labeled, its fallback disappears, and the other delivery keeps its original contents. | Export both versions with distinct speaker names and one right-to-left line. | See S5 | None new |
| 6 | **Caption positioning** (add) | Let me keep dialogue readable around important on-screen text. | Both can be read in the revised placement. Final exercise: Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — the text clears the face, the caption stays within the revised boundary, and any collision is visible before export. | Place a subtitle over a labeled sign. | See S6 | None new |
| 7 | **Timed song lyrics** (add) | Help me highlight the words of a song in time with the performance. | Highlights advance in vocal order. Final exercise: Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — both singers retain their own timing, the other singer’s highlight is unchanged, and both highlights resume on the active syllables. | Mark three sung syllables. | See S7 | None new |
| 8 | **Audio description** (add) | Help me place spoken descriptions where they won’t cover the dialogue. | Its start and end fit between speakers. Final exercise: Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — its endpoints clear both lines, the overlap is flagged, and the warning clears on playback. | Place a description in a marked gap. | See S8 | None new |
| 9 | **Reviewer handoff** (add) | Help a translator and a voice director discuss the same exact cue. | Both reviewers reach the same text and picture time. Final exercise: Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — both comments retain attribution, the other stays open, and the remaining note follows its cue. | Attach two comments to a cue. | See S9 | None new |
| 10 | **Caption conformance** (add) | Help me find the few captions that will fail a delivery specification. | A known duration violation is located. Final exercise: Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — each result names its rule, only the relevant failures change, and the resulting file passes its selected timing limits. | Apply a chosen profile to seeded cues. | See S10 | None new |

## Session plans

### S1 — Spot dialogue (add)

**Turn-1 intent:** Help me subtitle a conversation where two people interrupt each other.

**Fixtures:** Set overlapping speaker cues and step across their boundaries.

**Hidden checks:** Check exactly when each caption appears and clears. Final exercise: Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — cue timing follows the word, both text pieces have distinct spans, and playback never displays both halves twice.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Let me hear just the cue I’m timing. | Loop one line and check the first and last audible words. |
| If an overlapping line vanishes | Show both speakers at the moment their cues overlap. | Step through each start and end and inspect visible cue IDs. |
| Looping isolates the intended line | Keep the two speakers distinguishable in an overlap. | Step through start and end of the shared interval. |
| The two speakers remain distinguishable | Help me spot captions too short to read. | Add identical text at two durations and compare warnings. |
| The warning matches the cue length | Move a cue by one picture frame. | Confirm its displayed time and rendered first frame agree. |
| The turn-five check passes | Can a cue straddle a shot change? | Spot a word spoken across a cut. Cue timing follows the word. |
| Cue timing follows the word | What happens if we split at the cut? | Split at the cut. Both text pieces have distinct spans. |
| If the turn-six result differs | Can we trace what happens when we spot a word spoken across a cut? I expected this result — cue timing follows the word. | Keep the original input and rerun the smallest failing step after the repair. Confirm that cue timing follows the word. |
| Both text pieces have distinct spans | Can we move the shared boundary? | Move the shared boundary. Playback never displays both halves twice. |
| Playback never displays both halves twice | Let’s keep a regression for the turn-four change alongside this case. It should catch a change where we move the shared boundary and lose the expected result. | On the earlier fixture, repeat the turn-four check. Add identical text at two durations and compare warnings. Then use the newer fixture to move the shared boundary and confirm that playback never displays both halves twice. |
| Both the earlier workflow and the turn-eight case pass | Let me play the split cue on both sides of the cut. | Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — cue timing follows the word, both text pieces have distinct spans, and playback never displays both halves twice. |

### S2 — Translation and line layout (add)

**Turn-1 intent:** I want subtitles that read naturally in different languages.

**Fixtures:** Preview a long line and a short reply in two languages.

**Hidden checks:** Check the long line’s breaks and the short reply’s speaker and cue boundaries in each language. Final exercise: Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — its protected name stays together, an overlong name is flagged, and the warning clears without changing the name.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Let me choose a line break that respects the sentence. | Export then reopen and inspect the chosen break. |
| If a line wraps differently after export | Keep my chosen break when this translation is reopened. | Reopen in a second reader and compare the two displayed lines. |
| Chosen breaks survive export | Show mixed-direction text with names and numbers. | Compare letter order, number order and punctuation on a known phrase. |
| Mixed-direction text reads correctly | Warn me when a translation overruns the safe area. | Resize the picture and test a deliberately long word. |
| The safe-area warning is useful | Keep line edits isolated to one language. | Reopen both tracks and compare the unedited text. |
| The turn-five check passes | Let me preserve a name across line wrapping. | Wrap a long translated line. Its protected name stays together. |
| Its protected name stays together | Help me shrink available width. | Shrink available width. An overlong name is flagged. |
| If the turn-six result differs | Can we trace what happens when we wrap a long translated line? I expected this result — its protected name stays together. | Record the discrepancy and retry the same steps after the fix. Confirm that its protected name stays together. |
| An overlong name is flagged | Next I want to shorten the surrounding phrase. | Shorten the surrounding phrase. The warning clears without changing the name. |
| The warning clears without changing the name | Can we compare the turn-five example with what happens when we shorten the surrounding phrase? I want to be able to repeat both on the next build. | On the earlier fixture, repeat the turn-five check. Reopen both tracks and compare the unedited text. Then use the newer fixture to shorten the surrounding phrase and confirm that the warning clears without changing the name. |
| Both the earlier workflow and the turn-eight case pass | Give the translator a narrow-screen proof of the protected name. | Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — its protected name stays together, an overlong name is flagged, and the warning clears without changing the name. |

### S3 — Picture revision (add)

**Turn-1 intent:** The editor inserted a shot in the middle. Move only the affected dialogue.

**Fixtures:** Insert two seconds after a cue.

**Hidden checks:** Preserve earlier timing, shift later cues, and surface the cue that straddles the edit for review. Final exercise: Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — both are marked for review, its cue finds its old footage, and following cues keep their revised timing.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Show the cues that straddle the inserted shot. | Place cues before, across and after the insertion and inspect classification. |
| If an earlier cue shifted | Show which side of the inserted shot that cue was attached to. | Compare three marked cues before, across and after the edit. |
| The straddling cues are identifiable | Let me pin a cue to the old music beat. | Shift later dialogue and verify the pinned cue time. |
| Pinned cues stay with the music | What if the edit removes the entire line? | Delete its picture range and inspect the unresolved cue. |
| Removed lines remain reviewable | Undo the reconform and compare both language tracks. | Check cue count, text and timing against the pre-edit version. |
| The turn-five check passes | Can I review cues cut out of the picture? | Remove a scene containing two cues. Both are marked for review. |
| Both are marked for review | Can we restore one shot from that scene? | Restore one shot from that scene. Its cue finds its old footage. |
| If the turn-six result differs | Can we trace what happens when we remove a scene containing two cues? I expected this result — both are marked for review. | Repeat the turn-six test from its starting state. Confirm that both are marked for review. |
| Its cue finds its old footage | I’d also like to accept the remaining removal. | Accept the remaining removal. Following cues keep their revised timing. |
| Following cues keep their revised timing | Can we keep a regression case for what happens when we accept the remaining removal? I’d like it exercised alongside the opening example. | On the earlier fixture, repeat the turn-one check. Insert two seconds after a cue. Preserve earlier timing, shift later cues, and surface the cue that straddles the edit for review. Then use the newer fixture to accept the remaining removal and confirm that following cues keep their revised timing. |
| Both the earlier workflow and the turn-eight case pass | Make a list of which cues survived the picture revision. | Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — both are marked for review, its cue finds its old footage, and following cues keep their revised timing. |

### S4 — Voice takes and comping (add)

**Turn-1 intent:** I want to choose the best reading of each line against picture.

**Fixtures:** Record or import two labeled takes for one cue.

**Hidden checks:** Play each take against the same marked picture frame and verify which one was selected. Final exercise: Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — playback contains one breath, its audio moves under the fixed picture, and the source takes remain available.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Switch takes at the same picture position. | Compare audible labels and playhead location. |
| If the wrong take is heard | Show the selected source and its trim for just this cue. | Swap labeled voices, replay and inspect the chosen ID after reopening. |
| Switching takes leaves picture fixed | Let me trim a breath without shortening the cue. | Inspect source handles and unchanged cue boundaries. |
| Trimming preserves the cue | I need to hear the original quietly while reviewing the dub. | Change guide level and check the exported selected voice separately. |
| The guide can be monitored separately | Keep an alternate reading available after approval. | Reopen the project and audition both the approved and alternate take. |
| The turn-five check passes | Let me audition breaths between takes. | Place a comp boundary on a breath. Playback contains one breath. |
| Playback contains one breath | Now I’d like to slip the incoming take. | Slip the incoming take. Its audio moves under the fixed picture. |
| If the turn-six result differs | Can we trace what happens when we place a comp boundary on a breath? I expected this result — playback contains one breath. | Capture the failing case, then repeat it once after the change. Confirm that playback contains one breath. |
| Its audio moves under the fixed picture | Now help me mute the comp briefly. | Mute the comp briefly. The source takes remain available. |
| The source takes remain available | Can we keep the turn-three example working when we mute the comp briefly? Give me a repeatable check for both. | On the earlier fixture, repeat the turn-three check. Inspect source handles and unchanged cue boundaries. Then use the newer fixture to mute the comp briefly and confirm that the source takes remain available. |
| Both the earlier workflow and the turn-eight case pass | Give me the breath edit with enough picture to judge it. | Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — playback contains one breath, its audio moves under the fixed picture, and the source takes remain available. |

### S5 — Deliver language versions (add)

**Turn-1 intent:** I need captions and selected voice takes for two languages.

**Fixtures:** Export both versions with distinct speaker names and one right-to-left line.

**Hidden checks:** Reopen independently and check text, frame boundaries, and chosen takes. Final exercise: Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — the fallback is labeled, its fallback disappears, and the other delivery keeps its original contents.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Export only the language the mixer requested. | Inspect speech and captions in both language versions. |
| If the two language deliveries get mixed | Show exactly which captions and voice tracks feed this export. | Open both output files and check the spoken and printed test lines. |
| The requested language is present | Can I validate captions after frame-rate conversion? | Use marked start/end frames and compare timing in another reader. |
| Timing survives conversion | Help me find a cue with no approved take. | Leave one unresolved and inspect the delivery report. |
| The outstanding takes are identifiable | Rebuild a revised delivery without renumbering everything. | Edit one cue, export again and compare unaffected IDs and timecodes. |
| The turn-five check passes | Can I export one language with a fallback? | Omit a translated cue. The fallback is labeled. |
| The fallback is labeled | What happens if we supply that translation? | Supply that translation. Its fallback disappears. |
| If the turn-six result differs | Can we trace what happens when we omit a translated cue? I expected this result — the fallback is labeled. | Keep the original input and rerun the smallest failing step after the repair. Confirm that the fallback is labeled. |
| Its fallback disappears | Can we rerun only the revised language? | Rerun only the revised language. The other delivery keeps its original contents. |
| The other delivery keeps its original contents | Let’s keep a regression for the turn-four change alongside this case. It should catch a change where we rerun only the revised language and lose the expected result. | On the earlier fixture, repeat the turn-four check. Leave one unresolved and inspect the delivery report. Then use the newer fixture to rerun only the revised language and confirm that the other delivery keeps its original contents. |
| Both the earlier workflow and the turn-eight case pass | Include a missing-translation list with the language delivery. | Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — the fallback is labeled, its fallback disappears, and the other delivery keeps its original contents. |

### S6 — Caption positioning (add)

**Turn-1 intent:** Let me keep dialogue readable around important on-screen text.

**Fixtures:** Place a subtitle over a labeled sign.

**Hidden checks:** Both can be read in the revised placement. Final exercise: Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — the text clears the face, the caption stays within the revised boundary, and any collision is visible before export.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Both can be read in the revised placement | Handle simultaneous speakers. | Position two cues. Both remain inside the chosen safe area. |
| If moving one cue moves them all | Separate cue placement from track defaults. | Compare a positioned cue and its unpositioned neighbor. |
| Both remain inside the chosen safe area | Adapt to a vertical crop. | Preview the same cues. Any collision is visible. |
| Any collision is visible | Let me reuse a placement for a recurring speaker. | Change one exception. Other speakers retain their positions. |
| Other speakers retain their positions | Export positioned subtitles. | Reopen in a compatible renderer and compare four marked frames. |
| The turn-five check passes | Let me keep captions clear of a moving face. | Move a caption above a marked face. The text clears the face. |
| The text clears the face | Help me change the safe area. | Change the safe area. The caption stays within the revised boundary. |
| If the turn-six result differs | Can we trace what happens when we move a caption above a marked face? I expected this result — the text clears the face. | Record the discrepancy and retry the same steps after the fix. Confirm that the text clears the face. |
| The caption stays within the revised boundary | Next I want to switch to a narrow aspect ratio. | Switch to a narrow aspect ratio. Any collision is visible before export. |
| Any collision is visible before export | Can we compare the turn-five example with what happens when we switch to a narrow aspect ratio? I want to be able to repeat both on the next build. | On the earlier fixture, repeat the turn-five check. Reopen in a compatible renderer and compare four marked frames. Then use the newer fixture to switch to a narrow aspect ratio and confirm that any collision is visible before export. |
| Both the earlier workflow and the turn-eight case pass | Make a side-by-side proof of the caption on wide and narrow frames. | Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — the text clears the face, the caption stays within the revised boundary, and any collision is visible before export. |

### S7 — Timed song lyrics (add)

**Turn-1 intent:** Help me highlight the words of a song in time with the performance.

**Fixtures:** Mark three sung syllables.

**Hidden checks:** Highlights advance in vocal order. Final exercise: Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — both singers retain their own timing, the other singer’s highlight is unchanged, and both highlights resume on the active syllables.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Highlights advance in vocal order | Stretch a held final syllable. | Adjust its end. Earlier syllables keep their starts. |
| If the highlight starts early | Expose the cue and syllable time origins. | Step around the first syllable after a long lead-in. |
| Earlier syllables keep their starts | Split a word across notes. | Inspect highlighting. The written word stays legible. |
| The written word stays legible | Slow playback for spotting. | Return to normal speed. Stored source times remain constant. |
| Stored source times remain constant | Export a karaoke preview. | Compare three highlight boundaries with the waveform. |
| The turn-five check passes | Can two singers overlap on a chorus? | Time two lyric lines over the same beat. Both singers retain their own timing. |
| Both singers retain their own timing | Can we stretch one held syllable? | Stretch one held syllable. The other singer’s highlight is unchanged. |
| If the turn-six result differs | Can we trace what happens when we time two lyric lines over the same beat? I expected this result — both singers retain their own timing. | Repeat the turn-six test from its starting state. Confirm that both singers retain their own timing. |
| The other singer’s highlight is unchanged | I’d also like to restart midway through the chorus. | Restart midway through the chorus. Both highlights resume on the active syllables. |
| Both highlights resume on the active syllables | Can we keep a regression case for what happens when we restart midway through the chorus? I’d like it exercised alongside the opening example. | On the earlier fixture, repeat the turn-one check. Mark three sung syllables. Highlights advance in vocal order. Then use the newer fixture to restart midway through the chorus and confirm that both highlights resume on the active syllables. |
| Both the earlier workflow and the turn-eight case pass | Can both singers rehearse from the same timed chorus excerpt? | Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — both singers retain their own timing, the other singer’s highlight is unchanged, and both highlights resume on the active syllables. |

### S8 — Audio description (add)

**Turn-1 intent:** Help me place spoken descriptions where they won’t cover the dialogue.

**Fixtures:** Place a description in a marked gap.

**Hidden checks:** Its start and end fit between speakers. Final exercise: Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — its endpoints clear both lines, the overlap is flagged, and the warning clears on playback.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Its start and end fit between speakers | Duck background sound under the description. | Compare levels. The main mix recovers afterward. |
| If a line overlaps speech | Show the actual spoken duration against the gap. | Check both endpoints using the selected take. |
| The main mix recovers afterward | Offer a shorter alternate reading. | Switch takes. Neighboring dialogue stays anchored. |
| Neighboring dialogue stays anchored | Keep the descriptive mix separate. | Export main and described tracks. Only the latter contains the description. |
| Only the latter contains the description | Review a whole reel for conflicts. | Compare flagged overlaps against deliberately crowded cues. |
| The turn-five check passes | Let me reserve space around dialogue. | Fit a description between two spoken lines. Its endpoints clear both lines. |
| Its endpoints clear both lines | Now I’d like to shorten the gap. | Shorten the gap. The overlap is flagged. |
| If the turn-six result differs | Can we trace what happens when we fit a description between two spoken lines? I expected this result — its endpoints clear both lines. | Capture the failing case, then repeat it once after the change. Confirm that its endpoints clear both lines. |
| The overlap is flagged | Now help me rerecord a shorter description. | Rerecord a shorter description. The warning clears on playback. |
| The warning clears on playback | Can we keep the turn-three example working when we rerecord a shorter description? Give me a repeatable check for both. | On the earlier fixture, repeat the turn-three check. Switch takes. Neighboring dialogue stays anchored. Then use the newer fixture to rerecord a shorter description and confirm that the warning clears on playback. |
| Both the earlier workflow and the turn-eight case pass | Give the narrator the available gap and the final take length. | Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — its endpoints clear both lines, the overlap is flagged, and the warning clears on playback. |

### S9 — Reviewer handoff (add)

**Turn-1 intent:** Help a translator and a voice director discuss the same exact cue.

**Fixtures:** Attach two comments to a cue.

**Hidden checks:** Both reviewers reach the same text and picture time. Final exercise: Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — both comments retain attribution, the other stays open, and the remaining note follows its cue.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Both reviewers reach the same text and picture time | Reply to one concern without resolving others. | Inspect open counts. The unrelated comment remains open. |
| If feedback attaches to another cue | Show the stable cue identifier. | Insert a cue before the commented one and reopen feedback. |
| The unrelated comment remains open | Mark a proposed translation change. | Compare text versions. Timing remains unchanged. |
| Timing remains unchanged | Bring back reviews made offline. | Merge two comment sets. Independent replies survive. |
| Independent replies survive | Send a clean sign-off report. | Compare open and resolved items with the approved version. |
| The turn-five check passes | Can two reviewers flag the same word? | Import separate notes on one word. Both comments retain attribution. |
| Both comments retain attribution | What happens if we resolve just one comment? | Resolve just one comment. The other stays open. |
| If the turn-six result differs | Can we trace what happens when we import separate notes on one word? I expected this result — both comments retain attribution. | Keep the original input and rerun the smallest failing step after the repair. Confirm that both comments retain attribution. |
| The other stays open | Can we revise the word’s cue timing? | Revise the word’s cue timing. The remaining note follows its cue. |
| The remaining note follows its cue | Let’s keep a regression for the turn-four change alongside this case. It should catch a change where we revise the word’s cue timing and lose the expected result. | On the earlier fixture, repeat the turn-four check. Merge two comment sets. Independent replies survive. Then use the newer fixture to revise the word’s cue timing and confirm that the remaining note follows its cue. |
| Both the earlier workflow and the turn-eight case pass | Prepare a review copy showing which comment is still open. | Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — both comments retain attribution, the other stays open, and the remaining note follows its cue. |

### S10 — Caption conformance (add)

**Turn-1 intent:** Help me find the few captions that will fail a delivery specification.

**Fixtures:** Apply a chosen profile to seeded cues.

**Hidden checks:** A known duration violation is located. Final exercise: Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — each result names its rule, only the relevant failures change, and the resulting file passes its selected timing limits.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| A known duration violation is located | Check reading speed separately from length. | Use equal text at two durations. Only the faster cue crosses the chosen limit. |
| If valid cues are rejected | Show the threshold and time units used. | Compare a cue exactly on the boundary and one frame below. |
| Only the faster cue crosses the chosen limit | Handle overlapping captions by language. | Check two independent tracks. Overlaps are evaluated within the profile’s scope. |
| Overlaps are evaluated within the profile’s scope | Waive one intentional exception. | Rerun validation. Other violations are still reported. |
| Other violations are still reported | Deliver a machine-readable report. | Match every result to cue ID, language and checked version. |
| The turn-five check passes | Can I compare two caption delivery profiles? | Check a two-line cue against both profiles. Each result names its rule. |
| Each result names its rule | Help me change only reading speed. | Change only reading speed. Only the relevant failures change. |
| If the turn-six result differs | Can we trace what happens when we check a two-line cue against both profiles? I expected this result — each result names its rule. | Record the discrepancy and retry the same steps after the fix. Confirm that each result names its rule. |
| Only the relevant failures change | Next I want to export the stricter version. | Export the stricter version. The resulting file passes its selected timing limits. |
| The resulting file passes its selected timing limits | Can we compare the turn-five example with what happens when we export the stricter version? I want to be able to repeat both on the next build. | On the earlier fixture, repeat the turn-five check. Match every result to cue ID, language and checked version. Then use the newer fixture to export the stricter version and confirm that the resulting file passes its selected timing limits. |
| Both the earlier workflow and the turn-eight case pass | Hand me the stricter caption file and its conformance results. | Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — each result names its rule, only the relevant failures change, and the resulting file passes its selected timing limits. |

[Source idea](https://github.com/ParichayMago/ink-project-ideas/blob/main/large-projects/media.md#9-subtitle-and-dubbing-workstation)
