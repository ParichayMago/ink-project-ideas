# ranked-surface-articulation-planner — Surface articulation planner

## Persona

Surface design engineer who can test new behavior with saved examples and report what actually happened.

## Stack

- Language: C++
- Build: cmake -S . -B build && cmake --build build
- Test: ctest --test-dir build --output-on-failure
- Marker: CMakeLists.txt
- Starter: a CMake C++ executable and a CTest smoke check. Use seeded input files and deterministic view snapshots in headless sessions. Stage a locally available desktop toolkit before GUI work.

## Product thinking

My role is surface design engineer. I need to simulate how a surface bends, alter a seam, and verify the flattened and assembled shapes still fit.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Read a panel surface** (support) | Read a panel surface. Exercise the workflow with this concrete starting case: Three polygons with shared edges. | Topology and panel ids are correct. | Three polygons with shared edges. | From observed results | None new |
| 2 | **Compute a flattened pattern** (add) | Compute a flattened pattern. Exercise the workflow with this concrete starting case: Simple developable fixture. | Seam lengths match original. | Simple developable fixture. | See S2 | None new |
| 3 | **Compare fold transforms** (add) | Compare fold transforms. Exercise the workflow with this concrete starting case: One fold angle and orientation change. | Assembled coordinates match reference. | One fold angle and orientation change. | See S3 | None new |
| 4 | **Track seam correspondences** (add) | Track seam correspondences. Exercise the workflow with this concrete starting case: Two panels with reordered vertices. | Shared sides are paired correctly. | Two panels with reordered vertices. | See S4 | None new |
| 5 | **Detect folding collisions** (reliability) | Detect folding collisions. Exercise the workflow with this concrete starting case: Two panels cross in an intermediate pose. | Collision names both panels and angle. | Two panels cross in an intermediate pose. | See S5 | None new |
| 6 | **Repair a seam mismatch** (add) | Repair a seam mismatch. Exercise the workflow with this concrete starting case: One proposed cut with differing endpoints. | Reviewed adjustment closes the seam. | One proposed cut with differing endpoints. | See S6 | None new |
| 7 | **Handle non-developable input** (support) | Handle non-developable input. Exercise the workflow with this concrete starting case: Curved fixture with unavoidable distortion. | Residual strain is visible. | Curved fixture with unavoidable distortion. | See S7 | None new |
| 8 | **Compare alternative articulation plans** (add) | Compare alternative articulation plans. Exercise the workflow with this concrete starting case: Two valid seams with different material waste. | Reported tradeoffs match measurements. | Two valid seams with different material waste. | See S8 | None new |
| 9 | **Verify round-trip assembly** (add) | Verify round-trip assembly. Exercise the workflow with this concrete starting case: Saved pattern flattened and assembled again. | Key landmarks stay within tolerance. | Saved pattern flattened and assembled again. | See S9 | None new |
| 10 | **Export a fabrication study** (add) | Export a fabrication study. Exercise the workflow with this concrete starting case: Approved edges and rejected alternatives. | A second viewer reconstructs geometry. | Approved edges and rejected alternatives. | See S10 | None new |

## Session plans

### S1 — Read a panel surface (support)

**Turn-1 intent:** Read a panel surface. Exercise the workflow with this concrete starting case: Three polygons with shared edges.

**Fixtures:** Three polygons with shared edges.

**Hidden checks:** Topology and panel ids are correct.

### S2 — Compute a flattened pattern (add)

**Turn-1 intent:** Compute a flattened pattern. Exercise the workflow with this concrete starting case: Simple developable fixture.

**Fixtures:** Simple developable fixture.

**Hidden checks:** Seam lengths match original.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Read a panel surface. | Earlier sample: Three polygons with shared edges. Expected: Topology and panel ids are correct. |

### S3 — Compare fold transforms (add)

**Turn-1 intent:** Compare fold transforms. Exercise the workflow with this concrete starting case: One fold angle and orientation change.

**Fixtures:** One fold angle and orientation change.

**Hidden checks:** Assembled coordinates match reference.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Compute a flattened pattern. | Earlier sample: Simple developable fixture. Expected: Seam lengths match original. |

### S4 — Track seam correspondences (add)

**Turn-1 intent:** Track seam correspondences. Exercise the workflow with this concrete starting case: Two panels with reordered vertices.

**Fixtures:** Two panels with reordered vertices.

**Hidden checks:** Shared sides are paired correctly.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Compare fold transforms. | Earlier sample: One fold angle and orientation change. Expected: Assembled coordinates match reference. |

### S5 — Detect folding collisions (reliability)

**Turn-1 intent:** Detect folding collisions. Exercise the workflow with this concrete starting case: Two panels cross in an intermediate pose.

**Fixtures:** Two panels cross in an intermediate pose.

**Hidden checks:** Collision names both panels and angle.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Track seam correspondences. | Earlier sample: Two panels with reordered vertices. Expected: Shared sides are paired correctly. |

### S6 — Repair a seam mismatch (add)

**Turn-1 intent:** Repair a seam mismatch. Exercise the workflow with this concrete starting case: One proposed cut with differing endpoints.

**Fixtures:** One proposed cut with differing endpoints.

**Hidden checks:** Reviewed adjustment closes the seam.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Detect folding collisions. | Earlier sample: Two panels cross in an intermediate pose. Expected: Collision names both panels and angle. |

### S7 — Handle non-developable input (support)

**Turn-1 intent:** Handle non-developable input. Exercise the workflow with this concrete starting case: Curved fixture with unavoidable distortion.

**Fixtures:** Curved fixture with unavoidable distortion.

**Hidden checks:** Residual strain is visible.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Repair a seam mismatch. | Earlier sample: One proposed cut with differing endpoints. Expected: Reviewed adjustment closes the seam. |

### S8 — Compare alternative articulation plans (add)

**Turn-1 intent:** Compare alternative articulation plans. Exercise the workflow with this concrete starting case: Two valid seams with different material waste.

**Fixtures:** Two valid seams with different material waste.

**Hidden checks:** Reported tradeoffs match measurements.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Handle non-developable input. | Earlier sample: Curved fixture with unavoidable distortion. Expected: Residual strain is visible. |

### S9 — Verify round-trip assembly (add)

**Turn-1 intent:** Verify round-trip assembly. Exercise the workflow with this concrete starting case: Saved pattern flattened and assembled again.

**Fixtures:** Saved pattern flattened and assembled again.

**Hidden checks:** Key landmarks stay within tolerance.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Compare alternative articulation plans. | Earlier sample: Two valid seams with different material waste. Expected: Reported tradeoffs match measurements. |

### S10 — Export a fabrication study (add)

**Turn-1 intent:** Export a fabrication study. Exercise the workflow with this concrete starting case: Approved edges and rejected alternatives.

**Fixtures:** Approved edges and rejected alternatives.

**Hidden checks:** A second viewer reconstructs geometry.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Verify round-trip assembly. | Earlier sample: Saved pattern flattened and assembled again. Expected: Key landmarks stay within tolerance. |

[Source idea](https://product-idea-shortlist.parichaymago.chatgpt.site/)
