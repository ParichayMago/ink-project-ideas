# ranked-green-roof-runoff-counter — Green roof runoff counter

## Persona

Facilities sensor technician who can test new behavior with saved examples and report what actually happened.

## Stack

- Language: C
- Build: cmake -S . -B build && cmake --build build
- Test: ctest --test-dir build --output-on-failure
- Marker: CMakeLists.txt
- Starter: a CMake C executable and a CTest smoke check. Run against a virtual clock and synthetic device input on the host. Stage real hardware independently when needed.

## Product thinking

My role is facilities sensor technician. I need to calibrate a roof runoff sensor, compare captured rain events, and identify which recorded pulses come from overflow.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Read simulated pulse events** (support) | Read simulated pulse events. Exercise the workflow with this concrete starting case: Pulse train of known volume. | Accumulated volume matches reference. | Pulse train of known volume. | From observed results | None new |
| 2 | **Calibrate pulse-to-flow mapping** (add) | Calibrate pulse-to-flow mapping. Exercise the workflow with this concrete starting case: Two simulated calibration runs. | Coefficient and units are recorded. | Two simulated calibration runs. | See S2 | None new |
| 3 | **Detect pulse bounce** (reliability) | Detect pulse bounce. Exercise the workflow with this concrete starting case: Grouped extra pulses near a true event. | Only true pulses contribute. | Grouped extra pulses near a true event. | See S3 | None new |
| 4 | **Segment storm episodes** (add) | Segment storm episodes. Exercise the workflow with this concrete starting case: Two storms separated by a dry interval. | Events remain distinct. | Two storms separated by a dry interval. | See S4 | None new |
| 5 | **Distinguish overflow mode** (add) | Distinguish overflow mode. Exercise the workflow with this concrete starting case: A known overflow marker in one event. | Overflow volume is labeled separately. | A known overflow marker in one event. | See S5 | None new |
| 6 | **Track sensor resets** (add) | Track sensor resets. Exercise the workflow with this concrete starting case: Counter rolls abruptly mid-event. | Reset does not add false rainfall. | Counter rolls abruptly mid-event. | See S6 | None new |
| 7 | **Record missing intervals** (add) | Record missing intervals. Exercise the workflow with this concrete starting case: A simulated end-to-end connectivity gap. | Unknown runoff remains bounded visibly. | A simulated end-to-end connectivity gap. | See S7 | None new |
| 8 | **Compare two sensor revisions** (add) | Compare two sensor revisions. Exercise the workflow with this concrete starting case: Earlier calibration applied to shared trace. | Results cite their effective coefficients. | Earlier calibration applied to shared trace. | See S8 | None new |
| 9 | **Replay an interrupted capture** (add) | Replay an interrupted capture. Exercise the workflow with this concrete starting case: Virtual reboot after an event record. | Resumed log contains each event once. | Virtual reboot after an event record. | See S9 | None new |
| 10 | **Export an event summary** (add) | Export an event summary. Exercise the workflow with this concrete starting case: Storm, overflow, and coverage observations. | Second reader recomputes pulse totals. | Storm, overflow, and coverage observations. | See S10 | None new |

## Session plans

### S1 — Read simulated pulse events (support)

**Turn-1 intent:** Read simulated pulse events. Exercise the workflow with this concrete starting case: Pulse train of known volume.

**Fixtures:** Pulse train of known volume.

**Hidden checks:** Accumulated volume matches reference.

### S2 — Calibrate pulse-to-flow mapping (add)

**Turn-1 intent:** Calibrate pulse-to-flow mapping. Exercise the workflow with this concrete starting case: Two simulated calibration runs.

**Fixtures:** Two simulated calibration runs.

**Hidden checks:** Coefficient and units are recorded.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Read simulated pulse events. | Earlier sample: Pulse train of known volume. Expected: Accumulated volume matches reference. |

### S3 — Detect pulse bounce (reliability)

**Turn-1 intent:** Detect pulse bounce. Exercise the workflow with this concrete starting case: Grouped extra pulses near a true event.

**Fixtures:** Grouped extra pulses near a true event.

**Hidden checks:** Only true pulses contribute.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Calibrate pulse-to-flow mapping. | Earlier sample: Two simulated calibration runs. Expected: Coefficient and units are recorded. |

### S4 — Segment storm episodes (add)

**Turn-1 intent:** Segment storm episodes. Exercise the workflow with this concrete starting case: Two storms separated by a dry interval.

**Fixtures:** Two storms separated by a dry interval.

**Hidden checks:** Events remain distinct.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Detect pulse bounce. | Earlier sample: Grouped extra pulses near a true event. Expected: Only true pulses contribute. |

### S5 — Distinguish overflow mode (add)

**Turn-1 intent:** Distinguish overflow mode. Exercise the workflow with this concrete starting case: A known overflow marker in one event.

**Fixtures:** A known overflow marker in one event.

**Hidden checks:** Overflow volume is labeled separately.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Segment storm episodes. | Earlier sample: Two storms separated by a dry interval. Expected: Events remain distinct. |

### S6 — Track sensor resets (add)

**Turn-1 intent:** Track sensor resets. Exercise the workflow with this concrete starting case: Counter rolls abruptly mid-event.

**Fixtures:** Counter rolls abruptly mid-event.

**Hidden checks:** Reset does not add false rainfall.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Distinguish overflow mode. | Earlier sample: A known overflow marker in one event. Expected: Overflow volume is labeled separately. |

### S7 — Record missing intervals (add)

**Turn-1 intent:** Record missing intervals. Exercise the workflow with this concrete starting case: A simulated end-to-end connectivity gap.

**Fixtures:** A simulated end-to-end connectivity gap.

**Hidden checks:** Unknown runoff remains bounded visibly.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Track sensor resets. | Earlier sample: Counter rolls abruptly mid-event. Expected: Reset does not add false rainfall. |

### S8 — Compare two sensor revisions (add)

**Turn-1 intent:** Compare two sensor revisions. Exercise the workflow with this concrete starting case: Earlier calibration applied to shared trace.

**Fixtures:** Earlier calibration applied to shared trace.

**Hidden checks:** Results cite their effective coefficients.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Record missing intervals. | Earlier sample: A simulated end-to-end connectivity gap. Expected: Unknown runoff remains bounded visibly. |

### S9 — Replay an interrupted capture (add)

**Turn-1 intent:** Replay an interrupted capture. Exercise the workflow with this concrete starting case: Virtual reboot after an event record.

**Fixtures:** Virtual reboot after an event record.

**Hidden checks:** Resumed log contains each event once.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Compare two sensor revisions. | Earlier sample: Earlier calibration applied to shared trace. Expected: Results cite their effective coefficients. |

### S10 — Export an event summary (add)

**Turn-1 intent:** Export an event summary. Exercise the workflow with this concrete starting case: Storm, overflow, and coverage observations.

**Fixtures:** Storm, overflow, and coverage observations.

**Hidden checks:** Second reader recomputes pulse totals.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Replay an interrupted capture. | Earlier sample: Virtual reboot after an event record. Expected: Resumed log contains each event once. |

[Source idea](https://product-idea-shortlist.parichaymago.chatgpt.site/)
