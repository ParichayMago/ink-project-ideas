# streamed-voxel-world-engine — Streamed voxel world engine

## Persona

Voxel engine developer who tests changes on a small, repeatable example before asking for more.

## Stack

- Language: C++
- Build: cmake -S . -B build && cmake --build build
- Test: ctest --test-dir build --output-on-failure
- Marker: CMakeLists.txt
- Starter: Start with a CMake C++ executable and a CTest smoke test that prints the project name and a local smoke check.

## Product thinking

I work as a voxel engine developer and need this tool for my local workflow. A player explores and edits a world larger than memory while changes survive unloading. Generation, meshing, lighting, collision, streaming, and persistence can disagree around chunk boundaries.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **First landscape** (add) | Give me a world I can walk through and carve a tunnel into. | Inspect both chunk meshes, collision inside the tunnel, and the view from each side. Final exercise: Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — their shared border aligns, the original terrain recurs, and the world changes reproducibly at the marked coordinate. | Carve across a chunk edge. | See S1 | None new |
| 2 | **Tools and building** (add) | I want to shape a small shelter without changing the wrong side of a wall. | Check that placement changes only the cell adjacent to the selected face. Final exercise: Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — both sides change, both sides restore their prior blocks, and the stroke returns at its original coordinates. | Aim at each face of a marked block and place an adjacent block. | See S2 | None new |
| 3 | **Streaming and light** (optimise) | Let me travel fast and come back without holes in the world or light leaking underground. | Compare terrain, light and collisions after loading settles. Final exercise: Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — both sides show propagated light, the source side darkens, and obsolete light disappears there too. | Cross the same boundary at two speeds and approach it from the opposite direction. | See S3 | None new |
| 4 | **Fluids and block updates** (add) | Make a small stream respond when I dig a channel. | Compare levels on both sides before opening the barrier and after the simulated flow settles. Final exercise: Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — stored fluid is accounted for, fluid reaches the lower channel, and the remaining distribution follows the stated flow model. | Open a barrier between a contained pool and a lower chamber. | See S4 | None new |
| 5 | **Persistent edits** (add) | I want today’s excavation to survive a long trip and a restart. | Verify saved edits, untouched terrain, and recovery from an interrupted save. Final exercise: Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — its override remains identifiable, it follows the active generation policy, and the manual block still represents the edit. | Unload edited chunks, restart and revisit with the same seed. | See S5 | None new |
| 6 | **Biome generation** (add) | Give neighboring regions distinct identities while keeping a coherent landscape. | Biome assignments follow their configured ranges. Final exercise: Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — terrain transitions continuously under the selected rule, more samples receive blended attributes, and the original boundary samples return. | Generate adjacent moisture and temperature zones. | See S6 | None new |
| 7 | **Navigation and pathfinding** (add) | Help a creature find its way through a changing voxel landscape. | Its route reaches the exit through traversable cells. Final exercise: Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — the route uses traversable blocks, a new route avoids the gap or reports no path, and the direct route becomes available. | Place a walker in a small maze. | See S7 | None new |
| 8 | **Crafting and inventories** (add) | Give gathered materials a consistent path from the world to a crafted object. | Item quantities balance across world and inventory. Final exercise: Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — the preview identifies output capacity, one craft consumes the recipe quantities, and ingredient and output counts reconcile. | Mine a marked block and craft a recipe. | See S8 | None new |
| 9 | **Distance rendering** (add) | Help me see distant terrain without loading its full detail. | The ridge stays aligned as detail changes. Final exercise: Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — its major outline aligns, no persistent hole opens between meshes, and the same ridge remains visible. | View a marked ridge through two detail levels. | See S9 | None new |
| 10 | **Shared-world editing** (add) | Let two local clients build in one world and agree on what exists. | Both see the same final blocks. Final exercise: Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — both edits appear for both peers, the chosen resolution is observable, and both clients converge on the same block state. | Edit different cells from two clients. | See S10 | None new |

## Session plans

### S1 — First landscape (add)

**Turn-1 intent:** Give me a world I can walk through and carve a tunnel into.

**Fixtures:** Carve across a chunk edge.

**Hidden checks:** Inspect both chunk meshes, collision inside the tunnel, and the view from each side. Final exercise: Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — their shared border aligns, the original terrain recurs, and the world changes reproducibly at the marked coordinate.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Break and replace a block at a chunk corner. | Inspect all adjoining meshes and collision faces. |
| If a tunnel wall remains at the seam | Refresh the neighbor mesh as well as the edited chunk. | Cross the edited boundary both ways and compare visible and collision faces. |
| Editing a seam updates both sides | Keep the player above solid ground after an edit. | Remove support while stationary and inspect the next physics tick. |
| Removing support updates player collision | Make world coordinates visible when I cross zero. | Compare adjacent block IDs across positive and negative chunk indices. |
| Chunk positions remain clear across zero | Revisit a distant copy of the same terrain seed. | Compare untouched block samples with a fresh world. |
| The turn-five check passes | Can a seeded landscape cross negative coordinates? | Inspect neighboring chunks around zero. Their shared border aligns. |
| Their shared border aligns | Help me return after visiting distant chunks. | Return after visiting distant chunks. The original terrain recurs. |
| If the turn-six result differs | Can we trace what happens when we inspect neighboring chunks around zero? I expected this result — their shared border aligns. | Record the discrepancy and retry the same steps after the fix. Confirm that their shared border aligns. |
| The original terrain recurs | Next I want to change the seed. | Change the seed. The world changes reproducibly at the marked coordinate. |
| The world changes reproducibly at the marked coordinate | Can we compare the turn-five example with what happens when we change the seed? I want to be able to repeat both on the next build. | On the earlier fixture, repeat the turn-five check. Compare untouched block samples with a fresh world. Then use the newer fixture to change the seed and confirm that the world changes reproducibly at the marked coordinate. |
| Both the earlier workflow and the turn-eight case pass | Save the seed and coordinates of the two matching border chunks. | Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — their shared border aligns, the original terrain recurs, and the world changes reproducibly at the marked coordinate. |

### S2 — Tools and building (add)

**Turn-1 intent:** I want to shape a small shelter without changing the wrong side of a wall.

**Fixtures:** Aim at each face of a marked block and place an adjacent block.

**Hidden checks:** Check that placement changes only the cell adjacent to the selected face. Final exercise: Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — both sides change, both sides restore their prior blocks, and the stroke returns at its original coordinates.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Make a reach limit predictable. | Attempt placements just inside and outside the configured range. |
| If a block lands behind the wall | Show the selected face normal and intended adjacent cell. | Place against each marked face and compare actual coordinates. |
| Reach matches the target distance | Fill a rectangular patch across chunks. | Compare expected volume and edited block count. |
| Filling across a seam edits the expected cells | Preview a large edit before I commit it. | Cancel and compare the affected chunks with their original hashes. |
| A cancelled preview leaves the world intact | Undo the shelter change while keeping an earlier tunnel. | Inspect both locations and their collision surfaces. |
| The turn-five check passes | Can I undo a brush crossing a chunk edge? | Paint one stroke across two chunks. Both sides change. |
| Both sides change | Can we undo once? | Undo once. Both sides restore their prior blocks. |
| If the turn-six result differs | Can we trace what happens when we paint one stroke across two chunks? I expected this result — both sides change. | Repeat the turn-six test from its starting state. Confirm that both sides change. |
| Both sides restore their prior blocks | I’d also like to redo after leaving the area. | Redo after leaving the area. The stroke returns at its original coordinates. |
| The stroke returns at its original coordinates | Can we keep a regression case for what happens when we redo after leaving the area? I’d like it exercised alongside the opening example. | On the earlier fixture, repeat the turn-one check. Aim at each face of a marked block and place an adjacent block. Check that placement changes only the cell adjacent to the selected face. Then use the newer fixture to redo after leaving the area and confirm that the stroke returns at its original coordinates. |
| Both the earlier workflow and the turn-eight case pass | Give me a two-chunk edit I can undo and redo as one stroke. | Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — both sides change, both sides restore their prior blocks, and the stroke returns at its original coordinates. |

### S3 — Streaming and light (optimise)

**Turn-1 intent:** Let me travel fast and come back without holes in the world or light leaking underground.

**Fixtures:** Cross the same boundary at two speeds and approach it from the opposite direction.

**Hidden checks:** Compare terrain, light and collisions after loading settles. Final exercise: Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — both sides show propagated light, the source side darkens, and obsolete light disappears there too.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Show which chunks are still loading. | Move rapidly and compare the queue with actual visible holes. |
| If daylight persists after resealing a cave | Trace the light update across the chunk boundary. | Compare settled values before opening, while open and after resealing. |
| Near and far requests are distinguishable | Update light on both sides of a new opening. | Open and reseal a cross-chunk cave and inspect interior values. |
| Cross-chunk lighting settles correctly | Keep distant terrain from blocking nearby requests. | Teleport and observe near-chunk readiness. |
| Teleporting prioritizes the nearby terrain | Travel the same route twice. | Compare terrain and final light values after work settles. |
| The turn-five check passes | Can light update after a distant chunk reloads? | Place a light beside a chunk boundary. Both sides show propagated light. |
| Both sides show propagated light | Now I’d like to unload the neighboring chunk and remove the light. | Unload the neighboring chunk and remove the light. The source side darkens. |
| If the turn-six result differs | Can we trace what happens when we place a light beside a chunk boundary? I expected this result — both sides show propagated light. | Capture the failing case, then repeat it once after the change. Confirm that both sides show propagated light. |
| The source side darkens | Now help me reload the neighbor. | Reload the neighbor. Obsolete light disappears there too. |
| Obsolete light disappears there too | Can we keep the turn-three example working when we reload the neighbor? Give me a repeatable check for both. | On the earlier fixture, repeat the turn-three check. Open and reseal a cross-chunk cave and inspect interior values. Then use the newer fixture to reload the neighbor and confirm that obsolete light disappears there too. |
| Both the earlier workflow and the turn-eight case pass | Show the boundary lighting before removal and after the neighbor reloads. | Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — both sides show propagated light, the source side darkens, and obsolete light disappears there too. |

### S4 — Fluids and block updates (add)

**Turn-1 intent:** Make a small stream respond when I dig a channel.

**Fixtures:** Open a barrier between a contained pool and a lower chamber.

**Hidden checks:** Compare levels on both sides before opening the barrier and after the simulated flow settles. Final exercise: Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — stored fluid is accounted for, fluid reaches the lower channel, and the remaining distribution follows the stated flow model.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Show where the next fluid update will go. | Step across a slope and inspect the propagation order. |
| If a stream stops at a chunk edge | Carry the pending fluid update into the neighboring chunk. | Compare a seam-spanning channel with an identical interior channel. |
| Fluid advances in the expected order | Keep fluid from crossing a sealed diagonal corner. | Inspect both cells after settling. |
| Sealed corners contain it | Continue updates across a chunk boundary. | Compare a seam-spanning channel with the same shape inside one chunk. |
| Cross-chunk flow matches the interior case | Pause and resume a flowing world. | Compare settled levels and pending updates with an uninterrupted run. |
| The turn-five check passes | Can a fluid settle in a closed basin? | Pour a finite fixture volume into a stepped basin. Stored fluid is accounted for. |
| Stored fluid is accounted for | What happens if we open a side outlet? | Open a side outlet. Fluid reaches the lower channel. |
| If the turn-six result differs | Can we trace what happens when we pour a finite fixture volume into a stepped basin? I expected this result — stored fluid is accounted for. | Keep the original input and rerun the smallest failing step after the repair. Confirm that stored fluid is accounted for. |
| Fluid reaches the lower channel | Can we close it and advance fixed ticks? | Close it and advance fixed ticks. The remaining distribution follows the stated flow model. |
| The remaining distribution follows the stated flow model | Let’s keep a regression for the turn-four change alongside this case. It should catch a change where we close it and advance fixed ticks and lose the expected result. | On the earlier fixture, repeat the turn-four check. Compare a seam-spanning channel with the same shape inside one chunk. Then use the newer fixture to close it and advance fixed ticks and confirm that the remaining distribution follows the stated flow model. |
| Both the earlier workflow and the turn-eight case pass | Give me a basin balance for the open and closed outlet states. | Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — stored fluid is accounted for, fluid reaches the lower channel, and the remaining distribution follows the stated flow model. |

### S5 — Persistent edits (add)

**Turn-1 intent:** I want today’s excavation to survive a long trip and a restart.

**Fixtures:** Unload edited chunks, restart and revisit with the same seed.

**Hidden checks:** Verify saved edits, untouched terrain, and recovery from an interrupted save. Final exercise: Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — its override remains identifiable, it follows the active generation policy, and the manual block still represents the edit.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Store just the edits needed to reconstruct my world. | Compare a newly generated chunk and an edited neighbor after reload. |
| If an excavation resets after unloading | Show which edited chunks were actually written. | Reload from the same seed and compare changed and untouched sample blocks. |
| Generated and edited blocks reload correctly | Handle an older world-generator version explicitly. | Open a saved fixture with a changed generation rule and inspect its policy. |
| Generator version changes are handled explicitly | Protect the last complete state when saving is interrupted. | Stop a disposable save and verify coherent chunk contents. |
| An interrupted save remains recoverable | Revisit the shelter and stream after a restart. | Compare edited blocks, collision, lighting and pending fluid state. |
| The turn-five check passes | Can an edited block survive a generator change? | Mark one manual edit before changing generator settings. Its override remains identifiable. |
| Its override remains identifiable | Help me reload an untouched neighboring chunk. | Reload an untouched neighboring chunk. It follows the active generation policy. |
| If the turn-six result differs | Can we trace what happens when we mark one manual edit before changing generator settings? I expected this result — its override remains identifiable. | Record the discrepancy and retry the same steps after the fix. Confirm that its override remains identifiable. |
| It follows the active generation policy | Next I want to restore the old generator. | Restore the old generator. The manual block still represents the edit. |
| The manual block still represents the edit | Can we compare the turn-five example with what happens when we restore the old generator? I want to be able to repeat both on the next build. | On the earlier fixture, repeat the turn-five check. Compare edited blocks, collision, lighting and pending fluid state. Then use the newer fixture to restore the old generator and confirm that the manual block still represents the edit. |
| Both the earlier workflow and the turn-eight case pass | Show me which reloaded blocks came from generation and which from edits. | Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — its override remains identifiable, it follows the active generation policy, and the manual block still represents the edit. |

### S6 — Biome generation (add)

**Turn-1 intent:** Give neighboring regions distinct identities while keeping a coherent landscape.

**Fixtures:** Generate adjacent moisture and temperature zones.

**Hidden checks:** Biome assignments follow their configured ranges. Final exercise: Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — terrain transitions continuously under the selected rule, more samples receive blended attributes, and the original boundary samples return.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Biome assignments follow their configured ranges | Blend terrain at a boundary. | Inspect a cross-section. Heights transition without an artificial seam. |
| If biomes split at chunk edges | Sample global coordinates along both sides. | Compare neighboring values in independently generated chunks. |
| Heights transition without an artificial seam | Add rare landmarks deterministically. | Regenerate in reverse chunk order. Landmark locations match. |
| Landmark locations match | Change the generator version. | Open an older world. Version handling is explicit. |
| Version handling is explicit | Export a seed atlas. | Compare sampled biomes and landmarks with in-world coordinates. |
| The turn-five check passes | Can neighboring biomes share a riverbank? | Inspect a fixed boundary transect. Terrain transitions continuously under the selected rule. |
| Terrain transitions continuously under the selected rule | Can we widen the transition band? | Widen the transition band. More samples receive blended attributes. |
| If the turn-six result differs | Can we trace what happens when we inspect a fixed boundary transect? I expected this result — terrain transitions continuously under the selected rule. | Repeat the turn-six test from its starting state. Confirm that terrain transitions continuously under the selected rule. |
| More samples receive blended attributes | I’d also like to shrink it back. | Shrink it back. The original boundary samples return. |
| The original boundary samples return | Can we keep a regression case for what happens when we shrink it back? I’d like it exercised alongside the opening example. | On the earlier fixture, repeat the turn-one check. Generate adjacent moisture and temperature zones. Biome assignments follow their configured ranges. Then use the newer fixture to shrink it back and confirm that the original boundary samples return. |
| Both the earlier workflow and the turn-eight case pass | Give me a repeatable terrain transect across the biome blend. | Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — terrain transitions continuously under the selected rule, more samples receive blended attributes, and the original boundary samples return. |

### S7 — Navigation and pathfinding (add)

**Turn-1 intent:** Help a creature find its way through a changing voxel landscape.

**Fixtures:** Place a walker in a small maze.

**Hidden checks:** Its route reaches the exit through traversable cells. Final exercise: Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — the route uses traversable blocks, a new route avoids the gap or reports no path, and the direct route becomes available.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Its route reaches the exit through traversable cells | Climb steps within a chosen limit. | Raise one step. The route changes at the limit. |
| If the walker clips a low ceiling | Show clearance considered during the search. | Compare corridors one and two blocks tall. |
| The route changes at the limit | React to a blocked tunnel. | Place a block ahead. The path is repaired or reported unreachable. |
| The path is repaired or reported unreachable | Cross a streaming boundary. | Load a neighboring chunk. Navigation connects matching portals. |
| Navigation connects matching portals | Replay a recorded walk. | Compare chosen path, movement constraints and final position. |
| The turn-five check passes | Can a route adapt after a bridge is removed? | Find a path across a one-block bridge. The route uses traversable blocks. |
| The route uses traversable blocks | Now I’d like to remove one bridge block. | Remove one bridge block. A new route avoids the gap or reports no path. |
| If the turn-six result differs | Can we trace what happens when we find a path across a one-block bridge? I expected this result — the route uses traversable blocks. | Capture the failing case, then repeat it once after the change. Confirm that the route uses traversable blocks. |
| A new route avoids the gap or reports no path | Now help me rebuild the bridge. | Rebuild the bridge. The direct route becomes available. |
| The direct route becomes available | Can we keep the turn-three example working when we rebuild the bridge? Give me a repeatable check for both. | On the earlier fixture, repeat the turn-three check. Place a block ahead. The path is repaired or reported unreachable. Then use the newer fixture to rebuild the bridge and confirm that the direct route becomes available. |
| Both the earlier workflow and the turn-eight case pass | Save a route comparison with the bridge intact, removed and rebuilt. | Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — the route uses traversable blocks, a new route avoids the gap or reports no path, and the direct route becomes available. |

### S8 — Crafting and inventories (add)

**Turn-1 intent:** Give gathered materials a consistent path from the world to a crafted object.

**Fixtures:** Mine a marked block and craft a recipe.

**Hidden checks:** Item quantities balance across world and inventory. Final exercise: Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — the preview identifies output capacity, one craft consumes the recipe quantities, and ingredient and output counts reconcile.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Item quantities balance across world and inventory | Handle a full inventory. | Pick up an item. Leftovers remain accounted for. |
| If a move creates a second stack | Trace the source and destination transaction. | Move a partial stack into an almost-full slot. |
| Leftovers remain accounted for | Combine alternative ingredients. | Try two valid recipes. Exactly the selected items are consumed. |
| Exactly the selected items are consumed | Craft a batch near a resource limit. | Inspect actual output. No negative stacks occur. |
| No negative stacks occur | Save during an inventory operation. | Reopen and reconcile all items against the last completed transaction. |
| The turn-five check passes | Can a full inventory cancel a craft safely? | Fill all slots before crafting. The preview identifies output capacity. |
| The preview identifies output capacity | What happens if we free a suitable slot? | Free a suitable slot. One craft consumes the recipe quantities. |
| If the turn-six result differs | Can we trace what happens when we fill all slots before crafting? I expected this result — the preview identifies output capacity. | Keep the original input and rerun the smallest failing step after the repair. Confirm that the preview identifies output capacity. |
| One craft consumes the recipe quantities | Can we undo or reverse in a test copy? | Undo or reverse in a test copy. Ingredient and output counts reconcile. |
| Ingredient and output counts reconcile | Let’s keep a regression for the turn-four change alongside this case. It should catch a change where we undo or reverse in a test copy and lose the expected result. | On the earlier fixture, repeat the turn-four check. Inspect actual output. No negative stacks occur. Then use the newer fixture to undo or reverse in a test copy and confirm that ingredient and output counts reconcile. |
| Both the earlier workflow and the turn-eight case pass | Give me inventory counts before and after the once-blocked craft. | Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — the preview identifies output capacity, one craft consumes the recipe quantities, and ingredient and output counts reconcile. |

### S9 — Distance rendering (add)

**Turn-1 intent:** Help me see distant terrain without loading its full detail.

**Fixtures:** View a marked ridge through two detail levels.

**Hidden checks:** The ridge stays aligned as detail changes. Final exercise: Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — its major outline aligns, no persistent hole opens between meshes, and the same ridge remains visible.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| The ridge stays aligned as detail changes | Blend detail transitions. | Cross a threshold slowly. Abrupt changes can be measured or reduced. |
| If cracks appear between levels | Show neighboring mesh edge resolutions. | Move the camera along one coarse-to-fine seam. |
| Abrupt changes can be measured or reduced | Prioritize the direction of travel. | Turn rapidly. Nearby visible chunks become ready first. |
| Nearby visible chunks become ready first | Respect a geometry budget. | Increase viewing distance. Measured mesh use stays bounded. |
| Measured mesh use stays bounded | Revisit altered distant terrain. | Confirm the far representation reflects an edited near chunk. |
| The turn-five check passes | Can far terrain agree with nearby silhouettes? | Mark a ridge visible at two detail levels. Its major outline aligns. |
| Its major outline aligns | Help me cross the detail transition slowly. | Cross the detail transition slowly. No persistent hole opens between meshes. |
| If the turn-six result differs | Can we trace what happens when we mark a ridge visible at two detail levels? I expected this result — its major outline aligns. | Record the discrepancy and retry the same steps after the fix. Confirm that its major outline aligns. |
| No persistent hole opens between meshes | Next I want to return from the opposite direction. | Return from the opposite direction. The same ridge remains visible. |
| The same ridge remains visible | Can we compare the turn-five example with what happens when we return from the opposite direction? I want to be able to repeat both on the next build. | On the earlier fixture, repeat the turn-five check. Confirm the far representation reflects an edited near chunk. Then use the newer fixture to return from the opposite direction and confirm that the same ridge remains visible. |
| Both the earlier workflow and the turn-eight case pass | Show me the ridge silhouette on both sides of the detail transition. | Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — its major outline aligns, no persistent hole opens between meshes, and the same ridge remains visible. |

### S10 — Shared-world editing (add)

**Turn-1 intent:** Let two local clients build in one world and agree on what exists.

**Fixtures:** Edit different cells from two clients.

**Hidden checks:** Both see the same final blocks. Final exercise: Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — both edits appear for both peers, the chosen resolution is observable, and both clients converge on the same block state.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Both see the same final blocks | Handle a late edit. | Delay one client message. The conflict policy chooses a coherent result. |
| If simultaneous edits duplicate a drop | Trace accepted edit IDs. | Submit two edits to one block and reconcile item and world state. |
| The conflict policy chooses a coherent result | Reconnect after missing chunk updates. | Compare hashes. The returning client catches up. |
| The returning client catches up | Undo an edit with another player nearby. | Inspect surrounding edits. Unrelated work is retained. |
| Unrelated work is retained | Replay a shared build session. | Compare world snapshots and item counts across both clients. |
| The turn-five check passes | Can two builders edit adjoining chunks? | Place blocks on opposite sides of a shared border. Both edits appear for both peers. |
| Both edits appear for both peers | Can we edit the same block concurrently? | Edit the same block concurrently. The chosen resolution is observable. |
| If the turn-six result differs | Can we trace what happens when we place blocks on opposite sides of a shared border? I expected this result — both edits appear for both peers. | Repeat the turn-six test from its starting state. Confirm that both edits appear for both peers. |
| The chosen resolution is observable | I’d also like to reconnect the delayed peer. | Reconnect the delayed peer. Both clients converge on the same block state. |
| Both clients converge on the same block state | Can we keep a regression case for what happens when we reconnect the delayed peer? I’d like it exercised alongside the opening example. | On the earlier fixture, repeat the turn-one check. Edit different cells from two clients. Both see the same final blocks. Then use the newer fixture to reconnect the delayed peer and confirm that both clients converge on the same block state. |
| Both the earlier workflow and the turn-eight case pass | Give me both clients’ final chunk views after the contested edit. | Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — both edits appear for both peers, the chosen resolution is observable, and both clients converge on the same block state. |

[Source idea](https://github.com/ParichayMago/ink-project-ideas/blob/main/large-projects/simulation.md#46-streamed-voxel-world-engine)
