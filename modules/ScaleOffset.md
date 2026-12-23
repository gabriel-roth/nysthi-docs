# Scale and Offset

**Tags:** [Attenuator](../TAGS.md#attenuator), [Polyphonic](../TAGS.md#polyphonic), [Utility](../TAGS.md#utility), [Voltage-controlled amplifier](../TAGS.md#voltage-controlled-amplifier)

Scale and Offset has two separate polyphonic sections, both with CV control. SCALE multiplies a signal by −4 to +4, and OFFSET adds −10 to +10 V.

The sections aren't connected internally. To scale and then offset a signal, patch the SCALE output to the OFFSET input.

![Scale and Offset panel](images/ScaleOffset.png)

*Default settings.*

## Controls

Both sections have the same layout. Along the bottom of each, left to right: signal input, CV input (unlabeled), VCA knob, output.

| Control | SCALE section | OFFSET section |
|---|---|---|
| Large knob | Multiplies the input by −4 to +4. Default 1. | Adds −10 V to +10 V. Default 0 V. |
| CV input | Multiplies the scale amount, like a VCA: 10 V gives the knob's full amount, 5 V gives half, and 0 V silences the output. Negative CV inverts the signal. | Adds to the offset: 10 V adds 1 V. |
| VCA knob | CV amount, 0 to 2. Default 1. At 2, 5 V of CV gives the knob's full amount. | CV amount, 0 to 2. Default 1. At 2, 10 V of CV adds 2 V. |

The number inside each large knob shows its setting. It doesn't include CV.

## Gotchas

- **OFFSET works as a voltage source.** With nothing patched to its input, it outputs the knob's voltage.
- **The outputs aren't limited.** 9 V scaled by 4 gives 36 V.

## Polyphony

Each output has as many channels as its signal input. Extra CV channels are ignored, so polyphonic CV can't turn a mono signal into a polyphonic one.

Mono CV applies to every channel. If polyphonic CV has fewer channels than the signal, the missing channels count as 0 V: SCALE silences those channels, and OFFSET adds nothing extra to them.

## Menu

**Snap values to 0.1** rounds both outputs to the nearest 0.1 V. It rounds the output voltage, not the knob settings, so it puts 1 V/octave signals out of tune. Off by default.

[Scale and Offset in the VCV Library](https://library.vcvrack.com/NYSTHI/ScaleOffset)
