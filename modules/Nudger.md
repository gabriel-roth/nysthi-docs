# Nudger

**Tags:** [Expander](../TAGS.md#expander), [Sequencer](../TAGS.md#sequencer)

Nudger is an expander for [Programmer](Programmer.md), the 16-stage sequencer. It rotates Programmer's knob settings from stage to stage, one row at a time or all together, and adds CV to its outputs before the quantizer.

![Nudger panel](images/Nudger.png)

*Nudger has no settings of its own. Everything it changes is on the Programmer beside it.*

## Basic use

1. Place Nudger directly against a Programmer, on either side, with no gap.
2. Press the **>>** button in the second group from the top. All 16 values in Programmer's row A move one stage to the right, and stage 16's value goes to stage 1.

## Controls

The panel has five groups with the same layout. The top one moves all four of Programmer's rows, and the four below it move rows A, B, C, and D, in that order.

| Control | Function |
|---|---|
| **<<** (jack and button) | Moves the values one stage to the left. The value on stage 1 goes to stage 16. |
| **>>** (jack and button) | Moves the values one stage to the right. The value on stage 16 goes to stage 1. |
| Blue jack | How many stages each nudge moves. See below. |

At the bottom, **CV ADD**:

| Jack | Function |
|---|---|
| **A**, **B**, **C**, **D** | Adds its voltage to that Programmer output. |
| Center | Adds its voltage to all four outputs. |

The voltage is added before Programmer's quantizer, so the result stays in the chosen scale.

## Nudging by more than one stage

A voltage at the blue jack sets the distance, one stage per semitone (1/12 V). It is read at the moment of the nudge.

| Voltage | Distance |
|---|---|
| Not patched, 0 V, or negative | 1 stage |
| 1 semitone | 1 stage |
| 2 semitones | 2 stages |
| 15 semitones | 15 stages |
| 16 semitones | 1 stage, and the count starts over |

The voltage at the top group's blue jack is also added to those of the four groups below it.

<!-- bugs
## Bugs

- **Some exact semitones move one stage too few:** 5, 7, 10, and 14 semitones. Add about 0.03 V, for example with [Scale and Offset](ScaleOffset.md).
-->

## Gotchas

- **Nudging turns Programmer's real knobs.** No copy of the original is kept. To undo a nudge, nudge the other way.
- **Only one Nudger works per Programmer.** With one on each side, the left one is used. A Nudger attached to another Nudger does nothing.
- **Polyphonic cables at CV ADD are summed**, and the sum isn't limited, so an output can go above 10 V.

[Nudger in the VCV Library](https://library.vcvrack.com/NYSTHI/Nudger)
