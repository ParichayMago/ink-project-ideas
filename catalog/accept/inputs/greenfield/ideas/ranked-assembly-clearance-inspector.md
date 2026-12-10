# ranked-assembly-clearance-inspector — Assembly clearance inspector

## Persona

Mechanical design engineer who can test new behavior with saved examples and report what actually happened.

## Stack

- Language: C++
- Build: cmake -S . -B build && cmake --build build
- Test: ctest --test-dir build --output-on-failure
- Marker: CMakeLists.txt
- Starter: a CMake C++ executable and a CTest smoke check. Use seeded input files and deterministic view snapshots in headless sessions. Stage a locally available desktop toolkit before GUI work.

## Product thinking

My role is mechanical design engineer. I need to import a moving assembly, flag collisions at a specific pose, revise a clearance, and repeat the full motion check.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Import assembly geometry** (support) | Import assembly geometry. Exercise the workflow with this concrete starting case: Two generated parts with known gap. | Reported clearance matches dimensions. | Two generated parts with known gap. | From observed results | None new |
| 2 | **Explore a motion interval** (add) | Explore a motion interval. Exercise the workflow with this concrete starting case: One part translating past an interference. | First overlap is localized. | One part translating past an interference. | See S2 | None new |
| 3 | **Handle rotated components** (support) | Handle rotated components. Exercise the workflow with this concrete starting case: A swept part with known corner path. | Measurements use transformed geometry. | A swept part with known corner path. | See S3 | None new |
| 4 | **Attribute conflicting surfaces** (add) | Attribute conflicting surfaces. Exercise the workflow with this concrete starting case: Two near faces and one collision. | Exact contacting pair is reported. | Two near faces and one collision. | See S4 | None new |
| 5 | **Apply clearance thresholds** (add) | Apply clearance thresholds. Exercise the workflow with this concrete starting case: Different clearances by part family. | Only relevant violations appear. | Different clearances by part family. | See S5 | None new |
| 6 | **Inspect near-contact tolerance** (add) | Inspect near-contact tolerance. Exercise the workflow with this concrete starting case: Borderline offset and uncertain dimensions. | Ambiguity is visible. | Borderline offset and uncertain dimensions. | See S6 | None new |
| 7 | **Compare design revisions** (add) | Compare design revisions. Exercise the workflow with this concrete starting case: Reduced part width clears one region. | Resolved collision disappears at expected pose. | Reduced part width clears one region. | See S7 | None new |
| 8 | **Save inspection cases** (add) | Save inspection cases. Exercise the workflow with this concrete starting case: Two movements with distinct limits. | Each case reopens independently. | Two movements with distinct limits. | See S8 | None new |
| 9 | **Index dense geometry** (optimise) | Index dense geometry. Exercise the workflow with this concrete starting case: Many decoy parts and one actual contact. | Accelerated result matches exhaustive sample. | Many decoy parts and one actual contact. | See S9 | None new |
| 10 | **Export an assembly report** (add) | Export an assembly report. Exercise the workflow with this concrete starting case: Approved sweep and unresolved point. | Report preserves pose, part id, and units. | Approved sweep and unresolved point. | See S10 | None new |

## Session plans

### S1 — Import assembly geometry (support)

**Turn-1 intent:** Import assembly geometry. Exercise the workflow with this concrete starting case: Two generated parts with known gap.

**Fixtures:** Two generated parts with known gap.

**Hidden checks:** Reported clearance matches dimensions.

### S2 — Explore a motion interval (add)

**Turn-1 intent:** Explore a motion interval. Exercise the workflow with this concrete starting case: One part translating past an interference.

**Fixtures:** One part translating past an interference.

**Hidden checks:** First overlap is localized.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Import assembly geometry. | Earlier sample: Two generated parts with known gap. Expected: Reported clearance matches dimensions. |

### S3 — Handle rotated components (support)

**Turn-1 intent:** Handle rotated components. Exercise the workflow with this concrete starting case: A swept part with known corner path.

**Fixtures:** A swept part with known corner path.

**Hidden checks:** Measurements use transformed geometry.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Explore a motion interval. | Earlier sample: One part translating past an interference. Expected: First overlap is localized. |

### S4 — Attribute conflicting surfaces (add)

**Turn-1 intent:** Attribute conflicting surfaces. Exercise the workflow with this concrete starting case: Two near faces and one collision.

**Fixtures:** Two near faces and one collision.

**Hidden checks:** Exact contacting pair is reported.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Handle rotated components. | Earlier sample: A swept part with known corner path. Expected: Measurements use transformed geometry. |

### S5 — Apply clearance thresholds (add)

**Turn-1 intent:** Apply clearance thresholds. Exercise the workflow with this concrete starting case: Different clearances by part family.

**Fixtures:** Different clearances by part family.

**Hidden checks:** Only relevant violations appear.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Attribute conflicting surfaces. | Earlier sample: Two near faces and one collision. Expected: Exact contacting pair is reported. |

### S6 — Inspect near-contact tolerance (add)

**Turn-1 intent:** Inspect near-contact tolerance. Exercise the workflow with this concrete starting case: Borderline offset and uncertain dimensions.

**Fixtures:** Borderline offset and uncertain dimensions.

**Hidden checks:** Ambiguity is visible.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Apply clearance thresholds. | Earlier sample: Different clearances by part family. Expected: Only relevant violations appear. |

### S7 — Compare design revisions (add)

**Turn-1 intent:** Compare design revisions. Exercise the workflow with this concrete starting case: Reduced part width clears one region.

**Fixtures:** Reduced part width clears one region.

**Hidden checks:** Resolved collision disappears at expected pose.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Inspect near-contact tolerance. | Earlier sample: Borderline offset and uncertain dimensions. Expected: Ambiguity is visible. |

### S8 — Save inspection cases (add)

**Turn-1 intent:** Save inspection cases. Exercise the workflow with this concrete starting case: Two movements with distinct limits.

**Fixtures:** Two movements with distinct limits.

**Hidden checks:** Each case reopens independently.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Compare design revisions. | Earlier sample: Reduced part width clears one region. Expected: Resolved collision disappears at expected pose. |

### S9 — Index dense geometry (optimise)

**Turn-1 intent:** Index dense geometry. Exercise the workflow with this concrete starting case: Many decoy parts and one actual contact.

**Fixtures:** Many decoy parts and one actual contact.

**Hidden checks:** Accelerated result matches exhaustive sample.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Save inspection cases. | Earlier sample: Two movements with distinct limits. Expected: Each case reopens independently. |

### S10 — Export an assembly report (add)

**Turn-1 intent:** Export an assembly report. Exercise the workflow with this concrete starting case: Approved sweep and unresolved point.

**Fixtures:** Approved sweep and unresolved point.

**Hidden checks:** Report preserves pose, part id, and units.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Index dense geometry. | Earlier sample: Many decoy parts and one actual contact. Expected: Accelerated result matches exhaustive sample. |

[Source idea](https://product-idea-shortlist.parichaymago.chatgpt.site/)
