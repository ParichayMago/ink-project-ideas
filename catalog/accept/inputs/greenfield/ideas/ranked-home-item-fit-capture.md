# ranked-home-item-fit-capture — Home item fit capture

## Persona

Household organizer who can test new behavior with saved examples and report what actually happened.

## Stack

- Language: TypeScript / Node.js
- Build: node --check src/main.ts
- Test: node --test
- Marker: package.json
- Starter: a Node.js package with a TypeScript entry point and a node:test smoke check. Build the mobile workflow in a local, mobile-sized browser interface. Use scripted viewport and interaction fixtures within the offline harness.

## Product thinking

My role is household organizer. I need to measure a cramped space on-site, compare candidate items, and save which clearances prevent a safe fit.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Capture a room envelope** (add) | Capture a room envelope. Exercise the workflow with this concrete starting case: Measured recess with one corner obstruction. | Walls and obstruction appear at scale. | Measured recess with one corner obstruction. | From observed results | None new |
| 2 | **Add candidate item geometry** (add) | Add candidate item geometry. Exercise the workflow with this concrete starting case: Two product dimensions with units. | Both normalize to selected units. | Two product dimensions with units. | See S2 | None new |
| 3 | **Check static clearances** (add) | Check static clearances. Exercise the workflow with this concrete starting case: Item that fits nominal width exactly. | Required allowance shows the conflict. | Item that fits nominal width exactly. | See S3 | None new |
| 4 | **Account for rotation** (add) | Account for rotation. Exercise the workflow with this concrete starting case: A long item fitting only diagonally. | Only feasible orientation passes. | A long item fitting only diagonally. | See S4 | None new |
| 5 | **Check door passage** (add) | Check door passage. Exercise the workflow with this concrete starting case: Narrow approach and wider placement area. | Final fit and delivery path differ. | Narrow approach and wider placement area. | See S5 | None new |
| 6 | **Record measurement uncertainty** (add) | Record measurement uncertainty. Exercise the workflow with this concrete starting case: A dimension entered as a range. | Borderline fit remains uncertain. | A dimension entered as a range. | See S6 | None new |
| 7 | **Compare item configurations** (add) | Compare item configurations. Exercise the workflow with this concrete starting case: One removable leg and two orientations. | All accessory conditions are explicit. | One removable leg and two orientations. | See S7 | None new |
| 8 | **Retain photo landmarks** (add) | Retain photo landmarks. Exercise the workflow with this concrete starting case: Same space photographed after furniture moves. | Saved markers relink to measured region. | Same space photographed after furniture moves. | See S8 | None new |
| 9 | **Revise measurements offline** (add) | Revise measurements offline. Exercise the workflow with this concrete starting case: An edited diagonal with prior result. | Earlier estimate stays recoverable. | An edited diagonal with prior result. | See S9 | None new |
| 10 | **Share a checked fit summary** (add) | Share a checked fit summary. Exercise the workflow with this concrete starting case: Known and uncertain dimensions. | Second operator reproduces chosen clearance. | Known and uncertain dimensions. | See S10 | None new |

## Session plans

### S1 — Capture a room envelope (add)

**Turn-1 intent:** Capture a room envelope. Exercise the workflow with this concrete starting case: Measured recess with one corner obstruction.

**Fixtures:** Measured recess with one corner obstruction.

**Hidden checks:** Walls and obstruction appear at scale.

### S2 — Add candidate item geometry (add)

**Turn-1 intent:** Add candidate item geometry. Exercise the workflow with this concrete starting case: Two product dimensions with units.

**Fixtures:** Two product dimensions with units.

**Hidden checks:** Both normalize to selected units.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Capture a room envelope. | Earlier sample: Measured recess with one corner obstruction. Expected: Walls and obstruction appear at scale. |

### S3 — Check static clearances (add)

**Turn-1 intent:** Check static clearances. Exercise the workflow with this concrete starting case: Item that fits nominal width exactly.

**Fixtures:** Item that fits nominal width exactly.

**Hidden checks:** Required allowance shows the conflict.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Add candidate item geometry. | Earlier sample: Two product dimensions with units. Expected: Both normalize to selected units. |

### S4 — Account for rotation (add)

**Turn-1 intent:** Account for rotation. Exercise the workflow with this concrete starting case: A long item fitting only diagonally.

**Fixtures:** A long item fitting only diagonally.

**Hidden checks:** Only feasible orientation passes.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Check static clearances. | Earlier sample: Item that fits nominal width exactly. Expected: Required allowance shows the conflict. |

### S5 — Check door passage (add)

**Turn-1 intent:** Check door passage. Exercise the workflow with this concrete starting case: Narrow approach and wider placement area.

**Fixtures:** Narrow approach and wider placement area.

**Hidden checks:** Final fit and delivery path differ.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Account for rotation. | Earlier sample: A long item fitting only diagonally. Expected: Only feasible orientation passes. |

### S6 — Record measurement uncertainty (add)

**Turn-1 intent:** Record measurement uncertainty. Exercise the workflow with this concrete starting case: A dimension entered as a range.

**Fixtures:** A dimension entered as a range.

**Hidden checks:** Borderline fit remains uncertain.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Check door passage. | Earlier sample: Narrow approach and wider placement area. Expected: Final fit and delivery path differ. |

### S7 — Compare item configurations (add)

**Turn-1 intent:** Compare item configurations. Exercise the workflow with this concrete starting case: One removable leg and two orientations.

**Fixtures:** One removable leg and two orientations.

**Hidden checks:** All accessory conditions are explicit.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Record measurement uncertainty. | Earlier sample: A dimension entered as a range. Expected: Borderline fit remains uncertain. |

### S8 — Retain photo landmarks (add)

**Turn-1 intent:** Retain photo landmarks. Exercise the workflow with this concrete starting case: Same space photographed after furniture moves.

**Fixtures:** Same space photographed after furniture moves.

**Hidden checks:** Saved markers relink to measured region.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Compare item configurations. | Earlier sample: One removable leg and two orientations. Expected: All accessory conditions are explicit. |

### S9 — Revise measurements offline (add)

**Turn-1 intent:** Revise measurements offline. Exercise the workflow with this concrete starting case: An edited diagonal with prior result.

**Fixtures:** An edited diagonal with prior result.

**Hidden checks:** Earlier estimate stays recoverable.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Retain photo landmarks. | Earlier sample: Same space photographed after furniture moves. Expected: Saved markers relink to measured region. |

### S10 — Share a checked fit summary (add)

**Turn-1 intent:** Share a checked fit summary. Exercise the workflow with this concrete starting case: Known and uncertain dimensions.

**Fixtures:** Known and uncertain dimensions.

**Hidden checks:** Second operator reproduces chosen clearance.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Revise measurements offline. | Earlier sample: An edited diagonal with prior result. Expected: Earlier estimate stays recoverable. |

[Source idea](https://product-idea-shortlist.parichaymago.chatgpt.site/)
