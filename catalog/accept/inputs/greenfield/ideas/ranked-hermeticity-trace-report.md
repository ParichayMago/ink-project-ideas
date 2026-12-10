# ranked-hermeticity-trace-report — Hermeticity trace report

## Persona

Release engineer who can test new behavior with saved examples and report what actually happened.

## Stack

- Language: Python
- Build: python3 -m compileall -q src
- Test: python3 -m unittest discover -s tests
- Marker: pyproject.toml
- Starter: a Python entry point and unittest smoke check. Make the commands and logs deterministic and exercise them with local sample files.

## Product thinking

My role is release engineer. I need to build twice on controlled environments and trace unexpected external file reads to the exact target that used them.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Read a local access trace** (support) | Read a local access trace. Exercise the workflow with this concrete starting case: One build target reading three paths. | All accesses retain target and operation. | One build target reading three paths. | From observed results | None new |
| 2 | **Associate child processes** (add) | Associate child processes. Exercise the workflow with this concrete starting case: Compilation fork with inherited cwd. | Reads point to the right target. | Compilation fork with inherited cwd. | See S2 | None new |
| 3 | **Compare declared inputs** (add) | Compare declared inputs. Exercise the workflow with this concrete starting case: One undeclared local config read. | The report identifies only undeclared input. | One undeclared local config read. | See S3 | None new |
| 4 | **Normalize path variants** (add) | Normalize path variants. Exercise the workflow with this concrete starting case: Relative and absolute aliases. | Identical files collapse to one identity. | Relative and absolute aliases. | See S4 | None new |
| 5 | **Resolve symlink witnesses** (add) | Resolve symlink witnesses. Exercise the workflow with this concrete starting case: Link inside tree to fixture outside. | Actual resolved read is visible. | Link inside tree to fixture outside. | See S5 | None new |
| 6 | **Separate cache and inputs** (add) | Separate cache and inputs. Exercise the workflow with this concrete starting case: One output-cache access and one source read. | They are classified independently. | One output-cache access and one source read. | See S6 | None new |
| 7 | **Compare environment runs** (add) | Compare environment runs. Exercise the workflow with this concrete starting case: Different temp paths with same content. | Renamed roots cause no false difference. | Different temp paths with same content. | See S7 | None new |
| 8 | **Handle truncated trace** (support) | Handle truncated trace. Exercise the workflow with this concrete starting case: Missing end marker for one process. | The report labels partial coverage. | Missing end marker for one process. | See S8 | None new |
| 9 | **Index longer traces** (optimise) | Index longer traces. Exercise the workflow with this concrete starting case: Seeded trace with sparse external reads. | Indexed results match direct scan. | Seeded trace with sparse external reads. | See S9 | None new |
| 10 | **Export the offending read chain** (add) | Export the offending read chain. Exercise the workflow with this concrete starting case: Build step with hidden config. | Evidence includes command, path and parent. | Build step with hidden config. | See S10 | None new |

## Session plans

### S1 — Read a local access trace (support)

**Turn-1 intent:** Read a local access trace. Exercise the workflow with this concrete starting case: One build target reading three paths.

**Fixtures:** One build target reading three paths.

**Hidden checks:** All accesses retain target and operation.

### S2 — Associate child processes (add)

**Turn-1 intent:** Associate child processes. Exercise the workflow with this concrete starting case: Compilation fork with inherited cwd.

**Fixtures:** Compilation fork with inherited cwd.

**Hidden checks:** Reads point to the right target.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Read a local access trace. | Earlier sample: One build target reading three paths. Expected: All accesses retain target and operation. |

### S3 — Compare declared inputs (add)

**Turn-1 intent:** Compare declared inputs. Exercise the workflow with this concrete starting case: One undeclared local config read.

**Fixtures:** One undeclared local config read.

**Hidden checks:** The report identifies only undeclared input.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Associate child processes. | Earlier sample: Compilation fork with inherited cwd. Expected: Reads point to the right target. |

### S4 — Normalize path variants (add)

**Turn-1 intent:** Normalize path variants. Exercise the workflow with this concrete starting case: Relative and absolute aliases.

**Fixtures:** Relative and absolute aliases.

**Hidden checks:** Identical files collapse to one identity.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Compare declared inputs. | Earlier sample: One undeclared local config read. Expected: The report identifies only undeclared input. |

### S5 — Resolve symlink witnesses (add)

**Turn-1 intent:** Resolve symlink witnesses. Exercise the workflow with this concrete starting case: Link inside tree to fixture outside.

**Fixtures:** Link inside tree to fixture outside.

**Hidden checks:** Actual resolved read is visible.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Normalize path variants. | Earlier sample: Relative and absolute aliases. Expected: Identical files collapse to one identity. |

### S6 — Separate cache and inputs (add)

**Turn-1 intent:** Separate cache and inputs. Exercise the workflow with this concrete starting case: One output-cache access and one source read.

**Fixtures:** One output-cache access and one source read.

**Hidden checks:** They are classified independently.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Resolve symlink witnesses. | Earlier sample: Link inside tree to fixture outside. Expected: Actual resolved read is visible. |

### S7 — Compare environment runs (add)

**Turn-1 intent:** Compare environment runs. Exercise the workflow with this concrete starting case: Different temp paths with same content.

**Fixtures:** Different temp paths with same content.

**Hidden checks:** Renamed roots cause no false difference.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Separate cache and inputs. | Earlier sample: One output-cache access and one source read. Expected: They are classified independently. |

### S8 — Handle truncated trace (support)

**Turn-1 intent:** Handle truncated trace. Exercise the workflow with this concrete starting case: Missing end marker for one process.

**Fixtures:** Missing end marker for one process.

**Hidden checks:** The report labels partial coverage.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Compare environment runs. | Earlier sample: Different temp paths with same content. Expected: Renamed roots cause no false difference. |

### S9 — Index longer traces (optimise)

**Turn-1 intent:** Index longer traces. Exercise the workflow with this concrete starting case: Seeded trace with sparse external reads.

**Fixtures:** Seeded trace with sparse external reads.

**Hidden checks:** Indexed results match direct scan.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Handle truncated trace. | Earlier sample: Missing end marker for one process. Expected: The report labels partial coverage. |

### S10 — Export the offending read chain (add)

**Turn-1 intent:** Export the offending read chain. Exercise the workflow with this concrete starting case: Build step with hidden config.

**Fixtures:** Build step with hidden config.

**Hidden checks:** Evidence includes command, path and parent.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the new behavior passes on its own | Recheck the earlier workflow before advancing: Index longer traces. | Earlier sample: Seeded trace with sparse external reads. Expected: Indexed results match direct scan. |

[Source idea](https://product-idea-shortlist.parichaymago.chatgpt.site/)
