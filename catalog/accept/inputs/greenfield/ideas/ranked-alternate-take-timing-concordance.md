# ranked-alternate-take-timing-concordance — Alternate take timing concordance

## Persona

Dialogue editor who can test new behavior with saved examples and report what actually happened.

## Stack

- Language: Python
- Build: python3 -m compileall -q src
- Test: python3 -m unittest discover -s tests
- Marker: pyproject.toml
- Starter: a Python entry point and unittest smoke check. Use seeded input files and deterministic view snapshots in headless sessions. Stage a locally available desktop toolkit before GUI work.

## Product thinking

My role is dialogue editor. I need to compare two recorded performances, align the shared phrases, and use the lag differences to choose an alternate take.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Import two synthetic takes** (support) | Import two synthetic takes. Exercise the workflow with this concrete starting case: Two authored tone-and-silence recordings. | Sample rates and durations are recorded. | Two authored tone-and-silence recordings. | From observed results | None new |
| 2 | **Mark matching phrases** (add) | Mark matching phrases. Exercise the workflow with this concrete starting case: Three labeled timing anchors. | Line positions map correctly. | Three labeled timing anchors. | See S2 | None new |
| 3 | **Estimate gradual drift** (add) | Estimate gradual drift. Exercise the workflow with this concrete starting case: One take stretched at known rate. | Interior anchor errors stay within tolerance. | One take stretched at known rate. | See S3 | None new |
| 4 | **Handle a missing phrase** (support) | Handle a missing phrase. Exercise the workflow with this concrete starting case: One skipped phrase with neighbors. | Missing match is retained as unknown. | One skipped phrase with neighbors. | See S4 | None new |
| 5 | **Compare local take timing** (add) | Compare local take timing. Exercise the workflow with this concrete starting case: One line delayed versus baseline. | Report explains local versus global difference. | One line delayed versus baseline. | See S5 | None new |
| 6 | **Review alternative matches** (add) | Review alternative matches. Exercise the workflow with this concrete starting case: Two similar repeated phrases. | Uncertain correspondences need review. | Two similar repeated phrases. | See S6 | None new |
| 7 | **Adjust an alignment segment** (add) | Adjust an alignment segment. Exercise the workflow with this concrete starting case: One shifted boundary near a splice. | Neighboring anchors remain fixed. | One shifted boundary near a splice. | See S7 | None new |
| 8 | **Compare playback windows** (add) | Compare playback windows. Exercise the workflow with this concrete starting case: Aligned and raw clips of two tones. | Rendered timestamps match selected marks. | Aligned and raw clips of two tones. | See S8 | None new |
| 9 | **Batch new versions** (add) | Batch new versions. Exercise the workflow with this concrete starting case: Seeded takes with known best pair. | Ranking agrees with reference. | Seeded takes with known best pair. | See S9 | None new |
| 10 | **Export a review package** (add) | Export a review package. Exercise the workflow with this concrete starting case: Selected take and timing map. | Second machine replays identical regions. | Selected take and timing map. | See S10 | None new |

## Session plans

### S1 — Import two synthetic takes (support)

**Turn-1 intent:** Import two synthetic takes. Exercise the workflow with this concrete starting case: Two authored tone-and-silence recordings.

**Fixtures:** Two authored tone-and-silence recordings.

**Hidden checks:** Sample rates and durations are recorded.

### S2 — Mark matching phrases (add)

**Turn-1 intent:** Mark matching phrases. Exercise the workflow with this concrete starting case: Three labeled timing anchors.

**Fixtures:** Three labeled timing anchors.

**Hidden checks:** Line positions map correctly.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Import two synthetic takes. | Earlier sample: Two authored tone-and-silence recordings. Expected: Sample rates and durations are recorded. |

### S3 — Estimate gradual drift (add)

**Turn-1 intent:** Estimate gradual drift. Exercise the workflow with this concrete starting case: One take stretched at known rate.

**Fixtures:** One take stretched at known rate.

**Hidden checks:** Interior anchor errors stay within tolerance.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Mark matching phrases. | Earlier sample: Three labeled timing anchors. Expected: Line positions map correctly. |

### S4 — Handle a missing phrase (support)

**Turn-1 intent:** Handle a missing phrase. Exercise the workflow with this concrete starting case: One skipped phrase with neighbors.

**Fixtures:** One skipped phrase with neighbors.

**Hidden checks:** Missing match is retained as unknown.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Estimate gradual drift. | Earlier sample: One take stretched at known rate. Expected: Interior anchor errors stay within tolerance. |

### S5 — Compare local take timing (add)

**Turn-1 intent:** Compare local take timing. Exercise the workflow with this concrete starting case: One line delayed versus baseline.

**Fixtures:** One line delayed versus baseline.

**Hidden checks:** Report explains local versus global difference.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Handle a missing phrase. | Earlier sample: One skipped phrase with neighbors. Expected: Missing match is retained as unknown. |

### S6 — Review alternative matches (add)

**Turn-1 intent:** Review alternative matches. Exercise the workflow with this concrete starting case: Two similar repeated phrases.

**Fixtures:** Two similar repeated phrases.

**Hidden checks:** Uncertain correspondences need review.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Compare local take timing. | Earlier sample: One line delayed versus baseline. Expected: Report explains local versus global difference. |

### S7 — Adjust an alignment segment (add)

**Turn-1 intent:** Adjust an alignment segment. Exercise the workflow with this concrete starting case: One shifted boundary near a splice.

**Fixtures:** One shifted boundary near a splice.

**Hidden checks:** Neighboring anchors remain fixed.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Review alternative matches. | Earlier sample: Two similar repeated phrases. Expected: Uncertain correspondences need review. |

### S8 — Compare playback windows (add)

**Turn-1 intent:** Compare playback windows. Exercise the workflow with this concrete starting case: Aligned and raw clips of two tones.

**Fixtures:** Aligned and raw clips of two tones.

**Hidden checks:** Rendered timestamps match selected marks.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Adjust an alignment segment. | Earlier sample: One shifted boundary near a splice. Expected: Neighboring anchors remain fixed. |

### S9 — Batch new versions (add)

**Turn-1 intent:** Batch new versions. Exercise the workflow with this concrete starting case: Seeded takes with known best pair.

**Fixtures:** Seeded takes with known best pair.

**Hidden checks:** Ranking agrees with reference.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Compare playback windows. | Earlier sample: Aligned and raw clips of two tones. Expected: Rendered timestamps match selected marks. |

### S10 — Export a review package (add)

**Turn-1 intent:** Export a review package. Exercise the workflow with this concrete starting case: Selected take and timing map.

**Fixtures:** Selected take and timing map.

**Hidden checks:** Second machine replays identical regions.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Batch new versions. | Earlier sample: Seeded takes with known best pair. Expected: Ranking agrees with reference. |

[Source idea](https://product-idea-shortlist.parichaymago.chatgpt.site/)
