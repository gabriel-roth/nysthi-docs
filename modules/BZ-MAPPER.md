# BZ-MAPPER

**Tags:** [Polyphonic](../TAGS.md#polyphonic), [Waveshaper](../TAGS.md#waveshaper)

BZ-MAPPER is a transfer function that you draw: the input voltage runs along the bottom of the display, and the output voltage up the side. A straight diagonal line leaves the signal unchanged. With CV, it can reshape a controller's response or turn one LFO sweep into several; with audio, it's a waveshaper or wavefolder.

The line is made of Bézier curves. It passes through each **node**. Between every two nodes is a **control point** that the line bends toward without touching.

![BZ-MAPPER panel](images/BZ-MAPPER.png)

*A curve with four nodes. An input that rises steadily comes out going up, down, and up again.*

## Basic use

1. Patch a signal to **IN** and take the result from **OUT**.
2. Press a **NODES** button to choose how many nodes you need.
3. Drag the nodes and control points on the display.

## Controls

| Control | Function |
|---|---|
| **IN** | The signal to change. |
| Display | The curve. See the next section. |
| **NODES 2** to **6** | How many nodes the curve has. Default 3. The button for the current number is lit. |
| **OUT** | The result. Polyphonic if the input is. |

Each number of nodes has its own curve, and all five are saved with the patch, so you can shape several and switch between them.

## The display

| Action | Result |
|---|---|
| Drag a point | Moves it. The first and last nodes move only up and down. |
| Shift-drag | Moves it in steps of 0.5 V. |
| Drag, then hold Option | Moves it at a tenth of the speed. If you press Option before the mouse button, Rack scrolls the view instead. |
| Right-click the top left corner | Zoom menu: 100, 67, 50, 33, 25, or 20%. |
| Right-click the top right corner | Range menu: **±5 Volts** (default) or **0-10 Volts**. |

A point can't pass the nodes on either side of it. If you put two nodes at the same horizontal position, one above the other, the output jumps there, as in a comparator.

## Ranges

| Range | Input | Output |
|---|---|---|
| ±5 Volts | −5 to 5 V, left to right | −5 to 5 V, bottom to top |
| 0-10 Volts | 0 to 10 V | 0 to 10 V |

Input outside the range is treated as the nearest edge. The output can go outside it: zoom out and drag points above or below the normal area.

## Expanders

- [BZ-XPAND](BZ-XPAND.md), directly to the right, moves the points by voltage. [BZ-XPANDXPAND](BZ-XPANDXPAND.md) goes to the right of that and adds scale and offset knobs.
- **[LFOMultiPhase](LFOMultiPhase.md) or [LFOMultiPhase2](LFOMultiPhase2.md), directly to the left**, sweeps the curve from left to right once per cycle, with no cable needed. This turns the curve into an LFO shape. It works only while nothing is patched to IN.

[BZ-ENVELOPE](BZENVELOPE.md) uses the same kind of curve as an envelope.

<!-- bugs
## Bugs

- **With 2, 3, or 4 nodes, moving the first control point sideways changes the picture but not the sound.** Its height works. The output can differ from the drawing by several volts. Keep that point midway between its nodes, where the two agree, or use 5 or 6 nodes, where every point works.
- **[OP](OP.md) and [TZOP](TZOP.md) to the left can give a harsh buzz instead of the curve.** The module accepts them as it does the LFOs, but depending on the order in which the modules were added to the patch, every other sample drops to the left edge of the curve. If that happens, patch a sawtooth to IN instead.
-->

## Gotchas

- **OUT keeps its last voltage when you unplug IN.** It doesn't return to 0.
- **High notes through a complicated curve alias.** It's faint at 200 Hz but obvious from about 3 kHz.

[BZ-MAPPER in the VCV Library](https://library.vcvrack.com/NYSTHI/BZ-MAPPER)
