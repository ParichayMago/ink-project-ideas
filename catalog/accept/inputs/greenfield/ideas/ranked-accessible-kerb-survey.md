# ranked-accessible-kerb-survey — Accessible kerb survey

## Persona

Street accessibility surveyor who can test new behavior with saved examples and report what actually happened.

## Stack

- Language: TypeScript / Node.js
- Build: node --check src/main.ts
- Test: node --test
- Marker: package.json
- Starter: a Node.js package with a TypeScript entry point and a node:test smoke check. Build the mobile workflow in a local, mobile-sized browser interface. Use scripted viewport and interaction fixtures within the offline harness.

## Product thinking

My role is street accessibility surveyor. I need to walk an accessible crossing, record curb height and confidence, then reconcile the observation with a previous visit.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Record a crossing location** (add) | Record a crossing location. Exercise the workflow with this concrete starting case: One original block map and two corners. | Address and recorded points agree. | One original block map and two corners. | From observed results | None new |
| 2 | **Capture step measurement** (add) | Capture step measurement. Exercise the workflow with this concrete starting case: Three samples in centimeters. | Displayed height and source units match. | Three samples in centimeters. | See S2 | None new |
| 3 | **Mark missing confidence** (add) | Mark missing confidence. Exercise the workflow with this concrete starting case: A curb photographed at an angle. | Approximate value is labeled uncertain. | A curb photographed at an angle. | See S3 | None new |
| 4 | **Compare opposite approaches** (add) | Compare opposite approaches. Exercise the workflow with this concrete starting case: Two corners with different surface conditions. | Each approach retains separate attributes. | Two corners with different surface conditions. | See S4 | None new |
| 5 | **Collect observations offline** (add) | Collect observations offline. Exercise the workflow with this concrete starting case: Two entries before reconnect. | All observed timestamps persist. | Two entries before reconnect. | See S5 | None new |
| 6 | **Match a repeat visit** (add) | Match a repeat visit. Exercise the workflow with this concrete starting case: One point near two previous corners. | Ambiguous association needs review. | One point near two previous corners. | See S6 | None new |
| 7 | **Reconcile contradictory heights** (add) | Reconcile contradictory heights. Exercise the workflow with this concrete starting case: Two approved measurements differ beyond tolerance. | Both remain in the record. | Two approved measurements differ beyond tolerance. | See S7 | None new |
| 8 | **Attach approved photo proof** (add) | Attach approved photo proof. Exercise the workflow with this concrete starting case: Synthetic photo with user-selected redaction. | Only approved feature is carried forward. | Synthetic photo with user-selected redaction. | See S8 | None new |
| 9 | **Create a priority map** (add) | Create a priority map. Exercise the workflow with this concrete starting case: Known and unknown crossing barriers. | Map distinguishes both and lists reasons. | Known and unknown crossing barriers. | See S9 | None new |
| 10 | **Export an accessibility survey** (add) | Export an accessibility survey. Exercise the workflow with this concrete starting case: Two reviewed streets and unresolved corners. | A second import reconstructs observations. | Two reviewed streets and unresolved corners. | See S10 | None new |

## Session plans

### S1 — Record a crossing location (add)

**Turn-1 intent:** Record a crossing location. Exercise the workflow with this concrete starting case: One original block map and two corners.

**Fixtures:** One original block map and two corners.

**Hidden checks:** Address and recorded points agree.

### S2 — Capture step measurement (add)

**Turn-1 intent:** Capture step measurement. Exercise the workflow with this concrete starting case: Three samples in centimeters.

**Fixtures:** Three samples in centimeters.

**Hidden checks:** Displayed height and source units match.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Record a crossing location. | Earlier sample: One original block map and two corners. Expected: Address and recorded points agree. |

### S3 — Mark missing confidence (add)

**Turn-1 intent:** Mark missing confidence. Exercise the workflow with this concrete starting case: A curb photographed at an angle.

**Fixtures:** A curb photographed at an angle.

**Hidden checks:** Approximate value is labeled uncertain.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Capture step measurement. | Earlier sample: Three samples in centimeters. Expected: Displayed height and source units match. |

### S4 — Compare opposite approaches (add)

**Turn-1 intent:** Compare opposite approaches. Exercise the workflow with this concrete starting case: Two corners with different surface conditions.

**Fixtures:** Two corners with different surface conditions.

**Hidden checks:** Each approach retains separate attributes.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Mark missing confidence. | Earlier sample: A curb photographed at an angle. Expected: Approximate value is labeled uncertain. |

### S5 — Collect observations offline (add)

**Turn-1 intent:** Collect observations offline. Exercise the workflow with this concrete starting case: Two entries before reconnect.

**Fixtures:** Two entries before reconnect.

**Hidden checks:** All observed timestamps persist.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Compare opposite approaches. | Earlier sample: Two corners with different surface conditions. Expected: Each approach retains separate attributes. |

### S6 — Match a repeat visit (add)

**Turn-1 intent:** Match a repeat visit. Exercise the workflow with this concrete starting case: One point near two previous corners.

**Fixtures:** One point near two previous corners.

**Hidden checks:** Ambiguous association needs review.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Collect observations offline. | Earlier sample: Two entries before reconnect. Expected: All observed timestamps persist. |

### S7 — Reconcile contradictory heights (add)

**Turn-1 intent:** Reconcile contradictory heights. Exercise the workflow with this concrete starting case: Two approved measurements differ beyond tolerance.

**Fixtures:** Two approved measurements differ beyond tolerance.

**Hidden checks:** Both remain in the record.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Match a repeat visit. | Earlier sample: One point near two previous corners. Expected: Ambiguous association needs review. |

### S8 — Attach approved photo proof (add)

**Turn-1 intent:** Attach approved photo proof. Exercise the workflow with this concrete starting case: Synthetic photo with user-selected redaction.

**Fixtures:** Synthetic photo with user-selected redaction.

**Hidden checks:** Only approved feature is carried forward.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Reconcile contradictory heights. | Earlier sample: Two approved measurements differ beyond tolerance. Expected: Both remain in the record. |

### S9 — Create a priority map (add)

**Turn-1 intent:** Create a priority map. Exercise the workflow with this concrete starting case: Known and unknown crossing barriers.

**Fixtures:** Known and unknown crossing barriers.

**Hidden checks:** Map distinguishes both and lists reasons.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Attach approved photo proof. | Earlier sample: Synthetic photo with user-selected redaction. Expected: Only approved feature is carried forward. |

### S10 — Export an accessibility survey (add)

**Turn-1 intent:** Export an accessibility survey. Exercise the workflow with this concrete starting case: Two reviewed streets and unresolved corners.

**Fixtures:** Two reviewed streets and unresolved corners.

**Hidden checks:** A second import reconstructs observations.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Create a priority map. | Earlier sample: Known and unknown crossing barriers. Expected: Map distinguishes both and lists reasons. |

[Source idea](https://product-idea-shortlist.parichaymago.chatgpt.site/)
