# UNNYSTHIPLEASURESGRAPHER

**Tags:** [Visual](../TAGS.md#visual)

UNNYSTHIPLEASURESGRAPHER draws the spectrum of a signal as a stack of white ridges on black. It's a picture rather than a measuring instrument: the spectrum is mirrored around the middle, and the middle moves from one spectrum to the next to make the ridges irregular. For an accurate display, use [Spectre](Spectre.md).

![UNNYSTHIPLEASURESGRAPHER panel](images/UNNYSTHIPLEASURESGRAPHER.png)

*A ±3 V sine wave at 1 kHz. Its single peak appears twice, once on each side of the middle.*

## Controls

| Control | Function |
|---|---|
| **INPUT** | Only the first channel of a polyphonic cable is shown. Unplugging it freezes the display. |
| **CLEAR** | Erases the display. |
| **IN SCALE** | Input gain, 0 to ×2. The center is ×1. |
| **OUT SCALE** | Height of the ridges, 0 to 1. |
| **ON - OFF** | Runs or freezes the display. The light is on while it runs. |

## The picture

Each line is one spectrum, with bass in the middle and higher frequencies toward both edges. Only the low part of the spectrum fits: at a 48 kHz sample rate, the edges are at about 3 kHz. The range doubles at 96 kHz.

Lines are added from top to bottom, one per screen frame. There are 71, so the display fills in a little over a second at 60 frames per second and then starts drawing over itself from the top. Each line hides what's behind its ridges.

Height is proportional to amplitude. With both scales at their defaults, a ±5 V sine wave makes a ridge about a quarter as tall as the display. The two scales have the same effect on the height, except that IN SCALE can also boost it.

## Menu

**Window function** (None, Hamming, Hann, Bartlett, or Blackman) sets the window applied before the spectrum is calculated. Hamming is the default. None makes sharper peaks with more ripple around them.

[UNNYSTHIPLEASURESGRAPHER in the VCV Library](https://library.vcvrack.com/NYSTHI/UNNYSTHIPLEASURESGRAPHER)
