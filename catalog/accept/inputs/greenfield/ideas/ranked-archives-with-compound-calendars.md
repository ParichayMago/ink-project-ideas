# ranked-archives-with-compound-calendars — Archives with compound calendars

## Persona

Puzzle designer who can test new behavior with saved examples and report what actually happened.

## Stack

- Language: Python
- Build: python3 -m compileall -q src
- Test: python3 -m unittest discover -s tests
- Marker: pyproject.toml
- Starter: a Python entry point and unittest smoke check. Use seeded input files and deterministic view snapshots in headless sessions. Stage a locally available desktop toolkit before GUI work.

## Product thinking

My role is puzzle designer. I need to compile original fictional records into a calendar, reconcile conflicting dates, and validate a saved solution against fixed reference events.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Create an original calendar rule set** (add) | Create an original calendar rule set. Exercise the workflow with this concrete starting case: Two invented month systems. | Date arithmetic follows authored rules. | Two invented month systems. | From observed results | None new |
| 2 | **Enter fictional archive records** (add) | Enter fictional archive records. Exercise the workflow with this concrete starting case: Five records with partial dates. | Missing components remain visible. | Five records with partial dates. | See S2 | None new |
| 3 | **Anchor a shared event** (add) | Anchor a shared event. Exercise the workflow with this concrete starting case: One known reference date in two calendars. | Conversion agrees at the anchor. | One known reference date in two calendars. | See S3 | None new |
| 4 | **Resolve a relative interval** (add) | Resolve a relative interval. Exercise the workflow with this concrete starting case: Two fictional events separated by a year. | Interval follows each calendar's duration. | Two fictional events separated by a year. | See S4 | None new |
| 5 | **Detect contradiction** (reliability) | Detect contradiction. Exercise the workflow with this concrete starting case: Three constraints with one inconsistent pair. | Solver identifies minimal conflict. | Three constraints with one inconsistent pair. | See S5 | None new |
| 6 | **Represent multiple solutions** (add) | Represent multiple solutions. Exercise the workflow with this concrete starting case: Underconstrained original archive. | Alternative timelines remain valid. | Underconstrained original archive. | See S6 | None new |
| 7 | **Add leap rules** (add) | Add leap rules. Exercise the workflow with this concrete starting case: A designed alternate-year correction. | Converted sample dates match reference. | A designed alternate-year correction. | See S7 | None new |
| 8 | **Build a level editor** (add) | Build a level editor. Exercise the workflow with this concrete starting case: New original records and anchors. | Saved puzzle reproduces authored constraints. | New original records and anchors. | See S8 | None new |
| 9 | **Verify authored solutions** (add) | Verify authored solutions. Exercise the workflow with this concrete starting case: Three designed cases with one ambiguous ending. | Validation distinguishes unique and multiple solutions. | Three designed cases with one ambiguous ending. | See S9 | None new |
| 10 | **Share a playable archive** (add) | Share a playable archive. Exercise the workflow with this concrete starting case: Approved scenario and deterministic replay. | Fresh session reproduces same outcome. | Approved scenario and deterministic replay. | See S10 | None new |

## Session plans

### S1 — Create an original calendar rule set (add)

**Turn-1 intent:** Create an original calendar rule set. Exercise the workflow with this concrete starting case: Two invented month systems.

**Fixtures:** Two invented month systems.

**Hidden checks:** Date arithmetic follows authored rules.

### S2 — Enter fictional archive records (add)

**Turn-1 intent:** Enter fictional archive records. Exercise the workflow with this concrete starting case: Five records with partial dates.

**Fixtures:** Five records with partial dates.

**Hidden checks:** Missing components remain visible.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Create an original calendar rule set. | Earlier sample: Two invented month systems. Expected: Date arithmetic follows authored rules. |

### S3 — Anchor a shared event (add)

**Turn-1 intent:** Anchor a shared event. Exercise the workflow with this concrete starting case: One known reference date in two calendars.

**Fixtures:** One known reference date in two calendars.

**Hidden checks:** Conversion agrees at the anchor.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Enter fictional archive records. | Earlier sample: Five records with partial dates. Expected: Missing components remain visible. |

### S4 — Resolve a relative interval (add)

**Turn-1 intent:** Resolve a relative interval. Exercise the workflow with this concrete starting case: Two fictional events separated by a year.

**Fixtures:** Two fictional events separated by a year.

**Hidden checks:** Interval follows each calendar's duration.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Anchor a shared event. | Earlier sample: One known reference date in two calendars. Expected: Conversion agrees at the anchor. |

### S5 — Detect contradiction (reliability)

**Turn-1 intent:** Detect contradiction. Exercise the workflow with this concrete starting case: Three constraints with one inconsistent pair.

**Fixtures:** Three constraints with one inconsistent pair.

**Hidden checks:** Solver identifies minimal conflict.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Resolve a relative interval. | Earlier sample: Two fictional events separated by a year. Expected: Interval follows each calendar's duration. |

### S6 — Represent multiple solutions (add)

**Turn-1 intent:** Represent multiple solutions. Exercise the workflow with this concrete starting case: Underconstrained original archive.

**Fixtures:** Underconstrained original archive.

**Hidden checks:** Alternative timelines remain valid.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Detect contradiction. | Earlier sample: Three constraints with one inconsistent pair. Expected: Solver identifies minimal conflict. |

### S7 — Add leap rules (add)

**Turn-1 intent:** Add leap rules. Exercise the workflow with this concrete starting case: A designed alternate-year correction.

**Fixtures:** A designed alternate-year correction.

**Hidden checks:** Converted sample dates match reference.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Represent multiple solutions. | Earlier sample: Underconstrained original archive. Expected: Alternative timelines remain valid. |

### S8 — Build a level editor (add)

**Turn-1 intent:** Build a level editor. Exercise the workflow with this concrete starting case: New original records and anchors.

**Fixtures:** New original records and anchors.

**Hidden checks:** Saved puzzle reproduces authored constraints.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Add leap rules. | Earlier sample: A designed alternate-year correction. Expected: Converted sample dates match reference. |

### S9 — Verify authored solutions (add)

**Turn-1 intent:** Verify authored solutions. Exercise the workflow with this concrete starting case: Three designed cases with one ambiguous ending.

**Fixtures:** Three designed cases with one ambiguous ending.

**Hidden checks:** Validation distinguishes unique and multiple solutions.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Build a level editor. | Earlier sample: New original records and anchors. Expected: Saved puzzle reproduces authored constraints. |

### S10 — Share a playable archive (add)

**Turn-1 intent:** Share a playable archive. Exercise the workflow with this concrete starting case: Approved scenario and deterministic replay.

**Fixtures:** Approved scenario and deterministic replay.

**Hidden checks:** Fresh session reproduces same outcome.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Verify authored solutions. | Earlier sample: Three designed cases with one ambiguous ending. Expected: Validation distinguishes unique and multiple solutions. |

[Source idea](https://product-idea-shortlist.parichaymago.chatgpt.site/)
