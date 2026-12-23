# SOUUtils

**Tags:** [Attenuator](../TAGS.md#attenuator), [Dual](../TAGS.md#dual), [Polyphonic](../TAGS.md#polyphonic), [Sample and hold](../TAGS.md#sample-and-hold), [Utility](../TAGS.md#utility)

SOUUtils is a set of polyphonic CV utilities designed to go with [SoyModelSOU](SoyModelSOU.md). It has two attenuverters with offset, two octave folders, and two four-stage analog shift registers that can be joined into one with eight stages.

![SOUUtils panel](images/SOU-UTILS.png)

*The first scaler inverts and halves its input, then adds 5 V. The second leaves the scale at 1 and subtracts 5 V. The first octave folder keeps its output between 2 and 3 V.*

## Scaler - offsetter 1 & 2

| Control | Function |
|---|---|
| **in** | Signal input. If nothing is patched, the output is the offset voltage. |
| **scale** | Multiplies the input by −2 to 2. Default 1. |
| **offset** | Adds −10 to 10 V. Default 0. |
| **cv** under scale | Adds to the scale: 10 V adds 1. The total is limited to ±2. |
| **cv** under offset | Adds its voltage to the offset. The total is limited to ±10 V. |
| **out** | The input times the scale, plus the offset. It isn't limited: 10 V at a scale of 2 with a 10 V offset gives 30 V. |
| Lights | Show whether the scale and offset are positive or negative, including CV. |

## Octave folder 1 & 2

An octave folder adds or subtracts 1 V at a time until the voltage is between **min** and **max**. It keeps the note and changes the octave, which makes it useful after the **2ᴺ** output of SoyModelSOU.

**min** goes from 0 to 9 V and **max** from 1 to 10 V, in whole volts. If max isn't higher than min, max is used and min becomes 1 V less. Voltages exactly at min or max are left alone.

## ASR 1 & 2

Each **pulse** stores the voltage at **in** in stage 1 and moves the previous voltages along to stages 2, 3, and 4.

If nothing is patched to the **pulse** input of ASR 2, the two registers work as one with eight stages, and ASR 2 continues where ASR 1 leaves off. In that case the **in** jack of ASR 2 does nothing. To use the registers separately, patch both pulse inputs.

## Polyphony

Each output has as many channels as its signal input. Mono CV applies to every channel. If polyphonic CV has fewer channels than the signal, the missing channels count as 0 V.

<!-- bugs
## Bugs

- **Audio is badly distorted.** The module updates only once every 16 samples (3,000 times a second at 48 kHz), so audio picks up loud aliasing. Use [Dual Processor](DualProcessor.md) for audio.
- **An infinite voltage at an octave folder freezes the module, and Rack with it.** This can happen only if another module in the patch is faulty.
-->

## Gotchas

- **The shift registers aren't saved.** They're empty when you open a patch.
- **pulse must return to 0 V or below** before it responds again, and it can miss triggers shorter than 16 samples.
- **An octave folder holds its last voltage** when you unplug its input.
- **Initialize keeps the contents of the shift registers.** To clear them, disconnect in and send four triggers, or eight if the registers are joined.

[SOUUtils in the VCV Library](https://library.vcvrack.com/NYSTHI/SOU-UTILS)
