# Simulation, games, and scientific software

[Browse all 50 projects](README.md) · [How to choose a follow-up](README.md#using-a-milestone)

## 41. Railway timetable simulator

A timetable designer explores how a small delay spreads through a network of trains and platforms.

**Engineering depth.** Track occupancy, scheduling constraints, event ordering, and competing recovery choices interact across a whole service day.

**Milestones** — [Single line](#411-single-line) · [Platforms and dwell](#412-platforms-and-dwell) · [Junction conflicts](#413-junction-conflicts) · [Rolling-stock diagrams](#414-rolling-stock-diagrams) · [Compare recovery plans](#415-compare-recovery-plans) · [Passenger demand](#416-passenger-demand) · [Engineering possessions](#417-engineering-possessions) · [Headways and signaling](#418-headways-and-signaling) · [Timetable optimization](#419-timetable-optimization) · [Operating-day calendars](#4110-operating-day-calendars)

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

### 41.6 Passenger demand

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help me see which passengers a timetable serves poorly. | Load a small origin-destination matrix. Boarded, waiting and arrived counts reconcile. |
| 2 | Boarded, waiting and arrived counts reconcile | Limit train capacity. | Overfill one train. Unboarded passengers remain on the platform. |
| 2 | If passengers vanish at a transfer | Show passenger state at each leg boundary. | Follow one labeled group through its full trip. |
| 3 | Unboarded passengers remain on the platform | Change transfer walking time. | Lengthen a connection. Only feasible itineraries remain. |
| 4 | Only feasible itineraries remain | Compare peak and off-peak demand. | Run equal service plans. Crowding changes with demand. |
| 5 | Crowding changes with demand | Export the journey ledger. | Reconcile total arrivals, unfinished journeys and demand. |

### 41.7 Engineering possessions

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help me run a modified timetable around a temporary track closure. | Close one block for a fixed window. Trains cannot enter during the closure. |
| 2 | Trains cannot enter during the closure | Allow a train already inside to clear. | Start the closure during occupancy. Its exit follows the declared policy. |
| 2 | If a train enters at the boundary | Show the closure interval convention. | Test arrivals just before, at and after the start. |
| 3 | Its exit follows the declared policy | Use a diversionary route. | Compare paths. The closed block is avoided. |
| 4 | The closed block is avoided | Restore normal running. | End the possession. Later services can use the block. |
| 5 | Later services can use the block | Produce a closure-day timetable. | Inspect affected paths, waits and platform assignments. |

### 41.8 Headways and signaling

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help me understand how closely successive services can follow on a line. | Schedule two trains approaching one occupied block. Entry respects the separation rule. |
| 2 | Entry respects the separation rule | Set different clear times per route. | Change one junction release. The following delay changes locally. |
| 2 | If headway looks right at departure but vanishes en route | Trace passage times per boundary. | Compare actual spacing at two successive blocks. |
| 3 | The following delay changes locally | Model a slower leading train. | Plot time-distance traces. Catches produce legitimate waits. |
| 4 | Catches produce legitimate waits | Inspect a simultaneous release and request. | Step the event queue. Resolution follows the stated ordering. |
| 5 | Resolution follows the stated ordering | Export the minimum-headway report. | Recompute the tightest interval from the event log. |

### 41.9 Timetable optimization

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help me adjust departures so fewer connections are missed. | Try alternatives for one departure. Every candidate has measurable delay and connection outcomes. |
| 2 | Every candidate has measurable delay and connection outcomes | Protect a fixed service. | Optimize around its departure. Its booked time stays fixed. |
| 2 | If a better score hides an impossible path | Show hard constraints separately from passenger costs. | Inspect block occupancy for the best-ranked plan. |
| 3 | Its booked time stays fixed | Value two transfers differently. | Change one weight. The ranking reflects the selected objective. |
| 4 | The ranking reflects the selected objective | Compare solutions with identical demand. | Replay each. Costs match their reported metrics. |
| 5 | Costs match their reported metrics | Save a proposed timetable separately. | Reopen the baseline and proposal and compare departures and constraints. |

### 41.10 Operating-day calendars

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | I need weekday and holiday services to stay straight across midnight. | Define a train departing before midnight. Its later calls keep the correct operating-day identity. |
| 2 | Its later calls keep the correct operating-day identity | Add a holiday exception. | Override one date. Ordinary weekdays retain their pattern. |
| 2 | If a late service appears twice | Show civil date and operating date together. | Inspect a call after midnight in consecutive day views. |
| 3 | Ordinary weekdays retain their pattern | Carry a delayed train into the next day. | Inspect the shared block. Next-day services see its actual occupancy. |
| 4 | Next-day services see its actual occupancy | Substitute rolling stock for a weekend service. | Compare diagrams. Weekday duties are intact. |
| 5 | Weekday duties are intact | Publish a three-day plan. | Check counts, dates and overnight vehicle continuity. |

## 42. Factory automation sandbox

A player designs factories whose belts, buffers, and machines continue working as the world grows.

**Engineering depth.** Throughput, backpressure, event ordering, save compatibility, and simulation speed make a small prototype easy to outgrow.

**Milestones** — [Material flow](#421-material-flow) · [Belts and junctions](#422-belts-and-junctions) · [Bottlenecks](#423-bottlenecks) · [Power distribution](#424-power-distribution) · [Persistent large factory](#425-persistent-large-factory) · [Recipe planning](#426-recipe-planning) · [Rail freight](#427-rail-freight) · [Circuit-controlled machinery](#428-circuit-controlled-machinery) · [Blueprint construction](#429-blueprint-construction) · [Production analytics](#4210-production-analytics)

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

### 42.6 Recipe planning

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help me work backward from a desired factory output. | Plan a two-step recipe chain. Required raw quantities match hand calculations. |
| 2 | Required raw quantities match hand calculations | Allow a by-product to satisfy another line. | Compare fresh input demand. Recovered material reduces it. |
| 2 | If shared ingredients get counted twice | Show demand and production at each recipe node. | Compare a diamond recipe graph with a handwritten ledger. |
| 3 | Recovered material reduces it | Choose between alternate recipes. | Change one preference. Quantities update downstream. |
| 4 | Quantities update downstream | Respect integer batch sizes. | Request an odd output count. Expected surplus is visible. |
| 5 | Expected surplus is visible | Build the plan in the simulation. | Compare predicted and observed output after complete batches. |

### 42.7 Rail freight

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help me move materials between distant parts of the factory. | Shuttle one labeled load between stations. Items leave the source and arrive once at the destination. |
| 2 | Items leave the source and arrive once at the destination | Wait for a minimum load. | Partially fill the train. Departure follows the configured condition. |
| 2 | If a train unloads the wrong item | Trace cargo slots and station filters. | Load two item types and inspect both destination buffers. |
| 3 | Departure follows the configured condition | Share a single-track section. | Run opposing trains. Only one holds the exclusive section. |
| 4 | Only one holds the exclusive section | Change a route mid-service. | Inspect the loaded train. Its cargo remains accounted for. |
| 5 | Its cargo remains accounted for | Save in transit and reload. | Compare cargo, position and next station against continuous play. |

### 42.8 Circuit-controlled machinery

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Let me switch production on and off from signals inside the factory. | Wire a stock sensor to a machine. Production stops at the chosen threshold. |
| 2 | Production stops at the chosen threshold | Keep the machine from chattering around its stock threshold. | Compare on and off thresholds. One fluctuation does not cause repeated toggles. |
| 2 | If the signal oscillates around the threshold | Show sampled value and update order. | Replay a small inventory crossing from both directions. |
| 3 | One fluctuation does not cause repeated toggles | Combine two conditions. | Change stocks independently. Truth values follow the selected rule. |
| 4 | Truth values follow the selected rule | Delay a signal by one tick. | Step the circuit. Downstream state changes at the intended time. |
| 5 | Downstream state changes at the intended time | Share a controller blueprint. | Place a copy and compare its response to the same input sequence. |

### 42.9 Blueprint construction

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | I want to stamp out a proven line without placing every machine again. | Copy a small line and place it elsewhere. Relative positions and connections match. |
| 2 | Relative positions and connections match | Customize one recipe on placement. | Edit a parameter. The template remains reusable. |
| 2 | If a copied belt sends items backward | Show template coordinates and orientation. | Rotate the same asymmetric blueprint through four placements. |
| 3 | The template remains reusable | Handle collisions with existing machinery. | Preview a blocked placement. Nothing changes until accepted. |
| 4 | Nothing changes until accepted | Track missing construction items. | Build with limited stock. Partial progress is explicit. |
| 5 | Partial progress is explicit | Export and reimport the blueprint. | Compare machine settings, routing and input/output rates. |

### 42.10 Production analytics

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help me tell whether a factory improvement really raised sustained output. | Measure a steady fixture over a fixed interval. Counted products match the output buffer change. |
| 2 | Counted products match the output buffer change | Compare two time windows. | Include a warmup interval. The selected interval is labeled. |
| 2 | If a graph confuses backlog with new production | Separate completed, delivered and stored items. | Drain an old buffer with production stopped. |
| 3 | The selected interval is labeled | Find the slowest stage by throughput. | Inspect a marked fixture. Its known limiting station is identified. |
| 4 | Its known limiting station is identified | Overlay an upgrade event. | Change one machine speed. The effect begins at the recorded tick. |
| 5 | The effect begins at the recorded tick | Export a reproducible comparison. | Check seed, measurement window and totals for both runs. |

## 43. Desktop planetarium

An observer explores the sky from a selected place and time and plans a night of viewing.

**Engineering depth.** Coordinate transforms, time standards, star catalogs, projection distortion, and moving objects all affect pointing accuracy.

**Milestones** — [Local sky](#431-local-sky) · [Catalog and identification](#432-catalog-and-identification) · [Time and motion](#433-time-and-motion) · [Optics and framing](#434-optics-and-framing) · [Finder charts](#435-finder-charts) · [Planetary ephemerides](#436-planetary-ephemerides) · [Atmosphere and refraction](#437-atmosphere-and-refraction) · [Observation planner](#438-observation-planner) · [Sky mosaics](#439-sky-mosaics) · [Observation log](#4310-observation-log)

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

### 43.6 Planetary ephemerides

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help me follow a moving object against the star background. | Load a small dated reference table. Computed positions agree at its supplied epochs within tolerance. |
| 2 | Computed positions agree at its supplied epochs within tolerance | Interpolate between stored epochs. | Test a withheld reference position. Error is measurable. |
| 2 | If the object is consistently offset | Show epoch, reference frame and time scale. | Compare all three metadata values with the reference table. |
| 3 | Error is measurable | Compare geocentric and observer-relative views. | Use a nearby fixture. The expected parallax is visible. |
| 4 | The expected parallax is visible | Find closest approach to a selected star. | Refine the search interval. The estimated minimum stabilizes. |
| 5 | The estimated minimum stabilizes | Save an observation list. | Recompute dates, coordinates and declared model on reopen. |

### 43.7 Atmosphere and refraction

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help me understand why an object near the horizon appears higher than its geometric position. | Compare geometric and refracted altitudes. Both values are explicit at the same instant. |
| 2 | Both values are explicit at the same instant | Change pressure in the model. | Compare the corrected altitude. The change follows the documented model. |
| 2 | If refraction is applied twice | Trace the altitude shown by the renderer and readout. | Toggle the model on a horizon reference. |
| 3 | The change follows the documented model | Compare low and high targets. | Inspect the correction. The near-horizon correction is larger in the valid range. |
| 4 | The near-horizon correction is larger in the valid range | Show where the model ceases to apply. | Move below its valid range. Uncertainty or fallback is identified. |
| 5 | Uncertainty or fallback is identified | Export a comparison table. | Match time, site and atmosphere settings across rows. |

### 43.8 Observation planner

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | I want a shortlist of targets I can actually see tonight. | Select targets with known altitude tracks. The plan keeps those above the chosen limit. |
| 2 | The plan keeps those above the chosen limit | Limit observing windows. | Add a short availability window. Every scheduled observation fits. |
| 2 | If a target is scheduled below the hill | Show which horizon profile the planner used. | Compare its scheduled altitude against the obstruction at that azimuth. |
| 3 | Every scheduled observation fits | Prioritize one faint target. | Change its priority. Conflicts and tradeoffs are visible. |
| 4 | Conflicts and tradeoffs are visible | Reserve time to move between targets. | Add a fixed slew overhead. Infeasible adjacent slots disappear. |
| 5 | Infeasible adjacent slots disappear | Print the night’s sequence. | Compare local times, UTC and target identifiers. |

### 43.9 Sky mosaics

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help me cover a wide object with a camera that captures only a small field. | Tile a known angular rectangle. The planned frames cover it at the selected overlap. |
| 2 | The planned frames cover it at the selected overlap | Rotate the camera grid. | Inspect corner coverage. The target remains covered. |
| 2 | If tiles leave gaps at high latitude | Measure overlap on the celestial sphere. | Compare equivalent fields near the equator and near a pole. |
| 3 | The target remains covered | Skip one obstructed panel. | Mark its status. Neighboring panels retain their centers. |
| 4 | Neighboring panels retain their centers | Plan a second night for missing panels. | Load completed pointings. Only outstanding tiles are selected. |
| 5 | Only outstanding tiles are selected | Export panel coordinates. | Reimport them and verify footprint and overlap. |

### 43.10 Observation log

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Let me record what I actually saw and revisit it a season later. | Log two observations of one target. Each retains its time, site and instrument. |
| 2 | Each retains its time, site and instrument | Record an unsuccessful sighting. | Search the log. A non-detection stays distinguishable from an observation. |
| 2 | If notes attach to the wrong catalog object | Show resolved catalog identity. | Compare two objects sharing a display alias. |
| 3 | A non-detection stays distinguishable from an observation | Attach a sketch at the observed rotation. | Reopen the field. The sketch orientation is reproducible. |
| 4 | The sketch orientation is reproducible | Compare sessions by instrument. | Filter the two entries. Metadata and notes stay together. |
| 5 | Metadata and notes stay together | Export a portable observing journal. | Reopen and recreate the sky at both logged instants. |

## 44. Chess engine and analysis board

A club player can explore variations, analyze a position, and return to any branch of a game.

**Engineering depth.** Legal move generation, repetition state, search, transposition caching, and variation navigation build separate layers of correctness.

**Milestones** — [Rules and history](#441-rules-and-history) · [Game import and notation](#442-game-import-and-notation) · [Search and analysis](#443-search-and-analysis) · [Endgame practice](#444-endgame-practice) · [Variation workspace](#445-variation-workspace) · [Opening repertoire](#446-opening-repertoire) · [Tournament clocks](#447-tournament-clocks) · [Endgame table lookup](#448-endgame-table-lookup) · [Engine match arena](#449-engine-match-arena) · [Analysis annotations](#4410-analysis-annotations)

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

### 44.6 Opening repertoire

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help me practice the openings I actually play. | Record two branches from one position. Both continuations are reachable in the repertoire. |
| 2 | Both continuations are reachable in the repertoire | Train one color’s choices. | Choose the opposite side. The expected training moves change. |
| 2 | If a transposition duplicates a position incorrectly | Show position identity including move rights. | Compare two move orders ending with equivalent boards. |
| 3 | The expected training moves change | Record an alternative response. | Revisit the branch. Both accepted replies remain available. |
| 4 | Both accepted replies remain available | Flag a line with a missing reply. | Stop at its frontier. The incomplete branch is identifiable. |
| 5 | The incomplete branch is identifiable | Export and reimport the repertoire. | Compare positions, labels and continuation counts. |

### 44.7 Tournament clocks

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Let me play a timed game with a clock I can trust. | Run a synthetic clock through three moves. Elapsed and increment totals match the time-control rule. |
| 2 | Elapsed and increment totals match the time-control rule | Support delay separately from increment. | Use a short and a long turn. The two modes give their expected totals. |
| 2 | If a move adds time twice | Show clock transitions around a single legal move. | Compare a successful move with an illegal attempt. |
| 3 | The two modes give their expected totals | Pause for an interruption. | Advance wall time while paused. Remaining game time stays fixed. |
| 4 | Remaining game time stays fixed | Cross a time-control boundary. | Make the required move count. The second-period bonus applies once. |
| 5 | The second-period bonus applies once | Save a timed game. | Reopen and inspect both clocks, move count and active side. |

### 44.8 Endgame table lookup

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help me study small endings where exact outcomes are available offline. | Load a tiny labeled lookup fixture. Known win, draw and loss cases match the reference. |
| 2 | Known win, draw and loss cases match the reference | Explain the reported distance measure. | Compare a mate-distance and a zeroing-distance example. Units and meaning are explicit. |
| 2 | If the outcome flips with color | Show side-to-move perspective. | Inspect the same piece placement with the other side to move. |
| 3 | Units and meaning are explicit | Ignore positions outside installed coverage. | Add an extra piece. The engine falls back visibly. |
| 4 | The engine falls back visibly | Rank legal moves by the lookup. | Play an optimal fixture move. The promised outcome is preserved. |
| 5 | The promised outcome is preserved | Verify an offline study session. | Compare queried keys, results and selected moves after restart. |

### 44.9 Engine match arena

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | I want to compare two local engine builds under the same conditions. | Play paired games from one opening. Each build gets each color once. |
| 2 | Each build gets each color once | Rotate an opening suite. | Count starting positions. Each pairing gets equal coverage. |
| 2 | If one engine receives more thinking time | Show clock accounting per move. | Run two deterministic fixture engines with identical delays. |
| 3 | Each pairing gets equal coverage | Record an illegal move or timeout. | Trigger one fixture fault. The reason is included in the game result. |
| 4 | The reason is included in the game result | Resume an interrupted match. | Restart after a completed game. Completed pairings are not repeated. |
| 5 | Completed pairings are not repeated | Export the match archive. | Recompute scores from the games and inspect build identities. |

### 44.10 Analysis annotations

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help me turn machine analysis into notes a student can follow. | Annotate a known tactical position. The explanation points to a legal line and its decisive event. |
| 2 | The explanation points to a legal line and its decisive event | Pin a human comment beside the analysis. | Reanalyze with a different depth. The human note remains intact. |
| 2 | If a note cites an impossible line | Replay each candidate from the tagged position. | Find the first illegal half-move. |
| 3 | The human note remains intact | Compare two plans at the same root. | Show both lines. Their evaluations use the same perspective. |
| 4 | Their evaluations use the same perspective | Flag only large evaluation swings. | Set a threshold. Quiet moves stay unmarked. |
| 5 | Quiet moves stay unmarked | Publish the annotated study. | Open it in another viewer and compare notes, branches and moves. |

## 45. Pinball table construction kit

A designer builds desktop pinball tables and tunes shots through repeatable playbacks.

**Engineering depth.** Fast collision detection, moving flippers, gameplay events, and deterministic replay meet at millisecond boundaries.

**Milestones** — [First table](#451-first-table) · [Playfield editor](#452-playfield-editor) · [Flipper feel](#453-flipper-feel) · [Targets and multiball](#454-targets-and-multiball) · [Rules and sharing](#455-rules-and-sharing) · [Plunger and skill shot](#456-plunger-and-skill-shot) · [Nudging and tilt](#457-nudging-and-tilt) · [Mechanical toys and ramps](#458-mechanical-toys-and-ramps) · [Multiplayer and tournament rules](#459-multiplayer-and-tournament-rules) · [Tournament replay verification](#4510-tournament-replay-verification)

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

### 45.6 Plunger and skill shot

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Give the table an opening shot I can learn by feel. | Launch the same ball at three marked pullback distances. Measured launch speed follows the chosen pullback curve. |
| 2 | Measured launch speed follows the chosen pullback curve | Add a skill-shot lane. | Aim two repeatable launch strengths. Only the one reaching the marked lane earns the award. |
| 2 | If identical releases give different speeds | Record pullback at the physics tick that accepted release. | Replay the same release against a stationary ball. |
| 3 | Only the one reaching the marked lane earns the award | Let a weak plunge roll back. | Launch below the gate threshold. The ball returns to the shooter lane. |
| 4 | The ball returns to the shooter lane | Tune the playable window. | Move one guide rail. The range of scoring pullbacks changes measurably. |
| 5 | The range of scoring pullbacks changes measurably | Save the challenge with the table. | Replay low, middle and high reference launches after reopening. |

### 45.7 Nudging and tilt

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Let a player save a ball with a nudge, but make repeated hard nudges matter. | Apply one recorded nudge to a resting ball. Its motion follows the selected direction. |
| 2 | Its motion follows the selected direction | Accumulate tilt warnings. | Send a known series of nudges. Warnings occur at the chosen thresholds. |
| 2 | If the nudge changes with rendering rate | Apply the impulse at a fixed simulation tick. | Replay at two display rates and compare velocity immediately after impact. |
| 3 | Warnings occur at the chosen thresholds | Let the tilt meter settle. | Pause nudging for a fixed interval. The meter decays predictably. |
| 4 | The meter decays predictably | Disable scoring for a tilted ball. | Hit a target after tilt. The event registers without adding points. |
| 5 | The event registers without adding points | Reset correctly between balls. | Drain the tilted ball and verify the next player’s allowed controls and score. |

### 45.8 Mechanical toys and ramps

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help me build an elevated ramp that feeds a moving toy. | Shoot a controlled feed up a ramp. The ball enters and exits at the marked positions. |
| 2 | The ball enters and exits at the marked positions | Add a diverter gate. | Toggle at a known tick. Each position routes the ball to its intended lane. |
| 2 | If the ball hits a rail below the ramp | Show collision layers by height. | Compare a ground-level shot with the elevated return. |
| 3 | Each position routes the ball to its intended lane | Drive a rotating target. | Compare two phases. Contact uses the toy’s current pose. |
| 4 | Contact uses the toy’s current pose | Recover a ball trapped on the toy. | Run the search sequence. The ball returns without being duplicated. |
| 5 | The ball returns without being duplicated | Package the mechanism as a reusable assembly. | Place it on another table and replay its reference shot. |

### 45.9 Multiplayer and tournament rules

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Let friends share the table and keep a fair record of their game. | Two players finish their first balls. Turns, scores and remaining balls match the selected rules. |
| 2 | Turns, scores and remaining balls match the selected rules | Award an extra ball mid-turn. | Trigger the award once. The correct player gets the extra ball. |
| 2 | If one player inherits another’s bonus | Trace bonus ownership through the drain. | Give each player different lit targets and inspect the switch. |
| 3 | The correct player gets the extra ball | Support a tournament setup. | Enable fixed settings. Random or configurable awards follow the declared rules. |
| 4 | Random or configurable awards follow the declared rules | Handle a last-ball tie. | Run a tied fixture. The selected tie policy is explicit. |
| 5 | The selected tie policy is explicit | Reopen an interrupted multiplayer game. | Verify active player, bonus state, remaining balls and score. |

### 45.10 Tournament replay verification

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help a tournament director verify a submitted score on the released table. | Replay a known challenge recording. Scores and target events agree at every checkpoint. |
| 2 | Scores and target events agree at every checkpoint | Identify incompatible builds before replay. | Change the physics revision. Compatibility is reported before judging the score. |
| 2 | If the first score mismatch is hard to explain | Align the input tick, contact and rule event. | Compare the disputed shot against its reference checkpoint. |
| 3 | Compatibility is reported before judging the score | Locate a changed input. | Modify one flipper press. The first divergent event is identified. |
| 4 | The first divergent event is identified | Inspect the disputed sequence slowly. | Replay at half display speed. Simulation checkpoints stay identical. |
| 5 | Simulation checkpoints stay identical | Issue an auditable result. | Match table revision, rules, input recording and final score to the verification record. |

## 46. Streamed voxel world engine

A player explores and edits a world larger than memory while changes survive unloading.

**Engineering depth.** Generation, meshing, lighting, collision, streaming, and persistence can disagree around chunk boundaries.

**Milestones** — [First landscape](#461-first-landscape) · [Tools and building](#462-tools-and-building) · [Streaming and light](#463-streaming-and-light) · [Fluids and block updates](#464-fluids-and-block-updates) · [Persistent edits](#465-persistent-edits) · [Biome generation](#466-biome-generation) · [Navigation and pathfinding](#467-navigation-and-pathfinding) · [Crafting and inventories](#468-crafting-and-inventories) · [Distance rendering](#469-distance-rendering) · [Shared-world editing](#4610-shared-world-editing)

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

### 46.6 Biome generation

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Give neighboring regions distinct identities while keeping a coherent landscape. | Generate adjacent moisture and temperature zones. Biome assignments follow their configured ranges. |
| 2 | Biome assignments follow their configured ranges | Blend terrain at a boundary. | Inspect a cross-section. Heights transition without an artificial seam. |
| 2 | If biomes split at chunk edges | Sample global coordinates along both sides. | Compare neighboring values in independently generated chunks. |
| 3 | Heights transition without an artificial seam | Add rare landmarks deterministically. | Regenerate in reverse chunk order. Landmark locations match. |
| 4 | Landmark locations match | Change the generator version. | Open an older world. Version handling is explicit. |
| 5 | Version handling is explicit | Export a seed atlas. | Compare sampled biomes and landmarks with in-world coordinates. |

### 46.7 Navigation and pathfinding

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help a creature find its way through a changing voxel landscape. | Place a walker in a small maze. Its route reaches the exit through traversable cells. |
| 2 | Its route reaches the exit through traversable cells | Climb steps within a chosen limit. | Raise one step. The route changes at the limit. |
| 2 | If the walker clips a low ceiling | Show clearance considered during the search. | Compare corridors one and two blocks tall. |
| 3 | The route changes at the limit | React to a blocked tunnel. | Place a block ahead. The path is repaired or reported unreachable. |
| 4 | The path is repaired or reported unreachable | Cross a streaming boundary. | Load a neighboring chunk. Navigation connects matching portals. |
| 5 | Navigation connects matching portals | Replay a recorded walk. | Compare chosen path, movement constraints and final position. |

### 46.8 Crafting and inventories

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Give gathered materials a consistent path from the world to a crafted object. | Mine a marked block and craft a recipe. Item quantities balance across world and inventory. |
| 2 | Item quantities balance across world and inventory | Handle a full inventory. | Pick up an item. Leftovers remain accounted for. |
| 2 | If a move creates a second stack | Trace the source and destination transaction. | Move a partial stack into an almost-full slot. |
| 3 | Leftovers remain accounted for | Combine alternative ingredients. | Try two valid recipes. Exactly the selected items are consumed. |
| 4 | Exactly the selected items are consumed | Craft a batch near a resource limit. | Inspect actual output. No negative stacks occur. |
| 5 | No negative stacks occur | Save during an inventory operation. | Reopen and reconcile all items against the last completed transaction. |

### 46.9 Distance rendering

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help me see distant terrain without loading its full detail. | View a marked ridge through two detail levels. The ridge stays aligned as detail changes. |
| 2 | The ridge stays aligned as detail changes | Blend detail transitions. | Cross a threshold slowly. Abrupt changes can be measured or reduced. |
| 2 | If cracks appear between levels | Show neighboring mesh edge resolutions. | Move the camera along one coarse-to-fine seam. |
| 3 | Abrupt changes can be measured or reduced | Prioritize the direction of travel. | Turn rapidly. Nearby visible chunks become ready first. |
| 4 | Nearby visible chunks become ready first | Respect a geometry budget. | Increase viewing distance. Measured mesh use stays bounded. |
| 5 | Measured mesh use stays bounded | Revisit altered distant terrain. | Confirm the far representation reflects an edited near chunk. |

### 46.10 Shared-world editing

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Let two local clients build in one world and agree on what exists. | Edit different cells from two clients. Both see the same final blocks. |
| 2 | Both see the same final blocks | Handle a late edit. | Delay one client message. The conflict policy chooses a coherent result. |
| 2 | If simultaneous edits duplicate a drop | Trace accepted edit IDs. | Submit two edits to one block and reconcile item and world state. |
| 3 | The conflict policy chooses a coherent result | Reconnect after missing chunk updates. | Compare hashes. The returning client catches up. |
| 4 | The returning client catches up | Undo an edit with another player nearby. | Inspect surrounding edits. Unrelated work is retained. |
| 5 | Unrelated work is retained | Replay a shared build session. | Compare world snapshots and item counts across both clients. |

## 47. Watershed landscape simulator

A world builder sculpts terrain and explores where rainfall pools, spills, and cuts channels.

**Engineering depth.** Flow routing, numerical stability, erosion, boundary conditions, and conservation interact over many simulation steps.

**Milestones** — [Route a rainfall](#471-route-a-rainfall) · [Storm inputs and soils](#472-storm-inputs-and-soils) · [Basins and erosion](#473-basins-and-erosion) · [Gauges and catchments](#474-gauges-and-catchments) · [Compare landscapes](#475-compare-landscapes) · [Snow storage and melt](#476-snow-storage-and-melt) · [Groundwater and baseflow](#477-groundwater-and-baseflow) · [River cross-sections](#478-river-cross-sections) · [Calibration and holdout](#479-calibration-and-holdout) · [Ensemble uncertainty](#4710-ensemble-uncertainty)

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

### 47.6 Snow storage and melt

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | I want to follow water that arrives as snow and reaches the stream later. | Apply cold precipitation to a simple basin. The water budget gains snow storage before runoff. |
| 2 | The water budget gains snow storage before runoff | Vary temperature across elevations. | Compare bands. Melt begins according to the chosen temperature model. |
| 2 | If snow creates water on melting | Show snow-water equivalent before and after melt. | Warm an isolated snowpack without adding precipitation. |
| 3 | Melt begins according to the chosen temperature model | Add rain on existing snow. | Inspect inputs. Rain and released melt are recorded separately. |
| 4 | Rain and released melt are recorded separately | Refreeze part of the meltwater. | Compare stores. Total water remains accounted for. |
| 5 | Total water remains accounted for | Export a seasonal run. | Reconcile snowfall, snow storage, melt and outlet discharge. |

### 47.7 Groundwater and baseflow

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help me model a stream that keeps flowing after rain stops. | Feed a simple underground reservoir. Discharge persists after rainfall ends. |
| 2 | Discharge persists after rainfall ends | Separate fast and slow pathways. | Compare pulse responses. The slow branch peaks later. |
| 2 | If baseflow exceeds stored water | Show reservoir inflow, storage and outflow per step. | Drain one isolated known volume. |
| 3 | The slow branch peaks later | Vary permeability by region. | Inspect recharge. The intended region receives the changed flux. |
| 4 | The intended region receives the changed flux | Start from a wet initial condition. | Rerun the same storm. Baseflow differences follow initial storage. |
| 5 | Baseflow differences follow initial storage | Report the coupled water balance. | Compare surface, subsurface and outlet totals. |

### 47.8 River cross-sections

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help me inspect how a channel’s shape affects modeled water levels. | Use a rectangular cross-section. Wetted area follows width times depth. |
| 2 | Wetted area follows width times depth | Add a compound floodplain section. | Raise the level. Area increases after the bank threshold. |
| 2 | If depth is measured from the wrong datum | Show bed and water elevations together. | Check three known water heights. |
| 3 | Area increases after the bank threshold | Interpolate two surveyed sections. | Inspect intermediate geometry. Elevations use a common datum. |
| 4 | Elevations use a common datum | Track a chosen cross-section over time. | Compare stage and flow. Both use the same sampling clock. |
| 5 | Both use the same sampling clock | Export a channel profile. | Recompute area and wetted perimeter for selected sections. |

### 47.9 Calibration and holdout

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help me tune this educational basin model against a supplied synthetic gauge record. | Fit one parameter to a generated reference hydrograph. Error decreases from the initial guess. |
| 2 | Error decreases from the initial guess | Choose a calibration interval. | Hold out the final storm. It contributes no fitting samples. |
| 2 | If the fit improves only by changing storm volume | Separate forcing inputs from adjustable parameters. | Recheck input volume and fitted values. |
| 3 | It contributes no fitting samples | Compare timing and volume error separately. | Shift a reference curve. The two metrics distinguish the change. |
| 4 | The two metrics distinguish the change | Bound a physically meaningful parameter. | Fit a difficult case. The reported value stays in range. |
| 5 | The reported value stays in range | Reopen the experiment. | Reproduce calibration and holdout results from saved inputs. |

### 47.10 Ensemble uncertainty

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Show me how much the predicted flood outline depends on uncertain inputs. | Run a small seeded ensemble. Identical seeds reproduce the same member inputs. |
| 2 | Identical seeds reproduce the same member inputs | Map inundation frequency. | Inspect one known cell. Its frequency matches the fraction of wet members. |
| 2 | If members all produce identical inputs | Show sampled values per member. | Compare a fixed input with a deliberately varied one. |
| 3 | Its frequency matches the fraction of wet members | Separate input groups. | Vary rainfall only. Soil values stay fixed across that ensemble. |
| 4 | Soil values stay fixed across that ensemble | Compare two interventions on paired samples. | Match member IDs. Weather draws are shared between scenarios. |
| 5 | Weather draws are shared between scenarios | Export uncertainty summaries. | Recompute selected quantiles and cell frequencies from member results. |

## 48. Scientific volume viewer

A researcher explores large 3D image stacks, measures structures, and revisits annotated regions.

**Engineering depth.** Out-of-core data, anisotropic spacing, reslicing, level of detail, and annotation coordinates require one physical reference frame.

**Milestones** — [Orthogonal slices](#481-orthogonal-slices) · [Intensity and channels](#482-intensity-and-channels) · [Large-volume navigation](#483-large-volume-navigation) · [Region labeling](#484-region-labeling) · [Measured annotations](#485-measured-annotations) · [Oblique reslicing](#486-oblique-reslicing) · [Volume rendering](#487-volume-rendering) · [Time-series volumes](#488-time-series-volumes) · [Volume registration](#489-volume-registration) · [Surface extraction](#4810-surface-extraction)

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

### 48.6 Oblique reslicing

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Let me follow a structure that runs diagonally through the volume. | Cut a synthetic diagonal tube. Its centerline remains visible along the chosen plane. |
| 2 | Its centerline remains visible along the chosen plane | Rotate around a fixed point. | Inspect its screen position. The pivot stays anchored. |
| 2 | If the slice tilts differently along unequal axes | Construct the plane in physical coordinates. | Compare known landmarks in an anisotropic phantom. |
| 3 | The pivot stays anchored | Compare interpolation choices. | Reslice a sharp labeled edge. Nearest and linear behavior are distinguishable. |
| 4 | Nearest and linear behavior are distinguishable | Set a slab thickness. | Increase thickness. The sampled physical range matches the setting. |
| 5 | The sampled physical range matches the setting | Export a reslice with calibration. | Reopen and measure the phantom’s known diameter. |

### 48.7 Volume rendering

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help me see the shape inside the stack without losing quantitative context. | Render concentric synthetic objects. Changing opacity reveals their expected nesting. |
| 2 | Changing opacity reveals their expected nesting | Build a transfer function from the histogram. | Move one control. The targeted intensity band changes. |
| 2 | If an inner object disappears unexpectedly | Show the sampled intensity-to-opacity mapping. | Inspect rays through a known nested fixture. |
| 3 | The targeted intensity band changes | Clip the volume spatially. | Sweep through its center. The expected cut surface is revealed. |
| 4 | The expected cut surface is revealed | Compare sampling resolutions. | Reduce the step. Image differences converge on a reference. |
| 5 | Image differences converge on a reference | Save a rendering preset. | Reopen with the same camera, transfer function and voxel spacing. |

### 48.8 Time-series volumes

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help me follow a known object through a sequence of 3D frames. | Load a moving synthetic sphere. Its measured center follows the supplied trajectory. |
| 2 | Its measured center follows the supplied trajectory | Link playback with orthogonal views. | Scrub one time point. All views show the same instant. |
| 2 | If the time axis is treated as depth | Show the axis labels and units. | Compare the same spatial slice at two times. |
| 3 | All views show the same instant | Compare two time points. | Overlay registered frames. Motion is distinguishable from intensity change. |
| 4 | Motion is distinguishable from intensity change | Track a missing observation explicitly. | Remove one frame. Interpolation or a gap is labeled. |
| 5 | Interpolation or a gap is labeled | Export a trajectory table. | Compare physical positions and timestamps with the generated truth. |

### 48.9 Volume registration

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help me align two scans of the same phantom. | Move a copy by a known rigid transform. Corresponding landmarks align after registration. |
| 2 | Corresponding landmarks align after registration | Use manually chosen landmarks. | Inspect residuals. One misplaced point is identifiable. |
| 2 | If the transform runs backward | Show moving and fixed frames. | Apply the estimated transform and its inverse to a labeled corner. |
| 3 | One misplaced point is identifiable | Refine against image content. | Compare pre/post alignment. The selected metric improves on a held-out landmark. |
| 4 | The selected metric improves on a held-out landmark | Keep original voxel values intact. | Toggle the registered view. The source volume is unchanged. |
| 5 | The source volume is unchanged | Save the transform separately. | Apply it in a clean project and compare landmark positions. |

### 48.10 Surface extraction

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help me turn a labeled region into a measurable surface model. | Extract a synthetic cube’s boundary. Extent and orientation agree with voxel calibration. |
| 2 | Extent and orientation agree with voxel calibration | Handle disconnected regions. | Extract two components. Each has an independent identity. |
| 2 | If the surface comes out inside-out | Display normals against the labeled interior. | Check six cube faces from known directions. |
| 3 | Each has an independent identity | Smooth without erasing small parts. | Compare before and after. Component loss is reported. |
| 4 | Component loss is reported | Reduce polygon count. | Inspect geometry error. Deviation stays within the chosen tolerance. |
| 5 | Deviation stays within the chosen tolerance | Export and remeasure the surface. | Check units, bounding box and component count independently. |

## 49. Finite-element heat solver

An engineer explores heat transfer in solids and checks whether a finer mesh changes the answer.

**Engineering depth.** Assembly, sparse solvers, boundary conditions, transient integration, and convergence analysis must work together.

**Milestones** — [Steady conduction](#491-steady-conduction) · [Mesh and boundaries](#492-mesh-and-boundaries) · [Transient response](#493-transient-response) · [Flux and solver diagnostics](#494-flux-and-solver-diagnostics) · [Materials and mesh](#495-materials-and-mesh) · [Convection boundaries](#496-convection-boundaries) · [Anisotropic materials](#497-anisotropic-materials) · [Internal heat sources](#498-internal-heat-sources) · [Adaptive meshing](#499-adaptive-meshing) · [Inverse heat estimation](#4910-inverse-heat-estimation)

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

### 49.6 Convection boundaries

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help me model a warm solid losing heat to its surroundings. | Apply convection to a uniform test surface. Integrated flux follows the stated coefficient and temperature difference. |
| 2 | Integrated flux follows the stated coefficient and temperature difference | Vary the ambient temperature. | Cross the surface temperature. Heat-flow direction reverses. |
| 2 | If cooling heats the bar | Show outward normal and temperature difference. | Check the sign on a surface above ambient. |
| 3 | Heat-flow direction reverses | Combine fixed and convective boundaries. | Inspect the steady bar. Its analytical end balance closes. |
| 4 | Its analytical end balance closes | Allow time-varying ambient conditions. | Step the ambient value. The applied change occurs at its recorded time. |
| 5 | The applied change occurs at its recorded time | Export boundary balances. | Recalculate representative convection terms from the report. |

### 49.7 Anisotropic materials

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help me compare heat flow along and across a material’s grain. | Solve two aligned bar tests. Conductance follows the selected principal direction. |
| 2 | Conductance follows the selected principal direction | Rotate the material through an intermediate angle. | Inspect flux components. They match the transformed tensor. |
| 2 | If rotating the material has no effect | Show the conductivity tensor in world axes. | Compare 0-degree and 90-degree orientations. |
| 3 | They match the transformed tensor | Assign separate local axes by region. | Compare neighboring elements. Each uses its own orientation. |
| 4 | Each uses its own orientation | Reject an invalid conductivity tensor. | Supply an unsuitable test tensor. The diagnostic identifies the material. |
| 5 | The diagnostic identifies the material | Reopen the material model. | Verify principal values, orientation and computed directional flux. |

### 49.8 Internal heat sources

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help me study temperature rise from heat generated inside a part. | Heat an insulated transient bar uniformly. Its mean temperature rise follows the supplied energy and heat capacity. |
| 2 | Its mean temperature rise follows the supplied energy and heat capacity | Heat a selected region only. | Probe inside and outside. The initial local response differs. |
| 2 | If energy rises with mesh density | Integrate heating over element volumes. | Compare total input for coarse and fine meshes. |
| 3 | The initial local response differs | Switch the source off halfway. | Compare total injected energy. It stops increasing at the cutoff. |
| 4 | It stops increasing at the cutoff | Add a temperature-dependent source. | Inspect iteration residuals. Convergence or failure is visible. |
| 5 | Convergence or failure is visible | Export an energy account. | Reconcile source input, boundary losses and stored energy. |

### 49.9 Adaptive meshing

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help me spend resolution where the heat solution changes most sharply. | Solve a corner-gradient fixture. Refinement concentrates near the high-error region. |
| 2 | Refinement concentrates near the high-error region | Set a global error target. | Refine through several rounds. Estimator and true reference error are visible. |
| 2 | If the mesh refines nearly uniform areas | Show the error indicator by element. | Compare a constant-gradient bar with a steep-gradient fixture. |
| 3 | Estimator and true reference error are visible | Preserve named boundaries during refinement. | Inspect tags. Boundary lengths and conditions survive. |
| 4 | Boundary lengths and conditions survive | Limit element growth. | Set a cell budget. The stop reason distinguishes budget from convergence. |
| 5 | The stop reason distinguishes budget from convergence | Compare with uniform refinement. | Match budgets and measure probe error against a fine reference. |

### 49.10 Inverse heat estimation

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help me infer a material parameter from a synthetic temperature experiment. | Generate observations with a known conductivity. Fitting from a nearby guess approaches the reference. |
| 2 | Fitting from a nearby guess approaches the reference | Weight sensors by uncertainty. | Increase one sensor’s variance. Its influence decreases. |
| 2 | If different units yield implausible estimates | Show observation units and parameter scaling. | Repeat the same fixture in equivalent units. |
| 3 | Its influence decreases | Hold back one probe. | Fit with the remaining sensors. The held-out error is reported separately. |
| 4 | The held-out error is reported separately | Inspect weak identifiability. | Fit two correlated parameters. Ambiguity is visible in sensitivity or residual maps. |
| 5 | Ambiguity is visible in sensitivity or residual maps | Reproduce the estimate. | Reload observations, mesh, bounds and initial guess and compare fitted values. |

## 50. Robot simulation and replay workbench

A robotics developer tests a simulated warehouse rover and inspects the moment a controller makes a wrong turn.

**Engineering depth.** Sensor models, wheel dynamics, coordinate frames, asynchronous clocks, and replay determinism shape the result.

**Milestones** — [Motion and sensors](#501-motion-and-sensors) · [Maps and coordinate frames](#502-maps-and-coordinate-frames) · [Different clocks](#503-different-clocks) · [Scenario authoring](#504-scenario-authoring) · [Repeat a failure](#505-repeat-a-failure) · [Odometry estimation](#506-odometry-estimation) · [Range-based mapping](#507-range-based-mapping) · [Local navigation](#508-local-navigation) · [Sensor fault experiments](#509-sensor-fault-experiments) · [Fleet coordination](#5010-fleet-coordination)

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

### 50.6 Odometry estimation

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help me estimate where the rover thinks it is using only wheel readings. | Drive a known square path. Estimated pose and ground truth can be compared at every corner. |
| 2 | Estimated pose and ground truth can be compared at every corner | Introduce wheel slip. | Compare truth and odometry. Drift grows on the slipped segment. |
| 2 | If heading error appears on straight travel | Show wheel units and track width. | Compare equal wheel motion with a stationary turn. |
| 3 | Drift grows on the slipped segment | Calibrate one wheel scale. | Fit a known straight run. Held-out distance error changes measurably. |
| 4 | Held-out distance error changes measurably | Reset the estimate without moving the robot. | Inspect both frames. Only the estimated pose changes. |
| 5 | Only the estimated pose changes | Export an odometry log. | Recompute one path segment from ticks and calibration. |

### 50.7 Range-based mapping

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Let the rover build a map of its simulated surroundings. | Scan a rectangular room. Occupied boundaries appear at the known walls. |
| 2 | Occupied boundaries appear at the known walls | Represent unknown space separately. | Inspect unvisited cells. They differ from observed free space. |
| 2 | If walls appear doubled | Trace the sensor transform and scan timestamp. | Map one stationary scan and one moving scan independently. |
| 3 | They differ from observed free space | Combine repeated observations. | Rescan one wall. Confidence follows the documented update rule. |
| 4 | Confidence follows the documented update rule | Filter an out-of-range return. | Inject one missing hit. No phantom obstacle appears. |
| 5 | No phantom obstacle appears | Save a map with its coordinate frame. | Reopen and compare wall positions and grid origin. |

### 50.8 Local navigation

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help the simulated rover reach a goal without clipping the shelves. | Plan between two clear waypoints. The route stays inside free space under the rover footprint. |
| 2 | The route stays inside free space under the rover footprint | Replan around a moved box. | Block a route. The revised path remains valid. |
| 2 | If the center clears a corner but the wheel clips | Show the inflated obstacle boundary. | Test a passage just below and above the clearance limit. |
| 3 | The revised path remains valid | Handle an unreachable goal. | Close the corridor. The rover reports failure without driving through obstacles. |
| 4 | The rover reports failure without driving through obstacles | Tune the turn near a tight doorway. | Compare commanded and actual motion. Clearance is measurable. |
| 5 | Clearance is measurable | Replay a delivery route. | Compare arrival tolerance, collision count and path length. |

### 50.9 Sensor fault experiments

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help me understand how a controller reacts when a simulated sensor becomes unreliable. | Inject a timed range dropout. The controller’s response aligns with the fault window. |
| 2 | The controller’s response aligns with the fault window | Try a gradual bias. | Increase it over time. Logged measurement error follows the specified ramp. |
| 2 | If a fault persists after its window | Show the injection schedule beside raw readings. | Compare samples immediately before, during and after the event. |
| 3 | Logged measurement error follows the specified ramp | Separate noise from delay. | Run two isolated scenarios. Each changes only its assigned property. |
| 4 | Each changes only its assigned property | Test a recovery policy. | Restore normal readings. The controller resumes according to its stated condition. |
| 5 | The controller resumes according to its stated condition | Share the fault replay. | Reproduce the injected samples and resulting fallback decisions from a seed. |

### 50.10 Fleet coordination

| Turn | When to use it | Proposed prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Start here | Help two simulated warehouse rovers share a narrow crossing. | Send two routes through one intersection. Only one rover occupies the conflict area at a time. |
| 2 | Only one rover occupies the conflict area at a time | Set a fair waiting policy. | Repeat equal-priority arrivals. Waiting time is observable for each rover. |
| 2 | If both rovers enter on the same tick | Show request and reservation ordering. | Replay simultaneous arrivals and inspect both grants. |
| 3 | Waiting time is observable for each rover | Block a reserved path. | Introduce a stalled rover. Reservations release or remain held according to policy. |
| 4 | Reservations release or remain held according to policy | Detect a deadlock. | Create a circular wait. The dependency cycle is identifiable. |
| 5 | The dependency cycle is identifiable | Replay a complete fleet run. | Compare deliveries, wait times, collision events and final poses. |
