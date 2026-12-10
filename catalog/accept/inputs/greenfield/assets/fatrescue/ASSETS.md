# fatrescue fixture plan

Generate or stage these samples before the corresponding session. Store the generator and
license details in the pipeline's asset manifest. Keep expected results with the checker.

| Session | Proposed samples |
| --- | --- |
| 1 | A small authored image with one valid partition. |
| 2 | A nested directory with short and long names. |
| 3 | A fragmented file with independently known bytes. |
| 4 | Two equivalent FAT and exFAT images containing the same files. |
| 5 | Two synthetic deleted files, one partially overwritten. |
| 6 | A disk image with one genuine signature and one incidental matching sequence. |
| 7 | Two malformed images with different allocation errors. |
| 8 | A sparse generated image with a known file near the end. |
| 9 | An image with two verified files and one uncertain candidate. |
| 10 | A previously reviewed generated image copied to a different path. |
