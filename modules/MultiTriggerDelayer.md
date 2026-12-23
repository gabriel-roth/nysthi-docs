# ELSKER

**Tags:** [Delay](../TAGS.md#delay), [Utility](../TAGS.md#utility)

ELSKER is twelve trigger delays with adjustable gate lengths. When a row is triggered, it waits for its **delay** and then opens a gate for its **duration**. A global trigger starts every active row at once, so you can lay out a series of events on a timeline.

With a clock patched in, the times are in beats instead of seconds. [RAEL](RAEL.md) is a larger version that adds random variation, looping, and triggers at the start and end of each gate.

![ELSKER panel](images/MultiTriggerDelayer.png)

*Four rows make a series of gates after each GLOBAL trigger, and row 4's gate is open. The other eight rows are turned off.*

## Basic use

1. Drag **DELAY** and **DURATION** in the first few rows.
2. Patch each row's **GATE OUT** to whatever it should control.
3. Turn off **ACTIVATE** on the rows you don't use.
4. Send a trigger to **GLOBAL**.

## Controls

Each of the twelve rows has:

| Control | Function |
|---|---|
| **TRIG** (button and jack) | Starts this row. |
| **ACTIVATE** (button and jack) | Turns the row on or off. When off, it ignores triggers; a gate already in progress finishes. All on by default. |
| **DELAY** | Time from the trigger to the gate, 0 to 999.999 seconds. Default 0. |
| **DURATION** | Length of the gate, 0.001 to 999.999 seconds. Default 0.001. |
| **GATE OUT** | 10 V while the gate is open. |

Drag the displays up or down. Start on a digit to change that digit. Right-click for the default.

A trigger that arrives while a row is waiting or its gate is open starts the row again.

The controls at the top affect all rows:

| Control | Function |
|---|---|
| **GLOBAL** (button and jack) | Starts every active row. |
| **CLOCK-IN** | Makes the times follow a clock. See below. |
| **ms**, **bpm** | Time between clock pulses, and the tempo. |
| **ONE SHOT** | On: only the first GLOBAL trigger works, until you use RESET. The TRIG inputs still work. |
| **RESET** (button and jack) | Closes all gates and cancels all delays in progress. |

## Following a clock

With a cable in CLOCK-IN, DELAY and DURATION are multiplied by the time between clock pulses. With a clock at 120 BPM (0.5 seconds between pulses), a delay of 0.5 is 0.25 seconds and a delay of 4 is 2 seconds.

## Randomize

Rack's Randomize command gives every row new times, between zero and twice the current ones. A delay of 0 becomes a very short one.

<!-- bugs
## Bugs

- **Long times are inaccurate.** Up to about two minutes, they're within half a percent. A delay of 200 seconds ends 1 second early, one of 400 seconds ends 12 seconds late, and gate lengths can be off by nearly 10%. For a long wait, chain rows: patch one row's GATE OUT to the next row's TRIG and keep each delay under two minutes.
- **Times are wrong for the first few clock pulses.** After the clock starts, or starts again after a pause, delays can be far too long for about four pulses. After a tempo change it takes about three. Let the clock run for a few beats first.
-->

## Gotchas

- **Nothing happens if CLOCK-IN has a cable but no clock has arrived yet.** Unplug it to go back to seconds.
- **The trigger inputs need more than 1 V.**

[ELSKER in the VCV Library](https://library.vcvrack.com/NYSTHI/MultiTriggerDelayer)
