# ConstAddMult

**Tags:** [Polyphonic](../TAGS.md#polyphonic), [Quad](../TAGS.md#quad), [Utility](../TAGS.md#utility)

ConstAddMult has four identical sections, each of which takes two voltages, A and B, and outputs their sum, product, and quotient at the same time. B can come from a cable or from a number you set on the display, with a resolution of 0.0001 V. A trigger input makes a section calculate only on demand.

The display is precise enough for transposing 1 V/oct signals: a semitone is 0.0833 V and a fifth is 0.5833 V. With nothing patched to A, a section is also a precise fixed voltage source, at B OUT and A+B.

![ConstAddMult panel](images/ConstAddMult.png)

*B is set to 0.0833 (one semitone), −1, 2.5, and 0.*

## Controls

The four sections are independent.

| Control | Function |
|---|---|
| **A IN** | First voltage. Counts as 0 V when nothing is patched. |
| Orange jack | Trigger input. See *Calculating on a trigger*. |
| **B IN** | Second voltage. Replaces the number on the display. Limited to ±100 V. |
| **B OUT** | A copy of B, for passing it on to another section. |
| Display | The value of B, −100 to 100. Default 0. |
| **A+B** | A plus B. |
| **AxB** | A times B, with no scaling: 5 V times 5 V is 25 V. |
| **A/B** | A divided by B. |

## Setting B

Drag the display up or down. How fast the number changes depends on which digit you start from: the digit before the point is the coarsest, and each digit to its right is finer. Right-click the display to return to 0.

## Calculating on a trigger

With a cable in the orange jack, the section calculates only when a trigger arrives, and holds its results until the next one. With B at 0, A+B is then a sample and hold of A.

The trigger must reach 1 V to work, and return to 0 V before it can work again.

## Polyphony

The number of channels follows A. A number set on the display applies to every channel. The trigger input is mono and affects all channels.

<!-- bugs
## Bugs

- **The outputs stay polyphonic when A stops being polyphonic.** If you replace a polyphonic cable in A with a mono one, or remove it, channels 2 and up keep repeating their last values. Unplug the output cables and plug them in again.
-->

## Gotchas

- **Unpatching B IN doesn't bring back your number.** The display keeps the last voltage it received.
- **Dividing by 0** makes A/B keep its last result. With a polyphonic A, it gives 0 V.
- **Only the first channel of B is used when A is mono.** To add a number to polyphonic voltages in B, patch them to A instead.
- **Outputs are not limited.** 10 V times 10 V gives 100 V.
- **A mono cable in B IN affects only the first channel of a polyphonic A.** The other channels are added to 0 and multiplied by 0. Set B on the display instead, or give B as many channels as A.

[ConstAddMult in the VCV Library](https://library.vcvrack.com/NYSTHI/ConstAddMult)
