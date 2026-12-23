# ExpiredTime

**Tags:** [Utility](../TAGS.md#utility), [Visual](../TAGS.md#visual)

ExpiredTime is a stopwatch with a display large enough to read from across a room. It shows hours, minutes, seconds, and milliseconds, and has three alarms that send a trigger when the timer reaches a set time.

For the time of day instead of elapsed time, see [TIMEX](TIMEX.md).

![ExpiredTime panel](images/ExpiredTime.png)

*The timer is running. The alarms are set to 5 minutes, 10 minutes, and 1 hour.*

## Controls

| Control | Function |
|---|---|
| **START-CONTINUE** (jack and button) | Starts, pauses, or continues the timer. |
| **START-CONTINUE** output | A trigger each time you start, pause, or continue. |
| **RESET** (jack and button) | Sets the time to zero. If the timer is running, it keeps running. |
| **RESET** output | A trigger at each reset. |
| **ALARM 1** to **3**: **H**, **M**, **S** | The time of the alarm. Drag up or down to set each number. |
| **ALARM** outputs | A trigger when the timer reaches the time. |

## Menu

| Item | Function |
|---|---|
| **Restart Timer on open** | Starts the timer from zero when you open the patch. Off by default. |

<!-- bugs
## Bugs

- **Alarms 2 and 3 work only if alarm 1 is set.** With alarm 1 at 00:00:00, none of them fire. Set alarm 1 even if you don't use its output.
-->

## Gotchas

- **Clicking an alarm number sets it to 0.** Every drag starts again from zero, and a stray click clears the number.
- **Once alarm 1 is set, an unused alarm 2 or 3 fires at zero:** as soon as the timer starts, and after every reset. Leave its output unpatched, or set it to a time you won't reach.
- **The elapsed time isn't saved.** When you reopen a patch, the timer is at zero. The alarm times are saved.
- **Changing Rack's sample rate sets the timer to zero.**
- **The light stays on while the timer is paused.** Look at the display to see whether it's running.
- **The two inputs need more than 1 V.**

[ExpiredTime in the VCV Library](https://library.vcvrack.com/NYSTHI/ExpiredTime)
