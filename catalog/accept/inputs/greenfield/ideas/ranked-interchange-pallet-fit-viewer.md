# ranked-interchange-pallet-fit-viewer — Interchange pallet fit viewer

## Persona

Warehouse loading planner who can test new behavior with saved examples and report what actually happened.

## Stack

- Language: Python
- Build: python3 -m compileall -q src
- Test: python3 -m unittest discover -s tests
- Marker: pyproject.toml
- Starter: a Python entry point and unittest smoke check. Use seeded input files and deterministic view snapshots in headless sessions. Stage a locally available desktop toolkit before GUI work.

## Product thinking

My role is warehouse loading planner. I need to check a pallet plan, alter the crate mix, and verify that all items fit while preserving access to earlier exits.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Load package dimensions** (support) | Load package dimensions. Exercise the workflow with this concrete starting case: Four crates and a pallet template. | Bounds reflect each crate's units. | Four crates and a pallet template. | From observed results | None new |
| 2 | **Place a first layer** (add) | Place a first layer. Exercise the workflow with this concrete starting case: Two complementary footprints. | Shapes stay in pallet limits. | Two complementary footprints. | See S2 | None new |
| 3 | **Check rotation restrictions** (add) | Check rotation restrictions. Exercise the workflow with this concrete starting case: One upright-only crate. | Forbidden orientations are flagged. | One upright-only crate. | See S3 | None new |
| 4 | **Account for assembly access** (add) | Account for assembly access. Exercise the workflow with this concrete starting case: Crate needed before a neighboring item. | Accessible placement is distinguishable. | Crate needed before a neighboring item. | See S4 | None new |
| 5 | **Stack by mass limits** (add) | Stack by mass limits. Exercise the workflow with this concrete starting case: Heavy and fragile boxes. | Fragile base receives no excessive load. | Heavy and fragile boxes. | See S5 | None new |
| 6 | **Verify center of mass** (add) | Verify center of mass. Exercise the workflow with this concrete starting case: Uneven weights and marked pallet axis. | Calculated position matches manual reference. | Uneven weights and marked pallet axis. | See S6 | None new |
| 7 | **Compare two loading plans** (add) | Compare two loading plans. Exercise the workflow with this concrete starting case: One capacity-first and one easy unloading. | Both expose their tradeoffs. | One capacity-first and one easy unloading. | See S7 | None new |
| 8 | **Detect ambiguous dimensions** (reliability) | Detect ambiguous dimensions. Exercise the workflow with this concrete starting case: Unknown outer packaging height. | Vertical result stays unresolved. | Unknown outer packaging height. | See S8 | None new |
| 9 | **Handle amended inventory** (support) | Handle amended inventory. Exercise the workflow with this concrete starting case: One substituted crate width. | Invalid stack is identified by component. | One substituted crate width. | See S9 | None new |
| 10 | **Export a reviewed stack plan** (add) | Export a reviewed stack plan. Exercise the workflow with this concrete starting case: Approved layer, positions, and unload order. | Second layout reconstructs exactly. | Approved layer, positions, and unload order. | See S10 | None new |

## Session plans

### S1 — Load package dimensions (support)

**Turn-1 intent:** Load package dimensions. Exercise the workflow with this concrete starting case: Four crates and a pallet template.

**Fixtures:** Four crates and a pallet template.

**Hidden checks:** Bounds reflect each crate's units.

### S2 — Place a first layer (add)

**Turn-1 intent:** Place a first layer. Exercise the workflow with this concrete starting case: Two complementary footprints.

**Fixtures:** Two complementary footprints.

**Hidden checks:** Shapes stay in pallet limits.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Load package dimensions. | Earlier sample: Four crates and a pallet template. Expected: Bounds reflect each crate's units. |

### S3 — Check rotation restrictions (add)

**Turn-1 intent:** Check rotation restrictions. Exercise the workflow with this concrete starting case: One upright-only crate.

**Fixtures:** One upright-only crate.

**Hidden checks:** Forbidden orientations are flagged.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Place a first layer. | Earlier sample: Two complementary footprints. Expected: Shapes stay in pallet limits. |

### S4 — Account for assembly access (add)

**Turn-1 intent:** Account for assembly access. Exercise the workflow with this concrete starting case: Crate needed before a neighboring item.

**Fixtures:** Crate needed before a neighboring item.

**Hidden checks:** Accessible placement is distinguishable.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Check rotation restrictions. | Earlier sample: One upright-only crate. Expected: Forbidden orientations are flagged. |

### S5 — Stack by mass limits (add)

**Turn-1 intent:** Stack by mass limits. Exercise the workflow with this concrete starting case: Heavy and fragile boxes.

**Fixtures:** Heavy and fragile boxes.

**Hidden checks:** Fragile base receives no excessive load.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Account for assembly access. | Earlier sample: Crate needed before a neighboring item. Expected: Accessible placement is distinguishable. |

### S6 — Verify center of mass (add)

**Turn-1 intent:** Verify center of mass. Exercise the workflow with this concrete starting case: Uneven weights and marked pallet axis.

**Fixtures:** Uneven weights and marked pallet axis.

**Hidden checks:** Calculated position matches manual reference.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Stack by mass limits. | Earlier sample: Heavy and fragile boxes. Expected: Fragile base receives no excessive load. |

### S7 — Compare two loading plans (add)

**Turn-1 intent:** Compare two loading plans. Exercise the workflow with this concrete starting case: One capacity-first and one easy unloading.

**Fixtures:** One capacity-first and one easy unloading.

**Hidden checks:** Both expose their tradeoffs.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Verify center of mass. | Earlier sample: Uneven weights and marked pallet axis. Expected: Calculated position matches manual reference. |

### S8 — Detect ambiguous dimensions (reliability)

**Turn-1 intent:** Detect ambiguous dimensions. Exercise the workflow with this concrete starting case: Unknown outer packaging height.

**Fixtures:** Unknown outer packaging height.

**Hidden checks:** Vertical result stays unresolved.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Compare two loading plans. | Earlier sample: One capacity-first and one easy unloading. Expected: Both expose their tradeoffs. |

### S9 — Handle amended inventory (support)

**Turn-1 intent:** Handle amended inventory. Exercise the workflow with this concrete starting case: One substituted crate width.

**Fixtures:** One substituted crate width.

**Hidden checks:** Invalid stack is identified by component.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Detect ambiguous dimensions. | Earlier sample: Unknown outer packaging height. Expected: Vertical result stays unresolved. |

### S10 — Export a reviewed stack plan (add)

**Turn-1 intent:** Export a reviewed stack plan. Exercise the workflow with this concrete starting case: Approved layer, positions, and unload order.

**Fixtures:** Approved layer, positions, and unload order.

**Hidden checks:** Second layout reconstructs exactly.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Handle amended inventory. | Earlier sample: One substituted crate width. Expected: Invalid stack is identified by component. |

[Source idea](https://product-idea-shortlist.parichaymago.chatgpt.site/)
