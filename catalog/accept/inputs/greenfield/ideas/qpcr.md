# qpcr — Amplification curve analysis

## Persona

Lab data analyst

## Stack

- Language: Python
- Build: python3 -m compileall -q src
- Test: python3 -m unittest discover -s tests
- Marker: pyproject.toml
- Starter: Start with a pyproject.toml, src/main.py, and a unittest folder that prints the project name and a local smoke check.

Proposed dependencies by session
- S3: NumPy
- S9: openpyxl

## Product thinking

I compare exported fluorescence traces from synthetic and training qPCR runs. I need transparent numerical checks and traceable data exclusions.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Read a plate export** (add) | Import wells, cycles and raw fluorescence values. | Valid samples keep well identity and the missing cycle is visible. | One synthetic plate with a missing cycle in one well. | From observed results | None new |
| 2 | **Inspect baseline and threshold** (add) | Display the baseline used to find a threshold crossing. | Reported crossing ranges contain the reference points. | Three generated curves with known crossing intervals. | From observed results | None new |
| 3 | **Fit a calibration curve** (add) | Report the fit for synthetic standard concentrations. | Fit parameters stay within the chosen tolerance and exclusions are explicit. | A dilution series generated from a known slope plus one outlier. | From observed results | NumPy |
| 4 | **Aggregate replicate wells** (add) | Summarize groups without hiding a flagged outlier. | Group summary identifies the flagged well and shows contributing counts. | Two triplicates, one with an intentionally shifted replicate. | From observed results | None new |
| 5 | **Compare export formats** (support) | Normalize equivalent instrument export tables. | Wells, cycles and fluorescence align after normalization. | Two synthetic vendor-style exports for the same traces. | From observed results | None new |
| 6 | **Compare reference-based expression** (add) | Calculate relative values from defined control and target wells. | Normalized ratios agree with the reference tolerance. | A small synthetic table with independently computed ratios. | From observed results | None new |
| 7 | **Review melt curve peaks** (support) | Show peaks from a generated temperature sweep. | Peak temperatures match their synthetic reference neighborhoods. | One clean peak and one pair of nearby peaks. | From observed results | None new |
| 8 | **Reconcile multiple plates** (reliability) | Use named calibration controls when joining runs. | Corrected values agree within tolerance with offsets recorded. | Two synthetic plates with a known calibration offset. | From observed results | None new |
| 9 | **Export a complete analysis log** (add) | Save results, parameters, excluded wells and graphs. | A fresh process reproduces the included values with the recorded settings. | A reviewed run with a changed baseline and one exclusion. | From observed results | openpyxl |
| 10 | **Batch quality review** (optimise) | Screen many synthetic runs and isolate input failures. | All valid runs complete and the malformed one receives its own report. | Twenty valid runs and one deliberately malformed export. | From observed results | None new |

## Session plans

### S1 — Read a plate export (add)

**Turn-1 intent:** Import wells, cycles and raw fluorescence values.

**Fixtures:** One synthetic plate with a missing cycle in one well.

**Hidden checks:** Valid samples keep well identity and the missing cycle is visible.

### S2 — Inspect baseline and threshold (add)

**Turn-1 intent:** Display the baseline used to find a threshold crossing.

**Fixtures:** Three generated curves with known crossing intervals.

**Hidden checks:** Reported crossing ranges contain the reference points.

### S3 — Fit a calibration curve (add)

**Turn-1 intent:** Report the fit for synthetic standard concentrations.

**Fixtures:** A dilution series generated from a known slope plus one outlier.

**Hidden checks:** Fit parameters stay within the chosen tolerance and exclusions are explicit.

### S4 — Aggregate replicate wells (add)

**Turn-1 intent:** Summarize groups without hiding a flagged outlier.

**Fixtures:** Two triplicates, one with an intentionally shifted replicate.

**Hidden checks:** Group summary identifies the flagged well and shows contributing counts.

### S5 — Compare export formats (support)

**Turn-1 intent:** Normalize equivalent instrument export tables.

**Fixtures:** Two synthetic vendor-style exports for the same traces.

**Hidden checks:** Wells, cycles and fluorescence align after normalization.

### S6 — Compare reference-based expression (add)

**Turn-1 intent:** Calculate relative values from defined control and target wells.

**Fixtures:** A small synthetic table with independently computed ratios.

**Hidden checks:** Normalized ratios agree with the reference tolerance.

### S7 — Review melt curve peaks (support)

**Turn-1 intent:** Show peaks from a generated temperature sweep.

**Fixtures:** One clean peak and one pair of nearby peaks.

**Hidden checks:** Peak temperatures match their synthetic reference neighborhoods.

### S8 — Reconcile multiple plates (reliability)

**Turn-1 intent:** Use named calibration controls when joining runs.

**Fixtures:** Two synthetic plates with a known calibration offset.

**Hidden checks:** Corrected values agree within tolerance with offsets recorded.

### S9 — Export a complete analysis log (add)

**Turn-1 intent:** Save results, parameters, excluded wells and graphs.

**Fixtures:** A reviewed run with a changed baseline and one exclusion.

**Hidden checks:** A fresh process reproduces the included values with the recorded settings.

### S10 — Batch quality review (optimise)

**Turn-1 intent:** Screen many synthetic runs and isolate input failures.

**Fixtures:** Twenty valid runs and one deliberately malformed export.

**Hidden checks:** All valid runs complete and the malformed one receives its own report.

[Source idea](https://github.com/KothiyalAkshat99/greenfield-ideas/blob/b3f641e74ab62e49843fb212992bb5cd830f8c2d/qpcr.md)
