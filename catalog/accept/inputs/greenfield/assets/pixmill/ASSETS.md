# pixmill fixture plan

Generate or stage these samples before the corresponding session. Store the generator and
license details in the pipeline's asset manifest. Keep expected results with the checker.

| Session | Proposed samples |
| --- | --- |
| 1 | A small image with distinct corner colors. |
| 2 | Equivalent RGB images in PNG, TIFF and JPEG plus a truncated copy. |
| 3 | A high-contrast chart with an odd aspect ratio. |
| 4 | Identical content stored with two orientation representations. |
| 5 | An RGBA chart with a known source/destination color pair. |
| 6 | An image whose dimensions are not multiples of tile size. |
| 7 | Two jobs with same output name and one intentional failure. |
| 8 | A large synthetic scan with markers across strip boundaries. |
| 9 | An orientation change, a color transform and an unreadable scan. |
| 10 | A job with custom tile size and a color profile. |
