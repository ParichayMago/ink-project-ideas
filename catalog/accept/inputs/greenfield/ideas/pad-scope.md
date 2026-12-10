# pad-scope — Pad Scope

## Persona

Input-device QA tester

## Stack

- Language: Rust
- Build: cargo build --offline
- Test: cargo test --offline
- Marker: Cargo.toml
- Starter: Start with a Cargo binary with src/main.rs that prints the project name and a local smoke check.

## Product thinking

I inspect controller recordings offline and need to reproduce calibration problems from a small trace.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Read a short input trace** (add) | Turn raw control events into understandable axis and button states. | Load the synthetic source. Distinguish center jitter from the 0.75 excursion on the same scale. Final exercise: Interleave distinct traces under two device IDs and switch between them. Confirm states and labels stay separate. | Prepare a synthetic one-second event stream. Axis X starts at 0.00, fluctuates within ±0.03, reaches 0.75 and returns. Button A goes down at 200 ms and up at 350 ms. Add an unplug at 900 ms. | See S1 | None new |
| 2 | **Tune a response profile** (add) | Adjust dead zones while preserving a clear view of the original input. | Set a 0.05 central dead zone. Check ±0.03 yields zero processed movement while 0.75 still produces movement. Final exercise: Save two thresholds, switch twice, and verify both the stored settings and the processed values on the same samples. | Prepare a synthetic one-second event stream. Axis X starts at 0.00, fluctuates within ±0.03, reaches 0.75 and returns. Button A goes down at 200 ms and up at 350 ms. Add an unplug at 900 ms. | See S2 | None new |
| 3 | **Send a replay to a teammate** (add) | Package a minimal, deterministic reproduction of an input problem. | Export and load the trace in a fresh process with no device attached. Check button timing, axis extrema, and disconnect order. Final exercise: Truncate a copy inside the final record. Verify a clear error or partial-replay notice and that the original trace still plays completely. | Prepare a synthetic one-second event stream. Axis X starts at 0.00, fluctuates within ±0.03, reaches 0.75 and returns. Button A goes down at 200 ms and up at 350 ms. Add an unplug at 900 ms. | See S3 | None new |
| 4 | **Compare two controller profiles** (add) | Overlay raw and adjusted axis values for one trace. | View identifies where profiles diverge while raw values remain intact. | A sweep with known near-center noise and one clipped extreme. | From observed results | None new |
| 5 | **Read multiple device traces** (support) | Normalize event names without discarding original identifiers. | Normalized events align and original ids can still be inspected. | Two equivalent traces with different reported axis order. | From observed results | None new |
| 6 | **Review binding changes** (add) | Make mapping swaps explicit and detect conflicting bindings. | The conflict is visible and approved swaps replay deterministically. | Two profiles sharing a button assigned to two actions. | From observed results | None new |
| 7 | **Analyze latency under replay** (add) | Compare event time with processed event time using a virtual clock. | Reported processing offset equals the injected delay. | An injected four-millisecond queue delay in a synthetic replay. | From observed results | None new |
| 8 | **Diagnose lost or reordered events** (reliability) | Show sequence gaps and out-of-order input separately. | Each anomaly is named and retained in the original ordering. | A trace skipping event 12 and swapping 15 and 16. | From observed results | None new |
| 9 | **Shrink a long failing trace** (optimise) | Reduce a replay to input events that preserve the same observed failure. | Reduced replay reproduces the failure using fewer events. | A long fixture with one necessary axis motion and one button event. | From observed results | None new |
| 10 | **Handoff a device comparison** (add) | Package original trace metadata, chosen profiles and approved replay. | A teammate reproduces both observations from the saved files. | A two-controller case with one documented incompatibility. | From observed results | None new |

## Session plans

### S1 — Read a short input trace (add)

**Turn-1 intent:** Turn raw control events into understandable axis and button states.

**Fixtures:** Prepare a synthetic one-second event stream. Axis X starts at 0.00, fluctuates within ±0.03, reaches 0.75 and returns. Button A goes down at 200 ms and up at 350 ms. Add an unplug at 900 ms.

**Hidden checks:** Load the synthetic source. Distinguish center jitter from the 0.75 excursion on the same scale. Final exercise: Interleave distinct traces under two device IDs and switch between them. Confirm states and labels stay separate.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Once the stick is visible | Can I tell how long a quick tap lasted? | Inspect the A press and release. Their timestamps differ by 150 ms even if the view refreshes slowly. |
| After tracking button holds | If a controller disappears mid-press, I don’t want the screen showing a stuck button. | Replay an unplug during a held press. Confirm the device goes offline and its pressed state clears. |
| Once one device is readable | I sometimes have two identical pads connected. Help me follow just one. | Interleave distinct traces under two device IDs and switch between them. Confirm states and labels stay separate. |

### S2 — Tune a response profile (add)

**Turn-1 intent:** Adjust dead zones while preserving a clear view of the original input.

**Fixtures:** Prepare a synthetic one-second event stream. Axis X starts at 0.00, fluctuates within ±0.03, reaches 0.75 and returns. Button A goes down at 200 ms and up at 350 ms. Add an unplug at 900 ms.

**Hidden checks:** Set a 0.05 central dead zone. Check ±0.03 yields zero processed movement while 0.75 still produces movement. Final exercise: Save two thresholds, switch twice, and verify both the stored settings and the processed values on the same samples.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| When the jitter disappears | I want to see what the filter threw away at the same instant. | Pause on a jitter sample and compare raw and processed numbers with its fixture timestamp. |
| After comparing the center | I’d like a gentle way out of the dead zone. A sudden jump feels wrong. | Feed 0.049, 0.050, 0.051 and 0.060. Inspect continuity at the threshold, monotonicity above it, and the negative equivalents. |
| When the response feels right | Can I try a second profile and come back to this one? | Save two thresholds, switch twice, and verify both the stored settings and the processed values on the same samples. |

### S3 — Send a replay to a teammate (add)

**Turn-1 intent:** Package a minimal, deterministic reproduction of an input problem.

**Fixtures:** Prepare a synthetic one-second event stream. Axis X starts at 0.00, fluctuates within ±0.03, reaches 0.75 and returns. Button A goes down at 200 ms and up at 350 ms. Add an unplug at 900 ms.

**Hidden checks:** Export and load the trace in a fresh process with no device attached. Check button timing, axis extrema, and disconnect order. Final exercise: Truncate a copy inside the final record. Verify a clear error or partial-replay notice and that the original trace still plays completely.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After replay works | Trim the boring lead-in, but keep the state at the cut. | Trim from 250 ms, while A is held. Verify replay starts pressed and releases 100 ms later. |
| Once trimming works | Slow this down enough to show the glitch without changing the recorded timings. | Replay at half speed. Check the 100 ms source interval remains labeled 100 ms and takes roughly twice as long to play. |
| Before sending | If a trace is cut off during transfer, I need to know where it stopped. | Truncate a copy inside the final record. Verify a clear error or partial-replay notice and that the original trace still plays completely. |

### S4 — Compare two controller profiles (add)

**Turn-1 intent:** Overlay raw and adjusted axis values for one trace.

**Fixtures:** A sweep with known near-center noise and one clipped extreme.

**Hidden checks:** View identifies where profiles diverge while raw values remain intact.

### S5 — Read multiple device traces (support)

**Turn-1 intent:** Normalize event names without discarding original identifiers.

**Fixtures:** Two equivalent traces with different reported axis order.

**Hidden checks:** Normalized events align and original ids can still be inspected.

### S6 — Review binding changes (add)

**Turn-1 intent:** Make mapping swaps explicit and detect conflicting bindings.

**Fixtures:** Two profiles sharing a button assigned to two actions.

**Hidden checks:** The conflict is visible and approved swaps replay deterministically.

### S7 — Analyze latency under replay (add)

**Turn-1 intent:** Compare event time with processed event time using a virtual clock.

**Fixtures:** An injected four-millisecond queue delay in a synthetic replay.

**Hidden checks:** Reported processing offset equals the injected delay.

### S8 — Diagnose lost or reordered events (reliability)

**Turn-1 intent:** Show sequence gaps and out-of-order input separately.

**Fixtures:** A trace skipping event 12 and swapping 15 and 16.

**Hidden checks:** Each anomaly is named and retained in the original ordering.

### S9 — Shrink a long failing trace (optimise)

**Turn-1 intent:** Reduce a replay to input events that preserve the same observed failure.

**Fixtures:** A long fixture with one necessary axis motion and one button event.

**Hidden checks:** Reduced replay reproduces the failure using fewer events.

### S10 — Handoff a device comparison (add)

**Turn-1 intent:** Package original trace metadata, chosen profiles and approved replay.

**Fixtures:** A two-controller case with one documented incompatibility.

**Hidden checks:** A teammate reproduces both observations from the saved files.

[Source idea](https://github.com/ParichayMago/ink-project-ideas/blob/main/ideas/pad-scope.md)
