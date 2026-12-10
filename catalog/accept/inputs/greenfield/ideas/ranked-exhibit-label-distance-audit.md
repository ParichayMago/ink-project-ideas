# ranked-exhibit-label-distance-audit — Exhibit label distance audit

## Persona

Museum accessibility reviewer who can test new behavior with saved examples and report what actually happened.

## Stack

- Language: TypeScript / Node.js
- Build: node --check src/main.ts
- Test: node --test
- Marker: package.json
- Starter: a Node.js package with a TypeScript entry point and a node:test smoke check. Build the mobile workflow in a local, mobile-sized browser interface. Use scripted viewport and interaction fixtures within the offline harness.

## Product thinking

My role is museum accessibility reviewer. I need to record a theater or exhibition label from measured visitor positions, adjust its layout, and verify legibility during a repeat visit.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Record reference viewing points** (add) | Record reference viewing points. Exercise the workflow with this concrete starting case: Two measured positions before a case. | Coordinates and dimensions match fixture. | Two measured positions before a case. | From observed results | None new |
| 2 | **Capture label at each point** (add) | Capture label at each point. Exercise the workflow with this concrete starting case: Two original synthetic photos. | The right view attaches to each point. | Two original synthetic photos. | See S2 | None new |
| 3 | **Measure letter sizes** (add) | Measure letter sizes. Exercise the workflow with this concrete starting case: Known type and camera calibration. | Estimated size matches reference tolerance. | Known type and camera calibration. | See S3 | None new |
| 4 | **Compare shifted label positions** (add) | Compare shifted label positions. Exercise the workflow with this concrete starting case: One label moved farther away. | Observation records actual new distance. | One label moved farther away. | See S4 | None new |
| 5 | **Note display obstruction** (add) | Note display obstruction. Exercise the workflow with this concrete starting case: A blocked viewing angle. | This point is marked obstructed separately. | A blocked viewing angle. | See S5 | None new |
| 6 | **Repeat an authorized walk** (add) | Repeat an authorized walk. Exercise the workflow with this concrete starting case: Two audits with same reference markers. | Visits remain comparable. | Two audits with same reference markers. | See S6 | None new |
| 7 | **Capture offline observations** (add) | Capture offline observations. Exercise the workflow with this concrete starting case: Simulated queue of three notes. | All restore after app restart. | Simulated queue of three notes. | See S7 | None new |
| 8 | **Compare revised layout** (add) | Compare revised layout. Exercise the workflow with this concrete starting case: One large-print label and relocation. | Improvement is tied to changed condition. | One large-print label and relocation. | See S8 | None new |
| 9 | **Handle uncertain readings** (support) | Handle uncertain readings. Exercise the workflow with this concrete starting case: One poorly aligned capture. | Report limits precision. | One poorly aligned capture. | See S9 | None new |
| 10 | **Export verified label evidence** (add) | Export verified label evidence. Exercise the workflow with this concrete starting case: Measurement and optional image pairs. | Report is usable without location history. | Measurement and optional image pairs. | See S10 | None new |

## Session plans

### S1 — Record reference viewing points (add)

**Turn-1 intent:** Record reference viewing points. Exercise the workflow with this concrete starting case: Two measured positions before a case.

**Fixtures:** Two measured positions before a case.

**Hidden checks:** Coordinates and dimensions match fixture.

### S2 — Capture label at each point (add)

**Turn-1 intent:** Capture label at each point. Exercise the workflow with this concrete starting case: Two original synthetic photos.

**Fixtures:** Two original synthetic photos.

**Hidden checks:** The right view attaches to each point.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Record reference viewing points. | Earlier sample: Two measured positions before a case. Expected: Coordinates and dimensions match fixture. |

### S3 — Measure letter sizes (add)

**Turn-1 intent:** Measure letter sizes. Exercise the workflow with this concrete starting case: Known type and camera calibration.

**Fixtures:** Known type and camera calibration.

**Hidden checks:** Estimated size matches reference tolerance.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Capture label at each point. | Earlier sample: Two original synthetic photos. Expected: The right view attaches to each point. |

### S4 — Compare shifted label positions (add)

**Turn-1 intent:** Compare shifted label positions. Exercise the workflow with this concrete starting case: One label moved farther away.

**Fixtures:** One label moved farther away.

**Hidden checks:** Observation records actual new distance.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Measure letter sizes. | Earlier sample: Known type and camera calibration. Expected: Estimated size matches reference tolerance. |

### S5 — Note display obstruction (add)

**Turn-1 intent:** Note display obstruction. Exercise the workflow with this concrete starting case: A blocked viewing angle.

**Fixtures:** A blocked viewing angle.

**Hidden checks:** This point is marked obstructed separately.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Compare shifted label positions. | Earlier sample: One label moved farther away. Expected: Observation records actual new distance. |

### S6 — Repeat an authorized walk (add)

**Turn-1 intent:** Repeat an authorized walk. Exercise the workflow with this concrete starting case: Two audits with same reference markers.

**Fixtures:** Two audits with same reference markers.

**Hidden checks:** Visits remain comparable.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Note display obstruction. | Earlier sample: A blocked viewing angle. Expected: This point is marked obstructed separately. |

### S7 — Capture offline observations (add)

**Turn-1 intent:** Capture offline observations. Exercise the workflow with this concrete starting case: Simulated queue of three notes.

**Fixtures:** Simulated queue of three notes.

**Hidden checks:** All restore after app restart.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Repeat an authorized walk. | Earlier sample: Two audits with same reference markers. Expected: Visits remain comparable. |

### S8 — Compare revised layout (add)

**Turn-1 intent:** Compare revised layout. Exercise the workflow with this concrete starting case: One large-print label and relocation.

**Fixtures:** One large-print label and relocation.

**Hidden checks:** Improvement is tied to changed condition.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Capture offline observations. | Earlier sample: Simulated queue of three notes. Expected: All restore after app restart. |

### S9 — Handle uncertain readings (support)

**Turn-1 intent:** Handle uncertain readings. Exercise the workflow with this concrete starting case: One poorly aligned capture.

**Fixtures:** One poorly aligned capture.

**Hidden checks:** Report limits precision.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Compare revised layout. | Earlier sample: One large-print label and relocation. Expected: Improvement is tied to changed condition. |

### S10 — Export verified label evidence (add)

**Turn-1 intent:** Export verified label evidence. Exercise the workflow with this concrete starting case: Measurement and optional image pairs.

**Fixtures:** Measurement and optional image pairs.

**Hidden checks:** Report is usable without location history.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Handle uncertain readings. | Earlier sample: One poorly aligned capture. Expected: Report limits precision. |

[Source idea](https://product-idea-shortlist.parichaymago.chatgpt.site/)
