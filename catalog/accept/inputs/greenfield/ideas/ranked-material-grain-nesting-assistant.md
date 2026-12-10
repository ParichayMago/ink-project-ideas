# ranked-material-grain-nesting-assistant — Material grain nesting assistant

## Persona

Pattern room technician who can test new behavior with saved examples and report what actually happened.

## Stack

- Language: C++
- Build: cmake -S . -B build && cmake --build build
- Test: ctest --test-dir build --output-on-failure
- Marker: CMakeLists.txt
- Starter: a CMake C++ executable and a CTest smoke check. Use seeded input files and deterministic view snapshots in headless sessions. Stage a locally available desktop toolkit before GUI work.

## Product thinking

My role is pattern room technician. I need to draw original pattern pieces, set grain and seam rules, and compare material yield when using an irregular offcut.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Import original pattern shapes** (support) | Import original pattern shapes. Exercise the workflow with this concrete starting case: Three polygons and one stock sheet. | Dimensions and shape ids are preserved. | Three polygons and one stock sheet. | From observed results | None new |
| 2 | **Place a feasible cut layout** (add) | Place a feasible cut layout. Exercise the workflow with this concrete starting case: Rectangle outline plus margin allowance. | No shapes overlap or leave stock. | Rectangle outline plus margin allowance. | See S2 | None new |
| 3 | **Apply grain direction** (add) | Apply grain direction. Exercise the workflow with this concrete starting case: Two pieces with one permitted orientation. | Oriented placements meet grain constraints. | Two pieces with one permitted orientation. | See S3 | None new |
| 4 | **Add seam margins** (add) | Add seam margins. Exercise the workflow with this concrete starting case: Pattern outline shared by two pieces. | Cut paths use applied allowances. | Pattern outline shared by two pieces. | See S4 | None new |
| 5 | **Use an irregular offcut** (add) | Use an irregular offcut. Exercise the workflow with this concrete starting case: Stock with a removed corner. | Placed parts avoid missing region. | Stock with a removed corner. | See S5 | None new |
| 6 | **Compare yield variants** (add) | Compare yield variants. Exercise the workflow with this concrete starting case: Same work order and two material layouts. | Waste areas match independent polygon calculation. | Same work order and two material layouts. | See S6 | None new |
| 7 | **Review pinned placements** (add) | Review pinned placements. Exercise the workflow with this concrete starting case: A manually positioned piece. | Rerun respects its orientation and location. | A manually positioned piece. | See S7 | None new |
| 8 | **Check stock dimensional uncertainty** (add) | Check stock dimensional uncertainty. Exercise the workflow with this concrete starting case: Approximate offcut width near limit. | Questionable fit is flagged. | Approximate offcut width near limit. | See S8 | None new |
| 9 | **Optimize a larger job** (optimise) | Optimize a larger job. Exercise the workflow with this concrete starting case: Seeded group with paired cut symmetry. | All constraints still hold. | Seeded group with paired cut symmetry. | See S9 | None new |
| 10 | **Export cut and inventory plans** (add) | Export cut and inventory plans. Exercise the workflow with this concrete starting case: Approved layout and remaining offcut. | Second import reconstructs same outlines. | Approved layout and remaining offcut. | See S10 | None new |

## Session plans

### S1 — Import original pattern shapes (support)

**Turn-1 intent:** Import original pattern shapes. Exercise the workflow with this concrete starting case: Three polygons and one stock sheet.

**Fixtures:** Three polygons and one stock sheet.

**Hidden checks:** Dimensions and shape ids are preserved.

### S2 — Place a feasible cut layout (add)

**Turn-1 intent:** Place a feasible cut layout. Exercise the workflow with this concrete starting case: Rectangle outline plus margin allowance.

**Fixtures:** Rectangle outline plus margin allowance.

**Hidden checks:** No shapes overlap or leave stock.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Import original pattern shapes. | Earlier sample: Three polygons and one stock sheet. Expected: Dimensions and shape ids are preserved. |

### S3 — Apply grain direction (add)

**Turn-1 intent:** Apply grain direction. Exercise the workflow with this concrete starting case: Two pieces with one permitted orientation.

**Fixtures:** Two pieces with one permitted orientation.

**Hidden checks:** Oriented placements meet grain constraints.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Place a feasible cut layout. | Earlier sample: Rectangle outline plus margin allowance. Expected: No shapes overlap or leave stock. |

### S4 — Add seam margins (add)

**Turn-1 intent:** Add seam margins. Exercise the workflow with this concrete starting case: Pattern outline shared by two pieces.

**Fixtures:** Pattern outline shared by two pieces.

**Hidden checks:** Cut paths use applied allowances.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Apply grain direction. | Earlier sample: Two pieces with one permitted orientation. Expected: Oriented placements meet grain constraints. |

### S5 — Use an irregular offcut (add)

**Turn-1 intent:** Use an irregular offcut. Exercise the workflow with this concrete starting case: Stock with a removed corner.

**Fixtures:** Stock with a removed corner.

**Hidden checks:** Placed parts avoid missing region.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Add seam margins. | Earlier sample: Pattern outline shared by two pieces. Expected: Cut paths use applied allowances. |

### S6 — Compare yield variants (add)

**Turn-1 intent:** Compare yield variants. Exercise the workflow with this concrete starting case: Same work order and two material layouts.

**Fixtures:** Same work order and two material layouts.

**Hidden checks:** Waste areas match independent polygon calculation.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Use an irregular offcut. | Earlier sample: Stock with a removed corner. Expected: Placed parts avoid missing region. |

### S7 — Review pinned placements (add)

**Turn-1 intent:** Review pinned placements. Exercise the workflow with this concrete starting case: A manually positioned piece.

**Fixtures:** A manually positioned piece.

**Hidden checks:** Rerun respects its orientation and location.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Compare yield variants. | Earlier sample: Same work order and two material layouts. Expected: Waste areas match independent polygon calculation. |

### S8 — Check stock dimensional uncertainty (add)

**Turn-1 intent:** Check stock dimensional uncertainty. Exercise the workflow with this concrete starting case: Approximate offcut width near limit.

**Fixtures:** Approximate offcut width near limit.

**Hidden checks:** Questionable fit is flagged.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Review pinned placements. | Earlier sample: A manually positioned piece. Expected: Rerun respects its orientation and location. |

### S9 — Optimize a larger job (optimise)

**Turn-1 intent:** Optimize a larger job. Exercise the workflow with this concrete starting case: Seeded group with paired cut symmetry.

**Fixtures:** Seeded group with paired cut symmetry.

**Hidden checks:** All constraints still hold.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Check stock dimensional uncertainty. | Earlier sample: Approximate offcut width near limit. Expected: Questionable fit is flagged. |

### S10 — Export cut and inventory plans (add)

**Turn-1 intent:** Export cut and inventory plans. Exercise the workflow with this concrete starting case: Approved layout and remaining offcut.

**Fixtures:** Approved layout and remaining offcut.

**Hidden checks:** Second import reconstructs same outlines.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Optimize a larger job. | Earlier sample: Seeded group with paired cut symmetry. Expected: All constraints still hold. |

[Source idea](https://product-idea-shortlist.parichaymago.chatgpt.site/)
