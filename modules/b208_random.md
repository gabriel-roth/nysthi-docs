# 208 random + inverter

**Tags:** [Dual](../TAGS.md#dual), [Hardware clone](../TAGS.md#hardware-clone), [Random](../TAGS.md#random), [Sample and hold](../TAGS.md#sample-and-hold), [Utility](../TAGS.md#utility)

208 random + inverter has two independent sections. Each has a triggered random voltage source with four uncorrelated outputs, plus a CV inverter. The random sources are modeled on the one in the Buchla 208, the sound module of the Music Easel.

![208 random + inverter panel](images/b208_random.png)

*Each section has a trigger input and button, four random outputs, and an inverter.*

## Controls

| Control | Function |
|---|---|
| **trig** (jack and button) | Picks four new random voltages, which hold until the next trigger. |
| **rnd** (four outputs) | Random voltages from 0 to 10 V, evenly distributed and unquantized. |
| **in** | Input to the inverter. |
| **inv** | The input voltage, inverted. |

There is no menu.

## Gotchas

- **The random voltages aren't saved.** You get new ones each time you open the patch.
- **The inverter is for control voltages, not audio.** It updates only once every 16 samples, which distorts audio, and it handles only the first channel of a polyphonic cable.
- **trig responds to any voltage above 0**, and must return to 0 V or below before it responds again.

[208 random + inverter in the VCV Library](https://library.vcvrack.com/NYSTHI/b208_random)
