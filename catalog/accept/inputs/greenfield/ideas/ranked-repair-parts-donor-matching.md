# ranked-repair-parts-donor-matching — Repair parts donor matching

## Persona

Repair workshop lead who can test new behavior with saved examples and report what actually happened.

## Stack

- Language: Python
- Build: python3 -m compileall -q src
- Test: python3 -m unittest discover -s tests
- Marker: pyproject.toml
- Starter: a Python entry point and unittest smoke check. Serve only on loopback when needed. Test with local HTTP fixtures and deterministic document snapshots.

## Product thinking

My role is repair workshop lead. I need to build a repair queue, review part donors by physical fit, and reserve compatible components without oversubscribing stock.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Inventory appliance parts** (add) | Inventory appliance parts. Exercise the workflow with this concrete starting case: Three donors and two failed units. | Components link to original appliance. | Three donors and two failed units. | From observed results | None new |
| 2 | **Record verified dimensions** (add) | Record verified dimensions. Exercise the workflow with this concrete starting case: Two identical names with different fit. | Items remain distinct. | Two identical names with different fit. | See S2 | None new |
| 3 | **Match interchangeable candidates** (add) | Match interchangeable candidates. Exercise the workflow with this concrete starting case: One exact match and one near fit. | Only the verified compatible part qualifies. | One exact match and one near fit. | See S3 | None new |
| 4 | **Track uncertain substitutions** (add) | Track uncertain substitutions. Exercise the workflow with this concrete starting case: A candidate missing mounting details. | Unverified alternative is explicitly marked. | A candidate missing mounting details. | See S4 | None new |
| 5 | **Reserve a donor component** (add) | Reserve a donor component. Exercise the workflow with this concrete starting case: Two jobs request one available part. | Stock is reserved once. | Two jobs request one available part. | See S5 | None new |
| 6 | **Review condition restrictions** (add) | Review condition restrictions. Exercise the workflow with this concrete starting case: Donor shows one unusable terminal. | Rejected part retains evidence. | Donor shows one unusable terminal. | See S6 | None new |
| 7 | **Handle repair priorities** (support) | Handle repair priorities. Exercise the workflow with this concrete starting case: One urgent job and a partial kit. | Assignment respects stock and configured rules. | One urgent job and a partial kit. | See S7 | None new |
| 8 | **Reverse a mistaken match** (add) | Reverse a mistaken match. Exercise the workflow with this concrete starting case: Wrong component booked but unused. | Reservation releases without history loss. | Wrong component booked but unused. | See S8 | None new |
| 9 | **Refresh stock after a repair** (add) | Refresh stock after a repair. Exercise the workflow with this concrete starting case: A returned usable component. | Remaining inventory updates correctly. | A returned usable component. | See S9 | None new |
| 10 | **Export a repair batch** (add) | Export a repair batch. Exercise the workflow with this concrete starting case: Selected donors and unresolved gaps. | Every proposed repair lists its part references. | Selected donors and unresolved gaps. | See S10 | None new |

## Session plans

### S1 — Inventory appliance parts (add)

**Turn-1 intent:** Inventory appliance parts. Exercise the workflow with this concrete starting case: Three donors and two failed units.

**Fixtures:** Three donors and two failed units.

**Hidden checks:** Components link to original appliance.

### S2 — Record verified dimensions (add)

**Turn-1 intent:** Record verified dimensions. Exercise the workflow with this concrete starting case: Two identical names with different fit.

**Fixtures:** Two identical names with different fit.

**Hidden checks:** Items remain distinct.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Inventory appliance parts. | Earlier sample: Three donors and two failed units. Expected: Components link to original appliance. |

### S3 — Match interchangeable candidates (add)

**Turn-1 intent:** Match interchangeable candidates. Exercise the workflow with this concrete starting case: One exact match and one near fit.

**Fixtures:** One exact match and one near fit.

**Hidden checks:** Only the verified compatible part qualifies.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Record verified dimensions. | Earlier sample: Two identical names with different fit. Expected: Items remain distinct. |

### S4 — Track uncertain substitutions (add)

**Turn-1 intent:** Track uncertain substitutions. Exercise the workflow with this concrete starting case: A candidate missing mounting details.

**Fixtures:** A candidate missing mounting details.

**Hidden checks:** Unverified alternative is explicitly marked.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Match interchangeable candidates. | Earlier sample: One exact match and one near fit. Expected: Only the verified compatible part qualifies. |

### S5 — Reserve a donor component (add)

**Turn-1 intent:** Reserve a donor component. Exercise the workflow with this concrete starting case: Two jobs request one available part.

**Fixtures:** Two jobs request one available part.

**Hidden checks:** Stock is reserved once.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Track uncertain substitutions. | Earlier sample: A candidate missing mounting details. Expected: Unverified alternative is explicitly marked. |

### S6 — Review condition restrictions (add)

**Turn-1 intent:** Review condition restrictions. Exercise the workflow with this concrete starting case: Donor shows one unusable terminal.

**Fixtures:** Donor shows one unusable terminal.

**Hidden checks:** Rejected part retains evidence.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Reserve a donor component. | Earlier sample: Two jobs request one available part. Expected: Stock is reserved once. |

### S7 — Handle repair priorities (support)

**Turn-1 intent:** Handle repair priorities. Exercise the workflow with this concrete starting case: One urgent job and a partial kit.

**Fixtures:** One urgent job and a partial kit.

**Hidden checks:** Assignment respects stock and configured rules.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Review condition restrictions. | Earlier sample: Donor shows one unusable terminal. Expected: Rejected part retains evidence. |

### S8 — Reverse a mistaken match (add)

**Turn-1 intent:** Reverse a mistaken match. Exercise the workflow with this concrete starting case: Wrong component booked but unused.

**Fixtures:** Wrong component booked but unused.

**Hidden checks:** Reservation releases without history loss.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Handle repair priorities. | Earlier sample: One urgent job and a partial kit. Expected: Assignment respects stock and configured rules. |

### S9 — Refresh stock after a repair (add)

**Turn-1 intent:** Refresh stock after a repair. Exercise the workflow with this concrete starting case: A returned usable component.

**Fixtures:** A returned usable component.

**Hidden checks:** Remaining inventory updates correctly.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Reverse a mistaken match. | Earlier sample: Wrong component booked but unused. Expected: Reservation releases without history loss. |

### S10 — Export a repair batch (add)

**Turn-1 intent:** Export a repair batch. Exercise the workflow with this concrete starting case: Selected donors and unresolved gaps.

**Fixtures:** Selected donors and unresolved gaps.

**Hidden checks:** Every proposed repair lists its part references.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Refresh stock after a repair. | Earlier sample: A returned usable component. Expected: Remaining inventory updates correctly. |

[Source idea](https://product-idea-shortlist.parichaymago.chatgpt.site/)
