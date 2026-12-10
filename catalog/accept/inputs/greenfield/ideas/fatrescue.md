# fatrescue — Read-only disk image recovery

## Persona

Digital preservation technician

## Stack

- Language: C
- Build: cmake -S . -B build && cmake --build build
- Test: ctest --test-dir build --output-on-failure
- Marker: CMakeLists.txt
- Starter: Start with a CMake C executable and a CTest smoke test that prints the project name and a local smoke check.

Proposed dependencies by session
- S9: libpng

## Product thinking

I inspect synthetic FAT and exFAT disk images offline. I need to recover attributable files while preserving the source image byte-for-byte.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Read the partition structure** (add) | List filesystem geometry and validate its bounds. | Reported offsets and cluster size match the generator. | A small authored image with one valid partition. | From observed results | None new |
| 2 | **List directory entries** (add) | Show file names, paths and lengths from a known volume. | All files are listed with expected paths and sizes. | A nested directory with short and long names. | From observed results | None new |
| 3 | **Copy intact files from an image** (add) | Read valid allocated clusters into an export folder. | Export hash matches and source image hash is unchanged. | A fragmented file with independently known bytes. | From observed results | None new |
| 4 | **Read a second filesystem layout** (support) | Inspect a generated exFAT image with different naming records. | Extracted file inventory and hashes agree. | Two equivalent FAT and exFAT images containing the same files. | From observed results | None new |
| 5 | **Find deleted entries** (add) | Identify candidates where metadata or clusters remain. | The complete candidate is distinguished from the incomplete one. | Two synthetic deleted files, one partially overwritten. | From observed results | None new |
| 6 | **Report heuristic candidates** (add) | Show recoverable-looking regions with confidence and provenance. | Heuristic candidates remain visibly distinct from attributed file recovery. | A disk image with one genuine signature and one incidental matching sequence. | From observed results | None new |
| 7 | **Handle damaged allocation tables** (reliability) | Detect loops and out-of-bounds cluster references. | Both terminate safely and diagnostics name the fault. | Two malformed images with different allocation errors. | From observed results | None new |
| 8 | **Scan a large image in segments** (optimise) | Keep a stable scan checkpoint for offline recovery. | Resumed and uninterrupted findings agree. | A sparse generated image with a known file near the end. | From observed results | None new |
| 9 | **Create a review package** (add) | Bundle exports and an audit of offsets and hash verification. | Reports distinguish all statuses and preserve input hash. | An image with two verified files and one uncertain candidate. | From observed results | libpng |
| 10 | **Repeat recovery on a fresh copy** (reliability) | Reconstruct a completed read-only recovery from a saved job. | The same outputs and provenance appear with the original image untouched. | A previously reviewed generated image copied to a different path. | From observed results | None new |

## Session plans

### S1 — Read the partition structure (add)

**Turn-1 intent:** List filesystem geometry and validate its bounds.

**Fixtures:** A small authored image with one valid partition.

**Hidden checks:** Reported offsets and cluster size match the generator.

### S2 — List directory entries (add)

**Turn-1 intent:** Show file names, paths and lengths from a known volume.

**Fixtures:** A nested directory with short and long names.

**Hidden checks:** All files are listed with expected paths and sizes.

### S3 — Copy intact files from an image (add)

**Turn-1 intent:** Read valid allocated clusters into an export folder.

**Fixtures:** A fragmented file with independently known bytes.

**Hidden checks:** Export hash matches and source image hash is unchanged.

### S4 — Read a second filesystem layout (support)

**Turn-1 intent:** Inspect a generated exFAT image with different naming records.

**Fixtures:** Two equivalent FAT and exFAT images containing the same files.

**Hidden checks:** Extracted file inventory and hashes agree.

### S5 — Find deleted entries (add)

**Turn-1 intent:** Identify candidates where metadata or clusters remain.

**Fixtures:** Two synthetic deleted files, one partially overwritten.

**Hidden checks:** The complete candidate is distinguished from the incomplete one.

### S6 — Report heuristic candidates (add)

**Turn-1 intent:** Show recoverable-looking regions with confidence and provenance.

**Fixtures:** A disk image with one genuine signature and one incidental matching sequence.

**Hidden checks:** Heuristic candidates remain visibly distinct from attributed file recovery.

### S7 — Handle damaged allocation tables (reliability)

**Turn-1 intent:** Detect loops and out-of-bounds cluster references.

**Fixtures:** Two malformed images with different allocation errors.

**Hidden checks:** Both terminate safely and diagnostics name the fault.

### S8 — Scan a large image in segments (optimise)

**Turn-1 intent:** Keep a stable scan checkpoint for offline recovery.

**Fixtures:** A sparse generated image with a known file near the end.

**Hidden checks:** Resumed and uninterrupted findings agree.

### S9 — Create a review package (add)

**Turn-1 intent:** Bundle exports and an audit of offsets and hash verification.

**Fixtures:** An image with two verified files and one uncertain candidate.

**Hidden checks:** Reports distinguish all statuses and preserve input hash.

### S10 — Repeat recovery on a fresh copy (reliability)

**Turn-1 intent:** Reconstruct a completed read-only recovery from a saved job.

**Fixtures:** A previously reviewed generated image copied to a different path.

**Hidden checks:** The same outputs and provenance appear with the original image untouched.

[Source idea](https://github.com/KothiyalAkshat99/greenfield-ideas/blob/b3f641e74ab62e49843fb212992bb5cd830f8c2d/fatrescue.md)
