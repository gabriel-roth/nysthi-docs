# ClockableDelay

**Tags:** [Delay](../TAGS.md#delay), [Effect](../TAGS.md#effect), [Hardware clone](../TAGS.md#hardware-clone)

ClockableDelay is a stereo delay with clock sync, ping-pong, and separate send and return jacks for the feedback path and the output. It can also freeze its contents into a loop and play backward. Times run from 1 millisecond to 3 minutes, so it can work as a simple looper. It's based on the 4ms Dual Looping Delay.

![ClockableDelay panel](images/ClockableDelay.png)

*Audio in the left input, with a time of 375 ms and feedback at half. Ping-pong mode is on, so the echoes alternate: right, left, right.*

## Basic use

1. Patch audio to **in L**, or a stereo pair to **in L** and **in R**.
2. Listen to both **out L** and **out R**, because ping-pong mode is on by default.
3. Set **TIME**, or tap **TAP-CLK** four times in tempo.
4. Raise **FEEDBACK** for more repeats.

## Reading the displays

Red numbers are your settings. The green number under each one is the result after CV. To change a red number, drag up or down on it. The digit where you start sets the step: the rightmost is the finest, and each digit to the left moves ten times faster. Right-click to restore the default.

## Controls

| Control | Function |
|---|---|
| **PING-PONG MODE** | Swaps sides on every echo. The first echo of a left input comes from the right. On by default. |
| **IN-GAIN** | Level going into the delay, 0 to 2. Default 1. It doesn't affect the dry signal. |
| **FEEDBACK** | 0 for a single echo, 1 for endless repeats. Default 0. |
| **TIME** | Delay time in seconds. Default 0.1. |
| **MULT** | Multiplies TIME, 0.0001 to 32. Default 1. |
| **TAP-CLK** button | Tap four times to set TIME. |
| **HOLD** | Loops what's in the delay. See *HOLD and REV*. |
| **REV** | Plays the delay backward. See *HOLD and REV*. |
| **DRY-WET** | Dry/wet mix. Default half. |
| Knob under each **CV** jack | CV amount. The middle (1) gives the amounts below, and maximum doubles them. |

| Input | Function |
|---|---|
| **in L**, **in R** | Audio inputs. Left isn't copied to right. |
| **CV** (IN-GAIN) | Bipolar. Adds 0.2 per volt. |
| **CV** (FEEDBACK) | Bipolar. Adds 0.2 per volt. It can push feedback up to 1.1, where the echoes grow. |
| **CV** (TIME) | Changes the time. See *Time CV*. |
| **TAP-CLK** | Sets TIME from a clock. |
| **HOLD**, **REV** | A trigger turns each one on or off, like its button. |

| Output | Function |
|---|---|
| **TAP-CLK** (red jack) | A pulse once per delay time, multiplier included. |
| **out L**, **out R** | The dry/wet mix. |

## Clocking the time

Patch a clock to the TAP-CLK input. TIME becomes the time between pulses, and MULT applies on top, so 0.5 gives echoes twice as fast as the clock and 3 gives one every three pulses. It takes four pulses to set the time, and three to follow a tempo change. The time stays when the clock stops.

The TAP-CLK output runs at the delay's rate, but its pulses aren't aligned with the incoming clock's.

## Time CV

The menu sets how voltage changes the time.

<!-- graph: clockable -->

| Mode | Effect | 0.1 s with 1 V | With 2 V |
|---|---|---|---|
| **Old style** (default) | Adds 20% of the time for every volt | 0.12 s | 0.14 s |
| **Exponential** | Halves the time for every volt | 0.05 s | 0.025 s |
| **Inverse Exponential** | Doubles the time for every volt | 0.2 s | 0.4 s |
| **Logaritmic** | Adds a lot at first, then less and less | 0.4 s | 0.58 s |
| **Linear** | Adds 1 s for every volt | 1.1 s | 2.1 s |

Only Old style responds to negative voltages, which shorten the time.

## HOLD and REV

**HOLD** repeats the last stretch of sound, one delay time long, at a constant level, and ignores the inputs. Changing TIME changes the length of the loop.

**REV** plays short pieces of the sound backward as new sound comes in, each about half the delay time long. With HOLD on as well, the whole loop plays backward.

To use ClockableDelay as a looper, set the loop length with TIME or a clock and turn FEEDBACK to 0 and DRY-WET to maximum. Play a phrase, then press HOLD when you've finished it.

## Send and return

There are two insert points for other effects. The outer jacks are the sends and the inner jacks are the returns. A cable in a return replaces the signal at that point.

| Jacks | Signal |
|---|---|
| **FEEDBACK SEND-RETURN** | The feedback path, so an effect here is applied again on every repeat. |
| **SEND-RETURN** | All the echoes, just before DRY-WET, so an effect here is applied once. |

## Menu

**Delay CV Input Mapping Modes** picks one of the five modes above.

## Gotchas

- **Triggers respond to any voltage except 0 V.** TAP-CLK, HOLD, and REV fire at 0.1 V, or at a negative voltage, and don't fire again until the signal is exactly 0 V. Use clean triggers, not an LFO or a noisy signal.
- **HOLD, REV, and the sound in the delay aren't saved with the patch.**
- **The longest time depends on the sample rate:** 3 minutes at 48 kHz, but 45 seconds at 96 kHz.
- **Echoes clip at ±20 V**, so feedback above 1 distorts instead of growing without limit.
- **Only the first channel of a polyphonic cable is used.**

[ClockableDelay in the VCV Library](https://library.vcvrack.com/NYSTHI/ClockableDelay)
