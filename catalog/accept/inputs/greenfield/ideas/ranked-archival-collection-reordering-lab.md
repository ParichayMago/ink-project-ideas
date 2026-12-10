# ranked-archival-collection-reordering-lab — Archival collection reordering lab

## Persona

Collections manager who can test new behavior with saved examples and report what actually happened.

## Stack

- Language: Python
- Build: python3 -m compileall -q src
- Test: python3 -m unittest discover -s tests
- Marker: pyproject.toml
- Starter: a Python entry point and unittest smoke check. Use seeded input files and deterministic view snapshots in headless sessions. Stage a locally available desktop toolkit before GUI work.

## Product thinking

My role is collections manager. I need to reorder an archive's catalog, test whether objects still map to their physical boxes, and export a verified move plan.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Import object and box records** (support) | Import object and box records. Exercise the workflow with this concrete starting case: Eight objects in four boxes. | Every item resolves to one known container. | Eight objects in four boxes. | From observed results | None new |
| 2 | **Preview a catalog reorder** (add) | Preview a catalog reorder. Exercise the workflow with this concrete starting case: Title order versus accession order. | Only logical order changes. | Title order versus accession order. | See S2 | None new |
| 3 | **Map proposed physical moves** (add) | Map proposed physical moves. Exercise the workflow with this concrete starting case: Three items sharing a shelf slot. | Each move keeps a stable object id. | Three items sharing a shelf slot. | See S3 | None new |
| 4 | **Check access restrictions** (add) | Check access restrictions. Exercise the workflow with this concrete starting case: Two oversized boxes and one closed shelf. | Unreachable moves are explained. | Two oversized boxes and one closed shelf. | See S4 | None new |
| 5 | **Split a container group** (add) | Split a container group. Exercise the workflow with this concrete starting case: One box partitioned into two. | Original accession lineage remains. | One box partitioned into two. | See S5 | None new |
| 6 | **Compare competing layouts** (add) | Compare competing layouts. Exercise the workflow with this concrete starting case: Two valid reorganizations. | Travel distances and moved objects are listed. | Two valid reorganizations. | See S6 | None new |
| 7 | **Review conflicting plate labels** (add) | Review conflicting plate labels. Exercise the workflow with this concrete starting case: Two printed labels with one id. | Ambiguity blocks approval. | Two printed labels with one id. | See S7 | None new |
| 8 | **Undo a reviewed move** (add) | Undo a reviewed move. Exercise the workflow with this concrete starting case: One move after independent catalog notes. | Only the location change is reversed. | One move after independent catalog notes. | See S8 | None new |
| 9 | **Rerun against revised inventory** (add) | Rerun against revised inventory. Exercise the workflow with this concrete starting case: New object before move day. | Saved plan flags stale capacity. | New object before move day. | See S9 | None new |
| 10 | **Export a relocation worksheet** (add) | Export a relocation worksheet. Exercise the workflow with this concrete starting case: Three approved moves and one deferred. | Object and destination counts reconcile. | Three approved moves and one deferred. | See S10 | None new |

## Session plans

### S1 — Import object and box records (support)

**Turn-1 intent:** Import object and box records. Exercise the workflow with this concrete starting case: Eight objects in four boxes.

**Fixtures:** Eight objects in four boxes.

**Hidden checks:** Every item resolves to one known container.

### S2 — Preview a catalog reorder (add)

**Turn-1 intent:** Preview a catalog reorder. Exercise the workflow with this concrete starting case: Title order versus accession order.

**Fixtures:** Title order versus accession order.

**Hidden checks:** Only logical order changes.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Import object and box records. | Earlier sample: Eight objects in four boxes. Expected: Every item resolves to one known container. |

### S3 — Map proposed physical moves (add)

**Turn-1 intent:** Map proposed physical moves. Exercise the workflow with this concrete starting case: Three items sharing a shelf slot.

**Fixtures:** Three items sharing a shelf slot.

**Hidden checks:** Each move keeps a stable object id.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Preview a catalog reorder. | Earlier sample: Title order versus accession order. Expected: Only logical order changes. |

### S4 — Check access restrictions (add)

**Turn-1 intent:** Check access restrictions. Exercise the workflow with this concrete starting case: Two oversized boxes and one closed shelf.

**Fixtures:** Two oversized boxes and one closed shelf.

**Hidden checks:** Unreachable moves are explained.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Map proposed physical moves. | Earlier sample: Three items sharing a shelf slot. Expected: Each move keeps a stable object id. |

### S5 — Split a container group (add)

**Turn-1 intent:** Split a container group. Exercise the workflow with this concrete starting case: One box partitioned into two.

**Fixtures:** One box partitioned into two.

**Hidden checks:** Original accession lineage remains.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Check access restrictions. | Earlier sample: Two oversized boxes and one closed shelf. Expected: Unreachable moves are explained. |

### S6 — Compare competing layouts (add)

**Turn-1 intent:** Compare competing layouts. Exercise the workflow with this concrete starting case: Two valid reorganizations.

**Fixtures:** Two valid reorganizations.

**Hidden checks:** Travel distances and moved objects are listed.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Split a container group. | Earlier sample: One box partitioned into two. Expected: Original accession lineage remains. |

### S7 — Review conflicting plate labels (add)

**Turn-1 intent:** Review conflicting plate labels. Exercise the workflow with this concrete starting case: Two printed labels with one id.

**Fixtures:** Two printed labels with one id.

**Hidden checks:** Ambiguity blocks approval.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Compare competing layouts. | Earlier sample: Two valid reorganizations. Expected: Travel distances and moved objects are listed. |

### S8 — Undo a reviewed move (add)

**Turn-1 intent:** Undo a reviewed move. Exercise the workflow with this concrete starting case: One move after independent catalog notes.

**Fixtures:** One move after independent catalog notes.

**Hidden checks:** Only the location change is reversed.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Review conflicting plate labels. | Earlier sample: Two printed labels with one id. Expected: Ambiguity blocks approval. |

### S9 — Rerun against revised inventory (add)

**Turn-1 intent:** Rerun against revised inventory. Exercise the workflow with this concrete starting case: New object before move day.

**Fixtures:** New object before move day.

**Hidden checks:** Saved plan flags stale capacity.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Undo a reviewed move. | Earlier sample: One move after independent catalog notes. Expected: Only the location change is reversed. |

### S10 — Export a relocation worksheet (add)

**Turn-1 intent:** Export a relocation worksheet. Exercise the workflow with this concrete starting case: Three approved moves and one deferred.

**Fixtures:** Three approved moves and one deferred.

**Hidden checks:** Object and destination counts reconcile.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Rerun against revised inventory. | Earlier sample: New object before move day. Expected: Saved plan flags stale capacity. |

[Source idea](https://product-idea-shortlist.parichaymago.chatgpt.site/)
