# Benchfold

**Developer tooling.** A maintainer has several short benchmark runs and wants to tell a repeatable slowdown from one bad sample. Build a local comparison tool that keeps raw observations within reach.

## Practice fixture

Use CSV rows with run, case, sample, duration, and unit. For case parse, baseline durations are 10, 10, 10, 10, 60 ms; candidate durations are 12, 12, 12, 12, 12 ms. Include a second case present on only one side.

## Milestone map

1. [Compare two runs](#milestone-1-compare-two-runs)
2. [Test an interpretation](#milestone-2-test-an-interpretation)
3. [Share a reproducible finding](#milestone-3-share-a-reproducible-finding)

## Milestone 1. Compare two runs

**Done when** — Inspect matched raw samples alongside honest summaries.

| Turn | When to use it | Example prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Open | I have two benchmark runs and two different stories about which one got slower. Help me look at the evidence. | Compare parse. The medians are 10 and 12 ms, while the means are 20 and 12 ms. Check labels and the direction of change for each. |
| 2 | After seeing the summaries | I want to inspect the actual observation pulling the baseline average around. | Drill into the 60 ms value. Match its run, case and sample ID to the original CSV row. |
| 3 | When the outlier is visible | One case only exists in the new run. I don’t want to read that as a huge speedup. | Inspect the unmatched case. Confirm it appears as unmatched with its observed value and no invented baseline or percentage. |
| 4 | Once cases match correctly | What happens when someone saves the second run in microseconds? | Convert 12 ms to 12,000 µs in the candidate file. Verify both summaries and relative changes match the millisecond version. |

## Milestone 2. Test an interpretation

**Done when** — Explore how robust a comparison is to a particular sample or threshold.

| Turn | When to use it | Example prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Open | Let me see how much my conclusion depends on one slow sample. | Temporarily exclude the baseline 60 ms observation. The baseline mean and median both become 10 ms, and the original row remains recoverable. |
| 2 | After excluding a sample | I want to see that an exclusion is in effect even after I leave this case. | Switch cases and return. Check the exclusion indicator, sample count of four, and exact excluded ID. |
| 3 | When the changed result is clear | Can I flag cases with a median slowdown of 20 percent or more? | Test candidates with medians of 11.9, 12.0 and 12.1 ms against 10. Expect only the last two to qualify. |
| 4 | After setting a threshold | Some timers report zero for very short work. Show me what that does to a percentage. | Set the baseline median to zero. Check the absolute difference is still readable and the percentage is explicitly unavailable. |

## Milestone 3. Share a reproducible finding

**Done when** — Export a small report that a teammate can reproduce from the same inputs.

| Turn | When to use it | Example prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Open | I want to paste the result into a code review and explain why I believe it. | Export the parse comparison. Verify it names the statistic, units, counts and exclusions, and that its numbers match the active view. |
| 2 | When a teammate can read it | Give them a way to run the exact comparison again locally. | Replay the exported recipe in a fresh process. Compare case IDs, selected statistic, threshold, exclusions, and computed values. |
| 3 | Once replay works | I renamed the input folder. Help me reconnect it without quietly comparing the wrong run. | Relink moved inputs successfully, then offer a different same-named CSV. Inspect the mismatch indication before accepting it. |
| 4 | Before sharing another report | I need an unfiltered comparison alongside the one with my exclusion. | Produce both reports. Verify one shows five baseline samples, the other four, and both original CSVs retain their initial hashes. |

[Back to all projects](../README.md)
