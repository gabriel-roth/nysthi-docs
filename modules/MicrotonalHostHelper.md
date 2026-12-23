# MicrotonalHostHelper

**Tags:** [Polyphonic](../TAGS.md#polyphonic), [Quantizer](../TAGS.md#quantizer), [Utility](../TAGS.md#utility)

MicrotonalHostHelper lets you play microtonal pitches on an instrument that only accepts semitones, such as a plugin in VCV Host. It splits a 1 V/octave pitch into the nearest semitone and a pitch bend voltage that makes up the difference. It's polyphonic.

![MicrotonalHostHelper panel](images/MicrotonalHostHelper.png)

*The input is a pure major third, 0.322 V. The nearest semitone is E at 0.333 V, so the deviation is −0.011 V, or 14 cents flat.*

## Basic use

1. Patch a pitch from a microtonal quantizer, such as [ScalaQuantizer](ScalaQuantizer.md), to **QUANTIZED INPUT**.
2. Patch **QUANTIZED 1/12v TO CV HOST** to the instrument's 1 V/octave input.
3. Patch one of the **PITCH BEND VOLTAGE** outputs to the instrument's pitch bend. Set the instrument's bend range to match: 12 semitones or 1 semitone.

## Controls

| Control | Function |
|---|---|
| **QUANTIZED INPUT** | Pitch at 1 V/octave. |
| **IN CV VOLTAGE** | Shows the input voltage of the first channel. |
| **QUANTIZED 1/12v TO CV HOST** | The nearest semitone. |
| **CV VOLTAGE DEVIATION** | Shows the difference between the input and the nearest semitone on the first channel, in volts. |
| **+− 12 semitones** | Pitch bend for a range of 12 semitones: 5 V bends up an octave. |
| **+− 1 semitone** | Pitch bend for a range of 1 semitone: 5 V bends up a semitone. |

The deviation is never more than half a semitone, so the 1 semitone output stays within ±2.5 V, and the 12 semitones output within about ±0.21 V. Use the 1 semitone range if the instrument has one, because it uses more of the pitch bend's resolution.

## Gotchas

- **With polyphonic cables, the instrument has to bend each voice separately.** If one pitch bend applies to all its voices, use one instrument per voice.

[MicrotonalHostHelper in the VCV Library](https://library.vcvrack.com/NYSTHI/MicrotonalHostHelper)
