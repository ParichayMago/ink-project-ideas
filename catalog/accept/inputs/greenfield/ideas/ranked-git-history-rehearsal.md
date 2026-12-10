# ranked-git-history-rehearsal — Git history rehearsal

## Persona

Integration engineer who can test new behavior with saved examples and report what actually happened.

## Stack

- Language: Python
- Build: python3 -m compileall -q src
- Test: python3 -m unittest discover -s tests
- Marker: pyproject.toml
- Starter: a Python entry point and unittest smoke check. Make the commands and logs deterministic and exercise them with local sample files.

## Product thinking

My role is integration engineer. I need to rehearse a proposed patch series on disposable branches, reorder dependent changes, and explain the conflict before applying it.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Read a disposable patch stack** (support) | Read a disposable patch stack. Exercise the workflow with this concrete starting case: Three patches on a synthetic repo. | Dependency order matches parent revisions. | Three patches on a synthetic repo. | From observed results | None new |
| 2 | **Preview a reordered series** (add) | Preview a reordered series. Exercise the workflow with this concrete starting case: One independent and one dependent patch. | Only valid order replays cleanly. | One independent and one dependent patch. | See S2 | None new |
| 3 | **Group dependent hunks** (add) | Group dependent hunks. Exercise the workflow with this concrete starting case: Two patches touching shared context. | Dependency is explained at hunk level. | Two patches touching shared context. | See S3 | None new |
| 4 | **Handle missing context** (support) | Handle missing context. Exercise the workflow with this concrete starting case: A patch missing its base blob. | The rehearsal stops before applying it. | A patch missing its base blob. | See S4 | None new |
| 5 | **Show merge conflicts** (add) | Show merge conflicts. Exercise the workflow with this concrete starting case: Same-line changes in two branches. | Conflict is linked to both revisions. | Same-line changes in two branches. | See S5 | None new |
| 6 | **Retest a resolution** (add) | Retest a resolution. Exercise the workflow with this concrete starting case: An approved replacement hunk. | Replayed tree matches the approved result. | An approved replacement hunk. | See S6 | None new |
| 7 | **Save an isolated session** (add) | Save an isolated session. Exercise the workflow with this concrete starting case: Two concurrent rehearsals. | Worktrees do not alter each other. | Two concurrent rehearsals. | See S7 | None new |
| 8 | **Compare series outcomes** (add) | Compare series outcomes. Exercise the workflow with this concrete starting case: Two feasible orders producing same tree. | Equivalent output is distinguished from order. | Two feasible orders producing same tree. | See S8 | None new |
| 9 | **Check abort and resume** (add) | Check abort and resume. Exercise the workflow with this concrete starting case: Interrupted rehearsal with staged changes. | State resumes or rolls back cleanly. | Interrupted rehearsal with staged changes. | See S9 | None new |
| 10 | **Package a rehearsal log** (add) | Package a rehearsal log. Exercise the workflow with this concrete starting case: Resolved and unresolved synthetic conflicts. | Commands and audit can replay in a fresh repo. | Resolved and unresolved synthetic conflicts. | See S10 | None new |

## Session plans

### S1 — Read a disposable patch stack (support)

**Turn-1 intent:** Read a disposable patch stack. Exercise the workflow with this concrete starting case: Three patches on a synthetic repo.

**Fixtures:** Three patches on a synthetic repo.

**Hidden checks:** Dependency order matches parent revisions.

### S2 — Preview a reordered series (add)

**Turn-1 intent:** Preview a reordered series. Exercise the workflow with this concrete starting case: One independent and one dependent patch.

**Fixtures:** One independent and one dependent patch.

**Hidden checks:** Only valid order replays cleanly.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Read a disposable patch stack. | Earlier sample: Three patches on a synthetic repo. Expected: Dependency order matches parent revisions. |

### S3 — Group dependent hunks (add)

**Turn-1 intent:** Group dependent hunks. Exercise the workflow with this concrete starting case: Two patches touching shared context.

**Fixtures:** Two patches touching shared context.

**Hidden checks:** Dependency is explained at hunk level.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Preview a reordered series. | Earlier sample: One independent and one dependent patch. Expected: Only valid order replays cleanly. |

### S4 — Handle missing context (support)

**Turn-1 intent:** Handle missing context. Exercise the workflow with this concrete starting case: A patch missing its base blob.

**Fixtures:** A patch missing its base blob.

**Hidden checks:** The rehearsal stops before applying it.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Group dependent hunks. | Earlier sample: Two patches touching shared context. Expected: Dependency is explained at hunk level. |

### S5 — Show merge conflicts (add)

**Turn-1 intent:** Show merge conflicts. Exercise the workflow with this concrete starting case: Same-line changes in two branches.

**Fixtures:** Same-line changes in two branches.

**Hidden checks:** Conflict is linked to both revisions.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Handle missing context. | Earlier sample: A patch missing its base blob. Expected: The rehearsal stops before applying it. |

### S6 — Retest a resolution (add)

**Turn-1 intent:** Retest a resolution. Exercise the workflow with this concrete starting case: An approved replacement hunk.

**Fixtures:** An approved replacement hunk.

**Hidden checks:** Replayed tree matches the approved result.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Show merge conflicts. | Earlier sample: Same-line changes in two branches. Expected: Conflict is linked to both revisions. |

### S7 — Save an isolated session (add)

**Turn-1 intent:** Save an isolated session. Exercise the workflow with this concrete starting case: Two concurrent rehearsals.

**Fixtures:** Two concurrent rehearsals.

**Hidden checks:** Worktrees do not alter each other.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Retest a resolution. | Earlier sample: An approved replacement hunk. Expected: Replayed tree matches the approved result. |

### S8 — Compare series outcomes (add)

**Turn-1 intent:** Compare series outcomes. Exercise the workflow with this concrete starting case: Two feasible orders producing same tree.

**Fixtures:** Two feasible orders producing same tree.

**Hidden checks:** Equivalent output is distinguished from order.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Save an isolated session. | Earlier sample: Two concurrent rehearsals. Expected: Worktrees do not alter each other. |

### S9 — Check abort and resume (add)

**Turn-1 intent:** Check abort and resume. Exercise the workflow with this concrete starting case: Interrupted rehearsal with staged changes.

**Fixtures:** Interrupted rehearsal with staged changes.

**Hidden checks:** State resumes or rolls back cleanly.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Compare series outcomes. | Earlier sample: Two feasible orders producing same tree. Expected: Equivalent output is distinguished from order. |

### S10 — Package a rehearsal log (add)

**Turn-1 intent:** Package a rehearsal log. Exercise the workflow with this concrete starting case: Resolved and unresolved synthetic conflicts.

**Fixtures:** Resolved and unresolved synthetic conflicts.

**Hidden checks:** Commands and audit can replay in a fresh repo.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Check abort and resume. | Earlier sample: Interrupted rehearsal with staged changes. Expected: State resumes or rolls back cleanly. |

[Source idea](https://product-idea-shortlist.parichaymago.chatgpt.site/)
