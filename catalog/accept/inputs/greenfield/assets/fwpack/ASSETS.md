# fwpack fixture plan

Generate or stage these samples before the corresponding session. Store the generator and
license details in the pipeline's asset manifest. Keep expected results with the checker.

| Session | Proposed samples |
| --- | --- |
| 1 | A short deterministic byte file with a reference checksum. |
| 2 | Two representations of the same sparse synthetic image. |
| 3 | A stub with separate loadable text and data sections. |
| 4 | Two adjacent regions and a third deliberately overlapping. |
| 5 | Two synthetic maps with a known extra data block. |
| 6 | An image with a reserved header region and an independently calculated checksum. |
| 7 | Two sparse images with one change of each kind. |
| 8 | An image record with one corrupted byte and an overflowing range. |
| 9 | Two test images with changed blocks and a wrong base image. |
| 10 | A mock release assembled from three versioned artifacts. |
