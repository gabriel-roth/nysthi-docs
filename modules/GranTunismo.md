# GranTunismo

**Tags:** [Tuner](../TAGS.md#tuner), [Visual](../TAGS.md#visual)

GranTunismo is a chromatic tuner with a screen large enough to read from across the room. It uses the same detector and display as [HotTuna](HotTuna.md), and adds a control for the needle's speed. It has no voltage input, reference tone, or pitch-to-voltage output.

![GranTunismo panel](images/GranTunismo.png)

*A 327 Hz sine wave reads as E4, 14 cents flat. SMOOTH NEEDLE is at 0.4.*

## Controls

| Control | Function |
|---|---|
| **IN SIGNAL OUT** (left) | Audio to tune. |
| **IN SIGNAL OUT** (right) | Passes the first channel of the audio through unchanged. |
| **LOW FREQUENCIES MODE** | Switches to a detector for low notes, from 10 Hz to about 1,200 Hz. Normal mode covers about 30 Hz to 8 kHz. |
| **SMOOTH NEEDLE** | Slows the needle, from 0.05 to 0.999. Default 0.6. See below. |
| **TUNE A (LA)** | Reference pitch for A4, from 419 to 463 Hz. Default 440 Hz. |
| **USE DO RE MI** | Shows note names as Do, Re, Mi instead of C, D, E. |
| **USE ♭** | Names the black keys as flats instead of sharps. |

[HotTuna](HotTuna.md) describes the display and the detector's accuracy.

## Needle speed

The needle's speed depends steeply on SMOOTH NEEDLE, and also on Rack's frame rate. At 60 frames per second, moving from the edge of the scale to the center takes about:

<!-- graph: needle -->
<!-- fold -->
| SMOOTH NEEDLE | Time |
|---|---|
| 0.4 | 0.3 s |
| 0.5 | 1.5 s |
| 0.6 (default) | 11 s |
| 0.7 | 2 minutes |

The default is too slow for tuning by the needle, so turn it down to 0.5 or lower. Above 0.7 the needle hardly moves. The note name, frequency, and cents don't wait for the needle.

<!-- bugs
## Bugs

- **LOW FREQUENCIES MODE can fail on saw waves at certain pitches.** Tune with a sine or square wave, or use normal mode.
-->

## Gotchas

- **Only the first channel of a polyphonic cable is used.**

[GranTunismo in the VCV Library](https://library.vcvrack.com/NYSTHI/GranTunismo)
