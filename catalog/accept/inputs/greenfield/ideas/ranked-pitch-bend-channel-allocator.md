# ranked-pitch-bend-channel-allocator — Pitch bend channel allocator

## Persona

Music plugin developer who can test new behavior with saved examples and report what actually happened.

## Stack

- Language: TypeScript / Node.js
- Build: node --check src/main.ts
- Test: node --test
- Marker: package.json
- Starter: a Node.js package with a TypeScript entry point and a node:test smoke check. Run shared logic against recorded and synthetic host events. Stage integration with the real host when it is available.

## Product thinking

My role is music plugin developer. I need to run a changed score against MIDI note events, assign simultaneous bends, and see which note allocations cannot fit.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Read note and bend events** (support) | Read note and bend events. Exercise the workflow with this concrete starting case: Three notes with explicit ticks. | Samples preserve event timing. | Three notes with explicit ticks. | From observed results | None new |
| 2 | **Allocate distinct bends** (add) | Allocate distinct bends. Exercise the workflow with this concrete starting case: Two simultaneous unequal bends. | Incompatible notes use separate channels. | Two simultaneous unequal bends. | See S2 | None new |
| 3 | **Reuse equivalent channels** (add) | Reuse equivalent channels. Exercise the workflow with this concrete starting case: Overlapping notes with same bend. | Compatible notes share safely. | Overlapping notes with same bend. | See S3 | None new |
| 4 | **Handle limited capacity** (support) | Handle limited capacity. Exercise the workflow with this concrete starting case: More active bends than channels. | Conflict is explained at event tick. | More active bends than channels. | See S4 | None new |
| 5 | **Honor note-off lifetimes** (add) | Honor note-off lifetimes. Exercise the workflow with this concrete starting case: One sustained note and a new bend. | Active note is not reassigned prematurely. | One sustained note and a new bend. | See S5 | None new |
| 6 | **Review controller mode changes** (add) | Review controller mode changes. Exercise the workflow with this concrete starting case: A patch alters bend range. | Effective units change explicitly. | A patch alters bend range. | See S6 | None new |
| 7 | **Connect host adapter fixtures** (support) | Connect host adapter fixtures. Exercise the workflow with this concrete starting case: Mock callback with two processing blocks. | Output matches continuous rendering. | Mock callback with two processing blocks. | See S7 | None new |
| 8 | **Track user overrides** (add) | Track user overrides. Exercise the workflow with this concrete starting case: One pinned channel allocation. | Other assignments stay feasible. | One pinned channel allocation. | See S8 | None new |
| 9 | **Compare timing variations** (add) | Compare timing variations. Exercise the workflow with this concrete starting case: Same events in different chunk sizes. | Emission order is stable. | Same events in different chunk sizes. | See S9 | None new |
| 10 | **Export a routing regression** (add) | Export a routing regression. Exercise the workflow with this concrete starting case: Channel exhaustion and fallback choice. | Independent replay preserves mapping. | Channel exhaustion and fallback choice. | See S10 | None new |

## Session plans

### S1 — Read note and bend events (support)

**Turn-1 intent:** Read note and bend events. Exercise the workflow with this concrete starting case: Three notes with explicit ticks.

**Fixtures:** Three notes with explicit ticks.

**Hidden checks:** Samples preserve event timing.

### S2 — Allocate distinct bends (add)

**Turn-1 intent:** Allocate distinct bends. Exercise the workflow with this concrete starting case: Two simultaneous unequal bends.

**Fixtures:** Two simultaneous unequal bends.

**Hidden checks:** Incompatible notes use separate channels.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Read note and bend events. | Earlier sample: Three notes with explicit ticks. Expected: Samples preserve event timing. |

### S3 — Reuse equivalent channels (add)

**Turn-1 intent:** Reuse equivalent channels. Exercise the workflow with this concrete starting case: Overlapping notes with same bend.

**Fixtures:** Overlapping notes with same bend.

**Hidden checks:** Compatible notes share safely.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Allocate distinct bends. | Earlier sample: Two simultaneous unequal bends. Expected: Incompatible notes use separate channels. |

### S4 — Handle limited capacity (support)

**Turn-1 intent:** Handle limited capacity. Exercise the workflow with this concrete starting case: More active bends than channels.

**Fixtures:** More active bends than channels.

**Hidden checks:** Conflict is explained at event tick.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Reuse equivalent channels. | Earlier sample: Overlapping notes with same bend. Expected: Compatible notes share safely. |

### S5 — Honor note-off lifetimes (add)

**Turn-1 intent:** Honor note-off lifetimes. Exercise the workflow with this concrete starting case: One sustained note and a new bend.

**Fixtures:** One sustained note and a new bend.

**Hidden checks:** Active note is not reassigned prematurely.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Handle limited capacity. | Earlier sample: More active bends than channels. Expected: Conflict is explained at event tick. |

### S6 — Review controller mode changes (add)

**Turn-1 intent:** Review controller mode changes. Exercise the workflow with this concrete starting case: A patch alters bend range.

**Fixtures:** A patch alters bend range.

**Hidden checks:** Effective units change explicitly.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Honor note-off lifetimes. | Earlier sample: One sustained note and a new bend. Expected: Active note is not reassigned prematurely. |

### S7 — Connect host adapter fixtures (support)

**Turn-1 intent:** Connect host adapter fixtures. Exercise the workflow with this concrete starting case: Mock callback with two processing blocks.

**Fixtures:** Mock callback with two processing blocks.

**Hidden checks:** Output matches continuous rendering.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Review controller mode changes. | Earlier sample: A patch alters bend range. Expected: Effective units change explicitly. |

### S8 — Track user overrides (add)

**Turn-1 intent:** Track user overrides. Exercise the workflow with this concrete starting case: One pinned channel allocation.

**Fixtures:** One pinned channel allocation.

**Hidden checks:** Other assignments stay feasible.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Connect host adapter fixtures. | Earlier sample: Mock callback with two processing blocks. Expected: Output matches continuous rendering. |

### S9 — Compare timing variations (add)

**Turn-1 intent:** Compare timing variations. Exercise the workflow with this concrete starting case: Same events in different chunk sizes.

**Fixtures:** Same events in different chunk sizes.

**Hidden checks:** Emission order is stable.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Track user overrides. | Earlier sample: One pinned channel allocation. Expected: Other assignments stay feasible. |

### S10 — Export a routing regression (add)

**Turn-1 intent:** Export a routing regression. Exercise the workflow with this concrete starting case: Channel exhaustion and fallback choice.

**Fixtures:** Channel exhaustion and fallback choice.

**Hidden checks:** Independent replay preserves mapping.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Compare timing variations. | Earlier sample: Same events in different chunk sizes. Expected: Emission order is stable. |

[Source idea](https://product-idea-shortlist.parichaymago.chatgpt.site/)
