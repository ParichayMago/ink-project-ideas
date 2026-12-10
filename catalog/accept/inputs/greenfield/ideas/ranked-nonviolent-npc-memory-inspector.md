# ranked-nonviolent-npc-memory-inspector — Nonviolent NPC memory inspector

## Persona

Narrative game developer who can test new behavior with saved examples and report what actually happened.

## Stack

- Language: Python
- Build: python3 -m compileall -q src
- Test: python3 -m unittest discover -s tests
- Marker: pyproject.toml
- Starter: a Python entry point and unittest smoke check. Use seeded input files and deterministic view snapshots in headless sessions. Stage a locally available desktop toolkit before GUI work.

## Product thinking

My role is narrative game developer. I need to trace which events changed an original noncombat character's memory, revise the dialogue rule, and replay identical inputs.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Define fictional characters and facts** (add) | Define fictional characters and facts. Exercise the workflow with this concrete starting case: Three events and two characters. | Each event has stable author id. | Three events and two characters. | From observed results | None new |
| 2 | **Play an authored interaction** (add) | Play an authored interaction. Exercise the workflow with this concrete starting case: One character hears a specific fact. | Only that character gains memory. | One character hears a specific fact. | See S2 | None new |
| 3 | **Trace a dialogue choice** (add) | Trace a dialogue choice. Exercise the workflow with this concrete starting case: Two scripted responses with conditions. | Selected response cites the actual memory. | Two scripted responses with conditions. | See S3 | None new |
| 4 | **Compare forgetting rules** (add) | Compare forgetting rules. Exercise the workflow with this concrete starting case: Two virtual time windows. | Memory expires only at policy boundary. | Two virtual time windows. | See S4 | None new |
| 5 | **Review contradictory facts** (add) | Review contradictory facts. Exercise the workflow with this concrete starting case: Two witnesses provide different stories. | Both claims remain visible. | Two witnesses provide different stories. | See S5 | None new |
| 6 | **Inspect missing information** (add) | Inspect missing information. Exercise the workflow with this concrete starting case: Character sees an event but lacks identity. | Unknown is preserved. | Character sees an event but lacks identity. | See S6 | None new |
| 7 | **Replay an alternate branch** (add) | Replay an alternate branch. Exercise the workflow with this concrete starting case: Earlier changed encounter and same seed. | Changed memories follow alternate event. | Earlier changed encounter and same seed. | See S7 | None new |
| 8 | **Save in-progress interaction** (add) | Save in-progress interaction. Exercise the workflow with this concrete starting case: Pause before a scheduled conversation. | Resumed state matches uninterrupted replay. | Pause before a scheduled conversation. | See S8 | None new |
| 9 | **Scale a scripted scenario** (optimise) | Scale a scripted scenario. Exercise the workflow with this concrete starting case: Many original characters with separated memories. | Search does not leak cross-character detail. | Many original characters with separated memories. | See S9 | None new |
| 10 | **Export a narrative regression** (add) | Export a narrative regression. Exercise the workflow with this concrete starting case: Two original routes to different dialogue. | Independent runs match expected choices. | Two original routes to different dialogue. | See S10 | None new |

## Session plans

### S1 — Define fictional characters and facts (add)

**Turn-1 intent:** Define fictional characters and facts. Exercise the workflow with this concrete starting case: Three events and two characters.

**Fixtures:** Three events and two characters.

**Hidden checks:** Each event has stable author id.

### S2 — Play an authored interaction (add)

**Turn-1 intent:** Play an authored interaction. Exercise the workflow with this concrete starting case: One character hears a specific fact.

**Fixtures:** One character hears a specific fact.

**Hidden checks:** Only that character gains memory.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Define fictional characters and facts. | Earlier sample: Three events and two characters. Expected: Each event has stable author id. |

### S3 — Trace a dialogue choice (add)

**Turn-1 intent:** Trace a dialogue choice. Exercise the workflow with this concrete starting case: Two scripted responses with conditions.

**Fixtures:** Two scripted responses with conditions.

**Hidden checks:** Selected response cites the actual memory.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Play an authored interaction. | Earlier sample: One character hears a specific fact. Expected: Only that character gains memory. |

### S4 — Compare forgetting rules (add)

**Turn-1 intent:** Compare forgetting rules. Exercise the workflow with this concrete starting case: Two virtual time windows.

**Fixtures:** Two virtual time windows.

**Hidden checks:** Memory expires only at policy boundary.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Trace a dialogue choice. | Earlier sample: Two scripted responses with conditions. Expected: Selected response cites the actual memory. |

### S5 — Review contradictory facts (add)

**Turn-1 intent:** Review contradictory facts. Exercise the workflow with this concrete starting case: Two witnesses provide different stories.

**Fixtures:** Two witnesses provide different stories.

**Hidden checks:** Both claims remain visible.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Compare forgetting rules. | Earlier sample: Two virtual time windows. Expected: Memory expires only at policy boundary. |

### S6 — Inspect missing information (add)

**Turn-1 intent:** Inspect missing information. Exercise the workflow with this concrete starting case: Character sees an event but lacks identity.

**Fixtures:** Character sees an event but lacks identity.

**Hidden checks:** Unknown is preserved.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Review contradictory facts. | Earlier sample: Two witnesses provide different stories. Expected: Both claims remain visible. |

### S7 — Replay an alternate branch (add)

**Turn-1 intent:** Replay an alternate branch. Exercise the workflow with this concrete starting case: Earlier changed encounter and same seed.

**Fixtures:** Earlier changed encounter and same seed.

**Hidden checks:** Changed memories follow alternate event.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Inspect missing information. | Earlier sample: Character sees an event but lacks identity. Expected: Unknown is preserved. |

### S8 — Save in-progress interaction (add)

**Turn-1 intent:** Save in-progress interaction. Exercise the workflow with this concrete starting case: Pause before a scheduled conversation.

**Fixtures:** Pause before a scheduled conversation.

**Hidden checks:** Resumed state matches uninterrupted replay.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Replay an alternate branch. | Earlier sample: Earlier changed encounter and same seed. Expected: Changed memories follow alternate event. |

### S9 — Scale a scripted scenario (optimise)

**Turn-1 intent:** Scale a scripted scenario. Exercise the workflow with this concrete starting case: Many original characters with separated memories.

**Fixtures:** Many original characters with separated memories.

**Hidden checks:** Search does not leak cross-character detail.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Save in-progress interaction. | Earlier sample: Pause before a scheduled conversation. Expected: Resumed state matches uninterrupted replay. |

### S10 — Export a narrative regression (add)

**Turn-1 intent:** Export a narrative regression. Exercise the workflow with this concrete starting case: Two original routes to different dialogue.

**Fixtures:** Two original routes to different dialogue.

**Hidden checks:** Independent runs match expected choices.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Scale a scripted scenario. | Earlier sample: Many original characters with separated memories. Expected: Search does not leak cross-character detail. |

[Source idea](https://product-idea-shortlist.parichaymago.chatgpt.site/)
