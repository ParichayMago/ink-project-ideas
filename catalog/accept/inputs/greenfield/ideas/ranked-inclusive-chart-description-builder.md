# ranked-inclusive-chart-description-builder — Inclusive chart description builder

## Persona

Data accessibility editor who can test new behavior with saved examples and report what actually happened.

## Stack

- Language: Python
- Build: python3 -m compileall -q src
- Test: python3 -m unittest discover -s tests
- Marker: pyproject.toml
- Starter: a Python entry point and unittest smoke check. Serve only on loopback when needed. Test with local HTTP fixtures and deterministic document snapshots.

## Product thinking

My role is data accessibility editor. I need to open a chart, choose one question its data should answer, and write accessible wording linked to the actual values.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Read a local chart dataset** (support) | Read a local chart dataset. Exercise the workflow with this concrete starting case: Two annotated series with original values. | Units and labels are preserved. | Two annotated series with original values. | From observed results | None new |
| 2 | **Choose an audience question** (add) | Choose an audience question. Exercise the workflow with this concrete starting case: One requested trend comparison. | Description cites relevant selected points. | One requested trend comparison. | See S2 | None new |
| 3 | **Clarify missing observations** (add) | Clarify missing observations. Exercise the workflow with this concrete starting case: A gap and a recorded zero. | They receive different descriptions. | A gap and a recorded zero. | See S3 | None new |
| 4 | **Link wording to values** (add) | Link wording to values. Exercise the workflow with this concrete starting case: One claim about maximum. | Evidence resolves to exact row. | One claim about maximum. | See S4 | None new |
| 5 | **Track edited wording** (add) | Track edited wording. Exercise the workflow with this concrete starting case: Change the claim near two observations. | Derived links remain reviewable. | Change the claim near two observations. | See S5 | None new |
| 6 | **Handle chart revisions** (support) | Handle chart revisions. Exercise the workflow with this concrete starting case: New time point changes maximum. | Prior description is marked stale. | New time point changes maximum. | See S6 | None new |
| 7 | **Support alternate language reading** (support) | Support alternate language reading. Exercise the workflow with this concrete starting case: Two label translations and units. | Numbers correspond across versions. | Two label translations and units. | See S7 | None new |
| 8 | **Compare approved and draft text** (add) | Compare approved and draft text. Exercise the workflow with this concrete starting case: One unapproved status and new statement. | Only approved text enters finalized package. | One unapproved status and new statement. | See S8 | None new |
| 9 | **Validate screen reader sequence** (reliability) | Validate screen reader sequence. Exercise the workflow with this concrete starting case: Heading, text, and cited list. | Reading order matches chart purpose. | Heading, text, and cited list. | See S9 | None new |
| 10 | **Export an accessible chart companion** (add) | Export an accessible chart companion. Exercise the workflow with this concrete starting case: Approved descriptions and dataset references. | All numerical claims can be validated. | Approved descriptions and dataset references. | See S10 | None new |

## Session plans

### S1 — Read a local chart dataset (support)

**Turn-1 intent:** Read a local chart dataset. Exercise the workflow with this concrete starting case: Two annotated series with original values.

**Fixtures:** Two annotated series with original values.

**Hidden checks:** Units and labels are preserved.

### S2 — Choose an audience question (add)

**Turn-1 intent:** Choose an audience question. Exercise the workflow with this concrete starting case: One requested trend comparison.

**Fixtures:** One requested trend comparison.

**Hidden checks:** Description cites relevant selected points.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Read a local chart dataset. | Earlier sample: Two annotated series with original values. Expected: Units and labels are preserved. |

### S3 — Clarify missing observations (add)

**Turn-1 intent:** Clarify missing observations. Exercise the workflow with this concrete starting case: A gap and a recorded zero.

**Fixtures:** A gap and a recorded zero.

**Hidden checks:** They receive different descriptions.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Choose an audience question. | Earlier sample: One requested trend comparison. Expected: Description cites relevant selected points. |

### S4 — Link wording to values (add)

**Turn-1 intent:** Link wording to values. Exercise the workflow with this concrete starting case: One claim about maximum.

**Fixtures:** One claim about maximum.

**Hidden checks:** Evidence resolves to exact row.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Clarify missing observations. | Earlier sample: A gap and a recorded zero. Expected: They receive different descriptions. |

### S5 — Track edited wording (add)

**Turn-1 intent:** Track edited wording. Exercise the workflow with this concrete starting case: Change the claim near two observations.

**Fixtures:** Change the claim near two observations.

**Hidden checks:** Derived links remain reviewable.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Link wording to values. | Earlier sample: One claim about maximum. Expected: Evidence resolves to exact row. |

### S6 — Handle chart revisions (support)

**Turn-1 intent:** Handle chart revisions. Exercise the workflow with this concrete starting case: New time point changes maximum.

**Fixtures:** New time point changes maximum.

**Hidden checks:** Prior description is marked stale.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Track edited wording. | Earlier sample: Change the claim near two observations. Expected: Derived links remain reviewable. |

### S7 — Support alternate language reading (support)

**Turn-1 intent:** Support alternate language reading. Exercise the workflow with this concrete starting case: Two label translations and units.

**Fixtures:** Two label translations and units.

**Hidden checks:** Numbers correspond across versions.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Handle chart revisions. | Earlier sample: New time point changes maximum. Expected: Prior description is marked stale. |

### S8 — Compare approved and draft text (add)

**Turn-1 intent:** Compare approved and draft text. Exercise the workflow with this concrete starting case: One unapproved status and new statement.

**Fixtures:** One unapproved status and new statement.

**Hidden checks:** Only approved text enters finalized package.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Support alternate language reading. | Earlier sample: Two label translations and units. Expected: Numbers correspond across versions. |

### S9 — Validate screen reader sequence (reliability)

**Turn-1 intent:** Validate screen reader sequence. Exercise the workflow with this concrete starting case: Heading, text, and cited list.

**Fixtures:** Heading, text, and cited list.

**Hidden checks:** Reading order matches chart purpose.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Compare approved and draft text. | Earlier sample: One unapproved status and new statement. Expected: Only approved text enters finalized package. |

### S10 — Export an accessible chart companion (add)

**Turn-1 intent:** Export an accessible chart companion. Exercise the workflow with this concrete starting case: Approved descriptions and dataset references.

**Fixtures:** Approved descriptions and dataset references.

**Hidden checks:** All numerical claims can be validated.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Validate screen reader sequence. | Earlier sample: Heading, text, and cited list. Expected: Reading order matches chart purpose. |

[Source idea](https://product-idea-shortlist.parichaymago.chatgpt.site/)
