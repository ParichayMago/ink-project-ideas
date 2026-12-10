# scientific-volume-viewer fixture plan

Generate or stage these samples before the corresponding session. Store the generator and
license details in the pipeline's asset manifest. Keep expected results with the checker.

| Session | Proposed samples |
| --- | --- |
| 1 | Load a synthetic sphere with known center and unequal voxel spacing. |
| 2 | Load a synthetic two-channel volume with overlapping bright cubes. |
| 3 | Load a tiled pyramid larger than the configured memory budget. |
| 4 | Paint two disjoint objects in a known binary phantom. |
| 5 | Annotate a synthetic cuboid, crop the dataset and reopen annotations in the registered frame. |
| 6 | Cut a synthetic diagonal tube. |
| 7 | Render concentric synthetic objects. |
| 8 | Load a moving synthetic sphere. |
| 9 | Move a copy by a known rigid transform. |
| 10 | Extract a synthetic cube’s boundary. |
