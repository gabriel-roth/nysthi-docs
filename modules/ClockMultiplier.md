# ClockMultiplier

**Tags:** [Clock modulator](../TAGS.md#clock-modulator)

ClockMultiplier makes three clocks from one, each multiplied or divided by its own factor from 0.01 to 99.9999. The factors can be fractional: at 1.5, for example, an output gives three pulses for every two.

It measures the time between incoming pulses and then runs its own clocks at the resulting speeds. Each output also has a 1 V/octave voltage for its frequency.

![ClockMultiplier panel](images/ClockMultiplier.png)

*A 2 Hz clock (120 BPM) multiplied by 1, 2, and 1.5.*

## Basic use

1. Patch a clock to **CLK IN**.
2. Press **ACTIVE**. Nothing comes out until you do.
3. Drag the red number in each section to set the multiplier.
4. Take the new clocks from the red jacks.
5. If you change the tempo while it runs, send a trigger to **SYNC** to line the outputs up again.

## Controls

| Control | Function |
|---|---|
| **CLK IN** | The clock to work from. |
| **clock valid** | Lit when the tempo has been measured. |
| Upper green display | Tempo of the incoming clock in Hz and BPM. |
| **RESET** (jack and button) | Forgets the tempo and measures it again. |
| **ACTIVE** (jack and button) | Turns the outputs on or off. Off by default. |
| **DIVIDER** | Off: the three numbers multiply. On: they divide. Applies to all three. |
| **SYNC** (jack and button) | Lines the outputs up with the next incoming pulse. |

Each **CLK OUT** section has:

| Control | Function |
|---|---|
| Red display | The multiplier or divisor, 0.01 to 99.9999. Defaults 1, 2, and 3. Drag up or down; the farther left you start, the coarser the change. Right-click for the default. |
| Green display | Tempo of this output. |
| Red jack | The clock, as 10 V, 1 ms triggers. |
| Blue jack | The frequency of this clock as a 1 V/octave voltage. |

Outputs begin on the third incoming pulse. With a steady clock they stay lined up with it.

At the blue jacks, 0 V is middle C (262 Hz), so ordinary clock speeds are far below 0: 2 Hz is about −7 V. The voltage is useful mostly for audio-rate clocks, or for an LFO that takes 1 V/octave with the same zero point.

## Menu

| Item | Function |
|---|---|
| **No CLOCK OUT If No CLOCK IN Connected** | Silences the outputs when nothing is plugged into CLK IN. Off by default. |

<!-- bugs
## Bugs

- **After a tempo change, the outputs have the right speed but fall off the beat.** They stay off the beat until you use SYNC. The same happens when a clock stops and starts again.
- **RESET can also leave the outputs off the beat.** Press SYNC afterward.
-->

## Gotchas

- **The outputs keep running when the clock stops or is unplugged.** The menu item silences them only when the cable is removed. If the clock stops but stays patched, switch ACTIVE off.

[ClockMultiplier in the VCV Library](https://library.vcvrack.com/NYSTHI/ClockMultiplier)
