# finite-element-heat-solver — Finite-element heat solver

## Persona

Numerical modeling tutor who tests changes on a small, repeatable example before asking for more.

## Stack

- Language: C++
- Build: cmake -S . -B build && cmake --build build
- Test: ctest --test-dir build --output-on-failure
- Marker: CMakeLists.txt
- Starter: Start with a CMake C++ executable and a CTest smoke test that prints the project name and a local smoke check.

## Product thinking

I work as a numerical modeling tutor and need this tool for my local workflow. An engineer explores heat transfer in solids and checks whether a finer mesh changes the answer. Assembly, sparse solvers, boundary conditions, transient integration, and convergence analysis must work together.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Steady conduction** (add) | Show me the temperature through a bar held at two different end temperatures. | Compare its midpoint and full profile with the exact linear solution. Final exercise: Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — center temperature is their mean, the gradient magnitude halves, and the gradient changes sign. | Solve a homogeneous 1D bar with fixed ends and no internal heating. | See S1 | None new |
| 2 | **Mesh and boundaries** (add) | I want to know exactly where my material and boundary conditions have been applied. | Check assigned edge lengths and temperatures and confirm the fourth edge’s intended condition. Final exercise: Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — only that face receives the hot condition, all derived edges retain the condition, and the condition stays on the intended physical face. | Mesh a rectangle with named hot, cold and insulated edges. | See S2 | None new |
| 3 | **Transient response** (add) | I want to see what happens just after one end heats up. | Check convergence and energy balance under the chosen model. Final exercise: Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — temperature decreases toward ambient, the measured curve approaches a consistent result, and differences shrink with refinement for the test problem. | Step the boundary temperature, record interior probes and repeat at half the time step. | See S3 | None new |
| 4 | **Flux and solver diagnostics** (add) | Help me distinguish a meaningful heat flow from a bad solve. | Compare integrated end fluxes on a steady bar against each other with outward normals. Final exercise: Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — signed end fluxes sum near zero, net outward heat matches generated power, and residuals and imbalance can be compared. | Inspect flux through the ends of a uniform steady bar. | See S4 | None new |
| 5 | **Materials and mesh** (add) | Help me decide whether this apparent hot spot is real or a coarse-mesh artifact. | Compare interface temperature, continuity of heat flux, and convergence under mesh refinement. Final exercise: Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — steady flux is continuous across their shared face, the steeper gradient moves to the lower conductivity region, and temperature remains continuous under ideal contact. | Join two materials with known conductivities. | See S5 | None new |
| 6 | **Convection boundaries** (add) | Help me model a warm solid losing heat to its surroundings. | Integrated flux follows the stated coefficient and temperature difference. Final exercise: Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — surface heat transfer follows its temperature difference, convective flux approaches zero, and convective heat-flow direction reverses. | Apply convection to a uniform test surface. | See S6 | None new |
| 7 | **Anisotropic materials** (add) | Help me compare heat flow along and across a material’s grain. | Conductance follows the selected principal direction. Final exercise: Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — heat flux follows the tensor model, the directional response changes, and rotating the axes leaves flux unchanged. | Solve two aligned bar tests. | See S7 | None new |
| 8 | **Internal heat sources** (add) | Help me study temperature rise from heat generated inside a part. | Its mean temperature rise follows the supplied energy and heat capacity. Final exercise: Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — integrated source equals the specified watts, source density halves, and the added generation term falls to zero. | Heat an insulated transient bar uniformly. | See S8 | None new |
| 9 | **Adaptive meshing** (add) | Help me spend resolution where the heat solution changes most sharply. | Refinement concentrates near the high-error region. Final exercise: Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — refinement identifies the affected region, added cells stay within the budget, and its temperature stays consistent across refinements within the chosen tolerance. | Solve a corner-gradient fixture. | See S9 | None new |
| 10 | **Inverse heat estimation** (add) | Help me infer a material parameter from a synthetic temperature experiment. | Fitting from a nearby guess approaches the reference. Final exercise: Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — the fit exposes ambiguous sensitivity, the sensitivity information changes, and the original ambiguity is visible again. | Generate observations with a known conductivity. | See S10 | None new |

## Session plans

### S1 — Steady conduction (add)

**Turn-1 intent:** Show me the temperature through a bar held at two different end temperatures.

**Fixtures:** Solve a homogeneous 1D bar with fixed ends and no internal heating.

**Hidden checks:** Compare its midpoint and full profile with the exact linear solution. Final exercise: Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — center temperature is their mean, the gradient magnitude halves, and the gradient changes sign.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Show temperature along a line rather than just a color map. | Compare probe values at quarter, half and three-quarter bar length. |
| If the steady bar’s midpoint is wrong | Trace the two fixed boundaries and the units used in the solve. | Compare the full nodal profile with linear interpolation between the end values. |
| The steady line profile matches the reference | Let me swap the hot and cold ends. | Check the reflected profile and unchanged gradient magnitude. |
| Reversing the ends reverses the profile | Report a missing boundary condition clearly. | Remove the reference conditions and inspect the diagnostic. |
| Missing boundary conditions are diagnosed | Recreate the calculation from its input file. | Compare nodal values and units. |
| The turn-five check passes | Can I check a linear temperature profile? | Set opposite faces of a uniform insulated-sided bar to fixed temperatures. Center temperature is their mean. |
| Center temperature is their mean | What happens if we double the bar length? | Double the bar length. The gradient magnitude halves. |
| If the turn-six result differs | Can we trace what happens when we set opposite faces of a uniform insulated-sided bar to fixed temperatures? I expected this result — center temperature is their mean. | Keep the original input and rerun the smallest failing step after the repair. Confirm that center temperature is their mean. |
| The gradient magnitude halves | Can we reverse the end temperatures? | Reverse the end temperatures. The gradient changes sign. |
| The gradient changes sign | Let’s keep a regression for the turn-four change alongside this case. It should catch a change where we reverse the end temperatures and lose the expected result. | On the earlier fixture, repeat the turn-four check. Remove the reference conditions and inspect the diagnostic. Then use the newer fixture to reverse the end temperatures and confirm that the gradient changes sign. |
| Both the earlier workflow and the turn-eight case pass | Show me measured and analytic temperatures at three positions along the bar. | Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — center temperature is their mean, the gradient magnitude halves, and the gradient changes sign. |

### S2 — Mesh and boundaries (add)

**Turn-1 intent:** I want to know exactly where my material and boundary conditions have been applied.

**Fixtures:** Mesh a rectangle with named hot, cold and insulated edges.

**Hidden checks:** Check assigned edge lengths and temperatures and confirm the fourth edge’s intended condition. Final exercise: Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — only that face receives the hot condition, all derived edges retain the condition, and the condition stays on the intended physical face.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Inspect which nodes belong to one boundary. | Compare corner membership and named edge lengths. |
| If refinement drops a hot boundary | Transfer boundary tags to the new boundary elements. | Compare tagged lengths and constrained node coordinates before and after refinement. |
| Tagged nodes match the named edge | Refine just one side of the mesh. | Check boundary coverage and element quality after refinement. |
| Refinement preserves the boundary | Catch contradictory fixed temperatures. | Assign two values at the same constrained node and inspect the message. |
| Conflicting constraints are identifiable | Reopen the tagged mesh. | Compare node groups, units and material regions. |
| The turn-five check passes | Can a boundary label survive remeshing? | Tag the hot face of a plate. Only that face receives the hot condition. |
| Only that face receives the hot condition | Help me refine its boundary edges. | Refine its boundary edges. All derived edges retain the condition. |
| If the turn-six result differs | Can we trace what happens when we tag the hot face of a plate? I expected this result — only that face receives the hot condition. | Record the discrepancy and retry the same steps after the fix. Confirm that only that face receives the hot condition. |
| All derived edges retain the condition | Next I want to rotate the mesh with its labels. | Rotate the mesh with its labels. The condition stays on the intended physical face. |
| The condition stays on the intended physical face | Can we compare the turn-five example with what happens when we rotate the mesh with its labels? I want to be able to repeat both on the next build. | On the earlier fixture, repeat the turn-five check. Compare node groups, units and material regions. Then use the newer fixture to rotate the mesh with its labels and confirm that the condition stays on the intended physical face. |
| Both the earlier workflow and the turn-eight case pass | Give me a mesh view identifying every refined edge on the hot boundary. | Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — only that face receives the hot condition, all derived edges retain the condition, and the condition stays on the intended physical face. |

### S3 — Transient response (add)

**Turn-1 intent:** I want to see what happens just after one end heats up.

**Fixtures:** Step the boundary temperature, record interior probes and repeat at half the time step.

**Hidden checks:** Check convergence and energy balance under the chosen model. Final exercise: Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — temperature decreases toward ambient, the measured curve approaches a consistent result, and differences shrink with refinement for the test problem.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Plot temperatures at two interior probes. | Compare the order and timing of their responses. |
| If a finer time step changes the curve drastically | Compare solutions at identical physical times. | Sample the same probes at matched times over successive step halvings. |
| The two probes respond as expected | Refine the time step around a boundary change. | Inspect convergence at matched physical times. |
| Estimates settle at matched physical times | Let me use a heat pulse rather than a permanent step. | Compare energy added during and after the pulse. |
| The heat pulse has the intended duration | Resume a transient run at a saved time. | Compare the subsequent probe curves with continuous integration. |
| The turn-five check passes | Can I compare cooling at two time steps? | Cool a uniform body under identical boundary conditions. Temperature decreases toward ambient. |
| Temperature decreases toward ambient | Can we halve the time step? | Halve the time step. The measured curve approaches a consistent result. |
| If the turn-six result differs | Can we trace what happens when we cool a uniform body under identical boundary conditions? I expected this result — temperature decreases toward ambient. | Repeat the turn-six test from its starting state. Confirm that temperature decreases toward ambient. |
| The measured curve approaches a consistent result | I’d also like to compare at equal physical times. | Compare at equal physical times. Differences shrink with refinement for the test problem. |
| Differences shrink with refinement for the test problem | Can we keep a regression case for what happens when we compare at equal physical times? I’d like it exercised alongside the opening example. | On the earlier fixture, repeat the turn-one check. Step the boundary temperature, record interior probes and repeat at half the time step. Check convergence and energy balance under the chosen model. Then use the newer fixture to compare at equal physical times and confirm that differences shrink with refinement for the test problem. |
| Both the earlier workflow and the turn-eight case pass | Plot the two time-step solutions at the same physical sample times. | Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — temperature decreases toward ambient, the measured curve approaches a consistent result, and differences shrink with refinement for the test problem. |

### S4 — Flux and solver diagnostics (add)

**Turn-1 intent:** Help me distinguish a meaningful heat flow from a bad solve.

**Fixtures:** Inspect flux through the ends of a uniform steady bar.

**Hidden checks:** Compare integrated end fluxes on a steady bar against each other with outward normals. Final exercise: Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — signed end fluxes sum near zero, net outward heat matches generated power, and residuals and imbalance can be compared.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Integrate heat flow across an entire named edge. | Compare with conductivity times area times gradient. |
| If heat flow appears to leave both ends of a steady bar | Show the normal direction and sign at each edge. | Verify the two signed integrated end fluxes cancel within tolerance. |
| Integrated edge flux matches the reference | Reverse the boundary normals in the display. | Verify reported sign changes while magnitudes agree. |
| The sign convention is clear | Show a residual that tells me when iteration stalled. | Limit solver iterations and inspect residual history. |
| A stalled solve exposes its residual | Compare two solver tolerances. | Check temperature and flux differences against the recorded residuals. |
| The turn-five check passes | Can we balance input and output heat? | Solve a source-free insulated-sided bar. Signed end fluxes sum near zero. |
| Signed end fluxes sum near zero | Now I’d like to add a uniform internal source. | Add a uniform internal source. Net outward heat matches generated power. |
| If the turn-six result differs | Can we trace what happens when we solve a source-free insulated-sided bar? I expected this result — signed end fluxes sum near zero. | Capture the failing case, then repeat it once after the change. Confirm that signed end fluxes sum near zero. |
| Net outward heat matches generated power | Now help me tighten solver tolerance. | Tighten solver tolerance. Residuals and imbalance can be compared. |
| Residuals and imbalance can be compared | Can we keep the turn-three example working when we tighten solver tolerance? Give me a repeatable check for both. | On the earlier fixture, repeat the turn-three check. Verify reported sign changes while magnitudes agree. Then use the newer fixture to tighten solver tolerance and confirm that residuals and imbalance can be compared. |
| Both the earlier workflow and the turn-eight case pass | Give me a signed flux budget alongside generated power. | Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — signed end fluxes sum near zero, net outward heat matches generated power, and residuals and imbalance can be compared. |

### S5 — Materials and mesh (add)

**Turn-1 intent:** Help me decide whether this apparent hot spot is real or a coarse-mesh artifact.

**Fixtures:** Join two materials with known conductivities.

**Hidden checks:** Compare interface temperature, continuity of heat flux, and convergence under mesh refinement. Final exercise: Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — steady flux is continuous across their shared face, the steeper gradient moves to the lower conductivity region, and temperature remains continuous under ideal contact.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Refine near the material interface only. | Compare interface temperature across successive meshes. |
| If interface flux changes sign unexpectedly | Inspect the material assignment and normal on both sides. | Compare signed flux using a common direction with the two-material reference. |
| The interface estimate converges | Keep conductivity labels attached when remeshing. | Inspect both sides of the interface after refinement. |
| Material tags stay on the right side | Show a convergence table at the same physical probe. | Compare samples at matched coordinates, independent of node IDs. |
| Probe measurements use identical physical positions | Export an independently checkable result. | Recompute the two-material steady flux from lengths and conductivities. |
| The turn-five check passes | Can a material interface change gradient? | Join two conductivities in series. Steady flux is continuous across their shared face. |
| Steady flux is continuous across their shared face | What happens if we swap their conductivities? | Swap their conductivities. The steeper gradient moves to the lower conductivity region. |
| If the turn-six result differs | Can we trace what happens when we join two conductivities in series? I expected this result — steady flux is continuous across their shared face. | Keep the original input and rerun the smallest failing step after the repair. Confirm that steady flux is continuous across their shared face. |
| The steeper gradient moves to the lower conductivity region | Can we refine around the interface? | Refine around the interface. Temperature remains continuous under ideal contact. |
| Temperature remains continuous under ideal contact | Let’s keep a regression for the turn-four change alongside this case. It should catch a change where we refine around the interface and lose the expected result. | On the earlier fixture, repeat the turn-four check. Compare samples at matched coordinates, independent of node IDs. Then use the newer fixture to refine around the interface and confirm that temperature remains continuous under ideal contact. |
| Both the earlier workflow and the turn-eight case pass | Show the matched interface flux and the two material gradients. | Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — steady flux is continuous across their shared face, the steeper gradient moves to the lower conductivity region, and temperature remains continuous under ideal contact. |

### S6 — Convection boundaries (add)

**Turn-1 intent:** Help me model a warm solid losing heat to its surroundings.

**Fixtures:** Apply convection to a uniform test surface.

**Hidden checks:** Integrated flux follows the stated coefficient and temperature difference. Final exercise: Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — surface heat transfer follows its temperature difference, convective flux approaches zero, and convective heat-flow direction reverses.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Integrated flux follows the stated coefficient and temperature difference | Vary the ambient temperature. | Cross the surface temperature. Heat-flow direction reverses. |
| If cooling heats the bar | Show outward normal and temperature difference. | Check the sign on a surface above ambient. |
| Heat-flow direction reverses | Combine fixed and convective boundaries. | Inspect the steady bar. Its analytical end balance closes. |
| Its analytical end balance closes | Allow time-varying ambient conditions. | Step the ambient value. The applied change occurs at its recorded time. |
| The applied change occurs at its recorded time | Export boundary balances. | Recalculate representative convection terms from the report. |
| The turn-five check passes | Can convection approach an insulated limit? | Set a positive convection coefficient. Surface heat transfer follows its temperature difference. |
| Surface heat transfer follows its temperature difference | Help me reduce the coefficient toward zero. | Reduce the coefficient toward zero. Convective flux approaches zero. |
| If the turn-six result differs | Can we trace what happens when we set a positive convection coefficient? I expected this result — surface heat transfer follows its temperature difference. | Record the discrepancy and retry the same steps after the fix. Confirm that surface heat transfer follows its temperature difference. |
| Convective flux approaches zero | Next I want to reverse the ambient temperature difference. | Reverse the ambient temperature difference. Convective heat-flow direction reverses. |
| Convective heat-flow direction reverses | Can we compare the turn-five example with what happens when we reverse the ambient temperature difference? I want to be able to repeat both on the next build. | On the earlier fixture, repeat the turn-five check. Recalculate representative convection terms from the report. Then use the newer fixture to reverse the ambient temperature difference and confirm that convective heat-flow direction reverses. |
| Both the earlier workflow and the turn-eight case pass | Give me a convection plot approaching the insulated case. | Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — surface heat transfer follows its temperature difference, convective flux approaches zero, and convective heat-flow direction reverses. |

### S7 — Anisotropic materials (add)

**Turn-1 intent:** Help me compare heat flow along and across a material’s grain.

**Fixtures:** Solve two aligned bar tests.

**Hidden checks:** Conductance follows the selected principal direction. Final exercise: Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — heat flux follows the tensor model, the directional response changes, and rotating the axes leaves flux unchanged.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Conductance follows the selected principal direction | Rotate the material through an intermediate angle. | Inspect flux components. They match the transformed tensor. |
| If rotating the material has no effect | Show the conductivity tensor in world axes. | Compare 0-degree and 90-degree orientations. |
| They match the transformed tensor | Assign separate local axes by region. | Compare neighboring elements. Each uses its own orientation. |
| Each uses its own orientation | Reject an invalid conductivity tensor. | Supply an unsuitable test tensor. The diagnostic identifies the material. |
| The diagnostic identifies the material | Reopen the material model. | Verify principal values, orientation and computed directional flux. |
| The turn-five check passes | Can I rotate only the material axes? | Apply an off-axis gradient to an anisotropic plate. Heat flux follows the tensor model. |
| Heat flux follows the tensor model | Can we rotate the principal axes ninety degrees? | Rotate the principal axes ninety degrees. The directional response changes. |
| If the turn-six result differs | Can we trace what happens when we apply an off-axis gradient to an anisotropic plate? I expected this result — heat flux follows the tensor model. | Repeat the turn-six test from its starting state. Confirm that heat flux follows the tensor model. |
| The directional response changes | I’d also like to make conductivity isotropic. | Make conductivity isotropic. Rotating the axes leaves flux unchanged. |
| Rotating the axes leaves flux unchanged | Can we keep a regression case for what happens when we make conductivity isotropic? I’d like it exercised alongside the opening example. | On the earlier fixture, repeat the turn-one check. Solve two aligned bar tests. Conductance follows the selected principal direction. Then use the newer fixture to make conductivity isotropic and confirm that rotating the axes leaves flux unchanged. |
| Both the earlier workflow and the turn-eight case pass | Give me flux arrows before and after rotating the material axes. | Run the turn-six, seven and eight cases in order on a fresh copy. Use the handoff to verify all three observations — heat flux follows the tensor model, the directional response changes, and rotating the axes leaves flux unchanged. |

### S8 — Internal heat sources (add)

**Turn-1 intent:** Help me study temperature rise from heat generated inside a part.

**Fixtures:** Heat an insulated transient bar uniformly.

**Hidden checks:** Its mean temperature rise follows the supplied energy and heat capacity. Final exercise: Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — integrated source equals the specified watts, source density halves, and the added generation term falls to zero.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Its mean temperature rise follows the supplied energy and heat capacity | Heat a selected region only. | Probe inside and outside. The initial local response differs. |
| If energy rises with mesh density | Integrate heating over element volumes. | Compare total input for coarse and fine meshes. |
| The initial local response differs | Switch the source off halfway. | Compare total injected energy. It stops increasing at the cutoff. |
| It stops increasing at the cutoff | Add a temperature-dependent source. | Inspect iteration residuals. Convergence or failure is visible. |
| Convergence or failure is visible | Export an energy account. | Reconcile source input, boundary losses and stored energy. |
| The turn-five check passes | Let me conserve power when the heater size changes. | Apply a fixed total power to a small patch. Integrated source equals the specified watts. |
| Integrated source equals the specified watts | Now I’d like to double the patch area at fixed total power. | Double the patch area at fixed total power. Source density halves. |
| If the turn-six result differs | Can we trace what happens when we apply a fixed total power to a small patch? I expected this result — integrated source equals the specified watts. | Capture the failing case, then repeat it once after the change. Confirm that integrated source equals the specified watts. |
| Source density halves | Now help me disable the source. | Disable the source. The added generation term falls to zero. |
| The added generation term falls to zero | Can we keep the turn-three example working when we disable the source? Give me a repeatable check for both. | On the earlier fixture, repeat the turn-three check. Compare total injected energy. It stops increasing at the cutoff. Then use the newer fixture to disable the source and confirm that the added generation term falls to zero. |
| Both the earlier workflow and the turn-eight case pass | Show the integrated heater power beside the two source densities. | Start from the turn-six fixture and repeat the three changes in sequence. Use the handoff to verify all three observations — integrated source equals the specified watts, source density halves, and the added generation term falls to zero. |

### S9 — Adaptive meshing (add)

**Turn-1 intent:** Help me spend resolution where the heat solution changes most sharply.

**Fixtures:** Solve a corner-gradient fixture.

**Hidden checks:** Refinement concentrates near the high-error region. Final exercise: Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — refinement identifies the affected region, added cells stay within the budget, and its temperature stays consistent across refinements within the chosen tolerance.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Refinement concentrates near the high-error region | Set a global error target. | Refine through several rounds. Estimator and true reference error are visible. |
| If the mesh refines nearly uniform areas | Show the error indicator by element. | Compare a constant-gradient bar with a steep-gradient fixture. |
| Estimator and true reference error are visible | Preserve named boundaries during refinement. | Inspect tags. Boundary lengths and conditions survive. |
| Boundary lengths and conditions survive | Limit element growth. | Set a cell budget. The stop reason distinguishes budget from convergence. |
| The stop reason distinguishes budget from convergence | Compare with uniform refinement. | Match budgets and measure probe error against a fine reference. |
| The turn-five check passes | Can refinement focus on a hot corner? | Solve a plate with a localized gradient. Refinement identifies the affected region. |
| Refinement identifies the affected region | What happens if we limit the refinement budget? | Limit the refinement budget. Added cells stay within the budget. |
| If the turn-six result differs | Can we trace what happens when we solve a plate with a localized gradient? I expected this result — refinement identifies the affected region. | Keep the original input and rerun the smallest failing step after the repair. Confirm that refinement identifies the affected region. |
| Added cells stay within the budget | Can we compare a remote smooth probe? | Compare a remote smooth probe. Its temperature stays consistent across refinements within the chosen tolerance. |
| Its temperature stays consistent across refinements within the chosen tolerance | Let’s keep a regression for the turn-four change alongside this case. It should catch a change where we compare a remote smooth probe and lose the expected result. | On the earlier fixture, repeat the turn-four check. Set a cell budget. The stop reason distinguishes budget from convergence. Then use the newer fixture to compare a remote smooth probe and confirm that its temperature stays consistent across refinements within the chosen tolerance. |
| Both the earlier workflow and the turn-eight case pass | Give me refinement maps and the remote probe error at each budget. | Have a second reviewer replay turns six through eight from the same starting state. Use the handoff to verify all three observations — refinement identifies the affected region, added cells stay within the budget, and its temperature stays consistent across refinements within the chosen tolerance. |

### S10 — Inverse heat estimation (add)

**Turn-1 intent:** Help me infer a material parameter from a synthetic temperature experiment.

**Fixtures:** Generate observations with a known conductivity.

**Hidden checks:** Fitting from a nearby guess approaches the reference. Final exercise: Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — the fit exposes ambiguous sensitivity, the sensitivity information changes, and the original ambiguity is visible again.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Fitting from a nearby guess approaches the reference | Weight sensors by uncertainty. | Increase one sensor’s variance. Its influence decreases. |
| If different units yield implausible estimates | Show observation units and parameter scaling. | Repeat the same fixture in equivalent units. |
| Its influence decreases | Hold back one probe. | Fit with the remaining sensors. The held-out error is reported separately. |
| The held-out error is reported separately | Inspect weak identifiability. | Fit two correlated parameters. Ambiguity is visible in sensitivity or residual maps. |
| Ambiguity is visible in sensitivity or residual maps | Reproduce the estimate. | Reload observations, mesh, bounds and initial guess and compare fitted values. |
| The turn-five check passes | Can I tell weakly determined parameters apart? | Fit two parameters to one steady temperature. The fit exposes ambiguous sensitivity. |
| The fit exposes ambiguous sensitivity | Help me add an independent transient measurement. | Add an independent transient measurement. The sensitivity information changes. |
| If the turn-six result differs | Can we trace what happens when we fit two parameters to one steady temperature? I expected this result — the fit exposes ambiguous sensitivity. | Record the discrepancy and retry the same steps after the fix. Confirm that the fit exposes ambiguous sensitivity. |
| The sensitivity information changes | Next I want to remove the second measurement. | Remove the second measurement. The original ambiguity is visible again. |
| The original ambiguity is visible again | Can we compare the turn-five example with what happens when we remove the second measurement? I want to be able to repeat both on the next build. | On the earlier fixture, repeat the turn-five check. Reload observations, mesh, bounds and initial guess and compare fitted values. Then use the newer fixture to remove the second measurement and confirm that the original ambiguity is visible again. |
| Both the earlier workflow and the turn-eight case pass | Plot the parameter ambiguity with one measurement and with two. | Recreate the three cases in order from the recorded inputs. Use the handoff to verify all three observations — the fit exposes ambiguous sensitivity, the sensitivity information changes, and the original ambiguity is visible again. |

[Source idea](https://github.com/ParichayMago/ink-project-ideas/blob/main/large-projects/simulation.md#49-finite-element-heat-solver)
