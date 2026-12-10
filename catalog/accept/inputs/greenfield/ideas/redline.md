# redline — Document revision comparison

## Persona

Contract editor

## Stack

- Language: Python
- Build: python3 -m compileall -q src
- Test: python3 -m unittest discover -s tests
- Marker: pyproject.toml
- Starter: Start with a pyproject.toml, src/main.py, and a unittest folder that prints the project name and a local smoke check.

Proposed dependencies by session
- S1: lxml

## Product thinking

I compare two offline document drafts and need the redline to preserve formatting and show meaningful clause changes.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Compare document text** (add) | Highlight insertions and deletions between two versions. | The two changes appear in the correct paragraph positions. | Two DOCX drafts with one insertion and one removed sentence. | From observed results | lxml |
| 2 | **Handle formatting runs** (support) | Preserve paragraph and inline styles through a text edit. | Unchanged styles survive and only the changed phrase is marked. | A changed phrase split across bold and normal runs. | From observed results | None new |
| 3 | **Track revisions in the document** (add) | Write real change markup that a second reader can inspect. | Accepting all revisions yields the new text and rejecting yields the old text. | A document with a deletion and insertion under different author labels. | From observed results | None new |
| 4 | **Compare tables and lists** (support) | Identify edits inside tabular and numbered structures. | Changes attach to the correct stable local structure. | A changed cell and an inserted list item. | From observed results | None new |
| 5 | **Track clause identity** (add) | Distinguish renamed headings and moved content. | The report identifies one move and its internal edit. | A clause moved and edited while an adjacent clause stays put. | From observed results | None new |
| 6 | **Handle prior revisions** (reliability) | Compare drafts containing existing tracked changes under a chosen policy. | The selected baseline is recorded and prior changes are not silently accepted. | A draft with one unaccepted prior change. | From observed results | None new |
| 7 | **Summarize revisions by clause** (add) | Produce a compact index with document positions. | The three changes link to their actual document locations. | A contract with three marked clauses and an unchanged appendix. | From observed results | None new |
| 8 | **Keep document relationships intact** (support) | Preserve notes, internal links and referenced media. | The annotated file keeps readable notes, image and references. | A draft with two notes and an inline diagram. | From observed results | None new |
| 9 | **Compare long drafts consistently** (optimise) | Process large synthetic contracts with repeatable section matching. | All planted edits are shown without classifying untouched chapters as new. | A generated 70-page draft with a known set of edits. | From observed results | None new |
| 10 | **Handoff review materials** (add) | Export redline, review index and comparison settings. | A second reviewer sees identical approved changes and both questions. | A final reviewed pair with two unresolved move suggestions. | From observed results | None new |

## Session plans

### S1 — Compare document text (add)

**Turn-1 intent:** Highlight insertions and deletions between two versions.

**Fixtures:** Two DOCX drafts with one insertion and one removed sentence.

**Hidden checks:** The two changes appear in the correct paragraph positions.

### S2 — Handle formatting runs (support)

**Turn-1 intent:** Preserve paragraph and inline styles through a text edit.

**Fixtures:** A changed phrase split across bold and normal runs.

**Hidden checks:** Unchanged styles survive and only the changed phrase is marked.

### S3 — Track revisions in the document (add)

**Turn-1 intent:** Write real change markup that a second reader can inspect.

**Fixtures:** A document with a deletion and insertion under different author labels.

**Hidden checks:** Accepting all revisions yields the new text and rejecting yields the old text.

### S4 — Compare tables and lists (support)

**Turn-1 intent:** Identify edits inside tabular and numbered structures.

**Fixtures:** A changed cell and an inserted list item.

**Hidden checks:** Changes attach to the correct stable local structure.

### S5 — Track clause identity (add)

**Turn-1 intent:** Distinguish renamed headings and moved content.

**Fixtures:** A clause moved and edited while an adjacent clause stays put.

**Hidden checks:** The report identifies one move and its internal edit.

### S6 — Handle prior revisions (reliability)

**Turn-1 intent:** Compare drafts containing existing tracked changes under a chosen policy.

**Fixtures:** A draft with one unaccepted prior change.

**Hidden checks:** The selected baseline is recorded and prior changes are not silently accepted.

### S7 — Summarize revisions by clause (add)

**Turn-1 intent:** Produce a compact index with document positions.

**Fixtures:** A contract with three marked clauses and an unchanged appendix.

**Hidden checks:** The three changes link to their actual document locations.

### S8 — Keep document relationships intact (support)

**Turn-1 intent:** Preserve notes, internal links and referenced media.

**Fixtures:** A draft with two notes and an inline diagram.

**Hidden checks:** The annotated file keeps readable notes, image and references.

### S9 — Compare long drafts consistently (optimise)

**Turn-1 intent:** Process large synthetic contracts with repeatable section matching.

**Fixtures:** A generated 70-page draft with a known set of edits.

**Hidden checks:** All planted edits are shown without classifying untouched chapters as new.

### S10 — Handoff review materials (add)

**Turn-1 intent:** Export redline, review index and comparison settings.

**Fixtures:** A final reviewed pair with two unresolved move suggestions.

**Hidden checks:** A second reviewer sees identical approved changes and both questions.

[Source idea](https://github.com/KothiyalAkshat99/greenfield-ideas/blob/b3f641e74ab62e49843fb212992bb5cd830f8c2d/redline.md)
