# Roomtone

**Audio editor.** A dialogue editor needs a few seconds of background sound to cover a cut. Build a local loop audition tool that lets them find a convincing patch by ear.

## Practice fixture

Make a four-second mono WAV at 48 kHz. Put a quiet fan-like tone throughout and a conspicuous tap at 2.0 s. Keep an untouched copy and a stereo variant.

## Milestone map

1. [Find a clean patch](#milestone-1-find-a-clean-patch)
2. [Shape the loop boundary](#milestone-2-shape-the-loop-boundary)
3. [Hand off the patch](#milestone-3-hand-off-the-patch)

## Milestone 1. Find a clean patch

**Done when** — Load a take, mark a range, and audition only that range on repeat.

| Turn | When to use it | Example prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Open | I need to borrow a little background sound from this take. Give me a way to find a patch I could loop. | Open the fixture and mark 0.5–1.5 s. Listen through three repeats. The tap at 2.0 s should stay outside playback. |
| 2 | When the range plays | I want to compare my clean patch with the noisy bit without losing my place. | Switch to a range containing 2.0 s and back. Only the noisy range contains the tap and the clean endpoints survive. |
| 3 | After switching patches | Can I hear what happens when I nudge just the end a tiny bit? | Move only the end one step. Watch the stored start time and listen for a change at the join. |
| 4 | Once the controls feel usable | Let me close this take and come back to the exact bit I liked. | Close and reopen. Verify the selected range at sample precision and compare the source bytes with the untouched copy. |

## Milestone 2. Shape the loop boundary

**Done when** — Hear and compare a hard join and a blended join.

| Turn | When to use it | Example prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Open | The patch loops, but the seam keeps drawing my ear. Let me work on the join. | Use an intentionally mismatched pair of endpoints. Compare the original join with the adjusted one at the same volume. |
| 2 | When a blend is audible | I want to switch it off for one listen and switch it straight back on. | Toggle twice while looping. The second toggle restores the exact prior blend setting without drifting the endpoints. |
| 3 | After a short blend works | What happens if I make the whole selection shorter than the blend? | Set a 20 ms range with a requested 100 ms blend. Confirm the displayed effective setting matches playback and no hang occurs. |
| 4 | Once the edge case is settled | Let me change my mind about the last seam adjustment. | Undo and redo one change. Compare blend duration, selected samples, and tap exclusion with the previous states. |

## Milestone 3. Hand off the patch

**Done when** — Render the chosen sound into a repeatable output another editor can use.

| Turn | When to use it | Example prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Open | I like this patch. I need eight seconds of it to drop under dialogue. | Export 8 s and reopen the result in a separate audio reader. At 48 kHz expect 384,000 frames and no tap. |
| 2 | After the export opens | My next take is stereo. I want the left and right ambience to stay where they belong. | Use distinct tones in the two channels. Check the export has two channels in the original order. |
| 3 | Once channel handling works | I need another length, but I still want yesterday’s export around. | Export two different durations. Check their frame counts and that the first file still has its original bytes. |
| 4 | When both files are usable | Give me a small recipe I can replay to recreate that second export. | Reopen the recipe in a fresh process and render again. Compare decoded samples, rate, channels, and frame count. |

[Back to all projects](../README.md)
