# EqualDivisionQuantizer

**Tags:** [Polyphonic](../TAGS.md#polyphonic), [Quantizer](../TAGS.md#quantizer)

EqualDivisionQuantizer quantizes 1 V/octave pitch to an equal temperament that you define with two numbers: how many steps, and the interval they divide. 12 divisions of 2 (an octave) is standard tuning, 19 of 2 is 19-tone equal temperament, and 13 of 3 divides an octave and a fifth into 13 steps. Neither number has to be whole.

It has one polyphonic quantizer and three mono ones, all with the same settings. For unequal scales, see [ScalaQuantizer](ScalaQuantizer.md).

![EqualDivisionQuantizer panel](images/EqualDivisionQuantizer.png)

*19 equal divisions of the octave. The first input is 0.6 V, and its output is 0.579 V, which is 11 steps above C4.*

## Controls

| Control | Function |
|---|---|
| First number | How many steps, from 0.1 to 99.99. Default 12. Click it and type. |
| **EQUAL DIVISIONS OF** | The interval to divide, as a frequency ratio from 1.2 to 99.99. 2 is an octave, 3 is an octave and a fifth. Default 2. |
| **CV** (upper) | Sets the number of steps: 1 V per step. |
| **CV** (lower) | Sets the ratio: 2 V is an octave, 3 V is an octave and a fifth. |
| **midinote map mode / pure quantize mode** | Chooses how input voltages select notes. See below. Default pure quantize mode. |
| Green display | The current step number, voltage, and frequency. |
| **OCTAVE** | Transposes the outputs by −4 to +8 octaves. Drag to change. |
| **TUNING** | Adds up to ±1.999 V to the outputs. Drag a digit to change it. |
| **IN**, **OUT 1** | Polyphonic quantizer. |
| **IN**, **OUT 2** to **4** | Mono quantizers. |

The CV inputs replace the typed numbers, and the last value stays when you unplug the cable.

## Quantizing modes

**Pure quantize mode** outputs a note close to the input voltage. <!-- bugs: (see Bugs). --> 0 V in is always 0 V out. The notes run from about −4 V to +6 V, and voltages beyond that give the lowest or highest note.

**Midinote map mode** turns each semitone of the input into one step of the scale, so that successive keys on a keyboard play successive steps.

In this mode, 0 V plays the lowest step, near −4 V, and lower voltages do too. With 12 divisions of 2, choose a **MIDINOTE MAP Voltage Offset** of +4.0V in the menu, and the notes come out as you play them. With other divisions, the same offset makes 0 V play the 49th step from the bottom. Adjust with OCTAVE and TUNING.

## Menu

- **MIDINOTE MAP Voltage Offset** adds 0 to 5 V to the input in midinote map mode. It has no effect in pure quantize mode.
- **USE Old Quantizing Mode** does nothing. <!-- bugs: See Bugs. -->

<!-- bugs
## Bugs

- **Pure quantize mode rounds down instead of to the nearest note.** In 12 divisions of 2, 0.08 V gives C (0 V), although C# is at 0.083 V. A note that's even slightly flat drops a whole step. Add half a step to the input with an offset module, such as [Scale and Offset](ScaleOffset.md): 0.042 V for 12 divisions of 2. Voltages that are already exact semitones come out correctly in 12 divisions of 2.
- **USE Old Quantizing Mode makes no difference.** Both settings give the same notes.
-->

## Gotchas

- **CV for the number of steps needs more than 10 V to reach 12 divisions.** A 0 to 10 V source covers 0.1 to 10 steps.
- **A new mode or voltage offset takes effect when the input voltage next changes.**
- **The outputs hold their last note** when an input is unplugged.

[EqualDivisionQuantizer in the VCV Library](https://library.vcvrack.com/NYSTHI/EqualDivisionQuantizer)
