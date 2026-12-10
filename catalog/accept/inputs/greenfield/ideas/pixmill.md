# pixmill — Image derivative pipeline

## Persona

Digitization technician

## Stack

- Language: C# / .NET 8
- Build: dotnet build --no-restore
- Test: dotnet run --project tests --no-restore
- Marker: pixmill.csproj
- Starter: Start with a .NET console project and a separate console-based test project restored from the local feed that prints the project name and a local smoke check.

Proposed dependencies by session
- S7: Microsoft.Data.Sqlite

## Product thinking

I generate thumbnails and zoom tiles from archive scans. I need a repeatable conversion that preserves the image orientation and color intent.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Inspect image inputs** (add) | Decode one format and report pixel dimensions and metadata. | The pixel map and dimensions agree with the reference grid. | A small image with distinct corner colors. | From observed results | None new |
| 2 | **Load alternate encodings** (support) | Read two alternate image formats and diagnose malformed files. | Decoding produces the correct orientation and reports the bad file cleanly. | Equivalent RGB images in PNG, TIFF and JPEG plus a truncated copy. | From observed results | None new |
| 3 | **Generate resized outputs** (add) | Resize a scan at configured dimensions and crop behavior. | Output size and crop origin agree with the configured framing. | A high-contrast chart with an odd aspect ratio. | From observed results | None new |
| 4 | **Respect orientation metadata** (support) | Apply declared rotation before deriving previews. | Their exported previews align pixel-for-pixel after normalization. | Identical content stored with two orientation representations. | From observed results | None new |
| 5 | **Apply color transforms** (add) | Convert from a declared profile without discarding alpha. | Transparent edges remain transparent and sample colors match tolerance. | An RGBA chart with a known source/destination color pair. | From observed results | None new |
| 6 | **Make a tile pyramid** (add) | Write tiles and metadata for offline zoom. | Stitching each level reconstructs its resized reference. | An image whose dimensions are not multiples of tile size. | From observed results | None new |
| 7 | **Track derivative jobs** (reliability) | Keep recipes and statuses while preserving source files. | Each job has a unique record and source bytes are unchanged. | Two jobs with same output name and one intentional failure. | From observed results | Microsoft.Data.Sqlite |
| 8 | **Work within a memory budget** (optimise) | Process strips or tiles of large generated images. | Output markers align and peak memory stays under the configured budget. | A large synthetic scan with markers across strip boundaries. | From observed results | None new |
| 9 | **Review unusual derivatives** (add) | Present side-by-side source and generated previews. | Each successful preview uses the right orientation and failure is distinguished. | An orientation change, a color transform and an unreadable scan. | From observed results | None new |
| 10 | **Rerun a pinned conversion** (support) | Export conversion settings for a second workstation. | The second run yields checksums matching the approved derivatives. | A job with custom tile size and a color profile. | From observed results | None new |

## Session plans

### S1 — Inspect image inputs (add)

**Turn-1 intent:** Decode one format and report pixel dimensions and metadata.

**Fixtures:** A small image with distinct corner colors.

**Hidden checks:** The pixel map and dimensions agree with the reference grid.

### S2 — Load alternate encodings (support)

**Turn-1 intent:** Read two alternate image formats and diagnose malformed files.

**Fixtures:** Equivalent RGB images in PNG, TIFF and JPEG plus a truncated copy.

**Hidden checks:** Decoding produces the correct orientation and reports the bad file cleanly.

### S3 — Generate resized outputs (add)

**Turn-1 intent:** Resize a scan at configured dimensions and crop behavior.

**Fixtures:** A high-contrast chart with an odd aspect ratio.

**Hidden checks:** Output size and crop origin agree with the configured framing.

### S4 — Respect orientation metadata (support)

**Turn-1 intent:** Apply declared rotation before deriving previews.

**Fixtures:** Identical content stored with two orientation representations.

**Hidden checks:** Their exported previews align pixel-for-pixel after normalization.

### S5 — Apply color transforms (add)

**Turn-1 intent:** Convert from a declared profile without discarding alpha.

**Fixtures:** An RGBA chart with a known source/destination color pair.

**Hidden checks:** Transparent edges remain transparent and sample colors match tolerance.

### S6 — Make a tile pyramid (add)

**Turn-1 intent:** Write tiles and metadata for offline zoom.

**Fixtures:** An image whose dimensions are not multiples of tile size.

**Hidden checks:** Stitching each level reconstructs its resized reference.

### S7 — Track derivative jobs (reliability)

**Turn-1 intent:** Keep recipes and statuses while preserving source files.

**Fixtures:** Two jobs with same output name and one intentional failure.

**Hidden checks:** Each job has a unique record and source bytes are unchanged.

### S8 — Work within a memory budget (optimise)

**Turn-1 intent:** Process strips or tiles of large generated images.

**Fixtures:** A large synthetic scan with markers across strip boundaries.

**Hidden checks:** Output markers align and peak memory stays under the configured budget.

### S9 — Review unusual derivatives (add)

**Turn-1 intent:** Present side-by-side source and generated previews.

**Fixtures:** An orientation change, a color transform and an unreadable scan.

**Hidden checks:** Each successful preview uses the right orientation and failure is distinguished.

### S10 — Rerun a pinned conversion (support)

**Turn-1 intent:** Export conversion settings for a second workstation.

**Fixtures:** A job with custom tile size and a color profile.

**Hidden checks:** The second run yields checksums matching the approved derivatives.

[Source idea](https://github.com/KothiyalAkshat99/greenfield-ideas/blob/b3f641e74ab62e49843fb212992bb5cd830f8c2d/pixmill.md)
