# terminal-emulator-and-multiplexer fixture plan

Generate or stage these samples before the corresponding session. Store the generator and
license details in the pipeline's asset manifest. Keep expected results with the checker.

| Session | Proposed samples |
| --- | --- |
| 1 | Feed recorded cursor moves, erase commands, combining marks and double-width characters. |
| 2 | Type accented and ordinary text into a local key-event viewer. |
| 3 | Reflow a long wrapped line across three widths. |
| 4 | Start two labeled shells in adjacent panes. |
| 5 | Detach during a counter process, reattach at a new size, and verify process continuity, pane identity, cursor and scrollback. |
| 6 | Render a small indexed checkerboard. |
| 7 | Search two occurrences of one phrase. |
| 8 | Read a recorded prompt and output using keyboard navigation. |
| 9 | Record timed text and resize events. |
| 10 | Apply a named layout. |
