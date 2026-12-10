# ranked-freight-clocks-that-disagree — Freight clocks that disagree

## Persona

Original puzzle designer who can test new behavior with saved examples and report what actually happened.

## Stack

- Language: Python
- Build: python3 -m compileall -q src
- Test: python3 -m unittest discover -s tests
- Marker: pyproject.toml
- Starter: a Python entry point and unittest smoke check. Use seeded input files and deterministic view snapshots in headless sessions. Stage a locally available desktop toolkit before GUI work.

## Product thinking

My role is original puzzle designer. I need to plan yard moves from three disagreeing clocks, reveal a timing conflict, and replay a successful schedule on an authored puzzle.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Create a small simulated rail yard** (add) | Create a small simulated rail yard. Exercise the workflow with this concrete starting case: Three tracks and two switches. | Movement respects connections. | Three tracks and two switches. | From observed results | None new |
| 2 | **Read distinct clock times** (support) | Read distinct clock times. Exercise the workflow with this concrete starting case: Three fictional clocks for same event. | Reports retain clock identities. | Three fictional clocks for same event. | See S2 | None new |
| 3 | **Anchor common events** (add) | Anchor common events. Exercise the workflow with this concrete starting case: Two shared markers. | Offsets match chosen scenario. | Two shared markers. | See S3 | None new |
| 4 | **Interpret clock drift** (add) | Interpret clock drift. Exercise the workflow with this concrete starting case: One clock drifts by known slope. | Reconstructed sequence stays consistent. | One clock drifts by known slope. | See S4 | None new |
| 5 | **Expose ambiguous order** (add) | Expose ambiguous order. Exercise the workflow with this concrete starting case: Two events with insufficient anchors. | Multiple orders remain possible. | Two events with insufficient anchors. | See S5 | None new |
| 6 | **Plan train movement** (add) | Plan train movement. Exercise the workflow with this concrete starting case: One required transfer under constraints. | No simulated resource conflict occurs. | One required transfer under constraints. | See S6 | None new |
| 7 | **Compare a failed route** (add) | Compare a failed route. Exercise the workflow with this concrete starting case: Train takes a timed conflict path. | Replay pinpoints first conflict event. | Train takes a timed conflict path. | See S7 | None new |
| 8 | **Invite alternative solutions** (add) | Invite alternative solutions. Exercise the workflow with this concrete starting case: Two valid timetables with same goal. | Both pass independent checker. | Two valid timetables with same goal. | See S8 | None new |
| 9 | **Author original levels** (add) | Author original levels. Exercise the workflow with this concrete starting case: New yard and edited clock assumptions. | Saved levels reload identically. | New yard and edited clock assumptions. | See S9 | None new |
| 10 | **Export scenarios and replays** (add) | Export scenarios and replays. Exercise the workflow with this concrete starting case: Known-success and known-failure runs. | Both reach expected outcomes. | Known-success and known-failure runs. | See S10 | None new |

## Session plans

### S1 — Create a small simulated rail yard (add)

**Turn-1 intent:** Create a small simulated rail yard. Exercise the workflow with this concrete starting case: Three tracks and two switches.

**Fixtures:** Three tracks and two switches.

**Hidden checks:** Movement respects connections.

### S2 — Read distinct clock times (support)

**Turn-1 intent:** Read distinct clock times. Exercise the workflow with this concrete starting case: Three fictional clocks for same event.

**Fixtures:** Three fictional clocks for same event.

**Hidden checks:** Reports retain clock identities.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Create a small simulated rail yard. | Earlier sample: Three tracks and two switches. Expected: Movement respects connections. |

### S3 — Anchor common events (add)

**Turn-1 intent:** Anchor common events. Exercise the workflow with this concrete starting case: Two shared markers.

**Fixtures:** Two shared markers.

**Hidden checks:** Offsets match chosen scenario.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Read distinct clock times. | Earlier sample: Three fictional clocks for same event. Expected: Reports retain clock identities. |

### S4 — Interpret clock drift (add)

**Turn-1 intent:** Interpret clock drift. Exercise the workflow with this concrete starting case: One clock drifts by known slope.

**Fixtures:** One clock drifts by known slope.

**Hidden checks:** Reconstructed sequence stays consistent.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Anchor common events. | Earlier sample: Two shared markers. Expected: Offsets match chosen scenario. |

### S5 — Expose ambiguous order (add)

**Turn-1 intent:** Expose ambiguous order. Exercise the workflow with this concrete starting case: Two events with insufficient anchors.

**Fixtures:** Two events with insufficient anchors.

**Hidden checks:** Multiple orders remain possible.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Interpret clock drift. | Earlier sample: One clock drifts by known slope. Expected: Reconstructed sequence stays consistent. |

### S6 — Plan train movement (add)

**Turn-1 intent:** Plan train movement. Exercise the workflow with this concrete starting case: One required transfer under constraints.

**Fixtures:** One required transfer under constraints.

**Hidden checks:** No simulated resource conflict occurs.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Expose ambiguous order. | Earlier sample: Two events with insufficient anchors. Expected: Multiple orders remain possible. |

### S7 — Compare a failed route (add)

**Turn-1 intent:** Compare a failed route. Exercise the workflow with this concrete starting case: Train takes a timed conflict path.

**Fixtures:** Train takes a timed conflict path.

**Hidden checks:** Replay pinpoints first conflict event.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Plan train movement. | Earlier sample: One required transfer under constraints. Expected: No simulated resource conflict occurs. |

### S8 — Invite alternative solutions (add)

**Turn-1 intent:** Invite alternative solutions. Exercise the workflow with this concrete starting case: Two valid timetables with same goal.

**Fixtures:** Two valid timetables with same goal.

**Hidden checks:** Both pass independent checker.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Compare a failed route. | Earlier sample: Train takes a timed conflict path. Expected: Replay pinpoints first conflict event. |

### S9 — Author original levels (add)

**Turn-1 intent:** Author original levels. Exercise the workflow with this concrete starting case: New yard and edited clock assumptions.

**Fixtures:** New yard and edited clock assumptions.

**Hidden checks:** Saved levels reload identically.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Invite alternative solutions. | Earlier sample: Two valid timetables with same goal. Expected: Both pass independent checker. |

### S10 — Export scenarios and replays (add)

**Turn-1 intent:** Export scenarios and replays. Exercise the workflow with this concrete starting case: Known-success and known-failure runs.

**Fixtures:** Known-success and known-failure runs.

**Hidden checks:** Both reach expected outcomes.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Author original levels. | Earlier sample: New yard and edited clock assumptions. Expected: Saved levels reload identically. |

[Source idea](https://product-idea-shortlist.parichaymago.chatgpt.site/)
