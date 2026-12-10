# ranked-sensor-channel-crosswalk-calibrator — Sensor channel crosswalk calibrator

## Persona

Test bench engineer who can test new behavior with saved examples and report what actually happened.

## Stack

- Language: C
- Build: cmake -S . -B build && cmake --build build
- Test: ctest --test-dir build --output-on-failure
- Marker: CMakeLists.txt
- Starter: a CMake C executable and a CTest smoke check. Run against a virtual clock and synthetic device input on the host. Stage real hardware independently when needed.

## Product thinking

My role is test bench engineer. I need to apply a labeled bench stimulus, confirm the correct channel receives it, and save calibration that catches a future swap.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Read a labeled stimulus schedule** (support) | Read a labeled stimulus schedule. Exercise the workflow with this concrete starting case: Two channels and fixed steps. | Time and channel labels are preserved. | Two channels and fixed steps. | From observed results | None new |
| 2 | **Match observed channels** (add) | Match observed channels. Exercise the workflow with this concrete starting case: Two inputs intentionally swapped. | Mapping correctly recovers the swap. | Two inputs intentionally swapped. | See S2 | None new |
| 3 | **Handle unresponsive sensors** (support) | Handle unresponsive sensors. Exercise the workflow with this concrete starting case: One channel produces no response. | It is marked unverified. | One channel produces no response. | See S3 | None new |
| 4 | **Apply calibration offsets** (add) | Apply calibration offsets. Exercise the workflow with this concrete starting case: Known bias and gain pairs. | Normal readings match references. | Known bias and gain pairs. | See S4 | None new |
| 5 | **Compare timed pulses** (add) | Compare timed pulses. Exercise the workflow with this concrete starting case: Stimuli overlap with a short delay. | Separation uses exact event timestamps. | Stimuli overlap with a short delay. | See S5 | None new |
| 6 | **Review ambiguous matches** (add) | Review ambiguous matches. Exercise the workflow with this concrete starting case: Two channels with identical signatures. | Both candidate mappings remain visible. | Two channels with identical signatures. | See S6 | None new |
| 7 | **Track multiple configurations** (add) | Track multiple configurations. Exercise the workflow with this concrete starting case: Two firmware fixtures with reversed order. | Each keeps its own channel mapping. | Two firmware fixtures with reversed order. | See S7 | None new |
| 8 | **Recheck an updated profile** (add) | Recheck an updated profile. Exercise the workflow with this concrete starting case: A renamed input with same identity. | Only affected records change. | A renamed input with same identity. | See S8 | None new |
| 9 | **Replay after a restart** (add) | Replay after a restart. Exercise the workflow with this concrete starting case: Interrupted capture while one stimulus runs. | Output records coverage without inventing values. | Interrupted capture while one stimulus runs. | See S9 | None new |
| 10 | **Export a calibration evidence set** (add) | Export a calibration evidence set. Exercise the workflow with this concrete starting case: Approved map and disputed channel. | Second reader reproduces matches. | Approved map and disputed channel. | See S10 | None new |

## Session plans

### S1 — Read a labeled stimulus schedule (support)

**Turn-1 intent:** Read a labeled stimulus schedule. Exercise the workflow with this concrete starting case: Two channels and fixed steps.

**Fixtures:** Two channels and fixed steps.

**Hidden checks:** Time and channel labels are preserved.

### S2 — Match observed channels (add)

**Turn-1 intent:** Match observed channels. Exercise the workflow with this concrete starting case: Two inputs intentionally swapped.

**Fixtures:** Two inputs intentionally swapped.

**Hidden checks:** Mapping correctly recovers the swap.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Read a labeled stimulus schedule. | Earlier sample: Two channels and fixed steps. Expected: Time and channel labels are preserved. |

### S3 — Handle unresponsive sensors (support)

**Turn-1 intent:** Handle unresponsive sensors. Exercise the workflow with this concrete starting case: One channel produces no response.

**Fixtures:** One channel produces no response.

**Hidden checks:** It is marked unverified.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Match observed channels. | Earlier sample: Two inputs intentionally swapped. Expected: Mapping correctly recovers the swap. |

### S4 — Apply calibration offsets (add)

**Turn-1 intent:** Apply calibration offsets. Exercise the workflow with this concrete starting case: Known bias and gain pairs.

**Fixtures:** Known bias and gain pairs.

**Hidden checks:** Normal readings match references.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Handle unresponsive sensors. | Earlier sample: One channel produces no response. Expected: It is marked unverified. |

### S5 — Compare timed pulses (add)

**Turn-1 intent:** Compare timed pulses. Exercise the workflow with this concrete starting case: Stimuli overlap with a short delay.

**Fixtures:** Stimuli overlap with a short delay.

**Hidden checks:** Separation uses exact event timestamps.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Apply calibration offsets. | Earlier sample: Known bias and gain pairs. Expected: Normal readings match references. |

### S6 — Review ambiguous matches (add)

**Turn-1 intent:** Review ambiguous matches. Exercise the workflow with this concrete starting case: Two channels with identical signatures.

**Fixtures:** Two channels with identical signatures.

**Hidden checks:** Both candidate mappings remain visible.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Compare timed pulses. | Earlier sample: Stimuli overlap with a short delay. Expected: Separation uses exact event timestamps. |

### S7 — Track multiple configurations (add)

**Turn-1 intent:** Track multiple configurations. Exercise the workflow with this concrete starting case: Two firmware fixtures with reversed order.

**Fixtures:** Two firmware fixtures with reversed order.

**Hidden checks:** Each keeps its own channel mapping.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Review ambiguous matches. | Earlier sample: Two channels with identical signatures. Expected: Both candidate mappings remain visible. |

### S8 — Recheck an updated profile (add)

**Turn-1 intent:** Recheck an updated profile. Exercise the workflow with this concrete starting case: A renamed input with same identity.

**Fixtures:** A renamed input with same identity.

**Hidden checks:** Only affected records change.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Track multiple configurations. | Earlier sample: Two firmware fixtures with reversed order. Expected: Each keeps its own channel mapping. |

### S9 — Replay after a restart (add)

**Turn-1 intent:** Replay after a restart. Exercise the workflow with this concrete starting case: Interrupted capture while one stimulus runs.

**Fixtures:** Interrupted capture while one stimulus runs.

**Hidden checks:** Output records coverage without inventing values.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Recheck an updated profile. | Earlier sample: A renamed input with same identity. Expected: Only affected records change. |

### S10 — Export a calibration evidence set (add)

**Turn-1 intent:** Export a calibration evidence set. Exercise the workflow with this concrete starting case: Approved map and disputed channel.

**Fixtures:** Approved map and disputed channel.

**Hidden checks:** Second reader reproduces matches.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Replay after a restart. | Earlier sample: Interrupted capture while one stimulus runs. Expected: Output records coverage without inventing values. |

[Source idea](https://product-idea-shortlist.parichaymago.chatgpt.site/)
