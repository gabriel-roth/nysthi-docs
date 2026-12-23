# QuadSimplerSlicerQuantizer

**Tags:** [Polyphonic](../TAGS.md#polyphonic), [Quad](../TAGS.md#quad), [Quantizer](../TAGS.md#quantizer)

QuadSimplerSlicerQuantizer rounds a voltage to a grid of equal steps. You set how many steps, or *slices*, 10 V is divided into. It's made for choosing slices of a loop by CV: with 16 slices, a random or sequenced voltage always lands on one of a one-bar loop's sixteenths.

It has four independent quantizers, all polyphonic.

![QuadSimplerSlicerQuantizer panel](images/QuadSimplerSlicerQuantizer.png)

*The same 3.3 V goes into all four quantizers. With 4, 8, 16, and 32 slices, the outputs are 2.5, 3.75, 3.125, and 3.4375 V.*

## Controls

| Control | Function |
|---|---|
| **IN** | Voltage to quantize. |
| **SLICES** | Number of steps, 1 to 99. Default 16. Drag to change. |
| **OUT** | Quantized voltage. |

The grid continues in both directions, so negative voltages and voltages above the range are quantized with the same step size.

## Menu

These settings apply to all four quantizers.

- **Voltage to slice** sets the voltage that's divided into slices: 1V, 5V, or 10V (the default). With 1V, the module is an equal-temperament pitch quantizer: 12 slices give semitones.
- **ROUNDING MODE** is **round mode** (to the nearest step) by default. **floor mode** rounds down, and **ceil mode** rounds up.

## Gotchas

- **The output holds its last voltage when IN is unplugged.**
- **The top of the range counts as a step.** With 16 slices, 10 V gives 10 V, not 9.375 V. If your sampler wraps around or has no slice there, use floor mode and keep the input below 10 V.

[QuadSimplerSlicerQuantizer in the VCV Library](https://library.vcvrack.com/NYSTHI/QuadSimplerSlicerQuantizer)
