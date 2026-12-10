# offline-gis-and-map-composer — Offline GIS and map composer

## Persona

Cartographer who tests changes on a small, repeatable example before asking for more.

## Stack

- Language: Rust
- Build: cargo build --offline
- Test: cargo test --offline
- Marker: Cargo.toml
- Starter: Start with a Cargo binary with src/main.rs that prints the project name and a local smoke check.

## Product thinking

I work as a cartographer and need this tool for my local workflow. A cartographer combines local datasets into maps with defensible distances and print layouts. Coordinate transforms, dateline crossings, spatial indexing, generalization, and labels introduce subtle errors.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Layer alignment** (add) | These two surveys use different coordinate systems. Help me put them on one map. | Check coincidence against a stated tolerance and inspect units. Final exercise: Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — their offsets are measurable, the other becomes an independent check, and the same map points coincide. | Load two representations of the same three landmarks. | See S1 | None new |
| 2 | **Editing survey features** (add) | I want to correct the survey geometry without losing its attributes. | Verify the changed parcel’s ID and attributes, and check the neighbor’s boundary. Final exercise: Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — both parcels meet at the moved vertex, both original outlines return, and the vertex count reveals whether it merged. | Move a vertex on one named parcel and inspect its boundary. | See S2 | None new |
| 3 | **Spatial queries** (add) | Let me count sites inside a district and inspect the boundary cases. | Check the counts against the displayed boundary convention. Final exercise: Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — the query identifies the chosen predicate, its intersection has positive area, and inside and outside result sets reconcile. | Include a point in a polygon hole and one on an edge. | See S3 | None new |
| 4 | **Labels and styling** (add) | Help me make this map readable at two very different scales. | Compare a road and a point with their legends at both scales. Final exercise: Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — the priority rule chooses a visible name, the preferred name changes, and accepted labels match the layout preview. | Style roads and sites and compare a dense and sparse area. | See S4 | None new |
| 5 | **Print composition** (add) | Give me a map sheet I can hand to a field team offline. | Export at two scales and inspect a known reference distance, legend, label collisions, and clipping at the page edge. Final exercise: Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — each has its own scale bar, the main frame stays fixed, and both bars measure correctly against known distances. | Export at two scales and inspect a known reference distance, legend, label collisions, and clipping at the page edge. | See S5 | None new |
| 6 | **Raster terrain analysis** (add) | Help me read terrain from a local elevation grid. | The computed slope is spatially uniform away from edges. Final exercise: Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — the missing location stays marked, its drainage behavior changes, and the original depression returns. | Load an inclined plane. | See S6 | None new |
| 7 | **Network routing** (add) | Help me plan a path along a surveyed trail network. | The lower-cost route is selected. Final exercise: Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — the route uses another open crossing, disconnected endpoints are reported, and the original path becomes available. | Build a diamond with known edge lengths. | See S7 | None new |
| 8 | **Field data reconciliation** (add) | Help me bring two offline survey edits back to the master map. | Both changes appear on merge. Final exercise: Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — both appear in review, geometry stays at the base coordinates, and the label decision survives. | Edit different features in two copies. | See S8 | None new |
| 9 | **Tile package generation** (add) | I need a navigable offline map for an area with poor connectivity. | Both levels display without network access. Final exercise: Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — both sides render offline, its missing coordinate is identified, and the boundary becomes continuous. | Package a small extent at two zooms. | See S9 | None new |
| 10 | **Temporal mapping** (add) | Help me see how a district changed over time. | Moving the time cursor selects the intended version. Final exercise: Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — only events inside its bounds appear, timestamps change without moving the underlying instants, and boundary events enter on the intended side. | Load three dated boundaries. | See S10 | None new |

## Session plans

### S1 — Layer alignment (add)

**Turn-1 intent:** These two surveys use different coordinate systems. Help me put them on one map.

**Fixtures:** Load two representations of the same three landmarks.

**Hidden checks:** Check coincidence against a stated tolerance and inspect units. Final exercise: Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — their offsets are measurable, the other becomes an independent check, and the same map points coincide.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Show the units of the coordinates under my cursor. | Compare a known landmark in geographic and projected coordinates. |
| If landmarks separate after import | Show which projection and axis order each layer uses. | Compare the transformed coordinates of three known landmarks. |
| Landmark coordinates agree in their declared systems | Let me assign a missing source projection explicitly. | Remove metadata and compare alignment before and after assignment. |
| A missing projection can be assigned | Handle a layer crossing the dateline. | Inspect nearby points on each side at world and local zoom. |
| Cross-dateline points remain neighbors | Save the layer stack and reopen offline. | Compare extent, projection and landmark coincidence. |
| The turn-five check passes | Can I align a shifted survey overlay? | Compare two shared monuments. Their offsets are measurable. |
| Their offsets are measurable | Can we apply translation from one monument? | Apply translation from one monument. The other becomes an independent check. |
| If the turn-six result differs | Can we trace what happens when we compare two shared monuments? I expected this result — their offsets are measurable. | Repeat the turn-six test from its starting state. Confirm that their offsets are measurable. |
| The other becomes an independent check | I’d also like to switch coordinate display units. | Switch coordinate display units. The same map points coincide. |
| The same map points coincide | Can we keep a regression case for what happens when we switch coordinate display units? I’d like it exercised alongside the opening example. | On the earlier fixture, repeat the turn-one check. Load two representations of the same three landmarks. Check coincidence against a stated tolerance and inspect units. Then use the newer fixture to switch coordinate display units and confirm that the same map points coincide. |
| Both the earlier workflow and the turn-eight case pass | Give the field team an alignment proof using the unused monument. | Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — their offsets are measurable, the other becomes an independent check, and the same map points coincide. |

### S2 — Editing survey features (add)

**Turn-1 intent:** I want to correct the survey geometry without losing its attributes.

**Fixtures:** Move a vertex on one named parcel and inspect its boundary.

**Hidden checks:** Verify the changed parcel’s ID and attributes, and check the neighbor’s boundary. Final exercise: Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — both parcels meet at the moved vertex, both original outlines return, and the vertex count reveals whether it merged.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Snap a new corner to a neighboring feature. | Measure the gap between the two coordinates. |
| If moving a corner disconnects its neighbor | Show the snapped and stored coordinates separately. | Reopen and measure the shared boundary gap. |
| The shared corner snaps precisely | Keep polygon holes intact when I edit. | Move the outer ring and inspect the inner ring. |
| The feature’s hole remains intact | Catch a self-crossing boundary. | Drag a vertex across the opposite edge and inspect the validation. |
| A self-intersection can be identified | Undo a geometry edit after updating an attribute. | Verify both operations follow the recorded edit order. |
| The turn-five check passes | Let me share a boundary between parcels. | Move a shared corner. Both parcels meet at the moved vertex. |
| Both parcels meet at the moved vertex | Now I’d like to undo the move. | Undo the move. Both original outlines return. |
| If the turn-six result differs | Can we trace what happens when we move a shared corner? I expected this result — both parcels meet at the moved vertex. | Capture the failing case, then repeat it once after the change. Confirm that both parcels meet at the moved vertex. |
| Both original outlines return | Now help me snap a new point near the corner. | Snap a new point near the corner. The vertex count reveals whether it merged. |
| The vertex count reveals whether it merged | Can we keep the turn-three example working when we snap a new point near the corner? Give me a repeatable check for both. | On the earlier fixture, repeat the turn-three check. Move the outer ring and inspect the inner ring. Then use the newer fixture to snap a new point near the corner and confirm that the vertex count reveals whether it merged. |
| Both the earlier workflow and the turn-eight case pass | Give me a parcel overlay highlighting the shared moved vertex. | Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — both parcels meet at the moved vertex, both original outlines return, and the vertex count reveals whether it merged. |

### S3 — Spatial queries (add)

**Turn-1 intent:** Let me count sites inside a district and inspect the boundary cases.

**Fixtures:** Include a point in a polygon hole and one on an edge.

**Hidden checks:** Check the counts against the displayed boundary convention. Final exercise: Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — the query identifies the chosen predicate, its intersection has positive area, and inside and outside result sets reconcile.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Let me inspect the sites included in a count. | Match each returned ID to its location. |
| If the boundary point is counted twice | Make the edge-inclusion rule visible for this query. | Evaluate interior, exterior, hole and boundary points individually. |
| Returned IDs match the map | Make boundary inclusion an explicit choice. | Compare counts for edge, interior and exterior points. |
| Boundary membership is explicit | Re-run the query after moving a site. | Compare an indexed lookup with a direct scan. |
| An edited feature updates the query | Export the selected features with their source IDs. | Reopen and count unique IDs and preserved geometry. |
| The turn-five check passes | Can I ask which parcels just touch a buffer? | Place one parcel on its boundary. The query identifies the chosen predicate. |
| The query identifies the chosen predicate | What happens if we move it slightly inside? | Move it slightly inside. Its intersection has positive area. |
| If the turn-six result differs | Can we trace what happens when we place one parcel on its boundary? I expected this result — the query identifies the chosen predicate. | Keep the original input and rerun the smallest failing step after the repair. Confirm that the query identifies the chosen predicate. |
| Its intersection has positive area | Can we negate the predicate? | Negate the predicate. Inside and outside result sets reconcile. |
| Inside and outside result sets reconcile | Let’s keep a regression for the turn-four change alongside this case. It should catch a change where we negate the predicate and lose the expected result. | On the earlier fixture, repeat the turn-four check. Compare an indexed lookup with a direct scan. Then use the newer fixture to negate the predicate and confirm that inside and outside result sets reconcile. |
| Both the earlier workflow and the turn-eight case pass | Show me which parcels only touch and which actually overlap. | Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — the query identifies the chosen predicate, its intersection has positive area, and inside and outside result sets reconcile. |

### S4 — Labels and styling (add)

**Turn-1 intent:** Help me make this map readable at two very different scales.

**Fixtures:** Style roads and sites and compare a dense and sparse area.

**Hidden checks:** Compare a road and a point with their legends at both scales. Final exercise: Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — the priority rule chooses a visible name, the preferred name changes, and accepted labels match the layout preview.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Prioritize town labels over minor landmarks. | Inspect a deliberate label collision. |
| If the legend disagrees with the map | Show which rule generated this sample symbol. | Compare the symbol on the map and legend at the same scale. |
| Priority labels win the intended collision | Change line widths as I zoom. | Compare apparent widths and their legend symbols. |
| Line widths work at both scales | Keep missing attribute values recognizable. | Add an unclassified feature and inspect its symbol. |
| Unknown classes remain recognizable | Save a style for the next survey. | Apply it to a second dataset and inspect known and missing classes. |
| The turn-five check passes | Let me label two nearby towns at different scales. | Zoom until names collide. The priority rule chooses a visible name. |
| The priority rule chooses a visible name | Help me swap their priorities. | Swap their priorities. The preferred name changes. |
| If the turn-six result differs | Can we trace what happens when we zoom until names collide? I expected this result — the priority rule chooses a visible name. | Record the discrepancy and retry the same steps after the fix. Confirm that the priority rule chooses a visible name. |
| The preferred name changes | Next I want to print at the same scale. | Print at the same scale. Accepted labels match the layout preview. |
| Accepted labels match the layout preview | Can we compare the turn-five example with what happens when we print at the same scale? I want to be able to repeat both on the next build. | On the earlier fixture, repeat the turn-five check. Apply it to a second dataset and inspect known and missing classes. Then use the newer fixture to print at the same scale and confirm that accepted labels match the layout preview. |
| Both the earlier workflow and the turn-eight case pass | Give me a conflict proof with both labeling priorities. | Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — the priority rule chooses a visible name, the preferred name changes, and accepted labels match the layout preview. |

### S5 — Print composition (add)

**Turn-1 intent:** Give me a map sheet I can hand to a field team offline.

**Fixtures:** Export at two scales and inspect a known reference distance, legend, label collisions, and clipping at the page edge.

**Hidden checks:** Export at two scales and inspect a known reference distance, legend, label collisions, and clipping at the page edge. Final exercise: Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — each has its own scale bar, the main frame stays fixed, and both bars measure correctly against known distances.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Place a scale bar where it remains true. | Compare its distance against a reference at the map location. |
| If the printed scale is wrong | Check ground scale at the map location and intended paper size. | Measure one known span on the exported proof. |
| The scale bar checks out | Fit a second inset without changing the main extent. | Compare landmark positions in both frames. |
| The inset leaves the main map fixed | Help me catch clipped labels before printing. | Inspect labels crossing each page margin. |
| Edge labels fit the sheet | Export a second page size with the same ground scale. | Measure a reference span in both proofs. |
| The turn-five check passes | Can I use two map frames at distinct scales? | Place an inset beside a main map. Each has its own scale bar. |
| Each has its own scale bar | Can we pan the inset? | Pan the inset. The main frame stays fixed. |
| If the turn-six result differs | Can we trace what happens when we place an inset beside a main map? I expected this result — each has its own scale bar. | Repeat the turn-six test from its starting state. Confirm that each has its own scale bar. |
| The main frame stays fixed | I’d also like to export the layout. | Export the layout. Both bars measure correctly against known distances. |
| Both bars measure correctly against known distances | Can we keep a regression case for what happens when we export the layout? I’d like it exercised alongside the opening example. | On the earlier fixture, repeat the turn-one check. Export at two scales and inspect a known reference distance, legend, label collisions, and clipping at the page edge. Then use the newer fixture to export the layout and confirm that both bars measure correctly against known distances. |
| Both the earlier workflow and the turn-eight case pass | Export a sheet where both scale bars can be measured. | Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — each has its own scale bar, the main frame stays fixed, and both bars measure correctly against known distances. |

### S6 — Raster terrain analysis (add)

**Turn-1 intent:** Help me read terrain from a local elevation grid.

**Fixtures:** Load an inclined plane.

**Hidden checks:** The computed slope is spatially uniform away from edges. Final exercise: Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — the missing location stays marked, its drainage behavior changes, and the original depression returns.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| The computed slope is spatially uniform away from edges | Show aspect as well as slope. | Rotate the ramp. Downhill direction rotates correspondingly. |
| If slopes vary with display zoom | Compute from physical grid spacing. | Compare two zoom levels over the same cells. |
| Downhill direction rotates correspondingly | Keep missing elevations unknown. | Punch a hole. The void is distinguished from sea level. |
| The void is distinguished from sea level | Derive contours at fixed intervals. | Intersect the plane. Contour spacing is uniform. |
| Contour spacing is uniform | Export the analysis grid. | Compare georeferencing, units and sampled values. |
| The turn-five check passes | Can I distinguish a pit from missing terrain? | Compute a slope grid with a no-data cell. The missing location stays marked. |
| The missing location stays marked | Now I’d like to fill a real depression. | Fill a real depression. Its drainage behavior changes. |
| If the turn-six result differs | Can we trace what happens when we compute a slope grid with a no-data cell? I expected this result — the missing location stays marked. | Capture the failing case, then repeat it once after the change. Confirm that the missing location stays marked. |
| Its drainage behavior changes | Now help me rerun without filling. | Rerun without filling. The original depression returns. |
| The original depression returns | Can we keep the turn-three example working when we rerun without filling? Give me a repeatable check for both. | On the earlier fixture, repeat the turn-three check. Punch a hole. The void is distinguished from sea level. Then use the newer fixture to rerun without filling and confirm that the original depression returns. |
| Both the earlier workflow and the turn-eight case pass | Mark the pit and the missing cell separately on the terrain result. | Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — the missing location stays marked, its drainage behavior changes, and the original depression returns. |

### S7 — Network routing (add)

**Turn-1 intent:** Help me plan a path along a surveyed trail network.

**Fixtures:** Build a diamond with known edge lengths.

**Hidden checks:** The lower-cost route is selected. Final exercise: Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — the route uses another open crossing, disconnected endpoints are reported, and the original path becomes available.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| The lower-cost route is selected | Respect one-way sections. | Reverse the request. The return route follows valid directions. |
| If the route jumps between nearby paths | Show actual connected nodes. | Cross two unsplit edges and test reachability. |
| The return route follows valid directions | Close a trail temporarily. | Recalculate. The closed edge is excluded. |
| The closed edge is excluded | Price steep climbs differently. | Raise uphill cost. The alternative route becomes competitive. |
| The alternative route becomes competitive | Save the route sheet. | Sum segment distances and compare with the route total. |
| The turn-five check passes | Can I route with a closed bridge? | Close the shortest crossing. The route uses another open crossing. |
| The route uses another open crossing | What happens if we close that crossing too? | Close that crossing too. Disconnected endpoints are reported. |
| If the turn-six result differs | Can we trace what happens when we close the shortest crossing? I expected this result — the route uses another open crossing. | Keep the original input and rerun the smallest failing step after the repair. Confirm that the route uses another open crossing. |
| Disconnected endpoints are reported | Can we reopen the first bridge? | Reopen the first bridge. The original path becomes available. |
| The original path becomes available | Let’s keep a regression for the turn-four change alongside this case. It should catch a change where we reopen the first bridge and lose the expected result. | On the earlier fixture, repeat the turn-four check. Raise uphill cost. The alternative route becomes competitive. Then use the newer fixture to reopen the first bridge and confirm that the original path becomes available. |
| Both the earlier workflow and the turn-eight case pass | Give me a route report naming the blocked crossings. | Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — the route uses another open crossing, disconnected endpoints are reported, and the original path becomes available. |

### S8 — Field data reconciliation (add)

**Turn-1 intent:** Help me bring two offline survey edits back to the master map.

**Fixtures:** Edit different features in two copies.

**Hidden checks:** Both changes appear on merge. Final exercise: Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — both appear in review, geometry stays at the base coordinates, and the label decision survives.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Both changes appear on merge | Resolve a conflicting vertex move. | Compare both geometries. The selected one is explicit. |
| If a feature gets duplicated | Show the source feature IDs. | Merge a geometry move against a name edit. |
| The selected one is explicit | Keep survey accuracy per observation. | Combine two readings. Neither provenance record disappears. |
| Neither provenance record disappears | Accept only reviewed edits. | Reject a change. The master remains as before for that feature. |
| The master remains as before for that feature | Reimport the same field package. | Confirm idempotence and audit the decision log. |
| The turn-five check passes | Let me review one field edit without accepting others. | Import geometry and label changes. Both appear in review. |
| Both appear in review | Help me accept only the label. | Accept only the label. Geometry stays at the base coordinates. |
| If the turn-six result differs | Can we trace what happens when we import geometry and label changes? I expected this result — both appear in review. | Record the discrepancy and retry the same steps after the fix. Confirm that both appear in review. |
| Geometry stays at the base coordinates | Next I want to resolve the geometry later. | Resolve the geometry later. The label decision survives. |
| The label decision survives | Can we compare the turn-five example with what happens when we resolve the geometry later? I want to be able to repeat both on the next build. | On the earlier fixture, repeat the turn-five check. Confirm idempotence and audit the decision log. Then use the newer fixture to resolve the geometry later and confirm that the label decision survives. |
| Both the earlier workflow and the turn-eight case pass | Prepare a reconciliation list showing which label edit I accepted. | Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — both appear in review, geometry stays at the base coordinates, and the label decision survives. |

### S9 — Tile package generation (add)

**Turn-1 intent:** I need a navigable offline map for an area with poor connectivity.

**Fixtures:** Package a small extent at two zooms.

**Hidden checks:** Both levels display without network access. Final exercise: Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — both sides render offline, its missing coordinate is identified, and the boundary becomes continuous.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Both levels display without network access | Control label density by zoom. | Inspect a town at both levels. The chosen classes change as specified. |
| If a border tile is blank | Show its extent and row convention. | Compare adjacent tiles across the seam. |
| The chosen classes change as specified | Limit the package footprint. | Apply a boundary polygon. Unnecessary tiles are identifiable. |
| Unnecessary tiles are identifiable | Update a changed road. | Compare tile hashes. Affected tiles refresh. |
| Affected tiles refresh | Open the bundle on a clean device. | Verify metadata, bounds and cross-tile navigation. |
| The turn-five check passes | Can I check the edges of an offline tile pack? | Package an area crossing a tile boundary. Both sides render offline. |
| Both sides render offline | Can we remove one boundary tile in a test copy? | Remove one boundary tile in a test copy. Its missing coordinate is identified. |
| If the turn-six result differs | Can we trace what happens when we package an area crossing a tile boundary? I expected this result — both sides render offline. | Repeat the turn-six test from its starting state. Confirm that both sides render offline. |
| Its missing coordinate is identified | I’d also like to regenerate only that tile. | Regenerate only that tile. The boundary becomes continuous. |
| The boundary becomes continuous | Can we keep a regression case for what happens when we regenerate only that tile? I’d like it exercised alongside the opening example. | On the earlier fixture, repeat the turn-one check. Package a small extent at two zooms. Both levels display without network access. Then use the newer fixture to regenerate only that tile and confirm that the boundary becomes continuous. |
| Both the earlier workflow and the turn-eight case pass | Give me a boundary tile checklist for the offline package. | Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — both sides render offline, its missing coordinate is identified, and the boundary becomes continuous. |

### S10 — Temporal mapping (add)

**Turn-1 intent:** Help me see how a district changed over time.

**Fixtures:** Load three dated boundaries.

**Hidden checks:** Moving the time cursor selects the intended version. Final exercise: Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — only events inside its bounds appear, timestamps change without moving the underlying instants, and boundary events enter on the intended side.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Moving the time cursor selects the intended version | Animate observations with irregular dates. | Step between events. Order follows absolute time. |
| If two revisions show at the handover | Show interval endpoint rules. | Test exactly before, at and after the transition. |
| Order follows absolute time | Compare two dates side by side. | Lock extent. A landmark occupies matching screen positions. |
| A landmark occupies matching screen positions | Include undated records deliberately. | Toggle their visibility. Dated counts stay stable. |
| Dated counts stay stable | Export a time series of map sheets. | Compare labels, dates and extents on the first and final sheets. |
| The turn-five check passes | Let me compare events just before midnight. | Filter a local day. Only events inside its bounds appear. |
| Only events inside its bounds appear | Now I’d like to switch display zone. | Switch display zone. Timestamps change without moving the underlying instants. |
| If the turn-six result differs | Can we trace what happens when we filter a local day? I expected this result — only events inside its bounds appear. | Capture the failing case, then repeat it once after the change. Confirm that only events inside its bounds appear. |
| Timestamps change without moving the underlying instants | Now help me scrub across the cutoff. | Scrub across the cutoff. Boundary events enter on the intended side. |
| Boundary events enter on the intended side | Can we keep the turn-three example working when we scrub across the cutoff? Give me a repeatable check for both. | On the earlier fixture, repeat the turn-three check. Lock extent. A landmark occupies matching screen positions. Then use the newer fixture to scrub across the cutoff and confirm that boundary events enter on the intended side. |
| Both the earlier workflow and the turn-eight case pass | Print the two local-day result lists with their cutoff instants. | Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — only events inside its bounds appear, timestamps change without moving the underlying instants, and boundary events enter on the intended side. |

[Source idea](https://github.com/ParichayMago/ink-project-ideas/blob/main/large-projects/design-engineering.md#19-offline-gis-and-map-composer)
