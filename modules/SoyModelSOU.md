# SoyModelSOU

**Tags:** [Hardware clone](../TAGS.md#hardware-clone), [Logic](../TAGS.md#logic), [Random](../TAGS.md#random), [Sample and hold](../TAGS.md#sample-and-hold)

SoyModelSOU is a random voltage source with four generators and three flip-flops, based on the fluctuating, quantized, and stored sections of the Buchla 266 Source of Uncertainty. The two fluctuating sections run on their own clocks. The quantized and stored sections need a trigger for each new voltage.

[SOUUtils](SOU-UTILS.md) is a companion module for scaling, offsetting, and folding the outputs.

![SoyModelSOU panel](images/SoyModelSOU.png)

*Clocks are patched to the quantized and stored sections, with N at 3 and the stored skew turned toward high voltages. The first and third flip-flops are on, and the second is off.*

## Fluctuating random voltages

Each section picks a random voltage from 0 to 10 V at a regular rate. All values are equally likely.

| Control | Function |
|---|---|
| **PULSE** (orange jack) | Picks a new voltage on each trigger. While it's patched, the internal clock is off and TIME has no effect. |
| **TIME** | Rate of the internal clock, from one voltage every 20 seconds to 50 per second. Default 0.5, about 1.5 per second. |
| **HARD** | The random voltage, held until the next one. |
| **SMOOTH** (output) | A smoothed version of HARD. The two sections do this differently: see below. |
| **PROBABILTY** (spelled this way on the panel), **PROB.** | Controls the red and yellow outputs. It doesn't affect HARD or SMOOTH. |
| **PULSE** (red jack) | A trigger when a new voltage is picked, with the chance set by PROBABILITY. |
| **PULSE** (yellow jack) | A gate with the same chance. It stays high until a new voltage misses. |
| **SMOOTH** (knob and jack, section 2 only) | Speed of the smoothing in section 2. |

The CV jacks add 0.1 to the knob setting per volt.

The chance is a threshold on the HARD voltage. At 0.25, the red and yellow outputs respond only to voltages above 7.5 V, so they always coincide with the highest values.

<!-- graph: sou -->
<!-- fold -->
| TIME | New voltage every |
|---|---|
| 0 | 20 seconds |
| 0.25 | 4.8 seconds |
| 0.5 | 0.65 seconds |
| 0.75 | 40 ms |
| 0.9 to 1 | 20 ms |

### Smoothing

In section 1, SMOOTH glides to each new voltage in about three quarters of the time between voltages, then holds. It adapts to the TIME setting, or to the spacing of incoming triggers.

In section 2, SMOOTH is a lag that's independent of the rate. Turning the knob up makes it **faster**:

<!-- graph: sousmooth -->
<!-- fold -->
| SMOOTH knob | Time to cover 90% of a jump |
|---|---|
| 0 | Over 6 minutes |
| 0.25 | About 2 minutes |
| 0.5 (default) | 5 seconds |
| 0.75 | 0.65 seconds |
| 1 | 0.15 seconds |

If new voltages arrive faster than the lag can follow, the output stays near 5 V. With all the knobs at their defaults, it moves only a volt or two either way. Raise SMOOTH or lower TIME for a wider swing.

These times are for a 48 kHz sample rate. At 96 kHz they're half as long.

## Quantized random voltages

This section makes a fixed set of random notes and picks one from the set on each trigger, so the same notes keep coming back in random order.

| Control | Function |
|---|---|
| **PULSE** | Picks a new note for both outputs. |
| Knob marked **1** to **6** | N, the size of the sets. Default 4. Changing it makes new sets. |
| **CV** | Adds to N. <!-- bugs: See *Bugs*. --> |
| **2ᴺ** | Picks from a set of 2 to 64 different notes: 2, 4, 8, 16, 32, or 64. The notes are semitones between 0 and 8 V. |
| **N+1** | Picks from a set of 2 to 7 different whole voltages, from 0 to 9 V. Values in the middle of the range turn up in the set more often than those at the ends. |
| **DATA SET REPEATABLE** | When lit, a set can contain the same note more than once, so it may have fewer different notes. Takes effect the next time N changes. |

To get a new set of notes, turn N to another value and back.

## Stored random voltages

Each trigger at **PULSE** picks two voltages from 0 to 10 V, in 256 steps.

- The upper output is evenly distributed.
- The lower output is skewed by the knob. Fully counterclockwise, 80% of its voltages are in the lowest fifth of the range. Fully clockwise, 80% are in the highest fifth. In the middle, the distribution is even.

**CV** adds to the knob. 5 V moves it from the middle to fully clockwise, and −5 V to fully counterclockwise.

## Flip-flops

Each trigger switches the yellow output between 0 and 10 V.

<!-- bugs
## Bugs

- **The CV input of the quantized section is too weak.** 10 V raises N by only 1. Use the knob, or map it to a controller.
- **PROBABILITY is misspelled on the panel** as PROBABILTY.
-->

## Gotchas

- **The note sets aren't saved.** You get different notes each time you open the patch.
- **The flip-flops aren't saved.** They're all off when you open a patch.
- **Trigger inputs must return to 0 V or below** before they respond again.
- **Every input is mono.** Only the first channel of a polyphonic cable is used.

[SoyModelSOU in the VCV Library](https://library.vcvrack.com/NYSTHI/SoyModelSOU)
