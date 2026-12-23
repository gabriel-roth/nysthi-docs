# ETCHASKETCHOSCOPE

**Tags:** [Visual](../TAGS.md#visual)

ETCHASKETCHOSCOPE is an XY oscilloscope for Lissajous figures, stereo images, and oscilloscope drawings. One input moves the beam horizontally and the other vertically, and the beam leaves a trail that fades out. CV inputs control the size, position, thickness, and color of the drawing.

![ETCHASKETCHOSCOPE panel](images/XYdisplay.png)

*±8 V sine waves at 220 Hz (X) and 330 Hz (Y), with the axes and the grid turned on.*

## Basic use

1. Patch two signals to the X and Y jacks. The figure is centered, and ±10 V fills the screen.
2. Set the size with the scale knobs. For ±5 V audio, use 200%.
3. Set the fade time. Short times suit audio, and longer ones suit slow movements.

## Controls

Most of the controls have no label. Their names appear when you hover over the knobs. The left column, from top to bottom:

| Control | Function |
|---|---|
| **X** jack | Horizontal position. Positive voltages move the beam to the right. |
| X Scale | Width of the figure, −400% to 400%. Default 100%, where the edges of the screen are at ±10 V. Negative values mirror it. |
| X Offset | Moves the figure sideways, by up to 10 V in either direction. |
| **Y** jack | Vertical position. Positive voltages move the beam up. |
| Y Scale | Height of the figure, −400% to 400%. |
| Y Offset | Moves the figure up or down, by up to 10 V in either direction. |
| Fade time | Length of the trail, 0.01 to 2. Default 0.2. See below. |
| Beam focus | Thickness of the line, 0.5 to 20 pixels. Default 2. |
| Max drawable vector length | Longest jump the beam draws, 1 to 20 pixels. At 20, the default, there's no limit. At lower settings, larger jumps are left blank, which removes the lines between the separate parts of a drawing. |

The scale, offset, and focus knobs each have a faint CV jack and a faint attenuator to their right. The attenuators go from 0 to 200% and start at 100%, where these amounts apply:

| CV for | 1 V adds |
|---|---|
| Scale | 40% |
| Offset | 1 V |
| Beam focus | 2 pixels |

The three faint jacks at the bottom set the red, green, and blue of the beam, from left to right. 0 V is none and 10 V is full, and the sign is ignored. They take effect only when all three are patched, and they color the whole trail at once.

All inputs use the first channel only. With only X or Y patched, the other axis stays at 0 V.

## The trail

The trail holds at most 88,200 samples, and a fade time of 1 uses all of them. That's 2 seconds at a 44.1 kHz sample rate, 1.8 seconds at 48 kHz, and 0.9 seconds at 96 kHz. Settings above 1 don't make it any longer. With exponential fading, which is on by default, the trail is hardly visible after the first quarter of that time.

## Menu

| Item | Function |
|---|---|
| **History Fades Exponentially** | On by default. Off, the trail fades evenly over its whole length. |
| **Show Axis** | Draws both axes, marked every 1 V and every 2 V at 100% scale. |
| **Show Grid** | Draws a grid of dots with the same spacing. |
| **Faster And Less Resolution** | On by default. Draws a long trail with fewer, longer lines. Off, fade times above 0.2 give smoother curves but take much more work to draw. |
| **Show Vectors** | Draws the trail as dashes. |
| **Show Points** | Draws the trail as dots. |
| **Use Beam Size CV IN as Z channel** | On by default. Each part of the trail keeps the thickness it was drawn with, as long as the beam focus CV keeps changing. Off, the whole trail takes the current thickness. |
| **Burn-in Luminosity** | On by default. Overlapping lines get brighter. |
| **Blue Beam**, **Green Beam**, **White Beam** | Color of the beam when the color inputs aren't in use. Default green. |

Show Vectors and Show Points are in the menu only while Faster And Less Resolution is on, and they change the drawing only when the fade time is above 0.2.

<!-- bugs
## Bugs

- **Steady and slow signals disappear.** The beam is drawn only while it's moving fast enough. A constant voltage shows nothing, and at the default settings on a standard display, so does anything slower than about 12 V per second. To see slow CV, leave Faster And Less Resolution on and set the fade time to 1 or more, which shows movement from about 2 V per second. High-resolution displays also show slower movement.
-->

[ETCHASKETCHOSCOPE in the VCV Library](https://library.vcvrack.com/NYSTHI/XYdisplay)
