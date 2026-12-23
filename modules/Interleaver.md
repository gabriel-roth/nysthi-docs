# Interleaver

**Tags:** [Polyphonic](../TAGS.md#polyphonic), [Utility](../TAGS.md#utility)

Interleaver converts between the two ways of carrying several stereo signals in polyphonic cables:

- **Interleaved:** left and right alternate in one cable. Channel 1 is the first signal's left side, channel 2 its right side, channel 3 the second signal's left side, and so on.
- **Separate:** one polyphonic cable holds all the left sides, and another holds all the right sides.

The top half splits an interleaved cable in two, and the bottom half joins two cables into one. The halves are independent, so you can split a cable, process the two sides, and join them again.

![Interleaver panel](images/Interleaver.png)

*The top half splits six channels into three left and three right. The bottom half joins three left and three right into six.*

## Controls

| Jack | Function |
|---|---|
| **INTERLEAVED POLY IN** | Up to 16 channels: left, right, left, right … |
| **POLY OUT LEFT** | The odd-numbered channels: 1, 3, 5 … |
| **POLY OUT RIGHT** | The even-numbered channels: 2, 4, 6 … |
| **POLY IN LEFT**, **POLY IN RIGHT** | Up to 8 channels each. |
| **INTERLEAVED POLY OUT** | The two inputs combined, up to 16 channels. |

The row of small blocks beside each jack shows how many channels it carries.

It passes any signal through unchanged, so it can also split CV into odd and even channels.

## Gotchas

- **Only the first 8 channels of LEFT and RIGHT are used**, since a cable holds 16 at most.
- **Missing channels become silence.** If LEFT has three channels and RIGHT has one, the output still has six, with 0 V where the right sides are missing. A mono cable isn't copied to every pair.
- **An odd number of channels** leaves the last RIGHT channel at 0 V. A mono signal in the top half comes out of LEFT only.

[Interleaver in the VCV Library](https://library.vcvrack.com/NYSTHI/Interleaver)
