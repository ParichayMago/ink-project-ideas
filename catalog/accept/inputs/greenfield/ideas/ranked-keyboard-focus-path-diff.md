# ranked-keyboard-focus-path-diff — Keyboard focus path diff

## Persona

Accessibility QA engineer who can test new behavior with saved examples and report what actually happened.

## Stack

- Language: TypeScript / Node.js
- Build: node --check src/main.ts
- Test: node --test
- Marker: package.json
- Starter: a Node.js package with a TypeScript entry point and a node:test smoke check. Run shared logic against recorded and synthetic host events. Stage integration with the real host when it is available.

## Product thinking

My role is accessibility qa engineer. I need to check keyboard focus before and after a design edit, inspect the first misplaced control, then rerun the same navigation test.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Read a mock UI focus snapshot** (support) | Read a mock UI focus snapshot. Exercise the workflow with this concrete starting case: Six controls with expected order. | Focus sequence matches fixture. | Six controls with expected order. | From observed results | None new |
| 2 | **Record keyboard actions** (add) | Record keyboard actions. Exercise the workflow with this concrete starting case: Tab and reverse tab. | Navigation respects visibility and disablement. | Tab and reverse tab. | See S2 | None new |
| 3 | **Compare two layout revisions** (add) | Compare two layout revisions. Exercise the workflow with this concrete starting case: One control moved before submit. | Diff identifies first divergence. | One control moved before submit. | See S3 | None new |
| 4 | **Keep matching control ids** (add) | Keep matching control ids. Exercise the workflow with this concrete starting case: Renamed label with stable identity. | Unmodified path stays equivalent. | Renamed label with stable identity. | See S4 | None new |
| 5 | **Check dialog loops** (add) | Check dialog loops. Exercise the workflow with this concrete starting case: Modal trap and escape path. | Focus returns to opener. | Modal trap and escape path. | See S5 | None new |
| 6 | **Handle hidden controls** (support) | Handle hidden controls. Exercise the workflow with this concrete starting case: One control hidden between events. | Only reachable controls appear. | One control hidden between events. | See S6 | None new |
| 7 | **Compare physical input modes** (add) | Compare physical input modes. Exercise the workflow with this concrete starting case: Two fixture transcripts. | Each gets separate navigation evidence. | Two fixture transcripts. | See S7 | None new |
| 8 | **Verify host adapter mocks** (add) | Verify host adapter mocks. Exercise the workflow with this concrete starting case: Plugin events with specified structure. | Run reproduces path in reference host order. | Plugin events with specified structure. | See S8 | None new |
| 9 | **Update a regression case** (add) | Update a regression case. Exercise the workflow with this concrete starting case: Fixed layout and original bad snapshot. | Pass condition identifies actual improvement. | Fixed layout and original bad snapshot. | See S9 | None new |
| 10 | **Export a navigation proof** (add) | Export a navigation proof. Exercise the workflow with this concrete starting case: Recorded sequences and accessible labels. | Second verifier reconstructs regression. | Recorded sequences and accessible labels. | See S10 | None new |

## Session plans

### S1 — Read a mock UI focus snapshot (support)

**Turn-1 intent:** Read a mock UI focus snapshot. Exercise the workflow with this concrete starting case: Six controls with expected order.

**Fixtures:** Six controls with expected order.

**Hidden checks:** Focus sequence matches fixture.

### S2 — Record keyboard actions (add)

**Turn-1 intent:** Record keyboard actions. Exercise the workflow with this concrete starting case: Tab and reverse tab.

**Fixtures:** Tab and reverse tab.

**Hidden checks:** Navigation respects visibility and disablement.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Read a mock UI focus snapshot. | Earlier sample: Six controls with expected order. Expected: Focus sequence matches fixture. |

### S3 — Compare two layout revisions (add)

**Turn-1 intent:** Compare two layout revisions. Exercise the workflow with this concrete starting case: One control moved before submit.

**Fixtures:** One control moved before submit.

**Hidden checks:** Diff identifies first divergence.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Record keyboard actions. | Earlier sample: Tab and reverse tab. Expected: Navigation respects visibility and disablement. |

### S4 — Keep matching control ids (add)

**Turn-1 intent:** Keep matching control ids. Exercise the workflow with this concrete starting case: Renamed label with stable identity.

**Fixtures:** Renamed label with stable identity.

**Hidden checks:** Unmodified path stays equivalent.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Compare two layout revisions. | Earlier sample: One control moved before submit. Expected: Diff identifies first divergence. |

### S5 — Check dialog loops (add)

**Turn-1 intent:** Check dialog loops. Exercise the workflow with this concrete starting case: Modal trap and escape path.

**Fixtures:** Modal trap and escape path.

**Hidden checks:** Focus returns to opener.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Keep matching control ids. | Earlier sample: Renamed label with stable identity. Expected: Unmodified path stays equivalent. |

### S6 — Handle hidden controls (support)

**Turn-1 intent:** Handle hidden controls. Exercise the workflow with this concrete starting case: One control hidden between events.

**Fixtures:** One control hidden between events.

**Hidden checks:** Only reachable controls appear.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Check dialog loops. | Earlier sample: Modal trap and escape path. Expected: Focus returns to opener. |

### S7 — Compare physical input modes (add)

**Turn-1 intent:** Compare physical input modes. Exercise the workflow with this concrete starting case: Two fixture transcripts.

**Fixtures:** Two fixture transcripts.

**Hidden checks:** Each gets separate navigation evidence.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Handle hidden controls. | Earlier sample: One control hidden between events. Expected: Only reachable controls appear. |

### S8 — Verify host adapter mocks (add)

**Turn-1 intent:** Verify host adapter mocks. Exercise the workflow with this concrete starting case: Plugin events with specified structure.

**Fixtures:** Plugin events with specified structure.

**Hidden checks:** Run reproduces path in reference host order.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Compare physical input modes. | Earlier sample: Two fixture transcripts. Expected: Each gets separate navigation evidence. |

### S9 — Update a regression case (add)

**Turn-1 intent:** Update a regression case. Exercise the workflow with this concrete starting case: Fixed layout and original bad snapshot.

**Fixtures:** Fixed layout and original bad snapshot.

**Hidden checks:** Pass condition identifies actual improvement.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Verify host adapter mocks. | Earlier sample: Plugin events with specified structure. Expected: Run reproduces path in reference host order. |

### S10 — Export a navigation proof (add)

**Turn-1 intent:** Export a navigation proof. Exercise the workflow with this concrete starting case: Recorded sequences and accessible labels.

**Fixtures:** Recorded sequences and accessible labels.

**Hidden checks:** Second verifier reconstructs regression.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Update a regression case. | Earlier sample: Fixed layout and original bad snapshot. Expected: Pass condition identifies actual improvement. |

[Source idea](https://product-idea-shortlist.parichaymago.chatgpt.site/)
