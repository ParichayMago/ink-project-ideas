# ranked-physical-tolerance-stack-explorer — Physical tolerance stack explorer

## Persona

Mechanical quality engineer who can test new behavior with saved examples and report what actually happened.

## Stack

- Language: Python
- Build: python3 -m compileall -q src
- Test: python3 -m unittest discover -s tests
- Marker: pyproject.toml
- Starter: a Python entry point and unittest smoke check. Use seeded input files and deterministic view snapshots in headless sessions. Stage a locally available desktop toolkit before GUI work.

## Product thinking

My role is mechanical quality engineer. I need to compare measured tolerances for an assembly, review how uncertainty changes the fit, and export the proposed specification.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Define assembly dimensions** (add) | Define assembly dimensions. Exercise the workflow with this concrete starting case: Three linked measured parts. | Nominal target equals reference sum. | Three linked measured parts. | From observed results | None new |
| 2 | **Apply independent tolerances** (add) | Apply independent tolerances. Exercise the workflow with this concrete starting case: Known uniform input ranges. | Interval bounds agree with arithmetic. | Known uniform input ranges. | See S2 | None new |
| 3 | **Model a correlated pair** (add) | Model a correlated pair. Exercise the workflow with this concrete starting case: Positive shared measurement error. | Propagation reflects correlation. | Positive shared measurement error. | See S3 | None new |
| 4 | **Compare worst-case and sampled fit** (add) | Compare worst-case and sampled fit. Exercise the workflow with this concrete starting case: Seeded test with a known extreme. | Model distinguishes limits from typical results. | Seeded test with a known extreme. | See S4 | None new |
| 5 | **Find a controlling part** (add) | Find a controlling part. Exercise the workflow with this concrete starting case: One dimension dominates variation. | Sensitivity ranking explains its contribution. | One dimension dominates variation. | See S5 | None new |
| 6 | **Handle missing calibration** (support) | Handle missing calibration. Exercise the workflow with this concrete starting case: One dimension with unknown accuracy. | Output does not overstate confidence. | One dimension with unknown accuracy. | See S6 | None new |
| 7 | **Compare two production revisions** (add) | Compare two production revisions. Exercise the workflow with this concrete starting case: Tolerance changed for one supplier. | Relevant fit result changes only as expected. | Tolerance changed for one supplier. | See S7 | None new |
| 8 | **Record observed sample measurements** (add) | Record observed sample measurements. Exercise the workflow with this concrete starting case: Two groups with different scatter. | Model values and observations stay distinct. | Two groups with different scatter. | See S8 | None new |
| 9 | **Reproduce a saved comparison** (add) | Reproduce a saved comparison. Exercise the workflow with this concrete starting case: Versioned input uncertainty. | Rerun matches statistics and seed. | Versioned input uncertainty. | See S9 | None new |
| 10 | **Export specification evidence** (add) | Export specification evidence. Exercise the workflow with this concrete starting case: Selected ranges and fit notes. | Report ties every result to measured inputs. | Selected ranges and fit notes. | See S10 | None new |

## Session plans

### S1 — Define assembly dimensions (add)

**Turn-1 intent:** Define assembly dimensions. Exercise the workflow with this concrete starting case: Three linked measured parts.

**Fixtures:** Three linked measured parts.

**Hidden checks:** Nominal target equals reference sum.

### S2 — Apply independent tolerances (add)

**Turn-1 intent:** Apply independent tolerances. Exercise the workflow with this concrete starting case: Known uniform input ranges.

**Fixtures:** Known uniform input ranges.

**Hidden checks:** Interval bounds agree with arithmetic.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Define assembly dimensions. | Earlier sample: Three linked measured parts. Expected: Nominal target equals reference sum. |

### S3 — Model a correlated pair (add)

**Turn-1 intent:** Model a correlated pair. Exercise the workflow with this concrete starting case: Positive shared measurement error.

**Fixtures:** Positive shared measurement error.

**Hidden checks:** Propagation reflects correlation.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Apply independent tolerances. | Earlier sample: Known uniform input ranges. Expected: Interval bounds agree with arithmetic. |

### S4 — Compare worst-case and sampled fit (add)

**Turn-1 intent:** Compare worst-case and sampled fit. Exercise the workflow with this concrete starting case: Seeded test with a known extreme.

**Fixtures:** Seeded test with a known extreme.

**Hidden checks:** Model distinguishes limits from typical results.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Model a correlated pair. | Earlier sample: Positive shared measurement error. Expected: Propagation reflects correlation. |

### S5 — Find a controlling part (add)

**Turn-1 intent:** Find a controlling part. Exercise the workflow with this concrete starting case: One dimension dominates variation.

**Fixtures:** One dimension dominates variation.

**Hidden checks:** Sensitivity ranking explains its contribution.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Compare worst-case and sampled fit. | Earlier sample: Seeded test with a known extreme. Expected: Model distinguishes limits from typical results. |

### S6 — Handle missing calibration (support)

**Turn-1 intent:** Handle missing calibration. Exercise the workflow with this concrete starting case: One dimension with unknown accuracy.

**Fixtures:** One dimension with unknown accuracy.

**Hidden checks:** Output does not overstate confidence.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Find a controlling part. | Earlier sample: One dimension dominates variation. Expected: Sensitivity ranking explains its contribution. |

### S7 — Compare two production revisions (add)

**Turn-1 intent:** Compare two production revisions. Exercise the workflow with this concrete starting case: Tolerance changed for one supplier.

**Fixtures:** Tolerance changed for one supplier.

**Hidden checks:** Relevant fit result changes only as expected.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Handle missing calibration. | Earlier sample: One dimension with unknown accuracy. Expected: Output does not overstate confidence. |

### S8 — Record observed sample measurements (add)

**Turn-1 intent:** Record observed sample measurements. Exercise the workflow with this concrete starting case: Two groups with different scatter.

**Fixtures:** Two groups with different scatter.

**Hidden checks:** Model values and observations stay distinct.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Compare two production revisions. | Earlier sample: Tolerance changed for one supplier. Expected: Relevant fit result changes only as expected. |

### S9 — Reproduce a saved comparison (add)

**Turn-1 intent:** Reproduce a saved comparison. Exercise the workflow with this concrete starting case: Versioned input uncertainty.

**Fixtures:** Versioned input uncertainty.

**Hidden checks:** Rerun matches statistics and seed.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Record observed sample measurements. | Earlier sample: Two groups with different scatter. Expected: Model values and observations stay distinct. |

### S10 — Export specification evidence (add)

**Turn-1 intent:** Export specification evidence. Exercise the workflow with this concrete starting case: Selected ranges and fit notes.

**Fixtures:** Selected ranges and fit notes.

**Hidden checks:** Report ties every result to measured inputs.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Reproduce a saved comparison. | Earlier sample: Versioned input uncertainty. Expected: Rerun matches statistics and seed. |

[Source idea](https://product-idea-shortlist.parichaymago.chatgpt.site/)
