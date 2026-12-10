# ranked-paper-folding-clearance-simulator — Paper folding clearance simulator

## Persona

Paper engineering designer who can test new behavior with saved examples and report what actually happened.

## Stack

- Language: Python
- Build: python3 -m compileall -q src
- Test: python3 -m unittest discover -s tests
- Marker: pyproject.toml
- Starter: a Python entry point and unittest smoke check. Use seeded input files and deterministic view snapshots in headless sessions. Stage a locally available desktop toolkit before GUI work.

## Product thinking

My role is paper engineering designer. I need to model a folding pattern with measured material thickness, adjust a step that jams, and generate a proof of the corrected sequence.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Load a folding pattern** (support) | Load a folding pattern. Exercise the workflow with this concrete starting case: Original four-panel strip. | Hinges connect intended edges. | Original four-panel strip. | From observed results | None new |
| 2 | **Preview one fold** (add) | Preview one fold. Exercise the workflow with this concrete starting case: Known ninety-degree transform. | Panel geometry matches control points. | Known ninety-degree transform. | See S2 | None new |
| 3 | **Apply material thickness** (add) | Apply material thickness. Exercise the workflow with this concrete starting case: Two stack thicknesses under same fold. | Clearance changes with thickness. | Two stack thicknesses under same fold. | See S3 | None new |
| 4 | **Find interpenetration** (add) | Find interpenetration. Exercise the workflow with this concrete starting case: Three-panel fold with an intentional clash. | Clash identifies surfaces and angle. | Three-panel fold with an intentional clash. | See S4 | None new |
| 5 | **Compare fold order** (add) | Compare fold order. Exercise the workflow with this concrete starting case: Two sequences reaching same shape. | Intermediate collision profiles differ. | Two sequences reaching same shape. | See S5 | None new |
| 6 | **Add a score line** (add) | Add a score line. Exercise the workflow with this concrete starting case: Bend constrained by a marked hinge. | Transform originates at correct edge. | Bend constrained by a marked hinge. | See S6 | None new |
| 7 | **Check a reverse fold** (add) | Check a reverse fold. Exercise the workflow with this concrete starting case: Pattern includes both turn directions. | Signed folds are preserved. | Pattern includes both turn directions. | See S7 | None new |
| 8 | **Save alternate prototypes** (add) | Save alternate prototypes. Exercise the workflow with this concrete starting case: One original and one revised allowance. | Reopened meshes match each version. | One original and one revised allowance. | See S8 | None new |
| 9 | **Review uncertain dimensions** (add) | Review uncertain dimensions. Exercise the workflow with this concrete starting case: Thickness entered as a range. | Marginal result is marked uncertain. | Thickness entered as a range. | See S9 | None new |
| 10 | **Export fold proof** (add) | Export fold proof. Exercise the workflow with this concrete starting case: Approved steps and markers. | Proof carries exact order and scale. | Approved steps and markers. | See S10 | None new |

## Session plans

### S1 — Load a folding pattern (support)

**Turn-1 intent:** Load a folding pattern. Exercise the workflow with this concrete starting case: Original four-panel strip.

**Fixtures:** Original four-panel strip.

**Hidden checks:** Hinges connect intended edges.

### S2 — Preview one fold (add)

**Turn-1 intent:** Preview one fold. Exercise the workflow with this concrete starting case: Known ninety-degree transform.

**Fixtures:** Known ninety-degree transform.

**Hidden checks:** Panel geometry matches control points.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Load a folding pattern. | Earlier sample: Original four-panel strip. Expected: Hinges connect intended edges. |

### S3 — Apply material thickness (add)

**Turn-1 intent:** Apply material thickness. Exercise the workflow with this concrete starting case: Two stack thicknesses under same fold.

**Fixtures:** Two stack thicknesses under same fold.

**Hidden checks:** Clearance changes with thickness.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Preview one fold. | Earlier sample: Known ninety-degree transform. Expected: Panel geometry matches control points. |

### S4 — Find interpenetration (add)

**Turn-1 intent:** Find interpenetration. Exercise the workflow with this concrete starting case: Three-panel fold with an intentional clash.

**Fixtures:** Three-panel fold with an intentional clash.

**Hidden checks:** Clash identifies surfaces and angle.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Apply material thickness. | Earlier sample: Two stack thicknesses under same fold. Expected: Clearance changes with thickness. |

### S5 — Compare fold order (add)

**Turn-1 intent:** Compare fold order. Exercise the workflow with this concrete starting case: Two sequences reaching same shape.

**Fixtures:** Two sequences reaching same shape.

**Hidden checks:** Intermediate collision profiles differ.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Find interpenetration. | Earlier sample: Three-panel fold with an intentional clash. Expected: Clash identifies surfaces and angle. |

### S6 — Add a score line (add)

**Turn-1 intent:** Add a score line. Exercise the workflow with this concrete starting case: Bend constrained by a marked hinge.

**Fixtures:** Bend constrained by a marked hinge.

**Hidden checks:** Transform originates at correct edge.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Compare fold order. | Earlier sample: Two sequences reaching same shape. Expected: Intermediate collision profiles differ. |

### S7 — Check a reverse fold (add)

**Turn-1 intent:** Check a reverse fold. Exercise the workflow with this concrete starting case: Pattern includes both turn directions.

**Fixtures:** Pattern includes both turn directions.

**Hidden checks:** Signed folds are preserved.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Add a score line. | Earlier sample: Bend constrained by a marked hinge. Expected: Transform originates at correct edge. |

### S8 — Save alternate prototypes (add)

**Turn-1 intent:** Save alternate prototypes. Exercise the workflow with this concrete starting case: One original and one revised allowance.

**Fixtures:** One original and one revised allowance.

**Hidden checks:** Reopened meshes match each version.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Check a reverse fold. | Earlier sample: Pattern includes both turn directions. Expected: Signed folds are preserved. |

### S9 — Review uncertain dimensions (add)

**Turn-1 intent:** Review uncertain dimensions. Exercise the workflow with this concrete starting case: Thickness entered as a range.

**Fixtures:** Thickness entered as a range.

**Hidden checks:** Marginal result is marked uncertain.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Save alternate prototypes. | Earlier sample: One original and one revised allowance. Expected: Reopened meshes match each version. |

### S10 — Export fold proof (add)

**Turn-1 intent:** Export fold proof. Exercise the workflow with this concrete starting case: Approved steps and markers.

**Fixtures:** Approved steps and markers.

**Hidden checks:** Proof carries exact order and scale.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Review uncertain dimensions. | Earlier sample: Thickness entered as a range. Expected: Marginal result is marked uncertain. |

[Source idea](https://product-idea-shortlist.parichaymago.chatgpt.site/)
