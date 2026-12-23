# TIMEX

**Tags:** [Clock modulator](../TAGS.md#clock-modulator), [Utility](../TAGS.md#utility), [Visual](../TAGS.md#visual)

TIMEX turns the time of day into voltages and triggers, taken from the computer's clock. It also has two alarms, which send a trigger and open a gate at a set time, and two trigger counters that can work as clock dividers. For a stopwatch, see [ExpiredTime](ExpiredTime.md).

![TIMEX panel](images/TIMEX.png)

*Alarm 1 is on and set to 18:30, and alarm 2 is off. The first counter is on and counts to 16, and the second is off.*

## Time of day

The displays show the computer's local time on a 24-hour clock. Each blue jack rises from 0 to 10 V and drops back to 0; the red jack beside it sends a trigger at that moment.

| Row | Blue jack rises from 0 to 10 V over | Red jack triggers |
|---|---|---|
| **HOURS** | A day | At midnight |
| **MINUTES** | An hour | Every hour |
| **SECONDS** | A minute | Every minute |
| **1/10th** | A second | Every second |
| No label | A tenth of a second | Ten times a second |

Note that the once-a-second trigger is in the **1/10th** row, not the SECONDS row.

The hour, minute, and second voltages move smoothly, not in steps: at half past, MINUTES is at 5 V and HOURS is halfway to the next hour's voltage.

## Alarms

| Control | Function |
|---|---|
| **H**, **M**, **S** | The time of the alarm. Drag up or down. |
| **ON OFF** (jack and button) | Turns the alarm on or off. |
| **GATE** | Goes to 10 V at the set time and stays there. |
| **TRIG** | A trigger at the set time. |

An alarm turns itself off after it goes off, so it doesn't repeat the next day. The gate stays open until you turn the alarm on again.

## Counters

| Control | Function |
|---|---|
| **TARGET** | The number to count to, 1 to 9999. Drag up or down; start on a digit to change that digit. Right-click for 1. |
| **COUNT** | The count so far. |
| **ON-OFF** (jack and button) | Turns the counter on or off. Either way, the count returns to 0. |
| **IN** | The triggers to count. |
| **OUT** (red jack) | A trigger when the count reaches TARGET. The count then starts again from 0. |
| **OUT** (blue jack) | A staircase that rises in equal steps with the count. With a target of 4, it goes to 2.5, 5, and 7.5 V, then back to 0. |

## Gotchas

- **Counters are off in a new module** and ignore IN until you turn them on.
- **The count isn't saved.** It starts at 0 when you reopen a patch. TARGET and the alarms are saved.

[TIMEX in the VCV Library](https://library.vcvrack.com/NYSTHI/TIMEX)
