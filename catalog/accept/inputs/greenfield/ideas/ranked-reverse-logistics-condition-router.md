# ranked-reverse-logistics-condition-router — Reverse logistics condition router

## Persona

Returns lead who can test new behavior with saved examples and report what actually happened.

## Stack

- Language: Python
- Build: python3 -m compileall -q src
- Test: python3 -m unittest discover -s tests
- Marker: pyproject.toml
- Starter: a Python entry point and unittest smoke check. Serve only on loopback when needed. Test with local HTTP fixtures and deterministic document snapshots.

## Product thinking

My role is returns lead. I need to review returned goods, apply condition rules, reserve repair slots, and audit why each item was resold or recycled.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Record a returned item** (add) | Record a returned item. Exercise the workflow with this concrete starting case: Three returns with unique barcodes. | Locations and intake status are visible. | Three returns with unique barcodes. | From observed results | None new |
| 2 | **Assess an item condition** (add) | Assess an item condition. Exercise the workflow with this concrete starting case: A missing part and cosmetic scratch. | Condition fields preserve both observations. | A missing part and cosmetic scratch. | See S2 | None new |
| 3 | **Apply disposition rules** (add) | Apply disposition rules. Exercise the workflow with this concrete starting case: Working, repairable, and unusable samples. | Each lands in its expected queue. | Working, repairable, and unusable samples. | See S3 | None new |
| 4 | **Reserve repair capacity** (add) | Reserve repair capacity. Exercise the workflow with this concrete starting case: Two repairs need one station. | Only one takes the time slot. | Two repairs need one station. | See S4 | None new |
| 5 | **Track condition reassessment** (add) | Track condition reassessment. Exercise the workflow with this concrete starting case: A repaired item passes later inspection. | Earlier routing evidence remains visible. | A repaired item passes later inspection. | See S5 | None new |
| 6 | **Reconcile disposal and resale** (add) | Reconcile disposal and resale. Exercise the workflow with this concrete starting case: One recycled and one resold unit. | Item counts close across both paths. | One recycled and one resold unit. | See S6 | None new |
| 7 | **Handle inconsistent observations** (support) | Handle inconsistent observations. Exercise the workflow with this concrete starting case: Two reviewers disagree on safety condition. | Auto disposition pauses for review. | Two reviewers disagree on safety condition. | See S7 | None new |
| 8 | **Recover interrupted routing** (reliability) | Recover interrupted routing. Exercise the workflow with this concrete starting case: Failure after provisional reservation. | Partial state leaves no duplicate assignment. | Failure after provisional reservation. | See S8 | None new |
| 9 | **Compare rule revisions** (add) | Compare rule revisions. Exercise the workflow with this concrete starting case: Operating policy changes package damage threshold. | Affected outcomes are listed. | Operating policy changes package damage threshold. | See S9 | None new |
| 10 | **Export disposition evidence** (add) | Export disposition evidence. Exercise the workflow with this concrete starting case: Approved and unresolved returns. | Report totals and decision trail reconcile. | Approved and unresolved returns. | See S10 | None new |

## Session plans

### S1 — Record a returned item (add)

**Turn-1 intent:** Record a returned item. Exercise the workflow with this concrete starting case: Three returns with unique barcodes.

**Fixtures:** Three returns with unique barcodes.

**Hidden checks:** Locations and intake status are visible.

### S2 — Assess an item condition (add)

**Turn-1 intent:** Assess an item condition. Exercise the workflow with this concrete starting case: A missing part and cosmetic scratch.

**Fixtures:** A missing part and cosmetic scratch.

**Hidden checks:** Condition fields preserve both observations.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Record a returned item. | Earlier sample: Three returns with unique barcodes. Expected: Locations and intake status are visible. |

### S3 — Apply disposition rules (add)

**Turn-1 intent:** Apply disposition rules. Exercise the workflow with this concrete starting case: Working, repairable, and unusable samples.

**Fixtures:** Working, repairable, and unusable samples.

**Hidden checks:** Each lands in its expected queue.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Assess an item condition. | Earlier sample: A missing part and cosmetic scratch. Expected: Condition fields preserve both observations. |

### S4 — Reserve repair capacity (add)

**Turn-1 intent:** Reserve repair capacity. Exercise the workflow with this concrete starting case: Two repairs need one station.

**Fixtures:** Two repairs need one station.

**Hidden checks:** Only one takes the time slot.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Apply disposition rules. | Earlier sample: Working, repairable, and unusable samples. Expected: Each lands in its expected queue. |

### S5 — Track condition reassessment (add)

**Turn-1 intent:** Track condition reassessment. Exercise the workflow with this concrete starting case: A repaired item passes later inspection.

**Fixtures:** A repaired item passes later inspection.

**Hidden checks:** Earlier routing evidence remains visible.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Reserve repair capacity. | Earlier sample: Two repairs need one station. Expected: Only one takes the time slot. |

### S6 — Reconcile disposal and resale (add)

**Turn-1 intent:** Reconcile disposal and resale. Exercise the workflow with this concrete starting case: One recycled and one resold unit.

**Fixtures:** One recycled and one resold unit.

**Hidden checks:** Item counts close across both paths.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Track condition reassessment. | Earlier sample: A repaired item passes later inspection. Expected: Earlier routing evidence remains visible. |

### S7 — Handle inconsistent observations (support)

**Turn-1 intent:** Handle inconsistent observations. Exercise the workflow with this concrete starting case: Two reviewers disagree on safety condition.

**Fixtures:** Two reviewers disagree on safety condition.

**Hidden checks:** Auto disposition pauses for review.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Reconcile disposal and resale. | Earlier sample: One recycled and one resold unit. Expected: Item counts close across both paths. |

### S8 — Recover interrupted routing (reliability)

**Turn-1 intent:** Recover interrupted routing. Exercise the workflow with this concrete starting case: Failure after provisional reservation.

**Fixtures:** Failure after provisional reservation.

**Hidden checks:** Partial state leaves no duplicate assignment.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Handle inconsistent observations. | Earlier sample: Two reviewers disagree on safety condition. Expected: Auto disposition pauses for review. |

### S9 — Compare rule revisions (add)

**Turn-1 intent:** Compare rule revisions. Exercise the workflow with this concrete starting case: Operating policy changes package damage threshold.

**Fixtures:** Operating policy changes package damage threshold.

**Hidden checks:** Affected outcomes are listed.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Recover interrupted routing. | Earlier sample: Failure after provisional reservation. Expected: Partial state leaves no duplicate assignment. |

### S10 — Export disposition evidence (add)

**Turn-1 intent:** Export disposition evidence. Exercise the workflow with this concrete starting case: Approved and unresolved returns.

**Fixtures:** Approved and unresolved returns.

**Hidden checks:** Report totals and decision trail reconcile.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Compare rule revisions. | Earlier sample: Operating policy changes package damage threshold. Expected: Affected outcomes are listed. |

[Source idea](https://product-idea-shortlist.parichaymago.chatgpt.site/)
