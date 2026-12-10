# ranked-camera-projection-matching-overlay — Camera projection matching overlay

## Persona

Look-development artist who can test new behavior with saved examples and report what actually happened.

## Stack

- Language: C++
- Build: cmake -S . -B build && cmake --build build
- Test: ctest --test-dir build --output-on-failure
- Marker: CMakeLists.txt
- Starter: a CMake C++ executable and a CTest smoke check. Use seeded input files and deterministic view snapshots in headless sessions. Stage a locally available desktop toolkit before GUI work.

## Product thinking

My role is look-development artist. I need to open a reference photo and a matching scene, adjust control points, and save a camera fit with residual errors visible.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Load a synthetic scene and frame** (support) | Load a synthetic scene and frame. Exercise the workflow with this concrete starting case: Four calibration landmarks. | Landmark ids survive import. | Four calibration landmarks. | From observed results | None new |
| 2 | **Set initial camera geometry** (add) | Set initial camera geometry. Exercise the workflow with this concrete starting case: Known pinhole projection. | Projected points match reference. | Known pinhole projection. | See S2 | None new |
| 3 | **Fit alternate camera positions** (add) | Fit alternate camera positions. Exercise the workflow with this concrete starting case: One transformed image with known reference. | Estimated pose approaches true pose. | One transformed image with known reference. | See S3 | None new |
| 4 | **Handle lens shift** (support) | Handle lens shift. Exercise the workflow with this concrete starting case: Calibrated distortion grid. | Residual offsets follow selected model. | Calibrated distortion grid. | See S4 | None new |
| 5 | **Review bad control points** (add) | Review bad control points. Exercise the workflow with this concrete starting case: One deliberately moved marker. | Residual report localizes the outlier. | One deliberately moved marker. | See S5 | None new |
| 6 | **Compare several projection models** (add) | Compare several projection models. Exercise the workflow with this concrete starting case: Orthographic and perspective samples. | Correct model recovers lower error. | Orthographic and perspective samples. | See S6 | None new |
| 7 | **Measure uncertainty away from controls** (add) | Measure uncertainty away from controls. Exercise the workflow with this concrete starting case: Clustered landmarks on one side. | Weak coverage is marked. | Clustered landmarks on one side. | See S7 | None new |
| 8 | **Reuse saved calibration** (add) | Reuse saved calibration. Exercise the workflow with this concrete starting case: A second view of same setup. | Common intrinsics are kept separate from pose. | A second view of same setup. | See S8 | None new |
| 9 | **Check a revised scene** (add) | Check a revised scene. Exercise the workflow with this concrete starting case: One edited geometry landmark. | Stale correspondences are flagged. | One edited geometry landmark. | See S9 | None new |
| 10 | **Export calibration evidence** (add) | Export calibration evidence. Exercise the workflow with this concrete starting case: Approved fit and residuals. | Another process reproduces projection. | Approved fit and residuals. | See S10 | None new |

## Session plans

### S1 — Load a synthetic scene and frame (support)

**Turn-1 intent:** Load a synthetic scene and frame. Exercise the workflow with this concrete starting case: Four calibration landmarks.

**Fixtures:** Four calibration landmarks.

**Hidden checks:** Landmark ids survive import.

### S2 — Set initial camera geometry (add)

**Turn-1 intent:** Set initial camera geometry. Exercise the workflow with this concrete starting case: Known pinhole projection.

**Fixtures:** Known pinhole projection.

**Hidden checks:** Projected points match reference.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Load a synthetic scene and frame. | Earlier sample: Four calibration landmarks. Expected: Landmark ids survive import. |

### S3 — Fit alternate camera positions (add)

**Turn-1 intent:** Fit alternate camera positions. Exercise the workflow with this concrete starting case: One transformed image with known reference.

**Fixtures:** One transformed image with known reference.

**Hidden checks:** Estimated pose approaches true pose.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Set initial camera geometry. | Earlier sample: Known pinhole projection. Expected: Projected points match reference. |

### S4 — Handle lens shift (support)

**Turn-1 intent:** Handle lens shift. Exercise the workflow with this concrete starting case: Calibrated distortion grid.

**Fixtures:** Calibrated distortion grid.

**Hidden checks:** Residual offsets follow selected model.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Fit alternate camera positions. | Earlier sample: One transformed image with known reference. Expected: Estimated pose approaches true pose. |

### S5 — Review bad control points (add)

**Turn-1 intent:** Review bad control points. Exercise the workflow with this concrete starting case: One deliberately moved marker.

**Fixtures:** One deliberately moved marker.

**Hidden checks:** Residual report localizes the outlier.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Handle lens shift. | Earlier sample: Calibrated distortion grid. Expected: Residual offsets follow selected model. |

### S6 — Compare several projection models (add)

**Turn-1 intent:** Compare several projection models. Exercise the workflow with this concrete starting case: Orthographic and perspective samples.

**Fixtures:** Orthographic and perspective samples.

**Hidden checks:** Correct model recovers lower error.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Review bad control points. | Earlier sample: One deliberately moved marker. Expected: Residual report localizes the outlier. |

### S7 — Measure uncertainty away from controls (add)

**Turn-1 intent:** Measure uncertainty away from controls. Exercise the workflow with this concrete starting case: Clustered landmarks on one side.

**Fixtures:** Clustered landmarks on one side.

**Hidden checks:** Weak coverage is marked.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Compare several projection models. | Earlier sample: Orthographic and perspective samples. Expected: Correct model recovers lower error. |

### S8 — Reuse saved calibration (add)

**Turn-1 intent:** Reuse saved calibration. Exercise the workflow with this concrete starting case: A second view of same setup.

**Fixtures:** A second view of same setup.

**Hidden checks:** Common intrinsics are kept separate from pose.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Measure uncertainty away from controls. | Earlier sample: Clustered landmarks on one side. Expected: Weak coverage is marked. |

### S9 — Check a revised scene (add)

**Turn-1 intent:** Check a revised scene. Exercise the workflow with this concrete starting case: One edited geometry landmark.

**Fixtures:** One edited geometry landmark.

**Hidden checks:** Stale correspondences are flagged.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Reuse saved calibration. | Earlier sample: A second view of same setup. Expected: Common intrinsics are kept separate from pose. |

### S10 — Export calibration evidence (add)

**Turn-1 intent:** Export calibration evidence. Exercise the workflow with this concrete starting case: Approved fit and residuals.

**Fixtures:** Approved fit and residuals.

**Hidden checks:** Another process reproduces projection.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Check a revised scene. | Earlier sample: One edited geometry landmark. Expected: Stale correspondences are flagged. |

[Source idea](https://product-idea-shortlist.parichaymago.chatgpt.site/)
