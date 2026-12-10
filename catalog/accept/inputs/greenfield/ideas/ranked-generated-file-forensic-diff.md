# ranked-generated-file-forensic-diff — Generated-file forensic diff

## Persona

Build maintainer who can test new behavior with saved examples and report what actually happened.

## Stack

- Language: Python
- Build: python3 -m compileall -q src
- Test: python3 -m unittest discover -s tests
- Marker: pyproject.toml
- Starter: a Python entry point and unittest smoke check. Make the commands and logs deterministic and exercise them with local sample files.

## Product thinking

My role is build maintainer. I need to inspect two cache misses, split artifact differences by generator and input, and reproduce the change with one older input.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Inventory generated outputs** (add) | Inventory generated outputs. Exercise the workflow with this concrete starting case: Two generators with pinned inputs. | Each artifact names its generator. | Two generators with pinned inputs. | From observed results | None new |
| 2 | **Compare bytes and metadata** (add) | Compare bytes and metadata. Exercise the workflow with this concrete starting case: One dangling timestamp and one changed line. | Differences are classified separately. | One dangling timestamp and one changed line. | See S2 | None new |
| 3 | **Map artifacts to inputs** (add) | Map artifacts to inputs. Exercise the workflow with this concrete starting case: Two outputs sharing a config. | Both link to the config revision. | Two outputs sharing a config. | See S3 | None new |
| 4 | **Trace generator revisions** (add) | Trace generator revisions. Exercise the workflow with this concrete starting case: One version that changes header formatting. | Header change is attributed correctly. | One version that changes header formatting. | See S4 | None new |
| 5 | **Replay one source change** (add) | Replay one source change. Exercise the workflow with this concrete starting case: Isolated data file modification. | Only affected outputs differ. | Isolated data file modification. | See S5 | None new |
| 6 | **Explain unavailable provenance** (add) | Explain unavailable provenance. Exercise the workflow with this concrete starting case: An artifact with no manifest. | Evidence gap is explicit. | An artifact with no manifest. | See S6 | None new |
| 7 | **Compare clean and warm runs** (add) | Compare clean and warm runs. Exercise the workflow with this concrete starting case: Seeded cached artifact with stale dependency. | First differing stage is identified. | Seeded cached artifact with stale dependency. | See S7 | None new |
| 8 | **Find a smallest witness** (add) | Find a smallest witness. Exercise the workflow with this concrete starting case: Three changed files with one cause. | Removing the other changes retains the diff. | Three changed files with one cause. | See S8 | None new |
| 9 | **Scan a large tree incrementally** (add) | Scan a large tree incrementally. Exercise the workflow with this concrete starting case: One altered output in a generated project. | Retested subset yields the same attribution. | One altered output in a generated project. | See S9 | None new |
| 10 | **Export a review report** (add) | Export a review report. Exercise the workflow with this concrete starting case: One generator bug and one intentional change. | Evidence links work in an offline copy. | One generator bug and one intentional change. | See S10 | None new |

## Session plans

### S1 — Inventory generated outputs (add)

**Turn-1 intent:** Inventory generated outputs. Exercise the workflow with this concrete starting case: Two generators with pinned inputs.

**Fixtures:** Two generators with pinned inputs.

**Hidden checks:** Each artifact names its generator.

### S2 — Compare bytes and metadata (add)

**Turn-1 intent:** Compare bytes and metadata. Exercise the workflow with this concrete starting case: One dangling timestamp and one changed line.

**Fixtures:** One dangling timestamp and one changed line.

**Hidden checks:** Differences are classified separately.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Inventory generated outputs. | Earlier sample: Two generators with pinned inputs. Expected: Each artifact names its generator. |

### S3 — Map artifacts to inputs (add)

**Turn-1 intent:** Map artifacts to inputs. Exercise the workflow with this concrete starting case: Two outputs sharing a config.

**Fixtures:** Two outputs sharing a config.

**Hidden checks:** Both link to the config revision.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Compare bytes and metadata. | Earlier sample: One dangling timestamp and one changed line. Expected: Differences are classified separately. |

### S4 — Trace generator revisions (add)

**Turn-1 intent:** Trace generator revisions. Exercise the workflow with this concrete starting case: One version that changes header formatting.

**Fixtures:** One version that changes header formatting.

**Hidden checks:** Header change is attributed correctly.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Map artifacts to inputs. | Earlier sample: Two outputs sharing a config. Expected: Both link to the config revision. |

### S5 — Replay one source change (add)

**Turn-1 intent:** Replay one source change. Exercise the workflow with this concrete starting case: Isolated data file modification.

**Fixtures:** Isolated data file modification.

**Hidden checks:** Only affected outputs differ.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Trace generator revisions. | Earlier sample: One version that changes header formatting. Expected: Header change is attributed correctly. |

### S6 — Explain unavailable provenance (add)

**Turn-1 intent:** Explain unavailable provenance. Exercise the workflow with this concrete starting case: An artifact with no manifest.

**Fixtures:** An artifact with no manifest.

**Hidden checks:** Evidence gap is explicit.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Replay one source change. | Earlier sample: Isolated data file modification. Expected: Only affected outputs differ. |

### S7 — Compare clean and warm runs (add)

**Turn-1 intent:** Compare clean and warm runs. Exercise the workflow with this concrete starting case: Seeded cached artifact with stale dependency.

**Fixtures:** Seeded cached artifact with stale dependency.

**Hidden checks:** First differing stage is identified.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Explain unavailable provenance. | Earlier sample: An artifact with no manifest. Expected: Evidence gap is explicit. |

### S8 — Find a smallest witness (add)

**Turn-1 intent:** Find a smallest witness. Exercise the workflow with this concrete starting case: Three changed files with one cause.

**Fixtures:** Three changed files with one cause.

**Hidden checks:** Removing the other changes retains the diff.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Compare clean and warm runs. | Earlier sample: Seeded cached artifact with stale dependency. Expected: First differing stage is identified. |

### S9 — Scan a large tree incrementally (add)

**Turn-1 intent:** Scan a large tree incrementally. Exercise the workflow with this concrete starting case: One altered output in a generated project.

**Fixtures:** One altered output in a generated project.

**Hidden checks:** Retested subset yields the same attribution.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Find a smallest witness. | Earlier sample: Three changed files with one cause. Expected: Removing the other changes retains the diff. |

### S10 — Export a review report (add)

**Turn-1 intent:** Export a review report. Exercise the workflow with this concrete starting case: One generator bug and one intentional change.

**Fixtures:** One generator bug and one intentional change.

**Hidden checks:** Evidence links work in an offline copy.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Scan a large tree incrementally. | Earlier sample: One altered output in a generated project. Expected: Retested subset yields the same attribution. |

[Source idea](https://product-idea-shortlist.parichaymago.chatgpt.site/)
