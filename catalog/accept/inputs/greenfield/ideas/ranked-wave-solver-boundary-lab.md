# ranked-wave-solver-boundary-lab — Wave solver boundary lab

## Persona

Numerical simulation instructor who can test new behavior with saved examples and report what actually happened.

## Stack

- Language: C++
- Build: cmake -S . -B build && cmake --build build
- Test: ctest --test-dir build --output-on-failure
- Marker: CMakeLists.txt
- Starter: a CMake C++ executable and a CTest smoke check. Use seeded input files and deterministic view snapshots in headless sessions. Stage a locally available desktop toolkit before GUI work.

## Product thinking

My role is numerical simulation instructor. I need to review several simulations under different boundaries, inspect reflected waves, and save the setup that explains the discrepancy.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Create a simple synthetic wave case** (add) | Create a simple synthetic wave case. Exercise the workflow with this concrete starting case: Pulse on a one-dimensional grid. | Initial values match reference. | Pulse on a one-dimensional grid. | From observed results | None new |
| 2 | **Run a fixed-boundary example** (add) | Run a fixed-boundary example. Exercise the workflow with this concrete starting case: Known reflection at a hard endpoint. | Reflected sign and time match analytic result. | Known reflection at a hard endpoint. | See S2 | None new |
| 3 | **Compare absorbing boundary** (add) | Compare absorbing boundary. Exercise the workflow with this concrete starting case: Same pulse with two boundary policies. | Amplitude difference has expected direction. | Same pulse with two boundary policies. | See S3 | None new |
| 4 | **Show sampling and time steps** (add) | Show sampling and time steps. Exercise the workflow with this concrete starting case: Two stable settings. | Reported time grid matches run. | Two stable settings. | See S4 | None new |
| 5 | **Detect unstable inputs** (reliability) | Detect unstable inputs. Exercise the workflow with this concrete starting case: Step larger than stated stability limit. | Tool flags risk before presenting result. | Step larger than stated stability limit. | See S5 | None new |
| 6 | **Compare model changes** (add) | Compare model changes. Exercise the workflow with this concrete starting case: Changed material speed in one region. | Arrival and reflection timing shift predictably. | Changed material speed in one region. | See S6 | None new |
| 7 | **Inspect a selected observation trace** (add) | Inspect a selected observation trace. Exercise the workflow with this concrete starting case: Two fixed sensor locations. | Trace uses correct coordinates and elapsed time. | Two fixed sensor locations. | See S7 | None new |
| 8 | **Reuse a saved scenario** (add) | Reuse a saved scenario. Exercise the workflow with this concrete starting case: Earlier solver parameters and grid. | Rerun recreates reference output. | Earlier solver parameters and grid. | See S8 | None new |
| 9 | **Test convergence** (add) | Test convergence. Exercise the workflow with this concrete starting case: Three grid resolutions on small fixture. | Error changes in expected direction. | Three grid resolutions on small fixture. | See S9 | None new |
| 10 | **Export a teaching comparison** (add) | Export a teaching comparison. Exercise the workflow with this concrete starting case: Selected boundaries and rendered traces. | Independent run reproduces key measurements. | Selected boundaries and rendered traces. | See S10 | None new |

## Session plans

### S1 — Create a simple synthetic wave case (add)

**Turn-1 intent:** Create a simple synthetic wave case. Exercise the workflow with this concrete starting case: Pulse on a one-dimensional grid.

**Fixtures:** Pulse on a one-dimensional grid.

**Hidden checks:** Initial values match reference.

### S2 — Run a fixed-boundary example (add)

**Turn-1 intent:** Run a fixed-boundary example. Exercise the workflow with this concrete starting case: Known reflection at a hard endpoint.

**Fixtures:** Known reflection at a hard endpoint.

**Hidden checks:** Reflected sign and time match analytic result.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Create a simple synthetic wave case. | Earlier sample: Pulse on a one-dimensional grid. Expected: Initial values match reference. |

### S3 — Compare absorbing boundary (add)

**Turn-1 intent:** Compare absorbing boundary. Exercise the workflow with this concrete starting case: Same pulse with two boundary policies.

**Fixtures:** Same pulse with two boundary policies.

**Hidden checks:** Amplitude difference has expected direction.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Run a fixed-boundary example. | Earlier sample: Known reflection at a hard endpoint. Expected: Reflected sign and time match analytic result. |

### S4 — Show sampling and time steps (add)

**Turn-1 intent:** Show sampling and time steps. Exercise the workflow with this concrete starting case: Two stable settings.

**Fixtures:** Two stable settings.

**Hidden checks:** Reported time grid matches run.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Compare absorbing boundary. | Earlier sample: Same pulse with two boundary policies. Expected: Amplitude difference has expected direction. |

### S5 — Detect unstable inputs (reliability)

**Turn-1 intent:** Detect unstable inputs. Exercise the workflow with this concrete starting case: Step larger than stated stability limit.

**Fixtures:** Step larger than stated stability limit.

**Hidden checks:** Tool flags risk before presenting result.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Show sampling and time steps. | Earlier sample: Two stable settings. Expected: Reported time grid matches run. |

### S6 — Compare model changes (add)

**Turn-1 intent:** Compare model changes. Exercise the workflow with this concrete starting case: Changed material speed in one region.

**Fixtures:** Changed material speed in one region.

**Hidden checks:** Arrival and reflection timing shift predictably.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Detect unstable inputs. | Earlier sample: Step larger than stated stability limit. Expected: Tool flags risk before presenting result. |

### S7 — Inspect a selected observation trace (add)

**Turn-1 intent:** Inspect a selected observation trace. Exercise the workflow with this concrete starting case: Two fixed sensor locations.

**Fixtures:** Two fixed sensor locations.

**Hidden checks:** Trace uses correct coordinates and elapsed time.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Compare model changes. | Earlier sample: Changed material speed in one region. Expected: Arrival and reflection timing shift predictably. |

### S8 — Reuse a saved scenario (add)

**Turn-1 intent:** Reuse a saved scenario. Exercise the workflow with this concrete starting case: Earlier solver parameters and grid.

**Fixtures:** Earlier solver parameters and grid.

**Hidden checks:** Rerun recreates reference output.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Inspect a selected observation trace. | Earlier sample: Two fixed sensor locations. Expected: Trace uses correct coordinates and elapsed time. |

### S9 — Test convergence (add)

**Turn-1 intent:** Test convergence. Exercise the workflow with this concrete starting case: Three grid resolutions on small fixture.

**Fixtures:** Three grid resolutions on small fixture.

**Hidden checks:** Error changes in expected direction.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Reuse a saved scenario. | Earlier sample: Earlier solver parameters and grid. Expected: Rerun recreates reference output. |

### S10 — Export a teaching comparison (add)

**Turn-1 intent:** Export a teaching comparison. Exercise the workflow with this concrete starting case: Selected boundaries and rendered traces.

**Fixtures:** Selected boundaries and rendered traces.

**Hidden checks:** Independent run reproduces key measurements.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Test convergence. | Earlier sample: Three grid resolutions on small fixture. Expected: Error changes in expected direction. |

[Source idea](https://product-idea-shortlist.parichaymago.chatgpt.site/)
