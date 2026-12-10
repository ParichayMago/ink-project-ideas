# ranked-review-code-change-alignment — Review-code-change alignment

## Persona

Code reviewer who can test new behavior with saved examples and report what actually happened.

## Stack

- Language: Python
- Build: python3 -m compileall -q src
- Test: python3 -m unittest discover -s tests
- Marker: pyproject.toml
- Starter: a Python entry point and unittest smoke check. Serve only on loopback when needed. Test with local HTTP fixtures and deterministic document snapshots.

## Product thinking

My role is code reviewer. I need to open a change review, inspect which behaviors were tested, and flag changed paths lacking matching evidence.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Read a code diff** (support) | Read a code diff. Exercise the workflow with this concrete starting case: One added function and one edit. | Both are independently located. | One added function and one edit. | From observed results | None new |
| 2 | **Map explicit behavior contracts** (add) | Map explicit behavior contracts. Exercise the workflow with this concrete starting case: Two documented behavior clauses. | Test links point to intended clause. | Two documented behavior clauses. | See S2 | None new |
| 3 | **Find changed contract coverage** (add) | Find changed contract coverage. Exercise the workflow with this concrete starting case: One modified path lacking a test. | Report names the uncovered change. | One modified path lacking a test. | See S3 | None new |
| 4 | **Distinguish renamed tests** (add) | Distinguish renamed tests. Exercise the workflow with this concrete starting case: Test moved with same behavior. | Coverage link persists. | Test moved with same behavior. | See S4 | None new |
| 5 | **Review uncertain matching** (add) | Review uncertain matching. Exercise the workflow with this concrete starting case: Generic assertion covering multiple changes. | No unsupported link becomes verified. | Generic assertion covering multiple changes. | See S5 | None new |
| 6 | **Attach a verification result** (add) | Attach a verification result. Exercise the workflow with this concrete starting case: One failed local test fixture. | Failure recorded with revision and case. | One failed local test fixture. | See S6 | None new |
| 7 | **Compare amended patches** (add) | Compare amended patches. Exercise the workflow with this concrete starting case: Additional changed behavior. | Review refreshes the affected coverage. | Additional changed behavior. | See S7 | None new |
| 8 | **Track accepted exceptions** (add) | Track accepted exceptions. Exercise the workflow with this concrete starting case: One intentional manual check. | Exception includes owner and context. | One intentional manual check. | See S8 | None new |
| 9 | **Retry interrupted review** (reliability) | Retry interrupted review. Exercise the workflow with this concrete starting case: Incomplete batch results on reopen. | Previously reviewed outcomes remain stable. | Incomplete batch results on reopen. | See S9 | None new |
| 10 | **Export a handoff report** (add) | Export a handoff report. Exercise the workflow with this concrete starting case: Covered and uncovered changes. | Every assertion has source or test evidence. | Covered and uncovered changes. | See S10 | None new |

## Session plans

### S1 — Read a code diff (support)

**Turn-1 intent:** Read a code diff. Exercise the workflow with this concrete starting case: One added function and one edit.

**Fixtures:** One added function and one edit.

**Hidden checks:** Both are independently located.

### S2 — Map explicit behavior contracts (add)

**Turn-1 intent:** Map explicit behavior contracts. Exercise the workflow with this concrete starting case: Two documented behavior clauses.

**Fixtures:** Two documented behavior clauses.

**Hidden checks:** Test links point to intended clause.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Read a code diff. | Earlier sample: One added function and one edit. Expected: Both are independently located. |

### S3 — Find changed contract coverage (add)

**Turn-1 intent:** Find changed contract coverage. Exercise the workflow with this concrete starting case: One modified path lacking a test.

**Fixtures:** One modified path lacking a test.

**Hidden checks:** Report names the uncovered change.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Map explicit behavior contracts. | Earlier sample: Two documented behavior clauses. Expected: Test links point to intended clause. |

### S4 — Distinguish renamed tests (add)

**Turn-1 intent:** Distinguish renamed tests. Exercise the workflow with this concrete starting case: Test moved with same behavior.

**Fixtures:** Test moved with same behavior.

**Hidden checks:** Coverage link persists.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Find changed contract coverage. | Earlier sample: One modified path lacking a test. Expected: Report names the uncovered change. |

### S5 — Review uncertain matching (add)

**Turn-1 intent:** Review uncertain matching. Exercise the workflow with this concrete starting case: Generic assertion covering multiple changes.

**Fixtures:** Generic assertion covering multiple changes.

**Hidden checks:** No unsupported link becomes verified.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Distinguish renamed tests. | Earlier sample: Test moved with same behavior. Expected: Coverage link persists. |

### S6 — Attach a verification result (add)

**Turn-1 intent:** Attach a verification result. Exercise the workflow with this concrete starting case: One failed local test fixture.

**Fixtures:** One failed local test fixture.

**Hidden checks:** Failure recorded with revision and case.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Review uncertain matching. | Earlier sample: Generic assertion covering multiple changes. Expected: No unsupported link becomes verified. |

### S7 — Compare amended patches (add)

**Turn-1 intent:** Compare amended patches. Exercise the workflow with this concrete starting case: Additional changed behavior.

**Fixtures:** Additional changed behavior.

**Hidden checks:** Review refreshes the affected coverage.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Attach a verification result. | Earlier sample: One failed local test fixture. Expected: Failure recorded with revision and case. |

### S8 — Track accepted exceptions (add)

**Turn-1 intent:** Track accepted exceptions. Exercise the workflow with this concrete starting case: One intentional manual check.

**Fixtures:** One intentional manual check.

**Hidden checks:** Exception includes owner and context.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Compare amended patches. | Earlier sample: Additional changed behavior. Expected: Review refreshes the affected coverage. |

### S9 — Retry interrupted review (reliability)

**Turn-1 intent:** Retry interrupted review. Exercise the workflow with this concrete starting case: Incomplete batch results on reopen.

**Fixtures:** Incomplete batch results on reopen.

**Hidden checks:** Previously reviewed outcomes remain stable.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Track accepted exceptions. | Earlier sample: One intentional manual check. Expected: Exception includes owner and context. |

### S10 — Export a handoff report (add)

**Turn-1 intent:** Export a handoff report. Exercise the workflow with this concrete starting case: Covered and uncovered changes.

**Fixtures:** Covered and uncovered changes.

**Hidden checks:** Every assertion has source or test evidence.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Retry interrupted review. | Earlier sample: Incomplete batch results on reopen. Expected: Previously reviewed outcomes remain stable. |

[Source idea](https://product-idea-shortlist.parichaymago.chatgpt.site/)
