# ranked-evidence-first-outline-editor — Evidence-first outline editor

## Persona

Research writer who can test new behavior with saved examples and report what actually happened.

## Stack

- Language: Python
- Build: python3 -m compileall -q src
- Test: python3 -m unittest discover -s tests
- Marker: pyproject.toml
- Starter: a Python entry point and unittest smoke check. Serve only on loopback when needed. Test with local HTTP fixtures and deterministic document snapshots.

## Product thinking

My role is research writer. I need to check where every important claim in a developing outline gets its support, review conflicts, and export the annotated draft.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Create a structured outline** (add) | Create a structured outline. Exercise the workflow with this concrete starting case: Three claims and two sections. | Claim ids persist while editing. | Three claims and two sections. | From observed results | None new |
| 2 | **Attach cited source passages** (add) | Attach cited source passages. Exercise the workflow with this concrete starting case: A supplied original text and page refs. | Each claim links to intended passage. | A supplied original text and page refs. | See S2 | None new |
| 3 | **Flag unsupported claims** (add) | Flag unsupported claims. Exercise the workflow with this concrete starting case: A paragraph without evidence. | It remains distinguishable from supported claims. | A paragraph without evidence. | See S3 | None new |
| 4 | **Review contradictory sources** (add) | Review contradictory sources. Exercise the workflow with this concrete starting case: Two plausible values with dated references. | Both conflicts stay visible. | Two plausible values with dated references. | See S4 | None new |
| 5 | **Move outline sections** (add) | Move outline sections. Exercise the workflow with this concrete starting case: One chapter restructured. | Claim links follow their blocks. | One chapter restructured. | See S5 | None new |
| 6 | **Compare citations after source revision** (add) | Compare citations after source revision. Exercise the workflow with this concrete starting case: One changed source passage. | Affected claims are marked for review. | One changed source passage. | See S6 | None new |
| 7 | **Add evidence annotations** (add) | Add evidence annotations. Exercise the workflow with this concrete starting case: One quote and one paraphrase. | Each retains its type and exact source locator. | One quote and one paraphrase. | See S7 | None new |
| 8 | **Review proposed wording** (add) | Review proposed wording. Exercise the workflow with this concrete starting case: Qualifier removed from a claim. | Evidence-dependent change is highlighted. | Qualifier removed from a claim. | See S8 | None new |
| 9 | **Generate a draft export** (add) | Generate a draft export. Exercise the workflow with this concrete starting case: Approved outline with unresolved question. | Output labels unresolved item. | Approved outline with unresolved question. | See S9 | None new |
| 10 | **Rebuild a review snapshot** (add) | Rebuild a review snapshot. Exercise the workflow with this concrete starting case: Versioned outline and sources. | Independent reopening restores every link. | Versioned outline and sources. | See S10 | None new |

## Session plans

### S1 — Create a structured outline (add)

**Turn-1 intent:** Create a structured outline. Exercise the workflow with this concrete starting case: Three claims and two sections.

**Fixtures:** Three claims and two sections.

**Hidden checks:** Claim ids persist while editing.

### S2 — Attach cited source passages (add)

**Turn-1 intent:** Attach cited source passages. Exercise the workflow with this concrete starting case: A supplied original text and page refs.

**Fixtures:** A supplied original text and page refs.

**Hidden checks:** Each claim links to intended passage.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Create a structured outline. | Earlier sample: Three claims and two sections. Expected: Claim ids persist while editing. |

### S3 — Flag unsupported claims (add)

**Turn-1 intent:** Flag unsupported claims. Exercise the workflow with this concrete starting case: A paragraph without evidence.

**Fixtures:** A paragraph without evidence.

**Hidden checks:** It remains distinguishable from supported claims.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Attach cited source passages. | Earlier sample: A supplied original text and page refs. Expected: Each claim links to intended passage. |

### S4 — Review contradictory sources (add)

**Turn-1 intent:** Review contradictory sources. Exercise the workflow with this concrete starting case: Two plausible values with dated references.

**Fixtures:** Two plausible values with dated references.

**Hidden checks:** Both conflicts stay visible.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Flag unsupported claims. | Earlier sample: A paragraph without evidence. Expected: It remains distinguishable from supported claims. |

### S5 — Move outline sections (add)

**Turn-1 intent:** Move outline sections. Exercise the workflow with this concrete starting case: One chapter restructured.

**Fixtures:** One chapter restructured.

**Hidden checks:** Claim links follow their blocks.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Review contradictory sources. | Earlier sample: Two plausible values with dated references. Expected: Both conflicts stay visible. |

### S6 — Compare citations after source revision (add)

**Turn-1 intent:** Compare citations after source revision. Exercise the workflow with this concrete starting case: One changed source passage.

**Fixtures:** One changed source passage.

**Hidden checks:** Affected claims are marked for review.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Move outline sections. | Earlier sample: One chapter restructured. Expected: Claim links follow their blocks. |

### S7 — Add evidence annotations (add)

**Turn-1 intent:** Add evidence annotations. Exercise the workflow with this concrete starting case: One quote and one paraphrase.

**Fixtures:** One quote and one paraphrase.

**Hidden checks:** Each retains its type and exact source locator.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Compare citations after source revision. | Earlier sample: One changed source passage. Expected: Affected claims are marked for review. |

### S8 — Review proposed wording (add)

**Turn-1 intent:** Review proposed wording. Exercise the workflow with this concrete starting case: Qualifier removed from a claim.

**Fixtures:** Qualifier removed from a claim.

**Hidden checks:** Evidence-dependent change is highlighted.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Add evidence annotations. | Earlier sample: One quote and one paraphrase. Expected: Each retains its type and exact source locator. |

### S9 — Generate a draft export (add)

**Turn-1 intent:** Generate a draft export. Exercise the workflow with this concrete starting case: Approved outline with unresolved question.

**Fixtures:** Approved outline with unresolved question.

**Hidden checks:** Output labels unresolved item.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Review proposed wording. | Earlier sample: Qualifier removed from a claim. Expected: Evidence-dependent change is highlighted. |

### S10 — Rebuild a review snapshot (add)

**Turn-1 intent:** Rebuild a review snapshot. Exercise the workflow with this concrete starting case: Versioned outline and sources.

**Fixtures:** Versioned outline and sources.

**Hidden checks:** Independent reopening restores every link.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Generate a draft export. | Earlier sample: Approved outline with unresolved question. Expected: Output labels unresolved item. |

[Source idea](https://product-idea-shortlist.parichaymago.chatgpt.site/)
