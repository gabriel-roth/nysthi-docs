# Dual VU Meter with VCA

**Tags:** [Dual](../TAGS.md#dual), [Visual](../TAGS.md#visual), [Voltage-controlled amplifier](../TAGS.md#voltage-controlled-amplifier)

Dual VU Meter with VCA is two level meters in 2 HP, each with a gain knob and an output, so it can also set levels like a small mixer channel. Each half shows RMS level as a bar and peak level as a thin line. The menu changes the display to a plain voltage meter in one of nine ranges.

The same meter comes as [Single VU Meter](VUMeterSingle.md), [Single Slim VU Meter](VUMeterSlim.md), and the polyphonic [PolyVoltageMeter](PolyVoltageMeter.md).

![Dual VU Meter with VCA panel](images/VUMeterDual.png)

*A 2 V sine wave in the upper half stays in the green. An 8 V sine wave in the lower half fills the bar into the red, and its peak line has turned red because it's above 5 V.*

## Controls

The panel has no labels. Each half has the same controls, below its meter from top to bottom:

| Control | Function |
|---|---|
| Knob | Gain for the meter and the output, from silence to ×4 (+12 dB). The center is unity. The response is squared, as in the table below. |
| Light jack | Input. The channels of a polyphonic cable are added together. |
| Dark jack | Output, after the gain knob. Always mono. |

<!-- graph: vugain -->
<!-- fold -->
| Knob | Gain |
|---|---|
| 0 | Silent |
| 0.5 | ×0.25 (−12 dB) |
| 0.71 | ×0.5 (−6 dB) |
| 1 (center) | ×1 |
| 1.41 | ×2 (+6 dB) |
| 2 | ×4 (+12 dB) |

## Reading the meter

In the default VU mode, the top of the scale is 0 dB, which is 5 V. The scale is linear in decibels, and its bottom is about −32 dB, or 0.12 V.

- The **bar** is RMS level. A ±5 V sine wave has an RMS level of 3.5 V, so it reads −3 dB, about 90% of the height. A steady 5 V reads 0 dB. Steady and negative voltages register like any other signal.
- The **line** is peak level on the same scale. It's blue up to 5 V and turns red above that. It holds for a second after the last peak and then falls. A lower peak doesn't show until the line has come down.

<!-- graph: bar -->
<!-- fold -->
| Steady voltage | Sine wave, peak | dB | Bar height | Color at the top of the bar |
|---|---|---|---|---|
| 0.5 V | 0.7 V | −20 | 38% | Green |
| 1 V | 1.4 V | −14 | 57% | Green |
| 2.4 V | 3.4 V | −6.4 | 80% | Turns yellow |
| 4.2 V | 5.9 V | −1.6 | 95% | Turns red |
| 5 V | 7.1 V | 0 | 100% | Red |

Anything louder also shows as a full bar.

With the default RMS time of 1 ms, the bar follows the waveform of low notes and flickers: at 100 Hz, a ±5 V sine wave jumps between 71% and 100%. At 10 ms, it holds steady. The bar updates once per RMS time, so at 500 ms it moves only twice a second.

## Voltage modes

The voltage modes show the input voltage, after the gain knob, on a linear scale.

- The **0 to** modes have 0 V at the bottom. Negative voltages show nothing.
- The **−1 to 1**, **−5 to 5**, and **−10 to 10** modes have 0 V in the middle. Positive voltages rise in green, and negative voltages go down in purple.

The bar turns yellow when the voltage goes beyond the range. There's no averaging or peak line, so these modes suit CV. Audio makes the bar jump around.

## Menu

| Item | Function |
|---|---|
| **0 to 1v voltages** to **0 to 100v voltages** | Voltage modes from 0 V to 1, 5, 10, 20, 50, or 100 V. |
| **-1 to 1v voltages** to **-10 to 10v voltages** | Voltage modes of ±1, ±5, or ±10 V. |
| **VU Meter mode** | RMS and peak level. The default. |
| **RMS time** 1ms, 10ms, 100ms, 500ms | Averaging time of the bar in VU mode. Default 1 ms. |
| **PEAK HOLD time** 500ms, 1000ms, 2000ms, 5000ms | How long the peak line stays before it falls. Default 1 s. |

Settings apply to both halves.

[Dual VU Meter with VCA in the VCV Library](https://library.vcvrack.com/NYSTHI/VUMeterDual)
