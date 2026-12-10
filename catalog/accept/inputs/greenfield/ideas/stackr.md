# stackr — Astronomical image stacker

## Persona

Amateur observatory volunteer

## Stack

- Language: Rust
- Build: cargo build --offline
- Test: cargo test --offline
- Marker: Cargo.toml
- Starter: Start with a Cargo binary with src/main.rs that prints the project name and a local smoke check.

Proposed dependencies by session
- S2: image
- S8: memmap2, rayon

## Product thinking

I combine local astronomy exposures and need to understand how calibration and alignment affect the final image.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Read an exposure set** (add) | Inspect dimensions and metadata from generated frames. | Frame counts, dimensions and identifiers match the generator. | A set of simple star fields with consistent geometry. | From observed results | None new |
| 2 | **Apply calibration frames** (add) | Subtract bias and dark while correcting field sensitivity. | Corrected values recover the reference within tolerance. | A synthetic constant field with known per-pixel bias and gain. | From observed results | image |
| 3 | **Find reference stars** (add) | Detect landmarks in noisy images. | Reference landmarks match positions and hot pixel is excluded by policy. | A field with five known bright spots and one hot pixel. | From observed results | None new |
| 4 | **Align shifted exposures** (add) | Estimate translation and test registration on a known field. | Alignment recovers the synthetic transform within tolerance. | Two exposures with a fixed fractional shift. | From observed results | None new |
| 5 | **Handle rotation and mixed framing** (support) | Register frames with angle and field differences. | Reference stars align in the overlap, with coverage recorded. | A generated exposure rotated around a known center. | From observed results | None new |
| 6 | **Combine with outlier rejection** (add) | Reject transient streaks without flattening persistent signals. | The streak contribution is reduced and reference star intensities remain. | Five exposures with one implanted streak and steady stars. | From observed results | None new |
| 7 | **Process color mosaic input** (support) | Keep channel alignment and color conversion explicit. | Output reconstructs target channels within expected tolerance. | A synthetic Bayer-style pattern and a known RGB target. | From observed results | None new |
| 8 | **Stack a large observation set** (optimise) | Limit memory while processing frames in tiles. | Tiled and reference outputs agree at tile boundaries. | A seeded set exceeding the configured in-memory image limit. | From observed results | memmap2, rayon |
| 9 | **Review rejected observations** (reliability) | Show why a frame is excluded and retain previous results. | Rejected reasons match the selected quality rules. | Two blurry frames and one contrast-shifted but aligned frame. | From observed results | None new |
| 10 | **Export a reproducible stack** (add) | Bundle output, alignment transforms and calibration choices. | A fresh run using the saved choices produces the same stack checksum. | A reviewed observation with an approved frame selection. | From observed results | None new |

## Session plans

### S1 — Read an exposure set (add)

**Turn-1 intent:** Inspect dimensions and metadata from generated frames.

**Fixtures:** A set of simple star fields with consistent geometry.

**Hidden checks:** Frame counts, dimensions and identifiers match the generator.

### S2 — Apply calibration frames (add)

**Turn-1 intent:** Subtract bias and dark while correcting field sensitivity.

**Fixtures:** A synthetic constant field with known per-pixel bias and gain.

**Hidden checks:** Corrected values recover the reference within tolerance.

### S3 — Find reference stars (add)

**Turn-1 intent:** Detect landmarks in noisy images.

**Fixtures:** A field with five known bright spots and one hot pixel.

**Hidden checks:** Reference landmarks match positions and hot pixel is excluded by policy.

### S4 — Align shifted exposures (add)

**Turn-1 intent:** Estimate translation and test registration on a known field.

**Fixtures:** Two exposures with a fixed fractional shift.

**Hidden checks:** Alignment recovers the synthetic transform within tolerance.

### S5 — Handle rotation and mixed framing (support)

**Turn-1 intent:** Register frames with angle and field differences.

**Fixtures:** A generated exposure rotated around a known center.

**Hidden checks:** Reference stars align in the overlap, with coverage recorded.

### S6 — Combine with outlier rejection (add)

**Turn-1 intent:** Reject transient streaks without flattening persistent signals.

**Fixtures:** Five exposures with one implanted streak and steady stars.

**Hidden checks:** The streak contribution is reduced and reference star intensities remain.

### S7 — Process color mosaic input (support)

**Turn-1 intent:** Keep channel alignment and color conversion explicit.

**Fixtures:** A synthetic Bayer-style pattern and a known RGB target.

**Hidden checks:** Output reconstructs target channels within expected tolerance.

### S8 — Stack a large observation set (optimise)

**Turn-1 intent:** Limit memory while processing frames in tiles.

**Fixtures:** A seeded set exceeding the configured in-memory image limit.

**Hidden checks:** Tiled and reference outputs agree at tile boundaries.

### S9 — Review rejected observations (reliability)

**Turn-1 intent:** Show why a frame is excluded and retain previous results.

**Fixtures:** Two blurry frames and one contrast-shifted but aligned frame.

**Hidden checks:** Rejected reasons match the selected quality rules.

### S10 — Export a reproducible stack (add)

**Turn-1 intent:** Bundle output, alignment transforms and calibration choices.

**Fixtures:** A reviewed observation with an approved frame selection.

**Hidden checks:** A fresh run using the saved choices produces the same stack checksum.

[Source idea](https://github.com/KothiyalAkshat99/greenfield-ideas/blob/b3f641e74ab62e49843fb212992bb5cd830f8c2d/stackr.md)
