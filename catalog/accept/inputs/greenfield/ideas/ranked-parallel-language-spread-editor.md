# ranked-parallel-language-spread-editor — Parallel-language spread editor

## Persona

Bilingual publishing editor who can test new behavior with saved examples and report what actually happened.

## Stack

- Language: Python
- Build: python3 -m compileall -q src
- Test: python3 -m unittest discover -s tests
- Marker: pyproject.toml
- Starter: a Python entry point and unittest smoke check. Use seeded input files and deterministic view snapshots in headless sessions. Stage a locally available desktop toolkit before GUI work.

## Product thinking

My role is bilingual publishing editor. I need to lay out two translated documents in parallel, edit a long passage, and retain the correspondence when page breaks change.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Import paired original passages** (support) | Import paired original passages. Exercise the workflow with this concrete starting case: Four translated segments with ids. | Both languages share matching anchors. | Four translated segments with ids. | From observed results | None new |
| 2 | **Render a parallel spread** (add) | Render a parallel spread. Exercise the workflow with this concrete starting case: Unequal line lengths. | Related paragraphs align at marked points. | Unequal line lengths. | See S2 | None new |
| 3 | **Adjust a long translation** (add) | Adjust a long translation. Exercise the workflow with this concrete starting case: One paragraph wraps onto next page. | Correspondence survives the break. | One paragraph wraps onto next page. | See S3 | None new |
| 4 | **Handle locale typography** (support) | Handle locale typography. Exercise the workflow with this concrete starting case: Mixed text directions and explicit quote styles. | Declared ordering is retained. | Mixed text directions and explicit quote styles. | See S4 | None new |
| 5 | **Edit an unpaired passage** (add) | Edit an unpaired passage. Exercise the workflow with this concrete starting case: One section lacks its counterpart. | Missing translation has a marker. | One section lacks its counterpart. | See S5 | None new |
| 6 | **Link references across pages** (add) | Link references across pages. Exercise the workflow with this concrete starting case: Footnotes and figure captions. | Anchors point to the intended segment. | Footnotes and figure captions. | See S6 | None new |
| 7 | **Revise paragraph grouping** (add) | Revise paragraph grouping. Exercise the workflow with this concrete starting case: Two translated segments merge. | Both relationships remain traceable. | Two translated segments merge. | See S7 | None new |
| 8 | **Compare page variants** (add) | Compare page variants. Exercise the workflow with this concrete starting case: Two paper sizes and fixed margins. | Printed dimensions and alignment match layout. | Two paper sizes and fixed margins. | See S8 | None new |
| 9 | **Review inaccessible ordering** (add) | Review inaccessible ordering. Exercise the workflow with this concrete starting case: Logical sequence differs from visual placements. | Export preserves accessible order. | Logical sequence differs from visual placements. | See S9 | None new |
| 10 | **Generate a bilingual proof** (add) | Generate a bilingual proof. Exercise the workflow with this concrete starting case: Approved spread with break notes. | Second export retains pagination and links. | Approved spread with break notes. | See S10 | None new |

## Session plans

### S1 — Import paired original passages (support)

**Turn-1 intent:** Import paired original passages. Exercise the workflow with this concrete starting case: Four translated segments with ids.

**Fixtures:** Four translated segments with ids.

**Hidden checks:** Both languages share matching anchors.

### S2 — Render a parallel spread (add)

**Turn-1 intent:** Render a parallel spread. Exercise the workflow with this concrete starting case: Unequal line lengths.

**Fixtures:** Unequal line lengths.

**Hidden checks:** Related paragraphs align at marked points.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Import paired original passages. | Earlier sample: Four translated segments with ids. Expected: Both languages share matching anchors. |

### S3 — Adjust a long translation (add)

**Turn-1 intent:** Adjust a long translation. Exercise the workflow with this concrete starting case: One paragraph wraps onto next page.

**Fixtures:** One paragraph wraps onto next page.

**Hidden checks:** Correspondence survives the break.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Render a parallel spread. | Earlier sample: Unequal line lengths. Expected: Related paragraphs align at marked points. |

### S4 — Handle locale typography (support)

**Turn-1 intent:** Handle locale typography. Exercise the workflow with this concrete starting case: Mixed text directions and explicit quote styles.

**Fixtures:** Mixed text directions and explicit quote styles.

**Hidden checks:** Declared ordering is retained.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Adjust a long translation. | Earlier sample: One paragraph wraps onto next page. Expected: Correspondence survives the break. |

### S5 — Edit an unpaired passage (add)

**Turn-1 intent:** Edit an unpaired passage. Exercise the workflow with this concrete starting case: One section lacks its counterpart.

**Fixtures:** One section lacks its counterpart.

**Hidden checks:** Missing translation has a marker.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Handle locale typography. | Earlier sample: Mixed text directions and explicit quote styles. Expected: Declared ordering is retained. |

### S6 — Link references across pages (add)

**Turn-1 intent:** Link references across pages. Exercise the workflow with this concrete starting case: Footnotes and figure captions.

**Fixtures:** Footnotes and figure captions.

**Hidden checks:** Anchors point to the intended segment.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Edit an unpaired passage. | Earlier sample: One section lacks its counterpart. Expected: Missing translation has a marker. |

### S7 — Revise paragraph grouping (add)

**Turn-1 intent:** Revise paragraph grouping. Exercise the workflow with this concrete starting case: Two translated segments merge.

**Fixtures:** Two translated segments merge.

**Hidden checks:** Both relationships remain traceable.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Link references across pages. | Earlier sample: Footnotes and figure captions. Expected: Anchors point to the intended segment. |

### S8 — Compare page variants (add)

**Turn-1 intent:** Compare page variants. Exercise the workflow with this concrete starting case: Two paper sizes and fixed margins.

**Fixtures:** Two paper sizes and fixed margins.

**Hidden checks:** Printed dimensions and alignment match layout.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Revise paragraph grouping. | Earlier sample: Two translated segments merge. Expected: Both relationships remain traceable. |

### S9 — Review inaccessible ordering (add)

**Turn-1 intent:** Review inaccessible ordering. Exercise the workflow with this concrete starting case: Logical sequence differs from visual placements.

**Fixtures:** Logical sequence differs from visual placements.

**Hidden checks:** Export preserves accessible order.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Compare page variants. | Earlier sample: Two paper sizes and fixed margins. Expected: Printed dimensions and alignment match layout. |

### S10 — Generate a bilingual proof (add)

**Turn-1 intent:** Generate a bilingual proof. Exercise the workflow with this concrete starting case: Approved spread with break notes.

**Fixtures:** Approved spread with break notes.

**Hidden checks:** Second export retains pagination and links.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Review inaccessible ordering. | Earlier sample: Logical sequence differs from visual placements. Expected: Export preserves accessible order. |

[Source idea](https://product-idea-shortlist.parichaymago.chatgpt.site/)
