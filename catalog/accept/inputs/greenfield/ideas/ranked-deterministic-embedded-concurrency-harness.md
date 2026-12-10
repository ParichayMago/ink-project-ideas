# ranked-deterministic-embedded-concurrency-harness — Deterministic embedded concurrency harness

## Persona

Firmware test engineer who can test new behavior with saved examples and report what actually happened.

## Stack

- Language: C++
- Build: cmake -S . -B build && cmake --build build
- Test: ctest --test-dir build --output-on-failure
- Marker: CMakeLists.txt
- Starter: a CMake C++ executable and a CTest smoke check. Prove the documented public calls using a deterministic local test harness.

## Product thinking

My role is firmware test engineer. I need to schedule an interrupt in a synthetic device run, replay an ordering-sensitive failure, and verify the corrected firmware state.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Read an event fixture** (support) | Read an event fixture. Exercise the workflow with this concrete starting case: Known interrupt and application tasks. | All event ids and ticks are preserved. | Known interrupt and application tasks. | From observed results | None new |
| 2 | **Run a virtual clock** (add) | Run a virtual clock. Exercise the workflow with this concrete starting case: Three deadlines and one queued write. | Schedule matches reference. | Three deadlines and one queued write. | See S2 | None new |
| 3 | **Inject interrupt interleavings** (add) | Inject interrupt interleavings. Exercise the workflow with this concrete starting case: Two simultaneous interrupts. | Tie ordering follows configured priorities. | Two simultaneous interrupts. | See S3 | None new |
| 4 | **Detect stale state access** (reliability) | Detect stale state access. Exercise the workflow with this concrete starting case: Synthetic race in read and update. | Trace points to first deviation. | Synthetic race in read and update. | See S4 | None new |
| 5 | **Replay a reset path** (add) | Replay a reset path. Exercise the workflow with this concrete starting case: Power cut after a staged write. | State follows documented commit boundary. | Power cut after a staged write. | See S5 | None new |
| 6 | **Vary scheduling policy** (add) | Vary scheduling policy. Exercise the workflow with this concrete starting case: Two priority schemes on same input. | Observed difference has a causal witness. | Two priority schemes on same input. | See S6 | None new |
| 7 | **Minimize failing events** (add) | Minimize failing events. Exercise the workflow with this concrete starting case: Five unrelated interrupts around a race. | Smaller sequence retains failure. | Five unrelated interrupts around a race. | See S7 | None new |
| 8 | **Test wraparound timestamps** (add) | Test wraparound timestamps. Exercise the workflow with this concrete starting case: Counter crosses maximum once. | Virtual time remains monotonic. | Counter crosses maximum once. | See S8 | None new |
| 9 | **Export replay data** (add) | Export replay data. Exercise the workflow with this concrete starting case: Accepted regression with fixture and trace. | Independent run produces same event digest. | Accepted regression with fixture and trace. | See S9 | None new |
| 10 | **Check schema evolution** (add) | Check schema evolution. Exercise the workflow with this concrete starting case: Older fixture missing priority default. | Compatibility yields predictable replay. | Older fixture missing priority default. | See S10 | None new |

## Session plans

### S1 — Read an event fixture (support)

**Turn-1 intent:** Read an event fixture. Exercise the workflow with this concrete starting case: Known interrupt and application tasks.

**Fixtures:** Known interrupt and application tasks.

**Hidden checks:** All event ids and ticks are preserved.

### S2 — Run a virtual clock (add)

**Turn-1 intent:** Run a virtual clock. Exercise the workflow with this concrete starting case: Three deadlines and one queued write.

**Fixtures:** Three deadlines and one queued write.

**Hidden checks:** Schedule matches reference.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Read an event fixture. | Earlier sample: Known interrupt and application tasks. Expected: All event ids and ticks are preserved. |

### S3 — Inject interrupt interleavings (add)

**Turn-1 intent:** Inject interrupt interleavings. Exercise the workflow with this concrete starting case: Two simultaneous interrupts.

**Fixtures:** Two simultaneous interrupts.

**Hidden checks:** Tie ordering follows configured priorities.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Run a virtual clock. | Earlier sample: Three deadlines and one queued write. Expected: Schedule matches reference. |

### S4 — Detect stale state access (reliability)

**Turn-1 intent:** Detect stale state access. Exercise the workflow with this concrete starting case: Synthetic race in read and update.

**Fixtures:** Synthetic race in read and update.

**Hidden checks:** Trace points to first deviation.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Inject interrupt interleavings. | Earlier sample: Two simultaneous interrupts. Expected: Tie ordering follows configured priorities. |

### S5 — Replay a reset path (add)

**Turn-1 intent:** Replay a reset path. Exercise the workflow with this concrete starting case: Power cut after a staged write.

**Fixtures:** Power cut after a staged write.

**Hidden checks:** State follows documented commit boundary.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Detect stale state access. | Earlier sample: Synthetic race in read and update. Expected: Trace points to first deviation. |

### S6 — Vary scheduling policy (add)

**Turn-1 intent:** Vary scheduling policy. Exercise the workflow with this concrete starting case: Two priority schemes on same input.

**Fixtures:** Two priority schemes on same input.

**Hidden checks:** Observed difference has a causal witness.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Replay a reset path. | Earlier sample: Power cut after a staged write. Expected: State follows documented commit boundary. |

### S7 — Minimize failing events (add)

**Turn-1 intent:** Minimize failing events. Exercise the workflow with this concrete starting case: Five unrelated interrupts around a race.

**Fixtures:** Five unrelated interrupts around a race.

**Hidden checks:** Smaller sequence retains failure.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Vary scheduling policy. | Earlier sample: Two priority schemes on same input. Expected: Observed difference has a causal witness. |

### S8 — Test wraparound timestamps (add)

**Turn-1 intent:** Test wraparound timestamps. Exercise the workflow with this concrete starting case: Counter crosses maximum once.

**Fixtures:** Counter crosses maximum once.

**Hidden checks:** Virtual time remains monotonic.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Minimize failing events. | Earlier sample: Five unrelated interrupts around a race. Expected: Smaller sequence retains failure. |

### S9 — Export replay data (add)

**Turn-1 intent:** Export replay data. Exercise the workflow with this concrete starting case: Accepted regression with fixture and trace.

**Fixtures:** Accepted regression with fixture and trace.

**Hidden checks:** Independent run produces same event digest.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Test wraparound timestamps. | Earlier sample: Counter crosses maximum once. Expected: Virtual time remains monotonic. |

### S10 — Check schema evolution (add)

**Turn-1 intent:** Check schema evolution. Exercise the workflow with this concrete starting case: Older fixture missing priority default.

**Fixtures:** Older fixture missing priority default.

**Hidden checks:** Compatibility yields predictable replay.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Export replay data. | Earlier sample: Accepted regression with fixture and trace. Expected: Independent run produces same event digest. |

[Source idea](https://product-idea-shortlist.parichaymago.chatgpt.site/)
