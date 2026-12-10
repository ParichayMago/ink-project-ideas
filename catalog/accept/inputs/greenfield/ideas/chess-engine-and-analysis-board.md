# chess-engine-and-analysis-board — Chess engine and analysis board

## Persona

Chess analyst who tests changes on a small, repeatable example before asking for more.

## Stack

- Language: Rust
- Build: cargo build --offline
- Test: cargo test --offline
- Marker: Cargo.toml
- Starter: Start with a Cargo binary with src/main.rs that prints the project name and a local smoke check.

## Product thinking

I work as a chess analyst and need this tool for my local workflow. A club player can explore variations, analyze a position, and return to any branch of a game. Legal move generation, repetition state, search, transposition caching, and variation navigation build separate layers of correctness.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Rules and history** (add) | Let me play and rewind a game where special moves actually matter. | Add castling-through-check, en passant and promotion fixtures. Final exercise: Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — the illegal capture is excluded, the otherwise legal capture becomes available, and the en-passant right disappears. | From the initial position count 20 legal moves and 400 two-ply continuations. | See S1 | None new |
| 2 | **Game import and notation** (support) | I want to open a game somebody wrote down and replay it at the board. | Step through the moves and check board positions against a hand-replayed reference. Final exercise: Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — both games have separate histories, it opens at its own position, and reimport yields exactly that game and its moves. | Load a short game with castling, a check and two pieces able to target one square. | See S2 | None new |
| 3 | **Search and analysis** (add) | Explain a promising line and keep the board responsive while thinking. | Check the score and line, then cancel analysis and verify the board’s move history stays intact. Final exercise: Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — the score perspective is identifiable, the engine reports the new root side, and every suggested move is legal from its predecessor. | Use a forced mate-in-one and a stalemate. | See S3 | None new |
| 4 | **Endgame practice** (add) | Help me rehearse winning or drawing a position instead of memorizing a move list. | Verify the mate has a legal winning move and the stalemate ends with no legal moves and no check. Final exercise: Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — the starting classification is visible, the outcome classification changes, and the original drawn position returns. | Load a known mate-in-one and a drawn stalemate exercise. | See S4 | None new |
| 5 | **Variation workspace** (add) | I want to compare two sidelines and send the annotated game to my coach. | Match positions, branch structure, comments and game result. Final exercise: Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — the common position is identifiable, the sibling stays unchanged, and both lines keep their individual annotations. | Create a nested variation, annotate both branches, export PGN and reopen. | See S5 | None new |
| 6 | **Opening repertoire** (add) | Help me practice the openings I actually play. | Both continuations are reachable in the repertoire. Final exercise: Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — both paths reach the same study position under the chosen identity rule, the other remains usable, and it remains distinguishable. | Record two branches from one position. | See S6 | None new |
| 7 | **Tournament clocks** (add) | Let me play a timed game with a clock I can trust. | Elapsed and increment totals match the time-control rule. Final exercise: Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — both clocks stop, only that clock runs, and the configured increment is awarded exactly once. | Run a synthetic clock through three moves. | See S7 | None new |
| 8 | **Endgame table lookup** (add) | Help me study small endings where exact outcomes are available offline. | Known win, draw and loss cases match the reference. Final exercise: Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — the lookup reports unavailable, the result explicitly reports a draw, and the same position now reports unavailable. | Load a tiny labeled lookup fixture. | See S8 | None new |
| 9 | **Engine match arena** (add) | I want to compare two local engine builds under the same conditions. | Each build gets each color once. Final exercise: Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — both start from identical opening moves, its recorded result names the flagging side, and standings match the two individual results. | Play paired games from one opening. | See S9 | None new |
| 10 | **Analysis annotations** (add) | Help me turn machine analysis into notes a student can follow. | The explanation points to a legal line and its decisive event. Final exercise: Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — the note belongs to that board state, the two comments stay distinct, and both notes reopen at their intended positions. | Annotate a known tactical position. | See S10 | None new |

## Session plans

### S1 — Rules and history (add)

**Turn-1 intent:** Let me play and rewind a game where special moves actually matter.

**Fixtures:** From the initial position count 20 legal moves and 400 two-ply continuations.

**Hidden checks:** Add castling-through-check, en passant and promotion fixtures. Final exercise: Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — the illegal capture is excluded, the otherwise legal capture becomes available, and the en-passant right disappears.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Show legal moves for the pinned piece. | Try leaving the king exposed and inspect the rejected move. |
| If rewinding changes the legal moves | Restore the hidden move rights along with the pieces. | Undo castling and an en passant sequence and compare legal move lists. |
| Pinned-piece moves are legal | Undo castling and en passant correctly. | Compare piece placement, rights and en passant state. |
| Undo restores special-move state | Distinguish positions that look alike but have different move rights. | Compare legal moves in paired board fixtures. |
| Different rights produce different move lists | Reopen a promoted position and rewind it. | Verify the restored pawn and complete game state. |
| The turn-five check passes | Can a pinned pawn capture en passant? | Load a position where the capture exposes its own king. The illegal capture is excluded. |
| The illegal capture is excluded | Now I’d like to move the pinning piece away. | Move the pinning piece away. The otherwise legal capture becomes available. |
| If the turn-six result differs | Can we trace what happens when we load a position where the capture exposes its own king? I expected this result — the illegal capture is excluded. | Capture the failing case, then repeat it once after the change. Confirm that the illegal capture is excluded. |
| The otherwise legal capture becomes available | Now help me take back the preceding double move. | Take back the preceding double move. The en-passant right disappears. |
| The en-passant right disappears | Can we keep the turn-three example working when we take back the preceding double move? Give me a repeatable check for both. | On the earlier fixture, repeat the turn-three check. Compare piece placement, rights and en passant state. Then use the newer fixture to take back the preceding double move and confirm that the en-passant right disappears. |
| Both the earlier workflow and the turn-eight case pass | Give me the two board positions that make the en-passant capture illegal and legal. | Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — the illegal capture is excluded, the otherwise legal capture becomes available, and the en-passant right disappears. |

### S2 — Game import and notation (support)

**Turn-1 intent:** I want to open a game somebody wrote down and replay it at the board.

**Fixtures:** Load a short game with castling, a check and two pieces able to target one square.

**Hidden checks:** Step through the moves and check board positions against a hand-replayed reference. Final exercise: Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — both games have separate histories, it opens at its own position, and reimport yields exactly that game and its moves.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Explain an ambiguous move in the score. | Remove disambiguation in a copy and inspect the indicated ply. |
| If the imported game diverges at one move | Explain which legal pieces could produce that notation. | Inspect the first divergent half-move in a game with ambiguous origins. |
| Ambiguous notation is explained | Start from a position other than the usual opening. | Load a FEN setup and compare side to move and rights. |
| A nonstandard starting position loads correctly | Let me navigate by move number. | Check white and black half-moves around a capture. |
| Move-number navigation lands at the right half-move | Export the main line and replay it from scratch. | Compare positions at each ply and the declared result. |
| The turn-five check passes | Can I import two games with the same players? | Load a two-game notation file. Both games have separate histories. |
| Both games have separate histories | What happens if we select the second game’s variation? | Select the second game’s variation. It opens at its own position. |
| If the turn-six result differs | Can we trace what happens when we load a two-game notation file? I expected this result — both games have separate histories. | Keep the original input and rerun the smallest failing step after the repair. Confirm that both games have separate histories. |
| It opens at its own position | Can we export it alone? | Export it alone. Reimport yields exactly that game and its moves. |
| Reimport yields exactly that game and its moves | Let’s keep a regression for the turn-four change alongside this case. It should catch a change where we export it alone and lose the expected result. | On the earlier fixture, repeat the turn-four check. Check white and black half-moves around a capture. Then use the newer fixture to export it alone and confirm that reimport yields exactly that game and its moves. |
| Both the earlier workflow and the turn-eight case pass | Give me a standalone game file containing just the intended variation. | Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — both games have separate histories, it opens at its own position, and reimport yields exactly that game and its moves. |

### S3 — Search and analysis (add)

**Turn-1 intent:** Explain a promising line and keep the board responsive while thinking.

**Fixtures:** Use a forced mate-in-one and a stalemate.

**Hidden checks:** Check the score and line, then cancel analysis and verify the board’s move history stays intact. Final exercise: Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — the score perspective is identifiable, the engine reports the new root side, and every suggested move is legal from its predecessor.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Show why the top move is legal in the displayed position. | Step through the principal variation and validate each move. |
| If analysis suggests an illegal move | Trace the displayed variation from its actual root position. | Validate every move up to the first invalid one and compare root identity. |
| The suggested line is legal | Limit thinking time without freezing the board. | Cancel a search and check the current best completed result. |
| Cancellation leaves board state intact | Handle repetition during search. | Compare repeated positions with and without a claimable draw under the chosen rules. |
| The search accounts for claimable repetition | Analyze a different branch without stale results. | Switch positions mid-search and check reported root and move list. |
| The turn-five check passes | Can I compare analysis with colors reversed? | Evaluate a small mirrored test position. The score perspective is identifiable. |
| The score perspective is identifiable | Help me switch side to move. | Switch side to move. The engine reports the new root side. |
| If the turn-six result differs | Can we trace what happens when we evaluate a small mirrored test position? I expected this result — the score perspective is identifiable. | Record the discrepancy and retry the same steps after the fix. Confirm that the score perspective is identifiable. |
| The engine reports the new root side | Next I want to replay the principal variation. | Replay the principal variation. Every suggested move is legal from its predecessor. |
| Every suggested move is legal from its predecessor | Can we compare the turn-five example with what happens when we replay the principal variation? I want to be able to repeat both on the next build. | On the earlier fixture, repeat the turn-five check. Switch positions mid-search and check reported root and move list. Then use the newer fixture to replay the principal variation and confirm that every suggested move is legal from its predecessor. |
| Both the earlier workflow and the turn-eight case pass | Save the evaluated position with a principal variation I can replay. | Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — the score perspective is identifiable, the engine reports the new root side, and every suggested move is legal from its predecessor. |

### S4 — Endgame practice (add)

**Turn-1 intent:** Help me rehearse winning or drawing a position instead of memorizing a move list.

**Fixtures:** Load a known mate-in-one and a drawn stalemate exercise.

**Hidden checks:** Verify the mate has a legal winning move and the stalemate ends with no legal moves and no check. Final exercise: Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — the starting classification is visible, the outcome classification changes, and the original drawn position returns.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Offer a hint without making the move. | Check the board and history before and after revealing it. |
| If a hint silently advances the puzzle | Keep the suggested move separate from played history. | Request two hints and compare board, move count and side to move. |
| Hints leave the game state unchanged | Explain when my attempt changes the outcome. | Compare two labeled solution branches in a small puzzle. |
| The outcome of each move is understandable | Restart an exercise from its original side to move. | Check castling rights, clocks and setup as applicable. |
| Restart returns to the intended exercise | Save progress without revealing unused solutions. | Reopen a practice session and confirm the current attempt and remaining hints. |
| The turn-five check passes | Let me practice defending a drawn ending. | Load a verified drawn position. The starting classification is visible. |
| The starting classification is visible | Can we play a known losing defense? | Play a known losing defense. The outcome classification changes. |
| If the turn-six result differs | Can we trace what happens when we load a verified drawn position? I expected this result — the starting classification is visible. | Repeat the turn-six test from its starting state. Confirm that the starting classification is visible. |
| The outcome classification changes | I’d also like to undo the defense. | Undo the defense. The original drawn position returns. |
| The original drawn position returns | Can we keep a regression case for what happens when we undo the defense? I’d like it exercised alongside the opening example. | On the earlier fixture, repeat the turn-one check. Load a known mate-in-one and a drawn stalemate exercise. Verify the mate has a legal winning move and the stalemate ends with no legal moves and no check. Then use the newer fixture to undo the defense and confirm that the original drawn position returns. |
| Both the earlier workflow and the turn-eight case pass | Give me a practice position with the drawing and losing defenses marked. | Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — the starting classification is visible, the outcome classification changes, and the original drawn position returns. |

### S5 — Variation workspace (add)

**Turn-1 intent:** I want to compare two sidelines and send the annotated game to my coach.

**Fixtures:** Create a nested variation, annotate both branches, export PGN and reopen.

**Hidden checks:** Match positions, branch structure, comments and game result. Final exercise: Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — the common position is identifiable, the sibling stays unchanged, and both lines keep their individual annotations.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Give two variations at the same move different comments. | Reopen and verify each annotation stays on its branch. |
| If comments follow the wrong variation | Keep each annotation tied to its branch position. | Export two sibling moves with distinct comments and reopen the game. |
| Sibling comments stay with their variations | Promote a sideline to the main continuation. | Compare the branch structure without losing its sibling. |
| A promoted line retains its alternatives | Keep evaluation marks distinct from move text. | Export and parse notation independently. |
| Evaluation marks survive interchange | Round-trip a nested study from a nonstandard start. | Compare FEN, positions, comments and variation order. |
| The turn-five check passes | Can two sidelines start with the same check? | Create two branches with a shared first move. The common position is identifiable. |
| The common position is identifiable | Now I’d like to annotate only a later move in one line. | Annotate only a later move in one line. The sibling stays unchanged. |
| If the turn-six result differs | Can we trace what happens when we create two branches with a shared first move? I expected this result — the common position is identifiable. | Capture the failing case, then repeat it once after the change. Confirm that the common position is identifiable. |
| The sibling stays unchanged | Now help me promote that line to main. | Promote that line to main. Both lines keep their individual annotations. |
| Both lines keep their individual annotations | Can we keep the turn-three example working when we promote that line to main? Give me a repeatable check for both. | On the earlier fixture, repeat the turn-three check. Compare the branch structure without losing its sibling. Then use the newer fixture to promote that line to main and confirm that both lines keep their individual annotations. |
| Both the earlier workflow and the turn-eight case pass | Export the promoted chess line together with its annotated sibling. | Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — the common position is identifiable, the sibling stays unchanged, and both lines keep their individual annotations. |

### S6 — Opening repertoire (add)

**Turn-1 intent:** Help me practice the openings I actually play.

**Fixtures:** Record two branches from one position.

**Hidden checks:** Both continuations are reachable in the repertoire. Final exercise: Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — both paths reach the same study position under the chosen identity rule, the other remains usable, and it remains distinguishable.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Both continuations are reachable in the repertoire | Train one color’s choices. | Choose the opposite side. The expected training moves change. |
| If a transposition duplicates a position incorrectly | Show position identity including move rights. | Compare two move orders ending with equivalent boards. |
| The expected training moves change | Record an alternative response. | Revisit the branch. Both accepted replies remain available. |
| Both accepted replies remain available | Flag a line with a missing reply. | Stop at its frontier. The incomplete branch is identifiable. |
| The incomplete branch is identifiable | Export and reimport the repertoire. | Compare positions, labels and continuation counts. |
| The turn-five check passes | Can a repertoire spot transpositions? | Reach the same position by two move orders. Both paths reach the same study position under the chosen identity rule. |
| Both paths reach the same study position under the chosen identity rule | What happens if we remove one move order? | Remove one move order. The other remains usable. |
| If the turn-six result differs | Can we trace what happens when we reach the same position by two move orders? I expected this result — both paths reach the same study position under the chosen identity rule. | Keep the original input and rerun the smallest failing step after the repair. Confirm that both paths reach the same study position under the chosen identity rule. |
| The other remains usable | Can we test a position with different castling rights? | Test a position with different castling rights. It remains distinguishable. |
| It remains distinguishable | Let’s keep a regression for the turn-four change alongside this case. It should catch a change where we test a position with different castling rights and lose the expected result. | On the earlier fixture, repeat the turn-four check. Stop at its frontier. The incomplete branch is identifiable. Then use the newer fixture to test a position with different castling rights and confirm that it remains distinguishable. |
| Both the earlier workflow and the turn-eight case pass | Give me a repertoire diagram showing where both move orders meet. | Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — both paths reach the same study position under the chosen identity rule, the other remains usable, and it remains distinguishable. |

### S7 — Tournament clocks (add)

**Turn-1 intent:** Let me play a timed game with a clock I can trust.

**Fixtures:** Run a synthetic clock through three moves.

**Hidden checks:** Elapsed and increment totals match the time-control rule. Final exercise: Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — both clocks stop, only that clock runs, and the configured increment is awarded exactly once.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Elapsed and increment totals match the time-control rule | Support delay separately from increment. | Use a short and a long turn. The two modes give their expected totals. |
| If a move adds time twice | Show clock transitions around a single legal move. | Compare a successful move with an illegal attempt. |
| The two modes give their expected totals | Pause for an interruption. | Advance wall time while paused. Remaining game time stays fixed. |
| Remaining game time stays fixed | Cross a time-control boundary. | Make the required move count. The second-period bonus applies once. |
| The second-period bonus applies once | Save a timed game. | Reopen and inspect both clocks, move count and active side. |
| The turn-five check passes | Can I pause a clock during a ruling? | Pause halfway through a player’s turn. Both clocks stop. |
| Both clocks stop | Help me resume for the same player. | Resume for the same player. Only that clock runs. |
| If the turn-six result differs | Can we trace what happens when we pause halfway through a player’s turn? I expected this result — both clocks stop. | Record the discrepancy and retry the same steps after the fix. Confirm that both clocks stop. |
| Only that clock runs | Next I want to finish the move. | Finish the move. The configured increment is awarded exactly once. |
| The configured increment is awarded exactly once | Can we compare the turn-five example with what happens when we finish the move? I want to be able to repeat both on the next build. | On the earlier fixture, repeat the turn-five check. Reopen and inspect both clocks, move count and active side. Then use the newer fixture to finish the move and confirm that the configured increment is awarded exactly once. |
| Both the earlier workflow and the turn-eight case pass | Give me a clock log showing one increment across the pause and resume. | Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — both clocks stop, only that clock runs, and the configured increment is awarded exactly once. |

### S8 — Endgame table lookup (add)

**Turn-1 intent:** Help me study small endings where exact outcomes are available offline.

**Fixtures:** Load a tiny labeled lookup fixture.

**Hidden checks:** Known win, draw and loss cases match the reference. Final exercise: Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — the lookup reports unavailable, the result explicitly reports a draw, and the same position now reports unavailable.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Known win, draw and loss cases match the reference | Explain the reported distance measure. | Compare a mate-distance and a zeroing-distance example. Units and meaning are explicit. |
| If the outcome flips with color | Show side-to-move perspective. | Inspect the same piece placement with the other side to move. |
| Units and meaning are explicit | Ignore positions outside installed coverage. | Add an extra piece. The engine falls back visibly. |
| The engine falls back visibly | Rank legal moves by the lookup. | Play an optimal fixture move. The promised outcome is preserved. |
| The promised outcome is preserved | Verify an offline study session. | Compare queried keys, results and selected moves after restart. |
| The turn-five check passes | Can I tell an unknown ending from a draw? | Query an unsupported material set. The lookup reports unavailable. |
| The lookup reports unavailable | Can we query a known local drawn fixture? | Query a known local drawn fixture. The result explicitly reports a draw. |
| If the turn-six result differs | Can we trace what happens when we query an unsupported material set? I expected this result — the lookup reports unavailable. | Repeat the turn-six test from its starting state. Confirm that the lookup reports unavailable. |
| The result explicitly reports a draw | I’d also like to remove its table file in a test copy. | Remove its table file in a test copy. The same position now reports unavailable. |
| The same position now reports unavailable | Can we keep a regression case for what happens when we remove its table file in a test copy? I’d like it exercised alongside the opening example. | On the earlier fixture, repeat the turn-one check. Load a tiny labeled lookup fixture. Known win, draw and loss cases match the reference. Then use the newer fixture to remove its table file in a test copy and confirm that the same position now reports unavailable. |
| Both the earlier workflow and the turn-eight case pass | Show the drawn and unavailable endgame results beside their material sets. | Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — the lookup reports unavailable, the result explicitly reports a draw, and the same position now reports unavailable. |

### S9 — Engine match arena (add)

**Turn-1 intent:** I want to compare two local engine builds under the same conditions.

**Fixtures:** Play paired games from one opening.

**Hidden checks:** Each build gets each color once. Final exercise: Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — both start from identical opening moves, its recorded result names the flagging side, and standings match the two individual results.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Each build gets each color once | Rotate an opening suite. | Count starting positions. Each pairing gets equal coverage. |
| If one engine receives more thinking time | Show clock accounting per move. | Run two deterministic fixture engines with identical delays. |
| Each pairing gets equal coverage | Record an illegal move or timeout. | Trigger one fixture fault. The reason is included in the game result. |
| The reason is included in the game result | Resume an interrupted match. | Restart after a completed game. Completed pairings are not repeated. |
| Completed pairings are not repeated | Export the match archive. | Recompute scores from the games and inspect build identities. |
| The turn-five check passes | Can I replay both sides from one opening? | Schedule two games with colors swapped. Both start from identical opening moves. |
| Both start from identical opening moves | Now I’d like to stop one game by timeout. | Stop one game by timeout. Its recorded result names the flagging side. |
| If the turn-six result differs | Can we trace what happens when we schedule two games with colors swapped? I expected this result — both start from identical opening moves. | Capture the failing case, then repeat it once after the change. Confirm that both start from identical opening moves. |
| Its recorded result names the flagging side | Now help me total the pair. | Total the pair. Standings match the two individual results. |
| Standings match the two individual results | Can we keep the turn-three example working when we total the pair? Give me a repeatable check for both. | On the earlier fixture, repeat the turn-three check. Trigger one fixture fault. The reason is included in the game result. Then use the newer fixture to total the pair and confirm that standings match the two individual results. |
| Both the earlier workflow and the turn-eight case pass | Give me a match sheet reconciling the color-swapped games with the standings. | Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — both start from identical opening moves, its recorded result names the flagging side, and standings match the two individual results. |

### S10 — Analysis annotations (add)

**Turn-1 intent:** Help me turn machine analysis into notes a student can follow.

**Fixtures:** Annotate a known tactical position.

**Hidden checks:** The explanation points to a legal line and its decisive event. Final exercise: Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — the note belongs to that board state, the two comments stay distinct, and both notes reopen at their intended positions.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| The explanation points to a legal line and its decisive event | Pin a human comment beside the analysis. | Reanalyze with a different depth. The human note remains intact. |
| If a note cites an impossible line | Replay each candidate from the tagged position. | Find the first illegal half-move. |
| The human note remains intact | Compare two plans at the same root. | Show both lines. Their evaluations use the same perspective. |
| Their evaluations use the same perspective | Flag only large evaluation swings. | Set a threshold. Quiet moves stay unmarked. |
| Quiet moves stay unmarked | Publish the annotated study. | Open it in another viewer and compare notes, branches and moves. |
| The turn-five check passes | Can I attach a comment to the position before a move? | Mark a pre-move position. The note belongs to that board state. |
| The note belongs to that board state | What happens if we add a different note after the move? | Add a different note after the move. The two comments stay distinct. |
| If the turn-six result differs | Can we trace what happens when we mark a pre-move position? I expected this result — the note belongs to that board state. | Keep the original input and rerun the smallest failing step after the repair. Confirm that the note belongs to that board state. |
| The two comments stay distinct | Can we round-trip the annotated line? | Round-trip the annotated line. Both notes reopen at their intended positions. |
| Both notes reopen at their intended positions | Let’s keep a regression for the turn-four change alongside this case. It should catch a change where we round-trip the annotated line and lose the expected result. | On the earlier fixture, repeat the turn-four check. Set a threshold. Quiet moves stay unmarked. Then use the newer fixture to round-trip the annotated line and confirm that both notes reopen at their intended positions. |
| Both the earlier workflow and the turn-eight case pass | Show me the two annotations on their respective pre-move and post-move positions. | Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — the note belongs to that board state, the two comments stay distinct, and both notes reopen at their intended positions. |

[Source idea](https://github.com/ParichayMago/ink-project-ideas/blob/main/large-projects/simulation.md#44-chess-engine-and-analysis-board)
