# Tidal Post

**Turn-based puzzle game.** You deliver letters around tidal islands. A single turn can expose or cover a causeway. Build a small local game whose rules are legible enough that losing a route feels explainable.

## Practice fixture

Start with a three-cell map A–B–C. A and C are always dry; B is dry at low tide only. The ferry courier starts on A with a letter for C. Use a repeating low, low, high cycle. Resolve movement against the current phase, then advance the clock; a blocked move costs no turn.

## Milestone map

1. [Deliver the first letter](#milestone-1-deliver-the-first-letter)
2. [Give the route a real choice](#milestone-2-give-the-route-a-real-choice)
3. [Trade a puzzle](#milestone-3-trade-a-puzzle)

## Milestone 1. Deliver the first letter

**Done when** — Play one completely understandable crossing from dock to recipient.

| Turn | When to use it | Example prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Open | I’d like a tiny puzzle about getting a letter across a causeway before the tide comes in. | On the fixture take A→B→C from the initial low phase. Verify two accepted moves, one delivery, and no move after victory changes the count. |
| 2 | After the first win | I need a way to watch the tide change without moving. | Wait twice on A. Verify the displayed tide is high, A stays dry, and attempts to enter B leave both position and turn count unchanged. |
| 3 | Once waiting works | If the tide catches me on the causeway, tell me exactly why I lost. | Move to B on turn one and wait there on turn two. Confirm the tide rises, the loss identifies B, and no delivery is counted. |
| 4 | After a loss | Let me try that last decision again instead of replaying the whole opening. | Undo the losing wait. Verify phase, position and carrying state are restored; moving to C now succeeds. |

## Milestone 2. Give the route a real choice

**Done when** — Introduce a slower dry route and preview enough information to plan a move.

| Turn | When to use it | Example prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Open | Give me a long safe way around as well as the tempting short crossing. | Add permanent dry cells D and E linking A–D–E–C. Complete both routes from reset and compare three moves with two. |
| 2 | After trying both routes | Can I look one turn ahead before I commit to stepping onto B? | At the second low phase, preview moving to B. The preview signals danger on the coming high tide, and cancelling leaves the clock untouched. |
| 3 | When the preview is useful | Let me understand the route with the sound off and without relying on color. | Mute audio and inspect the display in grayscale or plain text. Identify A, the recipient, B’s current state and the incoming tide. |
| 4 | After improving the cues | Please teach the new route by letting me try it, then get the hints out of the way. | Complete the dry route with the hint, undo a move and finish again with hints off. The rules and move count match. |

## Milestone 3. Trade a puzzle

**Done when** — Save and share a handcrafted level and replay a solution deterministically.

| Turn | When to use it | Example prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Open | I want to give a friend a little island puzzle of my own. | Save the fixture as a level and open it in a fresh profile. Check dry-route links, tide cycle, start cell, and letter destination. |
| 2 | After the level round-trip | Help me notice if I’ve made a puzzle with nowhere to deliver the letter. | Remove the destination from a copy and try to play it. Confirm the validation points to the missing destination and the good level still loads. |
| 3 | Once a friend can play | I want to send them my route as a replay they can step through. | Record A→B→C, replay from reset and compare positions, phases, delivery state and move count at each step. |
| 4 | Before sending the replay | What if they edited the island after I recorded my route? | Change B in a copy and load the old replay. Confirm the mismatch is surfaced and the original level still reproduces the win. |

[Back to all projects](../README.md)
