# ranked-release-dependency-simulator — Release dependency simulator

## Persona

Release coordinator who can test new behavior with saved examples and report what actually happened.

## Stack

- Language: Python
- Build: python3 -m compileall -q src
- Test: python3 -m unittest discover -s tests
- Marker: pyproject.toml
- Starter: a Python entry point and unittest smoke check. Serve only on loopback when needed. Test with local HTTP fixtures and deterministic document snapshots.

## Product thinking

My role is release coordinator. I need to plan a series of package releases, introduce a delayed prerequisite, then review which versions can still ship together.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Read package releases** (support) | Read package releases. Exercise the workflow with this concrete starting case: Four package manifests and two versions. | Version constraints are parsed. | Four package manifests and two versions. | From observed results | None new |
| 2 | **Build a publication graph** (add) | Build a publication graph. Exercise the workflow with this concrete starting case: One release with two prerequisites. | Both edges constrain order. | One release with two prerequisites. | See S2 | None new |
| 3 | **Check viable order** (add) | Check viable order. Exercise the workflow with this concrete starting case: A known valid sequence. | Every step's prerequisites pass. | A known valid sequence. | See S3 | None new |
| 4 | **Explain a blocked release** (add) | Explain a blocked release. Exercise the workflow with this concrete starting case: A delayed dependency and pinned date. | Report names the unmet requirement. | A delayed dependency and pinned date. | See S4 | None new |
| 5 | **Compare two version plans** (add) | Compare two version plans. Exercise the workflow with this concrete starting case: One package with alternative range. | Both admissible outcomes are shown. | One package with alternative range. | See S5 | None new |
| 6 | **Handle cycles** (support) | Handle cycles. Exercise the workflow with this concrete starting case: Two mutually blocked releases. | Cycle is reported with constraints. | Two mutually blocked releases. | See S6 | None new |
| 7 | **Model staged publication** (add) | Model staged publication. Exercise the workflow with this concrete starting case: Release approved but artifact missing. | Unavailable artifact blocks dependents. | Release approved but artifact missing. | See S7 | None new |
| 8 | **Retain planned scenarios** (add) | Retain planned scenarios. Exercise the workflow with this concrete starting case: One rescheduled release and rollback. | Old timeline reconstructs. | One rescheduled release and rollback. | See S8 | None new |
| 9 | **Scale candidate evaluation** (optimise) | Scale candidate evaluation. Exercise the workflow with this concrete starting case: Generated package set with conflicts. | Solver agrees with small reference cases. | Generated package set with conflicts. | See S9 | None new |
| 10 | **Export a release worksheet** (add) | Export a release worksheet. Exercise the workflow with this concrete starting case: One feasible and one rejected sequence. | Review includes exact prerequisites. | One feasible and one rejected sequence. | See S10 | None new |

## Session plans

### S1 — Read package releases (support)

**Turn-1 intent:** Read package releases. Exercise the workflow with this concrete starting case: Four package manifests and two versions.

**Fixtures:** Four package manifests and two versions.

**Hidden checks:** Version constraints are parsed.

### S2 — Build a publication graph (add)

**Turn-1 intent:** Build a publication graph. Exercise the workflow with this concrete starting case: One release with two prerequisites.

**Fixtures:** One release with two prerequisites.

**Hidden checks:** Both edges constrain order.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Read package releases. | Earlier sample: Four package manifests and two versions. Expected: Version constraints are parsed. |

### S3 — Check viable order (add)

**Turn-1 intent:** Check viable order. Exercise the workflow with this concrete starting case: A known valid sequence.

**Fixtures:** A known valid sequence.

**Hidden checks:** Every step's prerequisites pass.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Build a publication graph. | Earlier sample: One release with two prerequisites. Expected: Both edges constrain order. |

### S4 — Explain a blocked release (add)

**Turn-1 intent:** Explain a blocked release. Exercise the workflow with this concrete starting case: A delayed dependency and pinned date.

**Fixtures:** A delayed dependency and pinned date.

**Hidden checks:** Report names the unmet requirement.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Check viable order. | Earlier sample: A known valid sequence. Expected: Every step's prerequisites pass. |

### S5 — Compare two version plans (add)

**Turn-1 intent:** Compare two version plans. Exercise the workflow with this concrete starting case: One package with alternative range.

**Fixtures:** One package with alternative range.

**Hidden checks:** Both admissible outcomes are shown.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Explain a blocked release. | Earlier sample: A delayed dependency and pinned date. Expected: Report names the unmet requirement. |

### S6 — Handle cycles (support)

**Turn-1 intent:** Handle cycles. Exercise the workflow with this concrete starting case: Two mutually blocked releases.

**Fixtures:** Two mutually blocked releases.

**Hidden checks:** Cycle is reported with constraints.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Compare two version plans. | Earlier sample: One package with alternative range. Expected: Both admissible outcomes are shown. |

### S7 — Model staged publication (add)

**Turn-1 intent:** Model staged publication. Exercise the workflow with this concrete starting case: Release approved but artifact missing.

**Fixtures:** Release approved but artifact missing.

**Hidden checks:** Unavailable artifact blocks dependents.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Handle cycles. | Earlier sample: Two mutually blocked releases. Expected: Cycle is reported with constraints. |

### S8 — Retain planned scenarios (add)

**Turn-1 intent:** Retain planned scenarios. Exercise the workflow with this concrete starting case: One rescheduled release and rollback.

**Fixtures:** One rescheduled release and rollback.

**Hidden checks:** Old timeline reconstructs.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Model staged publication. | Earlier sample: Release approved but artifact missing. Expected: Unavailable artifact blocks dependents. |

### S9 — Scale candidate evaluation (optimise)

**Turn-1 intent:** Scale candidate evaluation. Exercise the workflow with this concrete starting case: Generated package set with conflicts.

**Fixtures:** Generated package set with conflicts.

**Hidden checks:** Solver agrees with small reference cases.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Retain planned scenarios. | Earlier sample: One rescheduled release and rollback. Expected: Old timeline reconstructs. |

### S10 — Export a release worksheet (add)

**Turn-1 intent:** Export a release worksheet. Exercise the workflow with this concrete starting case: One feasible and one rejected sequence.

**Fixtures:** One feasible and one rejected sequence.

**Hidden checks:** Review includes exact prerequisites.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Scale candidate evaluation. | Earlier sample: Generated package set with conflicts. Expected: Solver agrees with small reference cases. |

[Source idea](https://product-idea-shortlist.parichaymago.chatgpt.site/)
