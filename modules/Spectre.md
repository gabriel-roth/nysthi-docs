# Spectre

**Tags:** [Visual](../TAGS.md#visual)

Spectre is a real-time spectrogram. It sweeps from left to right, drawing the spectrum of its input as a column of colored points, with low frequencies at the bottom. When it reaches the right edge, it starts again at the left and draws over the old picture.

![Spectre panel](images/Spectre.png)

*A ±5 V sine wave at 5 kHz with OUT SCALE at 0.45. The first sweep has nearly reached the right edge.*

## Basic use

1. Patch a signal to INPUT.
2. Turn OUT SCALE down to between 0.4 and 0.5. At its default, any signal at normal level is solid red.

## Controls

| Control | Function |
|---|---|
| **CLEAR** | Erases the display. |
| **IN SCALE** | Input gain, 0 to ×2. The center is ×1. |
| **OUT SCALE** | Color sensitivity, 0 to 1. The response is very steep. See below. |
| **ON - OFF** | Runs or freezes the display. The light is on while it runs. |
| **INPUT** | Only the first channel of a polyphonic cable is shown. Unplugging it freezes the display. |

## Reading the display

**Height is frequency** on a linear scale, from 0 Hz at the bottom to half of Rack's sample rate at the top. At 48 kHz, each point covers 94 Hz, so the four octaves below 1.5 kHz share the bottom 16 points, and 12 kHz is halfway up. The display is best for seeing harmonics, filter sweeps, noise, and aliasing. It can't separate low notes.

**Width is time.** The sweep moves one point per screen frame, so it takes about 4 seconds to cross the display at 60 frames per second.

**Color is amplitude**, on a linear scale rather than in decibels. In the default colors, silence is blue, and rising levels go through cyan, green, and yellow to red. OUT SCALE sets the level that reaches full red. With IN SCALE at 1 and the Hamming window, these are the peak levels of a sine wave:

<!-- graph: spectre -->
<!-- fold -->
| OUT SCALE | Full red at |
|---|---|
| 1 (default) | 0.07 V |
| 0.8 | 0.2 V |
| 0.6 | 0.9 V |
| 0.5 | 2.3 V |
| 0.4 | 7 V |

## Menu

**Window function** sets the window applied before the spectrum is calculated. A steady tone always lights a few points above and below its frequency, and the window sets how far it spreads.

| Item | Result |
|---|---|
| None | The narrowest peak, but strong tones spill faintly over a large part of the display. |
| Hamming (default) | A narrow peak with little spill. |
| Hann | Less spill than Hamming away from the peak. |
| Bartlett | Similar to Hann, with slightly more spill. |
| Blackman | The least spill, with a wider peak. |

**Color mode** sets the palette.

| Item | From silence to full level |
|---|---|
| Jet (default) | Blue, cyan, green, yellow, red |
| Jet 2 | Black, blue, cyan, green, yellow, red, white |
| 2 | White, then bands of pink, orange, green, and cyan |
| 3 | White, then bands of pink, violet, and cyan to black |
| BLACK | White to black |
| WHITE | Black to white |

A new palette applies to the columns drawn from then on.

[Spectre in the VCV Library](https://library.vcvrack.com/NYSTHI/Spectre)
