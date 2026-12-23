# Single VU Meter

**Tags:** [Visual](../TAGS.md#visual), [Voltage-controlled amplifier](../TAGS.md#voltage-controlled-amplifier)

Single VU Meter is one tall half of [Dual VU Meter with VCA](VUMeterDual.md): a level meter with a gain knob and an output, in 2 HP. Its longer display makes the scale easier to read. See that page for the meter scale, the voltage modes, and the menu.

![Single VU Meter panel](images/VUMeterSingle.png)

*A ±5 V sine wave. The bar shows its RMS level, −3 dB, and the line shows its peak at the top of the scale.*

## Controls

The panel has no labels. From top to bottom, below the meter:

| Control | Function |
|---|---|
| Knob | Gain for the meter and the output, from silence to ×4 (+12 dB). The center is unity. |
| Light jack | Input. Only the first channel of a polyphonic cable is used. |
| Dark jack | Output, after the gain knob. Always mono. |

## Gotchas

- **Polyphonic cables aren't summed**, as they are in the dual version. Use [PolyVoltageMeter](PolyVoltageMeter.md) to see every channel.

[Single VU Meter in the VCV Library](https://library.vcvrack.com/NYSTHI/VUMeterSingle)
