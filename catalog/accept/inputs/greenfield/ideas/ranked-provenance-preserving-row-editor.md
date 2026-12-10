# ranked-provenance-preserving-row-editor — Provenance-preserving row editor

## Persona

Data operations analyst who can test new behavior with saved examples and report what actually happened.

## Stack

- Language: Python
- Build: python3 -m compileall -q src
- Test: python3 -m unittest discover -s tests
- Marker: pyproject.toml
- Starter: a Python entry point and unittest smoke check. Use seeded input files and deterministic view snapshots in headless sessions. Stage a locally available desktop toolkit before GUI work.

## Product thinking

My role is data operations analyst. I need to import a messy table, correct selected records, and reopen the result with each value linked back to its source.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Import a messy table** (support) | Import a messy table. Exercise the workflow with this concrete starting case: Four rows including a quoted comma. | Raw spans and typed values remain accessible. | Four rows including a quoted comma. | From observed results | None new |
| 2 | **Assign stable row ids** (add) | Assign stable row ids. Exercise the workflow with this concrete starting case: Two equal labels plus one line move. | Duplicate rows keep separate ids. | Two equal labels plus one line move. | See S2 | None new |
| 3 | **Edit a single field** (add) | Edit a single field. Exercise the workflow with this concrete starting case: A corrected date in one row. | Only one field changes with original retained. | A corrected date in one row. | See S3 | None new |
| 4 | **Review an ambiguous cell** (add) | Review an ambiguous cell. Exercise the workflow with this concrete starting case: A date compatible with two formats. | Resolution stores the chosen interpretation. | A date compatible with two formats. | See S4 | None new |
| 5 | **Undo a batch correction** (add) | Undo a batch correction. Exercise the workflow with this concrete starting case: Two edit groups with shared rows. | Undo restores only the selected group. | Two edit groups with shared rows. | See S5 | None new |
| 6 | **Compare source revisions** (add) | Compare source revisions. Exercise the workflow with this concrete starting case: Rows moved and one amount changed. | Move and changed value are distinguished. | Rows moved and one amount changed. | See S6 | None new |
| 7 | **Handle malformed records** (support) | Handle malformed records. Exercise the workflow with this concrete starting case: Broken quote with later valid rows. | Valid later rows remain accessible. | Broken quote with later valid rows. | See S7 | None new |
| 8 | **Export a filtered view** (add) | Export a filtered view. Exercise the workflow with this concrete starting case: Rows excluded under two conditions. | Export carries ids and filter metadata. | Rows excluded under two conditions. | See S8 | None new |
| 9 | **Reopen after interruption** (reliability) | Reopen after interruption. Exercise the workflow with this concrete starting case: Saved midpoint during a batch edit. | Changes are complete or safely unapplied. | Saved midpoint during a batch edit. | See S9 | None new |
| 10 | **Share a reconstruction bundle** (add) | Share a reconstruction bundle. Exercise the workflow with this concrete starting case: Reviewed edits across two imports. | A second checkout rebuilds identical values. | Reviewed edits across two imports. | See S10 | None new |

## Session plans

### S1 — Import a messy table (support)

**Turn-1 intent:** Import a messy table. Exercise the workflow with this concrete starting case: Four rows including a quoted comma.

**Fixtures:** Four rows including a quoted comma.

**Hidden checks:** Raw spans and typed values remain accessible.

### S2 — Assign stable row ids (add)

**Turn-1 intent:** Assign stable row ids. Exercise the workflow with this concrete starting case: Two equal labels plus one line move.

**Fixtures:** Two equal labels plus one line move.

**Hidden checks:** Duplicate rows keep separate ids.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Import a messy table. | Earlier sample: Four rows including a quoted comma. Expected: Raw spans and typed values remain accessible. |

### S3 — Edit a single field (add)

**Turn-1 intent:** Edit a single field. Exercise the workflow with this concrete starting case: A corrected date in one row.

**Fixtures:** A corrected date in one row.

**Hidden checks:** Only one field changes with original retained.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Assign stable row ids. | Earlier sample: Two equal labels plus one line move. Expected: Duplicate rows keep separate ids. |

### S4 — Review an ambiguous cell (add)

**Turn-1 intent:** Review an ambiguous cell. Exercise the workflow with this concrete starting case: A date compatible with two formats.

**Fixtures:** A date compatible with two formats.

**Hidden checks:** Resolution stores the chosen interpretation.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Edit a single field. | Earlier sample: A corrected date in one row. Expected: Only one field changes with original retained. |

### S5 — Undo a batch correction (add)

**Turn-1 intent:** Undo a batch correction. Exercise the workflow with this concrete starting case: Two edit groups with shared rows.

**Fixtures:** Two edit groups with shared rows.

**Hidden checks:** Undo restores only the selected group.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Review an ambiguous cell. | Earlier sample: A date compatible with two formats. Expected: Resolution stores the chosen interpretation. |

### S6 — Compare source revisions (add)

**Turn-1 intent:** Compare source revisions. Exercise the workflow with this concrete starting case: Rows moved and one amount changed.

**Fixtures:** Rows moved and one amount changed.

**Hidden checks:** Move and changed value are distinguished.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Undo a batch correction. | Earlier sample: Two edit groups with shared rows. Expected: Undo restores only the selected group. |

### S7 — Handle malformed records (support)

**Turn-1 intent:** Handle malformed records. Exercise the workflow with this concrete starting case: Broken quote with later valid rows.

**Fixtures:** Broken quote with later valid rows.

**Hidden checks:** Valid later rows remain accessible.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Compare source revisions. | Earlier sample: Rows moved and one amount changed. Expected: Move and changed value are distinguished. |

### S8 — Export a filtered view (add)

**Turn-1 intent:** Export a filtered view. Exercise the workflow with this concrete starting case: Rows excluded under two conditions.

**Fixtures:** Rows excluded under two conditions.

**Hidden checks:** Export carries ids and filter metadata.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Handle malformed records. | Earlier sample: Broken quote with later valid rows. Expected: Valid later rows remain accessible. |

### S9 — Reopen after interruption (reliability)

**Turn-1 intent:** Reopen after interruption. Exercise the workflow with this concrete starting case: Saved midpoint during a batch edit.

**Fixtures:** Saved midpoint during a batch edit.

**Hidden checks:** Changes are complete or safely unapplied.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Export a filtered view. | Earlier sample: Rows excluded under two conditions. Expected: Export carries ids and filter metadata. |

### S10 — Share a reconstruction bundle (add)

**Turn-1 intent:** Share a reconstruction bundle. Exercise the workflow with this concrete starting case: Reviewed edits across two imports.

**Fixtures:** Reviewed edits across two imports.

**Hidden checks:** A second checkout rebuilds identical values.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Reopen after interruption. | Earlier sample: Saved midpoint during a batch edit. Expected: Changes are complete or safely unapplied. |

[Source idea](https://product-idea-shortlist.parichaymago.chatgpt.site/)
