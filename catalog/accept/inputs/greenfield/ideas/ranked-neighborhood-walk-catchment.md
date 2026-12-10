# ranked-neighborhood-walk-catchment — Neighborhood walk catchment

## Persona

Accessibility planning analyst who can test new behavior with saved examples and report what actually happened.

## Stack

- Language: Python
- Build: python3 -m compileall -q src
- Test: python3 -m unittest discover -s tests
- Marker: pyproject.toml
- Starter: a Python entry point and unittest smoke check. Serve only on loopback when needed. Test with local HTTP fixtures and deterministic document snapshots.

## Product thinking

My role is accessibility planning analyst. I need to choose a set of local services, compare real walking access under closure scenarios, and inspect which barriers exclude a block.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Load a synthetic path graph** (support) | Load a synthetic path graph. Exercise the workflow with this concrete starting case: Six nodes and two services. | All edges retain distances. | Six nodes and two services. | From observed results | None new |
| 2 | **Compute a walking catchment** (add) | Compute a walking catchment. Exercise the workflow with this concrete starting case: Known start and distance limit. | Reachable nodes match hand check. | Known start and distance limit. | See S2 | None new |
| 3 | **Apply crossing rules** (add) | Apply crossing rules. Exercise the workflow with this concrete starting case: One time-specific blocked crossing. | Route respects the chosen time. | One time-specific blocked crossing. | See S3 | None new |
| 4 | **Add accessibility constraints** (add) | Add accessibility constraints. Exercise the workflow with this concrete starting case: A stepped shortcut and longer ramp. | Accessible path uses only eligible segments. | A stepped shortcut and longer ramp. | See S4 | None new |
| 5 | **Compare facility changes** (add) | Compare facility changes. Exercise the workflow with this concrete starting case: Two service locations and same paths. | Affected block counts match reference. | Two service locations and same paths. | See S5 | None new |
| 6 | **Show why a block loses access** (add) | Show why a block loses access. Exercise the workflow with this concrete starting case: One isolated neighborhood. | Missing connection is explicitly named. | One isolated neighborhood. | See S6 | None new |
| 7 | **Model uncertain links** (add) | Model uncertain links. Exercise the workflow with this concrete starting case: Two potentially passable edges. | Possible and verified catchments differ. | Two potentially passable edges. | See S7 | None new |
| 8 | **Save neighborhood scenarios** (add) | Save neighborhood scenarios. Exercise the workflow with this concrete starting case: Two alternative closures. | Each reopens with its own graph edits. | Two alternative closures. | See S8 | None new |
| 9 | **Calculate population overlays** (add) | Calculate population overlays. Exercise the workflow with this concrete starting case: Synthetic block counts with shared borders. | Counts do not double count shared blocks. | Synthetic block counts with shared borders. | See S9 | None new |
| 10 | **Export a planning worksheet** (add) | Export a planning worksheet. Exercise the workflow with this concrete starting case: Selected map and known limitations. | Another run matches coverage and route. | Selected map and known limitations. | See S10 | None new |

## Session plans

### S1 — Load a synthetic path graph (support)

**Turn-1 intent:** Load a synthetic path graph. Exercise the workflow with this concrete starting case: Six nodes and two services.

**Fixtures:** Six nodes and two services.

**Hidden checks:** All edges retain distances.

### S2 — Compute a walking catchment (add)

**Turn-1 intent:** Compute a walking catchment. Exercise the workflow with this concrete starting case: Known start and distance limit.

**Fixtures:** Known start and distance limit.

**Hidden checks:** Reachable nodes match hand check.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Load a synthetic path graph. | Earlier sample: Six nodes and two services. Expected: All edges retain distances. |

### S3 — Apply crossing rules (add)

**Turn-1 intent:** Apply crossing rules. Exercise the workflow with this concrete starting case: One time-specific blocked crossing.

**Fixtures:** One time-specific blocked crossing.

**Hidden checks:** Route respects the chosen time.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Compute a walking catchment. | Earlier sample: Known start and distance limit. Expected: Reachable nodes match hand check. |

### S4 — Add accessibility constraints (add)

**Turn-1 intent:** Add accessibility constraints. Exercise the workflow with this concrete starting case: A stepped shortcut and longer ramp.

**Fixtures:** A stepped shortcut and longer ramp.

**Hidden checks:** Accessible path uses only eligible segments.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Apply crossing rules. | Earlier sample: One time-specific blocked crossing. Expected: Route respects the chosen time. |

### S5 — Compare facility changes (add)

**Turn-1 intent:** Compare facility changes. Exercise the workflow with this concrete starting case: Two service locations and same paths.

**Fixtures:** Two service locations and same paths.

**Hidden checks:** Affected block counts match reference.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Add accessibility constraints. | Earlier sample: A stepped shortcut and longer ramp. Expected: Accessible path uses only eligible segments. |

### S6 — Show why a block loses access (add)

**Turn-1 intent:** Show why a block loses access. Exercise the workflow with this concrete starting case: One isolated neighborhood.

**Fixtures:** One isolated neighborhood.

**Hidden checks:** Missing connection is explicitly named.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Compare facility changes. | Earlier sample: Two service locations and same paths. Expected: Affected block counts match reference. |

### S7 — Model uncertain links (add)

**Turn-1 intent:** Model uncertain links. Exercise the workflow with this concrete starting case: Two potentially passable edges.

**Fixtures:** Two potentially passable edges.

**Hidden checks:** Possible and verified catchments differ.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Show why a block loses access. | Earlier sample: One isolated neighborhood. Expected: Missing connection is explicitly named. |

### S8 — Save neighborhood scenarios (add)

**Turn-1 intent:** Save neighborhood scenarios. Exercise the workflow with this concrete starting case: Two alternative closures.

**Fixtures:** Two alternative closures.

**Hidden checks:** Each reopens with its own graph edits.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Model uncertain links. | Earlier sample: Two potentially passable edges. Expected: Possible and verified catchments differ. |

### S9 — Calculate population overlays (add)

**Turn-1 intent:** Calculate population overlays. Exercise the workflow with this concrete starting case: Synthetic block counts with shared borders.

**Fixtures:** Synthetic block counts with shared borders.

**Hidden checks:** Counts do not double count shared blocks.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Save neighborhood scenarios. | Earlier sample: Two alternative closures. Expected: Each reopens with its own graph edits. |

### S10 — Export a planning worksheet (add)

**Turn-1 intent:** Export a planning worksheet. Exercise the workflow with this concrete starting case: Selected map and known limitations.

**Fixtures:** Selected map and known limitations.

**Hidden checks:** Another run matches coverage and route.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Calculate population overlays. | Earlier sample: Synthetic block counts with shared borders. Expected: Counts do not double count shared blocks. |

[Source idea](https://product-idea-shortlist.parichaymago.chatgpt.site/)
