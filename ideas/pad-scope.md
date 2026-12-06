# Pad Scope

**Game controller diagnostics.** A game developer needs to show a teammate exactly how a controller misbehaved. Build a local input viewer and replay tool with a simulated controller so development can proceed without hardware.

## Practice fixture

Prepare a synthetic one-second event stream. Axis X starts at 0.00, fluctuates within ±0.03, reaches 0.75 and returns. Button A goes down at 200 ms and up at 350 ms. Add an unplug at 900 ms.

## Milestone map

1. [Read a short input trace](#milestone-1-read-a-short-input-trace)
2. [Tune a response profile](#milestone-2-tune-a-response-profile)
3. [Send a replay to a teammate](#milestone-3-send-a-replay-to-a-teammate)

## Milestone 1. Read a short input trace

**Done when** — Turn raw control events into understandable axis and button states.

| Turn | When to use it | Example prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Open | My character twitches while I’m barely touching the stick. Give me a way to see what the controller is doing. | Load the synthetic source. Distinguish center jitter from the 0.75 excursion on the same scale. |
| 2 | Once the stick is visible | Can I tell how long a quick tap lasted? | Inspect the A press and release. Their timestamps differ by 150 ms even if the view refreshes slowly. |
| 3 | After tracking button holds | If a controller disappears mid-press, I don’t want the screen showing a stuck button. | Replay an unplug during a held press. Confirm the device goes offline and its pressed state clears. |
| 4 | Once one device is readable | I sometimes have two identical pads connected. Help me follow just one. | Interleave distinct traces under two device IDs and switch between them. Confirm states and labels stay separate. |

## Milestone 2. Tune a response profile

**Done when** — Adjust dead zones while preserving a clear view of the original input.

| Turn | When to use it | Example prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Open | Let me try a dead zone and see what it would do to this recording. | Set a 0.05 central dead zone. Check ±0.03 yields zero processed movement while 0.75 still produces movement. |
| 2 | When the jitter disappears | I want to see what the filter threw away at the same instant. | Pause on a jitter sample and compare raw and processed numbers with its fixture timestamp. |
| 3 | After comparing the center | I’d like a gentle way out of the dead zone. A sudden jump feels wrong. | Feed 0.049, 0.050, 0.051 and 0.060. Inspect continuity at the threshold, monotonicity above it, and the negative equivalents. |
| 4 | When the response feels right | Can I try a second profile and come back to this one? | Save two thresholds, switch twice, and verify both the stored settings and the processed values on the same samples. |

## Milestone 3. Send a replay to a teammate

**Done when** — Package a minimal, deterministic reproduction of an input problem.

| Turn | When to use it | Example prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Open | I want my teammate to replay the hitch I’m looking at, even without my controller. | Export and load the trace in a fresh process with no device attached. Check button timing, axis extrema, and disconnect order. |
| 2 | After replay works | Trim the boring lead-in, but keep the state at the cut. | Trim from 250 ms, while A is held. Verify replay starts pressed and releases 100 ms later. |
| 3 | Once trimming works | Slow this down enough to show the glitch without changing the recorded timings. | Replay at half speed. Check the 100 ms source interval remains labeled 100 ms and takes roughly twice as long to play. |
| 4 | Before sending | If a trace is cut off during transfer, I need to know where it stopped. | Truncate a copy inside the final record. Verify a clear error or partial-replay notice and that the original trace still plays completely. |

[Back to all projects](../README.md)
