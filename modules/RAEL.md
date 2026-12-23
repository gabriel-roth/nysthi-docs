# RAEL

**Tags:** [Clock generator](../TAGS.md#clock-generator), [Delay](../TAGS.md#delay), [Random](../TAGS.md#random), [Utility](../TAGS.md#utility)

RAEL is twelve trigger delays with adjustable gate lengths, an expanded version of [ELSKER](MultiTriggerDelayer.md). When a row is triggered, it waits for its **delay** and then opens a gate for its **duration**, both in seconds or clock beats. RAEL adds:

- Random variation of both times, from slight to extreme.
- A **LOOP** button for each row, which turns it into a clock or a repeating gate.
- **SEQUENCE**, in which each row starts the next.
- Triggers at the start and end of every gate.

![RAEL panel](images/RAEL.png)

*Row 1 loops, with up to 20% variation in its delay. Row 3's duration varies by up to 50%. The lower eight rows are off.*

## Controls

Each of the twelve rows has:

| Control | Function |
|---|---|
| **TRIG** (button and jack) | Starts this row. |
| **ACTIVATE** (button and jack) | Turns the row on or off. When off, it ignores triggers; a gate already in progress finishes. All on by default. |
| **DELAY secs** | Time from the trigger to the gate, 0 to 999.999 seconds. Default 0. |
| **PROB %** (first) | How steady the delay is. See *Random variation*. |
| **COMPUTED** | The delay (top) and duration (bottom) used this time, but at an eighth of the real value. <!-- bugs: See *Bugs*. --> |
| **DURATION secs** | Length of the gate, 0.001 to 999.999 seconds. Default 0.001. |
| **PROB %** (second) | How steady the duration is. |
| **GATE** | 10 V while the gate is open. |
| **SOG** | A trigger at the start of the gate. |
| **EOG** | A trigger at the end of the gate. |
| **LOOP** | Starts the row again when its gate ends. |

Drag the displays up or down. Start on a digit to change that digit. Right-click for the default.

The controls at the top affect all rows:

| Control | Function |
|---|---|
| **GLOBAL TRIG** (button and jack) | Starts every active row. |
| **RESET** (button and jack) | Closes all gates, cancels all delays in progress, and stops loops and sequences. |
| **1 SHOT** | On: only the first GLOBAL TRIG works, until you use RESET. The TRIG inputs still work. |
| **CLOCK-IN** | With a cable here, the times are in clock beats instead of seconds. A delay of 0.5 is half a beat. |
| **ms**, **bpm** | Time between clock pulses, and the tempo. |
| **GATE** (top) | On while any row's gate is open. |
| **SOG**, **EOG** (top) | Start and end triggers of the row that was triggered last. |
| **SEQUENCE** | Each row starts the next when its gate ends. After row 12 comes row 1. |

## Random variation

Despite its name, **PROB %** doesn't set the chance that a gate happens: every trigger gives a gate. It sets how close the time stays to the number you entered. At 1.00 the time is exact. Below that, a new time is picked at random for every gate:

| PROB % | A 1-second setting becomes |
|---|---|
| 1.00 | 1 second |
| 0.90 | 0.9 to 1.1 seconds |
| 0.50 | 0.5 to 1.5 seconds |
| 0.00 | 0 to 2 seconds |

The average stays at the time you set.

## Looping and sequencing

A looping row needs one trigger to start. Its cycle is the delay plus the duration. To stop it, turn LOOP off, or use RESET; the row then waits for a new trigger. If you turn ACTIVATE off instead, the row pauses after the current gate and starts again as soon as you turn it back on.

For a sequence, turn SEQUENCE on and trigger row 1. All twelve rows take part. Don't use GLOBAL TRIG to start it, because that starts all the rows at once.

## Menu

| Item | Function |
|---|---|
| **Use Text Fields** | Replaces the DELAY and DURATION displays with boxes you type into. Off by default. |
| **WONKINESS Recover** | Keeps a looping row in time on average. See below. Off by default. |
| **WONKINESS Recover LOOP count** | How many loops make up one group: 2, 4, 8, 16, or 32. Default 4. |

A loop with random variation drifts further and further from the beat. With **WONKINESS Recover** on, the last loop in every group is made longer or shorter so that the whole group takes the right time. For example, with a delay and duration of 0.5 seconds each and a count of 4, the individual loops vary, but every fourth one ends on a multiple of 4 seconds.

## Randomize

Rack's Randomize command gives every row new times, between zero and twice the current ones, and new PROB % values anywhere from 0 to 1.

<!-- bugs
## Bugs

- **COMPUTED shows an eighth of the real time.** A delay of 1 second appears as 0.125. The gates themselves are timed correctly. Multiply by 8 to get seconds.
- **SEQUENCE runs slow.** Each step takes about 0.008 seconds longer than it should, which adds up to about a tenth of a second per round of twelve. If it has to stay in time, leave SEQUENCE off and patch each row's EOG to the next row's TRIG, which adds no delay.
- **EOG is too short while a row loops.** The trigger lasts only a fraction of a millisecond, and some modules miss it. Use SOG instead.
- **Long times are inaccurate.** Beyond about two minutes, delays and durations can be off by up to 10%. See [ELSKER](MultiTriggerDelayer.md#bugs).
- **Times are wrong for the first few clock pulses** after a clock starts or restarts. Let it run for a few beats first.
-->

## Gotchas

- **An inactive row stops a sequence.** The sequence waits there, and goes on when you activate the row. To use fewer than twelve steps, patch the last row's EOG to row 1's TRIG and turn off the rows after it.
- **WONKINESS Recover can't fix very low PROB % values.** Near 0, the first loops of a group sometimes take longer than the whole group should.
- **Nothing happens if CLOCK-IN has a cable but no clock has arrived yet.**
- **The trigger inputs need more than 1 V.**

[RAEL in the VCV Library](https://library.vcvrack.com/NYSTHI/RAEL)
