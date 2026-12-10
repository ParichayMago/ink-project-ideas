# ranked-large-file-removal-simulator — Large-file removal simulator

## Persona

Local storage maintainer who can test new behavior with saved examples and report what actually happened.

## Stack

- Language: Python
- Build: python3 -m compileall -q src
- Test: python3 -m unittest discover -s tests
- Marker: pyproject.toml
- Starter: a Python entry point and unittest smoke check. Use seeded input files and deterministic view snapshots in headless sessions. Stage a locally available desktop toolkit before GUI work.

## Product thinking

My role is local storage maintainer. I need to review how edits affect local storage retention, simulate deletions, and check why a retained snapshot still needs a chunk.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Read snapshot references** (support) | Read snapshot references. Exercise the workflow with this concrete starting case: Three snapshots share one chunk. | Reference counts match fixture. | Three snapshots share one chunk. | From observed results | None new |
| 2 | **Estimate reclaimable bytes** (add) | Estimate reclaimable bytes. Exercise the workflow with this concrete starting case: Removing one of two users. | Shared chunks remain accounted. | Removing one of two users. | See S2 | None new |
| 3 | **Preview subtree removal** (add) | Preview subtree removal. Exercise the workflow with this concrete starting case: Nested directories with repeated filenames. | Only selected subtree references change. | Nested directories with repeated filenames. | See S3 | None new |
| 4 | **Explain retention protection** (add) | Explain retention protection. Exercise the workflow with this concrete starting case: One snapshot under explicit hold. | Held bytes remain and show why. | One snapshot under explicit hold. | See S4 | None new |
| 5 | **Compare alternate plans** (add) | Compare alternate plans. Exercise the workflow with this concrete starting case: Two selections with different recoverable space. | Effects are independently reproducible. | Two selections with different recoverable space. | See S5 | None new |
| 6 | **Show orphaned content** (add) | Show orphaned content. Exercise the workflow with this concrete starting case: A chunk referenced by no generation. | It appears in its own group. | A chunk referenced by no generation. | See S6 | None new |
| 7 | **Handle missing manifests** (support) | Handle missing manifests. Exercise the workflow with this concrete starting case: One unavailable snapshot manifest. | Reclaim estimate shows uncertainty. | One unavailable snapshot manifest. | See S7 | None new |
| 8 | **Review stale plans** (add) | Review stale plans. Exercise the workflow with this concrete starting case: A snapshot added after dry run. | Old plan is flagged stale. | A snapshot added after dry run. | See S8 | None new |
| 9 | **Scale chunk traversal** (optimise) | Scale chunk traversal. Exercise the workflow with this concrete starting case: Seeded archive with sparse changes. | Incremental counts equal full scan. | Seeded archive with sparse changes. | See S9 | None new |
| 10 | **Export a read-only proof** (add) | Export a read-only proof. Exercise the workflow with this concrete starting case: Plan with shared and unshared chunks. | Source manifests and bytes remain identical. | Plan with shared and unshared chunks. | See S10 | None new |

## Session plans

### S1 — Read snapshot references (support)

**Turn-1 intent:** Read snapshot references. Exercise the workflow with this concrete starting case: Three snapshots share one chunk.

**Fixtures:** Three snapshots share one chunk.

**Hidden checks:** Reference counts match fixture.

### S2 — Estimate reclaimable bytes (add)

**Turn-1 intent:** Estimate reclaimable bytes. Exercise the workflow with this concrete starting case: Removing one of two users.

**Fixtures:** Removing one of two users.

**Hidden checks:** Shared chunks remain accounted.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Read snapshot references. | Earlier sample: Three snapshots share one chunk. Expected: Reference counts match fixture. |

### S3 — Preview subtree removal (add)

**Turn-1 intent:** Preview subtree removal. Exercise the workflow with this concrete starting case: Nested directories with repeated filenames.

**Fixtures:** Nested directories with repeated filenames.

**Hidden checks:** Only selected subtree references change.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Estimate reclaimable bytes. | Earlier sample: Removing one of two users. Expected: Shared chunks remain accounted. |

### S4 — Explain retention protection (add)

**Turn-1 intent:** Explain retention protection. Exercise the workflow with this concrete starting case: One snapshot under explicit hold.

**Fixtures:** One snapshot under explicit hold.

**Hidden checks:** Held bytes remain and show why.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Preview subtree removal. | Earlier sample: Nested directories with repeated filenames. Expected: Only selected subtree references change. |

### S5 — Compare alternate plans (add)

**Turn-1 intent:** Compare alternate plans. Exercise the workflow with this concrete starting case: Two selections with different recoverable space.

**Fixtures:** Two selections with different recoverable space.

**Hidden checks:** Effects are independently reproducible.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Explain retention protection. | Earlier sample: One snapshot under explicit hold. Expected: Held bytes remain and show why. |

### S6 — Show orphaned content (add)

**Turn-1 intent:** Show orphaned content. Exercise the workflow with this concrete starting case: A chunk referenced by no generation.

**Fixtures:** A chunk referenced by no generation.

**Hidden checks:** It appears in its own group.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Compare alternate plans. | Earlier sample: Two selections with different recoverable space. Expected: Effects are independently reproducible. |

### S7 — Handle missing manifests (support)

**Turn-1 intent:** Handle missing manifests. Exercise the workflow with this concrete starting case: One unavailable snapshot manifest.

**Fixtures:** One unavailable snapshot manifest.

**Hidden checks:** Reclaim estimate shows uncertainty.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Show orphaned content. | Earlier sample: A chunk referenced by no generation. Expected: It appears in its own group. |

### S8 — Review stale plans (add)

**Turn-1 intent:** Review stale plans. Exercise the workflow with this concrete starting case: A snapshot added after dry run.

**Fixtures:** A snapshot added after dry run.

**Hidden checks:** Old plan is flagged stale.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Handle missing manifests. | Earlier sample: One unavailable snapshot manifest. Expected: Reclaim estimate shows uncertainty. |

### S9 — Scale chunk traversal (optimise)

**Turn-1 intent:** Scale chunk traversal. Exercise the workflow with this concrete starting case: Seeded archive with sparse changes.

**Fixtures:** Seeded archive with sparse changes.

**Hidden checks:** Incremental counts equal full scan.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Review stale plans. | Earlier sample: A snapshot added after dry run. Expected: Old plan is flagged stale. |

### S10 — Export a read-only proof (add)

**Turn-1 intent:** Export a read-only proof. Exercise the workflow with this concrete starting case: Plan with shared and unshared chunks.

**Fixtures:** Plan with shared and unshared chunks.

**Hidden checks:** Source manifests and bytes remain identical.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Scale chunk traversal. | Earlier sample: Seeded archive with sparse changes. Expected: Incremental counts equal full scan. |

[Source idea](https://product-idea-shortlist.parichaymago.chatgpt.site/)
