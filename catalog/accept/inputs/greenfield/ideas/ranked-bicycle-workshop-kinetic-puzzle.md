# ranked-bicycle-workshop-kinetic-puzzle — Bicycle workshop kinetic puzzle

## Persona

Mechanical puzzle designer who can test new behavior with saved examples and report what actually happened.

## Stack

- Language: Python
- Build: python3 -m compileall -q src
- Test: python3 -m unittest discover -s tests
- Marker: pyproject.toml
- Starter: a Python entry point and unittest smoke check. Use seeded input files and deterministic view snapshots in headless sessions. Stage a locally available desktop toolkit before GUI work.

## Product thinking

My role is mechanical puzzle designer. I need to build a clockwork chain, adjust how actions pass through links, then share a challenge with a verified working solution.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Place original linkage parts** (add) | Place original linkage parts. Exercise the workflow with this concrete starting case: Three joints and anchored handle. | Geometry matches grid fixture. | Three joints and anchored handle. | From observed results | None new |
| 2 | **Simulate one movement** (add) | Simulate one movement. Exercise the workflow with this concrete starting case: Known crank rotation sequence. | Endpoint follows expected path. | Known crank rotation sequence. | See S2 | None new |
| 3 | **Transfer motion between links** (add) | Transfer motion between links. Exercise the workflow with this concrete starting case: Two connected parts with deliberate timing. | Action reaches intended target at correct interval. | Two connected parts with deliberate timing. | See S3 | None new |
| 4 | **Apply limits** (add) | Apply limits. Exercise the workflow with this concrete starting case: Joint hits a declared angle boundary. | Movement stops predictably. | Joint hits a declared angle boundary. | See S4 | None new |
| 5 | **Review a disconnected chain** (add) | Review a disconnected chain. Exercise the workflow with this concrete starting case: One part visually close but unattached. | Only attached pieces transmit motion. | One part visually close but unattached. | See S5 | None new |
| 6 | **Add an authored challenge** (add) | Add an authored challenge. Exercise the workflow with this concrete starting case: A target activated after controlled delay. | Winning state is checked exactly. | A target activated after controlled delay. | See S6 | None new |
| 7 | **Record a replay** (add) | Record a replay. Exercise the workflow with this concrete starting case: Fixed player moves and timings. | Second replay reaches identical state. | Fixed player moves and timings. | See S7 | None new |
| 8 | **Edit part geometry** (add) | Edit part geometry. Exercise the workflow with this concrete starting case: One replacement changes ratio. | Old saved puzzle retains part version. | One replacement changes ratio. | See S8 | None new |
| 9 | **Search a small solution set** (add) | Search a small solution set. Exercise the workflow with this concrete starting case: Minimal authored one-hinge puzzle. | Search finds known feasible solution. | Minimal authored one-hinge puzzle. | See S9 | None new |
| 10 | **Export an original challenge pack** (add) | Export an original challenge pack. Exercise the workflow with this concrete starting case: Three author-designed levels and replays. | Every supplied replay reaches intended target. | Three author-designed levels and replays. | See S10 | None new |

## Session plans

### S1 — Place original linkage parts (add)

**Turn-1 intent:** Place original linkage parts. Exercise the workflow with this concrete starting case: Three joints and anchored handle.

**Fixtures:** Three joints and anchored handle.

**Hidden checks:** Geometry matches grid fixture.

### S2 — Simulate one movement (add)

**Turn-1 intent:** Simulate one movement. Exercise the workflow with this concrete starting case: Known crank rotation sequence.

**Fixtures:** Known crank rotation sequence.

**Hidden checks:** Endpoint follows expected path.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Place original linkage parts. | Earlier sample: Three joints and anchored handle. Expected: Geometry matches grid fixture. |

### S3 — Transfer motion between links (add)

**Turn-1 intent:** Transfer motion between links. Exercise the workflow with this concrete starting case: Two connected parts with deliberate timing.

**Fixtures:** Two connected parts with deliberate timing.

**Hidden checks:** Action reaches intended target at correct interval.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Simulate one movement. | Earlier sample: Known crank rotation sequence. Expected: Endpoint follows expected path. |

### S4 — Apply limits (add)

**Turn-1 intent:** Apply limits. Exercise the workflow with this concrete starting case: Joint hits a declared angle boundary.

**Fixtures:** Joint hits a declared angle boundary.

**Hidden checks:** Movement stops predictably.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Transfer motion between links. | Earlier sample: Two connected parts with deliberate timing. Expected: Action reaches intended target at correct interval. |

### S5 — Review a disconnected chain (add)

**Turn-1 intent:** Review a disconnected chain. Exercise the workflow with this concrete starting case: One part visually close but unattached.

**Fixtures:** One part visually close but unattached.

**Hidden checks:** Only attached pieces transmit motion.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Apply limits. | Earlier sample: Joint hits a declared angle boundary. Expected: Movement stops predictably. |

### S6 — Add an authored challenge (add)

**Turn-1 intent:** Add an authored challenge. Exercise the workflow with this concrete starting case: A target activated after controlled delay.

**Fixtures:** A target activated after controlled delay.

**Hidden checks:** Winning state is checked exactly.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Review a disconnected chain. | Earlier sample: One part visually close but unattached. Expected: Only attached pieces transmit motion. |

### S7 — Record a replay (add)

**Turn-1 intent:** Record a replay. Exercise the workflow with this concrete starting case: Fixed player moves and timings.

**Fixtures:** Fixed player moves and timings.

**Hidden checks:** Second replay reaches identical state.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Add an authored challenge. | Earlier sample: A target activated after controlled delay. Expected: Winning state is checked exactly. |

### S8 — Edit part geometry (add)

**Turn-1 intent:** Edit part geometry. Exercise the workflow with this concrete starting case: One replacement changes ratio.

**Fixtures:** One replacement changes ratio.

**Hidden checks:** Old saved puzzle retains part version.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Record a replay. | Earlier sample: Fixed player moves and timings. Expected: Second replay reaches identical state. |

### S9 — Search a small solution set (add)

**Turn-1 intent:** Search a small solution set. Exercise the workflow with this concrete starting case: Minimal authored one-hinge puzzle.

**Fixtures:** Minimal authored one-hinge puzzle.

**Hidden checks:** Search finds known feasible solution.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Edit part geometry. | Earlier sample: One replacement changes ratio. Expected: Old saved puzzle retains part version. |

### S10 — Export an original challenge pack (add)

**Turn-1 intent:** Export an original challenge pack. Exercise the workflow with this concrete starting case: Three author-designed levels and replays.

**Fixtures:** Three author-designed levels and replays.

**Hidden checks:** Every supplied replay reaches intended target.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Search a small solution set. | Earlier sample: Minimal authored one-hinge puzzle. Expected: Search finds known feasible solution. |

[Source idea](https://product-idea-shortlist.parichaymago.chatgpt.site/)
