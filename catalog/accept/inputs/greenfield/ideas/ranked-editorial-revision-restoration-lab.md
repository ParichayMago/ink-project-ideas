# ranked-editorial-revision-restoration-lab — Editorial revision restoration lab

## Persona

Copy editor who can test new behavior with saved examples and report what actually happened.

## Stack

- Language: Python
- Build: python3 -m compileall -q src
- Test: python3 -m unittest discover -s tests
- Marker: pyproject.toml
- Starter: a Python entry point and unittest smoke check. Use seeded input files and deterministic view snapshots in headless sessions. Stage a locally available desktop toolkit before GUI work.

## Product thinking

My role is copy editor. I need to approve selected line-level editorial changes, restore another change later, and explain which earlier edits are required.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Read successive draft states** (support) | Read successive draft states. Exercise the workflow with this concrete starting case: Three short original drafts. | Revision identity and ordering match source. | Three short original drafts. | From observed results | None new |
| 2 | **List changed spans** (add) | List changed spans. Exercise the workflow with this concrete starting case: One insertion, deletion, and replacement. | All are classified separately. | One insertion, deletion, and replacement. | See S2 | None new |
| 3 | **Accept selected edits** (add) | Accept selected edits. Exercise the workflow with this concrete starting case: Two independent paragraph changes. | Only selected change takes effect. | Two independent paragraph changes. | See S3 | None new |
| 4 | **Track change dependencies** (add) | Track change dependencies. Exercise the workflow with this concrete starting case: One edit relies on earlier moved text. | Restoration names the prerequisite. | One edit relies on earlier moved text. | See S4 | None new |
| 5 | **Recover an earlier passage** (reliability) | Recover an earlier passage. Exercise the workflow with this concrete starting case: One removed paragraph and later typographic fix. | Chosen restoration preserves unrelated fix. | One removed paragraph and later typographic fix. | See S5 | None new |
| 6 | **Compare conflicting edits** (add) | Compare conflicting edits. Exercise the workflow with this concrete starting case: Two alternates change the same span. | Both remain reviewable. | Two alternates change the same span. | See S6 | None new |
| 7 | **Handle duplicate paragraphs** (support) | Handle duplicate paragraphs. Exercise the workflow with this concrete starting case: Repeated wording in different sections. | Stable loci remain distinct. | Repeated wording in different sections. | See S7 | None new |
| 8 | **Restore after interruption** (reliability) | Restore after interruption. Exercise the workflow with this concrete starting case: A partially written review state. | Saved choices remain internally consistent. | A partially written review state. | See S8 | None new |
| 9 | **Process a longer document** (add) | Process a longer document. Exercise the workflow with this concrete starting case: Seeded ten-section original draft. | Change list preserves scope and order. | Seeded ten-section original draft. | See S9 | None new |
| 10 | **Export edited and evidence copies** (add) | Export edited and evidence copies. Exercise the workflow with this concrete starting case: Approved patch subset and rejected diff. | Both reconstruct their defined revisions. | Approved patch subset and rejected diff. | See S10 | None new |

## Session plans

### S1 — Read successive draft states (support)

**Turn-1 intent:** Read successive draft states. Exercise the workflow with this concrete starting case: Three short original drafts.

**Fixtures:** Three short original drafts.

**Hidden checks:** Revision identity and ordering match source.

### S2 — List changed spans (add)

**Turn-1 intent:** List changed spans. Exercise the workflow with this concrete starting case: One insertion, deletion, and replacement.

**Fixtures:** One insertion, deletion, and replacement.

**Hidden checks:** All are classified separately.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Read successive draft states. | Earlier sample: Three short original drafts. Expected: Revision identity and ordering match source. |

### S3 — Accept selected edits (add)

**Turn-1 intent:** Accept selected edits. Exercise the workflow with this concrete starting case: Two independent paragraph changes.

**Fixtures:** Two independent paragraph changes.

**Hidden checks:** Only selected change takes effect.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: List changed spans. | Earlier sample: One insertion, deletion, and replacement. Expected: All are classified separately. |

### S4 — Track change dependencies (add)

**Turn-1 intent:** Track change dependencies. Exercise the workflow with this concrete starting case: One edit relies on earlier moved text.

**Fixtures:** One edit relies on earlier moved text.

**Hidden checks:** Restoration names the prerequisite.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Accept selected edits. | Earlier sample: Two independent paragraph changes. Expected: Only selected change takes effect. |

### S5 — Recover an earlier passage (reliability)

**Turn-1 intent:** Recover an earlier passage. Exercise the workflow with this concrete starting case: One removed paragraph and later typographic fix.

**Fixtures:** One removed paragraph and later typographic fix.

**Hidden checks:** Chosen restoration preserves unrelated fix.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Track change dependencies. | Earlier sample: One edit relies on earlier moved text. Expected: Restoration names the prerequisite. |

### S6 — Compare conflicting edits (add)

**Turn-1 intent:** Compare conflicting edits. Exercise the workflow with this concrete starting case: Two alternates change the same span.

**Fixtures:** Two alternates change the same span.

**Hidden checks:** Both remain reviewable.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Recover an earlier passage. | Earlier sample: One removed paragraph and later typographic fix. Expected: Chosen restoration preserves unrelated fix. |

### S7 — Handle duplicate paragraphs (support)

**Turn-1 intent:** Handle duplicate paragraphs. Exercise the workflow with this concrete starting case: Repeated wording in different sections.

**Fixtures:** Repeated wording in different sections.

**Hidden checks:** Stable loci remain distinct.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Compare conflicting edits. | Earlier sample: Two alternates change the same span. Expected: Both remain reviewable. |

### S8 — Restore after interruption (reliability)

**Turn-1 intent:** Restore after interruption. Exercise the workflow with this concrete starting case: A partially written review state.

**Fixtures:** A partially written review state.

**Hidden checks:** Saved choices remain internally consistent.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Handle duplicate paragraphs. | Earlier sample: Repeated wording in different sections. Expected: Stable loci remain distinct. |

### S9 — Process a longer document (add)

**Turn-1 intent:** Process a longer document. Exercise the workflow with this concrete starting case: Seeded ten-section original draft.

**Fixtures:** Seeded ten-section original draft.

**Hidden checks:** Change list preserves scope and order.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Restore after interruption. | Earlier sample: A partially written review state. Expected: Saved choices remain internally consistent. |

### S10 — Export edited and evidence copies (add)

**Turn-1 intent:** Export edited and evidence copies. Exercise the workflow with this concrete starting case: Approved patch subset and rejected diff.

**Fixtures:** Approved patch subset and rejected diff.

**Hidden checks:** Both reconstruct their defined revisions.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Process a longer document. | Earlier sample: Seeded ten-section original draft. Expected: Change list preserves scope and order. |

[Source idea](https://product-idea-shortlist.parichaymago.chatgpt.site/)
