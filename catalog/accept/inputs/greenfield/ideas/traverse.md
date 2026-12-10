# traverse — Survey calculation workbench

## Persona

Survey technician

## Stack

- Language: Python
- Build: python3 -m compileall -q src
- Test: python3 -m unittest discover -s tests
- Marker: pyproject.toml
- Starter: Start with a pyproject.toml, src/main.py, and a unittest folder that prints the project name and a local smoke check.

Proposed dependencies by session
- S7: NumPy
- S10: ReportLab

## Product thinking

I review training field books and compare traverse calculations offline. I need recorded units, assumptions and correction history.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Read point observations** (add) | Import point ids, units and distances. | The valid observations normalize and the suspicious unit is flagged. | A synthetic field book with metric readings and one wrong unit. | From observed results | None new |
| 2 | **Compute a simple traverse** (add) | Accumulate observed bearings and distances into coordinates. | Reported coordinates and closure match the reference. | A square loop with known corners. | From observed results | None new |
| 3 | **Report levelling observations** (add) | Calculate elevations from backsight and foresight readings. | Elevation differences and closure agree with independent arithmetic. | A small closed leveling run with a known endpoint. | From observed results | None new |
| 4 | **Apply grid coordinates** (support) | Transform local observations into a provided coordinate frame. | Transformed positions agree with the reference. | A fixture with a known translation and rotation. | From observed results | None new |
| 5 | **Compare adjustment methods** (add) | Adjust a misclosed traverse and show corrections. | Each method reports its correction distribution and remaining closure. | A loop with a deliberately biased leg. | From observed results | None new |
| 6 | **Maintain a point register** (add) | Save reviewed names and preserve older coordinate revisions. | Stable point ids distinguish the two and history remains recoverable. | A renumbered point and a different point with the same label. | From observed results | None new |
| 7 | **Fit a redundant network** (add) | Report residuals for multiple observations of shared points. | The elevated residual is attributed to the correct observation. | A synthetic four-point network with one exaggerated reading. | From observed results | NumPy |
| 8 | **Estimate volumes on a known surface** (support) | Compare a surveyed grid to a reference plane. | Volume and area agree within the stated integration tolerance. | A stepped rectangular grid with an analytical volume. | From observed results | None new |
| 9 | **Diagnose incomplete observations** (reliability) | Keep an audit for missing ties and contradictory coordinates. | Both are identified without fabricating coordinates. | One underdetermined observation set and one contradictory point. | From observed results | None new |
| 10 | **Share a field report** (add) | Export input provenance, results and open issues. | Export lists the two statuses and can reconstruct the adjusted coordinates. | A revised book with separate rejected and accepted observations. | From observed results | ReportLab |

## Session plans

### S1 — Read point observations (add)

**Turn-1 intent:** Import point ids, units and distances.

**Fixtures:** A synthetic field book with metric readings and one wrong unit.

**Hidden checks:** The valid observations normalize and the suspicious unit is flagged.

### S2 — Compute a simple traverse (add)

**Turn-1 intent:** Accumulate observed bearings and distances into coordinates.

**Fixtures:** A square loop with known corners.

**Hidden checks:** Reported coordinates and closure match the reference.

### S3 — Report levelling observations (add)

**Turn-1 intent:** Calculate elevations from backsight and foresight readings.

**Fixtures:** A small closed leveling run with a known endpoint.

**Hidden checks:** Elevation differences and closure agree with independent arithmetic.

### S4 — Apply grid coordinates (support)

**Turn-1 intent:** Transform local observations into a provided coordinate frame.

**Fixtures:** A fixture with a known translation and rotation.

**Hidden checks:** Transformed positions agree with the reference.

### S5 — Compare adjustment methods (add)

**Turn-1 intent:** Adjust a misclosed traverse and show corrections.

**Fixtures:** A loop with a deliberately biased leg.

**Hidden checks:** Each method reports its correction distribution and remaining closure.

### S6 — Maintain a point register (add)

**Turn-1 intent:** Save reviewed names and preserve older coordinate revisions.

**Fixtures:** A renumbered point and a different point with the same label.

**Hidden checks:** Stable point ids distinguish the two and history remains recoverable.

### S7 — Fit a redundant network (add)

**Turn-1 intent:** Report residuals for multiple observations of shared points.

**Fixtures:** A synthetic four-point network with one exaggerated reading.

**Hidden checks:** The elevated residual is attributed to the correct observation.

### S8 — Estimate volumes on a known surface (support)

**Turn-1 intent:** Compare a surveyed grid to a reference plane.

**Fixtures:** A stepped rectangular grid with an analytical volume.

**Hidden checks:** Volume and area agree within the stated integration tolerance.

### S9 — Diagnose incomplete observations (reliability)

**Turn-1 intent:** Keep an audit for missing ties and contradictory coordinates.

**Fixtures:** One underdetermined observation set and one contradictory point.

**Hidden checks:** Both are identified without fabricating coordinates.

### S10 — Share a field report (add)

**Turn-1 intent:** Export input provenance, results and open issues.

**Fixtures:** A revised book with separate rejected and accepted observations.

**Hidden checks:** Export lists the two statuses and can reconstruct the adjusted coordinates.

[Source idea](https://github.com/KothiyalAkshat99/greenfield-ideas/blob/b3f641e74ab62e49843fb212992bb5cd830f8c2d/traverse.md)
