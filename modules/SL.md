# µSLEW

**Tags:** [Dual](../TAGS.md#dual), [Slew limiter](../TAGS.md#slew-limiter)

µSLEW is a dual slew limiter in 1 HP, with separate rise and fall times, a variable curve, and a bypass that can be switched by triggers. The two halves are identical and independent.

![µSLEW panel](images/SL.png)

*The upper half is active and the lower half is bypassed.*

## Controls

From top to bottom, for each half:

| Control | Function |
|---|---|
| **SHAPE** | Curve, from linear (left) to exponential (right). Default is the middle. |
| **ATT** (first knob and jack) | Rise time. Default 0.5. |
| **REL** (second knob and jack) | Fall time. Default 0.5. |
| **BYPA** (button and orange jack) | Bypass. The button and each trigger switch it on or off. The light is on when the half is bypassed. |
| **IN** (white jack), **OUT** (black jack) | Signal input and output. |

The CV inputs add to their knobs. 1 V adds 0.2 to the setting, which makes the slew about 40 times slower.

## Times

These are times for a 10 V step. ATT and REL use the same scale.

<!-- graph: sl -->
<!-- fold -->
| Setting | Linear: reaches 100% in | Exponential: reaches 90% in |
|---|---|---|
| 0.2 | 0.4 ms | 0.9 ms |
| 0.3 | 2.5 ms | 6 ms |
| 0.4 | 16 ms | 36 ms |
| 0.5 | 0.1 seconds | 0.23 seconds |
| 0.6 | 0.6 seconds | 1.5 seconds |
| 0.7 | 4 seconds | 9 seconds |
| 0.8 | 25 seconds | 1 minute |
| 0.9 | 2.5 minutes | |

With SHAPE at linear, the rate is constant, so a 1 V step takes a tenth of the time in the table. With SHAPE at exponential, every step takes the same time.

With SHAPE fully right and ATT and REL equal, each half is a 6 dB/octave low-pass filter. The cutoff is about 2.5 kHz with the knobs at 0.1, 400 Hz at 0.2, 63 Hz at 0.3, and 10 Hz at 0.4.

<!-- bugs
## Bugs

- **ATT or REL at exactly 0 blocks the signal when you open a patch.** The output can't rise if ATT is 0, or can't fall if REL is 0, until you move the knob. Use 0.01 instead, which is still practically instant. The same happens if CV holds the total at 0 from the start.
- **SHAPE fully right acts like the middle setting when you open a patch**, until you move it. Set it just short of the end.
- **Very slow slews stop before they reach the input voltage.** At 48 kHz, a 10 V step with ATT at 1 stops at about 4 V. An exponential rise already stops at 9.4 V with ATT at 0.8, and a linear one stops at 8 V from about 0.96. Higher sample rates make it worse. Keep ATT and REL below about 0.75.
-->

## Gotchas

- **Turning bypass off returns the output to its level from before the bypass**, and it slews from there.
- **Only the first channel of a polyphonic cable is used.**

[µSLEW in the VCV Library](https://library.vcvrack.com/NYSTHI/SL)
