# desktop-planetarium — Desktop planetarium

## Persona

Astronomy educator who tests changes on a small, repeatable example before asking for more.

## Stack

- Language: C++
- Build: cmake -S . -B build && cmake --build build
- Test: ctest --test-dir build --output-on-failure
- Marker: CMakeLists.txt
- Starter: Start with a CMake C++ executable and a CTest smoke test that prints the project name and a local smoke check.

## Product thinking

I work as an astronomy educator and need this tool for my local workflow. An observer explores the sky from a selected place and time and plans a night of viewing. Coordinate transforms, time standards, star catalogs, projection distortion, and moving objects all affect pointing accuracy.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Local sky** (add) | Show me what is above the horizon from my observing spot. | Verify it reaches the zenith and follows the expected orientation around transit. Final exercise: Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — the celestial pole altitude matches the latitude in the geometric view, the pole lies on the horizon, and the southern pole rises above the horizon. | Use a synthetic object on the celestial equator viewed from the equator at transit. | See S1 | None new |
| 2 | **Catalog and identification** (add) | I want to identify what I’m pointing at in a crowded patch of sky. | Pick each neighbor at high zoom and verify its identity and angular position. Final exercise: Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — both identifiers remain searchable, its own coordinates are displayed, and selection still identifies the same catalog object. | Load a small catalog with coordinates, magnitudes and two close neighbors. | See S2 | None new |
| 3 | **Time and motion** (add) | Let me scrub a night and see when a target clears a hill. | Compare the crossing time with a finer-step calculation and verify changing display timezone leaves the physical instant unchanged. Final exercise: Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — a fixed star returns near its original apparent direction, the small offset is visible, and the original altitude and azimuth return. | Use a fixed artificial horizon profile. | See S3 | None new |
| 4 | **Optics and framing** (add) | Help me decide what fits in the eyepiece before I go outside. | Compare the angular separation of the pair with the stated field diameter. Final exercise: Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — it lies at the frame center, the center stays fixed as corners rotate, and the displayed angular field narrows. | Place a known star pair inside a specified angular field. | See S4 | None new |
| 5 | **Finder charts** (add) | Give me printable charts I can match to what I see through the eyepiece. | Compare field angle, angular separations, and chart orientation after reopening. Final exercise: Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — their magnitude order is legible, symbols remain distinguishable, and guide stars keep their relative pattern. | Check a known star triangle under mirrored and upright orientations. | See S5 | None new |
| 6 | **Planetary ephemerides** (add) | Help me follow a moving object against the star background. | Computed positions agree at its supplied epochs within tolerance. Final exercise: Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — motion remains continuous, the same instant gives the same position, and the angular difference stays within the selected reference tolerance. | Load a small dated reference table. | See S6 | None new |
| 7 | **Atmosphere and refraction** (add) | Help me understand why an object near the horizon appears higher than its geometric position. | Both values are explicit at the same instant. Final exercise: Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — its apparent altitude changes, the correction is smaller, and the low-altitude correction follows the selected model. | Compare geometric and refracted altitudes. | See S7 | None new |
| 8 | **Observation planner** (add) | I want a shortlist of targets I can actually see tonight. | The plan keeps those above the chosen limit. Final exercise: Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — visibility starts later on that bearing, the horizon mask there is unchanged, and the original observing window returns. | Select targets with known altitude tracks. | See S8 | None new |
| 9 | **Sky mosaics** (add) | Help me cover a wide object with a camera that captures only a small field. | The planned frames cover it at the selected overlap. Final exercise: Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — neighboring tiles stay adjacent, overlap is maintained in sky coordinates, and consecutive centers stay within the planned step. | Tile a known angular rectangle. | See S9 | None new |
| 10 | **Observation log** (add) | Let me record what I actually saw and revisit it a season later. | Each retains its time, site and instrument. Final exercise: Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — both attach to the same target, stored observation instants stay fixed, and both visits appear at their intended times. | Log two observations of one target. | See S10 | None new |

## Session plans

### S1 — Local sky (add)

**Turn-1 intent:** Show me what is above the horizon from my observing spot.

**Fixtures:** Use a synthetic object on the celestial equator viewed from the equator at transit.

**Hidden checks:** Verify it reaches the zenith and follows the expected orientation around transit. Final exercise: Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — the celestial pole altitude matches the latitude in the geometric view, the pole lies on the horizon, and the southern pole rises above the horizon.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Show altitude and azimuth for one bright object. | Compare a known meridian transit against the fixture. |
| If a star appears on the wrong side of the sky | Trace the observer coordinates and sidereal instant used for this view. | Compare the meridian fixture just before, at and after transit. |
| The meridian reference checks out | Let me change latitude without changing the instant. | Check pole altitude against the observer latitude. |
| Observer latitude changes the sky as expected | Keep north recognizable as I pan across the zenith. | Trace a small triangle around transit and inspect orientation. |
| Orientation remains understandable near zenith | Save the observing location. | Reopen and compare coordinates and the computed local sky. |
| The turn-five check passes | Can I orient the sky at opposite latitudes? | Place the observer at a known northern latitude. The celestial pole altitude matches the latitude in the geometric view. |
| The celestial pole altitude matches the latitude in the geometric view | Can we move to the equator? | Move to the equator. The pole lies on the horizon. |
| If the turn-six result differs | Can we trace what happens when we place the observer at a known northern latitude? I expected this result — the celestial pole altitude matches the latitude in the geometric view. | Repeat the turn-six test from its starting state. Confirm that the celestial pole altitude matches the latitude in the geometric view. |
| The pole lies on the horizon | I’d also like to cross into the south. | Cross into the south. The southern pole rises above the horizon. |
| The southern pole rises above the horizon | Can we keep a regression case for what happens when we cross into the south? I’d like it exercised alongside the opening example. | On the earlier fixture, repeat the turn-one check. Use a synthetic object on the celestial equator viewed from the equator at transit. Verify it reaches the zenith and follows the expected orientation around transit. Then use the newer fixture to cross into the south and confirm that the southern pole rises above the horizon. |
| Both the earlier workflow and the turn-eight case pass | Give me three horizon charts marked with site latitude and visible pole. | Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — the celestial pole altitude matches the latitude in the geometric view, the pole lies on the horizon, and the southern pole rises above the horizon. |

### S2 — Catalog and identification (add)

**Turn-1 intent:** I want to identify what I’m pointing at in a crowded patch of sky.

**Fixtures:** Load a small catalog with coordinates, magnitudes and two close neighbors.

**Hidden checks:** Pick each neighbor at high zoom and verify its identity and angular position. Final exercise: Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — both identifiers remain searchable, its own coordinates are displayed, and selection still identifies the same catalog object.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Select the nearest star at different zoom levels. | Compare angular distance with the chosen star. |
| If clicking the close pair chooses the distant star | Use sky angle when resolving the pick. | Click between two known positions at two zoom levels. |
| Close stars can be selected reliably | Hide faint stars without losing a selected object silently. | Raise the visibility threshold and inspect selection status. |
| The selection survives a visibility change predictably | Search by either catalog ID or common name. | Verify both take you to the same sky position. |
| Alternate catalog names resolve correctly | Keep catalogs with duplicate names distinguishable. | Inspect catalog and source identifier for each match. |
| The turn-five check passes | Can duplicate star names coexist? | Load two catalog entries sharing a display name. Both identifiers remain searchable. |
| Both identifiers remain searchable | Now I’d like to select the fainter one. | Select the fainter one. Its own coordinates are displayed. |
| If the turn-six result differs | Can we trace what happens when we load two catalog entries sharing a display name? I expected this result — both identifiers remain searchable. | Capture the failing case, then repeat it once after the change. Confirm that both identifiers remain searchable. |
| Its own coordinates are displayed | Now help me move the pointing center. | Move the pointing center. Selection still identifies the same catalog object. |
| Selection still identifies the same catalog object | Can we keep the turn-three example working when we move the pointing center? Give me a repeatable check for both. | On the earlier fixture, repeat the turn-three check. Raise the visibility threshold and inspect selection status. Then use the newer fixture to move the pointing center and confirm that selection still identifies the same catalog object. |
| Both the earlier workflow and the turn-eight case pass | Give me a finder note distinguishing the two same-named catalog entries. | Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — both identifiers remain searchable, its own coordinates are displayed, and selection still identifies the same catalog object. |

### S3 — Time and motion (add)

**Turn-1 intent:** Let me scrub a night and see when a target clears a hill.

**Fixtures:** Use a fixed artificial horizon profile.

**Hidden checks:** Compare the crossing time with a finer-step calculation and verify changing display timezone leaves the physical instant unchanged. Final exercise: Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — a fixed star returns near its original apparent direction, the small offset is visible, and the original altitude and azimuth return.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Let me step to the next horizon crossing. | Check rising versus setting around the event. |
| If a timezone change moves the target | Keep the physical observing instant separate from its displayed time. | Compare coordinates at the same UTC timestamp in both displays. |
| The crossing direction and time make sense | Show when the clock display crossed midnight locally. | Keep UTC fixed and compare the physical coordinates. |
| Local midnight preserves the physical instant | Explain why a target never rises at this latitude. | Use a circumpolar or permanently hidden fixture. |
| Always-hidden or circumpolar cases are explained | Save an observing window through a timezone change. | Reopen and compare absolute start and end instants. |
| The turn-five check passes | Let me advance by a sidereal day. | Step a fixed site by one sidereal day. A fixed star returns near its original apparent direction. |
| A fixed star returns near its original apparent direction | What happens if we step by a solar day instead? | Step by a solar day instead. The small offset is visible. |
| If the turn-six result differs | Can we trace what happens when we step a fixed site by one sidereal day? I expected this result — a fixed star returns near its original apparent direction. | Keep the original input and rerun the smallest failing step after the repair. Confirm that a fixed star returns near its original apparent direction. |
| The small offset is visible | Can we return to the recorded instant? | Return to the recorded instant. The original altitude and azimuth return. |
| The original altitude and azimuth return | Let’s keep a regression for the turn-four change alongside this case. It should catch a change where we return to the recorded instant and lose the expected result. | On the earlier fixture, repeat the turn-four check. Use a circumpolar or permanently hidden fixture. Then use the newer fixture to return to the recorded instant and confirm that the original altitude and azimuth return. |
| Both the earlier workflow and the turn-eight case pass | Show the marked star after one solar day and one sidereal day. | Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — a fixed star returns near its original apparent direction, the small offset is visible, and the original altitude and azimuth return. |

### S4 — Optics and framing (add)

**Turn-1 intent:** Help me decide what fits in the eyepiece before I go outside.

**Fixtures:** Place a known star pair inside a specified angular field.

**Hidden checks:** Compare the angular separation of the pair with the stated field diameter. Final exercise: Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — it lies at the frame center, the center stays fixed as corners rotate, and the displayed angular field narrows.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Compare two eyepiece fields on the same object. | Check the ratio of angular diameters. |
| If the eyepiece overlays disagree on orientation | Show which transform belongs to the optical view. | Follow one asymmetric star triangle while rotating and mirroring. |
| Fields of view scale consistently | Rotate the finder view without rotating the sky itself. | Inspect position angle versus celestial coordinates. |
| Optical orientation is distinguishable from sky motion | Show whether a target fits in a rectangular sensor. | Move a corner star just across its footprint. |
| A rectangular sensor’s limits are clear | Reopen the planned framing later. | Check center, orientation, field size and observing instant. |
| The turn-five check passes | Can I rotate a rectangular detector around a target? | Center a star in a narrow frame. It lies at the frame center. |
| It lies at the frame center | Help me rotate the detector ninety degrees. | Rotate the detector ninety degrees. The center stays fixed as corners rotate. |
| If the turn-six result differs | Can we trace what happens when we center a star in a narrow frame? I expected this result — it lies at the frame center. | Record the discrepancy and retry the same steps after the fix. Confirm that it lies at the frame center. |
| The center stays fixed as corners rotate | Next I want to double the focal length. | Double the focal length. The displayed angular field narrows. |
| The displayed angular field narrows | Can we compare the turn-five example with what happens when we double the focal length? I want to be able to repeat both on the next build. | On the earlier fixture, repeat the turn-five check. Check center, orientation, field size and observing instant. Then use the newer fixture to double the focal length and confirm that the displayed angular field narrows. |
| Both the earlier workflow and the turn-eight case pass | Give me a detector overlay before and after rotating around its target. | Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — it lies at the frame center, the center stays fixed as corners rotate, and the displayed angular field narrows. |

### S5 — Finder charts (add)

**Turn-1 intent:** Give me printable charts I can match to what I see through the eyepiece.

**Fixtures:** Check a known star triangle under mirrored and upright orientations.

**Hidden checks:** Compare field angle, angular separations, and chart orientation after reopening. Final exercise: Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — their magnitude order is legible, symbols remain distinguishable, and guide stars keep their relative pattern.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Print a chart I can read under dim light. | Inspect magnitude ordering and labels in a grayscale proof. |
| If the printed chart has its east and west reversed | Make the chosen viewing convention travel with the export. | Compare a marked asymmetric triangle on screen and on the chart. |
| The dark-adapted chart reads well | Make east and west unambiguous on a mirrored chart. | Compare an asymmetric star triangle under each orientation. |
| Mirrored orientation is explicit | Keep scale consistent when changing paper size. | Measure a known angular separation against the chart grid. |
| The printed field scale checks out | Rebuild the chart from a saved observation. | Compare center, time, field angle and label identities. |
| The turn-five check passes | Can a field chart work under red light? | Render a chart with labeled comparison stars. Their magnitude order is legible. |
| Their magnitude order is legible | Can we switch to monochrome night printing? | Switch to monochrome night printing. Symbols remain distinguishable. |
| If the turn-six result differs | Can we trace what happens when we render a chart with labeled comparison stars? I expected this result — their magnitude order is legible. | Repeat the turn-six test from its starting state. Confirm that their magnitude order is legible. |
| Symbols remain distinguishable | I’d also like to rotate the chart to match the eyepiece. | Rotate the chart to match the eyepiece. Guide stars keep their relative pattern. |
| Guide stars keep their relative pattern | Can we keep a regression case for what happens when we rotate the chart to match the eyepiece? I’d like it exercised alongside the opening example. | On the earlier fixture, repeat the turn-one check. Check a known star triangle under mirrored and upright orientations. Compare field angle, angular separations, and chart orientation after reopening. Then use the newer fixture to rotate the chart to match the eyepiece and confirm that guide stars keep their relative pattern. |
| Both the earlier workflow and the turn-eight case pass | Prepare a monochrome finder sheet with orientation and comparison stars. | Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — their magnitude order is legible, symbols remain distinguishable, and guide stars keep their relative pattern. |

### S6 — Planetary ephemerides (add)

**Turn-1 intent:** Help me follow a moving object against the star background.

**Fixtures:** Load a small dated reference table.

**Hidden checks:** Computed positions agree at its supplied epochs within tolerance. Final exercise: Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — motion remains continuous, the same instant gives the same position, and the angular difference stays within the selected reference tolerance.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Computed positions agree at its supplied epochs within tolerance | Interpolate between stored epochs. | Test a withheld reference position. Error is measurable. |
| If the object is consistently offset | Show epoch, reference frame and time scale. | Compare all three metadata values with the reference table. |
| Error is measurable | Compare geocentric and observer-relative views. | Use a nearby fixture. The expected parallax is visible. |
| The expected parallax is visible | Find closest approach to a selected star. | Refine the search interval. The estimated minimum stabilizes. |
| The estimated minimum stabilizes | Save an observation list. | Recompute dates, coordinates and declared model on reopen. |
| The turn-five check passes | Let me inspect a planet near a date boundary. | Compare positions immediately before and after UTC midnight. Motion remains continuous. |
| Motion remains continuous | Now I’d like to change the displayed time zone. | Change the displayed time zone. The same instant gives the same position. |
| If the turn-six result differs | Can we trace what happens when we compare positions immediately before and after UTC midnight? I expected this result — motion remains continuous. | Capture the failing case, then repeat it once after the change. Confirm that motion remains continuous. |
| The same instant gives the same position | Now help me compare a second tabulated instant. | Compare a second tabulated instant. The angular difference stays within the selected reference tolerance. |
| The angular difference stays within the selected reference tolerance | Can we keep the turn-three example working when we compare a second tabulated instant? Give me a repeatable check for both. | On the earlier fixture, repeat the turn-three check. Use a nearby fixture. The expected parallax is visible. Then use the newer fixture to compare a second tabulated instant and confirm that the angular difference stays within the selected reference tolerance. |
| Both the earlier workflow and the turn-eight case pass | Give me a position comparison across midnight using explicit UTC instants. | Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — motion remains continuous, the same instant gives the same position, and the angular difference stays within the selected reference tolerance. |

### S7 — Atmosphere and refraction (add)

**Turn-1 intent:** Help me understand why an object near the horizon appears higher than its geometric position.

**Fixtures:** Compare geometric and refracted altitudes.

**Hidden checks:** Both values are explicit at the same instant. Final exercise: Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — its apparent altitude changes, the correction is smaller, and the low-altitude correction follows the selected model.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Both values are explicit at the same instant | Change pressure in the model. | Compare the corrected altitude. The change follows the documented model. |
| If refraction is applied twice | Trace the altitude shown by the renderer and readout. | Toggle the model on a horizon reference. |
| The change follows the documented model | Compare low and high targets. | Inspect the correction. The near-horizon correction is larger in the valid range. |
| The near-horizon correction is larger in the valid range | Show where the model ceases to apply. | Move below its valid range. Uncertainty or fallback is identified. |
| Uncertainty or fallback is identified | Export a comparison table. | Match time, site and atmosphere settings across rows. |
| The turn-five check passes | Can I switch refraction off at the horizon? | Compare a low star with refraction enabled and disabled. Its apparent altitude changes. |
| Its apparent altitude changes | What happens if we repeat near zenith? | Repeat near zenith. The correction is smaller. |
| If the turn-six result differs | Can we trace what happens when we compare a low star with refraction enabled and disabled? I expected this result — its apparent altitude changes. | Keep the original input and rerun the smallest failing step after the repair. Confirm that its apparent altitude changes. |
| The correction is smaller | Can we change pressure at fixed pointing? | Change pressure at fixed pointing. The low-altitude correction follows the selected model. |
| The low-altitude correction follows the selected model | Let’s keep a regression for the turn-four change alongside this case. It should catch a change where we change pressure at fixed pointing and lose the expected result. | On the earlier fixture, repeat the turn-four check. Move below its valid range. Uncertainty or fallback is identified. Then use the newer fixture to change pressure at fixed pointing and confirm that the low-altitude correction follows the selected model. |
| Both the earlier workflow and the turn-eight case pass | Plot the low-altitude correction beside its near-zenith counterpart. | Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — its apparent altitude changes, the correction is smaller, and the low-altitude correction follows the selected model. |

### S8 — Observation planner (add)

**Turn-1 intent:** I want a shortlist of targets I can actually see tonight.

**Fixtures:** Select targets with known altitude tracks.

**Hidden checks:** The plan keeps those above the chosen limit. Final exercise: Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — visibility starts later on that bearing, the horizon mask there is unchanged, and the original observing window returns.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| The plan keeps those above the chosen limit | Limit observing windows. | Add a short availability window. Every scheduled observation fits. |
| If a target is scheduled below the hill | Show which horizon profile the planner used. | Compare its scheduled altitude against the obstruction at that azimuth. |
| Every scheduled observation fits | Prioritize one faint target. | Change its priority. Conflicts and tradeoffs are visible. |
| Conflicts and tradeoffs are visible | Reserve time to move between targets. | Add a fixed slew overhead. Infeasible adjacent slots disappear. |
| Infeasible adjacent slots disappear | Print the night’s sequence. | Compare local times, UTC and target identifiers. |
| The turn-five check passes | Let me plan around a blocked horizon. | Add a tall obstruction to the east. Visibility starts later on that bearing. |
| Visibility starts later on that bearing | Help me move the target to an unobstructed azimuth. | Move the target to an unobstructed azimuth. The horizon mask there is unchanged. |
| If the turn-six result differs | Can we trace what happens when we add a tall obstruction to the east? I expected this result — visibility starts later on that bearing. | Record the discrepancy and retry the same steps after the fix. Confirm that visibility starts later on that bearing. |
| The horizon mask there is unchanged | Next I want to remove the obstruction. | Remove the obstruction. The original observing window returns. |
| The original observing window returns | Can we compare the turn-five example with what happens when we remove the obstruction? I want to be able to repeat both on the next build. | On the earlier fixture, repeat the turn-five check. Compare local times, UTC and target identifiers. Then use the newer fixture to remove the obstruction and confirm that the original observing window returns. |
| Both the earlier workflow and the turn-eight case pass | Give me an observing window with the obstructed bearing marked. | Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — visibility starts later on that bearing, the horizon mask there is unchanged, and the original observing window returns. |

### S9 — Sky mosaics (add)

**Turn-1 intent:** Help me cover a wide object with a camera that captures only a small field.

**Fixtures:** Tile a known angular rectangle.

**Hidden checks:** The planned frames cover it at the selected overlap. Final exercise: Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — neighboring tiles stay adjacent, overlap is maintained in sky coordinates, and consecutive centers stay within the planned step.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| The planned frames cover it at the selected overlap | Rotate the camera grid. | Inspect corner coverage. The target remains covered. |
| If tiles leave gaps at high latitude | Measure overlap on the celestial sphere. | Compare equivalent fields near the equator and near a pole. |
| The target remains covered | Skip one obstructed panel. | Mark its status. Neighboring panels retain their centers. |
| Neighboring panels retain their centers | Plan a second night for missing panels. | Load completed pointings. Only outstanding tiles are selected. |
| Only outstanding tiles are selected | Export panel coordinates. | Reimport them and verify footprint and overlap. |
| The turn-five check passes | Can a mosaic cross the zero-hour meridian? | Tile a field straddling right ascension zero. Neighboring tiles stay adjacent. |
| Neighboring tiles stay adjacent | Can we rotate the mosaic? | Rotate the mosaic. Overlap is maintained in sky coordinates. |
| If the turn-six result differs | Can we trace what happens when we tile a field straddling right ascension zero? I expected this result — neighboring tiles stay adjacent. | Repeat the turn-six test from its starting state. Confirm that neighboring tiles stay adjacent. |
| Overlap is maintained in sky coordinates | I’d also like to export centers in pointing order. | Export centers in pointing order. Consecutive centers stay within the planned step. |
| Consecutive centers stay within the planned step | Can we keep a regression case for what happens when we export centers in pointing order? I’d like it exercised alongside the opening example. | On the earlier fixture, repeat the turn-one check. Tile a known angular rectangle. The planned frames cover it at the selected overlap. Then use the newer fixture to export centers in pointing order and confirm that consecutive centers stay within the planned step. |
| Both the earlier workflow and the turn-eight case pass | Export a pointing list and tile plot spanning zero hours of right ascension. | Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — neighboring tiles stay adjacent, overlap is maintained in sky coordinates, and consecutive centers stay within the planned step. |

### S10 — Observation log (add)

**Turn-1 intent:** Let me record what I actually saw and revisit it a season later.

**Fixtures:** Log two observations of one target.

**Hidden checks:** Each retains its time, site and instrument. Final exercise: Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — both attach to the same target, stored observation instants stay fixed, and both visits appear at their intended times.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Each retains its time, site and instrument | Record an unsuccessful sighting. | Search the log. A non-detection stays distinguishable from an observation. |
| If notes attach to the wrong catalog object | Show resolved catalog identity. | Compare two objects sharing a display alias. |
| A non-detection stays distinguishable from an observation | Attach a sketch at the observed rotation. | Reopen the field. The sketch orientation is reproducible. |
| The sketch orientation is reproducible | Compare sessions by instrument. | Filter the two entries. Metadata and notes stay together. |
| Metadata and notes stay together | Export a portable observing journal. | Reopen and recreate the sky at both logged instants. |
| The turn-five check passes | Can I log two looks at one object overnight? | Record two visits on either side of midnight. Both attach to the same target. |
| Both attach to the same target | Now I’d like to change the site time zone. | Change the site time zone. Stored observation instants stay fixed. |
| If the turn-six result differs | Can we trace what happens when we record two visits on either side of midnight? I expected this result — both attach to the same target. | Capture the failing case, then repeat it once after the change. Confirm that both attach to the same target. |
| Stored observation instants stay fixed | Now help me export the night’s log. | Export the night’s log. Both visits appear at their intended times. |
| Both visits appear at their intended times | Can we keep the turn-three example working when we export the night’s log? Give me a repeatable check for both. | On the earlier fixture, repeat the turn-three check. Reopen the field. The sketch orientation is reproducible. Then use the newer fixture to export the night’s log and confirm that both visits appear at their intended times. |
| Both the earlier workflow and the turn-eight case pass | Give me one observing log showing both visits and their original instants. | Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — both attach to the same target, stored observation instants stay fixed, and both visits appear at their intended times. |

[Source idea](https://github.com/ParichayMago/ink-project-ideas/blob/main/large-projects/simulation.md#43-desktop-planetarium)
