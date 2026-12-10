# ranked-civic-works-project-evidence-register — Civic works project evidence register

## Persona

Public works project coordinator who can test new behavior with saved examples and report what actually happened.

## Stack

- Language: Python
- Build: python3 -m compileall -q src
- Test: python3 -m unittest discover -s tests
- Marker: pyproject.toml
- Starter: a Python entry point and unittest smoke check. Serve only on loopback when needed. Test with local HTTP fixtures and deterministic document snapshots.

## Product thinking

My role is public works project coordinator. I need to open a public works project, connect promised milestones to site checks, and compare revisions of the actual scope.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Record project milestones** (add) | Record project milestones. Exercise the workflow with this concrete starting case: Three scheduled stages and a scope version. | Every stage has a stable id. | Three scheduled stages and a scope version. | From observed results | None new |
| 2 | **Attach a dated site check** (add) | Attach a dated site check. Exercise the workflow with this concrete starting case: Original synthetic site note. | Reference points to intended milestone. | Original synthetic site note. | See S2 | None new |
| 3 | **Distinguish planned and observed state** (add) | Distinguish planned and observed state. Exercise the workflow with this concrete starting case: A delayed inspection. | Status reflects the observed date. | A delayed inspection. | See S3 | None new |
| 4 | **Record a change request** (add) | Record a change request. Exercise the workflow with this concrete starting case: Modified start date for one task. | Previous commitment remains accessible. | Modified start date for one task. | See S4 | None new |
| 5 | **Compare a revised scope** (add) | Compare a revised scope. Exercise the workflow with this concrete starting case: One added and one removed work item. | Both differences retain approval status. | One added and one removed work item. | See S5 | None new |
| 6 | **Check omitted evidence** (add) | Check omitted evidence. Exercise the workflow with this concrete starting case: Completed item lacks inspection. | Report marks the evidence gap. | Completed item lacks inspection. | See S6 | None new |
| 7 | **Track overlapping contractors** (add) | Track overlapping contractors. Exercise the workflow with this concrete starting case: Two groups on a shared task. | Responsible parties remain distinct. | Two groups on a shared task. | See S7 | None new |
| 8 | **Resolve conflicting reports** (add) | Resolve conflicting reports. Exercise the workflow with this concrete starting case: Two dates for same completion. | Resolution cites selected evidence. | Two dates for same completion. | See S8 | None new |
| 9 | **Retain historic snapshots** (add) | Retain historic snapshots. Exercise the workflow with this concrete starting case: New schedule following approved revision. | Earlier summary reconstructs. | New schedule following approved revision. | See S9 | None new |
| 10 | **Export milestone evidence** (add) | Export milestone evidence. Exercise the workflow with this concrete starting case: Planned, verified, and disputed items. | Public report shows correct statuses. | Planned, verified, and disputed items. | See S10 | None new |

## Session plans

### S1 — Record project milestones (add)

**Turn-1 intent:** Record project milestones. Exercise the workflow with this concrete starting case: Three scheduled stages and a scope version.

**Fixtures:** Three scheduled stages and a scope version.

**Hidden checks:** Every stage has a stable id.

### S2 — Attach a dated site check (add)

**Turn-1 intent:** Attach a dated site check. Exercise the workflow with this concrete starting case: Original synthetic site note.

**Fixtures:** Original synthetic site note.

**Hidden checks:** Reference points to intended milestone.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Record project milestones. | Earlier sample: Three scheduled stages and a scope version. Expected: Every stage has a stable id. |

### S3 — Distinguish planned and observed state (add)

**Turn-1 intent:** Distinguish planned and observed state. Exercise the workflow with this concrete starting case: A delayed inspection.

**Fixtures:** A delayed inspection.

**Hidden checks:** Status reflects the observed date.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Attach a dated site check. | Earlier sample: Original synthetic site note. Expected: Reference points to intended milestone. |

### S4 — Record a change request (add)

**Turn-1 intent:** Record a change request. Exercise the workflow with this concrete starting case: Modified start date for one task.

**Fixtures:** Modified start date for one task.

**Hidden checks:** Previous commitment remains accessible.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Distinguish planned and observed state. | Earlier sample: A delayed inspection. Expected: Status reflects the observed date. |

### S5 — Compare a revised scope (add)

**Turn-1 intent:** Compare a revised scope. Exercise the workflow with this concrete starting case: One added and one removed work item.

**Fixtures:** One added and one removed work item.

**Hidden checks:** Both differences retain approval status.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Record a change request. | Earlier sample: Modified start date for one task. Expected: Previous commitment remains accessible. |

### S6 — Check omitted evidence (add)

**Turn-1 intent:** Check omitted evidence. Exercise the workflow with this concrete starting case: Completed item lacks inspection.

**Fixtures:** Completed item lacks inspection.

**Hidden checks:** Report marks the evidence gap.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Compare a revised scope. | Earlier sample: One added and one removed work item. Expected: Both differences retain approval status. |

### S7 — Track overlapping contractors (add)

**Turn-1 intent:** Track overlapping contractors. Exercise the workflow with this concrete starting case: Two groups on a shared task.

**Fixtures:** Two groups on a shared task.

**Hidden checks:** Responsible parties remain distinct.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Check omitted evidence. | Earlier sample: Completed item lacks inspection. Expected: Report marks the evidence gap. |

### S8 — Resolve conflicting reports (add)

**Turn-1 intent:** Resolve conflicting reports. Exercise the workflow with this concrete starting case: Two dates for same completion.

**Fixtures:** Two dates for same completion.

**Hidden checks:** Resolution cites selected evidence.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Track overlapping contractors. | Earlier sample: Two groups on a shared task. Expected: Responsible parties remain distinct. |

### S9 — Retain historic snapshots (add)

**Turn-1 intent:** Retain historic snapshots. Exercise the workflow with this concrete starting case: New schedule following approved revision.

**Fixtures:** New schedule following approved revision.

**Hidden checks:** Earlier summary reconstructs.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Resolve conflicting reports. | Earlier sample: Two dates for same completion. Expected: Resolution cites selected evidence. |

### S10 — Export milestone evidence (add)

**Turn-1 intent:** Export milestone evidence. Exercise the workflow with this concrete starting case: Planned, verified, and disputed items.

**Fixtures:** Planned, verified, and disputed items.

**Hidden checks:** Public report shows correct statuses.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Retain historic snapshots. | Earlier sample: New schedule following approved revision. Expected: Earlier summary reconstructs. |

[Source idea](https://product-idea-shortlist.parichaymago.chatgpt.site/)
