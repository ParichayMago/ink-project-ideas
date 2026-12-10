# shoebox — Family photo organizer

## Persona

Family archive keeper

## Stack

- Language: Go
- Build: GOPROXY=off go build ./...
- Test: GOPROXY=off go test ./...
- Marker: go.mod
- Starter: Start with a Go module and a main package that prints the project name and a local smoke check.

Proposed dependencies by session
- S7: excelize
- S9: bbolt

## Product thinking

I have overlapping photo exports from several phones. I need to organize a copy of the collection and review duplicates before moving anything.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Inventory a photo folder** (add) | List each readable image and its source location. | Three records retain their original filenames and the bad file is reported. | Three images and a corrupt thumbnail file. | From observed results | None new |
| 2 | **Detect exact duplicates** (add) | Group files with the same bytes. | Only the byte-identical pair is grouped. | Identical bytes with different names and same names with different bytes. | From observed results | None new |
| 3 | **Read capture metadata** (support) | Combine EXIF, filesystem and manual dates with provenance. | Each displayed date identifies how it was chosen. | Images with time zones, missing EXIF and a wrong modification time. | From observed results | None new |
| 4 | **Suggest near duplicates** (add) | Compare rescaled and re-encoded images for review. | The resized copy is suggested without automatically merging either. | A resized copy and a visually similar different photo. | From observed results | None new |
| 5 | **Plan album moves** (add) | Preview destinations and collisions before writing. | Every collision is named and the sources stay unchanged. | Two albums with overlapping basenames. | From observed results | None new |
| 6 | **Recover interrupted moves** (reliability) | Keep an operation log and resume safely. | Reopen either resumes cleanly or retains the original in place. | A simulated interruption before a destination copy is verified. | From observed results | None new |
| 7 | **Review in a portable sheet** (support) | Round-trip judgments and captions from an offline sheet. | Only current reviewed rows affect the move plan. | Accepted, declined and stale rows with a renamed source path. | From observed results | excelize |
| 8 | **Write to mixed filesystems** (support) | Produce legal unique output names under new volume rules. | Outputs are distinct with a stable original-to-target map. | Case-only names and unsupported characters on a case-insensitive target. | From observed results | None new |
| 9 | **Scan changed folders only** (optimise) | Refresh a catalog without rehashing unchanged originals. | The final inventory matches a full rescan. | A seeded archive with one modified and one newly added file. | From observed results | bbolt |
| 10 | **Hand over the archive** (add) | Bundle metadata, unresolved groups and a rollback plan. | A second user can read the album map and recreate the pending decisions. | A two-album archive with one undecided duplicate group. | From observed results | None new |

## Session plans

### S1 — Inventory a photo folder (add)

**Turn-1 intent:** List each readable image and its source location.

**Fixtures:** Three images and a corrupt thumbnail file.

**Hidden checks:** Three records retain their original filenames and the bad file is reported.

### S2 — Detect exact duplicates (add)

**Turn-1 intent:** Group files with the same bytes.

**Fixtures:** Identical bytes with different names and same names with different bytes.

**Hidden checks:** Only the byte-identical pair is grouped.

### S3 — Read capture metadata (support)

**Turn-1 intent:** Combine EXIF, filesystem and manual dates with provenance.

**Fixtures:** Images with time zones, missing EXIF and a wrong modification time.

**Hidden checks:** Each displayed date identifies how it was chosen.

### S4 — Suggest near duplicates (add)

**Turn-1 intent:** Compare rescaled and re-encoded images for review.

**Fixtures:** A resized copy and a visually similar different photo.

**Hidden checks:** The resized copy is suggested without automatically merging either.

### S5 — Plan album moves (add)

**Turn-1 intent:** Preview destinations and collisions before writing.

**Fixtures:** Two albums with overlapping basenames.

**Hidden checks:** Every collision is named and the sources stay unchanged.

### S6 — Recover interrupted moves (reliability)

**Turn-1 intent:** Keep an operation log and resume safely.

**Fixtures:** A simulated interruption before a destination copy is verified.

**Hidden checks:** Reopen either resumes cleanly or retains the original in place.

### S7 — Review in a portable sheet (support)

**Turn-1 intent:** Round-trip judgments and captions from an offline sheet.

**Fixtures:** Accepted, declined and stale rows with a renamed source path.

**Hidden checks:** Only current reviewed rows affect the move plan.

### S8 — Write to mixed filesystems (support)

**Turn-1 intent:** Produce legal unique output names under new volume rules.

**Fixtures:** Case-only names and unsupported characters on a case-insensitive target.

**Hidden checks:** Outputs are distinct with a stable original-to-target map.

### S9 — Scan changed folders only (optimise)

**Turn-1 intent:** Refresh a catalog without rehashing unchanged originals.

**Fixtures:** A seeded archive with one modified and one newly added file.

**Hidden checks:** The final inventory matches a full rescan.

### S10 — Hand over the archive (add)

**Turn-1 intent:** Bundle metadata, unresolved groups and a rollback plan.

**Fixtures:** A two-album archive with one undecided duplicate group.

**Hidden checks:** A second user can read the album map and recreate the pending decisions.

[Source idea](https://github.com/KothiyalAkshat99/greenfield-ideas/blob/b3f641e74ab62e49843fb212992bb5cd830f8c2d/shoebox.md)
