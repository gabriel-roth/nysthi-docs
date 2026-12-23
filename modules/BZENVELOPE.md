# BZ-ENVELOPE

**Tags:** [Envelope generator](../TAGS.md#envelope-generator), [Function generator](../TAGS.md#function-generator), [Polyphonic](../TAGS.md#polyphonic)

BZ-ENVELOPE is a one-shot or looping envelope with a shape that you draw. Each trigger plays the curve on the display once, from left to right, in 1 ms to 60 seconds. It has no sustain, and gate length has no effect.

The curve is made of Bézier segments, as in [BZ-MAPPER](BZ-MAPPER.md). It passes through each **node**. Between every two nodes is a **control point** that the curve bends toward without touching.

![BZ-ENVELOPE panel](images/BZENVELOPE.png)

*A curve with four nodes in the 0–10 V range, with LOOP on.*

## Basic use

A new module has a straight rising ramp that ends high and stays there. To make an envelope that starts and ends at 0 V:

1. Right-click the top right corner of the display and choose **0-10 Volts**.
2. Drag the last node, at the right edge, down to the bottom.
3. Drag the middle node up to the top. Move it left for a faster attack.
4. Patch a trigger to **TRIG IN**, and **ENV-OUT** to a VCA.
5. Set the length with **DURATION** and the time range in the menu.

## Controls

| Control | Function |
|---|---|
| Display | The curve. See below. |
| **NODES 2** to **6** | How many nodes the curve has. Default 3. The button for the current number is lit. |
| **LOOP** | Repeats the curve. It needs a trigger to start. |
| **DURATION** | Length of the envelope, within the range chosen in the menu. |
| **TRIG IN** (jack and button) | Trigger input and manual trigger. The button triggers only the first voice. |
| **EOC** | Trigger each time the curve finishes, with a light. |
| **ENV-OUT** | Envelope output. |

Each number of nodes has its own curve, and all five are saved with the patch. Going back to a number brings its curve back.

## The display

| Action | Result |
|---|---|
| Drag a point | Moves it. The first and last nodes move only up and down. |
| Shift-drag | Moves it in steps of 0.5 V. |
| Drag, then hold Option | Moves it at a tenth of the speed. If you press Option before the mouse button, Rack scrolls the view instead. |
| Right-click the top left corner | Zoom menu: 100, 67, 50, 33, 25, or 20%. |
| Right-click the top right corner | Range menu: **±5 Volts** (default) or **0-10 Volts**. |

If you put two nodes at the same horizontal position, one above the other, the output jumps there.

## Duration

<!-- graph: bz -->
<!-- fold -->
| DURATION | 0.001 to 0.1 seconds | 0.1 to 1 second (default) | 1 to 10 seconds | 10 to 60 seconds |
|---|---|---|---|---|
| 0 | 1 ms | 0.1 seconds | 1 second | 10 seconds |
| 0.25 | 7 ms | 0.16 seconds | 1.6 seconds | 13 seconds |
| 0.5 | 26 ms | 0.33 seconds | 3.3 seconds | 23 seconds |
| 0.75 | 57 ms | 0.61 seconds | 6 seconds | 38 seconds |
| 1 | 100 ms | 1 second | 10 seconds | 60 seconds |

There is no CV input for the duration. In the shortest range, a loop runs at 10 to 1,000 Hz, so you can use it as an oscillator.

## Expanders

[BZ-XPAND](BZ-XPAND.md), directly to the right, adds CV control of the points. [BZ-XPANDXPAND](BZ-XPANDXPAND.md) goes to the right of that and adds scale and offset knobs. The LFOs that work with BZ-MAPPER have no effect here.

## Menu

**ENVELOPE TIME RANGES** sets what DURATION covers. See *Duration*.

<!-- bugs
## Bugs

- **Polyphonic triggers don't work properly.** If neighboring voices are triggered together, as in a chord, only the first of them starts. A voice can also stay stuck at the start of the curve until its gate ends. Use a mono trigger, or one BZ-ENVELOPE per voice.
- **In the ±5 V range, voices after the first are 5 V too high.** They run from 0 to 10 V. Use the 0–10 V range for polyphony.
- **With 2, 3, or 4 nodes, moving the first control point sideways changes the picture but not the sound.** Its height works. The output can differ from the drawing by several volts. Keep that point midway between its nodes, where the two agree, or use 5 or 6 nodes, where every point works.
-->

## Gotchas

- **Between triggers, the output rests at the height of the last node.** On a new module that's 5 V, so a VCA stays open. Put the last node at the bottom for silence.
- **In the default ±5 V range, the bottom of the display is −5 V.**
- **A trigger during the envelope jumps back to the start of the curve.** This can click if the first node isn't at the current level.
- **A loop needs a trigger to start**, both when you turn LOOP on and when you open a patch. When you turn LOOP off, the current cycle finishes first.

[BZ-ENVELOPE in the VCV Library](https://library.vcvrack.com/NYSTHI/BZENVELOPE)
