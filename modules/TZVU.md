# TZVU VU-meter

**Tags:** [Dual](../TAGS.md#dual), [Visual](../TAGS.md#visual)

TZVU is a pair of analog-style needle meters for CV. Despite the name, it doesn't show audio level: the needle shows the average voltage, and audio averages out to 0 V. For levels, use one of the [VU meters](VUMeterDual.md).

![TZVU VU-meter panel](images/TZVU.png)

*The upper meter shows 2.5 V on the −5 to +5 V scale. The lower one is in 10 V mode and shows 7 V. The numeric display is turned on.*

## Controls

The two meters are independent and have the same controls.

| Control | Function |
|---|---|
| **INPUT** | The voltage to show. Only the first channel of a polyphonic cable is used. |
| **SENS.** | Smoothing time, from 4 ms to 1 second. Default 100 ms. Clockwise makes the needle slower. |
| **10 V** | Off, read the upper scale, −5 to +5 V with 0 V in the center. On (lit), read the lower scale, 0 to 10 V with 0 V at the left. |

The needle stops at the ends of the scale.

## Smoothing

SENS. sets how closely the needle follows a changing voltage. These are the swings for a ±5 V sine wave:

<!-- graph: swing -->
<!-- fold -->
| LFO rate | 4 ms | 100 ms (default) | 1 s |
|---|---|---|---|
| 1 Hz | ±5 V | ±4.2 V | ±0.8 V |
| 5 Hz | ±5 V | ±1.5 V | ±0.2 V |
| 20 Hz | ±4.5 V | ±0.4 V | Almost still |

## Menu

| Item | Function |
|---|---|
| **Show Big Value in Meters** | Adds the voltage as a number with two decimals. Like the needle, it's smoothed and stops at the ends of the scale. |
| **Remove Glass from Meters** | Removes the reflection over the meters. |
| **Draw needle in white** | Makes the needle white. |

These apply to both meters.

[TZVU VU-meter in the VCV Library](https://library.vcvrack.com/NYSTHI/TZVU)
