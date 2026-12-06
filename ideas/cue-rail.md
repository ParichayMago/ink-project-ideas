# Cue Rail

**Live sound and theatre.** A stage manager moving between rehearsal and performance needs to see exactly which cue is next. Build a local cue desk for rehearsal using simulated outputs.

## Practice fixture

Create three simulated cues in order: House, Rain, Bell. Make Rain two seconds long. Log cue events so checks can compare what actually fired.

## Milestone map

1. [Run a rehearsal](#milestone-1-run-a-rehearsal)
2. [Revise the running order](#milestone-2-revise-the-running-order)
3. [Call a timed sequence](#milestone-3-call-a-timed-sequence)

## Milestone 1. Run a rehearsal

**Done when** — Advance a three-cue list while keeping current, next, and completed cues legible.

| Turn | When to use it | Example prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Open | I keep losing my place in rehearsal. Make me a little cue desk I can run from the keyboard. | Load House, Rain, Bell. Advance once and identify both the fired cue and the next one without inspecting a log. |
| 2 | After stepping through once | Rehearsal stopped halfway. I want to return to Rain without firing it yet. | Move the selection back to Rain. Confirm the output log stays unchanged until the operator explicitly fires it. |
| 3 | Once selection is separate | What happens if my finger rests on Go a bit too long? | Hold Go for one second. Check the event log for one firing, then release and press once to fire again. |
| 4 | When single presses behave | At the end of the list I need to know the show is over. | Fire Bell and press Go again. Check for a clear end state and precisely one Bell event. |

## Milestone 2. Revise the running order

**Done when** — Edit a show during rehearsal while preserving the operator’s place.

| Turn | When to use it | Example prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Open | The director keeps inserting cues while we rehearse. Let me revise the list without starting over. | Fire House, insert Wind before Bell, and verify Rain remains next and the log still contains only House. |
| 2 | After inserting Wind | Two cues can have the same name. I need to move the right one. | Add a second Rain and move only that entry. Confirm order by firing the two separately and comparing their stable identities. |
| 3 | After reordering | I sometimes drag the wrong cue. Let me recover the order I just had. | Undo one move. Compare cue identities, order, and the currently armed cue before and after undo. |
| 4 | When the revised order is right | Can tomorrow’s rehearsal start with this version of the show? | Save and reopen. Verify the new order, cue durations, and that loading the show produces zero output events. |

## Milestone 3. Call a timed sequence

**Done when** — Pause and recover a short automatic sequence with predictable output.

| Turn | When to use it | Example prompt | What to check afterward |
| --- | --- | --- | --- |
| 1 | Open | Rain should lead into Bell automatically after two seconds. Let me rehearse that transition. | Trigger Rain. Compare timestamps in the log with the configured delay and verify Bell fires once. |
| 2 | When the timer works | Sometimes the director calls hold just before Bell. | Pause halfway through the delay, wait beyond two seconds, and check Bell has not fired. Resume and measure the remaining delay. |
| 3 | After a successful hold | If I take Bell manually while waiting, I don’t want a second Bell. | Fire Bell manually before the timer expires. Wait through the old deadline and count one Bell event. |
| 4 | Once timing is reliable | After rehearsal I want to see where our actual timing differed from the sheet. | Run one held and one uninterrupted sequence. Verify the exported log distinguishes hold, resume, manual, and automatic events. |

[Back to all projects](../README.md)
