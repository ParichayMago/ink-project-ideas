# 50 long-horizon software projects

Each idea describes a mature non-web product of the kind a solo developer could spend months or years building without AI. Each project has **10 milestones on one evolving codebase**. Plan one Fable session per milestone, with **10 proposed turns in each session**. That gives you 100 turns per project and 5,000 across the collection. Open a project below to jump to any of its ten milestones.

## Using a milestone

Start with the open-ended request in turn one. It describes what someone wants to do and leaves the implementation choices open. Try the check beside it on the actual build. Before the next turn, write down the input you tried, what happened and what you want to change.

Read **When to use it** before picking a follow-up. Turns two and seven each offer two alternatives for the same turn. Use the extension when you see its stated result. If your check exposes a problem, take the repair branch and rerun the failed check. If it passes after the repair, try the next variation before assuming its outcome. A different bug, an awkward interaction or a change of taste can supply a better next prompt. Spend the turn on that observation and move a planned extension later.

For example, in [PCB footprints and libraries](design-engineering.md#132-footprints-and-libraries), widen one pad in a library copy and inspect the preview. If only that pad lights up, try updating one of two placed connectors and check that the other keeps its original footprint. If several pads light up, use the next turn to trace that discrepancy. Once the single-instance update works, rotate the updated connector and check its pad-to-net assignments.

Turn ten has a final check as well. Use its result to decide whether the milestone is ready to save or which issue needs attention before the next session.

These are AI-authored planning examples. For human-authored Ink collection, the contractor writes the actual prompts from firsthand observations. Follow the [session and saving instructions](../README.md#run-a-milestone) between milestones.

[Return to the main catalog](../README.md)

## Media creation and playback

| # | Project | Who would use it and why |
| --- | --- | --- |
| 1 | [Archival media player](media.md#1-archival-media-player) | A film archivist can watch restored footage, change soundtracks, and resume at the same frame. |
| 2 | [Nonlinear video editor](media.md#2-nonlinear-video-editor) | A documentary editor cuts proxies on a laptop and finishes against camera originals. |
| 3 | [Digital audio workstation](media.md#3-digital-audio-workstation) | A musician records, edits, automates, and mixes a multitrack session. |
| 4 | [Sample instrument builder](media.md#4-sample-instrument-builder) | A sound designer turns recorded notes into a playable instrument with expressive transitions. |
| 5 | [Music notation and engraving studio](media.md#5-music-notation-and-engraving-studio) | A composer edits a conductor’s score and produces readable individual parts. |
| 6 | [Node-based image compositor](media.md#6-node-based-image-compositor) | A compositor builds reusable shot graphs for keys, masks, color transforms, and animation. |
| 7 | [RAW photo developer](media.md#7-raw-photo-developer) | A photographer develops camera negatives into consistent prints or digital exports. |
| 8 | [Hand-drawn animation studio](media.md#8-hand-drawn-animation-studio) | An animator manages drawings, exposure sheets, camera moves, and sound in a single shot. |
| 9 | [Subtitle and dubbing workstation](media.md#9-subtitle-and-dubbing-workstation) | A localization editor times dialogue, subtitles, and alternate voice takes against a locked picture. |
| 10 | [Live video production switcher](media.md#10-live-video-production-switcher) | A small production crew previews sources, cuts a live program, and records it with synchronized audio. |

## Design, CAD, and fabrication

| # | Project | Who would use it and why |
| --- | --- | --- |
| 11 | [Parametric solid modeler](design-engineering.md#11-parametric-solid-modeler) | A designer edits dimensions and rebuilds a part with its feature history intact. |
| 12 | [Filament 3D-print slicer](design-engineering.md#12-filament-3d-print-slicer) | A maker turns solid models into inspectable, layer-by-layer toolpaths. |
| 13 | [PCB layout editor](design-engineering.md#13-pcb-layout-editor) | An electronics designer places parts, routes nets, and hands off manufacturing files. |
| 14 | [Analog circuit simulator](design-engineering.md#14-analog-circuit-simulator) | A student draws low-voltage circuits and compares their behavior over time and frequency. |
| 15 | [Digital logic simulator and waveform viewer](design-engineering.md#15-digital-logic-simulator-and-waveform-viewer) | A student builds clocked circuits and traces a wrong output back through logic. |
| 16 | [Digital sculpting studio](design-engineering.md#16-digital-sculpting-studio) | A sculptor shapes dense meshes using pressure-sensitive brushes and local refinements. |
| 17 | [Garment pattern CAD](design-engineering.md#17-garment-pattern-cad) | A pattern maker drafts, grades, and tiles sewing patterns for different sizes. |
| 18 | [Linkage design simulator](design-engineering.md#18-linkage-design-simulator) | A mechanism designer explores how planar linkages move, lock, and trace paths. |
| 19 | [Offline GIS and map composer](design-engineering.md#19-offline-gis-and-map-composer) | A cartographer combines local datasets into maps with defensible distances and print layouts. |
| 20 | [Building information modeler](design-engineering.md#20-building-information-modeler) | An architect maintains a small building model whose plans, sections, and schedules update together. |

## Documents, publishing, and knowledge tools

| # | Project | Who would use it and why |
| --- | --- | --- |
| 21 | [Reflowable ebook reader](documents.md#21-reflowable-ebook-reader) | A reader can change type size, follow footnotes, and keep annotations across editions and devices. |
| 22 | [Desktop publishing suite](documents.md#22-desktop-publishing-suite) | A magazine designer lays out long, illustrated issues across linked pages and prepares print-ready files. |
| 23 | [Variable typeface editor](documents.md#23-variable-typeface-editor) | A type designer draws compatible masters, builds variable fonts, and inspects real text. |
| 24 | [Spreadsheet calculation engine](documents.md#24-spreadsheet-calculation-engine) | An analyst edits large workbooks and traces the impact of a single formula change. |
| 25 | [Paginated word processor](documents.md#25-paginated-word-processor) | An editor revises book-length manuscripts with tracked changes, footnotes, and cross-references. |
| 26 | [PDF renderer and annotation editor](documents.md#26-pdf-renderer-and-annotation-editor) | A reviewer opens complex drawings, marks them up, and exchanges revisions with other readers. |
| 27 | [Local full-text search engine](documents.md#27-local-full-text-search-engine) | A researcher indexes a large offline library and can jump from a hit to its original passage. |
| 28 | [Translation workbench](documents.md#28-translation-workbench) | A translator revises long manuals while preserving formatting tags, terminology, and approved translations. |
| 29 | [Diagram editor with automatic layout](documents.md#29-diagram-editor-with-automatic-layout) | An engineer maintains large diagrams whose labels and manually positioned regions survive automatic layout. |
| 30 | [Genealogy research database](documents.md#30-genealogy-research-database) | A family historian reconciles conflicting sources while preserving evidence for competing claims. |

## Systems and developer tools

| # | Project | Who would use it and why |
| --- | --- | --- |
| 31 | [Incremental build system](systems.md#31-incremental-build-system) | A developer rebuilds just the outputs affected by an edit and can explain each rebuild decision. |
| 32 | [Time-travel debugger for a toy runtime](systems.md#32-time-travel-debugger-for-a-toy-runtime) | A language developer can move backward through their own programs to find the write that changed a value. |
| 33 | [Audio DSP language and compiler](systems.md#33-audio-dsp-language-and-compiler) | An instrument developer writes signal-processing programs and hears changes while notes are playing. |
| 34 | [Embedded relational database](systems.md#34-embedded-relational-database) | An app developer embeds a transactional database in a local product and expects writes to survive crashes. |
| 35 | [Homebrew console emulator](systems.md#35-homebrew-console-emulator) | A game developer tests cartridges for a documented fictional console on a desktop. |
| 36 | [Syntax-aware merge workbench](systems.md#36-syntax-aware-merge-workbench) | A maintainer merges two branches even when code moved, symbols changed name, and formatting obscures the diff. |
| 37 | [Terminal emulator and multiplexer](systems.md#37-terminal-emulator-and-multiplexer) | A developer runs long terminal sessions and reattaches without losing layout or text semantics. |
| 38 | [Offline-first folder synchronization](systems.md#38-offline-first-folder-synchronization) | A small team edits local folders independently and reconciles them when devices reconnect. |
| 39 | [Heap profiler and memory explorer](systems.md#39-heap-profiler-and-memory-explorer) | A developer wants to distinguish memory retained by a cache from objects accidentally kept alive. |
| 40 | [Package dependency resolver](systems.md#40-package-dependency-resolver) | A language ecosystem maintainer resolves package versions, explains conflicts, and reproduces builds from lockfiles. |

## Simulation, games, and scientific software

| # | Project | Who would use it and why |
| --- | --- | --- |
| 41 | [Railway timetable simulator](simulation.md#41-railway-timetable-simulator) | A timetable designer explores how a small delay spreads through a network of trains and platforms. |
| 42 | [Factory automation sandbox](simulation.md#42-factory-automation-sandbox) | A player designs factories whose belts, buffers, and machines continue working as the world grows. |
| 43 | [Desktop planetarium](simulation.md#43-desktop-planetarium) | An observer explores the sky from a selected place and time and plans a night of viewing. |
| 44 | [Chess engine and analysis board](simulation.md#44-chess-engine-and-analysis-board) | A club player can explore variations, analyze a position, and return to any branch of a game. |
| 45 | [Pinball table construction kit](simulation.md#45-pinball-table-construction-kit) | A designer builds desktop pinball tables and tunes shots through repeatable playbacks. |
| 46 | [Streamed voxel world engine](simulation.md#46-streamed-voxel-world-engine) | A player explores and edits a world larger than memory while changes survive unloading. |
| 47 | [Watershed landscape simulator](simulation.md#47-watershed-landscape-simulator) | A world builder sculpts terrain and explores where rainfall pools, spills, and cuts channels. |
| 48 | [Scientific volume viewer](simulation.md#48-scientific-volume-viewer) | A researcher explores large 3D image stacks, measures structures, and revisits annotated regions. |
| 49 | [Finite-element heat solver](simulation.md#49-finite-element-heat-solver) | An engineer explores heat transfer in solids and checks whether a finer mesh changes the answer. |
| 50 | [Robot simulation and replay workbench](simulation.md#50-robot-simulation-and-replay-workbench) | A robotics developer tests a simulated warehouse rover and inspects the moment a controller makes a wrong turn. |
