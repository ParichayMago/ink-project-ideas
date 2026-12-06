# Simulation, games, and scientific software

[Browse all 50 projects](README.md) · [How to choose a follow-up](README.md#using-a-milestone)

## 41. Railway timetable simulator

A timetable designer explores how a small delay spreads through a network of trains and platforms.

**Engineering depth.** Track occupancy, scheduling constraints, event ordering, and competing recovery choices interact across a whole service day.

**Milestones** — [Single line](#411-single-line) · [Platforms and dwell](#412-platforms-and-dwell) · [Junction conflicts](#413-junction-conflicts) · [Rolling-stock diagrams](#414-rolling-stock-diagrams) · [Compare recovery plans](#415-compare-recovery-plans)

### 41.1 Single line

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Let me schedule two trains over a line with one passing loop. | Verify each run time from the fixture and check that two opposing trains never occupy the same exclusive block. |
| 2 | If the opening check passes | Show me which train occupies each block. | Step through a meet and inspect occupancy intervals. |
| 2 | If two opposing trains share a block | Show the entry and release events for that block. | Step to both boundaries and compare their occupancy intervals. |
| 3 | Block occupation can be traced | Let me adjust one departure time. | Compare the first passing-loop wait before and after. |
| 4 | The revised departure changes the meet predictably | Explain a train that cannot advance. | Follow its waiting dependency to the occupied block. |
| 5 | Waiting dependencies explain a stopped train | Replay the same timetable. | Compare event order and arrival times across runs. |

### 41.2 Platforms and dwell

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | I want station stops to matter to the service plan. | Schedule two trains calling at a station with one available platform. Delay the first departure and verify the second train enters only after the platform is released. |
| 2 | If the opening check passes | Give one train a longer boarding time. | Inspect following arrivals and platform release. |
| 2 | If dwell ends but the platform still reads busy | Trace the actual departure and platform-release events. | Delay the first train, then inspect when the second can enter. |
| 3 | Longer dwell holds the platform | Distinguish a through movement from a stop. | Check zero booked dwell and occupancy for both. |
| 4 | Through services and stops are distinct | Let me reassign a call to a second platform. | Compare conflicts and unchanged calls. |
| 5 | The alternate platform relieves the expected conflict | Keep a record of the actual stop. | Compare booked and actual arrival, departure and dwell. |

### 41.3 Junction conflicts

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Show me where a delayed train makes another service wait. | Add a junction and a five-minute delay. Identify the first conflict, the affected connection, and the priority rule that resolved it. |
| 2 | If the opening check passes | Show how the first junction delay spreads. | Follow one delayed service to the next affected train. |
| 2 | If an unexplained delay appears downstream | Follow the waiting train back to the earliest disputed reservation. | Compare a baseline run with one marked five-minute delay. |
| 3 | The first affected service can be identified | Let me swap the priority of two trains. | Compare waiting times without overlapping block occupancy. |
| 4 | A priority swap changes waits without overlapping occupancy | Make simultaneous requests resolve consistently. | Reverse train creation order under the declared tie rule. |
| 5 | Simultaneous requests resolve consistently | Undo a priority edit and rerun. | Compare the original conflict log. |

### 41.4 Rolling-stock diagrams

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help me keep a vehicle’s next trip consistent with where its last trip ended. | Link two services with a minimum turnaround time. Delay the first service and check that the return cannot use the same vehicle before turnaround completes. |
| 2 | If the opening check passes | Flag a vehicle assigned to overlapping trips. | Overlap one pair and inspect the named train and interval. |
| 2 | If the return leaves before its vehicle arrives | Carry vehicle location and minimum turnaround into the return trip. | Delay the inbound duty and measure the resulting turnaround. |
| 3 | Overlapping duties are reported | Propagate late arrival into the return service. | Compare actual turnaround with the minimum. |
| 4 | Turnaround limits the return departure | Try substituting an available vehicle. | Check both original and replacement duty chains. |
| 5 | A spare vehicle has a consistent duty chain | Let me reopen tomorrow’s vehicle diagram before the first train runs. | Compare vehicle positions and first booked departures. |

### 41.5 Compare recovery plans

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | I want to try holding a connection and see who gains or loses. | Replay the same initial delay under two policies. Check passenger connections, platform conflicts and reproducibility for each timeline. |
| 2 | If the opening check passes | Measure who benefits from holding this connection. | Count transferring and through passengers under both policies. |
| 2 | If a hold looks beneficial only in the aggregate | Show which passengers gain a connection and who waits longer. | Compare both policies using identical initial passenger groups. |
| 3 | The passenger tradeoff is visible | Add a short-turn option to one scenario. | Compare served stops and resulting equipment position. |
| 4 | A short turn preserves equipment consistency | Explain a metric that changed after rerunning. | Inspect the first divergent event in matched scenarios. |
| 5 | The first divergent event is known | Share the comparison with the same initial delay. | Replay both policies and compare summary plus conflict counts. |

## 42. Factory automation sandbox

A player designs factories whose belts, buffers, and machines continue working as the world grows.

**Engineering depth.** Throughput, backpressure, event ordering, save compatibility, and simulation speed make a small prototype easy to outgrow.

**Milestones** — [Material flow](#421-material-flow) · [Belts and junctions](#422-belts-and-junctions) · [Bottlenecks](#423-bottlenecks) · [Power distribution](#424-power-distribution) · [Persistent large factory](#425-persistent-large-factory)

### 42.1 Material flow

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Let me build a little line where I can see exactly where the parts go. | Feed ten parts into a converter with a known recipe. Count input, buffer, output and material consumed by the recipe. |
| 2 | If the opening check passes | Show what is inside each buffer. | Pause mid-cycle and reconcile input, in-process and finished items. |
| 2 | If an item vanishes inside a machine | Show whether it is buffered, being processed or already consumed. | Reconcile ten labeled inputs and the known recipe at a paused tick. |
| 3 | Buffered and in-process items are accounted for | Change one recipe without affecting a neighboring machine. | Check their product types and counts. |
| 4 | One machine can use a different recipe | Let a machine wait for its last ingredient. | Provide inputs at different times and inspect consumption. |
| 5 | A machine waits for missing ingredients | Replay the line from empty. | Compare inventory after the same number of ticks. |

### 42.2 Belts and junctions

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | I want to build a bus that feeds several stations fairly. | Feed numbered items into a splitter with two open exits. For alternating routing, ten input IDs should reach two distinct sets of five with no duplicates. |
| 2 | If the opening check passes | Turn a tight belt corner without losing item order. | Compare IDs before and after the bend. |
| 2 | If a numbered item arrives twice at a splitter | Trace that item across the handoff to each belt. | Feed a finite sequence and compare unique IDs at both exits. |
| 3 | The corner preserves item order | Join two belts and tell me whose turn it is. | Inspect merge order with both continuously supplied. |
| 4 | Merged items have a clear ordering rule | Temporarily close one output. | Check routing and backpressure under the selected rule. |
| 5 | A blocked output conserves every item | Reopen it while both lines are busy. | Verify total items and the long-run split. |

### 42.3 Bottlenecks

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | My line stalls when one output fills. Help me see what is backed up. | Block one branch of a splitter, let a buffer fill, unblock it, and verify conservation and the stated scheduling behavior. |
| 2 | If the opening check passes | Trace the jam upstream from the blocked output. | Find the earliest full buffer in the dependency chain. |
| 2 | If the jam clears on screen but production stays stalled | Find the first station still waiting on the cleared buffer. | Unblock one exit and inspect production tick by tick. |
| 3 | The jam can be traced to its source | Keep another production line running during the jam. | Compare its throughput with a baseline. |
| 4 | The independent line keeps producing | Let me relieve the bottleneck by enlarging one buffer. | Measure time to stall and steady-state throughput separately. |
| 5 | A bigger buffer changes measurable behavior | Restore the original setup and rerun the blockage. | Check inventory conservation and reproducible restart. |

### 42.4 Power distribution

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Make the factory react predictably when power is scarce. | Put two loads on a generator that can power only one at full output. Compare delivered and requested power and identify which machine reduced its work. |
| 2 | If the opening check passes | Show demand and delivered power per machine. | Compare load totals with the generator limit. |
| 2 | If the factory produces more than the supply allows | Show power actually delivered during one production cycle. | Compare load energy with the generator output over that interval. |
| 3 | Delivered power respects the generator limit | Give an essential machine priority. | Observe production under a fixed shortage. |
| 4 | A critical load receives priority | Disconnect one branch mid-cycle. | Check work-in-progress and energy accounting. |
| 5 | An outage preserves coherent work in progress | Restore power after an outage. | Compare final inventory with recorded work and consumption. |

### 42.5 Persistent large factory

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | I want to leave a busy factory and come back to the same world. | Save with items in transit. Replay a fixed number of ticks after reload and compare machine states, item counts, and throughput with an uninterrupted run. |
| 2 | If the opening check passes | Store items that are already on belts. | Save between two stations and compare item IDs after reload. |
| 2 | If reload creates an extra item | Show how in-transit state is represented at the save boundary. | Save during transfer and compare item IDs against a continuous run. |
| 3 | In-transit items survive reload | Increase the world size without updating idle machines unnecessarily. | Count scheduled work in active and empty regions. |
| 4 | Inactive regions can be skipped | Keep older save data readable after adding a recipe field. | Load a minimal previous-format fixture. |
| 5 | The older save can be loaded | Run resumed and uninterrupted factories side by side. | Compare inventory, event order and per-machine output over fixed ticks. |

## 43. Desktop planetarium

An observer explores the sky from a selected place and time and plans a night of viewing.

**Engineering depth.** Coordinate transforms, time standards, star catalogs, projection distortion, and moving objects all affect pointing accuracy.

**Milestones** — [Local sky](#431-local-sky) · [Catalog and identification](#432-catalog-and-identification) · [Time and motion](#433-time-and-motion) · [Optics and framing](#434-optics-and-framing) · [Finder charts](#435-finder-charts)

### 43.1 Local sky

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Show me what is above the horizon from my observing spot. | Use a synthetic object on the celestial equator viewed from the equator at transit. Verify it reaches the zenith and follows the expected orientation around transit. |
| 2 | If the opening check passes | Show altitude and azimuth for one bright object. | Compare a known meridian transit against the fixture. |
| 2 | If a star appears on the wrong side of the sky | Trace the observer coordinates and sidereal instant used for this view. | Compare the meridian fixture just before, at and after transit. |
| 3 | The meridian reference checks out | Let me change latitude without changing the instant. | Check pole altitude against the observer latitude. |
| 4 | Observer latitude changes the sky as expected | Keep north recognizable as I pan across the zenith. | Trace a small triangle around transit and inspect orientation. |
| 5 | Orientation remains understandable near zenith | Save the observing location. | Reopen and compare coordinates and the computed local sky. |

### 43.2 Catalog and identification

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | I want to identify what I’m pointing at in a crowded patch of sky. | Load a small catalog with coordinates, magnitudes and two close neighbors. Pick each neighbor at high zoom and verify its identity and angular position. |
| 2 | If the opening check passes | Select the nearest star at different zoom levels. | Compare angular distance with the chosen star. |
| 2 | If clicking the close pair chooses the distant star | Use sky angle when resolving the pick. | Click between two known positions at two zoom levels. |
| 3 | Close stars can be selected reliably | Hide faint stars without losing a selected object silently. | Raise the visibility threshold and inspect selection status. |
| 4 | The selection survives a visibility change predictably | Search by either catalog ID or common name. | Verify both take you to the same sky position. |
| 5 | Alternate catalog names resolve correctly | Keep catalogs with duplicate names distinguishable. | Inspect catalog and source identifier for each match. |

### 43.3 Time and motion

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Let me scrub a night and see when a target clears a hill. | Use a fixed artificial horizon profile. Compare the crossing time with a finer-step calculation and verify changing display timezone leaves the physical instant unchanged. |
| 2 | If the opening check passes | Let me step to the next horizon crossing. | Check rising versus setting around the event. |
| 2 | If a timezone change moves the target | Keep the physical observing instant separate from its displayed time. | Compare coordinates at the same UTC timestamp in both displays. |
| 3 | The crossing direction and time make sense | Show when the clock display crossed midnight locally. | Keep UTC fixed and compare the physical coordinates. |
| 4 | Local midnight preserves the physical instant | Explain why a target never rises at this latitude. | Use a circumpolar or permanently hidden fixture. |
| 5 | Always-hidden or circumpolar cases are explained | Save an observing window through a timezone change. | Reopen and compare absolute start and end instants. |

### 43.4 Optics and framing

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help me decide what fits in the eyepiece before I go outside. | Place a known star pair inside a specified angular field. Compare the angular separation of the pair with the stated field diameter. |
| 2 | If the opening check passes | Compare two eyepiece fields on the same object. | Check the ratio of angular diameters. |
| 2 | If the eyepiece overlays disagree on orientation | Show which transform belongs to the optical view. | Follow one asymmetric star triangle while rotating and mirroring. |
| 3 | Fields of view scale consistently | Rotate the finder view without rotating the sky itself. | Inspect position angle versus celestial coordinates. |
| 4 | Optical orientation is distinguishable from sky motion | Show whether a target fits in a rectangular sensor. | Move a corner star just across its footprint. |
| 5 | A rectangular sensor’s limits are clear | Reopen the planned framing later. | Check center, orientation, field size and observing instant. |

### 43.5 Finder charts

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Give me printable charts I can match to what I see through the eyepiece. | Check a known star triangle under mirrored and upright orientations. Compare field angle, angular separations, and chart orientation after reopening. |
| 2 | If the opening check passes | Print a chart I can read under dim light. | Inspect magnitude ordering and labels in a grayscale proof. |
| 2 | If the printed chart has its east and west reversed | Make the chosen viewing convention travel with the export. | Compare a marked asymmetric triangle on screen and on the chart. |
| 3 | The dark-adapted chart reads well | Make east and west unambiguous on a mirrored chart. | Compare an asymmetric star triangle under each orientation. |
| 4 | Mirrored orientation is explicit | Keep scale consistent when changing paper size. | Measure a known angular separation against the chart grid. |
| 5 | The printed field scale checks out | Rebuild the chart from a saved observation. | Compare center, time, field angle and label identities. |

## 44. Chess engine and analysis board

A club player can explore variations, analyze a position, and return to any branch of a game.

**Engineering depth.** Legal move generation, repetition state, search, transposition caching, and variation navigation build separate layers of correctness.

**Milestones** — [Rules and history](#441-rules-and-history) · [Game import and notation](#442-game-import-and-notation) · [Search and analysis](#443-search-and-analysis) · [Endgame practice](#444-endgame-practice) · [Variation workspace](#445-variation-workspace)

### 44.1 Rules and history

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Let me play and rewind a game where special moves actually matter. | From the initial position count 20 legal moves and 400 two-ply continuations. Add castling-through-check, en passant and promotion fixtures. |
| 2 | If the opening check passes | Show legal moves for the pinned piece. | Try leaving the king exposed and inspect the rejected move. |
| 2 | If rewinding changes the legal moves | Restore the hidden move rights along with the pieces. | Undo castling and an en passant sequence and compare legal move lists. |
| 3 | Pinned-piece moves are legal | Undo castling and en passant correctly. | Compare piece placement, rights and en passant state. |
| 4 | Undo restores special-move state | Distinguish positions that look alike but have different move rights. | Compare legal moves in paired board fixtures. |
| 5 | Different rights produce different move lists | Reopen a promoted position and rewind it. | Verify the restored pawn and complete game state. |

### 44.2 Game import and notation

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | I want to open a game somebody wrote down and replay it at the board. | Load a short game with castling, a check and two pieces able to target one square. Step through the moves and check board positions against a hand-replayed reference. |
| 2 | If the opening check passes | Explain an ambiguous move in the score. | Remove disambiguation in a copy and inspect the indicated ply. |
| 2 | If the imported game diverges at one move | Explain which legal pieces could produce that notation. | Inspect the first divergent half-move in a game with ambiguous origins. |
| 3 | Ambiguous notation is explained | Start from a position other than the usual opening. | Load a FEN setup and compare side to move and rights. |
| 4 | A nonstandard starting position loads correctly | Let me navigate by move number. | Check white and black half-moves around a capture. |
| 5 | Move-number navigation lands at the right half-move | Export the main line and replay it from scratch. | Compare positions at each ply and the declared result. |

### 44.3 Search and analysis

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Explain a promising line and keep the board responsive while thinking. | Use a forced mate-in-one and a stalemate. Check the score and line, then cancel analysis and verify the board’s move history stays intact. |
| 2 | If the opening check passes | Show why the top move is legal in the displayed position. | Step through the principal variation and validate each move. |
| 2 | If analysis suggests an illegal move | Trace the displayed variation from its actual root position. | Validate every move up to the first invalid one and compare root identity. |
| 3 | The suggested line is legal | Limit thinking time without freezing the board. | Cancel a search and check the current best completed result. |
| 4 | Cancellation leaves board state intact | Handle repetition during search. | Compare repeated positions with and without a claimable draw under the chosen rules. |
| 5 | The search accounts for claimable repetition | Analyze a different branch without stale results. | Switch positions mid-search and check reported root and move list. |

### 44.4 Endgame practice

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help me rehearse winning or drawing a position instead of memorizing a move list. | Load a known mate-in-one and a drawn stalemate exercise. Verify the mate has a legal winning move and the stalemate ends with no legal moves and no check. |
| 2 | If the opening check passes | Offer a hint without making the move. | Check the board and history before and after revealing it. |
| 2 | If a hint silently advances the puzzle | Keep the suggested move separate from played history. | Request two hints and compare board, move count and side to move. |
| 3 | Hints leave the game state unchanged | Explain when my attempt changes the outcome. | Compare two labeled solution branches in a small puzzle. |
| 4 | The outcome of each move is understandable | Restart an exercise from its original side to move. | Check castling rights, clocks and setup as applicable. |
| 5 | Restart returns to the intended exercise | Save progress without revealing unused solutions. | Reopen a practice session and confirm the current attempt and remaining hints. |

### 44.5 Variation workspace

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | I want to compare two sidelines and send the annotated game to my coach. | Create a nested variation, annotate both branches, export PGN and reopen. Match positions, branch structure, comments and game result. |
| 2 | If the opening check passes | Give two variations at the same move different comments. | Reopen and verify each annotation stays on its branch. |
| 2 | If comments follow the wrong variation | Keep each annotation tied to its branch position. | Export two sibling moves with distinct comments and reopen the game. |
| 3 | Sibling comments stay with their variations | Promote a sideline to the main continuation. | Compare the branch structure without losing its sibling. |
| 4 | A promoted line retains its alternatives | Keep evaluation marks distinct from move text. | Export and parse notation independently. |
| 5 | Evaluation marks survive interchange | Round-trip a nested study from a nonstandard start. | Compare FEN, positions, comments and variation order. |

## 45. Pinball table construction kit

A designer builds desktop pinball tables and tunes shots through repeatable playbacks.

**Engineering depth.** Fast collision detection, moving flippers, gameplay events, and deterministic replay meet at millisecond boundaries.

**Milestones** — [First table](#451-first-table) · [Playfield editor](#452-playfield-editor) · [Flipper feel](#453-flipper-feel) · [Targets and multiball](#454-targets-and-multiball) · [Rules and sharing](#455-rules-and-sharing)

### 45.1 First table

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Let me build a table where the ball rolls, hits a bumper, and returns predictably. | Drop a ball onto a symmetric fixture. Compare mirrored trajectories and check collisions at low and high speed. |
| 2 | If the opening check passes | Show me where the first bumper contact occurs. | Drop the ball at a marked offset and compare the contact point with the visible edge. |
| 2 | If the mirrored drop veers to one side | Help me see the contact normal on each bumper hit. | Mirror the launch and compare first-contact position and outgoing velocity. |
| 3 | The two drops give comparable contacts | Let me change the table slope and try the same drop. | Compare time to a downstream gate with both slopes. |
| 4 | The slope changes travel time predictably | Help me hear one hit per real impact. | Separate a resting contact from three distinct bounces and count sound events. |
| 5 | One impact produces one hit event | Save this little test table. | Reopen, drop from the same point and compare the ball’s first three rebounds. |

### 45.2 Playfield editor

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | I want to sketch a table, try a shot, and get straight back to shaping it. | Draw two rails and a bumper, enter play, and return to the same editor view. Move one rail, play-test its new boundary, and verify the editor camera and selection survive the round trip. |
| 2 | If the opening check passes | Move a rail without a hidden collision edge staying behind. | Roll a ball through the old position and into the new one. |
| 2 | If the drawing and collision rail disagree | Show the playable outline over the editor geometry. | Roll a slow ball along both the old and new positions of a moved rail. |
| 3 | The visible rail matches its collision surface | Let me mirror a lane around the centerline. | Compare rail endpoints and travel paths for symmetric launches. |
| 4 | Mirrored lanes give symmetric paths | Snap close endpoints while leaving an intentional gap open. | Test a joined corner and a ball-width passage. |
| 5 | Snapped joints and intentional gaps behave differently | Undo an edit after a test shot. | Compare geometry before the edit and after undo and replay the original drop. |

### 45.3 Flipper feel

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Let me tune a shot without launching the ball from scratch every time. | Replay identical launch and flipper timings. Compare apex, contact count and whether a fast shot tunnels through a thin wall. |
| 2 | If the opening check passes | Let me replay the same feed into the flipper. | Check the incoming position and velocity match before each attempt. |
| 2 | If identical flipper inputs produce different shots | Pin the input to the same physics tick on both replays. | Compare incoming velocity, flipper angle at contact and shot apex. |
| 3 | Identical feeds reach the same contact state | Give me a slow-motion view of the instant the bat catches the ball. | Inspect contact frames and outgoing angle at the normal physics tick rate. |
| 4 | Slow motion reveals the impact clearly | I’d like a gentle tap to feel different from holding the button. | Compare timed input traces, flipper motion and shot apex. |
| 5 | Tap and hold produce distinguishable shots | Keep the tuned shot reproducible at different display refresh rates. | Replay at two render rates and compare physics events at the same ticks. |

### 45.4 Targets and multiball

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | I want a bank of targets to earn a second ball and make the table feel like a game. | Hit three targets in order and count balls released. Complete the bank once and confirm exactly one additional ball appears. |
| 2 | If the opening check passes | Show which target in the sequence is still missing. | Hit the first two out of order and inspect the rule and lights. |
| 2 | If the target bank releases an extra ball | Show the switch events behind each release. | Hold the final switch down and count rule completions and live balls. |
| 3 | The partial target sequence is visible | Make a held switch count once. | Hold then release and reenter a target and compare events. |
| 4 | A held switch advances the rule only once | Drain one of two balls without ending the whole turn. | Inspect live-ball count, player state and retained score. |
| 5 | One drained ball leaves the other in play | Reset a new game cleanly. | Check ball count, targets, lamps and score after a multiball round. |

### 45.5 Rules and sharing

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | I want someone else to play the same table and chase the same objectives. | Package a table with a three-target sequence and replay it elsewhere. Check scoring events, reset behavior and final ball state. |
| 2 | If the opening check passes | Bundle the table’s lights and sounds with its geometry. | Open the package from another directory and trigger each asset. |
| 2 | If the shared table scores differently | Tell me which rule or table revision the replay used. | Compare event order and score at the first differing target hit. |
| 3 | A relocated package finds its assets | Keep high scores scoped to a table revision. | Edit a rule and inspect how records from the earlier revision are labeled. |
| 4 | Scores are associated with the correct rules | Tell me when a replay belongs to a different layout. | Move a bumper and load the old replay against both revisions. |
| 5 | A mismatched table is identified on replay | Give someone a playable build and a reproducible challenge. | Replay a fixed launch in a clean profile and compare target events, score and final drain. |

## 46. Streamed voxel world engine

A player explores and edits a world larger than memory while changes survive unloading.

**Engineering depth.** Generation, meshing, lighting, collision, streaming, and persistence can disagree around chunk boundaries.

**Milestones** — [First landscape](#461-first-landscape) · [Tools and building](#462-tools-and-building) · [Streaming and light](#463-streaming-and-light) · [Fluids and block updates](#464-fluids-and-block-updates) · [Persistent edits](#465-persistent-edits)

### 46.1 First landscape

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Give me a world I can walk through and carve a tunnel into. | Carve across a chunk edge. Inspect both chunk meshes, collision inside the tunnel, and the view from each side. |
| 2 | If the opening check passes | Break and replace a block at a chunk corner. | Inspect all adjoining meshes and collision faces. |
| 2 | If a tunnel wall remains at the seam | Refresh the neighbor mesh as well as the edited chunk. | Cross the edited boundary both ways and compare visible and collision faces. |
| 3 | Editing a seam updates both sides | Keep the player above solid ground after an edit. | Remove support while stationary and inspect the next physics tick. |
| 4 | Removing support updates player collision | Make world coordinates visible when I cross zero. | Compare adjacent block IDs across positive and negative chunk indices. |
| 5 | Chunk positions remain clear across zero | Revisit a distant copy of the same terrain seed. | Compare untouched block samples with a fresh world. |

### 46.2 Tools and building

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | I want to shape a small shelter without changing the wrong side of a wall. | Aim at each face of a marked block and place an adjacent block. Check that placement changes only the cell adjacent to the selected face. |
| 2 | If the opening check passes | Make a reach limit predictable. | Attempt placements just inside and outside the configured range. |
| 2 | If a block lands behind the wall | Show the selected face normal and intended adjacent cell. | Place against each marked face and compare actual coordinates. |
| 3 | Reach matches the target distance | Fill a rectangular patch across chunks. | Compare expected volume and edited block count. |
| 4 | Filling across a seam edits the expected cells | Preview a large edit before I commit it. | Cancel and compare the affected chunks with their original hashes. |
| 5 | A cancelled preview leaves the world intact | Undo the shelter change while keeping an earlier tunnel. | Inspect both locations and their collision surfaces. |

### 46.3 Streaming and light

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Let me travel fast and come back without holes in the world or light leaking underground. | Cross the same boundary at two speeds and approach it from the opposite direction. Compare terrain, light and collisions after loading settles. |
| 2 | If the opening check passes | Show which chunks are still loading. | Move rapidly and compare the queue with actual visible holes. |
| 2 | If daylight persists after resealing a cave | Trace the light update across the chunk boundary. | Compare settled values before opening, while open and after resealing. |
| 3 | Near and far requests are distinguishable | Update light on both sides of a new opening. | Open and reseal a cross-chunk cave and inspect interior values. |
| 4 | Cross-chunk lighting settles correctly | Keep distant terrain from blocking nearby requests. | Teleport and observe near-chunk readiness. |
| 5 | Teleporting prioritizes the nearby terrain | Travel the same route twice. | Compare terrain and final light values after work settles. |

### 46.4 Fluids and block updates

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Make a small stream respond when I dig a channel. | Open a barrier between a contained pool and a lower chamber. Compare levels on both sides before opening the barrier and after the simulated flow settles. |
| 2 | If the opening check passes | Show where the next fluid update will go. | Step across a slope and inspect the propagation order. |
| 2 | If a stream stops at a chunk edge | Carry the pending fluid update into the neighboring chunk. | Compare a seam-spanning channel with an identical interior channel. |
| 3 | Fluid advances in the expected order | Keep fluid from crossing a sealed diagonal corner. | Inspect both cells after settling. |
| 4 | Sealed corners contain it | Continue updates across a chunk boundary. | Compare a seam-spanning channel with the same shape inside one chunk. |
| 5 | Cross-chunk flow matches the interior case | Pause and resume a flowing world. | Compare settled levels and pending updates with an uninterrupted run. |

### 46.5 Persistent edits

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | I want today’s excavation to survive a long trip and a restart. | Unload edited chunks, restart and revisit with the same seed. Verify saved edits, untouched terrain, and recovery from an interrupted save. |
| 2 | If the opening check passes | Store just the edits needed to reconstruct my world. | Compare a newly generated chunk and an edited neighbor after reload. |
| 2 | If an excavation resets after unloading | Show which edited chunks were actually written. | Reload from the same seed and compare changed and untouched sample blocks. |
| 3 | Generated and edited blocks reload correctly | Handle an older world-generator version explicitly. | Open a saved fixture with a changed generation rule and inspect its policy. |
| 4 | Generator version changes are handled explicitly | Protect the last complete state when saving is interrupted. | Stop a disposable save and verify coherent chunk contents. |
| 5 | An interrupted save remains recoverable | Revisit the shelter and stream after a restart. | Compare edited blocks, collision, lighting and pending fluid state. |

## 47. Watershed landscape simulator

A world builder sculpts terrain and explores where rainfall pools, spills, and cuts channels.

**Engineering depth.** Flow routing, numerical stability, erosion, boundary conditions, and conservation interact over many simulation steps.

**Milestones** — [Route a rainfall](#471-route-a-rainfall) · [Storm inputs and soils](#472-storm-inputs-and-soils) · [Basins and erosion](#473-basins-and-erosion) · [Gauges and catchments](#474-gauges-and-catchments) · [Compare landscapes](#475-compare-landscapes)

### 47.1 Route a rainfall

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Show me where a storm goes on a terrain I can edit. | Rain on an impermeable tilted plane. Check downhill flow and compare input volume with stored water plus outlet discharge. |
| 2 | If the opening check passes | Show me which edge drains each cell. | Use a uniform tilted plane and inspect flow direction. |
| 2 | If water disappears off the slope | Account for storage and discharge on each boundary. | Compare cumulative rainfall with stored and discharged volume on a closed/open edge pair. |
| 3 | Water flows downhill on the reference plane | Let me change one boundary from sealed to open. | Compare water retained and discharged. |
| 4 | The outlet follows its boundary condition | Track water that remains after the rain stops. | Reconcile input, storage and outflow. |
| 5 | The water budget closes after rainfall ends | Repeat a storm on the same initial terrain. | Compare the final depth map and outlet volume. |

### 47.2 Storm inputs and soils

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | I want a short cloudburst and a long drizzle to produce meaningfully different runs. | Compare two equal-volume rain schedules on a small basin. Check integrated rain volume agrees before comparing the runoff curves. |
| 2 | If the opening check passes | Paint rain onto just one patch. | Integrate input volume over the marked area. |
| 2 | If two equal-volume storms yield unexplained totals | Show how forcing was integrated over area and time. | Sum applied rainfall before comparing runoff and absorption. |
| 3 | Applied water matches the selected area | Give one soil a bounded infiltration rate. | Compare expected absorbed volume during a uniform shower. |
| 4 | Soil absorbs the intended amount | Show when saturated ground starts shedding water. | Fill the storage then inspect runoff onset. |
| 5 | Saturation produces measurable runoff | Replay a saved storm without repainting it. | Compare the time series and integrated input. |

### 47.3 Basins and erosion

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Let a pond fill and spill over its lowest rim, then show what changes downstream. | Use a bowl with a known notch and turn off erosion first. Verify the spill threshold, then enable erosion and track transported sediment. |
| 2 | If the opening check passes | Show the first spill at the notch. | Locate initial outlet flow relative to rim height. |
| 2 | If a pond spills below the notch | Trace the first connected path to the outlet. | Start below the known rim and inspect the first overflowing cell and water elevation. |
| 3 | Spilling starts at the notch | Keep a sediment budget alongside the water budget. | Compare eroded material, deposits and exported sediment. |
| 4 | Sediment is accounted for | Let me lock a patch of bedrock. | Erode around it and measure change inside and outside. |
| 5 | Protected bedrock resists erosion | Halve the time step and replay the basin. | Compare spill onset and total transported sediment. |

### 47.4 Gauges and catchments

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help me understand which part of a landscape feeds an outlet. | Place a gauge on each branch above their confluence. Send a distinct rainfall pulse into one branch and verify it reaches the expected gauge. |
| 2 | If the opening check passes | Plot both hydrographs on the same clock. | Compare a marked pulse arrival on each branch. |
| 2 | If two gauges disagree on elapsed time | Keep station metadata separate from the common simulation clock. | Track one marked pulse past both gauges and compare timestamps. |
| 3 | Both gauges use the same clock | Move a gauge downstream without losing its earlier readings. | Inspect location history and timestamp range. |
| 4 | A moved gauge retains its location history | Outline the contributing cells on a simple ridge. | Compare the selected catchment with a hand-labeled grid. |
| 5 | The catchment matches the simple ridge | Export readings for independent analysis. | Integrate discharge from the file and compare it with reported volume. |

### 47.5 Compare landscapes

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Let me replay the same storm before and after moving an embankment. | Run both scenarios from saved inputs. Compare outlet hydrographs, mass-balance error and repeatability at a smaller time step. |
| 2 | If the opening check passes | Clone the exact starting state before moving the embankment. | Check terrain and water fields agree outside the edited cells. |
| 2 | If rerunning the unchanged baseline gives another curve | Include its starting water field and rainfall schedule in the scenario. | Compare two untouched baseline hydrographs before testing the edit. |
| 3 | Both scenarios share an initial state | Show the first moment two scenarios diverge. | Compare runoff and storage at successive times. |
| 4 | The first divergence is identifiable | Separate numerical drift from a changed outlet response. | Repeat both scenarios at finer resolution. |
| 5 | A resolution check separates solver error from the intervention | Package the comparison for another user. | Reopen and compare forcing, boundary settings and outlet curves. |

## 48. Scientific volume viewer

A researcher explores large 3D image stacks, measures structures, and revisits annotated regions.

**Engineering depth.** Out-of-core data, anisotropic spacing, reslicing, level of detail, and annotation coordinates require one physical reference frame.

**Milestones** — [Orthogonal slices](#481-orthogonal-slices) · [Intensity and channels](#482-intensity-and-channels) · [Large-volume navigation](#483-large-volume-navigation) · [Region labeling](#484-region-labeling) · [Measured annotations](#485-measured-annotations)

### 48.1 Orthogonal slices

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help me locate the same feature in three views of a volume. | Load a synthetic sphere with known center and unequal voxel spacing. Crosshair the center and measure its physical diameter on each axis. |
| 2 | If the opening check passes | Link the three crosshairs to one physical location. | Inspect center coordinates after changing each view. |
| 2 | If the three crosshairs disagree | Show the physical coordinate behind each displayed slice. | Center on a known voxel in an anisotropic volume and compare all three planes. |
| 3 | The crosshairs agree in physical space | Handle unequal voxel spacing on the ruler. | Measure a known physical length along all axes. |
| 4 | The ruler accounts for anisotropy | Tell me which way each slice is facing. | Inspect asymmetric left/right markers after reorientation. |
| 5 | Orientation labels identify the asymmetric landmarks | Reopen the same spot in the volume. | Compare world coordinates and orientation. |

### 48.2 Intensity and channels

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | I want to see weak structures without losing track of what the underlying voxels contain. | Load a synthetic two-channel volume with overlapping bright cubes. Sample overlap and single-channel regions and verify channel intensities stay independently identifiable. |
| 2 | If the opening check passes | Adjust the window on one channel only. | Compare numeric samples and display values in both. |
| 2 | If changing one channel alters another’s measurement | Keep display mapping separate from raw voxel values. | Inspect both channels at an overlap voxel before and after adjustment. |
| 3 | Windowing affects only the selected channel | Change the blend order at a known overlap. | Inspect the composite pixel under the selected blending rule. |
| 4 | Blend order gives a predictable pixel | Display clipped intensities explicitly. | Use a known ramp and identify values above the viewing window. |
| 5 | Display clipping is visible separately from the stored values | Save the channel view as a preset. | Apply to a second matching volume and inspect window and color assignments. |

### 48.3 Large-volume navigation

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | I want to zoom from the full specimen into a tiny region without losing my place. | Load a tiled pyramid larger than the configured memory budget. Compare landmarks between levels and inspect cache behavior on a repeat visit. |
| 2 | If the opening check passes | Show when a coarse tile is standing in for detail. | Pause zoom at a landmark and inspect the loaded resolution. |
| 2 | If a landmark jumps while detail loads | Align both pyramid levels to the same physical origin. | Pause at a marked corner and compare its position across the tile swap. |
| 3 | Preview resolution is explicit | Keep the crosshair steady when finer tiles arrive. | Compare physical coordinates before and after replacement. |
| 4 | Landmarks stay fixed when fine tiles arrive | Recover from a missing tile without showing old data. | Remove one tile in a fixture and revisit the region. |
| 5 | Missing tiles are recognizable | Repeat a navigation path under a tight cache limit. | Measure peak cache use and compare final landmark positions. |

### 48.4 Region labeling

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help me outline two nearby structures and keep the labels separate. | Paint two disjoint objects in a known binary phantom. Compare each label’s voxel count with its known object and inspect the gap between them. |
| 2 | If the opening check passes | Brush through multiple slices in physical units. | Compare the footprint on anisotropic axes. |
| 2 | If painted volume changes with the viewing axis | Define the brush footprint in physical coordinates. | Paint a known region on unequal-spacing axes and compare its physical dimensions. |
| 3 | The brush has the intended physical footprint | Undo a stroke that touches both labels. | Count labeled voxels before and after undo. |
| 4 | Undo restores both labels | Report label volumes with spacing accounted for. | Multiply voxel counts by physical voxel volume and compare. |
| 5 | Volume agrees with voxel count and spacing | Export the label map against the original grid. | Reopen both and inspect corner and center alignment. |

### 48.5 Measured annotations

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Let me save a region and hand its measurements to another researcher. | Annotate a synthetic cuboid, crop the dataset and reopen annotations in the registered frame. Compare physical bounds and volume with analytical values. |
| 2 | If the opening check passes | Give each measurement its coordinate frame. | Reopen a rotated copy and check a known landmark. |
| 2 | If a crop shifts saved measurements | Carry the crop’s physical offset into the annotation frame. | Compare the cuboid’s world bounds before and after cropping. |
| 3 | Measurement frames are explicit | Keep an annotation linked after changing display resolution. | Switch pyramid levels and compare physical bounds. |
| 4 | Changing zoom leaves physical bounds fixed | Surface a mismatch when a teammate opens the wrong dataset. | Try the same filename with different dimensions and origin. |
| 5 | A mismatched dataset is identified | Round-trip a cuboid and its units. | Compare bounds, volume and labeled axes in an independent reader. |

## 49. Finite-element heat solver

An engineer explores heat transfer in solids and checks whether a finer mesh changes the answer.

**Engineering depth.** Assembly, sparse solvers, boundary conditions, transient integration, and convergence analysis must work together.

**Milestones** — [Steady conduction](#491-steady-conduction) · [Mesh and boundaries](#492-mesh-and-boundaries) · [Transient response](#493-transient-response) · [Flux and solver diagnostics](#494-flux-and-solver-diagnostics) · [Materials and mesh](#495-materials-and-mesh)

### 49.1 Steady conduction

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Show me the temperature through a bar held at two different end temperatures. | Solve a homogeneous 1D bar with fixed ends and no internal heating. Compare its midpoint and full profile with the exact linear solution. |
| 2 | If the opening check passes | Show temperature along a line rather than just a color map. | Compare probe values at quarter, half and three-quarter bar length. |
| 2 | If the steady bar’s midpoint is wrong | Trace the two fixed boundaries and the units used in the solve. | Compare the full nodal profile with linear interpolation between the end values. |
| 3 | The steady line profile matches the reference | Let me swap the hot and cold ends. | Check the reflected profile and unchanged gradient magnitude. |
| 4 | Reversing the ends reverses the profile | Report a missing boundary condition clearly. | Remove the reference conditions and inspect the diagnostic. |
| 5 | Missing boundary conditions are diagnosed | Recreate the calculation from its input file. | Compare nodal values and units. |

### 49.2 Mesh and boundaries

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | I want to know exactly where my material and boundary conditions have been applied. | Mesh a rectangle with named hot, cold and insulated edges. Check assigned edge lengths and temperatures and confirm the fourth edge’s intended condition. |
| 2 | If the opening check passes | Inspect which nodes belong to one boundary. | Compare corner membership and named edge lengths. |
| 2 | If refinement drops a hot boundary | Transfer boundary tags to the new boundary elements. | Compare tagged lengths and constrained node coordinates before and after refinement. |
| 3 | Tagged nodes match the named edge | Refine just one side of the mesh. | Check boundary coverage and element quality after refinement. |
| 4 | Refinement preserves the boundary | Catch contradictory fixed temperatures. | Assign two values at the same constrained node and inspect the message. |
| 5 | Conflicting constraints are identifiable | Reopen the tagged mesh. | Compare node groups, units and material regions. |

### 49.3 Transient response

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | I want to see what happens just after one end heats up. | Step the boundary temperature, record interior probes and repeat at half the time step. Check convergence and energy balance under the chosen model. |
| 2 | If the opening check passes | Plot temperatures at two interior probes. | Compare the order and timing of their responses. |
| 2 | If a finer time step changes the curve drastically | Compare solutions at identical physical times. | Sample the same probes at matched times over successive step halvings. |
| 3 | The two probes respond as expected | Refine the time step around a boundary change. | Inspect convergence at matched physical times. |
| 4 | Estimates settle at matched physical times | Let me use a heat pulse rather than a permanent step. | Compare energy added during and after the pulse. |
| 5 | The heat pulse has the intended duration | Resume a transient run at a saved time. | Compare the subsequent probe curves with continuous integration. |

### 49.4 Flux and solver diagnostics

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help me distinguish a meaningful heat flow from a bad solve. | Inspect flux through the ends of a uniform steady bar. Compare integrated end fluxes on a steady bar against each other with outward normals. |
| 2 | If the opening check passes | Integrate heat flow across an entire named edge. | Compare with conductivity times area times gradient. |
| 2 | If heat flow appears to leave both ends of a steady bar | Show the normal direction and sign at each edge. | Verify the two signed integrated end fluxes cancel within tolerance. |
| 3 | Integrated edge flux matches the reference | Reverse the boundary normals in the display. | Verify reported sign changes while magnitudes agree. |
| 4 | The sign convention is clear | Show a residual that tells me when iteration stalled. | Limit solver iterations and inspect residual history. |
| 5 | A stalled solve exposes its residual | Compare two solver tolerances. | Check temperature and flux differences against the recorded residuals. |

### 49.5 Materials and mesh

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help me decide whether this apparent hot spot is real or a coarse-mesh artifact. | Join two materials with known conductivities. Compare interface temperature, continuity of heat flux, and convergence under mesh refinement. |
| 2 | If the opening check passes | Refine near the material interface only. | Compare interface temperature across successive meshes. |
| 2 | If interface flux changes sign unexpectedly | Inspect the material assignment and normal on both sides. | Compare signed flux using a common direction with the two-material reference. |
| 3 | The interface estimate converges | Keep conductivity labels attached when remeshing. | Inspect both sides of the interface after refinement. |
| 4 | Material tags stay on the right side | Show a convergence table at the same physical probe. | Compare samples at matched coordinates, independent of node IDs. |
| 5 | Probe measurements use identical physical positions | Export an independently checkable result. | Recompute the two-material steady flux from lengths and conductivities. |

## 50. Robot simulation and replay workbench

A robotics developer tests a simulated warehouse rover and inspects the moment a controller makes a wrong turn.

**Engineering depth.** Sensor models, wheel dynamics, coordinate frames, asynchronous clocks, and replay determinism shape the result.

**Milestones** — [Motion and sensors](#501-motion-and-sensors) · [Maps and coordinate frames](#502-maps-and-coordinate-frames) · [Different clocks](#503-different-clocks) · [Scenario authoring](#504-scenario-authoring) · [Repeat a failure](#505-repeat-a-failure)

### 50.1 Motion and sensors

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Let me drive a virtual two-wheel rover past a wall and see what its sensors think happened. | Drive a straight segment then rotate in place. Compare ideal pose, wheel distances and simulated range with known scene geometry. |
| 2 | If the opening check passes | Let me drive one repeatable straight segment. | Compare ideal displacement to wheel travel. |
| 2 | If a straight command rotates the rover | Show each wheel’s sign, travel and unit conversion. | Run equal wheel distances and compare heading and center displacement. |
| 3 | Straight travel matches wheel distances | Turn in place and inspect both wheel signs. | Verify heading change and near-zero center translation. |
| 4 | Turning in place leaves the center fixed | Show the range ray that produced a reading. | Compare its endpoint with a wall at a known pose. |
| 5 | The range endpoint matches scene geometry | Reset and replay the same command sequence. | Compare pose and ideal sensor samples at fixed ticks. |

### 50.2 Maps and coordinate frames

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help me tell whether a strange reading comes from the map or the sensor placement. | Mount a range sensor at a known offset on a simulated rover. Compare the ray origin and wall intersection with a hand-calculated pose and mounting offset. |
| 2 | If the opening check passes | Draw the sensor axes alongside the rover axes. | Compare orientation at a 90-degree rover heading. |
| 2 | If the range ray points away from the wall | Trace the sensor-to-rover and rover-to-map transforms. | Check the ray at zero heading and again after a quarter turn. |
| 3 | Both frame orientations are clear | Move the sensor forward without moving the rover. | Measure the expected change in wall distance. |
| 4 | Moving the sensor changes the range predictably | Flag a sensor attached to a missing frame. | Break the frame reference and inspect its diagnostic. |
| 5 | A broken frame chain is identified | Save and reload the calibration. | Compare composed transforms and the known wall reading. |

### 50.3 Different clocks

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | My controller and sensor tick at different rates. Help me understand the lag. | Simulate a 20 Hz sensor and 50 Hz controller. Inspect timestamps, sample age and behavior when one sample arrives late. |
| 2 | If the opening check passes | Show sample time and delivery time separately. | Delay one sample and inspect both timestamps. |
| 2 | If a controller uses a reading from the future | Expose capture time, arrival time and update time together. | Delay a known sample and verify which update first consumes it. |
| 3 | Capture and arrival timestamps are distinct | Tell me which measurement each control action used. | Trace a 50 Hz update to the last available 20 Hz sample. |
| 4 | Actions use the latest available measurement | Try dropping a sample entirely. | Inspect sample age and the controller’s declared fallback. |
| 5 | A dropped sample exposes the fallback behavior | Replay the mixed-clock run with a different rendering rate. | Compare simulated timestamps and control outputs. |

### 50.4 Scenario authoring

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | I want to rehearse a repeatable obstacle encounter in a virtual warehouse. | Place a moving box on a timed path across the rover’s route. Replay twice and compare box and rover poses at the specified crossing time. |
| 2 | If the opening check passes | Scrub the scene to just before the crossing. | Compare rover and box poses against their recorded paths. |
| 2 | If the obstacle appears at a different time on replay | Use scenario time for the moving box’s trajectory. | Compare its pose at the same simulated timestamps across two render rates. |
| 3 | The encounter scrubs to the intended time | Vary one obstacle parameter without editing the base scenario. | Compare both setups and their first differing event. |
| 4 | A variant changes only one parameter | Make a contact easy to inspect. | Step through the contact and compare geometry and event time. |
| 5 | The contact can be inspected at its precise time | Share the scenario with its random seed. | Reopen elsewhere and compare obstacle poses and sensor samples. |

### 50.5 Repeat a failure

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | I want to replay the same wrong turn after I change the controller. | Save a seeded scenario and input log. Repeat the original controller run, compare state checkpoints, then run the revision and locate the first divergence. |
| 2 | If the opening check passes | Record the exact inputs around the wrong turn. | Match a selected controller update with its commands and sensor timestamps. |
| 2 | If the old controller cannot reproduce its own failure | Identify the first mismatching input or state after the checkpoint. | Replay the unchanged controller and compare pose, timing and sensor sequence before testing a revision. |
| 3 | The relevant inputs are identifiable | Compare two controller revisions from the same checkpoint. | Inspect both states immediately before and after divergence. |
| 4 | Both controllers start at the same checkpoint | Warn me if the replay references a different map. | Change a landmark and inspect compatibility reporting. |
| 5 | Replays detect the wrong map revision | Package a short reproducible incident. | Replay the minimal interval from its checkpoint and compare final pose and event sequence. |
