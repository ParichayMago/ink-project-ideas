# ranked-public-consultation-claim-tracker — Public consultation claim tracker

## Persona

Civic evidence reviewer who can test new behavior with saved examples and report what actually happened.

## Stack

- Language: Python
- Build: python3 -m compileall -q src
- Test: python3 -m unittest discover -s tests
- Marker: pyproject.toml
- Starter: a Python entry point and unittest smoke check. Serve only on loopback when needed. Test with local HTTP fixtures and deterministic document snapshots.

## Product thinking

My role is civic evidence reviewer. I need to review consultation submissions, group claims around evidence, and trace which responses still lack support.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Import synthetic submissions** (support) | Import synthetic submissions. Exercise the workflow with this concrete starting case: Four statements from fictitious participants. | Sources remain independently located. | Four statements from fictitious participants. | From observed results | None new |
| 2 | **Attach topics to claims** (add) | Attach topics to claims. Exercise the workflow with this concrete starting case: One statement crosses two themes. | Both topic links are visible. | One statement crosses two themes. | See S2 | None new |
| 3 | **Group repeated evidence** (add) | Group repeated evidence. Exercise the workflow with this concrete starting case: Two quotations reference same document. | Evidence counts are deduplicated. | Two quotations reference same document. | See S3 | None new |
| 4 | **Track uncertain assertions** (add) | Track uncertain assertions. Exercise the workflow with this concrete starting case: One claim lacking cited source. | It remains unresolved. | One claim lacking cited source. | See S4 | None new |
| 5 | **Link written responses** (add) | Link written responses. Exercise the workflow with this concrete starting case: Two response drafts and one missing case. | Coverage links to original claim. | Two response drafts and one missing case. | See S5 | None new |
| 6 | **Compare revised public wording** (add) | Compare revised public wording. Exercise the workflow with this concrete starting case: A change in scope after response. | Reader sees latest and prior formulation. | A change in scope after response. | See S6 | None new |
| 7 | **Handle disproven claims** (support) | Handle disproven claims. Exercise the workflow with this concrete starting case: One correction plus rejected rationale. | Status shows supporting explanation. | One correction plus rejected rationale. | See S7 | None new |
| 8 | **Preserve reviewed redactions** (add) | Preserve reviewed redactions. Exercise the workflow with this concrete starting case: Fixture with permitted publication subset. | Only approved text is exported. | Fixture with permitted publication subset. | See S8 | None new |
| 9 | **Summarize by theme** (add) | Summarize by theme. Exercise the workflow with this concrete starting case: Synthetic claims with overlapping labels. | Distinct totals avoid double counting. | Synthetic claims with overlapping labels. | See S9 | None new |
| 10 | **Export a consultation ledger** (add) | Export a consultation ledger. Exercise the workflow with this concrete starting case: Responses, unresolved claims, and citations. | References reconstruct without personal data. | Responses, unresolved claims, and citations. | See S10 | None new |

## Session plans

### S1 — Import synthetic submissions (support)

**Turn-1 intent:** Import synthetic submissions. Exercise the workflow with this concrete starting case: Four statements from fictitious participants.

**Fixtures:** Four statements from fictitious participants.

**Hidden checks:** Sources remain independently located.

### S2 — Attach topics to claims (add)

**Turn-1 intent:** Attach topics to claims. Exercise the workflow with this concrete starting case: One statement crosses two themes.

**Fixtures:** One statement crosses two themes.

**Hidden checks:** Both topic links are visible.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Import synthetic submissions. | Earlier sample: Four statements from fictitious participants. Expected: Sources remain independently located. |

### S3 — Group repeated evidence (add)

**Turn-1 intent:** Group repeated evidence. Exercise the workflow with this concrete starting case: Two quotations reference same document.

**Fixtures:** Two quotations reference same document.

**Hidden checks:** Evidence counts are deduplicated.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Attach topics to claims. | Earlier sample: One statement crosses two themes. Expected: Both topic links are visible. |

### S4 — Track uncertain assertions (add)

**Turn-1 intent:** Track uncertain assertions. Exercise the workflow with this concrete starting case: One claim lacking cited source.

**Fixtures:** One claim lacking cited source.

**Hidden checks:** It remains unresolved.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Group repeated evidence. | Earlier sample: Two quotations reference same document. Expected: Evidence counts are deduplicated. |

### S5 — Link written responses (add)

**Turn-1 intent:** Link written responses. Exercise the workflow with this concrete starting case: Two response drafts and one missing case.

**Fixtures:** Two response drafts and one missing case.

**Hidden checks:** Coverage links to original claim.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Track uncertain assertions. | Earlier sample: One claim lacking cited source. Expected: It remains unresolved. |

### S6 — Compare revised public wording (add)

**Turn-1 intent:** Compare revised public wording. Exercise the workflow with this concrete starting case: A change in scope after response.

**Fixtures:** A change in scope after response.

**Hidden checks:** Reader sees latest and prior formulation.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Link written responses. | Earlier sample: Two response drafts and one missing case. Expected: Coverage links to original claim. |

### S7 — Handle disproven claims (support)

**Turn-1 intent:** Handle disproven claims. Exercise the workflow with this concrete starting case: One correction plus rejected rationale.

**Fixtures:** One correction plus rejected rationale.

**Hidden checks:** Status shows supporting explanation.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Compare revised public wording. | Earlier sample: A change in scope after response. Expected: Reader sees latest and prior formulation. |

### S8 — Preserve reviewed redactions (add)

**Turn-1 intent:** Preserve reviewed redactions. Exercise the workflow with this concrete starting case: Fixture with permitted publication subset.

**Fixtures:** Fixture with permitted publication subset.

**Hidden checks:** Only approved text is exported.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Handle disproven claims. | Earlier sample: One correction plus rejected rationale. Expected: Status shows supporting explanation. |

### S9 — Summarize by theme (add)

**Turn-1 intent:** Summarize by theme. Exercise the workflow with this concrete starting case: Synthetic claims with overlapping labels.

**Fixtures:** Synthetic claims with overlapping labels.

**Hidden checks:** Distinct totals avoid double counting.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Preserve reviewed redactions. | Earlier sample: Fixture with permitted publication subset. Expected: Only approved text is exported. |

### S10 — Export a consultation ledger (add)

**Turn-1 intent:** Export a consultation ledger. Exercise the workflow with this concrete starting case: Responses, unresolved claims, and citations.

**Fixtures:** Responses, unresolved claims, and citations.

**Hidden checks:** References reconstruct without personal data.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Summarize by theme. | Earlier sample: Synthetic claims with overlapping labels. Expected: Distinct totals avoid double counting. |

[Source idea](https://product-idea-shortlist.parichaymago.chatgpt.site/)
