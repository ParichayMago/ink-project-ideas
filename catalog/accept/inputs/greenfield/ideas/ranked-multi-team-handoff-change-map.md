# ranked-multi-team-handoff-change-map — Multi-team handoff change map

## Persona

Engineering delivery coordinator who can test new behavior with saved examples and report what actually happened.

## Stack

- Language: Python
- Build: python3 -m compileall -q src
- Test: python3 -m unittest discover -s tests
- Marker: pyproject.toml
- Starter: a Python entry point and unittest smoke check. Serve only on loopback when needed. Test with local HTTP fixtures and deterministic document snapshots.

## Product thinking

My role is engineering delivery coordinator. I need to review a handoff against the last team read, isolate which assumptions changed, and leave traceable follow-up questions.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Record a structured handoff** (add) | Record a structured handoff. Exercise the workflow with this concrete starting case: Three commitments with source links. | Each has stable identity. | Three commitments with source links. | From observed results | None new |
| 2 | **Mark a team's last read revision** (add) | Mark a team's last read revision. Exercise the workflow with this concrete starting case: Two teams at different versions. | Baseline pointers remain independent. | Two teams at different versions. | See S2 | None new |
| 3 | **Compare new commitments** (add) | Compare new commitments. Exercise the workflow with this concrete starting case: One scope change and added date. | Both differences attach to fields. | One scope change and added date. | See S3 | None new |
| 4 | **Keep source assumptions visible** (add) | Keep source assumptions visible. Exercise the workflow with this concrete starting case: Two tasks depend on one changed fact. | Affected tasks show inherited impact. | Two tasks depend on one changed fact. | See S4 | None new |
| 5 | **Record follow-up questions** (add) | Record follow-up questions. Exercise the workflow with this concrete starting case: One open and one resolved question. | Statuses persist across drafts. | One open and one resolved question. | See S5 | None new |
| 6 | **Manage intended audiences** (add) | Manage intended audiences. Exercise the workflow with this concrete starting case: Fictitious team notes with access flags. | Visible records follow approved audience. | Fictitious team notes with access flags. | See S6 | None new |
| 7 | **Handle parallel edits** (support) | Handle parallel edits. Exercise the workflow with this concrete starting case: Two authors change separate commitments. | Only intended fields merge. | Two authors change separate commitments. | See S7 | None new |
| 8 | **Resolve a conflicting update** (add) | Resolve a conflicting update. Exercise the workflow with this concrete starting case: Two new values for one date. | Conflict retained until reviewed. | Two new values for one date. | See S8 | None new |
| 9 | **Version an evidence link** (add) | Version an evidence link. Exercise the workflow with this concrete starting case: A referenced artifact changed later. | Prior read context still points to original revision. | A referenced artifact changed later. | See S9 | None new |
| 10 | **Export a handoff comparison** (add) | Export a handoff comparison. Exercise the workflow with this concrete starting case: Two teams and known revision difference. | Shared report reflects exact baseline per team. | Two teams and known revision difference. | See S10 | None new |

## Session plans

### S1 — Record a structured handoff (add)

**Turn-1 intent:** Record a structured handoff. Exercise the workflow with this concrete starting case: Three commitments with source links.

**Fixtures:** Three commitments with source links.

**Hidden checks:** Each has stable identity.

### S2 — Mark a team's last read revision (add)

**Turn-1 intent:** Mark a team's last read revision. Exercise the workflow with this concrete starting case: Two teams at different versions.

**Fixtures:** Two teams at different versions.

**Hidden checks:** Baseline pointers remain independent.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Record a structured handoff. | Earlier sample: Three commitments with source links. Expected: Each has stable identity. |

### S3 — Compare new commitments (add)

**Turn-1 intent:** Compare new commitments. Exercise the workflow with this concrete starting case: One scope change and added date.

**Fixtures:** One scope change and added date.

**Hidden checks:** Both differences attach to fields.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Mark a team's last read revision. | Earlier sample: Two teams at different versions. Expected: Baseline pointers remain independent. |

### S4 — Keep source assumptions visible (add)

**Turn-1 intent:** Keep source assumptions visible. Exercise the workflow with this concrete starting case: Two tasks depend on one changed fact.

**Fixtures:** Two tasks depend on one changed fact.

**Hidden checks:** Affected tasks show inherited impact.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Compare new commitments. | Earlier sample: One scope change and added date. Expected: Both differences attach to fields. |

### S5 — Record follow-up questions (add)

**Turn-1 intent:** Record follow-up questions. Exercise the workflow with this concrete starting case: One open and one resolved question.

**Fixtures:** One open and one resolved question.

**Hidden checks:** Statuses persist across drafts.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Keep source assumptions visible. | Earlier sample: Two tasks depend on one changed fact. Expected: Affected tasks show inherited impact. |

### S6 — Manage intended audiences (add)

**Turn-1 intent:** Manage intended audiences. Exercise the workflow with this concrete starting case: Fictitious team notes with access flags.

**Fixtures:** Fictitious team notes with access flags.

**Hidden checks:** Visible records follow approved audience.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Record follow-up questions. | Earlier sample: One open and one resolved question. Expected: Statuses persist across drafts. |

### S7 — Handle parallel edits (support)

**Turn-1 intent:** Handle parallel edits. Exercise the workflow with this concrete starting case: Two authors change separate commitments.

**Fixtures:** Two authors change separate commitments.

**Hidden checks:** Only intended fields merge.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Manage intended audiences. | Earlier sample: Fictitious team notes with access flags. Expected: Visible records follow approved audience. |

### S8 — Resolve a conflicting update (add)

**Turn-1 intent:** Resolve a conflicting update. Exercise the workflow with this concrete starting case: Two new values for one date.

**Fixtures:** Two new values for one date.

**Hidden checks:** Conflict retained until reviewed.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Handle parallel edits. | Earlier sample: Two authors change separate commitments. Expected: Only intended fields merge. |

### S9 — Version an evidence link (add)

**Turn-1 intent:** Version an evidence link. Exercise the workflow with this concrete starting case: A referenced artifact changed later.

**Fixtures:** A referenced artifact changed later.

**Hidden checks:** Prior read context still points to original revision.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Resolve a conflicting update. | Earlier sample: Two new values for one date. Expected: Conflict retained until reviewed. |

### S10 — Export a handoff comparison (add)

**Turn-1 intent:** Export a handoff comparison. Exercise the workflow with this concrete starting case: Two teams and known revision difference.

**Fixtures:** Two teams and known revision difference.

**Hidden checks:** Shared report reflects exact baseline per team.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Version an evidence link. | Earlier sample: A referenced artifact changed later. Expected: Prior read context still points to original revision. |

[Source idea](https://product-idea-shortlist.parichaymago.chatgpt.site/)
