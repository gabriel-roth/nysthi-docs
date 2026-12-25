# Modulo Magic

**Tags:** [Hardware clone](../TAGS.md#hardware-clone), [Polyphonic](../TAGS.md#polyphonic), [Utility](../TAGS.md#utility), [Waveshaper](../TAGS.md#waveshaper)

Modulo Magic is a voltage folder based on modulo arithmetic, inspired by the CGS Modulo Magic. As the input rises, the output drops by a fixed amount at regular intervals, up to nine times. It can turn a slow ramp into a run of smaller ramps, or keep a wide-ranging sequence within an octave.

![Modulo Magic panel](images/ModuloMagic.png)

*STEP SIZE is 2 V, INITIATION is 1 V, and STEPS is 5. The output drops by 1 V each time the input rises by 2 V. OFFSET is set to −.*

## Basic use

STEP SIZE and INITIATION are both 0 in a new module, so the input passes through unchanged. To fold a signal into a 1 V range:

1. Set **STEP SIZE** to 1 V, **INITIATION** to 1 V, and **STEPS** to 9.
2. Patch a signal from 0 to 10 V to **INPUT**.

The output now rises from 0 to 1 V and drops back to 0 each time the input passes another volt. With a pitch sequence, this keeps every note within one octave.

## Controls

| Control | Function |
|---|---|
| **INPUT** | Signal to fold. Polyphonic. |
| **OUTPUT MODULO** | Folded signal. |
| **INITIATION** | How far the output drops at each step, 0 to 10 V. Default 0 V. |
| **OFFSET** | Moves all the thresholds by 0 to 10 V. Default 0 V. |
| **+ −** (button above INITIATION) | **+**: the output drops at each step. **−**: it jumps up instead. |
| **+ −** (button above OFFSET) | **+**: the first step comes later. **−**: it comes earlier. |
| **VC** (jacks above the buttons) | Set INITIATION and OFFSET by voltage. They replace the knob and the + − button. |
| **STEP SIZE** | The distance between thresholds, −10 to +10 V. Default 0 V, which turns folding off. |
| **STEPS** | How many times the output can drop, 1 to 9. Default 1. |
| **VC SUB**, **VC ADD** (jacks and knobs) | Change STEP SIZE by voltage. The knobs set the amount, 0 to 1. Default 0. <!-- bugs: See Bugs. --> |

Beyond the last step, the output follows the input again.

<!-- graph: modulo -->
<!-- fold -->
| Input | INITIATION 1 V | INITIATION 0.5 V | INITIATION 1 V, set to − |
|---|---|---|---|
| 0.5 V | 0.5 V | 0.5 V | 0.5 V |
| 1.5 V | 0.5 V | 1 V | 2.5 V |
| 2.5 V | 0.5 V | 1.5 V | 4.5 V |
| 10 V | 1 V | 5.5 V | 19 V |

This table is for a STEP SIZE of 1 V and 9 STEPS.

A positive STEP SIZE folds only input voltages above the offset. A negative one folds only voltages below it. To fold both halves of a bipolar signal, set STEP SIZE to a positive value, set OFFSET to −, and turn it up to the signal's peak (5 V for a ±5 V LFO). The folded output then starts from −5 V.

<!-- bugs
## Bugs

- **VC SUB and VC ADD are swapped.** A positive voltage at VC SUB increases the step size, and at VC ADD it decreases it.
- **Voltage mode in the menu is only a heading.** There is nothing under it to choose.
-->

## Gotchas

- **INITIATION and STEP SIZE have the opposite roles from the hardware.** On the [CGS module](https://github.com/TuesdayNightMachines/CGS-Serge-Modular-Synth/blob/master/CGS%20Modulo%20Magic/CGS%20Modulo%20Magic%20Guide.md), INITIATION sets the threshold and STEP SIZE sets how much is subtracted.
- **The output isn't limited.** With INITIATION set to −, it can go far above 10 V.
- **The VC, VC SUB, and VC ADD inputs use only the first channel** of a polyphonic cable.
- **The menu's Voltage mode entry does nothing.** It's only a heading.

[Modulo Magic in the VCV Library](https://library.vcvrack.com/NYSTHI/ModuloMagic)
