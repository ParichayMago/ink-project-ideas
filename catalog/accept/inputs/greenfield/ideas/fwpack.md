# fwpack — Firmware image inspection tool

## Persona

Firmware release engineer

## Stack

- Language: Rust
- Build: cargo build --offline
- Test: cargo test --offline
- Marker: Cargo.toml
- Starter: Start with a Cargo binary with src/main.rs that prints the project name and a local smoke check.

Proposed dependencies by session
- S3: object
- S5: rusqlite

## Product thinking

I assemble and inspect firmware images for a mock board. I need to verify address ranges and checksums before passing an artifact to the lab.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Inspect a flat image** (add) | Show file size, address range and checksum under defined parameters. | The summary matches hand-known size and reference checksum. | A short deterministic byte file with a reference checksum. | From observed results | None new |
| 2 | **Parse address-bearing files** (support) | Read Intel HEX and S-record fixtures with holes in the address map. | Normalized populated regions match and holes are explicit. | Two representations of the same sparse synthetic image. | From observed results | None new |
| 3 | **Read executable sections** (support) | Extract intended loadable regions from a locally produced example ELF. | Only declared loadable bytes appear at their original addresses. | A stub with separate loadable text and data sections. | From observed results | object |
| 4 | **Combine regions with policy** (add) | Merge boot and application regions with overlap detection. | Adjacent regions merge and invalid overlap is reported with offsets. | Two adjacent regions and a third deliberately overlapping. | From observed results | None new |
| 5 | **Track size by release** (add) | Compare selected regions and their growth over mock builds. | The report attributes the exact byte growth. | Two synthetic maps with a known extra data block. | From observed results | rusqlite |
| 6 | **Write a release header** (add) | Apply a configured length, version and checksum header to a copy. | The header verifies and application bytes outside its region are unchanged. | An image with a reserved header region and an independently calculated checksum. | From observed results | None new |
| 7 | **Compare sparse revisions** (support) | Report added, removed and changed ranges. | Intervals and affected byte counts match the reference. | Two sparse images with one change of each kind. | From observed results | None new |
| 8 | **Reject malformed address records** (reliability) | Diagnose bad record checksums and inconsistent layout settings. | Both errors appear before output is written. | An image record with one corrupted byte and an overflowing range. | From observed results | None new |
| 9 | **Build a reproducible delta** (add) | Apply a documentable difference format to a mock image. | A valid base gives the target bytes and the wrong base is rejected. | Two test images with changed blocks and a wrong base image. | From observed results | None new |
| 10 | **Handoff a verified package** (add) | Bundle the image, layout and audit report. | An offline verification run reconstructs every reported checksum. | A mock release assembled from three versioned artifacts. | From observed results | None new |

## Session plans

### S1 — Inspect a flat image (add)

**Turn-1 intent:** Show file size, address range and checksum under defined parameters.

**Fixtures:** A short deterministic byte file with a reference checksum.

**Hidden checks:** The summary matches hand-known size and reference checksum.

### S2 — Parse address-bearing files (support)

**Turn-1 intent:** Read Intel HEX and S-record fixtures with holes in the address map.

**Fixtures:** Two representations of the same sparse synthetic image.

**Hidden checks:** Normalized populated regions match and holes are explicit.

### S3 — Read executable sections (support)

**Turn-1 intent:** Extract intended loadable regions from a locally produced example ELF.

**Fixtures:** A stub with separate loadable text and data sections.

**Hidden checks:** Only declared loadable bytes appear at their original addresses.

### S4 — Combine regions with policy (add)

**Turn-1 intent:** Merge boot and application regions with overlap detection.

**Fixtures:** Two adjacent regions and a third deliberately overlapping.

**Hidden checks:** Adjacent regions merge and invalid overlap is reported with offsets.

### S5 — Track size by release (add)

**Turn-1 intent:** Compare selected regions and their growth over mock builds.

**Fixtures:** Two synthetic maps with a known extra data block.

**Hidden checks:** The report attributes the exact byte growth.

### S6 — Write a release header (add)

**Turn-1 intent:** Apply a configured length, version and checksum header to a copy.

**Fixtures:** An image with a reserved header region and an independently calculated checksum.

**Hidden checks:** The header verifies and application bytes outside its region are unchanged.

### S7 — Compare sparse revisions (support)

**Turn-1 intent:** Report added, removed and changed ranges.

**Fixtures:** Two sparse images with one change of each kind.

**Hidden checks:** Intervals and affected byte counts match the reference.

### S8 — Reject malformed address records (reliability)

**Turn-1 intent:** Diagnose bad record checksums and inconsistent layout settings.

**Fixtures:** An image record with one corrupted byte and an overflowing range.

**Hidden checks:** Both errors appear before output is written.

### S9 — Build a reproducible delta (add)

**Turn-1 intent:** Apply a documentable difference format to a mock image.

**Fixtures:** Two test images with changed blocks and a wrong base image.

**Hidden checks:** A valid base gives the target bytes and the wrong base is rejected.

### S10 — Handoff a verified package (add)

**Turn-1 intent:** Bundle the image, layout and audit report.

**Fixtures:** A mock release assembled from three versioned artifacts.

**Hidden checks:** An offline verification run reconstructs every reported checksum.

[Source idea](https://github.com/KothiyalAkshat99/greenfield-ideas/blob/b3f641e74ab62e49843fb212992bb5cd830f8c2d/fwpack.md)
