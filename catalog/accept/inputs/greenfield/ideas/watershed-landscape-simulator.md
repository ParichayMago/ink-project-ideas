# watershed-landscape-simulator — Watershed landscape simulator

## Persona

Watershed modeler who tests changes on a small, repeatable example before asking for more.

## Stack

- Language: Python
- Build: python3 -m compileall -q src
- Test: python3 -m unittest discover -s tests
- Marker: pyproject.toml
- Starter: Start with a pyproject.toml, src/main.py, and a unittest folder that prints the project name and a local smoke check.

## Product thinking

I work as a watershed modeler and need this tool for my local workflow. A world builder sculpts terrain and explores where rainfall pools, spills, and cuts channels. Flow routing, numerical stability, erosion, boundary conditions, and conservation interact over many simulation steps.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Route a rainfall** (add) | Show me where a storm goes on a terrain I can edit. | Check downhill flow and compare input volume with stored water plus outlet discharge. Final exercise: Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — input volume equals depth times total area, water remains in modeled storage or declared losses, and discharged volume is accounted for in the balance. | Rain on an impermeable tilted plane. | See S1 | None new |
| 2 | **Storm inputs and soils** (add) | I want a short cloudburst and a long drizzle to produce meaningfully different runs. | Check integrated rain volume agrees before comparing the runoff curves. Final exercise: Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — rainfall totals equal the two pulse depths, input rainfall total stays fixed, and runoff responds while the water balance closes. | Compare two equal-volume rain schedules on a small basin. | See S2 | None new |
| 3 | **Basins and erosion** (add) | Let a pond fill and spill over its lowest rim, then show what changes downstream. | Verify the spill threshold, then enable erosion and track transported sediment. Final exercise: Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — sediment yields are distinguishable, the modeled erosion response is traceable, and their sediment mass reconciles with sources and export. | Use a bowl with a known notch and turn off erosion first. | See S3 | None new |
| 4 | **Gauges and catchments** (add) | Help me understand which part of a landscape feeds an outlet. | Send a distinct rainfall pulse into one branch and verify it reaches the expected gauge. Final exercise: Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — the downstream catchment includes the upstream one, the downstream series reflects it after routing, and nested area differences match the intervening cells. | Place a gauge on each branch above their confluence. | See S4 | None new |
| 5 | **Compare landscapes** (add) | Let me replay the same storm before and after moving an embankment. | Compare outlet hydrographs, mass-balance error and repeatability at a smaller time step. Final exercise: Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — the same storm drives both runs, plotted series retain their scenario identities, and matched inputs reproduce the baseline within tolerance. | Run both scenarios from saved inputs. | See S5 | None new |
| 6 | **Snow storage and melt** (add) | I want to follow water that arrives as snow and reaches the stream later. | The water budget gains snow storage before runoff. Final exercise: Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — melt reduces stored snow, the remaining pack persists under the model, and melt never exceeds available snow water. | Apply cold precipitation to a simple basin. | See S6 | None new |
| 7 | **Groundwater and baseflow** (add) | Help me model a stream that keeps flowing after rain stops. | Discharge persists after rainfall ends. Final exercise: Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — discharge continues during dry ticks, the drain-down follows the revised model, and released water plus remaining storage matches the input. | Feed a simple underground reservoir. | See S7 | None new |
| 8 | **River cross-sections** (add) | Help me inspect how a channel’s shape affects modeled water levels. | Wetted area follows width times depth. Final exercise: Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — wetted areas differ at the same depth, wetted width changes at the bench, and geometry returns to its earlier area. | Use a rectangular cross-section. | See S8 | None new |
| 9 | **Calibration and holdout** (add) | Help me tune this educational basin model against a supplied synthetic gauge record. | Error decreases from the initial guess. Final exercise: Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — held-out observations stay outside the fit, fitted parameters stay fixed, and its evaluation changes independently. | Fit one parameter to a generated reference hydrograph. | See S9 | None new |
| 10 | **Ensemble uncertainty** (add) | Show me how much the predicted flood outline depends on uncertain inputs. | Identical seeds reproduce the same member inputs. Final exercise: Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — one member can be rerun, results match by member identity, and summary quantiles update against the remaining members. | Run a small seeded ensemble. | See S10 | None new |

## Session plans

### S1 — Route a rainfall (add)

**Turn-1 intent:** Show me where a storm goes on a terrain I can edit.

**Fixtures:** Rain on an impermeable tilted plane.

**Hidden checks:** Check downhill flow and compare input volume with stored water plus outlet discharge. Final exercise: Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — input volume equals depth times total area, water remains in modeled storage or declared losses, and discharged volume is accounted for in the balance.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Show me which edge drains each cell. | Use a uniform tilted plane and inspect flow direction. |
| If water disappears off the slope | Account for storage and discharge on each boundary. | Compare cumulative rainfall with stored and discharged volume on a closed/open edge pair. |
| Water flows downhill on the reference plane | Let me change one boundary from sealed to open. | Compare water retained and discharged. |
| The outlet follows its boundary condition | Track water that remains after the rain stops. | Reconcile input, storage and outflow. |
| The water budget closes after rainfall ends | Repeat a storm on the same initial terrain. | Compare the final depth map and outlet volume. |
| The turn-five check passes | Can I balance rainfall on a tiny basin? | Rain uniformly on four equal cells. Input volume equals depth times total area. |
| Input volume equals depth times total area | Can we seal the outlet? | Seal the outlet. Water remains in modeled storage or declared losses. |
| If the turn-six result differs | Can we trace what happens when we rain uniformly on four equal cells? I expected this result — input volume equals depth times total area. | Repeat the turn-six test from its starting state. Confirm that input volume equals depth times total area. |
| Water remains in modeled storage or declared losses | I’d also like to reopen the outlet. | Reopen the outlet. Discharged volume is accounted for in the balance. |
| Discharged volume is accounted for in the balance | Can we keep a regression case for what happens when we reopen the outlet? I’d like it exercised alongside the opening example. | On the earlier fixture, repeat the turn-one check. Rain on an impermeable tilted plane. Check downhill flow and compare input volume with stored water plus outlet discharge. Then use the newer fixture to reopen the outlet and confirm that discharged volume is accounted for in the balance. |
| Both the earlier workflow and the turn-eight case pass | Give me a water budget for the four-cell basin. | Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — input volume equals depth times total area, water remains in modeled storage or declared losses, and discharged volume is accounted for in the balance. |

### S2 — Storm inputs and soils (add)

**Turn-1 intent:** I want a short cloudburst and a long drizzle to produce meaningfully different runs.

**Fixtures:** Compare two equal-volume rain schedules on a small basin.

**Hidden checks:** Check integrated rain volume agrees before comparing the runoff curves. Final exercise: Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — rainfall totals equal the two pulse depths, input rainfall total stays fixed, and runoff responds while the water balance closes.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Paint rain onto just one patch. | Integrate input volume over the marked area. |
| If two equal-volume storms yield unexplained totals | Show how forcing was integrated over area and time. | Sum applied rainfall before comparing runoff and absorption. |
| Applied water matches the selected area | Give one soil a bounded infiltration rate. | Compare expected absorbed volume during a uniform shower. |
| Soil absorbs the intended amount | Show when saturated ground starts shedding water. | Fill the storage then inspect runoff onset. |
| Saturation produces measurable runoff | Replay a saved storm without repainting it. | Compare the time series and integrated input. |
| The turn-five check passes | Can a dry interval separate two storms? | Apply two pulses separated by zero rain. Rainfall totals equal the two pulse depths. |
| Rainfall totals equal the two pulse depths | Now I’d like to lengthen only the dry interval. | Lengthen only the dry interval. Input rainfall total stays fixed. |
| If the turn-six result differs | Can we trace what happens when we apply two pulses separated by zero rain? I expected this result — rainfall totals equal the two pulse depths. | Capture the failing case, then repeat it once after the change. Confirm that rainfall totals equal the two pulse depths. |
| Input rainfall total stays fixed | Now help me increase soil storage. | Increase soil storage. Runoff responds while the water balance closes. |
| Runoff responds while the water balance closes | Can we keep the turn-three example working when we increase soil storage? Give me a repeatable check for both. | On the earlier fixture, repeat the turn-three check. Compare expected absorbed volume during a uniform shower. Then use the newer fixture to increase soil storage and confirm that runoff responds while the water balance closes. |
| Both the earlier workflow and the turn-eight case pass | Put both storm pulses and the intervening soil storage on one chart. | Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — rainfall totals equal the two pulse depths, input rainfall total stays fixed, and runoff responds while the water balance closes. |

### S3 — Basins and erosion (add)

**Turn-1 intent:** Let a pond fill and spill over its lowest rim, then show what changes downstream.

**Fixtures:** Use a bowl with a known notch and turn off erosion first.

**Hidden checks:** Verify the spill threshold, then enable erosion and track transported sediment. Final exercise: Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — sediment yields are distinguishable, the modeled erosion response is traceable, and their sediment mass reconciles with sources and export.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Show the first spill at the notch. | Locate initial outlet flow relative to rim height. |
| If a pond spills below the notch | Trace the first connected path to the outlet. | Start below the known rim and inspect the first overflowing cell and water elevation. |
| Spilling starts at the notch | Keep a sediment budget alongside the water budget. | Compare eroded material, deposits and exported sediment. |
| Sediment is accounted for | Let me lock a patch of bedrock. | Erode around it and measure change inside and outside. |
| Protected bedrock resists erosion | Halve the time step and replay the basin. | Compare spill onset and total transported sediment. |
| The turn-five check passes | Can I isolate an eroding slope. | Apply the same storm to bare and protected slopes. Sediment yields are distinguishable. |
| Sediment yields are distinguishable | What happens if we reduce slope on the bare case? | Reduce slope on the bare case. The modeled erosion response is traceable. |
| If the turn-six result differs | Can we trace what happens when we apply the same storm to bare and protected slopes? I expected this result — sediment yields are distinguishable. | Keep the original input and rerun the smallest failing step after the repair. Confirm that sediment yields are distinguishable. |
| The modeled erosion response is traceable | Can we compare downstream deposits? | Compare downstream deposits. Their sediment mass reconciles with sources and export. |
| Their sediment mass reconciles with sources and export | Let’s keep a regression for the turn-four change alongside this case. It should catch a change where we compare downstream deposits and lose the expected result. | On the earlier fixture, repeat the turn-four check. Erode around it and measure change inside and outside. Then use the newer fixture to compare downstream deposits and confirm that their sediment mass reconciles with sources and export. |
| Both the earlier workflow and the turn-eight case pass | Show me sediment sources, downstream deposits and outlet export together. | Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — sediment yields are distinguishable, the modeled erosion response is traceable, and their sediment mass reconciles with sources and export. |

### S4 — Gauges and catchments (add)

**Turn-1 intent:** Help me understand which part of a landscape feeds an outlet.

**Fixtures:** Place a gauge on each branch above their confluence.

**Hidden checks:** Send a distinct rainfall pulse into one branch and verify it reaches the expected gauge. Final exercise: Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — the downstream catchment includes the upstream one, the downstream series reflects it after routing, and nested area differences match the intervening cells.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Plot both hydrographs on the same clock. | Compare a marked pulse arrival on each branch. |
| If two gauges disagree on elapsed time | Keep station metadata separate from the common simulation clock. | Track one marked pulse past both gauges and compare timestamps. |
| Both gauges use the same clock | Move a gauge downstream without losing its earlier readings. | Inspect location history and timestamp range. |
| A moved gauge retains its location history | Outline the contributing cells on a simple ridge. | Compare the selected catchment with a hand-labeled grid. |
| The catchment matches the simple ridge | Export readings for independent analysis. | Integrate discharge from the file and compare it with reported volume. |
| The turn-five check passes | Can nested gauges avoid double counting? | Place one gauge upstream of another. The downstream catchment includes the upstream one. |
| The downstream catchment includes the upstream one | Help me add local inflow between them. | Add local inflow between them. The downstream series reflects it after routing. |
| If the turn-six result differs | Can we trace what happens when we place one gauge upstream of another? I expected this result — the downstream catchment includes the upstream one. | Record the discrepancy and retry the same steps after the fix. Confirm that the downstream catchment includes the upstream one. |
| The downstream series reflects it after routing | Next I want to compare incremental contributing areas. | Compare incremental contributing areas. Nested area differences match the intervening cells. |
| Nested area differences match the intervening cells | Can we compare the turn-five example with what happens when we compare incremental contributing areas? I want to be able to repeat both on the next build. | On the earlier fixture, repeat the turn-five check. Integrate discharge from the file and compare it with reported volume. Then use the newer fixture to compare incremental contributing areas and confirm that nested area differences match the intervening cells. |
| Both the earlier workflow and the turn-eight case pass | Give me a nested-gauge report separating total from incremental catchment area. | Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — the downstream catchment includes the upstream one, the downstream series reflects it after routing, and nested area differences match the intervening cells. |

### S5 — Compare landscapes (add)

**Turn-1 intent:** Let me replay the same storm before and after moving an embankment.

**Fixtures:** Run both scenarios from saved inputs.

**Hidden checks:** Compare outlet hydrographs, mass-balance error and repeatability at a smaller time step. Final exercise: Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — the same storm drives both runs, plotted series retain their scenario identities, and matched inputs reproduce the baseline within tolerance.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Clone the exact starting state before moving the embankment. | Check terrain and water fields agree outside the edited cells. |
| If rerunning the unchanged baseline gives another curve | Include its starting water field and rainfall schedule in the scenario. | Compare two untouched baseline hydrographs before testing the edit. |
| Both scenarios share an initial state | Show the first moment two scenarios diverge. | Compare runoff and storage at successive times. |
| The first divergence is identifiable | Separate numerical drift from a changed outlet response. | Repeat both scenarios at finer resolution. |
| A resolution check separates solver error from the intervention | Package the comparison for another user. | Reopen and compare forcing, boundary settings and outlet curves. |
| The turn-five check passes | Can I compare land cover at fixed rainfall? | Duplicate a basin and change cover on one patch. The same storm drives both runs. |
| The same storm drives both runs | Can we swap plot colors? | Swap plot colors. Plotted series retain their scenario identities. |
| If the turn-six result differs | Can we trace what happens when we duplicate a basin and change cover on one patch? I expected this result — the same storm drives both runs. | Repeat the turn-six test from its starting state. Confirm that the same storm drives both runs. |
| Plotted series retain their scenario identities | I’d also like to undo only the cover edit. | Undo only the cover edit. Matched inputs reproduce the baseline within tolerance. |
| Matched inputs reproduce the baseline within tolerance | Can we keep a regression case for what happens when we undo only the cover edit? I’d like it exercised alongside the opening example. | On the earlier fixture, repeat the turn-one check. Run both scenarios from saved inputs. Compare outlet hydrographs, mass-balance error and repeatability at a smaller time step. Then use the newer fixture to undo only the cover edit and confirm that matched inputs reproduce the baseline within tolerance. |
| Both the earlier workflow and the turn-eight case pass | Give me a scenario comparison keyed to the same rainfall series. | Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — the same storm drives both runs, plotted series retain their scenario identities, and matched inputs reproduce the baseline within tolerance. |

### S6 — Snow storage and melt (add)

**Turn-1 intent:** I want to follow water that arrives as snow and reaches the stream later.

**Fixtures:** Apply cold precipitation to a simple basin.

**Hidden checks:** The water budget gains snow storage before runoff. Final exercise: Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — melt reduces stored snow, the remaining pack persists under the model, and melt never exceeds available snow water.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| The water budget gains snow storage before runoff | Vary temperature across elevations. | Compare bands. Melt begins according to the chosen temperature model. |
| If snow creates water on melting | Show snow-water equivalent before and after melt. | Warm an isolated snowpack without adding precipitation. |
| Melt begins according to the chosen temperature model | Add rain on existing snow. | Inspect inputs. Rain and released melt are recorded separately. |
| Rain and released melt are recorded separately | Refreeze part of the meltwater. | Compare stores. Total water remains accounted for. |
| Total water remains accounted for | Export a seasonal run. | Reconcile snowfall, snow storage, melt and outlet discharge. |
| The turn-five check passes | Can snow survive a brief thaw? | Warm a snowpack for one interval. Melt reduces stored snow. |
| Melt reduces stored snow | Now I’d like to refreeze before complete melt. | Refreeze before complete melt. The remaining pack persists under the model. |
| If the turn-six result differs | Can we trace what happens when we warm a snowpack for one interval? I expected this result — melt reduces stored snow. | Capture the failing case, then repeat it once after the change. Confirm that melt reduces stored snow. |
| The remaining pack persists under the model | Now help me warm until the pack empties. | Warm until the pack empties. Melt never exceeds available snow water. |
| Melt never exceeds available snow water | Can we keep the turn-three example working when we warm until the pack empties? Give me a repeatable check for both. | On the earlier fixture, repeat the turn-three check. Inspect inputs. Rain and released melt are recorded separately. Then use the newer fixture to warm until the pack empties and confirm that melt never exceeds available snow water. |
| Both the earlier workflow and the turn-eight case pass | Prepare a snow water balance through thaw, refreeze and final melt. | Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — melt reduces stored snow, the remaining pack persists under the model, and melt never exceeds available snow water. |

### S7 — Groundwater and baseflow (add)

**Turn-1 intent:** Help me model a stream that keeps flowing after rain stops.

**Fixtures:** Feed a simple underground reservoir.

**Hidden checks:** Discharge persists after rainfall ends. Final exercise: Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — discharge continues during dry ticks, the drain-down follows the revised model, and released water plus remaining storage matches the input.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Discharge persists after rainfall ends | Separate fast and slow pathways. | Compare pulse responses. The slow branch peaks later. |
| If baseflow exceeds stored water | Show reservoir inflow, storage and outflow per step. | Drain one isolated known volume. |
| The slow branch peaks later | Vary permeability by region. | Inspect recharge. The intended region receives the changed flux. |
| The intended region receives the changed flux | Start from a wet initial condition. | Rerun the same storm. Baseflow differences follow initial storage. |
| Baseflow differences follow initial storage | Report the coupled water balance. | Compare surface, subsurface and outlet totals. |
| The turn-five check passes | Let me inspect recession after rain stops. | Feed a linear groundwater store once. Discharge continues during dry ticks. |
| Discharge continues during dry ticks | What happens if we halve the recession coefficient? | Halve the recession coefficient. The drain-down follows the revised model. |
| If the turn-six result differs | Can we trace what happens when we feed a linear groundwater store once? I expected this result — discharge continues during dry ticks. | Keep the original input and rerun the smallest failing step after the repair. Confirm that discharge continues during dry ticks. |
| The drain-down follows the revised model | Can we integrate the outflow? | Integrate the outflow. Released water plus remaining storage matches the input. |
| Released water plus remaining storage matches the input | Let’s keep a regression for the turn-four change alongside this case. It should catch a change where we integrate the outflow and lose the expected result. | On the earlier fixture, repeat the turn-four check. Rerun the same storm. Baseflow differences follow initial storage. Then use the newer fixture to integrate the outflow and confirm that released water plus remaining storage matches the input. |
| Both the earlier workflow and the turn-eight case pass | Plot the dry recession and its cumulative released volume. | Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — discharge continues during dry ticks, the drain-down follows the revised model, and released water plus remaining storage matches the input. |

### S8 — River cross-sections (add)

**Turn-1 intent:** Help me inspect how a channel’s shape affects modeled water levels.

**Fixtures:** Use a rectangular cross-section.

**Hidden checks:** Wetted area follows width times depth. Final exercise: Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — wetted areas differ at the same depth, wetted width changes at the bench, and geometry returns to its earlier area.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Wetted area follows width times depth | Add a compound floodplain section. | Raise the level. Area increases after the bank threshold. |
| If depth is measured from the wrong datum | Show bed and water elevations together. | Check three known water heights. |
| Area increases after the bank threshold | Interpolate two surveyed sections. | Inspect intermediate geometry. Elevations use a common datum. |
| Elevations use a common datum | Track a chosen cross-section over time. | Compare stage and flow. Both use the same sampling clock. |
| Both use the same sampling clock | Export a channel profile. | Recompute area and wetted perimeter for selected sections. |
| The turn-five check passes | Can two channels carry the same stage differently? | Compare a narrow and wide section. Wetted areas differ at the same depth. |
| Wetted areas differ at the same depth | Help me raise stage above a floodplain bench. | Raise stage above a floodplain bench. Wetted width changes at the bench. |
| If the turn-six result differs | Can we trace what happens when we compare a narrow and wide section? I expected this result — wetted areas differ at the same depth. | Record the discrepancy and retry the same steps after the fix. Confirm that wetted areas differ at the same depth. |
| Wetted width changes at the bench | Next I want to lower stage again. | Lower stage again. Geometry returns to its earlier area. |
| Geometry returns to its earlier area | Can we compare the turn-five example with what happens when we lower stage again? I want to be able to repeat both on the next build. | On the earlier fixture, repeat the turn-five check. Recompute area and wetted perimeter for selected sections. Then use the newer fixture to lower stage again and confirm that geometry returns to its earlier area. |
| Both the earlier workflow and the turn-eight case pass | Give me a stage-area plot with the floodplain bench labeled. | Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — wetted areas differ at the same depth, wetted width changes at the bench, and geometry returns to its earlier area. |

### S9 — Calibration and holdout (add)

**Turn-1 intent:** Help me tune this educational basin model against a supplied synthetic gauge record.

**Fixtures:** Fit one parameter to a generated reference hydrograph.

**Hidden checks:** Error decreases from the initial guess. Final exercise: Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — held-out observations stay outside the fit, fitted parameters stay fixed, and its evaluation changes independently.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Error decreases from the initial guess | Choose a calibration interval. | Hold out the final storm. It contributes no fitting samples. |
| If the fit improves only by changing storm volume | Separate forcing inputs from adjustable parameters. | Recheck input volume and fitted values. |
| It contributes no fitting samples | Compare timing and volume error separately. | Shift a reference curve. The two metrics distinguish the change. |
| The two metrics distinguish the change | Bound a physically meaningful parameter. | Fit a difficult case. The reported value stays in range. |
| The reported value stays in range | Reopen the experiment. | Reproduce calibration and holdout results from saved inputs. |
| The turn-five check passes | Can calibration respect an unseen storm? | Fit parameters using only two training events. Held-out observations stay outside the fit. |
| Held-out observations stay outside the fit | Can we alter only the holdout observations? | Alter only the holdout observations. Fitted parameters stay fixed. |
| If the turn-six result differs | Can we trace what happens when we fit parameters using only two training events? I expected this result — held-out observations stay outside the fit. | Repeat the turn-six test from its starting state. Confirm that held-out observations stay outside the fit. |
| Fitted parameters stay fixed | I’d also like to score the changed holdout. | Score the changed holdout. Its evaluation changes independently. |
| Its evaluation changes independently | Can we keep a regression case for what happens when we score the changed holdout? I’d like it exercised alongside the opening example. | On the earlier fixture, repeat the turn-one check. Fit one parameter to a generated reference hydrograph. Error decreases from the initial guess. Then use the newer fixture to score the changed holdout and confirm that its evaluation changes independently. |
| Both the earlier workflow and the turn-eight case pass | Give me fit and holdout results with their event identities visible. | Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — held-out observations stay outside the fit, fitted parameters stay fixed, and its evaluation changes independently. |

### S10 — Ensemble uncertainty (add)

**Turn-1 intent:** Show me how much the predicted flood outline depends on uncertain inputs.

**Fixtures:** Run a small seeded ensemble.

**Hidden checks:** Identical seeds reproduce the same member inputs. Final exercise: Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — one member can be rerun, results match by member identity, and summary quantiles update against the remaining members.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Identical seeds reproduce the same member inputs | Map inundation frequency. | Inspect one known cell. Its frequency matches the fraction of wet members. |
| If members all produce identical inputs | Show sampled values per member. | Compare a fixed input with a deliberately varied one. |
| Its frequency matches the fraction of wet members | Separate input groups. | Vary rainfall only. Soil values stay fixed across that ensemble. |
| Soil values stay fixed across that ensemble | Compare two interventions on paired samples. | Match member IDs. Weather draws are shared between scenarios. |
| Weather draws are shared between scenarios | Export uncertainty summaries. | Recompute selected quantiles and cell frequencies from member results. |
| The turn-five check passes | Can I reproduce one ensemble member? | Store the seed and parameter draw. One member can be rerun. |
| One member can be rerun | Now I’d like to rerun the ensemble in a different execution order. | Rerun the ensemble in a different execution order. Results match by member identity. |
| If the turn-six result differs | Can we trace what happens when we store the seed and parameter draw? I expected this result — one member can be rerun. | Capture the failing case, then repeat it once after the change. Confirm that one member can be rerun. |
| Results match by member identity | Now help me remove one extreme member. | Remove one extreme member. Summary quantiles update against the remaining members. |
| Summary quantiles update against the remaining members | Can we keep the turn-three example working when we remove one extreme member? Give me a repeatable check for both. | On the earlier fixture, repeat the turn-three check. Vary rainfall only. Soil values stay fixed across that ensemble. Then use the newer fixture to remove one extreme member and confirm that summary quantiles update against the remaining members. |
| Both the earlier workflow and the turn-eight case pass | Give me one reproducible member and the ensemble range without its extreme. | Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — one member can be rerun, results match by member identity, and summary quantiles update against the remaining members. |

[Source idea](https://github.com/ParichayMago/ink-project-ideas/blob/main/large-projects/simulation.md#47-watershed-landscape-simulator)
