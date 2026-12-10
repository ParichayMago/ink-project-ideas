# ranked-visual-motion-aliasing-lab — Visual motion aliasing lab

## Persona

Motion graphics designer who can test new behavior with saved examples and report what actually happened.

## Stack

- Language: Python
- Build: python3 -m compileall -q src
- Test: python3 -m unittest discover -s tests
- Marker: pyproject.toml
- Starter: a Python entry point and unittest smoke check. Use seeded input files and deterministic view snapshots in headless sessions. Stage a locally available desktop toolkit before GUI work.

## Product thinking

My role is motion graphics designer. I need to run motion test renders at several frame rates and find the first rate that preserves intended motion landmarks.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Render an original periodic motion** (add) | Render an original periodic motion. Exercise the workflow with this concrete starting case: Rotating synthetic patterned wheel. | True feature positions match model. | Rotating synthetic patterned wheel. | From observed results | None new |
| 2 | **Sample at multiple rates** (add) | Sample at multiple rates. Exercise the workflow with this concrete starting case: Two matched timelines with different fps. | Frame times follow expected cadence. | Two matched timelines with different fps. | See S2 | None new |
| 3 | **Detect apparent reversal** (reliability) | Detect apparent reversal. Exercise the workflow with this concrete starting case: Known aliasing test pattern. | Reported perceived direction matches reference. | Known aliasing test pattern. | See S3 | None new |
| 4 | **Compare shutter assumptions** (add) | Compare shutter assumptions. Exercise the workflow with this concrete starting case: Two exposure windows and one speed. | Blur extent follows window duration. | Two exposure windows and one speed. | See S4 | None new |
| 5 | **Inspect dropped frame effects** (add) | Inspect dropped frame effects. Exercise the workflow with this concrete starting case: One missing sample in labeled sequence. | Missing frame is distinguished from replay hold. | One missing sample in labeled sequence. | See S5 | None new |
| 6 | **Attach motion landmarks** (add) | Attach motion landmarks. Exercise the workflow with this concrete starting case: Marked orientation in two animations. | Landmarks align at equivalent times. | Marked orientation in two animations. | See S6 | None new |
| 7 | **Fit a safe sampling choice** (add) | Fit a safe sampling choice. Exercise the workflow with this concrete starting case: One speed bracket and display limit. | Candidate preserves all chosen landmarks. | One speed bracket and display limit. | See S7 | None new |
| 8 | **Recover from changed duration** (reliability) | Recover from changed duration. Exercise the workflow with this concrete starting case: Updated original loop length. | Sample settings update consistently. | Updated original loop length. | See S8 | None new |
| 9 | **Compare real-time and offline renders** (add) | Compare real-time and offline renders. Exercise the workflow with this concrete starting case: Controlled playback clock and static render. | Differences are isolated to timing. | Controlled playback clock and static render. | See S9 | None new |
| 10 | **Package motion evidence** (add) | Package motion evidence. Exercise the workflow with this concrete starting case: Accepted render and source timeline. | Rerun reproduces the sampled sequence. | Accepted render and source timeline. | See S10 | None new |

## Session plans

### S1 — Render an original periodic motion (add)

**Turn-1 intent:** Render an original periodic motion. Exercise the workflow with this concrete starting case: Rotating synthetic patterned wheel.

**Fixtures:** Rotating synthetic patterned wheel.

**Hidden checks:** True feature positions match model.

### S2 — Sample at multiple rates (add)

**Turn-1 intent:** Sample at multiple rates. Exercise the workflow with this concrete starting case: Two matched timelines with different fps.

**Fixtures:** Two matched timelines with different fps.

**Hidden checks:** Frame times follow expected cadence.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Render an original periodic motion. | Earlier sample: Rotating synthetic patterned wheel. Expected: True feature positions match model. |

### S3 — Detect apparent reversal (reliability)

**Turn-1 intent:** Detect apparent reversal. Exercise the workflow with this concrete starting case: Known aliasing test pattern.

**Fixtures:** Known aliasing test pattern.

**Hidden checks:** Reported perceived direction matches reference.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Sample at multiple rates. | Earlier sample: Two matched timelines with different fps. Expected: Frame times follow expected cadence. |

### S4 — Compare shutter assumptions (add)

**Turn-1 intent:** Compare shutter assumptions. Exercise the workflow with this concrete starting case: Two exposure windows and one speed.

**Fixtures:** Two exposure windows and one speed.

**Hidden checks:** Blur extent follows window duration.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Detect apparent reversal. | Earlier sample: Known aliasing test pattern. Expected: Reported perceived direction matches reference. |

### S5 — Inspect dropped frame effects (add)

**Turn-1 intent:** Inspect dropped frame effects. Exercise the workflow with this concrete starting case: One missing sample in labeled sequence.

**Fixtures:** One missing sample in labeled sequence.

**Hidden checks:** Missing frame is distinguished from replay hold.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Compare shutter assumptions. | Earlier sample: Two exposure windows and one speed. Expected: Blur extent follows window duration. |

### S6 — Attach motion landmarks (add)

**Turn-1 intent:** Attach motion landmarks. Exercise the workflow with this concrete starting case: Marked orientation in two animations.

**Fixtures:** Marked orientation in two animations.

**Hidden checks:** Landmarks align at equivalent times.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Inspect dropped frame effects. | Earlier sample: One missing sample in labeled sequence. Expected: Missing frame is distinguished from replay hold. |

### S7 — Fit a safe sampling choice (add)

**Turn-1 intent:** Fit a safe sampling choice. Exercise the workflow with this concrete starting case: One speed bracket and display limit.

**Fixtures:** One speed bracket and display limit.

**Hidden checks:** Candidate preserves all chosen landmarks.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Attach motion landmarks. | Earlier sample: Marked orientation in two animations. Expected: Landmarks align at equivalent times. |

### S8 — Recover from changed duration (reliability)

**Turn-1 intent:** Recover from changed duration. Exercise the workflow with this concrete starting case: Updated original loop length.

**Fixtures:** Updated original loop length.

**Hidden checks:** Sample settings update consistently.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Fit a safe sampling choice. | Earlier sample: One speed bracket and display limit. Expected: Candidate preserves all chosen landmarks. |

### S9 — Compare real-time and offline renders (add)

**Turn-1 intent:** Compare real-time and offline renders. Exercise the workflow with this concrete starting case: Controlled playback clock and static render.

**Fixtures:** Controlled playback clock and static render.

**Hidden checks:** Differences are isolated to timing.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Recover from changed duration. | Earlier sample: Updated original loop length. Expected: Sample settings update consistently. |

### S10 — Package motion evidence (add)

**Turn-1 intent:** Package motion evidence. Exercise the workflow with this concrete starting case: Accepted render and source timeline.

**Fixtures:** Accepted render and source timeline.

**Hidden checks:** Rerun reproduces the sampled sequence.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Compare real-time and offline renders. | Earlier sample: Controlled playback clock and static render. Expected: Differences are isolated to timing. |

[Source idea](https://product-idea-shortlist.parichaymago.chatgpt.site/)
