# ranked-robot-gripper-test-scene — Robot gripper test scene

## Persona

Robotics simulation engineer who can test new behavior with saved examples and report what actually happened.

## Stack

- Language: C++
- Build: cmake -S . -B build && cmake --build build
- Test: ctest --test-dir build --output-on-failure
- Marker: CMakeLists.txt
- Starter: a CMake C++ executable and a CTest smoke check. Use seeded input files and deterministic view snapshots in headless sessions. Stage a locally available desktop toolkit before GUI work.

## Product thinking

My role is robotics simulation engineer. I need to run a set of gripper simulations on original objects, compare grip failures, and save a repeatable benchmark scene.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Load a synthetic object and grip pose** (support) | Load a synthetic object and grip pose. Exercise the workflow with this concrete starting case: Three shapes on a tabletop. | Positions align with defined coordinates. | Three shapes on a tabletop. | From observed results | None new |
| 2 | **Simulate initial closure** (add) | Simulate initial closure. Exercise the workflow with this concrete starting case: One centered cube. | Result reports symmetric contact. | One centered cube. | See S2 | None new |
| 3 | **Test off-center grasp** (add) | Test off-center grasp. Exercise the workflow with this concrete starting case: Cube shifted toward one jaw. | Contact order matches geometry. | Cube shifted toward one jaw. | See S3 | None new |
| 4 | **Compare friction settings** (add) | Compare friction settings. Exercise the workflow with this concrete starting case: Two toy material properties. | Observed slip follows fixture expectation. | Two toy material properties. | See S4 | None new |
| 5 | **Configure candidate grips** (add) | Configure candidate grips. Exercise the workflow with this concrete starting case: One narrow and one wide approach. | Each uses its recorded clearance. | One narrow and one wide approach. | See S5 | None new |
| 6 | **Replay failed grasps** (add) | Replay failed grasps. Exercise the workflow with this concrete starting case: A tilted object and missed contact. | Same input reproduces failure. | A tilted object and missed contact. | See S6 | None new |
| 7 | **Measure repeatable outcomes** (add) | Measure repeatable outcomes. Exercise the workflow with this concrete starting case: Seeded pose noise across trials. | Aggregate matches held-out simulation. | Seeded pose noise across trials. | See S7 | None new |
| 8 | **Review contact boundaries** (add) | Review contact boundaries. Exercise the workflow with this concrete starting case: Borderline depth and tolerance. | Uncertainty is surfaced. | Borderline depth and tolerance. | See S8 | None new |
| 9 | **Bundle stress tests** (add) | Bundle stress tests. Exercise the workflow with this concrete starting case: Three objects and a withheld orientation. | Case ids and results remain distinct. | Three objects and a withheld orientation. | See S9 | None new |
| 10 | **Export an approved benchmark** (add) | Export an approved benchmark. Exercise the workflow with this concrete starting case: Chosen poses with expected contact events. | Independent replay reconstructs outcomes. | Chosen poses with expected contact events. | See S10 | None new |

## Session plans

### S1 — Load a synthetic object and grip pose (support)

**Turn-1 intent:** Load a synthetic object and grip pose. Exercise the workflow with this concrete starting case: Three shapes on a tabletop.

**Fixtures:** Three shapes on a tabletop.

**Hidden checks:** Positions align with defined coordinates.

### S2 — Simulate initial closure (add)

**Turn-1 intent:** Simulate initial closure. Exercise the workflow with this concrete starting case: One centered cube.

**Fixtures:** One centered cube.

**Hidden checks:** Result reports symmetric contact.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Load a synthetic object and grip pose. | Earlier sample: Three shapes on a tabletop. Expected: Positions align with defined coordinates. |

### S3 — Test off-center grasp (add)

**Turn-1 intent:** Test off-center grasp. Exercise the workflow with this concrete starting case: Cube shifted toward one jaw.

**Fixtures:** Cube shifted toward one jaw.

**Hidden checks:** Contact order matches geometry.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Simulate initial closure. | Earlier sample: One centered cube. Expected: Result reports symmetric contact. |

### S4 — Compare friction settings (add)

**Turn-1 intent:** Compare friction settings. Exercise the workflow with this concrete starting case: Two toy material properties.

**Fixtures:** Two toy material properties.

**Hidden checks:** Observed slip follows fixture expectation.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Test off-center grasp. | Earlier sample: Cube shifted toward one jaw. Expected: Contact order matches geometry. |

### S5 — Configure candidate grips (add)

**Turn-1 intent:** Configure candidate grips. Exercise the workflow with this concrete starting case: One narrow and one wide approach.

**Fixtures:** One narrow and one wide approach.

**Hidden checks:** Each uses its recorded clearance.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Compare friction settings. | Earlier sample: Two toy material properties. Expected: Observed slip follows fixture expectation. |

### S6 — Replay failed grasps (add)

**Turn-1 intent:** Replay failed grasps. Exercise the workflow with this concrete starting case: A tilted object and missed contact.

**Fixtures:** A tilted object and missed contact.

**Hidden checks:** Same input reproduces failure.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Configure candidate grips. | Earlier sample: One narrow and one wide approach. Expected: Each uses its recorded clearance. |

### S7 — Measure repeatable outcomes (add)

**Turn-1 intent:** Measure repeatable outcomes. Exercise the workflow with this concrete starting case: Seeded pose noise across trials.

**Fixtures:** Seeded pose noise across trials.

**Hidden checks:** Aggregate matches held-out simulation.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Replay failed grasps. | Earlier sample: A tilted object and missed contact. Expected: Same input reproduces failure. |

### S8 — Review contact boundaries (add)

**Turn-1 intent:** Review contact boundaries. Exercise the workflow with this concrete starting case: Borderline depth and tolerance.

**Fixtures:** Borderline depth and tolerance.

**Hidden checks:** Uncertainty is surfaced.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Measure repeatable outcomes. | Earlier sample: Seeded pose noise across trials. Expected: Aggregate matches held-out simulation. |

### S9 — Bundle stress tests (add)

**Turn-1 intent:** Bundle stress tests. Exercise the workflow with this concrete starting case: Three objects and a withheld orientation.

**Fixtures:** Three objects and a withheld orientation.

**Hidden checks:** Case ids and results remain distinct.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Review contact boundaries. | Earlier sample: Borderline depth and tolerance. Expected: Uncertainty is surfaced. |

### S10 — Export an approved benchmark (add)

**Turn-1 intent:** Export an approved benchmark. Exercise the workflow with this concrete starting case: Chosen poses with expected contact events.

**Fixtures:** Chosen poses with expected contact events.

**Hidden checks:** Independent replay reconstructs outcomes.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Bundle stress tests. | Earlier sample: Three objects and a withheld orientation. Expected: Case ids and results remain distinct. |

[Source idea](https://product-idea-shortlist.parichaymago.chatgpt.site/)
