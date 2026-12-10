# ranked-halftone-alignment-simulator — Halftone alignment simulator

## Persona

Prepress technician who can test new behavior with saved examples and report what actually happened.

## Stack

- Language: Python
- Build: python3 -m compileall -q src
- Test: python3 -m unittest discover -s tests
- Marker: pyproject.toml
- Starter: a Python entry point and unittest smoke check. Use seeded input files and deterministic view snapshots in headless sessions. Stage a locally available desktop toolkit before GUI work.

## Product thinking

My role is prepress technician. I need to open a collection of sample impressions, compare halftone settings, and export a proof showing where registration faults appear.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Generate a dot grid** (add) | Generate a dot grid. Exercise the workflow with this concrete starting case: Two original calibration patches. | Dot centers match nominal spacing. | Two original calibration patches. | From observed results | None new |
| 2 | **Overlay two color screens** (add) | Overlay two color screens. Exercise the workflow with this concrete starting case: Aligned and shifted patterns. | Known offset is visible. | Aligned and shifted patterns. | See S2 | None new |
| 3 | **Compare screen angles** (add) | Compare screen angles. Exercise the workflow with this concrete starting case: Two simple angle settings. | Moiré period follows reference case. | Two simple angle settings. | See S3 | None new |
| 4 | **Model dot gain** (add) | Model dot gain. Exercise the workflow with this concrete starting case: Darkened synthetic printed sample. | Area difference matches configured expansion. | Darkened synthetic printed sample. | See S4 | None new |
| 5 | **Assess registration errors** (add) | Assess registration errors. Exercise the workflow with this concrete starting case: Three color layers with a shifted one. | Correct layer is isolated. | Three color layers with a shifted one. | See S5 | None new |
| 6 | **Match a reference scan** (add) | Match a reference scan. Exercise the workflow with this concrete starting case: Generated target with slight rotation. | Estimated transformation matches marker positions. | Generated target with slight rotation. | See S6 | None new |
| 7 | **Set physical scale** (add) | Set physical scale. Exercise the workflow with this concrete starting case: Pixels and printed units. | Reported millimeters match measured reference. | Pixels and printed units. | See S7 | None new |
| 8 | **Compare printing scenarios** (add) | Compare printing scenarios. Exercise the workflow with this concrete starting case: Two spot settings with equal resolution. | Export distinguishes actual output differences. | Two spot settings with equal resolution. | See S8 | None new |
| 9 | **Handle incomplete scan regions** (support) | Handle incomplete scan regions. Exercise the workflow with this concrete starting case: Occluded reference marks. | Uncertain sections are clearly flagged. | Occluded reference marks. | See S9 | None new |
| 10 | **Build a proof sheet** (add) | Build a proof sheet. Exercise the workflow with this concrete starting case: Approved settings and marked differences. | Regeneration reproduces alignment. | Approved settings and marked differences. | See S10 | None new |

## Session plans

### S1 — Generate a dot grid (add)

**Turn-1 intent:** Generate a dot grid. Exercise the workflow with this concrete starting case: Two original calibration patches.

**Fixtures:** Two original calibration patches.

**Hidden checks:** Dot centers match nominal spacing.

### S2 — Overlay two color screens (add)

**Turn-1 intent:** Overlay two color screens. Exercise the workflow with this concrete starting case: Aligned and shifted patterns.

**Fixtures:** Aligned and shifted patterns.

**Hidden checks:** Known offset is visible.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Generate a dot grid. | Earlier sample: Two original calibration patches. Expected: Dot centers match nominal spacing. |

### S3 — Compare screen angles (add)

**Turn-1 intent:** Compare screen angles. Exercise the workflow with this concrete starting case: Two simple angle settings.

**Fixtures:** Two simple angle settings.

**Hidden checks:** Moiré period follows reference case.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Overlay two color screens. | Earlier sample: Aligned and shifted patterns. Expected: Known offset is visible. |

### S4 — Model dot gain (add)

**Turn-1 intent:** Model dot gain. Exercise the workflow with this concrete starting case: Darkened synthetic printed sample.

**Fixtures:** Darkened synthetic printed sample.

**Hidden checks:** Area difference matches configured expansion.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Compare screen angles. | Earlier sample: Two simple angle settings. Expected: Moiré period follows reference case. |

### S5 — Assess registration errors (add)

**Turn-1 intent:** Assess registration errors. Exercise the workflow with this concrete starting case: Three color layers with a shifted one.

**Fixtures:** Three color layers with a shifted one.

**Hidden checks:** Correct layer is isolated.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Model dot gain. | Earlier sample: Darkened synthetic printed sample. Expected: Area difference matches configured expansion. |

### S6 — Match a reference scan (add)

**Turn-1 intent:** Match a reference scan. Exercise the workflow with this concrete starting case: Generated target with slight rotation.

**Fixtures:** Generated target with slight rotation.

**Hidden checks:** Estimated transformation matches marker positions.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Assess registration errors. | Earlier sample: Three color layers with a shifted one. Expected: Correct layer is isolated. |

### S7 — Set physical scale (add)

**Turn-1 intent:** Set physical scale. Exercise the workflow with this concrete starting case: Pixels and printed units.

**Fixtures:** Pixels and printed units.

**Hidden checks:** Reported millimeters match measured reference.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Match a reference scan. | Earlier sample: Generated target with slight rotation. Expected: Estimated transformation matches marker positions. |

### S8 — Compare printing scenarios (add)

**Turn-1 intent:** Compare printing scenarios. Exercise the workflow with this concrete starting case: Two spot settings with equal resolution.

**Fixtures:** Two spot settings with equal resolution.

**Hidden checks:** Export distinguishes actual output differences.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Set physical scale. | Earlier sample: Pixels and printed units. Expected: Reported millimeters match measured reference. |

### S9 — Handle incomplete scan regions (support)

**Turn-1 intent:** Handle incomplete scan regions. Exercise the workflow with this concrete starting case: Occluded reference marks.

**Fixtures:** Occluded reference marks.

**Hidden checks:** Uncertain sections are clearly flagged.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Compare printing scenarios. | Earlier sample: Two spot settings with equal resolution. Expected: Export distinguishes actual output differences. |

### S10 — Build a proof sheet (add)

**Turn-1 intent:** Build a proof sheet. Exercise the workflow with this concrete starting case: Approved settings and marked differences.

**Fixtures:** Approved settings and marked differences.

**Hidden checks:** Regeneration reproduces alignment.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Handle incomplete scan regions. | Earlier sample: Occluded reference marks. Expected: Uncertain sections are clearly flagged. |

[Source idea](https://product-idea-shortlist.parichaymago.chatgpt.site/)
