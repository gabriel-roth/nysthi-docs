# Surveillance

**Tags:** [Attenuator](../TAGS.md#attenuator), [Controller](../TAGS.md#controller)

Surveillance is a macro control. One large knob sends its voltage to 10 outputs, each with its own attenuverter, and a CV input scales them all.

![Surveillance panel](images/Surveillance.png)

*The range switch is at 0–10 V and the large knob gives 8 V. Outputs 1 to 4 send 8 V, 4 V, 2 V, and −4 V. The rest are off.*

## Controls

| Control | Function |
|---|---|
| Large knob | Sets the voltage shared by all the outputs. |
| **RANGE** | Down: the large knob covers −5 to +5 V, with 0 V at the center. Up: 0 to 10 V, with 5 V at the center. |
| **GLOBAL CV IN** | Multiplies the large knob's voltage. See below. |
| **CTRL 01** to **CTRL 10** (knobs) | Attenuverters for the 10 outputs, −1 to +1. All start at the center, which sends 0 V. |
| **CTRL 01** to **CTRL 10** (jacks) | The outputs. |

## Voltage control

GLOBAL CV IN multiplies the large knob's voltage. At 1 V, the knob works normally. At 0.5 V, every output is halved, and at 0 V, every output is 0 V.

The result isn't limited. With the large knob all the way up, 5 V at this input gives 25 V in the −5 to +5 V range and 50 V in the 0 to 10 V range. To get 0–10 V out from a 0–10 V CV, use the 0 to 10 V range and set the large knob to about 1 V (a tenth of the way up).

## Gotchas

- **In the −5 to +5 V range, CV does nothing while the large knob is at the center**, because the knob's voltage is 0.
- **The outputs are mono.** Only the first channel of polyphonic CV is used.

[Surveillance in the VCV Library](https://library.vcvrack.com/NYSTHI/Surveillance)
