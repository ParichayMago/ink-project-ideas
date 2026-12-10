# slugline — Screenplay formatting workbench

## Persona

Production script coordinator

## Stack

- Language: Rust
- Build: cargo build --offline
- Test: cargo test --offline
- Marker: Cargo.toml
- Starter: Start with a Cargo binary with src/main.rs that prints the project name and a local smoke check.

Proposed dependencies by session
- S7: quick-xml

## Product thinking

I turn text screenplay drafts into printable scripts and keep scene numbers, locked pages and revisions useful on set.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Parse screenplay blocks** (add) | Recognize scene headings, action and dialogue in plain text. | Each block is assigned the expected role and order. | A four-scene original screenplay excerpt. | From observed results | None new |
| 2 | **Lay out printable pages** (add) | Render consistent page breaks and dialogue continuation. | Continuation marks and text order match the layout rules. | A scene crossing a page break with a long speech. | From observed results | None new |
| 3 | **Number scenes and revisions** (add) | Assign stable scene numbers across edits. | Old numbers remain stable and the inserted scene gets a distinct id. | A draft with an inserted scene between two existing numbers. | From observed results | None new |
| 4 | **Import timeline metadata** (support) | Connect script scenes to an external production schedule. | Matched scenes retain timing notes and the stray reference is reported. | A schedule with valid scene ids and one unmatched id. | From observed results | None new |
| 5 | **Lock an approved page layout** (add) | Revise text while keeping approved page references stable. | Overflow uses the chosen inserted-page naming without renumbering neighbors. | An extra paragraph naturally overflowing a locked page. | From observed results | None new |
| 6 | **Compare two drafts** (add) | Show added, revised and removed scene details. | Diff preserves stable scene ids and reports the correct operations. | Three changed scenes with one move and one renamed heading. | From observed results | None new |
| 7 | **Import alternate script markup** (support) | Read an XML screenplay with comparable structure. | Core scene and dialogue blocks normalize consistently. | A text excerpt and equivalent XML with one stage direction. | From observed results | quick-xml |
| 8 | **Generate production views** (add) | List scene locations, cast and selected pages. | Reports group locations and include each cast member once per scene. | An original draft with two scenes sharing location and different cast. | From observed results | None new |
| 9 | **Preserve revision history** (reliability) | Restore an old pagination and revision snapshot. | Both regenerate their own page numbering and scene order. | Two labeled revision states with different inserted pages. | From observed results | None new |
| 10 | **Export a print pack** (add) | Generate approved pages and a numbered scene index. | Index and printable page numbers agree in an independent reader. | A locked script with two inserted pages and a changed scene. | From observed results | None new |

## Session plans

### S1 — Parse screenplay blocks (add)

**Turn-1 intent:** Recognize scene headings, action and dialogue in plain text.

**Fixtures:** A four-scene original screenplay excerpt.

**Hidden checks:** Each block is assigned the expected role and order.

### S2 — Lay out printable pages (add)

**Turn-1 intent:** Render consistent page breaks and dialogue continuation.

**Fixtures:** A scene crossing a page break with a long speech.

**Hidden checks:** Continuation marks and text order match the layout rules.

### S3 — Number scenes and revisions (add)

**Turn-1 intent:** Assign stable scene numbers across edits.

**Fixtures:** A draft with an inserted scene between two existing numbers.

**Hidden checks:** Old numbers remain stable and the inserted scene gets a distinct id.

### S4 — Import timeline metadata (support)

**Turn-1 intent:** Connect script scenes to an external production schedule.

**Fixtures:** A schedule with valid scene ids and one unmatched id.

**Hidden checks:** Matched scenes retain timing notes and the stray reference is reported.

### S5 — Lock an approved page layout (add)

**Turn-1 intent:** Revise text while keeping approved page references stable.

**Fixtures:** An extra paragraph naturally overflowing a locked page.

**Hidden checks:** Overflow uses the chosen inserted-page naming without renumbering neighbors.

### S6 — Compare two drafts (add)

**Turn-1 intent:** Show added, revised and removed scene details.

**Fixtures:** Three changed scenes with one move and one renamed heading.

**Hidden checks:** Diff preserves stable scene ids and reports the correct operations.

### S7 — Import alternate script markup (support)

**Turn-1 intent:** Read an XML screenplay with comparable structure.

**Fixtures:** A text excerpt and equivalent XML with one stage direction.

**Hidden checks:** Core scene and dialogue blocks normalize consistently.

### S8 — Generate production views (add)

**Turn-1 intent:** List scene locations, cast and selected pages.

**Fixtures:** An original draft with two scenes sharing location and different cast.

**Hidden checks:** Reports group locations and include each cast member once per scene.

### S9 — Preserve revision history (reliability)

**Turn-1 intent:** Restore an old pagination and revision snapshot.

**Fixtures:** Two labeled revision states with different inserted pages.

**Hidden checks:** Both regenerate their own page numbering and scene order.

### S10 — Export a print pack (add)

**Turn-1 intent:** Generate approved pages and a numbered scene index.

**Fixtures:** A locked script with two inserted pages and a changed scene.

**Hidden checks:** Index and printable page numbers agree in an independent reader.

[Source idea](https://github.com/KothiyalAkshat99/greenfield-ideas/blob/b3f641e74ab62e49843fb212992bb5cd830f8c2d/slugline.md)
