# ranked-code-review-experiment-attachment — Code-review experiment attachment

## Persona

Code reviewer who can test new behavior with saved examples and report what actually happened.

## Stack

- Language: TypeScript / Node.js
- Build: node --check src/main.ts
- Test: node --test
- Marker: package.json
- Starter: a Node.js package with a TypeScript entry point and a node:test smoke check. Run shared logic against recorded and synthetic host events. Stage integration with the real host when it is available.

## Product thinking

My role is code reviewer. I need to attach a reproducible check to a code-review line, amend the patch, and reattach it only when the target still matches.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Pin a check to a line** (add) | Pin a check to a line. Exercise the workflow with this concrete starting case: One patch and a named fixture. | Attachment links to the original hunk. | One patch and a named fixture. | From observed results | None new |
| 2 | **Save an offline replay** (add) | Save an offline replay. Exercise the workflow with this concrete starting case: A small expected-output case. | Replay manifest resolves the fixture. | A small expected-output case. | See S2 | None new |
| 3 | **Reanchor after insertion** (add) | Reanchor after insertion. Exercise the workflow with this concrete starting case: Three lines inserted before target. | Check follows the same source text. | Three lines inserted before target. | See S3 | None new |
| 4 | **Handle duplicate matches** (support) | Handle duplicate matches. Exercise the workflow with this concrete starting case: Identical snippets in two functions. | Attachment is flagged ambiguous. | Identical snippets in two functions. | See S4 | None new |
| 5 | **Compare amended patches** (add) | Compare amended patches. Exercise the workflow with this concrete starting case: One changed assertion and one move. | Only the altered check becomes stale. | One changed assertion and one move. | See S5 | None new |
| 6 | **Keep a check history** (add) | Keep a check history. Exercise the workflow with this concrete starting case: Two outcomes on different commits. | Each references its tested revision. | Two outcomes on different commits. | See S6 | None new |
| 7 | **Redact a share package** (add) | Redact a share package. Exercise the workflow with this concrete starting case: Fixture with one private placeholder. | Redacted export preserves reproducibility. | Fixture with one private placeholder. | See S7 | None new |
| 8 | **Detect missing assets** (reliability) | Detect missing assets. Exercise the workflow with this concrete starting case: Archived patch with unavailable sample. | The check reports missing prerequisites. | Archived patch with unavailable sample. | See S8 | None new |
| 9 | **Batch review stale attachments** (add) | Batch review stale attachments. Exercise the workflow with this concrete starting case: Thirty fixtures across several revisions. | Only changed anchors are queued. | Thirty fixtures across several revisions. | See S9 | None new |
| 10 | **Export review evidence** (add) | Export review evidence. Exercise the workflow with this concrete starting case: One valid and one unverified check. | Both export with clear statuses. | One valid and one unverified check. | See S10 | None new |

## Session plans

### S1 — Pin a check to a line (add)

**Turn-1 intent:** Pin a check to a line. Exercise the workflow with this concrete starting case: One patch and a named fixture.

**Fixtures:** One patch and a named fixture.

**Hidden checks:** Attachment links to the original hunk.

### S2 — Save an offline replay (add)

**Turn-1 intent:** Save an offline replay. Exercise the workflow with this concrete starting case: A small expected-output case.

**Fixtures:** A small expected-output case.

**Hidden checks:** Replay manifest resolves the fixture.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Pin a check to a line. | Earlier sample: One patch and a named fixture. Expected: Attachment links to the original hunk. |

### S3 — Reanchor after insertion (add)

**Turn-1 intent:** Reanchor after insertion. Exercise the workflow with this concrete starting case: Three lines inserted before target.

**Fixtures:** Three lines inserted before target.

**Hidden checks:** Check follows the same source text.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Save an offline replay. | Earlier sample: A small expected-output case. Expected: Replay manifest resolves the fixture. |

### S4 — Handle duplicate matches (support)

**Turn-1 intent:** Handle duplicate matches. Exercise the workflow with this concrete starting case: Identical snippets in two functions.

**Fixtures:** Identical snippets in two functions.

**Hidden checks:** Attachment is flagged ambiguous.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Reanchor after insertion. | Earlier sample: Three lines inserted before target. Expected: Check follows the same source text. |

### S5 — Compare amended patches (add)

**Turn-1 intent:** Compare amended patches. Exercise the workflow with this concrete starting case: One changed assertion and one move.

**Fixtures:** One changed assertion and one move.

**Hidden checks:** Only the altered check becomes stale.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Handle duplicate matches. | Earlier sample: Identical snippets in two functions. Expected: Attachment is flagged ambiguous. |

### S6 — Keep a check history (add)

**Turn-1 intent:** Keep a check history. Exercise the workflow with this concrete starting case: Two outcomes on different commits.

**Fixtures:** Two outcomes on different commits.

**Hidden checks:** Each references its tested revision.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Compare amended patches. | Earlier sample: One changed assertion and one move. Expected: Only the altered check becomes stale. |

### S7 — Redact a share package (add)

**Turn-1 intent:** Redact a share package. Exercise the workflow with this concrete starting case: Fixture with one private placeholder.

**Fixtures:** Fixture with one private placeholder.

**Hidden checks:** Redacted export preserves reproducibility.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Keep a check history. | Earlier sample: Two outcomes on different commits. Expected: Each references its tested revision. |

### S8 — Detect missing assets (reliability)

**Turn-1 intent:** Detect missing assets. Exercise the workflow with this concrete starting case: Archived patch with unavailable sample.

**Fixtures:** Archived patch with unavailable sample.

**Hidden checks:** The check reports missing prerequisites.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Redact a share package. | Earlier sample: Fixture with one private placeholder. Expected: Redacted export preserves reproducibility. |

### S9 — Batch review stale attachments (add)

**Turn-1 intent:** Batch review stale attachments. Exercise the workflow with this concrete starting case: Thirty fixtures across several revisions.

**Fixtures:** Thirty fixtures across several revisions.

**Hidden checks:** Only changed anchors are queued.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Detect missing assets. | Earlier sample: Archived patch with unavailable sample. Expected: The check reports missing prerequisites. |

### S10 — Export review evidence (add)

**Turn-1 intent:** Export review evidence. Exercise the workflow with this concrete starting case: One valid and one unverified check.

**Fixtures:** One valid and one unverified check.

**Hidden checks:** Both export with clear statuses.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Batch review stale attachments. | Earlier sample: Thirty fixtures across several revisions. Expected: Only changed anchors are queued. |

[Source idea](https://product-idea-shortlist.parichaymago.chatgpt.site/)
