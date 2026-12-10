# tidal-post — Tidal Post

## Persona

Puzzle designer

## Stack

- Language: Rust
- Build: cargo build --offline
- Test: cargo test --offline
- Marker: Cargo.toml
- Starter: Start with a Cargo binary with src/main.rs that prints the project name and a local smoke check.

## Product thinking

I design original turn-based island puzzles about delivering letters around changing tides. I want rules that a player can predict from the map.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Deliver the first letter** (add) | Play one completely understandable crossing from dock to recipient. | On the fixture take A→B→C from the initial low phase. Verify two accepted moves, one delivery, and no move after victory changes the count. Final exercise: Undo the losing wait. Verify phase, position and carrying state are restored; moving to C now succeeds. | Start with a three-cell map A–B–C. A and C are always dry; B is dry at low tide only. The ferry courier starts on A with a letter for C. Use a repeating low, low, high cycle. Resolve movement against the current phase, then advance the clock; a blocked move costs no turn. | See S1 | None new |
| 2 | **Give the route a real choice** (add) | Introduce a slower dry route and preview enough information to plan a move. | Add permanent dry cells D and E linking A–D–E–C. Complete both routes from reset and compare three moves with two. Final exercise: Complete the dry route with the hint, undo a move and finish again with hints off. The rules and move count match. | Start with a three-cell map A–B–C. A and C are always dry; B is dry at low tide only. The ferry courier starts on A with a letter for C. Use a repeating low, low, high cycle. Resolve movement against the current phase, then advance the clock; a blocked move costs no turn. | See S2 | None new |
| 3 | **Trade a puzzle** (add) | Save and share a handcrafted level and replay a solution deterministically. | Save the fixture as a level and open it in a fresh profile. Check dry-route links, tide cycle, start cell, and letter destination. Final exercise: Change B in a copy and load the old replay. Confirm the mismatch is surfaced and the original level still reproduces the win. | Start with a three-cell map A–B–C. A and C are always dry; B is dry at low tide only. The ferry courier starts on A with a letter for C. Use a repeating low, low, high cycle. Resolve movement against the current phase, then advance the clock; a blocked move costs no turn. | See S3 | None new |
| 4 | **Build a scheduled crossing** (add) | Allow one ferry route with a visible departure clock. | Waiting and boarding follow the same deterministic time table. | A handcrafted island map with two departure times. | From observed results | None new |
| 5 | **Add a second delivery constraint** (add) | Let one letter expire while another can wait. | The intended route delivers both when followed and misses the timed letter when delayed. | An original map with routes that trade time for certainty. | From observed results | None new |
| 6 | **Show why a route is unavailable** (add) | Preview flooded tiles or missed crossings before moving. | Only the submerged path is blocked and the reason is visible. | A turn with one dry and one submerged path. | From observed results | None new |
| 7 | **Draft levels in a simple editor** (support) | Place paths and validate start, recipient and timing markers. | Validation flags the problem and reopening keeps the selected marker. | A saved original map with one unconnected recipient. | From observed results | None new |
| 8 | **Check save and replay compatibility** (reliability) | Keep old authored levels playable after a rule change. | Each loads with its correct timeline and existing solutions replay. | Two original level files using different documented timing policies. | From observed results | None new |
| 9 | **Review larger handcrafted levels** (optimise) | Find likely dead ends using a deterministic state search. | Search distinguishes both and returns a reproducible solvable path. | One solvable map and one map with a permanent tidal block. | From observed results | None new |
| 10 | **Hand off an original puzzle set** (add) | Export validated levels, hints and recorded solutions. | All provided solution files finish their corresponding puzzle deterministically. | Four authored puzzles with different path constraints. | From observed results | None new |

## Session plans

### S1 — Deliver the first letter (add)

**Turn-1 intent:** Play one completely understandable crossing from dock to recipient.

**Fixtures:** Start with a three-cell map A–B–C. A and C are always dry; B is dry at low tide only. The ferry courier starts on A with a letter for C. Use a repeating low, low, high cycle. Resolve movement against the current phase, then advance the clock; a blocked move costs no turn.

**Hidden checks:** On the fixture take A→B→C from the initial low phase. Verify two accepted moves, one delivery, and no move after victory changes the count. Final exercise: Undo the losing wait. Verify phase, position and carrying state are restored; moving to C now succeeds.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the first win | I need a way to watch the tide change without moving. | Wait twice on A. Verify the displayed tide is high, A stays dry, and attempts to enter B leave both position and turn count unchanged. |
| Once waiting works | If the tide catches me on the causeway, tell me exactly why I lost. | Move to B on turn one and wait there on turn two. Confirm the tide rises, the loss identifies B, and no delivery is counted. |
| After a loss | Let me try that last decision again instead of replaying the whole opening. | Undo the losing wait. Verify phase, position and carrying state are restored; moving to C now succeeds. |

### S2 — Give the route a real choice (add)

**Turn-1 intent:** Introduce a slower dry route and preview enough information to plan a move.

**Fixtures:** Start with a three-cell map A–B–C. A and C are always dry; B is dry at low tide only. The ferry courier starts on A with a letter for C. Use a repeating low, low, high cycle. Resolve movement against the current phase, then advance the clock; a blocked move costs no turn.

**Hidden checks:** Add permanent dry cells D and E linking A–D–E–C. Complete both routes from reset and compare three moves with two. Final exercise: Complete the dry route with the hint, undo a move and finish again with hints off. The rules and move count match.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After trying both routes | Can I look one turn ahead before I commit to stepping onto B? | At the second low phase, preview moving to B. The preview signals danger on the coming high tide, and cancelling leaves the clock untouched. |
| When the preview is useful | Let me understand the route with the sound off and without relying on color. | Mute audio and inspect the display in grayscale or plain text. Identify A, the recipient, B’s current state and the incoming tide. |
| After improving the cues | Please teach the new route by letting me try it, then get the hints out of the way. | Complete the dry route with the hint, undo a move and finish again with hints off. The rules and move count match. |

### S3 — Trade a puzzle (add)

**Turn-1 intent:** Save and share a handcrafted level and replay a solution deterministically.

**Fixtures:** Start with a three-cell map A–B–C. A and C are always dry; B is dry at low tide only. The ferry courier starts on A with a letter for C. Use a repeating low, low, high cycle. Resolve movement against the current phase, then advance the clock; a blocked move costs no turn.

**Hidden checks:** Save the fixture as a level and open it in a fresh profile. Check dry-route links, tide cycle, start cell, and letter destination. Final exercise: Change B in a copy and load the old replay. Confirm the mismatch is surfaced and the original level still reproduces the win.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the level round-trip | Help me notice if I’ve made a puzzle with nowhere to deliver the letter. | Remove the destination from a copy and try to play it. Confirm the validation points to the missing destination and the good level still loads. |
| Once a friend can play | I want to send them my route as a replay they can step through. | Record A→B→C, replay from reset and compare positions, phases, delivery state and move count at each step. |
| Before sending the replay | What if they edited the island after I recorded my route? | Change B in a copy and load the old replay. Confirm the mismatch is surfaced and the original level still reproduces the win. |

### S4 — Build a scheduled crossing (add)

**Turn-1 intent:** Allow one ferry route with a visible departure clock.

**Fixtures:** A handcrafted island map with two departure times.

**Hidden checks:** Waiting and boarding follow the same deterministic time table.

### S5 — Add a second delivery constraint (add)

**Turn-1 intent:** Let one letter expire while another can wait.

**Fixtures:** An original map with routes that trade time for certainty.

**Hidden checks:** The intended route delivers both when followed and misses the timed letter when delayed.

### S6 — Show why a route is unavailable (add)

**Turn-1 intent:** Preview flooded tiles or missed crossings before moving.

**Fixtures:** A turn with one dry and one submerged path.

**Hidden checks:** Only the submerged path is blocked and the reason is visible.

### S7 — Draft levels in a simple editor (support)

**Turn-1 intent:** Place paths and validate start, recipient and timing markers.

**Fixtures:** A saved original map with one unconnected recipient.

**Hidden checks:** Validation flags the problem and reopening keeps the selected marker.

### S8 — Check save and replay compatibility (reliability)

**Turn-1 intent:** Keep old authored levels playable after a rule change.

**Fixtures:** Two original level files using different documented timing policies.

**Hidden checks:** Each loads with its correct timeline and existing solutions replay.

### S9 — Review larger handcrafted levels (optimise)

**Turn-1 intent:** Find likely dead ends using a deterministic state search.

**Fixtures:** One solvable map and one map with a permanent tidal block.

**Hidden checks:** Search distinguishes both and returns a reproducible solvable path.

### S10 — Hand off an original puzzle set (add)

**Turn-1 intent:** Export validated levels, hints and recorded solutions.

**Fixtures:** Four authored puzzles with different path constraints.

**Hidden checks:** All provided solution files finish their corresponding puzzle deterministically.

[Source idea](https://github.com/ParichayMago/ink-project-ideas/blob/main/ideas/tidal-post.md)
