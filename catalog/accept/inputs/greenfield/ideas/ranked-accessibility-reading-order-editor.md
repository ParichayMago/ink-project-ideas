# ranked-accessibility-reading-order-editor — Accessibility reading-order editor

## Persona

Accessible document editor who can test new behavior with saved examples and report what actually happened.

## Stack

- Language: TypeScript / Node.js
- Build: node --check src/main.ts
- Test: node --test
- Marker: package.json
- Starter: a Node.js package with a TypeScript entry point and a node:test smoke check. Run shared logic against recorded and synthetic host events. Stage integration with the real host when it is available.

## Product thinking

My role is accessible document editor. I need to reorder figures and headings in an exported layout, preview assistive reading order, and compare before and after.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Read an authored document tree** (support) | Read an authored document tree. Exercise the workflow with this concrete starting case: Three headings, a callout, and a figure. | All semantic roles are present. | Three headings, a callout, and a figure. | From observed results | None new |
| 2 | **Render reading order** (add) | Render reading order. Exercise the workflow with this concrete starting case: A two-column layout. | Linear reading follows the declared order. | A two-column layout. | See S2 | None new |
| 3 | **Move one block** (add) | Move one block. Exercise the workflow with this concrete starting case: Callout moved below a heading. | Inherited grouping stays valid. | Callout moved below a heading. | See S3 | None new |
| 4 | **Keep caption associations** (add) | Keep caption associations. Exercise the workflow with this concrete starting case: Two figures with similar captions. | Moved figure retains its own caption. | Two figures with similar captions. | See S4 | None new |
| 5 | **Check hidden content** (add) | Check hidden content. Exercise the workflow with this concrete starting case: One explicitly hidden annotation. | Hidden node does not appear in navigation. | One explicitly hidden annotation. | See S5 | None new |
| 6 | **Compare keyboard order** (add) | Compare keyboard order. Exercise the workflow with this concrete starting case: Focused links and headings. | Tab and reading order differences are explicit. | Focused links and headings. | See S6 | None new |
| 7 | **Review a document revision** (add) | Review a document revision. Exercise the workflow with this concrete starting case: Section split and note moved. | Stable block anchors retain their mapping. | Section split and note moved. | See S7 | None new |
| 8 | **Support fixture-based host events** (support) | Support fixture-based host events. Exercise the workflow with this concrete starting case: Mock editor callbacks and document snapshot. | Adapter changes match the host transcript. | Mock editor callbacks and document snapshot. | See S8 | None new |
| 9 | **Reject broken reference moves** (reliability) | Reject broken reference moves. Exercise the workflow with this concrete starting case: An orphaned caption after deletion. | Validation catches the orphan. | An orphaned caption after deletion. | See S9 | None new |
| 10 | **Export an audit snapshot** (add) | Export an audit snapshot. Exercise the workflow with this concrete starting case: Before and after reading sequences. | Independent renderer obtains the intended order. | Before and after reading sequences. | See S10 | None new |

## Session plans

### S1 — Read an authored document tree (support)

**Turn-1 intent:** Read an authored document tree. Exercise the workflow with this concrete starting case: Three headings, a callout, and a figure.

**Fixtures:** Three headings, a callout, and a figure.

**Hidden checks:** All semantic roles are present.

### S2 — Render reading order (add)

**Turn-1 intent:** Render reading order. Exercise the workflow with this concrete starting case: A two-column layout.

**Fixtures:** A two-column layout.

**Hidden checks:** Linear reading follows the declared order.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Read an authored document tree. | Earlier sample: Three headings, a callout, and a figure. Expected: All semantic roles are present. |

### S3 — Move one block (add)

**Turn-1 intent:** Move one block. Exercise the workflow with this concrete starting case: Callout moved below a heading.

**Fixtures:** Callout moved below a heading.

**Hidden checks:** Inherited grouping stays valid.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Render reading order. | Earlier sample: A two-column layout. Expected: Linear reading follows the declared order. |

### S4 — Keep caption associations (add)

**Turn-1 intent:** Keep caption associations. Exercise the workflow with this concrete starting case: Two figures with similar captions.

**Fixtures:** Two figures with similar captions.

**Hidden checks:** Moved figure retains its own caption.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Move one block. | Earlier sample: Callout moved below a heading. Expected: Inherited grouping stays valid. |

### S5 — Check hidden content (add)

**Turn-1 intent:** Check hidden content. Exercise the workflow with this concrete starting case: One explicitly hidden annotation.

**Fixtures:** One explicitly hidden annotation.

**Hidden checks:** Hidden node does not appear in navigation.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Keep caption associations. | Earlier sample: Two figures with similar captions. Expected: Moved figure retains its own caption. |

### S6 — Compare keyboard order (add)

**Turn-1 intent:** Compare keyboard order. Exercise the workflow with this concrete starting case: Focused links and headings.

**Fixtures:** Focused links and headings.

**Hidden checks:** Tab and reading order differences are explicit.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Check hidden content. | Earlier sample: One explicitly hidden annotation. Expected: Hidden node does not appear in navigation. |

### S7 — Review a document revision (add)

**Turn-1 intent:** Review a document revision. Exercise the workflow with this concrete starting case: Section split and note moved.

**Fixtures:** Section split and note moved.

**Hidden checks:** Stable block anchors retain their mapping.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Compare keyboard order. | Earlier sample: Focused links and headings. Expected: Tab and reading order differences are explicit. |

### S8 — Support fixture-based host events (support)

**Turn-1 intent:** Support fixture-based host events. Exercise the workflow with this concrete starting case: Mock editor callbacks and document snapshot.

**Fixtures:** Mock editor callbacks and document snapshot.

**Hidden checks:** Adapter changes match the host transcript.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Review a document revision. | Earlier sample: Section split and note moved. Expected: Stable block anchors retain their mapping. |

### S9 — Reject broken reference moves (reliability)

**Turn-1 intent:** Reject broken reference moves. Exercise the workflow with this concrete starting case: An orphaned caption after deletion.

**Fixtures:** An orphaned caption after deletion.

**Hidden checks:** Validation catches the orphan.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Support fixture-based host events. | Earlier sample: Mock editor callbacks and document snapshot. Expected: Adapter changes match the host transcript. |

### S10 — Export an audit snapshot (add)

**Turn-1 intent:** Export an audit snapshot. Exercise the workflow with this concrete starting case: Before and after reading sequences.

**Fixtures:** Before and after reading sequences.

**Hidden checks:** Independent renderer obtains the intended order.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Reject broken reference moves. | Earlier sample: An orphaned caption after deletion. Expected: Validation catches the orphan. |

[Source idea](https://product-idea-shortlist.parichaymago.chatgpt.site/)
