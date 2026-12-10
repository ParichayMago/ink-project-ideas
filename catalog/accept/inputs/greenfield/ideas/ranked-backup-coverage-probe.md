# ranked-backup-coverage-probe — Backup coverage probe

## Persona

Backup operator who can test new behavior with saved examples and report what actually happened.

## Stack

- Language: Python
- Build: python3 -m compileall -q src
- Test: python3 -m unittest discover -s tests
- Marker: pyproject.toml
- Starter: a Python entry point and unittest smoke check. Make the commands and logs deterministic and exercise them with local sample files.

## Product thinking

My role is backup operator. I need to select files from a backup inventory, run a restore exercise, then verify which original paths stayed missing.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Inventory a test tree** (add) | Inventory a test tree. Exercise the workflow with this concrete starting case: Files, directory, and empty file. | Sizes and paths are preserved. | Files, directory, and empty file. | From observed results | None new |
| 2 | **Read a restore manifest** (support) | Read a restore manifest. Exercise the workflow with this concrete starting case: Two present paths and one omitted. | Coverage identifies the missing path. | Two present paths and one omitted. | See S2 | None new |
| 3 | **Distinguish rename from loss** (add) | Distinguish rename from loss. Exercise the workflow with this concrete starting case: One moved byte-identical file. | Move appears separately from omission. | One moved byte-identical file. | See S3 | None new |
| 4 | **Verify restored checksums** (add) | Verify restored checksums. Exercise the workflow with this concrete starting case: Identical names with one changed byte. | Only the altered copy fails. | Identical names with one changed byte. | See S4 | None new |
| 5 | **Compare metadata coverage** (add) | Compare metadata coverage. Exercise the workflow with this concrete starting case: Two files differing only by mode. | Modes are distinct from byte integrity. | Two files differing only by mode. | See S5 | None new |
| 6 | **Target a subset restore** (add) | Target a subset restore. Exercise the workflow with this concrete starting case: Nested selection with shared ancestor. | All and only selected files are checked. | Nested selection with shared ancestor. | See S6 | None new |
| 7 | **Track multiple snapshots** (add) | Track multiple snapshots. Exercise the workflow with this concrete starting case: Same filename in two generations. | Coverage stays tied to version. | Same filename in two generations. | See S7 | None new |
| 8 | **Report read faults** (add) | Report read faults. Exercise the workflow with this concrete starting case: One unreadable test entry. | Unverified is distinct from missing. | One unreadable test entry. | See S8 | None new |
| 9 | **Sample large snapshots** (add) | Sample large snapshots. Exercise the workflow with this concrete starting case: A seeded tree with known gaps. | Sampling is reproducible by seed. | A seeded tree with known gaps. | See S9 | None new |
| 10 | **Generate a restore drill report** (add) | Generate a restore drill report. Exercise the workflow with this concrete starting case: Mixed pass, missing, and unreadable files. | Manifest and report totals agree. | Mixed pass, missing, and unreadable files. | See S10 | None new |

## Session plans

### S1 — Inventory a test tree (add)

**Turn-1 intent:** Inventory a test tree. Exercise the workflow with this concrete starting case: Files, directory, and empty file.

**Fixtures:** Files, directory, and empty file.

**Hidden checks:** Sizes and paths are preserved.

### S2 — Read a restore manifest (support)

**Turn-1 intent:** Read a restore manifest. Exercise the workflow with this concrete starting case: Two present paths and one omitted.

**Fixtures:** Two present paths and one omitted.

**Hidden checks:** Coverage identifies the missing path.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Inventory a test tree. | Earlier sample: Files, directory, and empty file. Expected: Sizes and paths are preserved. |

### S3 — Distinguish rename from loss (add)

**Turn-1 intent:** Distinguish rename from loss. Exercise the workflow with this concrete starting case: One moved byte-identical file.

**Fixtures:** One moved byte-identical file.

**Hidden checks:** Move appears separately from omission.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Read a restore manifest. | Earlier sample: Two present paths and one omitted. Expected: Coverage identifies the missing path. |

### S4 — Verify restored checksums (add)

**Turn-1 intent:** Verify restored checksums. Exercise the workflow with this concrete starting case: Identical names with one changed byte.

**Fixtures:** Identical names with one changed byte.

**Hidden checks:** Only the altered copy fails.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Distinguish rename from loss. | Earlier sample: One moved byte-identical file. Expected: Move appears separately from omission. |

### S5 — Compare metadata coverage (add)

**Turn-1 intent:** Compare metadata coverage. Exercise the workflow with this concrete starting case: Two files differing only by mode.

**Fixtures:** Two files differing only by mode.

**Hidden checks:** Modes are distinct from byte integrity.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Verify restored checksums. | Earlier sample: Identical names with one changed byte. Expected: Only the altered copy fails. |

### S6 — Target a subset restore (add)

**Turn-1 intent:** Target a subset restore. Exercise the workflow with this concrete starting case: Nested selection with shared ancestor.

**Fixtures:** Nested selection with shared ancestor.

**Hidden checks:** All and only selected files are checked.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Compare metadata coverage. | Earlier sample: Two files differing only by mode. Expected: Modes are distinct from byte integrity. |

### S7 — Track multiple snapshots (add)

**Turn-1 intent:** Track multiple snapshots. Exercise the workflow with this concrete starting case: Same filename in two generations.

**Fixtures:** Same filename in two generations.

**Hidden checks:** Coverage stays tied to version.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Target a subset restore. | Earlier sample: Nested selection with shared ancestor. Expected: All and only selected files are checked. |

### S8 — Report read faults (add)

**Turn-1 intent:** Report read faults. Exercise the workflow with this concrete starting case: One unreadable test entry.

**Fixtures:** One unreadable test entry.

**Hidden checks:** Unverified is distinct from missing.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Track multiple snapshots. | Earlier sample: Same filename in two generations. Expected: Coverage stays tied to version. |

### S9 — Sample large snapshots (add)

**Turn-1 intent:** Sample large snapshots. Exercise the workflow with this concrete starting case: A seeded tree with known gaps.

**Fixtures:** A seeded tree with known gaps.

**Hidden checks:** Sampling is reproducible by seed.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Report read faults. | Earlier sample: One unreadable test entry. Expected: Unverified is distinct from missing. |

### S10 — Generate a restore drill report (add)

**Turn-1 intent:** Generate a restore drill report. Exercise the workflow with this concrete starting case: Mixed pass, missing, and unreadable files.

**Fixtures:** Mixed pass, missing, and unreadable files.

**Hidden checks:** Manifest and report totals agree.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Sample large snapshots. | Earlier sample: A seeded tree with known gaps. Expected: Sampling is reproducible by seed. |

[Source idea](https://product-idea-shortlist.parichaymago.chatgpt.site/)
