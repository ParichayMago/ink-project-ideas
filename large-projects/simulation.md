# Simulation, games, and scientific software

[Browse all 50 projects](README.md)

## 41. Railway timetable simulator

A timetable designer explores how a small delay spreads through a network of trains and platforms.

**Engineering depth.** Track occupancy, scheduling constraints, event ordering, and competing recovery choices interact across a whole service day.

| Milestone | Example opening prompt | What to check after the response |
| --- | --- | --- |
| 1. Single line | Let me schedule two trains over a line with one passing loop. | Verify each run time from the fixture and check that two opposing trains never occupy the same exclusive block. |
| 2. Junction conflicts | Show me where a delayed train makes another service wait. | Add a junction and a five-minute delay. Identify the first conflict, the affected connection, and the priority rule that resolved it. |
| 3. Compare recovery plans | I want to try holding a connection and see who gains or loses. | Replay the same initial delay under two policies. Check passenger connections, platform conflicts and reproducibility for each timeline. |

## 42. Factory automation sandbox

A player designs factories whose belts, buffers, and machines continue working as the world grows.

**Engineering depth.** Throughput, backpressure, event ordering, save compatibility, and simulation speed make a small prototype easy to outgrow.

| Milestone | Example opening prompt | What to check after the response |
| --- | --- | --- |
| 1. Material flow | Let me build a little line where I can see exactly where the parts go. | Feed ten parts into a converter with a known recipe. Count input, buffer, output and material consumed by the recipe. |
| 2. Bottlenecks | My line stalls when one output fills. Help me see what is backed up. | Block one branch of a splitter, let a buffer fill, unblock it, and verify conservation and the stated scheduling behavior. |
| 3. Persistent large factory | I want to leave a busy factory and come back to the same world. | Save with items in transit. Replay a fixed number of ticks after reload and compare machine states, item counts, and throughput with an uninterrupted run. |

## 43. Desktop planetarium

An observer explores the sky from a selected place and time and plans a night of viewing.

**Engineering depth.** Coordinate transforms, time standards, star catalogs, projection distortion, and moving objects all affect pointing accuracy.

| Milestone | Example opening prompt | What to check after the response |
| --- | --- | --- |
| 1. Local sky | Show me what is above the horizon from my observing spot. | Use a synthetic object on the celestial equator viewed from the equator at transit. Verify it reaches the zenith and follows the expected orientation around transit. |
| 2. Time and motion | Let me scrub a night and see when a target clears a hill. | Use a fixed artificial horizon profile. Compare the crossing time with a finer-step calculation and verify changing display timezone leaves the physical instant unchanged. |
| 3. Finder charts | Give me printable charts I can match to what I see through the eyepiece. | Check a known star triangle under mirrored and upright orientations. Compare field angle, angular separations, and chart orientation after reopening. |

## 44. Chess engine and analysis board

A club player can explore variations, analyze a position, and return to any branch of a game.

**Engineering depth.** Legal move generation, repetition state, search, transposition caching, and variation navigation build separate layers of correctness.

| Milestone | Example opening prompt | What to check after the response |
| --- | --- | --- |
| 1. Rules and history | Let me play and rewind a game where special moves actually matter. | From the initial position count 20 legal moves and 400 two-ply continuations. Add castling-through-check, en passant and promotion fixtures. |
| 2. Search and analysis | Explain a promising line and keep the board responsive while thinking. | Use a forced mate-in-one and a stalemate. Check the score and line, then cancel analysis and verify the board’s move history stays intact. |
| 3. Variation workspace | I want to compare two sidelines and send the annotated game to my coach. | Create a nested variation, annotate both branches, export PGN and reopen. Match positions, branch structure, comments and game result. |

## 45. Pinball table construction kit

A designer builds desktop pinball tables and tunes shots through repeatable playbacks.

**Engineering depth.** Fast collision detection, moving flippers, gameplay events, and deterministic replay meet at millisecond boundaries.

| Milestone | Example opening prompt | What to check after the response |
| --- | --- | --- |
| 1. First table | Let me build a table where the ball rolls, hits a bumper, and returns predictably. | Drop a ball onto a symmetric fixture. Compare mirrored trajectories and check collisions at low and high speed. |
| 2. Flipper feel | Let me tune a shot without launching the ball from scratch every time. | Replay identical launch and flipper timings. Compare apex, contact count and whether a fast shot tunnels through a thin wall. |
| 3. Rules and sharing | I want someone else to play the same table and chase the same objectives. | Package a table with a three-target sequence and replay it elsewhere. Check scoring events, reset behavior and final ball state. |

## 46. Streamed voxel world engine

A player explores and edits a world larger than memory while changes survive unloading.

**Engineering depth.** Generation, meshing, lighting, collision, streaming, and persistence can disagree around chunk boundaries.

| Milestone | Example opening prompt | What to check after the response |
| --- | --- | --- |
| 1. First landscape | Give me a world I can walk through and carve a tunnel into. | Carve across a chunk edge. Inspect both chunk meshes, collision inside the tunnel, and the view from each side. |
| 2. Streaming and light | Let me travel fast and come back without holes in the world or light leaking underground. | Cross the same boundary at two speeds and approach it from the opposite direction. Compare terrain, light and collisions after loading settles. |
| 3. Persistent edits | I want today’s excavation to survive a long trip and a restart. | Unload edited chunks, restart and revisit with the same seed. Verify saved edits, untouched terrain, and recovery from an interrupted save. |

## 47. Watershed landscape simulator

A world builder sculpts terrain and explores where rainfall pools, spills, and cuts channels.

**Engineering depth.** Flow routing, numerical stability, erosion, boundary conditions, and conservation interact over many simulation steps.

| Milestone | Example opening prompt | What to check after the response |
| --- | --- | --- |
| 1. Route a rainfall | Show me where a storm goes on a terrain I can edit. | Rain on an impermeable tilted plane. Check downhill flow and compare input volume with stored water plus outlet discharge. |
| 2. Basins and erosion | Let a pond fill and spill over its lowest rim, then show what changes downstream. | Use a bowl with a known notch and turn off erosion first. Verify the spill threshold, then enable erosion and track transported sediment. |
| 3. Compare landscapes | Let me replay the same storm before and after moving an embankment. | Run both scenarios from saved inputs. Compare outlet hydrographs, mass-balance error and repeatability at a smaller time step. |

## 48. Scientific volume viewer

A researcher explores large 3D image stacks, measures structures, and revisits annotated regions.

**Engineering depth.** Out-of-core data, anisotropic spacing, reslicing, level of detail, and annotation coordinates require one physical reference frame.

| Milestone | Example opening prompt | What to check after the response |
| --- | --- | --- |
| 1. Orthogonal slices | Help me locate the same feature in three views of a volume. | Load a synthetic sphere with known center and unequal voxel spacing. Crosshair the center and measure its physical diameter on each axis. |
| 2. Large-volume navigation | I want to zoom from the full specimen into a tiny region without losing my place. | Load a tiled pyramid larger than the configured memory budget. Compare landmarks between levels and inspect cache behavior on a repeat visit. |
| 3. Measured annotations | Let me save a region and hand its measurements to another researcher. | Annotate a synthetic cuboid, crop the dataset and reopen annotations in the registered frame. Compare physical bounds and volume with analytical values. |

## 49. Finite-element heat solver

An engineer explores heat transfer in solids and checks whether a finer mesh changes the answer.

**Engineering depth.** Assembly, sparse solvers, boundary conditions, transient integration, and convergence analysis must work together.

| Milestone | Example opening prompt | What to check after the response |
| --- | --- | --- |
| 1. Steady conduction | Show me the temperature through a bar held at two different end temperatures. | Solve a homogeneous 1D bar with fixed ends and no internal heating. Compare its midpoint and full profile with the exact linear solution. |
| 2. Transient response | I want to see what happens just after one end heats up. | Step the boundary temperature, record interior probes and repeat at half the time step. Check convergence and energy balance under the chosen model. |
| 3. Materials and mesh | Help me decide whether this apparent hot spot is real or a coarse-mesh artifact. | Join two materials with known conductivities. Compare interface temperature, continuity of heat flux, and convergence under mesh refinement. |

## 50. Robot simulation and replay workbench

A robotics developer tests a simulated warehouse rover and inspects the moment a controller makes a wrong turn.

**Engineering depth.** Sensor models, wheel dynamics, coordinate frames, asynchronous clocks, and replay determinism shape the result.

| Milestone | Example opening prompt | What to check after the response |
| --- | --- | --- |
| 1. Motion and sensors | Let me drive a virtual two-wheel rover past a wall and see what its sensors think happened. | Drive a straight segment then rotate in place. Compare ideal pose, wheel distances and simulated range with known scene geometry. |
| 2. Different clocks | My controller and sensor tick at different rates. Help me understand the lag. | Simulate a 20 Hz sensor and 50 Hz controller. Inspect timestamps, sample age and behavior when one sample arrives late. |
| 3. Repeat a failure | I want to replay the same wrong turn after I change the controller. | Save a seeded scenario and input log. Repeat the original controller run, compare state checkpoints, then run the revision and locate the first divergence. |
