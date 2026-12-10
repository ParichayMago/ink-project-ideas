# ranked-stained-glass-piece-planner — Stained-glass piece planner

## Persona

Glasswork designer who can test new behavior with saved examples and report what actually happened.

## Stack

- Language: Python
- Build: python3 -m compileall -q src
- Test: python3 -m unittest discover -s tests
- Marker: pyproject.toml
- Starter: a Python entry point and unittest smoke check. Use seeded input files and deterministic view snapshots in headless sessions. Stage a locally available desktop toolkit before GUI work.

## Product thinking

My role is glasswork designer. I need to turn original glass artwork into separate pieces, fix uncuttable edges, and verify the seam and template at full physical scale.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Import original stained-glass outlines** (support) | Import original stained-glass outlines. Exercise the workflow with this concrete starting case: Four closed shapes and one open seam. | Invalid seam is reported. | Four closed shapes and one open seam. | From observed results | None new |
| 2 | **Assign individual pieces** (add) | Assign individual pieces. Exercise the workflow with this concrete starting case: Two pieces share a border. | Shared edge has one stable reference. | Two pieces share a border. | See S2 | None new |
| 3 | **Check cut radii** (add) | Check cut radii. Exercise the workflow with this concrete starting case: One sharp concave corner. | Affected region is isolated. | One sharp concave corner. | See S3 | None new |
| 4 | **Add physical seam allowances** (add) | Add physical seam allowances. Exercise the workflow with this concrete starting case: A known straight joint. | Allowance changes dimensions predictably. | A known straight joint. | See S4 | None new |
| 5 | **Resolve uncuttable details** (add) | Resolve uncuttable details. Exercise the workflow with this concrete starting case: Small isolated piece with thin neck. | Review flags geometry failure. | Small isolated piece with thin neck. | See S5 | None new |
| 6 | **Compare material palettes** (add) | Compare material palettes. Exercise the workflow with this concrete starting case: Two original color layouts. | Geometry remains unchanged across colors. | Two original color layouts. | See S6 | None new |
| 7 | **Adjust original template scale** (add) | Adjust original template scale. Exercise the workflow with this concrete starting case: Two size presets and a scale mark. | Print reference matches each size. | Two size presets and a scale mark. | See S7 | None new |
| 8 | **Arrange cut shapes on stock** (add) | Arrange cut shapes on stock. Exercise the workflow with this concrete starting case: Scrap sheet with missing corner. | All shapes lie in known available geometry. | Scrap sheet with missing corner. | See S8 | None new |
| 9 | **Track revision changes** (add) | Track revision changes. Exercise the workflow with this concrete starting case: One revised seam and one recolored piece. | Cut geometry and visual differences are separate. | One revised seam and one recolored piece. | See S9 | None new |
| 10 | **Export a full-scale workshop proof** (add) | Export a full-scale workshop proof. Exercise the workflow with this concrete starting case: Approved layout and seam inventory. | Geometry reimports at correct scale. | Approved layout and seam inventory. | See S10 | None new |

## Session plans

### S1 — Import original stained-glass outlines (support)

**Turn-1 intent:** Import original stained-glass outlines. Exercise the workflow with this concrete starting case: Four closed shapes and one open seam.

**Fixtures:** Four closed shapes and one open seam.

**Hidden checks:** Invalid seam is reported.

### S2 — Assign individual pieces (add)

**Turn-1 intent:** Assign individual pieces. Exercise the workflow with this concrete starting case: Two pieces share a border.

**Fixtures:** Two pieces share a border.

**Hidden checks:** Shared edge has one stable reference.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Import original stained-glass outlines. | Earlier sample: Four closed shapes and one open seam. Expected: Invalid seam is reported. |

### S3 — Check cut radii (add)

**Turn-1 intent:** Check cut radii. Exercise the workflow with this concrete starting case: One sharp concave corner.

**Fixtures:** One sharp concave corner.

**Hidden checks:** Affected region is isolated.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Assign individual pieces. | Earlier sample: Two pieces share a border. Expected: Shared edge has one stable reference. |

### S4 — Add physical seam allowances (add)

**Turn-1 intent:** Add physical seam allowances. Exercise the workflow with this concrete starting case: A known straight joint.

**Fixtures:** A known straight joint.

**Hidden checks:** Allowance changes dimensions predictably.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Check cut radii. | Earlier sample: One sharp concave corner. Expected: Affected region is isolated. |

### S5 — Resolve uncuttable details (add)

**Turn-1 intent:** Resolve uncuttable details. Exercise the workflow with this concrete starting case: Small isolated piece with thin neck.

**Fixtures:** Small isolated piece with thin neck.

**Hidden checks:** Review flags geometry failure.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Add physical seam allowances. | Earlier sample: A known straight joint. Expected: Allowance changes dimensions predictably. |

### S6 — Compare material palettes (add)

**Turn-1 intent:** Compare material palettes. Exercise the workflow with this concrete starting case: Two original color layouts.

**Fixtures:** Two original color layouts.

**Hidden checks:** Geometry remains unchanged across colors.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Resolve uncuttable details. | Earlier sample: Small isolated piece with thin neck. Expected: Review flags geometry failure. |

### S7 — Adjust original template scale (add)

**Turn-1 intent:** Adjust original template scale. Exercise the workflow with this concrete starting case: Two size presets and a scale mark.

**Fixtures:** Two size presets and a scale mark.

**Hidden checks:** Print reference matches each size.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Compare material palettes. | Earlier sample: Two original color layouts. Expected: Geometry remains unchanged across colors. |

### S8 — Arrange cut shapes on stock (add)

**Turn-1 intent:** Arrange cut shapes on stock. Exercise the workflow with this concrete starting case: Scrap sheet with missing corner.

**Fixtures:** Scrap sheet with missing corner.

**Hidden checks:** All shapes lie in known available geometry.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Adjust original template scale. | Earlier sample: Two size presets and a scale mark. Expected: Print reference matches each size. |

### S9 — Track revision changes (add)

**Turn-1 intent:** Track revision changes. Exercise the workflow with this concrete starting case: One revised seam and one recolored piece.

**Fixtures:** One revised seam and one recolored piece.

**Hidden checks:** Cut geometry and visual differences are separate.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Arrange cut shapes on stock. | Earlier sample: Scrap sheet with missing corner. Expected: All shapes lie in known available geometry. |

### S10 — Export a full-scale workshop proof (add)

**Turn-1 intent:** Export a full-scale workshop proof. Exercise the workflow with this concrete starting case: Approved layout and seam inventory.

**Fixtures:** Approved layout and seam inventory.

**Hidden checks:** Geometry reimports at correct scale.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Track revision changes. | Earlier sample: One revised seam and one recolored piece. Expected: Cut geometry and visual differences are separate. |

[Source idea](https://product-idea-shortlist.parichaymago.chatgpt.site/)
