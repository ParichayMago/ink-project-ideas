# ranked-architectural-boundary-cartographer — Architectural boundary cartographer

## Persona

Build engineer who can test new behavior with saved examples and report what actually happened.

## Stack

- Language: Python
- Build: python3 -m compileall -q src
- Test: python3 -m unittest discover -s tests
- Marker: pyproject.toml
- Starter: a Python entry point and unittest smoke check. Use seeded input files and deterministic view snapshots in headless sessions. Stage a locally available desktop toolkit before GUI work.

## Product thinking

My role is build engineer. I need to inspect proposed dependencies between modules, compare them with actual code, then review and save an exception with its evidence.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Read module links** (support) | Read module links. Exercise the workflow with this concrete starting case: Four modules with a diamond import. | Edges match declared imports. | Four modules with a diamond import. | From observed results | None new |
| 2 | **Classify architectural layers** (add) | Classify architectural layers. Exercise the workflow with this concrete starting case: Core, UI, and storage modules. | Every module has one effective layer. | Core, UI, and storage modules. | See S2 | None new |
| 3 | **Show forbidden crossings** (add) | Show forbidden crossings. Exercise the workflow with this concrete starting case: UI bypassing its service. | One violation names both source spans. | UI bypassing its service. | See S3 | None new |
| 4 | **Resolve indirect dependencies** (add) | Resolve indirect dependencies. Exercise the workflow with this concrete starting case: Two paths into a forbidden layer. | Both paths are inspectable. | Two paths into a forbidden layer. | See S4 | None new |
| 5 | **Review scoped exceptions** (add) | Review scoped exceptions. Exercise the workflow with this concrete starting case: Two edges with similar names. | Only the approved edge is exempt. | Two edges with similar names. | See S5 | None new |
| 6 | **Compare source revisions** (add) | Compare source revisions. Exercise the workflow with this concrete starting case: One moved import and one renamed path. | The move appears once. | One moved import and one renamed path. | See S6 | None new |
| 7 | **Detect strongly connected components** (reliability) | Detect strongly connected components. Exercise the workflow with this concrete starting case: One cycle and unrelated leaf. | Cycle excludes the leaf. | One cycle and unrelated leaf. | See S7 | None new |
| 8 | **Update affected modules** (add) | Update affected modules. Exercise the workflow with this concrete starting case: Edit one module in a seeded graph. | Incremental results equal a clean scan. | Edit one module in a seeded graph. | See S8 | None new |
| 9 | **Export a review bundle** (add) | Export a review bundle. Exercise the workflow with this concrete starting case: An exception and a violated boundary. | Both have revision and evidence links. | An exception and a violated boundary. | See S9 | None new |
| 10 | **Reopen a saved audit** (reliability) | Reopen a saved audit. Exercise the workflow with this concrete starting case: A release with revised layer rules. | Old decisions retain their rule versions. | A release with revised layer rules. | See S10 | None new |

## Session plans

### S1 — Read module links (support)

**Turn-1 intent:** Read module links. Exercise the workflow with this concrete starting case: Four modules with a diamond import.

**Fixtures:** Four modules with a diamond import.

**Hidden checks:** Edges match declared imports.

### S2 — Classify architectural layers (add)

**Turn-1 intent:** Classify architectural layers. Exercise the workflow with this concrete starting case: Core, UI, and storage modules.

**Fixtures:** Core, UI, and storage modules.

**Hidden checks:** Every module has one effective layer.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Read module links. | Earlier sample: Four modules with a diamond import. Expected: Edges match declared imports. |

### S3 — Show forbidden crossings (add)

**Turn-1 intent:** Show forbidden crossings. Exercise the workflow with this concrete starting case: UI bypassing its service.

**Fixtures:** UI bypassing its service.

**Hidden checks:** One violation names both source spans.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Classify architectural layers. | Earlier sample: Core, UI, and storage modules. Expected: Every module has one effective layer. |

### S4 — Resolve indirect dependencies (add)

**Turn-1 intent:** Resolve indirect dependencies. Exercise the workflow with this concrete starting case: Two paths into a forbidden layer.

**Fixtures:** Two paths into a forbidden layer.

**Hidden checks:** Both paths are inspectable.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Show forbidden crossings. | Earlier sample: UI bypassing its service. Expected: One violation names both source spans. |

### S5 — Review scoped exceptions (add)

**Turn-1 intent:** Review scoped exceptions. Exercise the workflow with this concrete starting case: Two edges with similar names.

**Fixtures:** Two edges with similar names.

**Hidden checks:** Only the approved edge is exempt.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Resolve indirect dependencies. | Earlier sample: Two paths into a forbidden layer. Expected: Both paths are inspectable. |

### S6 — Compare source revisions (add)

**Turn-1 intent:** Compare source revisions. Exercise the workflow with this concrete starting case: One moved import and one renamed path.

**Fixtures:** One moved import and one renamed path.

**Hidden checks:** The move appears once.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Review scoped exceptions. | Earlier sample: Two edges with similar names. Expected: Only the approved edge is exempt. |

### S7 — Detect strongly connected components (reliability)

**Turn-1 intent:** Detect strongly connected components. Exercise the workflow with this concrete starting case: One cycle and unrelated leaf.

**Fixtures:** One cycle and unrelated leaf.

**Hidden checks:** Cycle excludes the leaf.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Compare source revisions. | Earlier sample: One moved import and one renamed path. Expected: The move appears once. |

### S8 — Update affected modules (add)

**Turn-1 intent:** Update affected modules. Exercise the workflow with this concrete starting case: Edit one module in a seeded graph.

**Fixtures:** Edit one module in a seeded graph.

**Hidden checks:** Incremental results equal a clean scan.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Detect strongly connected components. | Earlier sample: One cycle and unrelated leaf. Expected: Cycle excludes the leaf. |

### S9 — Export a review bundle (add)

**Turn-1 intent:** Export a review bundle. Exercise the workflow with this concrete starting case: An exception and a violated boundary.

**Fixtures:** An exception and a violated boundary.

**Hidden checks:** Both have revision and evidence links.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Update affected modules. | Earlier sample: Edit one module in a seeded graph. Expected: Incremental results equal a clean scan. |

### S10 — Reopen a saved audit (reliability)

**Turn-1 intent:** Reopen a saved audit. Exercise the workflow with this concrete starting case: A release with revised layer rules.

**Fixtures:** A release with revised layer rules.

**Hidden checks:** Old decisions retain their rule versions.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Export a review bundle. | Earlier sample: An exception and a violated boundary. Expected: Both have revision and evidence links. |

[Source idea](https://product-idea-shortlist.parichaymago.chatgpt.site/)
