# ranked-reproducible-archive-lab — Reproducible archive lab

## Persona

Packaging engineer who can test new behavior with saved examples and report what actually happened.

## Stack

- Language: Python
- Build: python3 -m compileall -q src
- Test: python3 -m unittest discover -s tests
- Marker: pyproject.toml
- Starter: a Python entry point and unittest smoke check. Make the commands and logs deterministic and exercise them with local sample files.

## Product thinking

My role is packaging engineer. I need to generate repeated archives for one release, locate a byte-level difference, and verify the corrected build can be reproduced.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Create a baseline archive** (add) | Create a baseline archive. Exercise the workflow with this concrete starting case: Three directories and a symbolic link. | Extraction matches file tree. | Three directories and a symbolic link. | From observed results | None new |
| 2 | **Control entry ordering** (add) | Control entry ordering. Exercise the workflow with this concrete starting case: Same tree built in reversed order. | Canonical entry sequence matches. | Same tree built in reversed order. | See S2 | None new |
| 3 | **Normalize timestamps** (add) | Normalize timestamps. Exercise the workflow with this concrete starting case: Two builds with different generation dates. | Declared metadata only is normalized. | Two builds with different generation dates. | See S3 | None new |
| 4 | **Preserve required modes** (add) | Preserve required modes. Exercise the workflow with this concrete starting case: Executable and ordinary sample files. | Required bits survive unpacking. | Executable and ordinary sample files. | See S4 | None new |
| 5 | **Classify byte offsets** (add) | Classify byte offsets. Exercise the workflow with this concrete starting case: One archive with changed file content. | Diff names affected member and offset. | One archive with changed file content. | See S5 | None new |
| 6 | **Compare compressor settings** (add) | Compare compressor settings. Exercise the workflow with this concrete starting case: Two deterministic compression levels. | Payload identity is distinguishable from archive bytes. | Two deterministic compression levels. | See S6 | None new |
| 7 | **Handle cross-format metadata** (support) | Handle cross-format metadata. Exercise the workflow with this concrete starting case: Equivalent tar and zip samples. | Unsupported fields are reported. | Equivalent tar and zip samples. | See S7 | None new |
| 8 | **Rebuild from declared recipe** (add) | Rebuild from declared recipe. Exercise the workflow with this concrete starting case: Pinned enumeration and timestamps. | Repeated runs produce equal bytes. | Pinned enumeration and timestamps. | See S8 | None new |
| 9 | **Audit a large package** (add) | Audit a large package. Exercise the workflow with this concrete starting case: A seeded fixture with an extra archive member. | Only the extra member is reported. | A seeded fixture with an extra archive member. | See S9 | None new |
| 10 | **Export reproducibility evidence** (add) | Export reproducibility evidence. Exercise the workflow with this concrete starting case: Review containing changed compression and permissions. | Independent run recreates both outcomes. | Review containing changed compression and permissions. | See S10 | None new |

## Session plans

### S1 — Create a baseline archive (add)

**Turn-1 intent:** Create a baseline archive. Exercise the workflow with this concrete starting case: Three directories and a symbolic link.

**Fixtures:** Three directories and a symbolic link.

**Hidden checks:** Extraction matches file tree.

### S2 — Control entry ordering (add)

**Turn-1 intent:** Control entry ordering. Exercise the workflow with this concrete starting case: Same tree built in reversed order.

**Fixtures:** Same tree built in reversed order.

**Hidden checks:** Canonical entry sequence matches.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Create a baseline archive. | Earlier sample: Three directories and a symbolic link. Expected: Extraction matches file tree. |

### S3 — Normalize timestamps (add)

**Turn-1 intent:** Normalize timestamps. Exercise the workflow with this concrete starting case: Two builds with different generation dates.

**Fixtures:** Two builds with different generation dates.

**Hidden checks:** Declared metadata only is normalized.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Control entry ordering. | Earlier sample: Same tree built in reversed order. Expected: Canonical entry sequence matches. |

### S4 — Preserve required modes (add)

**Turn-1 intent:** Preserve required modes. Exercise the workflow with this concrete starting case: Executable and ordinary sample files.

**Fixtures:** Executable and ordinary sample files.

**Hidden checks:** Required bits survive unpacking.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Normalize timestamps. | Earlier sample: Two builds with different generation dates. Expected: Declared metadata only is normalized. |

### S5 — Classify byte offsets (add)

**Turn-1 intent:** Classify byte offsets. Exercise the workflow with this concrete starting case: One archive with changed file content.

**Fixtures:** One archive with changed file content.

**Hidden checks:** Diff names affected member and offset.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Preserve required modes. | Earlier sample: Executable and ordinary sample files. Expected: Required bits survive unpacking. |

### S6 — Compare compressor settings (add)

**Turn-1 intent:** Compare compressor settings. Exercise the workflow with this concrete starting case: Two deterministic compression levels.

**Fixtures:** Two deterministic compression levels.

**Hidden checks:** Payload identity is distinguishable from archive bytes.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Classify byte offsets. | Earlier sample: One archive with changed file content. Expected: Diff names affected member and offset. |

### S7 — Handle cross-format metadata (support)

**Turn-1 intent:** Handle cross-format metadata. Exercise the workflow with this concrete starting case: Equivalent tar and zip samples.

**Fixtures:** Equivalent tar and zip samples.

**Hidden checks:** Unsupported fields are reported.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Compare compressor settings. | Earlier sample: Two deterministic compression levels. Expected: Payload identity is distinguishable from archive bytes. |

### S8 — Rebuild from declared recipe (add)

**Turn-1 intent:** Rebuild from declared recipe. Exercise the workflow with this concrete starting case: Pinned enumeration and timestamps.

**Fixtures:** Pinned enumeration and timestamps.

**Hidden checks:** Repeated runs produce equal bytes.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Handle cross-format metadata. | Earlier sample: Equivalent tar and zip samples. Expected: Unsupported fields are reported. |

### S9 — Audit a large package (add)

**Turn-1 intent:** Audit a large package. Exercise the workflow with this concrete starting case: A seeded fixture with an extra archive member.

**Fixtures:** A seeded fixture with an extra archive member.

**Hidden checks:** Only the extra member is reported.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Rebuild from declared recipe. | Earlier sample: Pinned enumeration and timestamps. Expected: Repeated runs produce equal bytes. |

### S10 — Export reproducibility evidence (add)

**Turn-1 intent:** Export reproducibility evidence. Exercise the workflow with this concrete starting case: Review containing changed compression and permissions.

**Fixtures:** Review containing changed compression and permissions.

**Hidden checks:** Independent run recreates both outcomes.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Audit a large package. | Earlier sample: A seeded fixture with an extra archive member. Expected: Only the extra member is reported. |

[Source idea](https://product-idea-shortlist.parichaymago.chatgpt.site/)
