# ranked-structured-document-migration-rehearsal — Structured document migration rehearsal

## Persona

Data migration engineer who can test new behavior with saved examples and report what actually happened.

## Stack

- Language: Python
- Build: python3 -m compileall -q src
- Test: python3 -m unittest discover -s tests
- Marker: pyproject.toml
- Starter: a Python entry point and unittest smoke check. Use seeded input files and deterministic view snapshots in headless sessions. Stage a locally available desktop toolkit before GUI work.

## Product thinking

My role is data migration engineer. I need to open a worksheet migration on a copy, inspect lost fields, revise the mapping, and verify a round trip.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Read old schema samples** (support) | Read old schema samples. Exercise the workflow with this concrete starting case: Four records with legacy fields. | Original values and types remain visible. | Four records with legacy fields. | From observed results | None new |
| 2 | **Map compatible fields** (add) | Map compatible fields. Exercise the workflow with this concrete starting case: A straightforward rename and type conversion. | Mapped records preserve semantics. | A straightforward rename and type conversion. | See S2 | None new |
| 3 | **Flag lossy conversion** (add) | Flag lossy conversion. Exercise the workflow with this concrete starting case: A decimal to integer input. | Affected values show exact lost precision. | A decimal to integer input. | See S3 | None new |
| 4 | **Transform nested records** (add) | Transform nested records. Exercise the workflow with this concrete starting case: Child objects with reordered fields. | Relationships remain intact. | Child objects with reordered fields. | See S4 | None new |
| 5 | **Provide reversible choices** (add) | Provide reversible choices. Exercise the workflow with this concrete starting case: One approved drop and one alternative mapping. | Only approved loss is applied. | One approved drop and one alternative mapping. | See S5 | None new |
| 6 | **Run a reversible subset** (add) | Run a reversible subset. Exercise the workflow with this concrete starting case: Two representative record types. | Original copy can reconstruct mapped values. | Two representative record types. | See S6 | None new |
| 7 | **Handle invalid records** (support) | Handle invalid records. Exercise the workflow with this concrete starting case: Invalid foreign key and valid neighbor. | Problems are isolated per record. | Invalid foreign key and valid neighbor. | See S7 | None new |
| 8 | **Compare migration revisions** (add) | Compare migration revisions. Exercise the workflow with this concrete starting case: Revised default value and optional field. | Changed output explains its rule. | Revised default value and optional field. | See S8 | None new |
| 9 | **Rehearse interrupted application** (add) | Rehearse interrupted application. Exercise the workflow with this concrete starting case: Failure during an ordered batch. | State is complete or restored. | Failure during an ordered batch. | See S9 | None new |
| 10 | **Export a migration report** (add) | Export a migration report. Exercise the workflow with this concrete starting case: A mixed batch with one unresolved case. | Counts and field lineage match rehearsal. | A mixed batch with one unresolved case. | See S10 | None new |

## Session plans

### S1 — Read old schema samples (support)

**Turn-1 intent:** Read old schema samples. Exercise the workflow with this concrete starting case: Four records with legacy fields.

**Fixtures:** Four records with legacy fields.

**Hidden checks:** Original values and types remain visible.

### S2 — Map compatible fields (add)

**Turn-1 intent:** Map compatible fields. Exercise the workflow with this concrete starting case: A straightforward rename and type conversion.

**Fixtures:** A straightforward rename and type conversion.

**Hidden checks:** Mapped records preserve semantics.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Read old schema samples. | Earlier sample: Four records with legacy fields. Expected: Original values and types remain visible. |

### S3 — Flag lossy conversion (add)

**Turn-1 intent:** Flag lossy conversion. Exercise the workflow with this concrete starting case: A decimal to integer input.

**Fixtures:** A decimal to integer input.

**Hidden checks:** Affected values show exact lost precision.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Map compatible fields. | Earlier sample: A straightforward rename and type conversion. Expected: Mapped records preserve semantics. |

### S4 — Transform nested records (add)

**Turn-1 intent:** Transform nested records. Exercise the workflow with this concrete starting case: Child objects with reordered fields.

**Fixtures:** Child objects with reordered fields.

**Hidden checks:** Relationships remain intact.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Flag lossy conversion. | Earlier sample: A decimal to integer input. Expected: Affected values show exact lost precision. |

### S5 — Provide reversible choices (add)

**Turn-1 intent:** Provide reversible choices. Exercise the workflow with this concrete starting case: One approved drop and one alternative mapping.

**Fixtures:** One approved drop and one alternative mapping.

**Hidden checks:** Only approved loss is applied.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Transform nested records. | Earlier sample: Child objects with reordered fields. Expected: Relationships remain intact. |

### S6 — Run a reversible subset (add)

**Turn-1 intent:** Run a reversible subset. Exercise the workflow with this concrete starting case: Two representative record types.

**Fixtures:** Two representative record types.

**Hidden checks:** Original copy can reconstruct mapped values.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Provide reversible choices. | Earlier sample: One approved drop and one alternative mapping. Expected: Only approved loss is applied. |

### S7 — Handle invalid records (support)

**Turn-1 intent:** Handle invalid records. Exercise the workflow with this concrete starting case: Invalid foreign key and valid neighbor.

**Fixtures:** Invalid foreign key and valid neighbor.

**Hidden checks:** Problems are isolated per record.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Run a reversible subset. | Earlier sample: Two representative record types. Expected: Original copy can reconstruct mapped values. |

### S8 — Compare migration revisions (add)

**Turn-1 intent:** Compare migration revisions. Exercise the workflow with this concrete starting case: Revised default value and optional field.

**Fixtures:** Revised default value and optional field.

**Hidden checks:** Changed output explains its rule.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Handle invalid records. | Earlier sample: Invalid foreign key and valid neighbor. Expected: Problems are isolated per record. |

### S9 — Rehearse interrupted application (add)

**Turn-1 intent:** Rehearse interrupted application. Exercise the workflow with this concrete starting case: Failure during an ordered batch.

**Fixtures:** Failure during an ordered batch.

**Hidden checks:** State is complete or restored.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Compare migration revisions. | Earlier sample: Revised default value and optional field. Expected: Changed output explains its rule. |

### S10 — Export a migration report (add)

**Turn-1 intent:** Export a migration report. Exercise the workflow with this concrete starting case: A mixed batch with one unresolved case.

**Fixtures:** A mixed batch with one unresolved case.

**Hidden checks:** Counts and field lineage match rehearsal.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Rehearse interrupted application. | Earlier sample: Failure during an ordered batch. Expected: State is complete or restored. |

[Source idea](https://product-idea-shortlist.parichaymago.chatgpt.site/)
