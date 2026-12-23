# QuadPanner

**Tags:** [Hardware clone](../TAGS.md#hardware-clone), [Low-frequency oscillator](../TAGS.md#low-frequency-oscillator), [Mixer](../TAGS.md#mixer), [Panning](../TAGS.md#panning)

QuadPanner places a mono signal among four outputs, one at each corner of a square. The dot shows the signal's position. You can move it with the mouse, with CV as X and Y or as direction and distance, or with **SWIRL**, an internal LFO that sends it around in a circle. It's based on one channel of the Buchla 227e.

It isn't limited to quadraphonic sound: the outputs can feed four effects, or carry four related control voltages when the input is a steady voltage.

![QuadPanner panel](images/QuadPanner.png)

*SWIRL is on at 1 turn per second, with ampli at 0.7. The trail shows where the dot has been.*

## Controls

| Control | Function |
|---|---|
| **input** (jack and knob) | The signal, and its level from 0 to 2. Default 1. |
| **SWIRL** | Circles the dot automatically. Off by default. |
| **rate** | Speed of the swirl, −5 to 5 turns per second. Default 0.1. Positive is clockwise, negative counterclockwise. |
| **ampli** | Size of the circle, from the center to the edges. Default 0.5. |
| **EQUAL POWER PANNING** | Switches from linear to equal-power panning. See *Levels*. Off by default. |
| **INFINITE DISTANCE CENTER** | Fades the signal out toward the center. See *Levels*. Off by default. |
| **SCALE** | Attenuverter for the CV jack beside it, −2 to 2. Default 1. |
| **OFFSET** | Offsets that CV by −10 to 10 V. Default 0. |

| Jack | Function |
|---|---|
| **X POSITION** | 0 V is left, 10 V is right. |
| **Y POSITION** | 0 V is the bottom, 10 V is the top. |
| **AZIMUTH** | Direction from the center: 0 V is top, 2.5 V right, 5 V bottom, 7.5 V left. It wraps around every 10 V. |
| **MAGNITUDE** | Distance from the center: 0 V is the center, 10 V the edge. Works only with AZIMUTH patched. |
| **A**, **B**, **C**, **D** | Outputs, clockwise from the top left. The lights show the levels. |
| **GATE** | 10 V while you hold the mouse button on the square. |
| **chain A** to **D** | Added to the matching outputs at unity gain. Patch the outputs of another QuadPanner here to combine several signals. |

## What moves the dot

If several sources are active, the first in this list takes priority:

1. X POSITION and Y POSITION. Each controls only its own axis, so you can patch X and let the swirl move Y.
2. SWIRL.
3. AZIMUTH and MAGNITUDE.
4. The mouse.

When you unplug the CV, the dot stays where it was. All movements are smoothed over about 0.1 second to avoid clicks.

## Levels

| Dot position | Normal | EQUAL POWER PANNING |
|---|---|---|
| In a corner | That output at full level | The same |
| Middle of an edge | Two outputs at −6 dB | Two outputs at −3 dB |
| Center | All four at −12 dB | All four at −6 dB |

The normal setting suits control voltages, because the four outputs always add up to the input.

With INFINITE DISTANCE CENTER on, the center is silent. The level is unchanged at the middle of each edge, and doubled in the corners.

## Menu

- **HIDE History Trail** hides the dot's trail.
- **History Fades exponentially** changes how the trail fades.
- **If No input use 10V as input** makes the outputs carry 0 to 10 V when nothing is patched to input, so the module works as a controller. Off by default.

<!-- bugs
## Bugs

- **The dot's position isn't saved.** When you reopen a patch, it's back in the center. If the position matters, set it with a steady voltage at X POSITION and Y POSITION.
- **INFINITE DISTANCE CENTER doesn't silence the center in a new or reopened patch.** The signal stays at a quarter of its normal level until you drag the dot or patch a CV.
-->

## Gotchas

- **SCALE and OFFSET do nothing until a cable is in the jack beside them.** The exception is the MAGNITUDE OFFSET knob, which works whenever AZIMUTH is patched.
- **AZIMUTH alone doesn't move the dot**, because the distance starts at zero. Turn up the MAGNITUDE OFFSET knob, or patch MAGNITUDE.
- **Circles never reach the corners.** A swirl or an azimuth sweep touches the middle of each edge at most, so the signal never goes to one output alone.
- **Fast swirls shrink.** At 5 turns per second, the smoothing makes the circle about 15% smaller.
- **Only the first channel of a polyphonic cable is used.**

[QuadPanner in the VCV Library](https://library.vcvrack.com/NYSTHI/QuadPanner)
