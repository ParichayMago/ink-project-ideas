# ranked-repository-time-capsule — Repository time capsule

## Persona

Developer onboarding lead who can test new behavior with saved examples and report what actually happened.

## Stack

- Language: Python
- Build: python3 -m compileall -q src
- Test: python3 -m unittest discover -s tests
- Marker: pyproject.toml
- Starter: a Python entry point and unittest smoke check. Use seeded input files and deterministic view snapshots in headless sessions. Stage a locally available desktop toolkit before GUI work.

## Product thinking

My role is developer onboarding lead. I need to choose a past revision, reconstruct its dependency and test bundle, and rerun the historical example in isolation.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Record a historical revision** (add) | Record a historical revision. Exercise the workflow with this concrete starting case: Small repo with pinned tree and notes. | Capsule identifies the exact checkout. | Small repo with pinned tree and notes. | From observed results | None new |
| 2 | **Resolve local artifact references** (add) | Resolve local artifact references. Exercise the workflow with this concrete starting case: Two referenced files and one missing. | Missing input is reported. | Two referenced files and one missing. | See S2 | None new |
| 3 | **Capture toolchain facts** (add) | Capture toolchain facts. Exercise the workflow with this concrete starting case: Pinned version and build switches. | Manifest distinguishes versions from defaults. | Pinned version and build switches. | See S3 | None new |
| 4 | **Collect a reproducible example** (add) | Collect a reproducible example. Exercise the workflow with this concrete starting case: Owned synthetic fixture and result. | Archive can reconstruct the test. | Owned synthetic fixture and result. | See S4 | None new |
| 5 | **Review changes since snapshot** (add) | Review changes since snapshot. Exercise the workflow with this concrete starting case: A modified dependency and README. | Diff links to original snapshot materials. | A modified dependency and README. | See S5 | None new |
| 6 | **Handle moved paths** (support) | Handle moved paths. Exercise the workflow with this concrete starting case: Old fixture renamed later. | Capsule still locates historical file. | Old fixture renamed later. | See S6 | None new |
| 7 | **Separate optional content** (add) | Separate optional content. Exercise the workflow with this concrete starting case: Required fixture and optional notes. | Opening records runtime prerequisites explicitly. | Required fixture and optional notes. | See S7 | None new |
| 8 | **Verify integrity after transfer** (add) | Verify integrity after transfer. Exercise the workflow with this concrete starting case: Bundle with one altered file. | Checksum failure identifies the file. | Bundle with one altered file. | See S8 | None new |
| 9 | **Open without network** (add) | Open without network. Exercise the workflow with this concrete starting case: Local depot and fixture-only project. | Reference case runs entirely locally. | Local depot and fixture-only project. | See S9 | None new |
| 10 | **Publish a capsule manifest** (add) | Publish a capsule manifest. Exercise the workflow with this concrete starting case: Complete snapshot with known omissions. | Manifest captures both artifacts and gaps. | Complete snapshot with known omissions. | See S10 | None new |

## Session plans

### S1 — Record a historical revision (add)

**Turn-1 intent:** Record a historical revision. Exercise the workflow with this concrete starting case: Small repo with pinned tree and notes.

**Fixtures:** Small repo with pinned tree and notes.

**Hidden checks:** Capsule identifies the exact checkout.

### S2 — Resolve local artifact references (add)

**Turn-1 intent:** Resolve local artifact references. Exercise the workflow with this concrete starting case: Two referenced files and one missing.

**Fixtures:** Two referenced files and one missing.

**Hidden checks:** Missing input is reported.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Record a historical revision. | Earlier sample: Small repo with pinned tree and notes. Expected: Capsule identifies the exact checkout. |

### S3 — Capture toolchain facts (add)

**Turn-1 intent:** Capture toolchain facts. Exercise the workflow with this concrete starting case: Pinned version and build switches.

**Fixtures:** Pinned version and build switches.

**Hidden checks:** Manifest distinguishes versions from defaults.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Resolve local artifact references. | Earlier sample: Two referenced files and one missing. Expected: Missing input is reported. |

### S4 — Collect a reproducible example (add)

**Turn-1 intent:** Collect a reproducible example. Exercise the workflow with this concrete starting case: Owned synthetic fixture and result.

**Fixtures:** Owned synthetic fixture and result.

**Hidden checks:** Archive can reconstruct the test.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Capture toolchain facts. | Earlier sample: Pinned version and build switches. Expected: Manifest distinguishes versions from defaults. |

### S5 — Review changes since snapshot (add)

**Turn-1 intent:** Review changes since snapshot. Exercise the workflow with this concrete starting case: A modified dependency and README.

**Fixtures:** A modified dependency and README.

**Hidden checks:** Diff links to original snapshot materials.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Collect a reproducible example. | Earlier sample: Owned synthetic fixture and result. Expected: Archive can reconstruct the test. |

### S6 — Handle moved paths (support)

**Turn-1 intent:** Handle moved paths. Exercise the workflow with this concrete starting case: Old fixture renamed later.

**Fixtures:** Old fixture renamed later.

**Hidden checks:** Capsule still locates historical file.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Review changes since snapshot. | Earlier sample: A modified dependency and README. Expected: Diff links to original snapshot materials. |

### S7 — Separate optional content (add)

**Turn-1 intent:** Separate optional content. Exercise the workflow with this concrete starting case: Required fixture and optional notes.

**Fixtures:** Required fixture and optional notes.

**Hidden checks:** Opening records runtime prerequisites explicitly.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Handle moved paths. | Earlier sample: Old fixture renamed later. Expected: Capsule still locates historical file. |

### S8 — Verify integrity after transfer (add)

**Turn-1 intent:** Verify integrity after transfer. Exercise the workflow with this concrete starting case: Bundle with one altered file.

**Fixtures:** Bundle with one altered file.

**Hidden checks:** Checksum failure identifies the file.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Separate optional content. | Earlier sample: Required fixture and optional notes. Expected: Opening records runtime prerequisites explicitly. |

### S9 — Open without network (add)

**Turn-1 intent:** Open without network. Exercise the workflow with this concrete starting case: Local depot and fixture-only project.

**Fixtures:** Local depot and fixture-only project.

**Hidden checks:** Reference case runs entirely locally.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Verify integrity after transfer. | Earlier sample: Bundle with one altered file. Expected: Checksum failure identifies the file. |

### S10 — Publish a capsule manifest (add)

**Turn-1 intent:** Publish a capsule manifest. Exercise the workflow with this concrete starting case: Complete snapshot with known omissions.

**Fixtures:** Complete snapshot with known omissions.

**Hidden checks:** Manifest captures both artifacts and gaps.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Open without network. | Earlier sample: Local depot and fixture-only project. Expected: Reference case runs entirely locally. |

[Source idea](https://product-idea-shortlist.parichaymago.chatgpt.site/)
