# Dual Processor

**Tags:** [Attenuator](../TAGS.md#attenuator), [Dual](../TAGS.md#dual), [Hardware clone](../TAGS.md#hardware-clone), [Mixer](../TAGS.md#mixer), [Polyphonic](../TAGS.md#polyphonic), [Utility](../TAGS.md#utility)

Dual Processor is a pair of identical, independent mixers for CV or audio. Each one sums three inputs through attenuverters, then adds an offset. It's based on the CGS Dual Processor.

![Dual Processor panel](images/DualProcessor.png)

*The top half mixes half of IN-1 with a quarter of IN-2, inverted, and adds 1 V. The bottom half inverts IN-1 and adds 5 V.*

## Controls

| Control | Function |
|---|---|
| Knob marked **−5** and **+5** | Offset: adds −5 to 5 V. Default 0. |
| **IN-1**, **IN-2**, **IN-3** | Signals to mix. |
| Knob beside each input | Attenuverter, −1 to 1. Default 0 (off). |
| **OUTPUT** | The sum of the inputs and the offset. With nothing patched, the offset alone. |

## Polyphony

The output has as many channels as the input with the most. The offset is added to every channel.

<!-- bugs
## Bugs

- **Voltage mode in the menu is only a heading.** There is nothing under it to choose.
- **The tooltips are misleading.** Every knob is called "Attenuverter" and shown in volts. The input knobs are really multipliers, and the −5 to +5 knob is an offset.
-->

## Gotchas

- **A new module is silent.** All the input knobs start at 0.
- **A mono input goes only to channel 1 of a polyphonic mix.** It isn't copied to the other channels.
- **The output is not limited.** Three 10 V inputs at full with a 5 V offset give 35 V.

[Dual Processor in the VCV Library](https://library.vcvrack.com/NYSTHI/DualProcessor)
