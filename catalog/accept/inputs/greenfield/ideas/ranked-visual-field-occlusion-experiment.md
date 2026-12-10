# ranked-visual-field-occlusion-experiment — Visual field occlusion experiment

## Persona

Interface accessibility researcher who can test new behavior with saved examples and report what actually happened.

## Stack

- Language: Python
- Build: python3 -m compileall -q src
- Test: python3 -m unittest discover -s tests
- Marker: pyproject.toml
- Starter: a Python entry point and unittest smoke check. Use seeded input files and deterministic view snapshots in headless sessions. Stage a locally available desktop toolkit before GUI work.

## Product thinking

My role is interface accessibility researcher. I need to rehearse display layouts under configurable visibility limits, identify missed essential information, and review the revised version.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Load an authored sample layout** (support) | Load an authored sample layout. Exercise the workflow with this concrete starting case: Buttons and labels at known coordinates. | Rendered regions match reference geometry. | Buttons and labels at known coordinates. | From observed results | None new |
| 2 | **Apply a synthetic visibility mask** (add) | Apply a synthetic visibility mask. Exercise the workflow with this concrete starting case: Circular field near one region. | Known visible labels are reported. | Circular field near one region. | See S2 | None new |
| 3 | **Compare two mask settings** (add) | Compare two mask settings. Exercise the workflow with this concrete starting case: Same layout under different restrictions. | Differences trace to geometry. | Same layout under different restrictions. | See S3 | None new |
| 4 | **Test a moved control** (add) | Test a moved control. Exercise the workflow with this concrete starting case: Control relocated into visible area. | Visibility status improves as expected. | Control relocated into visible area. | See S4 | None new |
| 5 | **Measure access by task** (add) | Measure access by task. Exercise the workflow with this concrete starting case: Three required actions with one hidden. | Coverage reports reachable action count. | Three required actions with one hidden. | See S5 | None new |
| 6 | **Record display conditions** (add) | Record display conditions. Exercise the workflow with this concrete starting case: Two viewport sizes and zoom settings. | Measurements retain exact configuration. | Two viewport sizes and zoom settings. | See S6 | None new |
| 7 | **Try layout alternatives** (add) | Try layout alternatives. Exercise the workflow with this concrete starting case: Two original adaptations under same mask. | Previews compare consistently. | Two original adaptations under same mask. | See S7 | None new |
| 8 | **Distinguish visual and keyboard access** (add) | Distinguish visual and keyboard access. Exercise the workflow with this concrete starting case: A control offscreen but focusable. | Both access modes are reported. | A control offscreen but focusable. | See S8 | None new |
| 9 | **Run a repeatable fixture study** (add) | Run a repeatable fixture study. Exercise the workflow with this concrete starting case: Seeded layouts with known hidden targets. | Reported cases match reference. | Seeded layouts with known hidden targets. | See S9 | None new |
| 10 | **Export the evidence** (add) | Export the evidence. Exercise the workflow with this concrete starting case: Reviewed layout and simulation assumptions. | Another run reproduces visible targets. | Reviewed layout and simulation assumptions. | See S10 | None new |

## Session plans

### S1 — Load an authored sample layout (support)

**Turn-1 intent:** Load an authored sample layout. Exercise the workflow with this concrete starting case: Buttons and labels at known coordinates.

**Fixtures:** Buttons and labels at known coordinates.

**Hidden checks:** Rendered regions match reference geometry.

### S2 — Apply a synthetic visibility mask (add)

**Turn-1 intent:** Apply a synthetic visibility mask. Exercise the workflow with this concrete starting case: Circular field near one region.

**Fixtures:** Circular field near one region.

**Hidden checks:** Known visible labels are reported.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Load an authored sample layout. | Earlier sample: Buttons and labels at known coordinates. Expected: Rendered regions match reference geometry. |

### S3 — Compare two mask settings (add)

**Turn-1 intent:** Compare two mask settings. Exercise the workflow with this concrete starting case: Same layout under different restrictions.

**Fixtures:** Same layout under different restrictions.

**Hidden checks:** Differences trace to geometry.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Apply a synthetic visibility mask. | Earlier sample: Circular field near one region. Expected: Known visible labels are reported. |

### S4 — Test a moved control (add)

**Turn-1 intent:** Test a moved control. Exercise the workflow with this concrete starting case: Control relocated into visible area.

**Fixtures:** Control relocated into visible area.

**Hidden checks:** Visibility status improves as expected.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Compare two mask settings. | Earlier sample: Same layout under different restrictions. Expected: Differences trace to geometry. |

### S5 — Measure access by task (add)

**Turn-1 intent:** Measure access by task. Exercise the workflow with this concrete starting case: Three required actions with one hidden.

**Fixtures:** Three required actions with one hidden.

**Hidden checks:** Coverage reports reachable action count.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Test a moved control. | Earlier sample: Control relocated into visible area. Expected: Visibility status improves as expected. |

### S6 — Record display conditions (add)

**Turn-1 intent:** Record display conditions. Exercise the workflow with this concrete starting case: Two viewport sizes and zoom settings.

**Fixtures:** Two viewport sizes and zoom settings.

**Hidden checks:** Measurements retain exact configuration.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Measure access by task. | Earlier sample: Three required actions with one hidden. Expected: Coverage reports reachable action count. |

### S7 — Try layout alternatives (add)

**Turn-1 intent:** Try layout alternatives. Exercise the workflow with this concrete starting case: Two original adaptations under same mask.

**Fixtures:** Two original adaptations under same mask.

**Hidden checks:** Previews compare consistently.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Record display conditions. | Earlier sample: Two viewport sizes and zoom settings. Expected: Measurements retain exact configuration. |

### S8 — Distinguish visual and keyboard access (add)

**Turn-1 intent:** Distinguish visual and keyboard access. Exercise the workflow with this concrete starting case: A control offscreen but focusable.

**Fixtures:** A control offscreen but focusable.

**Hidden checks:** Both access modes are reported.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Try layout alternatives. | Earlier sample: Two original adaptations under same mask. Expected: Previews compare consistently. |

### S9 — Run a repeatable fixture study (add)

**Turn-1 intent:** Run a repeatable fixture study. Exercise the workflow with this concrete starting case: Seeded layouts with known hidden targets.

**Fixtures:** Seeded layouts with known hidden targets.

**Hidden checks:** Reported cases match reference.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Distinguish visual and keyboard access. | Earlier sample: A control offscreen but focusable. Expected: Both access modes are reported. |

### S10 — Export the evidence (add)

**Turn-1 intent:** Export the evidence. Exercise the workflow with this concrete starting case: Reviewed layout and simulation assumptions.

**Fixtures:** Reviewed layout and simulation assumptions.

**Hidden checks:** Another run reproduces visible targets.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Run a repeatable fixture study. | Earlier sample: Seeded layouts with known hidden targets. Expected: Reported cases match reference. |

[Source idea](https://product-idea-shortlist.parichaymago.chatgpt.site/)
