# ranked-record-correction-arbitration-board — Record correction arbitration board

## Persona

Records reviewer who can test new behavior with saved examples and report what actually happened.

## Stack

- Language: Python
- Build: python3 -m compileall -q src
- Test: python3 -m unittest discover -s tests
- Marker: pyproject.toml
- Starter: a Python entry point and unittest smoke check. Serve only on loopback when needed. Test with local HTTP fixtures and deterministic document snapshots.

## Product thinking

My role is records reviewer. I need to compare parallel record fixes, show conflicting evidence, then accept one revision and retain a record of what was rejected.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Open a versioned record** (add) | Open a versioned record. Exercise the workflow with this concrete starting case: Old and current versions with provenance. | Both values and source history are visible. | Old and current versions with provenance. | From observed results | None new |
| 2 | **Submit a single correction** (add) | Submit a single correction. Exercise the workflow with this concrete starting case: One changed date with backing document. | Proposal stores its evidence. | One changed date with backing document. | See S2 | None new |
| 3 | **Compare parallel edits** (add) | Compare parallel edits. Exercise the workflow with this concrete starting case: Two corrections to one field. | Both are presented separately. | Two corrections to one field. | See S3 | None new |
| 4 | **Merge independent edits** (add) | Merge independent edits. Exercise the workflow with this concrete starting case: Name fix and address update. | Nonoverlapping changes can combine. | Name fix and address update. | See S4 | None new |
| 5 | **Accept a reviewed correction** (add) | Accept a reviewed correction. Exercise the workflow with this concrete starting case: One selected and one competing value. | Only chosen value becomes current. | One selected and one competing value. | See S5 | None new |
| 6 | **Keep a conflict trail** (add) | Keep a conflict trail. Exercise the workflow with this concrete starting case: Rejected correction with reviewer rationale. | History retains reason and source. | Rejected correction with reviewer rationale. | See S6 | None new |
| 7 | **Reopen a stale review** (reliability) | Reopen a stale review. Exercise the workflow with this concrete starting case: Base record changes during arbitration. | Stale proposal is flagged for recheck. | Base record changes during arbitration. | See S7 | None new |
| 8 | **Revoke a bad approval** (add) | Revoke a bad approval. Exercise the workflow with this concrete starting case: Prior accepted edit and later independent update. | Scoped reversal keeps unrelated change. | Prior accepted edit and later independent update. | See S8 | None new |
| 9 | **Resolve missing referenced evidence** (add) | Resolve missing referenced evidence. Exercise the workflow with this concrete starting case: Earlier attachment unavailable. | Review cannot mark absent evidence verified. | Earlier attachment unavailable. | See S9 | None new |
| 10 | **Export an audit record** (add) | Export an audit record. Exercise the workflow with this concrete starting case: Multiple amendments to the same field. | Approval and value history reconstruct. | Multiple amendments to the same field. | See S10 | None new |

## Session plans

### S1 — Open a versioned record (add)

**Turn-1 intent:** Open a versioned record. Exercise the workflow with this concrete starting case: Old and current versions with provenance.

**Fixtures:** Old and current versions with provenance.

**Hidden checks:** Both values and source history are visible.

### S2 — Submit a single correction (add)

**Turn-1 intent:** Submit a single correction. Exercise the workflow with this concrete starting case: One changed date with backing document.

**Fixtures:** One changed date with backing document.

**Hidden checks:** Proposal stores its evidence.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Open a versioned record. | Earlier sample: Old and current versions with provenance. Expected: Both values and source history are visible. |

### S3 — Compare parallel edits (add)

**Turn-1 intent:** Compare parallel edits. Exercise the workflow with this concrete starting case: Two corrections to one field.

**Fixtures:** Two corrections to one field.

**Hidden checks:** Both are presented separately.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Submit a single correction. | Earlier sample: One changed date with backing document. Expected: Proposal stores its evidence. |

### S4 — Merge independent edits (add)

**Turn-1 intent:** Merge independent edits. Exercise the workflow with this concrete starting case: Name fix and address update.

**Fixtures:** Name fix and address update.

**Hidden checks:** Nonoverlapping changes can combine.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Compare parallel edits. | Earlier sample: Two corrections to one field. Expected: Both are presented separately. |

### S5 — Accept a reviewed correction (add)

**Turn-1 intent:** Accept a reviewed correction. Exercise the workflow with this concrete starting case: One selected and one competing value.

**Fixtures:** One selected and one competing value.

**Hidden checks:** Only chosen value becomes current.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Merge independent edits. | Earlier sample: Name fix and address update. Expected: Nonoverlapping changes can combine. |

### S6 — Keep a conflict trail (add)

**Turn-1 intent:** Keep a conflict trail. Exercise the workflow with this concrete starting case: Rejected correction with reviewer rationale.

**Fixtures:** Rejected correction with reviewer rationale.

**Hidden checks:** History retains reason and source.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Accept a reviewed correction. | Earlier sample: One selected and one competing value. Expected: Only chosen value becomes current. |

### S7 — Reopen a stale review (reliability)

**Turn-1 intent:** Reopen a stale review. Exercise the workflow with this concrete starting case: Base record changes during arbitration.

**Fixtures:** Base record changes during arbitration.

**Hidden checks:** Stale proposal is flagged for recheck.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Keep a conflict trail. | Earlier sample: Rejected correction with reviewer rationale. Expected: History retains reason and source. |

### S8 — Revoke a bad approval (add)

**Turn-1 intent:** Revoke a bad approval. Exercise the workflow with this concrete starting case: Prior accepted edit and later independent update.

**Fixtures:** Prior accepted edit and later independent update.

**Hidden checks:** Scoped reversal keeps unrelated change.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Reopen a stale review. | Earlier sample: Base record changes during arbitration. Expected: Stale proposal is flagged for recheck. |

### S9 — Resolve missing referenced evidence (add)

**Turn-1 intent:** Resolve missing referenced evidence. Exercise the workflow with this concrete starting case: Earlier attachment unavailable.

**Fixtures:** Earlier attachment unavailable.

**Hidden checks:** Review cannot mark absent evidence verified.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Revoke a bad approval. | Earlier sample: Prior accepted edit and later independent update. Expected: Scoped reversal keeps unrelated change. |

### S10 — Export an audit record (add)

**Turn-1 intent:** Export an audit record. Exercise the workflow with this concrete starting case: Multiple amendments to the same field.

**Fixtures:** Multiple amendments to the same field.

**Hidden checks:** Approval and value history reconstruct.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Resolve missing referenced evidence. | Earlier sample: Earlier attachment unavailable. Expected: Review cannot mark absent evidence verified. |

[Source idea](https://product-idea-shortlist.parichaymago.chatgpt.site/)
