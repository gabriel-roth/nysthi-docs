# BZ-XPAND

**Tags:** [Expander](../TAGS.md#expander)

BZ-XPAND is an expander that adds CV inputs for the horizontal and vertical position of every node and control point in [BZ-MAPPER](BZ-MAPPER.md). It also works with [BZ-ENVELOPE](BZENVELOPE.md).

Place it directly to the right of BZ-MAPPER, touching it. No cables are needed between them. To scale or offset the incoming voltages, add [BZ-XPANDXPAND](BZ-XPANDXPAND.md) to its right.

![BZ-XPAND panel](images/BZ-XPAND.png)

*The rows follow the curve from left to right: each node, then the control point after it.*

## Inputs

| Input | Function |
|---|---|
| **NODE 1** to **NODE 6**, **X** and **Y** | Position of each node. The line passes through nodes. |
| **CTRL-P 1** to **CTRL-P 5**, **X** and **Y** | Position of each control point. The line bends toward these. CTRL-P 1 is between nodes 1 and 2, and so on. |

The voltage is the position itself, on the same scale as BZ-MAPPER's display. In the ±5 V range, 0 V is the center, −5 V the left or bottom edge, and 5 V the right or top. In the 0–10 V range, 0 V is the left or bottom edge. Y voltages beyond the range push the point off the display, and the output goes with it. In the ±5 V range, voltages are limited to ±10 V.

The input replaces the position you set by dragging, rather than adding to it. A point with only X or only Y patched keeps its other position.

<!-- bugs
## Bugs

- **CTRL-P 1 X has no effect on the output when BZ-MAPPER has 2, 3, or 4 nodes.** The point moves on the display only. CTRL-P 1 Y works.
-->

## Gotchas

- **Points stay where the voltage left them.** When you unplug a cable, the point doesn't return to its earlier position, and the new one is saved with the patch. Save the BZ-MAPPER as a preset first if you want to get the original curve back.
- **The X inputs of the first and last nodes do nothing.** Those nodes are fixed to the left and right edges.
- **Rows beyond the number of nodes in use do nothing.** With four nodes, that is everything below NODE 4.
- **A point stops at the nodes on either side of it**, so the usable range of X depends on where its neighbors are.
- **The inputs are mono.** Only the first channel of a polyphonic cable is used, and it changes the curve for every channel of BZ-MAPPER.

[BZ-XPAND in the VCV Library](https://library.vcvrack.com/NYSTHI/BZ-XPAND)
