# markscan — Optical answer-sheet grading

## Persona

Assessment coordinator

## Stack

- Language: Python
- Build: python3 -m compileall -q src
- Test: python3 -m unittest discover -s tests
- Marker: pyproject.toml
- Starter: Start with a pyproject.toml, src/main.py, and a unittest folder that prints the project name and a local smoke check.

Proposed dependencies by session
- S2: NumPy
- S4: Pillow

## Product thinking

I grade synthetic classroom answer sheets and need low-confidence marks to remain visible for review.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Read an answer sheet** (add) | Detect registration marks in a clean scan. | Detected positions match the documented template coordinates. | A printed synthetic grid scanned without rotation. | From observed results | None new |
| 2 | **Classify bubble marks** (add) | Score filled, empty and ambiguous bubbles. | The three states are distinguished without guessing the erased answer. | An image with one filled bubble, one empty and one erased. | From observed results | NumPy |
| 3 | **Deskew rotated scans** (support) | Align tilted pages using template anchors. | Both alignments produce the same extracted answers. | The same sheet scanned at two small angles. | From observed results | None new |
| 4 | **Handle multiple test versions** (support) | Read a form version and apply its answer key. | Scores use each version's correct key. | Two differently ordered forms with the same student response content. | From observed results | Pillow |
| 5 | **Review uncertain answers** (add) | Keep a record of reviewer choices on ambiguous marks. | Corrected grades show exactly which choices were made. | A scan with a double fill and a faint mark. | From observed results | None new |
| 6 | **Compute item statistics** (add) | Show counts by answer variant and blank status. | Reported item frequencies match the reference table. | A small synthetic class with known response frequencies. | From observed results | None new |
| 7 | **Reject unregistered sheets** (reliability) | Prevent the wrong template from assigning plausible scores. | The sheet is sent to review with no grade assigned. | A form with a shifted registration mark and wrong page count. | From observed results | None new |
| 8 | **Run a class-size batch** (optimise) | Grade scans in parallel and retain stable output order. | Valid output is deterministic and the corrupted image is isolated. | Two hundred generated pages with a single corrupted image. | From observed results | None new |
| 9 | **Track rescans** (add) | Replace an approved page with a rescan without ghost rows. | The active grade reflects the rescan and prior evidence remains accessible. | A student rescans one previously ambiguous page. | From observed results | None new |
| 10 | **Export an audit report** (add) | Provide class results and per-page evidence for review. | Score exports reconcile to item counts and correction logs. | An assessed class with several human corrections. | From observed results | None new |

## Session plans

### S1 — Read an answer sheet (add)

**Turn-1 intent:** Detect registration marks in a clean scan.

**Fixtures:** A printed synthetic grid scanned without rotation.

**Hidden checks:** Detected positions match the documented template coordinates.

### S2 — Classify bubble marks (add)

**Turn-1 intent:** Score filled, empty and ambiguous bubbles.

**Fixtures:** An image with one filled bubble, one empty and one erased.

**Hidden checks:** The three states are distinguished without guessing the erased answer.

### S3 — Deskew rotated scans (support)

**Turn-1 intent:** Align tilted pages using template anchors.

**Fixtures:** The same sheet scanned at two small angles.

**Hidden checks:** Both alignments produce the same extracted answers.

### S4 — Handle multiple test versions (support)

**Turn-1 intent:** Read a form version and apply its answer key.

**Fixtures:** Two differently ordered forms with the same student response content.

**Hidden checks:** Scores use each version's correct key.

### S5 — Review uncertain answers (add)

**Turn-1 intent:** Keep a record of reviewer choices on ambiguous marks.

**Fixtures:** A scan with a double fill and a faint mark.

**Hidden checks:** Corrected grades show exactly which choices were made.

### S6 — Compute item statistics (add)

**Turn-1 intent:** Show counts by answer variant and blank status.

**Fixtures:** A small synthetic class with known response frequencies.

**Hidden checks:** Reported item frequencies match the reference table.

### S7 — Reject unregistered sheets (reliability)

**Turn-1 intent:** Prevent the wrong template from assigning plausible scores.

**Fixtures:** A form with a shifted registration mark and wrong page count.

**Hidden checks:** The sheet is sent to review with no grade assigned.

### S8 — Run a class-size batch (optimise)

**Turn-1 intent:** Grade scans in parallel and retain stable output order.

**Fixtures:** Two hundred generated pages with a single corrupted image.

**Hidden checks:** Valid output is deterministic and the corrupted image is isolated.

### S9 — Track rescans (add)

**Turn-1 intent:** Replace an approved page with a rescan without ghost rows.

**Fixtures:** A student rescans one previously ambiguous page.

**Hidden checks:** The active grade reflects the rescan and prior evidence remains accessible.

### S10 — Export an audit report (add)

**Turn-1 intent:** Provide class results and per-page evidence for review.

**Fixtures:** An assessed class with several human corrections.

**Hidden checks:** Score exports reconcile to item counts and correction logs.

[Source idea](https://github.com/KothiyalAkshat99/greenfield-ideas/blob/b3f641e74ab62e49843fb212992bb5cd830f8c2d/markscan.md)
