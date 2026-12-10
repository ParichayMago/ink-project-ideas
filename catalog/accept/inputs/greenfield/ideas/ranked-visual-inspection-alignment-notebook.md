# ranked-visual-inspection-alignment-notebook — Visual inspection alignment notebook

## Persona

Field condition inspector who can test new behavior with saved examples and report what actually happened.

## Stack

- Language: TypeScript / Node.js
- Build: node --check src/main.ts
- Test: node --test
- Marker: package.json
- Starter: a Node.js package with a TypeScript entry point and a node:test smoke check. Build the mobile workflow in a local, mobile-sized browser interface. Use scripted viewport and interaction fixtures within the offline harness.

## Product thinking

My role is field condition inspector. I need to review differences between two inspections, reframe photos against reference markers, and save what visibly changed.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Register a mock inspection site** (add) | Register a mock inspection site. Exercise the workflow with this concrete starting case: Two photos with known reference landmarks. | Objects link to original image ids. | Two photos with known reference landmarks. | From observed results | None new |
| 2 | **Capture a comparable viewpoint** (add) | Capture a comparable viewpoint. Exercise the workflow with this concrete starting case: Synthetic image shifted by fixed translation. | Aligned landmarks match reference. | Synthetic image shifted by fixed translation. | See S2 | None new |
| 3 | **Handle perspective change** (support) | Handle perspective change. Exercise the workflow with this concrete starting case: A known rotated test target. | Target alignment stays within tolerance. | A known rotated test target. | See S3 | None new |
| 4 | **Flag unreliable observations** (add) | Flag unreliable observations. Exercise the workflow with this concrete starting case: An obscured reference marker. | Unreliable alignment is visibly marked. | An obscured reference marker. | See S4 | None new |
| 5 | **Compare condition differences** (add) | Compare condition differences. Exercise the workflow with this concrete starting case: Two visits with one altered region. | Reported change localizes its boundary. | Two visits with one altered region. | See S5 | None new |
| 6 | **Capture inspection notes offline** (add) | Capture inspection notes offline. Exercise the workflow with this concrete starting case: Notes recorded before connection returns. | Both reopen with correct times. | Notes recorded before connection returns. | See S6 | None new |
| 7 | **Merge repeat observations** (add) | Merge repeat observations. Exercise the workflow with this concrete starting case: Two reviewers edit different observations. | Independent notes retain authorship labels. | Two reviewers edit different observations. | See S7 | None new |
| 8 | **Review a disputed change** (add) | Review a disputed change. Exercise the workflow with this concrete starting case: One plausible lighting shift. | Candidate remains uncertain until checked. | One plausible lighting shift. | See S8 | None new |
| 9 | **Save observation revisions** (add) | Save observation revisions. Exercise the workflow with this concrete starting case: New field image added after approval. | Earlier evidence remains reproducible. | New field image added after approval. | See S9 | None new |
| 10 | **Export a condition comparison** (add) | Export a condition comparison. Exercise the workflow with this concrete starting case: Approved pictures, masks, and notes. | Independent reader recreates intended alignment. | Approved pictures, masks, and notes. | See S10 | None new |

## Session plans

### S1 — Register a mock inspection site (add)

**Turn-1 intent:** Register a mock inspection site. Exercise the workflow with this concrete starting case: Two photos with known reference landmarks.

**Fixtures:** Two photos with known reference landmarks.

**Hidden checks:** Objects link to original image ids.

### S2 — Capture a comparable viewpoint (add)

**Turn-1 intent:** Capture a comparable viewpoint. Exercise the workflow with this concrete starting case: Synthetic image shifted by fixed translation.

**Fixtures:** Synthetic image shifted by fixed translation.

**Hidden checks:** Aligned landmarks match reference.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Register a mock inspection site. | Earlier sample: Two photos with known reference landmarks. Expected: Objects link to original image ids. |

### S3 — Handle perspective change (support)

**Turn-1 intent:** Handle perspective change. Exercise the workflow with this concrete starting case: A known rotated test target.

**Fixtures:** A known rotated test target.

**Hidden checks:** Target alignment stays within tolerance.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Capture a comparable viewpoint. | Earlier sample: Synthetic image shifted by fixed translation. Expected: Aligned landmarks match reference. |

### S4 — Flag unreliable observations (add)

**Turn-1 intent:** Flag unreliable observations. Exercise the workflow with this concrete starting case: An obscured reference marker.

**Fixtures:** An obscured reference marker.

**Hidden checks:** Unreliable alignment is visibly marked.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Handle perspective change. | Earlier sample: A known rotated test target. Expected: Target alignment stays within tolerance. |

### S5 — Compare condition differences (add)

**Turn-1 intent:** Compare condition differences. Exercise the workflow with this concrete starting case: Two visits with one altered region.

**Fixtures:** Two visits with one altered region.

**Hidden checks:** Reported change localizes its boundary.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Flag unreliable observations. | Earlier sample: An obscured reference marker. Expected: Unreliable alignment is visibly marked. |

### S6 — Capture inspection notes offline (add)

**Turn-1 intent:** Capture inspection notes offline. Exercise the workflow with this concrete starting case: Notes recorded before connection returns.

**Fixtures:** Notes recorded before connection returns.

**Hidden checks:** Both reopen with correct times.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Compare condition differences. | Earlier sample: Two visits with one altered region. Expected: Reported change localizes its boundary. |

### S7 — Merge repeat observations (add)

**Turn-1 intent:** Merge repeat observations. Exercise the workflow with this concrete starting case: Two reviewers edit different observations.

**Fixtures:** Two reviewers edit different observations.

**Hidden checks:** Independent notes retain authorship labels.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Capture inspection notes offline. | Earlier sample: Notes recorded before connection returns. Expected: Both reopen with correct times. |

### S8 — Review a disputed change (add)

**Turn-1 intent:** Review a disputed change. Exercise the workflow with this concrete starting case: One plausible lighting shift.

**Fixtures:** One plausible lighting shift.

**Hidden checks:** Candidate remains uncertain until checked.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Merge repeat observations. | Earlier sample: Two reviewers edit different observations. Expected: Independent notes retain authorship labels. |

### S9 — Save observation revisions (add)

**Turn-1 intent:** Save observation revisions. Exercise the workflow with this concrete starting case: New field image added after approval.

**Fixtures:** New field image added after approval.

**Hidden checks:** Earlier evidence remains reproducible.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Review a disputed change. | Earlier sample: One plausible lighting shift. Expected: Candidate remains uncertain until checked. |

### S10 — Export a condition comparison (add)

**Turn-1 intent:** Export a condition comparison. Exercise the workflow with this concrete starting case: Approved pictures, masks, and notes.

**Fixtures:** Approved pictures, masks, and notes.

**Hidden checks:** Independent reader recreates intended alignment.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Save observation revisions. | Earlier sample: New field image added after approval. Expected: Earlier evidence remains reproducible. |

[Source idea](https://product-idea-shortlist.parichaymago.chatgpt.site/)
