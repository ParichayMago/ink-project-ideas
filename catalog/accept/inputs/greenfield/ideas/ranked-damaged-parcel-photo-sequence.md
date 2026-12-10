# ranked-damaged-parcel-photo-sequence — Damaged parcel photo sequence

## Persona

Claims coordinator who can test new behavior with saved examples and report what actually happened.

## Stack

- Language: TypeScript / Node.js
- Build: node --check src/main.ts
- Test: node --test
- Marker: package.json
- Starter: a Node.js package with a TypeScript entry point and a node:test smoke check. Build the mobile workflow in a local, mobile-sized browser interface. Use scripted viewport and interaction fixtures within the offline harness.

## Product thinking

My role is claims coordinator. I need to record parcel condition at handoffs, associate a dispute with the correct package state, and export the approved evidence.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Register a synthetic shipment** (add) | Register a synthetic shipment. Exercise the workflow with this concrete starting case: Two parcels sharing a consignment. | Evidence stays tied to physical parcel. | Two parcels sharing a consignment. | From observed results | None new |
| 2 | **Capture a handoff image** (add) | Capture a handoff image. Exercise the workflow with this concrete starting case: Mock labeled photos from two views. | View and handoff timestamp are preserved. | Mock labeled photos from two views. | See S2 | None new |
| 3 | **Compare before and after** (add) | Compare before and after. Exercise the workflow with this concrete starting case: A dent added at second checkpoint. | Difference is linked to correct transition. | A dent added at second checkpoint. | See S3 | None new |
| 4 | **Record disagreement** (add) | Record disagreement. Exercise the workflow with this concrete starting case: Two condition reports on one image. | Review displays both claims. | Two condition reports on one image. | See S4 | None new |
| 5 | **Check missing evidence** (add) | Check missing evidence. Exercise the workflow with this concrete starting case: Expected checkpoint without photo. | Missing differs from no damage. | Expected checkpoint without photo. | See S5 | None new |
| 6 | **Queue offline observations** (add) | Queue offline observations. Exercise the workflow with this concrete starting case: Three events collected without network. | Event order survives reconnection. | Three events collected without network. | See S6 | None new |
| 7 | **Redact unrelated details** (add) | Redact unrelated details. Exercise the workflow with this concrete starting case: Synthetic label with contact fields. | Only approved fields are exported. | Synthetic label with contact fields. | See S7 | None new |
| 8 | **Resolve a dispute** (add) | Resolve a dispute. Exercise the workflow with this concrete starting case: One accepted condition correction. | Earlier observations remain traceable. | One accepted condition correction. | See S8 | None new |
| 9 | **Import a late photo** (support) | Import a late photo. Exercise the workflow with this concrete starting case: Older checkpoint entered after review. | Timeline updates and marks previous conclusion stale. | Older checkpoint entered after review. | See S9 | None new |
| 10 | **Export a claims packet** (add) | Export a claims packet. Exercise the workflow with this concrete starting case: Approved images and one withheld item. | Evidence list matches provided files. | Approved images and one withheld item. | See S10 | None new |

## Session plans

### S1 — Register a synthetic shipment (add)

**Turn-1 intent:** Register a synthetic shipment. Exercise the workflow with this concrete starting case: Two parcels sharing a consignment.

**Fixtures:** Two parcels sharing a consignment.

**Hidden checks:** Evidence stays tied to physical parcel.

### S2 — Capture a handoff image (add)

**Turn-1 intent:** Capture a handoff image. Exercise the workflow with this concrete starting case: Mock labeled photos from two views.

**Fixtures:** Mock labeled photos from two views.

**Hidden checks:** View and handoff timestamp are preserved.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Register a synthetic shipment. | Earlier sample: Two parcels sharing a consignment. Expected: Evidence stays tied to physical parcel. |

### S3 — Compare before and after (add)

**Turn-1 intent:** Compare before and after. Exercise the workflow with this concrete starting case: A dent added at second checkpoint.

**Fixtures:** A dent added at second checkpoint.

**Hidden checks:** Difference is linked to correct transition.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Capture a handoff image. | Earlier sample: Mock labeled photos from two views. Expected: View and handoff timestamp are preserved. |

### S4 — Record disagreement (add)

**Turn-1 intent:** Record disagreement. Exercise the workflow with this concrete starting case: Two condition reports on one image.

**Fixtures:** Two condition reports on one image.

**Hidden checks:** Review displays both claims.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Compare before and after. | Earlier sample: A dent added at second checkpoint. Expected: Difference is linked to correct transition. |

### S5 — Check missing evidence (add)

**Turn-1 intent:** Check missing evidence. Exercise the workflow with this concrete starting case: Expected checkpoint without photo.

**Fixtures:** Expected checkpoint without photo.

**Hidden checks:** Missing differs from no damage.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Record disagreement. | Earlier sample: Two condition reports on one image. Expected: Review displays both claims. |

### S6 — Queue offline observations (add)

**Turn-1 intent:** Queue offline observations. Exercise the workflow with this concrete starting case: Three events collected without network.

**Fixtures:** Three events collected without network.

**Hidden checks:** Event order survives reconnection.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Check missing evidence. | Earlier sample: Expected checkpoint without photo. Expected: Missing differs from no damage. |

### S7 — Redact unrelated details (add)

**Turn-1 intent:** Redact unrelated details. Exercise the workflow with this concrete starting case: Synthetic label with contact fields.

**Fixtures:** Synthetic label with contact fields.

**Hidden checks:** Only approved fields are exported.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Queue offline observations. | Earlier sample: Three events collected without network. Expected: Event order survives reconnection. |

### S8 — Resolve a dispute (add)

**Turn-1 intent:** Resolve a dispute. Exercise the workflow with this concrete starting case: One accepted condition correction.

**Fixtures:** One accepted condition correction.

**Hidden checks:** Earlier observations remain traceable.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Redact unrelated details. | Earlier sample: Synthetic label with contact fields. Expected: Only approved fields are exported. |

### S9 — Import a late photo (support)

**Turn-1 intent:** Import a late photo. Exercise the workflow with this concrete starting case: Older checkpoint entered after review.

**Fixtures:** Older checkpoint entered after review.

**Hidden checks:** Timeline updates and marks previous conclusion stale.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Resolve a dispute. | Earlier sample: One accepted condition correction. Expected: Earlier observations remain traceable. |

### S10 — Export a claims packet (add)

**Turn-1 intent:** Export a claims packet. Exercise the workflow with this concrete starting case: Approved images and one withheld item.

**Fixtures:** Approved images and one withheld item.

**Hidden checks:** Evidence list matches provided files.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Import a late photo. | Earlier sample: Older checkpoint entered after review. Expected: Timeline updates and marks previous conclusion stale. |

[Source idea](https://product-idea-shortlist.parichaymago.chatgpt.site/)
