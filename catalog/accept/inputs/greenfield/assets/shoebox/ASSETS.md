# shoebox fixture plan

Generate or stage these samples before the corresponding session. Store the generator and
license details in the pipeline's asset manifest. Keep expected results with the checker.

| Session | Proposed samples |
| --- | --- |
| 1 | Three images and a corrupt thumbnail file. |
| 2 | Identical bytes with different names and same names with different bytes. |
| 3 | Images with time zones, missing EXIF and a wrong modification time. |
| 4 | A resized copy and a visually similar different photo. |
| 5 | Two albums with overlapping basenames. |
| 6 | A simulated interruption before a destination copy is verified. |
| 7 | Accepted, declined and stale rows with a renamed source path. |
| 8 | Case-only names and unsupported characters on a case-insensitive target. |
| 9 | A seeded archive with one modified and one newly added file. |
| 10 | A two-album archive with one undecided duplicate group. |
