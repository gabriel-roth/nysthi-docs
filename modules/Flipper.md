# Flipper

**Tags:** [Logic](../TAGS.md#logic), [Utility](../TAGS.md#utility)

Flipper has six flip-flops and six manual triggers. A flip-flop switches its gate on with one trigger and off with the next.

![Flipper panel](images/Flipper.png)

*Flip-flops 1, 3, and 4 are on.*

## Controls

| Control | Function |
|---|---|
| Flip-flops 1 to 6: **TAP** and trigger input | Switch the gate on or off. |
| Flip-flops: **GATE** | 0 or 10 V. The light shows its state. |
| Flip-flops: **TRIG OUT** | A 10 V trigger each time the flip-flop is triggered, whether it goes on or off. |
| Triggers 1 to 6: **TAP** and trigger input | Produce a 10 V trigger at the output beside them. |

The six triggers in the lower half are independent of the flip-flops. They're useful as push buttons, or to turn long or uneven gates into 1 ms triggers.

The flip-flops are saved with the patch.

## Gotchas

- **TAP does nothing while the input beside it is high.**
- **Inputs must return to 0 V or below** before they respond again.
- **Every input is mono.**

[Flipper in the VCV Library](https://library.vcvrack.com/NYSTHI/Flipper)
