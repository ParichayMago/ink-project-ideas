# benchfold — Benchfold

## Persona

Performance test engineer

## Stack

- Language: Python
- Build: python3 -m compileall -q src
- Test: python3 -m unittest discover -s tests
- Marker: pyproject.toml
- Starter: Start with a pyproject.toml, src/main.py, and a unittest folder that prints the project name and a local smoke check.

## Product thinking

I compare benchmark runs and want colleagues to see exactly which raw cases explain differences in the summary.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Compare two runs** (add) | Inspect matched raw samples alongside honest summaries. | Compare parse. The medians are 10 and 12 ms, while the means are 20 and 12 ms. Check labels and the direction of change for each. Final exercise: Convert 12 ms to 12,000 µs in the candidate file. Verify both summaries and relative changes match the millisecond version. | Use CSV rows with run, case, sample, duration, and unit. For case parse, baseline durations are 10, 10, 10, 10, 60 ms; candidate durations are 12, 12, 12, 12, 12 ms. Include a second case present on only one side. | See S1 | None new |
| 2 | **Test an interpretation** (add) | Explore how robust a comparison is to a particular sample or threshold. | Temporarily exclude the baseline 60 ms observation. The baseline mean and median both become 10 ms, and the original row remains recoverable. Final exercise: Set the baseline median to zero. Check the absolute difference is still readable and the percentage is explicitly unavailable. | Use CSV rows with run, case, sample, duration, and unit. For case parse, baseline durations are 10, 10, 10, 10, 60 ms; candidate durations are 12, 12, 12, 12, 12 ms. Include a second case present on only one side. | See S2 | None new |
| 3 | **Share a reproducible finding** (add) | Export a small report that a teammate can reproduce from the same inputs. | Export the parse comparison. Verify it names the statistic, units, counts and exclusions, and that its numbers match the active view. Final exercise: Produce both reports. Verify one shows five baseline samples, the other four, and both original CSVs retain their initial hashes. | Use CSV rows with run, case, sample, duration, and unit. For case parse, baseline durations are 10, 10, 10, 10, 60 ms; candidate durations are 12, 12, 12, 12, 12 ms. Include a second case present on only one side. | See S3 | None new |
| 4 | **Match cases across renamed suites** (support) | Preserve stable case identity when labels and order change. | Only the renamed case is paired and the removed case stays visible. | Two exported runs with one renamed case and one legitimately removed case. | From observed results | None new |
| 5 | **Analyze warm-up effects** (add) | Allow an explicit exclusion policy before comparing runs. | Output shows both raw and steady estimates with stated exclusions. | A known warm-up ramp followed by steady measurements. | From observed results | None new |
| 6 | **Separate environment changes** (add) | Group runs by compiler, machine and configuration. | Comparison warns before pooling different environments. | Two similar runs that differ only in compiler settings. | From observed results | None new |
| 7 | **Review series over time** (add) | Identify when a median shift persists across subsequent runs. | The transient run remains distinct from the persistent trend. | A generated history with one transient spike and a permanent shift. | From observed results | None new |
| 8 | **Replay a saved threshold decision** (reliability) | Recheck prior comparisons after changing the default threshold. | Original report still uses the recorded threshold. | A saved report using a nondefault threshold and one borderline result. | From observed results | None new |
| 9 | **Compare a large run matrix** (optimise) | Compute only relevant case matches for a revised report. | Incremental results agree with a fresh calculation. | A seeded project with one added run and known case correspondences. | From observed results | None new |
| 10 | **Deliver an evidence bundle** (add) | Share raw data pointers, recipes and a signed-off comparison. | Each bundle reproduces its own matching and summaries. | Two reports referencing the same data with different filters. | From observed results | None new |

## Session plans

### S1 — Compare two runs (add)

**Turn-1 intent:** Inspect matched raw samples alongside honest summaries.

**Fixtures:** Use CSV rows with run, case, sample, duration, and unit. For case parse, baseline durations are 10, 10, 10, 10, 60 ms; candidate durations are 12, 12, 12, 12, 12 ms. Include a second case present on only one side.

**Hidden checks:** Compare parse. The medians are 10 and 12 ms, while the means are 20 and 12 ms. Check labels and the direction of change for each. Final exercise: Convert 12 ms to 12,000 µs in the candidate file. Verify both summaries and relative changes match the millisecond version.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After seeing the summaries | I want to inspect the actual observation pulling the baseline average around. | Drill into the 60 ms value. Match its run, case and sample ID to the original CSV row. |
| When the outlier is visible | One case only exists in the new run. I don’t want to read that as a huge speedup. | Inspect the unmatched case. Confirm it appears as unmatched with its observed value and no invented baseline or percentage. |
| Once cases match correctly | What happens when someone saves the second run in microseconds? | Convert 12 ms to 12,000 µs in the candidate file. Verify both summaries and relative changes match the millisecond version. |

### S2 — Test an interpretation (add)

**Turn-1 intent:** Explore how robust a comparison is to a particular sample or threshold.

**Fixtures:** Use CSV rows with run, case, sample, duration, and unit. For case parse, baseline durations are 10, 10, 10, 10, 60 ms; candidate durations are 12, 12, 12, 12, 12 ms. Include a second case present on only one side.

**Hidden checks:** Temporarily exclude the baseline 60 ms observation. The baseline mean and median both become 10 ms, and the original row remains recoverable. Final exercise: Set the baseline median to zero. Check the absolute difference is still readable and the percentage is explicitly unavailable.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After excluding a sample | I want to see that an exclusion is in effect even after I leave this case. | Switch cases and return. Check the exclusion indicator, sample count of four, and exact excluded ID. |
| When the changed result is clear | Can I flag cases with a median slowdown of 20 percent or more? | Test candidates with medians of 11.9, 12.0 and 12.1 ms against 10. Expect only the last two to qualify. |
| After setting a threshold | Some timers report zero for very short work. Show me what that does to a percentage. | Set the baseline median to zero. Check the absolute difference is still readable and the percentage is explicitly unavailable. |

### S3 — Share a reproducible finding (add)

**Turn-1 intent:** Export a small report that a teammate can reproduce from the same inputs.

**Fixtures:** Use CSV rows with run, case, sample, duration, and unit. For case parse, baseline durations are 10, 10, 10, 10, 60 ms; candidate durations are 12, 12, 12, 12, 12 ms. Include a second case present on only one side.

**Hidden checks:** Export the parse comparison. Verify it names the statistic, units, counts and exclusions, and that its numbers match the active view. Final exercise: Produce both reports. Verify one shows five baseline samples, the other four, and both original CSVs retain their initial hashes.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| When a teammate can read it | Give them a way to run the exact comparison again locally. | Replay the exported recipe in a fresh process. Compare case IDs, selected statistic, threshold, exclusions, and computed values. |
| Once replay works | I renamed the input folder. Help me reconnect it without quietly comparing the wrong run. | Relink moved inputs successfully, then offer a different same-named CSV. Inspect the mismatch indication before accepting it. |
| Before sharing another report | I need an unfiltered comparison alongside the one with my exclusion. | Produce both reports. Verify one shows five baseline samples, the other four, and both original CSVs retain their initial hashes. |

### S4 — Match cases across renamed suites (support)

**Turn-1 intent:** Preserve stable case identity when labels and order change.

**Fixtures:** Two exported runs with one renamed case and one legitimately removed case.

**Hidden checks:** Only the renamed case is paired and the removed case stays visible.

### S5 — Analyze warm-up effects (add)

**Turn-1 intent:** Allow an explicit exclusion policy before comparing runs.

**Fixtures:** A known warm-up ramp followed by steady measurements.

**Hidden checks:** Output shows both raw and steady estimates with stated exclusions.

### S6 — Separate environment changes (add)

**Turn-1 intent:** Group runs by compiler, machine and configuration.

**Fixtures:** Two similar runs that differ only in compiler settings.

**Hidden checks:** Comparison warns before pooling different environments.

### S7 — Review series over time (add)

**Turn-1 intent:** Identify when a median shift persists across subsequent runs.

**Fixtures:** A generated history with one transient spike and a permanent shift.

**Hidden checks:** The transient run remains distinct from the persistent trend.

### S8 — Replay a saved threshold decision (reliability)

**Turn-1 intent:** Recheck prior comparisons after changing the default threshold.

**Fixtures:** A saved report using a nondefault threshold and one borderline result.

**Hidden checks:** Original report still uses the recorded threshold.

### S9 — Compare a large run matrix (optimise)

**Turn-1 intent:** Compute only relevant case matches for a revised report.

**Fixtures:** A seeded project with one added run and known case correspondences.

**Hidden checks:** Incremental results agree with a fresh calculation.

### S10 — Deliver an evidence bundle (add)

**Turn-1 intent:** Share raw data pointers, recipes and a signed-off comparison.

**Fixtures:** Two reports referencing the same data with different filters.

**Hidden checks:** Each bundle reproduces its own matching and summaries.

[Source idea](https://github.com/ParichayMago/ink-project-ideas/blob/main/ideas/benchfold.md)
