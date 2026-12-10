# ranked-constraint-failure-minimizer — Constraint failure minimizer

## Persona

CAD support engineer who can test new behavior with saved examples and report what actually happened.

## Stack

- Language: C++
- Build: cmake -S . -B build && cmake --build build
- Test: ctest --test-dir build --output-on-failure
- Marker: CMakeLists.txt
- Starter: a CMake C++ executable and a CTest smoke check. Use seeded input files and deterministic view snapshots in headless sessions. Stage a locally available desktop toolkit before GUI work.

## Product thinking

My role is cad support engineer. I need to open an inconsistent sketch, isolate a reduced failing constraint set, make an improvement, and verify the original design rebuilds.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Read a sketch constraint set** (support) | Read a sketch constraint set. Exercise the workflow with this concrete starting case: Four points and three constraints. | Sketch exports each independent relation. | Four points and three constraints. | From observed results | None new |
| 2 | **Solve a valid sketch** (add) | Solve a valid sketch. Exercise the workflow with this concrete starting case: Triangle with known side lengths. | Residual matches tolerance. | Triangle with known side lengths. | See S2 | None new |
| 3 | **Detect inconsistency** (reliability) | Detect inconsistency. Exercise the workflow with this concrete starting case: Two incompatible length constraints. | Conflict is attributed to both. | Two incompatible length constraints. | See S3 | None new |
| 4 | **Remove irrelevant constraints** (add) | Remove irrelevant constraints. Exercise the workflow with this concrete starting case: A contradicted chain with extra dimensions. | Small witness still fails. | A contradicted chain with extra dimensions. | See S4 | None new |
| 5 | **Preserve dependent geometry** (add) | Preserve dependent geometry. Exercise the workflow with this concrete starting case: A parallel constraint needed by witness. | Removing prerequisite yields a different result. | A parallel constraint needed by witness. | See S5 | None new |
| 6 | **Compare repair choices** (add) | Compare repair choices. Exercise the workflow with this concrete starting case: Two removable constraints and one pinned. | Pinned rule is respected. | Two removable constraints and one pinned. | See S6 | None new |
| 7 | **Handle underconstrained sketches** (support) | Handle underconstrained sketches. Exercise the workflow with this concrete starting case: One free point remains. | Freedom is distinct from conflict. | One free point remains. | See S7 | None new |
| 8 | **Retest original after change** (add) | Retest original after change. Exercise the workflow with this concrete starting case: Improved witness and full sketch. | Both are solved under same settings. | Improved witness and full sketch. | See S8 | None new |
| 9 | **Record numerical sensitivity** (add) | Record numerical sensitivity. Exercise the workflow with this concrete starting case: Near-collinear input and threshold variation. | Tolerance-dependent failures are labeled. | Near-collinear input and threshold variation. | See S9 | None new |
| 10 | **Share an isolated reproducer** (add) | Share an isolated reproducer. Exercise the workflow with this concrete starting case: Bad sketch and minimal witness. | Second process finds same conflict. | Bad sketch and minimal witness. | See S10 | None new |

## Session plans

### S1 — Read a sketch constraint set (support)

**Turn-1 intent:** Read a sketch constraint set. Exercise the workflow with this concrete starting case: Four points and three constraints.

**Fixtures:** Four points and three constraints.

**Hidden checks:** Sketch exports each independent relation.

### S2 — Solve a valid sketch (add)

**Turn-1 intent:** Solve a valid sketch. Exercise the workflow with this concrete starting case: Triangle with known side lengths.

**Fixtures:** Triangle with known side lengths.

**Hidden checks:** Residual matches tolerance.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Read a sketch constraint set. | Earlier sample: Four points and three constraints. Expected: Sketch exports each independent relation. |

### S3 — Detect inconsistency (reliability)

**Turn-1 intent:** Detect inconsistency. Exercise the workflow with this concrete starting case: Two incompatible length constraints.

**Fixtures:** Two incompatible length constraints.

**Hidden checks:** Conflict is attributed to both.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Solve a valid sketch. | Earlier sample: Triangle with known side lengths. Expected: Residual matches tolerance. |

### S4 — Remove irrelevant constraints (add)

**Turn-1 intent:** Remove irrelevant constraints. Exercise the workflow with this concrete starting case: A contradicted chain with extra dimensions.

**Fixtures:** A contradicted chain with extra dimensions.

**Hidden checks:** Small witness still fails.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Detect inconsistency. | Earlier sample: Two incompatible length constraints. Expected: Conflict is attributed to both. |

### S5 — Preserve dependent geometry (add)

**Turn-1 intent:** Preserve dependent geometry. Exercise the workflow with this concrete starting case: A parallel constraint needed by witness.

**Fixtures:** A parallel constraint needed by witness.

**Hidden checks:** Removing prerequisite yields a different result.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Remove irrelevant constraints. | Earlier sample: A contradicted chain with extra dimensions. Expected: Small witness still fails. |

### S6 — Compare repair choices (add)

**Turn-1 intent:** Compare repair choices. Exercise the workflow with this concrete starting case: Two removable constraints and one pinned.

**Fixtures:** Two removable constraints and one pinned.

**Hidden checks:** Pinned rule is respected.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Preserve dependent geometry. | Earlier sample: A parallel constraint needed by witness. Expected: Removing prerequisite yields a different result. |

### S7 — Handle underconstrained sketches (support)

**Turn-1 intent:** Handle underconstrained sketches. Exercise the workflow with this concrete starting case: One free point remains.

**Fixtures:** One free point remains.

**Hidden checks:** Freedom is distinct from conflict.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Compare repair choices. | Earlier sample: Two removable constraints and one pinned. Expected: Pinned rule is respected. |

### S8 — Retest original after change (add)

**Turn-1 intent:** Retest original after change. Exercise the workflow with this concrete starting case: Improved witness and full sketch.

**Fixtures:** Improved witness and full sketch.

**Hidden checks:** Both are solved under same settings.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Handle underconstrained sketches. | Earlier sample: One free point remains. Expected: Freedom is distinct from conflict. |

### S9 — Record numerical sensitivity (add)

**Turn-1 intent:** Record numerical sensitivity. Exercise the workflow with this concrete starting case: Near-collinear input and threshold variation.

**Fixtures:** Near-collinear input and threshold variation.

**Hidden checks:** Tolerance-dependent failures are labeled.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Retest original after change. | Earlier sample: Improved witness and full sketch. Expected: Both are solved under same settings. |

### S10 — Share an isolated reproducer (add)

**Turn-1 intent:** Share an isolated reproducer. Exercise the workflow with this concrete starting case: Bad sketch and minimal witness.

**Fixtures:** Bad sketch and minimal witness.

**Hidden checks:** Second process finds same conflict.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Record numerical sensitivity. | Earlier sample: Near-collinear input and threshold variation. Expected: Tolerance-dependent failures are labeled. |

[Source idea](https://product-idea-shortlist.parichaymago.chatgpt.site/)
