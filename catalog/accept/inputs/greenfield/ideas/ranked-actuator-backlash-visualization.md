# ranked-actuator-backlash-visualization — Actuator backlash visualization

## Persona

Robotics calibration technician who can test new behavior with saved examples and report what actually happened.

## Stack

- Language: Python
- Build: python3 -m compileall -q src
- Test: python3 -m unittest discover -s tests
- Marker: pyproject.toml
- Starter: a Python entry point and unittest smoke check. Use seeded input files and deterministic view snapshots in headless sessions. Stage a locally available desktop toolkit before GUI work.

## Product thinking

My role is robotics calibration technician. I need to observe a robot's tool position, compare backlash in forward and reverse runs, then verify that a calibration improves repeatability.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Read position and direction traces** (support) | Read position and direction traces. Exercise the workflow with this concrete starting case: Three paired sweeps. | Every sweep has time and direction. | Three paired sweeps. | From observed results | None new |
| 2 | **Locate reversal points** (add) | Locate reversal points. Exercise the workflow with this concrete starting case: Synthetic motion crossing zero. | Detected reversals match markers. | Synthetic motion crossing zero. | See S2 | None new |
| 3 | **Measure position deadband** (add) | Measure position deadband. Exercise the workflow with this concrete starting case: Known slack before reverse travel. | Estimated width matches reference tolerance. | Known slack before reverse travel. | See S3 | None new |
| 4 | **Compare repeat sweeps** (add) | Compare repeat sweeps. Exercise the workflow with this concrete starting case: One offset and two matching traces. | Outlier is localized. | One offset and two matching traces. | See S4 | None new |
| 5 | **Model changing load** (add) | Model changing load. Exercise the workflow with this concrete starting case: Two loads with different backlash. | Estimates stay tied to load. | Two loads with different backlash. | See S5 | None new |
| 6 | **Handle missing measurements** (support) | Handle missing measurements. Exercise the workflow with this concrete starting case: Gap at one reversal. | Result marks uncertainty. | Gap at one reversal. | See S6 | None new |
| 7 | **Preview a compensating adjustment** (add) | Preview a compensating adjustment. Exercise the workflow with this concrete starting case: Measured fixture with known correction. | Predicted error falls on the intended axis. | Measured fixture with known correction. | See S7 | None new |
| 8 | **Validate on held-out trace** (reliability) | Validate on held-out trace. Exercise the workflow with this concrete starting case: Separate synthetic run. | Correction performance matches measured result. | Separate synthetic run. | See S8 | None new |
| 9 | **Replay stored calibration** (add) | Replay stored calibration. Exercise the workflow with this concrete starting case: Changed configuration after saved test. | Old compare reproduces under old settings. | Changed configuration after saved test. | See S9 | None new |
| 10 | **Export a verification plot** (add) | Export a verification plot. Exercise the workflow with this concrete starting case: Raw and corrected trajectories. | Rendered labels reflect correct units. | Raw and corrected trajectories. | See S10 | None new |

## Session plans

### S1 — Read position and direction traces (support)

**Turn-1 intent:** Read position and direction traces. Exercise the workflow with this concrete starting case: Three paired sweeps.

**Fixtures:** Three paired sweeps.

**Hidden checks:** Every sweep has time and direction.

### S2 — Locate reversal points (add)

**Turn-1 intent:** Locate reversal points. Exercise the workflow with this concrete starting case: Synthetic motion crossing zero.

**Fixtures:** Synthetic motion crossing zero.

**Hidden checks:** Detected reversals match markers.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Read position and direction traces. | Earlier sample: Three paired sweeps. Expected: Every sweep has time and direction. |

### S3 — Measure position deadband (add)

**Turn-1 intent:** Measure position deadband. Exercise the workflow with this concrete starting case: Known slack before reverse travel.

**Fixtures:** Known slack before reverse travel.

**Hidden checks:** Estimated width matches reference tolerance.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Locate reversal points. | Earlier sample: Synthetic motion crossing zero. Expected: Detected reversals match markers. |

### S4 — Compare repeat sweeps (add)

**Turn-1 intent:** Compare repeat sweeps. Exercise the workflow with this concrete starting case: One offset and two matching traces.

**Fixtures:** One offset and two matching traces.

**Hidden checks:** Outlier is localized.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Measure position deadband. | Earlier sample: Known slack before reverse travel. Expected: Estimated width matches reference tolerance. |

### S5 — Model changing load (add)

**Turn-1 intent:** Model changing load. Exercise the workflow with this concrete starting case: Two loads with different backlash.

**Fixtures:** Two loads with different backlash.

**Hidden checks:** Estimates stay tied to load.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Compare repeat sweeps. | Earlier sample: One offset and two matching traces. Expected: Outlier is localized. |

### S6 — Handle missing measurements (support)

**Turn-1 intent:** Handle missing measurements. Exercise the workflow with this concrete starting case: Gap at one reversal.

**Fixtures:** Gap at one reversal.

**Hidden checks:** Result marks uncertainty.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Model changing load. | Earlier sample: Two loads with different backlash. Expected: Estimates stay tied to load. |

### S7 — Preview a compensating adjustment (add)

**Turn-1 intent:** Preview a compensating adjustment. Exercise the workflow with this concrete starting case: Measured fixture with known correction.

**Fixtures:** Measured fixture with known correction.

**Hidden checks:** Predicted error falls on the intended axis.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Handle missing measurements. | Earlier sample: Gap at one reversal. Expected: Result marks uncertainty. |

### S8 — Validate on held-out trace (reliability)

**Turn-1 intent:** Validate on held-out trace. Exercise the workflow with this concrete starting case: Separate synthetic run.

**Fixtures:** Separate synthetic run.

**Hidden checks:** Correction performance matches measured result.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Preview a compensating adjustment. | Earlier sample: Measured fixture with known correction. Expected: Predicted error falls on the intended axis. |

### S9 — Replay stored calibration (add)

**Turn-1 intent:** Replay stored calibration. Exercise the workflow with this concrete starting case: Changed configuration after saved test.

**Fixtures:** Changed configuration after saved test.

**Hidden checks:** Old compare reproduces under old settings.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Validate on held-out trace. | Earlier sample: Separate synthetic run. Expected: Correction performance matches measured result. |

### S10 — Export a verification plot (add)

**Turn-1 intent:** Export a verification plot. Exercise the workflow with this concrete starting case: Raw and corrected trajectories.

**Fixtures:** Raw and corrected trajectories.

**Hidden checks:** Rendered labels reflect correct units.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Replay stored calibration. | Earlier sample: Changed configuration after saved test. Expected: Old compare reproduces under old settings. |

[Source idea](https://product-idea-shortlist.parichaymago.chatgpt.site/)
