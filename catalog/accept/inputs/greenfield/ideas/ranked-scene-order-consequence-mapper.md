# ranked-scene-order-consequence-mapper — Scene order consequence mapper

## Persona

Fiction editor who can test new behavior with saved examples and report what actually happened.

## Stack

- Language: Python
- Build: python3 -m compileall -q src
- Test: python3 -m unittest discover -s tests
- Marker: pyproject.toml
- Starter: a Python entry point and unittest smoke check. Use seeded input files and deterministic view snapshots in headless sessions. Stage a locally available desktop toolkit before GUI work.

## Product thinking

My role is fiction editor. I need to reorder scenes from a fictional draft, inspect who knows which facts, and preserve the alternative for comparison.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Create original scenes and facts** (add) | Create original scenes and facts. Exercise the workflow with this concrete starting case: Four scenes with a shared secret. | Fact provenance is visible. | Four scenes with a shared secret. | From observed results | None new |
| 2 | **Set a baseline timeline** (add) | Set a baseline timeline. Exercise the workflow with this concrete starting case: Known order and two character viewpoints. | Knowledge at each scene is correct. | Known order and two character viewpoints. | See S2 | None new |
| 3 | **Reorder one reveal** (add) | Reorder one reveal. Exercise the workflow with this concrete starting case: A scene moved earlier. | Affected later scenes are recomputed. | A scene moved earlier. | See S3 | None new |
| 4 | **Flag impossible references** (add) | Flag impossible references. Exercise the workflow with this concrete starting case: Character refers to never-learned fact. | Warning points to missing event. | Character refers to never-learned fact. | See S4 | None new |
| 5 | **Represent conditional scenes** (add) | Represent conditional scenes. Exercise the workflow with this concrete starting case: Two alternative routes to one reveal. | Knowledge follows selected branch. | Two alternative routes to one reveal. | See S5 | None new |
| 6 | **Handle uncertain chronology** (support) | Handle uncertain chronology. Exercise the workflow with this concrete starting case: One scene date specified as range. | Ambiguous order remains reviewable. | One scene date specified as range. | See S6 | None new |
| 7 | **Retain prose revisions** (add) | Retain prose revisions. Exercise the workflow with this concrete starting case: Edited text with unchanged scene id. | Facts remain linked. | Edited text with unchanged scene id. | See S7 | None new |
| 8 | **Compare alternate story plans** (add) | Compare alternate story plans. Exercise the workflow with this concrete starting case: Two orders using same scenes. | Changed character knowledge is highlighted. | Two orders using same scenes. | See S8 | None new |
| 9 | **Check larger story adjacency** (add) | Check larger story adjacency. Exercise the workflow with this concrete starting case: Seeded outline with a deliberate contradiction. | Only affected facts are flagged. | Seeded outline with a deliberate contradiction. | See S9 | None new |
| 10 | **Export a continuity report** (add) | Export a continuity report. Exercise the workflow with this concrete starting case: Selected timeline and open questions. | Reload reconstructs the approved sequence. | Selected timeline and open questions. | See S10 | None new |

## Session plans

### S1 — Create original scenes and facts (add)

**Turn-1 intent:** Create original scenes and facts. Exercise the workflow with this concrete starting case: Four scenes with a shared secret.

**Fixtures:** Four scenes with a shared secret.

**Hidden checks:** Fact provenance is visible.

### S2 — Set a baseline timeline (add)

**Turn-1 intent:** Set a baseline timeline. Exercise the workflow with this concrete starting case: Known order and two character viewpoints.

**Fixtures:** Known order and two character viewpoints.

**Hidden checks:** Knowledge at each scene is correct.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Create original scenes and facts. | Earlier sample: Four scenes with a shared secret. Expected: Fact provenance is visible. |

### S3 — Reorder one reveal (add)

**Turn-1 intent:** Reorder one reveal. Exercise the workflow with this concrete starting case: A scene moved earlier.

**Fixtures:** A scene moved earlier.

**Hidden checks:** Affected later scenes are recomputed.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Set a baseline timeline. | Earlier sample: Known order and two character viewpoints. Expected: Knowledge at each scene is correct. |

### S4 — Flag impossible references (add)

**Turn-1 intent:** Flag impossible references. Exercise the workflow with this concrete starting case: Character refers to never-learned fact.

**Fixtures:** Character refers to never-learned fact.

**Hidden checks:** Warning points to missing event.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Reorder one reveal. | Earlier sample: A scene moved earlier. Expected: Affected later scenes are recomputed. |

### S5 — Represent conditional scenes (add)

**Turn-1 intent:** Represent conditional scenes. Exercise the workflow with this concrete starting case: Two alternative routes to one reveal.

**Fixtures:** Two alternative routes to one reveal.

**Hidden checks:** Knowledge follows selected branch.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Flag impossible references. | Earlier sample: Character refers to never-learned fact. Expected: Warning points to missing event. |

### S6 — Handle uncertain chronology (support)

**Turn-1 intent:** Handle uncertain chronology. Exercise the workflow with this concrete starting case: One scene date specified as range.

**Fixtures:** One scene date specified as range.

**Hidden checks:** Ambiguous order remains reviewable.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Represent conditional scenes. | Earlier sample: Two alternative routes to one reveal. Expected: Knowledge follows selected branch. |

### S7 — Retain prose revisions (add)

**Turn-1 intent:** Retain prose revisions. Exercise the workflow with this concrete starting case: Edited text with unchanged scene id.

**Fixtures:** Edited text with unchanged scene id.

**Hidden checks:** Facts remain linked.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Handle uncertain chronology. | Earlier sample: One scene date specified as range. Expected: Ambiguous order remains reviewable. |

### S8 — Compare alternate story plans (add)

**Turn-1 intent:** Compare alternate story plans. Exercise the workflow with this concrete starting case: Two orders using same scenes.

**Fixtures:** Two orders using same scenes.

**Hidden checks:** Changed character knowledge is highlighted.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Retain prose revisions. | Earlier sample: Edited text with unchanged scene id. Expected: Facts remain linked. |

### S9 — Check larger story adjacency (add)

**Turn-1 intent:** Check larger story adjacency. Exercise the workflow with this concrete starting case: Seeded outline with a deliberate contradiction.

**Fixtures:** Seeded outline with a deliberate contradiction.

**Hidden checks:** Only affected facts are flagged.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Compare alternate story plans. | Earlier sample: Two orders using same scenes. Expected: Changed character knowledge is highlighted. |

### S10 — Export a continuity report (add)

**Turn-1 intent:** Export a continuity report. Exercise the workflow with this concrete starting case: Selected timeline and open questions.

**Fixtures:** Selected timeline and open questions.

**Hidden checks:** Reload reconstructs the approved sequence.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Check larger story adjacency. | Earlier sample: Seeded outline with a deliberate contradiction. Expected: Only affected facts are flagged. |

[Source idea](https://product-idea-shortlist.parichaymago.chatgpt.site/)
