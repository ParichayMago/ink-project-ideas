# terminal-emulator-and-multiplexer — Terminal emulator and multiplexer

## Persona

Terminal power user who tests changes on a small, repeatable example before asking for more.

## Stack

- Language: Rust
- Build: cargo build --offline
- Test: cargo test --offline
- Marker: Cargo.toml
- Starter: Start with a Cargo binary with src/main.rs that prints the project name and a local smoke check.

## Product thinking

I work as a terminal power user and need this tool for my local workflow. A developer runs long terminal sessions and reattaches without losing layout or text semantics. Escape-sequence parsing, Unicode graphemes, resize reflow, job control, and persistent sessions challenge simple terminal grids.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Terminal grid** (add) | Run an interactive text program and show its output faithfully. | Compare the final cell grid to a known result. Final exercise: Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — wrapping follows the terminal’s width rule, no orphan half remains, and adjacent cells remain aligned. | Feed recorded cursor moves, erase commands, combining marks and double-width characters. | See S1 | None new |
| 2 | **Keyboard and selection** (add) | I want editing and copying to feel predictable inside a real terminal program. | Compare received events and decoded text with the typed keys and Unicode characters. Final exercise: Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — selection captures the full logical text, copying preserves that newline, and copied text stays in reading order. | Type accented and ordinary text into a local key-event viewer. | See S2 | None new |
| 3 | **Resizing and scrollback** (add) | I resize panes constantly and still need to copy the original command output. | Copy it back, comparing spaces and Unicode, and check the alternate screen restores correctly. Final exercise: Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — the word remains locatable, the logical line content survives reflow, and the held position follows the chosen scroll policy. | Reflow a long wrapped line across three widths. | See S3 | None new |
| 4 | **Panes and process lifecycle** (add) | I need several tasks on one screen and a reliable sense of which one has focus. | Focus each pane, type a unique marker, and verify each appears in only its intended shell. Final exercise: Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — the marker and exit status remain visible, the exited pane keeps its history, and the sibling child continues. | Start two labeled shells in adjacent panes. | See S4 | None new |
| 5 | **Detach and reattach** (add) | Keep a split session alive while I close the front end. | Detach during a counter process, reattach at a new size, and verify process continuity, pane identity, cursor and scrollback. Final exercise: Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — it keeps running, final output and exit status are available, and its history agrees on the final line. | Detach during a counter process, reattach at a new size, and verify process continuity, pane identity, cursor and scrollback. | See S5 | None new |
| 6 | **Terminal graphics** (add) | Help me display inline images alongside terminal text. | Numbered corners appear in the expected cells. Final exercise: Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — it aligns with that line, the image moves by the same amount, and image cleanup follows the declared erase rule. | Render a small indexed checkerboard. | See S6 | None new |
| 7 | **Searchable session history** (add) | Help me find a command’s output after it has scrolled away. | Each opens its own logical line. Final exercise: Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — each result has its own location, its logical location remains usable, and results appear in reverse document order. | Search two occurrences of one phrase. | See S7 | None new |
| 8 | **Accessible terminal navigation** (add) | Let me navigate a busy terminal without losing track of the cursor. | Their order matches logical lines. Final exercise: Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — the shell cursor stays on its input line, the reviewed text remains identifiable, and typing resumes at the original shell position. | Read a recorded prompt and output using keyboard navigation. | See S8 | None new |
| 9 | **Session recording and playback** (add) | Help me explain a terminal interaction by replaying it later. | Replay reconstructs the final grid. Final exercise: Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — both grid sizes are captured, the old width returns, and the replay grid takes the recorded new width. | Record timed text and resize events. | See S9 | None new |
| 10 | **Layout profiles** (add) | I want a repeatable terminal workspace for different projects. | The pane arrangement matches the saved profile. Final exercise: Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — both panes remain reachable, the saved split proportions are recoverable, and the affected pane identifies its fallback. | Apply a named layout. | See S10 | None new |

## Session plans

### S1 — Terminal grid (add)

**Turn-1 intent:** Run an interactive text program and show its output faithfully.

**Fixtures:** Feed recorded cursor moves, erase commands, combining marks and double-width characters.

**Hidden checks:** Compare the final cell grid to a known result. Final exercise: Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — wrapping follows the terminal’s width rule, no orphan half remains, and adjacent cells remain aligned.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Erase just one region of the grid. | Feed a cursor move and erase sequence against marked cells. |
| If a wide character corrupts the next cell | Keep its continuation cell consistent when overwriting it. | Overwrite each half of a final-column wide glyph and inspect the grid. |
| Partial erases affect the intended cells | Keep wide characters aligned at the right edge. | Print a double-width glyph in the final two columns. |
| Wide glyphs survive right-edge placement | Handle an escape sequence arriving in pieces. | Split a recorded stream at each possible byte boundary. |
| Splitting a control sequence preserves its meaning | Replay the same screen from reset. | Compare cell text, attributes and cursor position. |
| The turn-five check passes | Can a double-width glyph touch the right edge? | Print one near the final column. Wrapping follows the terminal’s width rule. |
| Wrapping follows the terminal’s width rule | What happens if we erase its lead cell? | Erase its lead cell. No orphan half remains. |
| If the turn-six result differs | Can we trace what happens when we print one near the final column? I expected this result — wrapping follows the terminal’s width rule. | Keep the original input and rerun the smallest failing step after the repair. Confirm that wrapping follows the terminal’s width rule. |
| No orphan half remains | Can we write a narrow glyph over its former position? | Write a narrow glyph over its former position. Adjacent cells remain aligned. |
| Adjacent cells remain aligned | Let’s keep a regression for the turn-four change alongside this case. It should catch a change where we write a narrow glyph over its former position and lose the expected result. | On the earlier fixture, repeat the turn-four check. Split a recorded stream at each possible byte boundary. Then use the newer fixture to write a narrow glyph over its former position and confirm that adjacent cells remain aligned. |
| Both the earlier workflow and the turn-eight case pass | Give me a grid transcript around the erased double-width character. | Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — wrapping follows the terminal’s width rule, no orphan half remains, and adjacent cells remain aligned. |

### S2 — Keyboard and selection (add)

**Turn-1 intent:** I want editing and copying to feel predictable inside a real terminal program.

**Fixtures:** Type accented and ordinary text into a local key-event viewer.

**Hidden checks:** Compare received events and decoded text with the typed keys and Unicode characters. Final exercise: Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — selection captures the full logical text, copying preserves that newline, and copied text stays in reading order.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Distinguish literal Escape from modified keys. | Inspect the received encodings under the documented mode. |
| If a paste behaves like separately typed commands | Preserve paste mode around the whole pasted text. | Use a local byte-reporting client and inspect delimiters and payload. |
| Key encodings can be inspected | Paste multiple lines into a bracketed-paste client. | Check start/end markers and exact payload. |
| Pasted payload and markers arrive correctly | Select a wrapped Unicode phrase. | Compare copied text with the original code points. |
| Unicode selection copies the source characters | Keep mouse reporting separate from local selection. | Toggle the application mode and compare delivered events. |
| The turn-five check passes | Can I copy wrapped lines as one command? | Print one line that wraps twice. Selection captures the full logical text. |
| Selection captures the full logical text | Help me add an actual newline. | Add an actual newline. Copying preserves that newline. |
| If the turn-six result differs | Can we trace what happens when we print one line that wraps twice? I expected this result — selection captures the full logical text. | Record the discrepancy and retry the same steps after the fix. Confirm that selection captures the full logical text. |
| Copying preserves that newline | Next I want to select backward across both lines. | Select backward across both lines. Copied text stays in reading order. |
| Copied text stays in reading order | Can we compare the turn-five example with what happens when we select backward across both lines? I want to be able to repeat both on the next build. | On the earlier fixture, repeat the turn-five check. Toggle the application mode and compare delivered events. Then use the newer fixture to select backward across both lines and confirm that copied text stays in reading order. |
| Both the earlier workflow and the turn-eight case pass | Show me the copied text with real and wrapped line breaks distinguished. | Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — selection captures the full logical text, copying preserves that newline, and copied text stays in reading order. |

### S3 — Resizing and scrollback (add)

**Turn-1 intent:** I resize panes constantly and still need to copy the original command output.

**Fixtures:** Reflow a long wrapped line across three widths.

**Hidden checks:** Copy it back, comparing spaces and Unicode, and check the alternate screen restores correctly. Final exercise: Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — the word remains locatable, the logical line content survives reflow, and the held position follows the chosen scroll policy.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Keep a prompt anchored while resizing repeatedly. | Cycle three widths and inspect the last command line. |
| If resize inserts newlines into copied text | Preserve the difference between soft wrap and a hard break. | Copy a known paragraph before and after narrowing the pane. |
| Repeated resizes preserve the command | Preserve hard newlines during copy. | Compare a wrapped line and two explicitly separated lines. |
| Soft wraps differ from hard newlines | Restore scroll position after leaving the alternate screen. | Enter and exit a full-screen fixture from scrolled history. |
| Exiting the alternate screen restores scroll position | Bound memory on a very long output stream. | Set a scrollback limit and inspect oldest surviving lines and usage. |
| The turn-five check passes | Can a narrow viewport preserve a scrolled anchor? | Mark a word in history and narrow the grid. The word remains locatable. |
| The word remains locatable | Can we widen again? | Widen again. The logical line content survives reflow. |
| If the turn-six result differs | Can we trace what happens when we mark a word in history and narrow the grid? I expected this result — the word remains locatable. | Repeat the turn-six test from its starting state. Confirm that the word remains locatable. |
| The logical line content survives reflow | I’d also like to append output while scrolled up. | Append output while scrolled up. The held position follows the chosen scroll policy. |
| The held position follows the chosen scroll policy | Can we keep a regression case for what happens when we append output while scrolled up? I’d like it exercised alongside the opening example. | On the earlier fixture, repeat the turn-one check. Reflow a long wrapped line across three widths. Copy it back, comparing spaces and Unicode, and check the alternate screen restores correctly. Then use the newer fixture to append output while scrolled up and confirm that the held position follows the chosen scroll policy. |
| Both the earlier workflow and the turn-eight case pass | Give me a scrollback fixture I can narrow and widen around one marked word. | Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — the word remains locatable, the logical line content survives reflow, and the held position follows the chosen scroll policy. |

### S4 — Panes and process lifecycle (add)

**Turn-1 intent:** I need several tasks on one screen and a reliable sense of which one has focus.

**Fixtures:** Start two labeled shells in adjacent panes.

**Hidden checks:** Focus each pane, type a unique marker, and verify each appears in only its intended shell. Final exercise: Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — the marker and exit status remain visible, the exited pane keeps its history, and the sibling child continues.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Send input only to the focused pane. | Type unique markers and inspect both outputs. |
| If input lands in the wrong pane | Show which process owns keyboard focus after a split. | Type different markers before and after switching panes. |
| Markers reach the focused pane | Resize a split while both programs run. | Check reported terminal sizes and pane boundaries. |
| Both programs receive their new sizes | Show that a process exited without disturbing its neighbor. | End one fixture and inspect the other counter. |
| One process can exit without closing its neighbor | Restore a saved layout. | Compare split geometry, orientation and active pane. |
| The turn-five check passes | Can an exited pane keep its last output? | Finish a child process with a final marker. The marker and exit status remain visible. |
| The marker and exit status remain visible | Now I’d like to start another child in a sibling pane. | Start another child in a sibling pane. The exited pane keeps its history. |
| If the turn-six result differs | Can we trace what happens when we finish a child process with a final marker? I expected this result — the marker and exit status remain visible. | Capture the failing case, then repeat it once after the change. Confirm that the marker and exit status remain visible. |
| The exited pane keeps its history | Now help me close only the exited pane. | Close only the exited pane. The sibling child continues. |
| The sibling child continues | Can we keep the turn-three example working when we close only the exited pane? Give me a repeatable check for both. | On the earlier fixture, repeat the turn-three check. Check reported terminal sizes and pane boundaries. Then use the newer fixture to close only the exited pane and confirm that the sibling child continues. |
| Both the earlier workflow and the turn-eight case pass | Show the sibling pane surviving after I close the exited child. | Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — the marker and exit status remain visible, the exited pane keeps its history, and the sibling child continues. |

### S5 — Detach and reattach (add)

**Turn-1 intent:** Keep a split session alive while I close the front end.

**Fixtures:** Detach during a counter process, reattach at a new size, and verify process continuity, pane identity, cursor and scrollback.

**Hidden checks:** Detach during a counter process, reattach at a new size, and verify process continuity, pane identity, cursor and scrollback. Final exercise: Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — it keeps running, final output and exit status are available, and its history agrees on the final line.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Let me detach during heavy scrollback. | Verify new output is preserved through reattachment within the configured history limit. |
| If output freezes after detaching | Keep draining the running process while no viewer is attached. | Detach during a bounded counter stream and inspect the tail after reattaching. |
| The detached stream remains intact | Distinguish two sessions with identical commands. | Reattach to each and check distinct counters. |
| Identically named sessions are distinguishable | Resolve two clients asking for different sizes. | Observe the size policy and both visible grids. |
| Competing client sizes have a clear policy | Exit the final process cleanly. | Inspect session listing and confirm no orphaned fixture remains. |
| The turn-five check passes | Can a detached process finish normally? | Detach a child before its final line. It keeps running. |
| It keeps running | What happens if we reattach after exit? | Reattach after exit. Final output and exit status are available. |
| If the turn-six result differs | Can we trace what happens when we detach a child before its final line? I expected this result — it keeps running. | Keep the original input and rerun the smallest failing step after the repair. Confirm that it keeps running. |
| Final output and exit status are available | Can we attach a second viewer? | Attach a second viewer. Its history agrees on the final line. |
| Its history agrees on the final line | Let’s keep a regression for the turn-four change alongside this case. It should catch a change where we attach a second viewer and lose the expected result. | On the earlier fixture, repeat the turn-four check. Observe the size policy and both visible grids. Then use the newer fixture to attach a second viewer and confirm that its history agrees on the final line. |
| Both the earlier workflow and the turn-eight case pass | Give me a replay of the final output and exit status after detach. | Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — it keeps running, final output and exit status are available, and its history agrees on the final line. |

### S6 — Terminal graphics (add)

**Turn-1 intent:** Help me display inline images alongside terminal text.

**Fixtures:** Render a small indexed checkerboard.

**Hidden checks:** Numbered corners appear in the expected cells. Final exercise: Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — it aligns with that line, the image moves by the same amount, and image cleanup follows the declared erase rule.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Numbered corners appear in the expected cells | Resize a pane under a picture. | Inspect its bounds. The selected scaling rule holds. |
| If images move independently of their lines | Show the cell anchor for the image. | Scroll exactly one line and compare the anchor. |
| The selected scaling rule holds | Cover part of an image with text. | Redraw those cells. The intended layering appears. |
| The intended layering appears | Bound graphics memory. | Send repeated large fixtures. Eviction leaves the text grid usable. |
| Eviction leaves the text grid usable | Replay a graphics transcript. | Compare final text cells and visible image placements. |
| The turn-five check passes | Can graphics scroll with their text anchor? | Place a small image beside a labeled line. It aligns with that line. |
| It aligns with that line | Help me scroll the anchor by two rows. | Scroll the anchor by two rows. The image moves by the same amount. |
| If the turn-six result differs | Can we trace what happens when we place a small image beside a labeled line? I expected this result — it aligns with that line. | Record the discrepancy and retry the same steps after the fix. Confirm that it aligns with that line. |
| The image moves by the same amount | Next I want to erase the anchor region. | Erase the anchor region. Image cleanup follows the declared erase rule. |
| Image cleanup follows the declared erase rule | Can we compare the turn-five example with what happens when we erase the anchor region? I want to be able to repeat both on the next build. | On the earlier fixture, repeat the turn-five check. Compare final text cells and visible image placements. Then use the newer fixture to erase the anchor region and confirm that image cleanup follows the declared erase rule. |
| Both the earlier workflow and the turn-eight case pass | Save a graphics example with an anchored image I can scroll and erase. | Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — it aligns with that line, the image moves by the same amount, and image cleanup follows the declared erase rule. |

### S7 — Searchable session history (add)

**Turn-1 intent:** Help me find a command’s output after it has scrolled away.

**Fixtures:** Search two occurrences of one phrase.

**Hidden checks:** Each opens its own logical line. Final exercise: Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — each result has its own location, its logical location remains usable, and results appear in reverse document order.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Each opens its own logical line | Search backward from the cursor. | Advance through hits. Order follows the scrollback. |
| If wraps produce duplicate search hits | Search the unwrapped logical line. | Compare hit counts at two pane widths. |
| Order follows the scrollback | Include literal punctuation. | Search a regex-like string in literal mode. Only exact text matches. |
| Only exact text matches | Bookmark a result. | Append more output. Its anchor survives within retention. |
| Its anchor survives within retention | Export selected history. | Compare hard breaks and Unicode text against the original stream. |
| The turn-five check passes | Can search find adjacent identical results? | Print the same token on consecutive logical lines. Each result has its own location. |
| Each result has its own location | Can we resize until one result wraps? | Resize until one result wraps. Its logical location remains usable. |
| If the turn-six result differs | Can we trace what happens when we print the same token on consecutive logical lines? I expected this result — each result has its own location. | Repeat the turn-six test from its starting state. Confirm that each result has its own location. |
| Its logical location remains usable | I’d also like to search backward from the end. | Search backward from the end. Results appear in reverse document order. |
| Results appear in reverse document order | Can we keep a regression case for what happens when we search backward from the end? I’d like it exercised alongside the opening example. | On the earlier fixture, repeat the turn-one check. Search two occurrences of one phrase. Each opens its own logical line. Then use the newer fixture to search backward from the end and confirm that results appear in reverse document order. |
| Both the earlier workflow and the turn-eight case pass | Give me a reverse-search transcript of the repeated token across a resize. | Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — each result has its own location, its logical location remains usable, and results appear in reverse document order. |

### S8 — Accessible terminal navigation (add)

**Turn-1 intent:** Let me navigate a busy terminal without losing track of the cursor.

**Fixtures:** Read a recorded prompt and output using keyboard navigation.

**Hidden checks:** Their order matches logical lines. Final exercise: Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — the shell cursor stays on its input line, the reviewed text remains identifiable, and typing resumes at the original shell position.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Their order matches logical lines | Skip rapidly updating status lines. | Enable quiet review. The reading cursor stays put. |
| If a screen reader repeats full refreshes | Expose meaningful changed regions. | Update one status cell and inspect announcements. |
| The reading cursor stays put | Move to the last prompt. | Mark shell prompt boundaries. Navigation reaches each in sequence. |
| Navigation reaches each in sequence | Announce pane focus changes. | Switch between labeled panes. The destination is clear. |
| The destination is clear | Restore accessibility preferences. | Restart and verify focus, review mode and announcements. |
| The turn-five check passes | Let me navigate output without moving the shell cursor. | Browse an earlier command using keyboard review. The shell cursor stays on its input line. |
| The shell cursor stays on its input line | Now I’d like to receive new output during review. | Receive new output during review. The reviewed text remains identifiable. |
| If the turn-six result differs | Can we trace what happens when we browse an earlier command using keyboard review? I expected this result — the shell cursor stays on its input line. | Capture the failing case, then repeat it once after the change. Confirm that the shell cursor stays on its input line. |
| The reviewed text remains identifiable | Now help me return focus to input. | Return focus to input. Typing resumes at the original shell position. |
| Typing resumes at the original shell position | Can we keep the turn-three example working when we return focus to input? Give me a repeatable check for both. | On the earlier fixture, repeat the turn-three check. Mark shell prompt boundaries. Navigation reaches each in sequence. Then use the newer fixture to return focus to input and confirm that typing resumes at the original shell position. |
| Both the earlier workflow and the turn-eight case pass | Give me a keyboard review recording that ends at the original input cursor. | Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — the shell cursor stays on its input line, the reviewed text remains identifiable, and typing resumes at the original shell position. |

### S9 — Session recording and playback (add)

**Turn-1 intent:** Help me explain a terminal interaction by replaying it later.

**Fixtures:** Record timed text and resize events.

**Hidden checks:** Replay reconstructs the final grid. Final exercise: Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — both grid sizes are captured, the old width returns, and the replay grid takes the recorded new width.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Replay reconstructs the final grid | Scrub to a middle timestamp. | Resume playback. Cursor and attributes match real time. |
| If a resize changes replayed text | Store dimensions at the event boundary. | Compare grids around one resize. |
| Cursor and attributes match real time | Skip idle time. | Compare event order. Only wall-clock gaps shorten. |
| Only wall-clock gaps shorten | Exclude a chosen private input interval. | Inspect the exported recording. The omitted payload is absent. |
| The omitted payload is absent | Replay in a fresh installation. | Compare checkpoints, pane size and final visible state. |
| The turn-five check passes | Can replay seek across a resize? | Record output before and after a resize. Both grid sizes are captured. |
| Both grid sizes are captured | What happens if we seek just before the resize? | Seek just before the resize. The old width returns. |
| If the turn-six result differs | Can we trace what happens when we record output before and after a resize? I expected this result — both grid sizes are captured. | Keep the original input and rerun the smallest failing step after the repair. Confirm that both grid sizes are captured. |
| The old width returns | Can we advance across the event? | Advance across the event. The replay grid takes the recorded new width. |
| The replay grid takes the recorded new width | Let’s keep a regression for the turn-four change alongside this case. It should catch a change where we advance across the event and lose the expected result. | On the earlier fixture, repeat the turn-four check. Inspect the exported recording. The omitted payload is absent. Then use the newer fixture to advance across the event and confirm that the replay grid takes the recorded new width. |
| Both the earlier workflow and the turn-eight case pass | Show one recorded line on both sides of its captured resize event. | Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — both grid sizes are captured, the old width returns, and the replay grid takes the recorded new width. |

### S10 — Layout profiles (add)

**Turn-1 intent:** I want a repeatable terminal workspace for different projects.

**Fixtures:** Apply a named layout.

**Hidden checks:** The pane arrangement matches the saved profile. Final exercise: Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — both panes remain reachable, the saved split proportions are recoverable, and the affected pane identifies its fallback.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| The pane arrangement matches the saved profile | Set per-pane starting directories. | Open two projects. Each starts at the intended path. |
| If opening a profile duplicates a task | Separate attaching from launching. | Reapply while a labeled process is alive. |
| Each starts at the intended path | Handle a missing startup command. | Inspect the failed pane. Working siblings remain interactive. |
| Working siblings remain interactive | Adapt the layout to a small display. | Reduce width. Each retained pane remains reachable. |
| Each retained pane remains reachable | Export a portable profile. | Relocate the project and verify directory substitutions and focus order. |
| The turn-five check passes | Can a saved layout adapt to a smaller window? | Restore two panes on a narrow screen. Both panes remain reachable. |
| Both panes remain reachable | Help me expand the window. | Expand the window. The saved split proportions are recoverable. |
| If the turn-six result differs | Can we trace what happens when we restore two panes on a narrow screen? I expected this result — both panes remain reachable. | Record the discrepancy and retry the same steps after the fix. Confirm that both panes remain reachable. |
| The saved split proportions are recoverable | Next I want to restore a profile with a missing working directory. | Restore a profile with a missing working directory. The affected pane identifies its fallback. |
| The affected pane identifies its fallback | Can we compare the turn-five example with what happens when we restore a profile with a missing working directory? I want to be able to repeat both on the next build. | On the earlier fixture, repeat the turn-five check. Relocate the project and verify directory substitutions and focus order. Then use the newer fixture to restore a profile with a missing working directory and confirm that the affected pane identifies its fallback. |
| Both the earlier workflow and the turn-eight case pass | Give me a layout profile I can reopen at two widths with a missing directory. | Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — both panes remain reachable, the saved split proportions are recoverable, and the affected pane identifies its fallback. |

[Source idea](https://github.com/ParichayMago/ink-project-ideas/blob/main/large-projects/systems.md#37-terminal-emulator-and-multiplexer)
