# ranked-orbit-greenhouse-builder — Orbit greenhouse builder

## Persona

Simulation game designer who can test new behavior with saved examples and report what actually happened.

## Stack

- Language: Python
- Build: python3 -m compileall -q src
- Test: python3 -m unittest discover -s tests
- Marker: pyproject.toml
- Starter: a Python entry point and unittest smoke check. Use seeded input files and deterministic view snapshots in headless sessions. Stage a locally available desktop toolkit before GUI work.

## Product thinking

My role is simulation game designer. I need to move grow modules around an original orbital habitat, balance light and supply, and test the design under a new orbit.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Model an original ring habitat** (add) | Model an original ring habitat. Exercise the workflow with this concrete starting case: Six module sockets and fixed lighting. | Socket ids and adjacency are correct. | Six module sockets and fixed lighting. | From observed results | None new |
| 2 | **Place initial crop modules** (add) | Place initial crop modules. Exercise the workflow with this concrete starting case: Two module types with different demand. | Resource requirements follow placement. | Two module types with different demand. | See S2 | None new |
| 3 | **Simulate light cycles** (add) | Simulate light cycles. Exercise the workflow with this concrete starting case: Known sun angle and segment shadow. | Illumination matches teaching reference. | Known sun angle and segment shadow. | See S3 | None new |
| 4 | **Route water supply** (add) | Route water supply. Exercise the workflow with this concrete starting case: A delivery graph with one bottleneck. | Demand and flow balances reconcile. | A delivery graph with one bottleneck. | See S4 | None new |
| 5 | **Handle temporary module closure** (support) | Handle temporary module closure. Exercise the workflow with this concrete starting case: One disconnected route. | Affected plants show coverage loss. | One disconnected route. | See S5 | None new |
| 6 | **Compare greenhouse layouts** (add) | Compare greenhouse layouts. Exercise the workflow with this concrete starting case: Two viable configurations with equal cost. | Tradeoffs reflect authored goals. | Two viable configurations with equal cost. | See S6 | None new |
| 7 | **Change orbital setting** (add) | Change orbital setting. Exercise the workflow with this concrete starting case: Two synthetic illumination schedules. | Results use matching time frames. | Two synthetic illumination schedules. | See S7 | None new |
| 8 | **Preserve a saved design** (add) | Preserve a saved design. Exercise the workflow with this concrete starting case: Edited module across versions. | Earlier outcome remains reproducible. | Edited module across versions. | See S8 | None new |
| 9 | **Test scenario resilience** (add) | Test scenario resilience. Exercise the workflow with this concrete starting case: Seeded disruptions and fixed goal conditions. | Success conditions match input. | Seeded disruptions and fixed goal conditions. | See S9 | None new |
| 10 | **Export a playable challenge** (add) | Export a playable challenge. Exercise the workflow with this concrete starting case: Authored habitat and deterministic solution. | New player replay reaches required metrics. | Authored habitat and deterministic solution. | See S10 | None new |

## Session plans

### S1 — Model an original ring habitat (add)

**Turn-1 intent:** Model an original ring habitat. Exercise the workflow with this concrete starting case: Six module sockets and fixed lighting.

**Fixtures:** Six module sockets and fixed lighting.

**Hidden checks:** Socket ids and adjacency are correct.

### S2 — Place initial crop modules (add)

**Turn-1 intent:** Place initial crop modules. Exercise the workflow with this concrete starting case: Two module types with different demand.

**Fixtures:** Two module types with different demand.

**Hidden checks:** Resource requirements follow placement.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Model an original ring habitat. | Earlier sample: Six module sockets and fixed lighting. Expected: Socket ids and adjacency are correct. |

### S3 — Simulate light cycles (add)

**Turn-1 intent:** Simulate light cycles. Exercise the workflow with this concrete starting case: Known sun angle and segment shadow.

**Fixtures:** Known sun angle and segment shadow.

**Hidden checks:** Illumination matches teaching reference.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Place initial crop modules. | Earlier sample: Two module types with different demand. Expected: Resource requirements follow placement. |

### S4 — Route water supply (add)

**Turn-1 intent:** Route water supply. Exercise the workflow with this concrete starting case: A delivery graph with one bottleneck.

**Fixtures:** A delivery graph with one bottleneck.

**Hidden checks:** Demand and flow balances reconcile.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Simulate light cycles. | Earlier sample: Known sun angle and segment shadow. Expected: Illumination matches teaching reference. |

### S5 — Handle temporary module closure (support)

**Turn-1 intent:** Handle temporary module closure. Exercise the workflow with this concrete starting case: One disconnected route.

**Fixtures:** One disconnected route.

**Hidden checks:** Affected plants show coverage loss.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Route water supply. | Earlier sample: A delivery graph with one bottleneck. Expected: Demand and flow balances reconcile. |

### S6 — Compare greenhouse layouts (add)

**Turn-1 intent:** Compare greenhouse layouts. Exercise the workflow with this concrete starting case: Two viable configurations with equal cost.

**Fixtures:** Two viable configurations with equal cost.

**Hidden checks:** Tradeoffs reflect authored goals.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Handle temporary module closure. | Earlier sample: One disconnected route. Expected: Affected plants show coverage loss. |

### S7 — Change orbital setting (add)

**Turn-1 intent:** Change orbital setting. Exercise the workflow with this concrete starting case: Two synthetic illumination schedules.

**Fixtures:** Two synthetic illumination schedules.

**Hidden checks:** Results use matching time frames.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Compare greenhouse layouts. | Earlier sample: Two viable configurations with equal cost. Expected: Tradeoffs reflect authored goals. |

### S8 — Preserve a saved design (add)

**Turn-1 intent:** Preserve a saved design. Exercise the workflow with this concrete starting case: Edited module across versions.

**Fixtures:** Edited module across versions.

**Hidden checks:** Earlier outcome remains reproducible.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Change orbital setting. | Earlier sample: Two synthetic illumination schedules. Expected: Results use matching time frames. |

### S9 — Test scenario resilience (add)

**Turn-1 intent:** Test scenario resilience. Exercise the workflow with this concrete starting case: Seeded disruptions and fixed goal conditions.

**Fixtures:** Seeded disruptions and fixed goal conditions.

**Hidden checks:** Success conditions match input.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Preserve a saved design. | Earlier sample: Edited module across versions. Expected: Earlier outcome remains reproducible. |

### S10 — Export a playable challenge (add)

**Turn-1 intent:** Export a playable challenge. Exercise the workflow with this concrete starting case: Authored habitat and deterministic solution.

**Fixtures:** Authored habitat and deterministic solution.

**Hidden checks:** New player replay reaches required metrics.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Test scenario resilience. | Earlier sample: Seeded disruptions and fixed goal conditions. Expected: Success conditions match input. |

[Source idea](https://product-idea-shortlist.parichaymago.chatgpt.site/)
