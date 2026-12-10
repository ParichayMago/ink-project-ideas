# ranked-daylight-retrofit-scenario-lab — Daylight retrofit scenario lab

## Persona

Facilities planner who can test new behavior with saved examples and report what actually happened.

## Stack

- Language: Python
- Build: python3 -m compileall -q src
- Test: python3 -m unittest discover -s tests
- Marker: pyproject.toml
- Starter: a Python entry point and unittest smoke check. Use seeded input files and deterministic view snapshots in headless sessions. Stage a locally available desktop toolkit before GUI work.

## Product thinking

My role is facilities planner. I need to load a layout and archived measurements, compare daylight retrofit choices, then save both the simulated result and its assumptions.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Build a room layout** (add) | Build a room layout. Exercise the workflow with this concrete starting case: Rectangular room and two windows. | Geometry keeps stated dimensions. | Rectangular room and two windows. | From observed results | None new |
| 2 | **Load a synthetic light schedule** (support) | Load a synthetic light schedule. Exercise the workflow with this concrete starting case: Known solar angles by hour. | Samples use consistent timestamps. | Known solar angles by hour. | See S2 | None new |
| 3 | **Model window occlusion** (add) | Model window occlusion. Exercise the workflow with this concrete starting case: Chair and partition blocking a reference point. | Shadow aligns with geometric target. | Chair and partition blocking a reference point. | See S3 | None new |
| 4 | **Compare interior fixtures** (add) | Compare interior fixtures. Exercise the workflow with this concrete starting case: Two bulb layouts and known illuminance fixture. | Relative difference matches reference. | Two bulb layouts and known illuminance fixture. | See S4 | None new |
| 5 | **Add measured calibration** (add) | Add measured calibration. Exercise the workflow with this concrete starting case: Lux readings with one insufficient sample. | Uncertain support is visible. | Lux readings with one insufficient sample. | See S5 | None new |
| 6 | **Test room reconfiguration** (add) | Test room reconfiguration. Exercise the workflow with this concrete starting case: A partition moved sideways. | Shaded zones shift as predicted. | A partition moved sideways. | See S6 | None new |
| 7 | **Compare seasonal daylight** (add) | Compare seasonal daylight. Exercise the workflow with this concrete starting case: Two dates with fixed occupancy. | Only solar conditions change. | Two dates with fixed occupancy. | See S7 | None new |
| 8 | **Assess threshold coverage** (add) | Assess threshold coverage. Exercise the workflow with this concrete starting case: Three workpoints with one below target. | Coverage rate counts actual eligible points. | Three workpoints with one below target. | See S8 | None new |
| 9 | **Save and revise a scenario** (add) | Save and revise a scenario. Exercise the workflow with this concrete starting case: One proposed and one approved renovation. | Older assumptions remain reproducible. | One proposed and one approved renovation. | See S9 | None new |
| 10 | **Export a facilities comparison** (add) | Export a facilities comparison. Exercise the workflow with this concrete starting case: Measured and modeled fields. | Independent run obtains identical ratios. | Measured and modeled fields. | See S10 | None new |

## Session plans

### S1 — Build a room layout (add)

**Turn-1 intent:** Build a room layout. Exercise the workflow with this concrete starting case: Rectangular room and two windows.

**Fixtures:** Rectangular room and two windows.

**Hidden checks:** Geometry keeps stated dimensions.

### S2 — Load a synthetic light schedule (support)

**Turn-1 intent:** Load a synthetic light schedule. Exercise the workflow with this concrete starting case: Known solar angles by hour.

**Fixtures:** Known solar angles by hour.

**Hidden checks:** Samples use consistent timestamps.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Build a room layout. | Earlier sample: Rectangular room and two windows. Expected: Geometry keeps stated dimensions. |

### S3 — Model window occlusion (add)

**Turn-1 intent:** Model window occlusion. Exercise the workflow with this concrete starting case: Chair and partition blocking a reference point.

**Fixtures:** Chair and partition blocking a reference point.

**Hidden checks:** Shadow aligns with geometric target.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Load a synthetic light schedule. | Earlier sample: Known solar angles by hour. Expected: Samples use consistent timestamps. |

### S4 — Compare interior fixtures (add)

**Turn-1 intent:** Compare interior fixtures. Exercise the workflow with this concrete starting case: Two bulb layouts and known illuminance fixture.

**Fixtures:** Two bulb layouts and known illuminance fixture.

**Hidden checks:** Relative difference matches reference.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Model window occlusion. | Earlier sample: Chair and partition blocking a reference point. Expected: Shadow aligns with geometric target. |

### S5 — Add measured calibration (add)

**Turn-1 intent:** Add measured calibration. Exercise the workflow with this concrete starting case: Lux readings with one insufficient sample.

**Fixtures:** Lux readings with one insufficient sample.

**Hidden checks:** Uncertain support is visible.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Compare interior fixtures. | Earlier sample: Two bulb layouts and known illuminance fixture. Expected: Relative difference matches reference. |

### S6 — Test room reconfiguration (add)

**Turn-1 intent:** Test room reconfiguration. Exercise the workflow with this concrete starting case: A partition moved sideways.

**Fixtures:** A partition moved sideways.

**Hidden checks:** Shaded zones shift as predicted.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Add measured calibration. | Earlier sample: Lux readings with one insufficient sample. Expected: Uncertain support is visible. |

### S7 — Compare seasonal daylight (add)

**Turn-1 intent:** Compare seasonal daylight. Exercise the workflow with this concrete starting case: Two dates with fixed occupancy.

**Fixtures:** Two dates with fixed occupancy.

**Hidden checks:** Only solar conditions change.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Test room reconfiguration. | Earlier sample: A partition moved sideways. Expected: Shaded zones shift as predicted. |

### S8 — Assess threshold coverage (add)

**Turn-1 intent:** Assess threshold coverage. Exercise the workflow with this concrete starting case: Three workpoints with one below target.

**Fixtures:** Three workpoints with one below target.

**Hidden checks:** Coverage rate counts actual eligible points.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Compare seasonal daylight. | Earlier sample: Two dates with fixed occupancy. Expected: Only solar conditions change. |

### S9 — Save and revise a scenario (add)

**Turn-1 intent:** Save and revise a scenario. Exercise the workflow with this concrete starting case: One proposed and one approved renovation.

**Fixtures:** One proposed and one approved renovation.

**Hidden checks:** Older assumptions remain reproducible.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Assess threshold coverage. | Earlier sample: Three workpoints with one below target. Expected: Coverage rate counts actual eligible points. |

### S10 — Export a facilities comparison (add)

**Turn-1 intent:** Export a facilities comparison. Exercise the workflow with this concrete starting case: Measured and modeled fields.

**Fixtures:** Measured and modeled fields.

**Hidden checks:** Independent run obtains identical ratios.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Save and revise a scenario. | Earlier sample: One proposed and one approved renovation. Expected: Older assumptions remain reproducible. |

[Source idea](https://product-idea-shortlist.parichaymago.chatgpt.site/)
