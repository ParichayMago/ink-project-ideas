# ranked-stock-reservation-simulator — Stock reservation simulator

## Persona

Commerce systems engineer who can test new behavior with saved examples and report what actually happened.

## Stack

- Language: Python
- Build: python3 -m compileall -q src
- Test: python3 -m unittest discover -s tests
- Marker: pyproject.toml
- Starter: a Python entry point and unittest smoke check. Prove the documented public calls using a deterministic local test harness.

## Product thinking

My role is commerce systems engineer. I need to replay a store reservation policy on synthetic customer events, then inspect cancellations or partial holds that make it fail.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Record received units** (add) | Record received units. Exercise the workflow with this concrete starting case: Two SKUs with test quantities. | Available units match receipt totals. | Two SKUs with test quantities. | From observed results | None new |
| 2 | **Create reservations** (add) | Create reservations. Exercise the workflow with this concrete starting case: Two carts competing for stock. | Overselling is rejected. | Two carts competing for stock. | See S2 | None new |
| 3 | **Expire a hold** (add) | Expire a hold. Exercise the workflow with this concrete starting case: Virtual clock crosses one deadline. | Expired stock becomes available once. | Virtual clock crosses one deadline. | See S3 | None new |
| 4 | **Handle partial fulfillment** (support) | Handle partial fulfillment. Exercise the workflow with this concrete starting case: Three units reserved and two shipped. | Remaining hold is preserved correctly. | Three units reserved and two shipped. | See S4 | None new |
| 5 | **Model late payment** (add) | Model late payment. Exercise the workflow with this concrete starting case: Payment event arrives after hold expiry. | Outcome follows stored policy. | Payment event arrives after hold expiry. | See S5 | None new |
| 6 | **Compare reservation strategies** (add) | Compare reservation strategies. Exercise the workflow with this concrete starting case: Identical orders under two policies. | Availability and rejected orders are comparable. | Identical orders under two policies. | See S6 | None new |
| 7 | **Inject event retries** (add) | Inject event retries. Exercise the workflow with this concrete starting case: Duplicate order and cancellation events. | Idempotency preserves stock counts. | Duplicate order and cancellation events. | See S7 | None new |
| 8 | **Simulate demand spikes** (add) | Simulate demand spikes. Exercise the workflow with this concrete starting case: Seeded queue with replenishment lag. | Conservation holds at each event. | Seeded queue with replenishment lag. | See S8 | None new |
| 9 | **Version policy and replay** (add) | Version policy and replay. Exercise the workflow with this concrete starting case: Old and new hold durations. | Each historical output uses its own policy. | Old and new hold durations. | See S9 | None new |
| 10 | **Export a regression scenario** (add) | Export a regression scenario. Exercise the workflow with this concrete starting case: Minimal partial-hold failure. | Replay captures stock and order state. | Minimal partial-hold failure. | See S10 | None new |

## Session plans

### S1 — Record received units (add)

**Turn-1 intent:** Record received units. Exercise the workflow with this concrete starting case: Two SKUs with test quantities.

**Fixtures:** Two SKUs with test quantities.

**Hidden checks:** Available units match receipt totals.

### S2 — Create reservations (add)

**Turn-1 intent:** Create reservations. Exercise the workflow with this concrete starting case: Two carts competing for stock.

**Fixtures:** Two carts competing for stock.

**Hidden checks:** Overselling is rejected.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Record received units. | Earlier sample: Two SKUs with test quantities. Expected: Available units match receipt totals. |

### S3 — Expire a hold (add)

**Turn-1 intent:** Expire a hold. Exercise the workflow with this concrete starting case: Virtual clock crosses one deadline.

**Fixtures:** Virtual clock crosses one deadline.

**Hidden checks:** Expired stock becomes available once.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Create reservations. | Earlier sample: Two carts competing for stock. Expected: Overselling is rejected. |

### S4 — Handle partial fulfillment (support)

**Turn-1 intent:** Handle partial fulfillment. Exercise the workflow with this concrete starting case: Three units reserved and two shipped.

**Fixtures:** Three units reserved and two shipped.

**Hidden checks:** Remaining hold is preserved correctly.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Expire a hold. | Earlier sample: Virtual clock crosses one deadline. Expected: Expired stock becomes available once. |

### S5 — Model late payment (add)

**Turn-1 intent:** Model late payment. Exercise the workflow with this concrete starting case: Payment event arrives after hold expiry.

**Fixtures:** Payment event arrives after hold expiry.

**Hidden checks:** Outcome follows stored policy.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Handle partial fulfillment. | Earlier sample: Three units reserved and two shipped. Expected: Remaining hold is preserved correctly. |

### S6 — Compare reservation strategies (add)

**Turn-1 intent:** Compare reservation strategies. Exercise the workflow with this concrete starting case: Identical orders under two policies.

**Fixtures:** Identical orders under two policies.

**Hidden checks:** Availability and rejected orders are comparable.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Model late payment. | Earlier sample: Payment event arrives after hold expiry. Expected: Outcome follows stored policy. |

### S7 — Inject event retries (add)

**Turn-1 intent:** Inject event retries. Exercise the workflow with this concrete starting case: Duplicate order and cancellation events.

**Fixtures:** Duplicate order and cancellation events.

**Hidden checks:** Idempotency preserves stock counts.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Compare reservation strategies. | Earlier sample: Identical orders under two policies. Expected: Availability and rejected orders are comparable. |

### S8 — Simulate demand spikes (add)

**Turn-1 intent:** Simulate demand spikes. Exercise the workflow with this concrete starting case: Seeded queue with replenishment lag.

**Fixtures:** Seeded queue with replenishment lag.

**Hidden checks:** Conservation holds at each event.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Inject event retries. | Earlier sample: Duplicate order and cancellation events. Expected: Idempotency preserves stock counts. |

### S9 — Version policy and replay (add)

**Turn-1 intent:** Version policy and replay. Exercise the workflow with this concrete starting case: Old and new hold durations.

**Fixtures:** Old and new hold durations.

**Hidden checks:** Each historical output uses its own policy.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Simulate demand spikes. | Earlier sample: Seeded queue with replenishment lag. Expected: Conservation holds at each event. |

### S10 — Export a regression scenario (add)

**Turn-1 intent:** Export a regression scenario. Exercise the workflow with this concrete starting case: Minimal partial-hold failure.

**Fixtures:** Minimal partial-hold failure.

**Hidden checks:** Replay captures stock and order state.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Version policy and replay. | Earlier sample: Old and new hold durations. Expected: Each historical output uses its own policy. |

[Source idea](https://product-idea-shortlist.parichaymago.chatgpt.site/)
