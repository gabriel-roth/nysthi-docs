# BZ-XPANDXPAND

**Tags:** [Attenuator](../TAGS.md#attenuator), [Expander](../TAGS.md#expander)

BZ-XPANDXPAND adds a scale knob and an offset knob to every input of [BZ-XPAND](BZ-XPAND.md), the expander that moves the points of a [BZ-MAPPER](BZ-MAPPER.md) curve by voltage.

Place it directly to the right of BZ-XPAND, which must itself be directly to the right of BZ-MAPPER or [BZ-ENVELOPE](BZENVELOPE.md).

![BZ-XPANDXPAND panel](images/BZ-XPANDXPAND.png)

*CP-1's Y scale is 20% and its Y offset is 2 V. NO-2's X is inverted, CP-2's Y is at 50%, and NO-3's X is offset by −3 V. The other knobs are at their defaults, which leave the voltages unchanged.*

## Controls

There is a row for each node (**NO-1** to **NO-6**) and each control point (**CP-1** to **CP-5**), in the same order as the inputs on BZ-XPAND. Each row has four knobs:

| Knob | Function |
|---|---|
| **X**, **SCL** (left) | Scale for the horizontal position, −200% to 200%. Default 100%. |
| **X**, **OFF** (right) | Offset for the horizontal position, −10 to 10 V. Default 0. |
| **Y**, **SCL** (left) | Scale for the vertical position, −200% to 200%. Default 100%. |
| **Y**, **OFF** (right) | Offset for the vertical position, −10 to 10 V. Default 0. |

The incoming voltage is multiplied by the scale, and then the offset is added. For example, with a ±5 V LFO, a Y scale of 20%, and a Y offset of 2 V, a control point moves between 1 and 3 V.

<!-- bugs
## Bugs

- **CP-1's X knobs have no effect on the output when BZ-MAPPER has 2, 3, or 4 nodes.** The cause is a bug that also affects the matching input on [BZ-XPAND](BZ-XPAND.md#bugs).
-->

## Gotchas

- **A row works only while a cable is patched to the matching input on BZ-XPAND.** The offset knobs can't move a point by themselves.
- **The X knobs of the first and last nodes do nothing**, and neither do rows beyond the number of nodes in use.

[BZ-XPANDXPAND in the VCV Library](https://library.vcvrack.com/NYSTHI/BZ-XPANDXPAND)
