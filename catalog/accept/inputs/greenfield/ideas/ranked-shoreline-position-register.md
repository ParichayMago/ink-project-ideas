# ranked-shoreline-position-register — Shoreline position register

## Persona

Coastal survey analyst who can test new behavior with saved examples and report what actually happened.

## Stack

- Language: Python
- Build: python3 -m compileall -q src
- Test: python3 -m unittest discover -s tests
- Marker: pyproject.toml
- Starter: a Python entry point and unittest smoke check. Use seeded input files and deterministic view snapshots in headless sessions. Stage a locally available desktop toolkit before GUI work.

## Product thinking

My role is coastal survey analyst. I need to import historical coastline traces, compare shore movement, and export segments that remain different after uncertainty bounds.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Import historical outlines** (support) | Import historical outlines. Exercise the workflow with this concrete starting case: Two synthetic shores with common baseline. | Data references and units are explicit. | Two synthetic shores with common baseline. | From observed results | None new |
| 2 | **Align surveys** (add) | Align surveys. Exercise the workflow with this concrete starting case: A fixed orientation and offset fixture. | Control points match expected position. | A fixed orientation and offset fixture. | See S2 | None new |
| 3 | **Measure normal movement** (add) | Measure normal movement. Exercise the workflow with this concrete starting case: A parallel offset segment. | Detected displacement matches reference. | A parallel offset segment. | See S3 | None new |
| 4 | **Compute uncertainty bands** (add) | Compute uncertainty bands. Exercise the workflow with this concrete starting case: Two stated measurement tolerances. | Reported bounds equal reference cases. | Two stated measurement tolerances. | See S4 | None new |
| 5 | **Compare shore lengths** (add) | Compare shore lengths. Exercise the workflow with this concrete starting case: Different point samplings of same contour. | Scale choice remains visible. | Different point samplings of same contour. | See S5 | None new |
| 6 | **Flag datum mismatch** (add) | Flag datum mismatch. Exercise the workflow with this concrete starting case: One inconsistent vertical reference. | Affected shoreline stays pending. | One inconsistent vertical reference. | See S6 | None new |
| 7 | **Review a local erosion claim** (add) | Review a local erosion claim. Exercise the workflow with this concrete starting case: Known shifted bay and stable neighbor. | Only the bay qualifies under chosen criteria. | Known shifted bay and stable neighbor. | See S7 | None new |
| 8 | **Handle missing surveys** (support) | Handle missing surveys. Exercise the workflow with this concrete starting case: Gap in time and partial coverage. | No invented shoreline fills the gap. | Gap in time and partial coverage. | See S8 | None new |
| 9 | **Track stable survey segments** (add) | Track stable survey segments. Exercise the workflow with this concrete starting case: Corrected outline version. | Earlier results retain their input revisions. | Corrected outline version. | See S9 | None new |
| 10 | **Export a coastline change record** (add) | Export a coastline change record. Exercise the workflow with this concrete starting case: Selected period and uncertain segments. | Map and report reconcile point measurements. | Selected period and uncertain segments. | See S10 | None new |

## Session plans

### S1 — Import historical outlines (support)

**Turn-1 intent:** Import historical outlines. Exercise the workflow with this concrete starting case: Two synthetic shores with common baseline.

**Fixtures:** Two synthetic shores with common baseline.

**Hidden checks:** Data references and units are explicit.

### S2 — Align surveys (add)

**Turn-1 intent:** Align surveys. Exercise the workflow with this concrete starting case: A fixed orientation and offset fixture.

**Fixtures:** A fixed orientation and offset fixture.

**Hidden checks:** Control points match expected position.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Import historical outlines. | Earlier sample: Two synthetic shores with common baseline. Expected: Data references and units are explicit. |

### S3 — Measure normal movement (add)

**Turn-1 intent:** Measure normal movement. Exercise the workflow with this concrete starting case: A parallel offset segment.

**Fixtures:** A parallel offset segment.

**Hidden checks:** Detected displacement matches reference.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Align surveys. | Earlier sample: A fixed orientation and offset fixture. Expected: Control points match expected position. |

### S4 — Compute uncertainty bands (add)

**Turn-1 intent:** Compute uncertainty bands. Exercise the workflow with this concrete starting case: Two stated measurement tolerances.

**Fixtures:** Two stated measurement tolerances.

**Hidden checks:** Reported bounds equal reference cases.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Measure normal movement. | Earlier sample: A parallel offset segment. Expected: Detected displacement matches reference. |

### S5 — Compare shore lengths (add)

**Turn-1 intent:** Compare shore lengths. Exercise the workflow with this concrete starting case: Different point samplings of same contour.

**Fixtures:** Different point samplings of same contour.

**Hidden checks:** Scale choice remains visible.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Compute uncertainty bands. | Earlier sample: Two stated measurement tolerances. Expected: Reported bounds equal reference cases. |

### S6 — Flag datum mismatch (add)

**Turn-1 intent:** Flag datum mismatch. Exercise the workflow with this concrete starting case: One inconsistent vertical reference.

**Fixtures:** One inconsistent vertical reference.

**Hidden checks:** Affected shoreline stays pending.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Compare shore lengths. | Earlier sample: Different point samplings of same contour. Expected: Scale choice remains visible. |

### S7 — Review a local erosion claim (add)

**Turn-1 intent:** Review a local erosion claim. Exercise the workflow with this concrete starting case: Known shifted bay and stable neighbor.

**Fixtures:** Known shifted bay and stable neighbor.

**Hidden checks:** Only the bay qualifies under chosen criteria.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Flag datum mismatch. | Earlier sample: One inconsistent vertical reference. Expected: Affected shoreline stays pending. |

### S8 — Handle missing surveys (support)

**Turn-1 intent:** Handle missing surveys. Exercise the workflow with this concrete starting case: Gap in time and partial coverage.

**Fixtures:** Gap in time and partial coverage.

**Hidden checks:** No invented shoreline fills the gap.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Review a local erosion claim. | Earlier sample: Known shifted bay and stable neighbor. Expected: Only the bay qualifies under chosen criteria. |

### S9 — Track stable survey segments (add)

**Turn-1 intent:** Track stable survey segments. Exercise the workflow with this concrete starting case: Corrected outline version.

**Fixtures:** Corrected outline version.

**Hidden checks:** Earlier results retain their input revisions.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Handle missing surveys. | Earlier sample: Gap in time and partial coverage. Expected: No invented shoreline fills the gap. |

### S10 — Export a coastline change record (add)

**Turn-1 intent:** Export a coastline change record. Exercise the workflow with this concrete starting case: Selected period and uncertain segments.

**Fixtures:** Selected period and uncertain segments.

**Hidden checks:** Map and report reconcile point measurements.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Track stable survey segments. | Earlier sample: Corrected outline version. Expected: Earlier results retain their input revisions. |

[Source idea](https://product-idea-shortlist.parichaymago.chatgpt.site/)
