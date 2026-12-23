# Slope Detector

**Tags:** [Hardware clone](../TAGS.md#hardware-clone), [Logic](../TAGS.md#logic), [Utility](../TAGS.md#utility)

Slope Detector is based on the CGS Slope Detector. It compares the input with a slewed copy of itself, and outputs a gate for each of three states: rising, steady, and falling. Only one gate is high at a time.

![Slope Detector panel](images/SlopeDetector.png)

*The input is a slow sine LFO on its way down.*

## Controls

| Control | Function |
|---|---|
| **RISING**, **STEADY**, **FALLING** | 10 V gates, each with a light. |
| **INPUT** | The voltage to watch. |
| **SENSE** | How fast the voltage has to move to count as rising or falling. Default 0. |

## Setting SENSE

SENSE works the opposite way from what its name suggests. Higher settings respond faster but miss slow movement. Lower settings catch slow movement but take longer to change state when the input stops or reverses.

<!-- graph: slopemin -->
<!-- graph: slopehold -->
<!-- fold -->
| SENSE | Slowest movement detected | Gate stays high after a 1 V step for |
|---|---|---|
| 0.2 | 0.4 V per second | 2.5 seconds |
| 0.3 | 2 V per second | 0.5 seconds |
| 0.4 | 10 V per second | 0.1 seconds |
| 0.5 | 50 V per second | 0.02 seconds |
| 0.6 | 260 V per second | 4 ms |
| 0.7 | 1,400 V per second | 1 ms |

After a 5 V step, the gate stays high four to five times as long.

To set it, start at 0.6 and turn SENSE down until RISING and FALLING light up. This gives the fastest response that still works for your signal. For a ±5 V sine LFO, that's about 0.4 at 1 Hz, 0.5 at 5 Hz, and 0.6 at 20 Hz.

<!-- bugs
## Bugs

- **It doesn't detect slope at the default setting.** With SENSE at 0 in a new module, or in a patch you've just opened, the input is only compared with 0 V. RISING is high whenever the voltage is above 0.1 V, even while it's falling. Turn SENSE up.
-->

## Gotchas

- **The gates lag behind the input.** With a ±5 V sine LFO at the settings above, RISING stays high for about a seventh of a cycle past the peak. At low settings, it lasts a quarter of a cycle.
- **A smooth LFO gives only very short STEADY gates**, at the moment between RISING and FALLING.
- **Only the first channel of a polyphonic cable is used.**

[Slope Detector in the VCV Library](https://library.vcvrack.com/NYSTHI/SlopeDetector)
