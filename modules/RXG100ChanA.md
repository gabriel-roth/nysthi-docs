# RXG100ChanA

**Tags:** [Distortion](../TAGS.md#distortion), [Effect](../TAGS.md#effect), [Equalizer](../TAGS.md#equalizer), [Hardware clone](../TAGS.md#hardware-clone)

RXG100ChanA is a stereo distortion that emulates channel A of the Randall RG100 guitar preamp. It's a port of Valdemar Erlingsson's RXG100 plugin. It has four tone controls and ranges from clean to heavily distorted.

The preamp's other channel is a separate module, [RXG100ChanB](RXG100ChanB.md), which is harsher and has a boost.

![RXG100ChanA panel](images/RXG100ChanA.png)

*The default settings.*

## Basic use

1. Patch a sound to **in L**, **in R**, or both. A single input feeds both outputs.
2. Set the distortion with **INPUT** and **GAIN**. If either is at 0, there's no sound.
3. Shape the tone with **BASS**, **MID**, **TREBLE**, and **PRESENCE**.
4. Raise **VOLUME** to about 1.4 for an output of 4 V, the maximum for a distorted sound.

## Controls

Each knob has a CV input and a CV amount knob.

| Control | Function |
|---|---|
| **BASS** | At 60 Hz: −11 dB at 0, +4 dB at 1. |
| **MID** | At 1 kHz: −5 dB at 0, +2 dB at 1. |
| **TREBLE** | At 4 kHz: −7 dB at 0, +5 dB at 1. Turning it down also raises the bass by about 3 dB. |
| **PRESENCE** | At 12 kHz: −14 dB at 0, +3 dB at 1. |
| **INPUT** | Level going into the preamp. Default 0.5. |
| **GAIN** | Level going into the distortion. Default 0.5. |
| **VOLUME** | Output level, 0 to 2, default 1. The curve is steep. |
| **BYPASS** button and trigger input | Switch bypass on and off. The light is on when the effect is **bypassed**. |
| **CV amount knobs** | 0 to 0.2, default 0.1. At the default, 5 V moves a knob by half its range (VOLUME by 1). At maximum, 5 V covers the full range. |
| **in L**, **in R** | Audio inputs. A polyphonic cable uses its first channel. |
| **out L**, **out R** | Limited to ±4 V. |

The tone figures are relative to the default setting of 0.5.

## Input level

INPUT and GAIN have nearly the same effect. Distortion of a 220 Hz sine wave by INPUT, with GAIN at its default of 0.5:

<!-- graph: rxga -->
<!-- fold -->
| Input peak | INPUT 0.1 | INPUT 0.25 | INPUT 0.5 | INPUT 1 |
|---|---|---|---|---|
| 0.5 V | 1% | 4% | 17% | 26% |
| 5 V | 17% | 24% | 26% | 26% |

For a clean sound from a 5 V oscillator, set both INPUT and GAIN to about 0.1 and raise VOLUME.

## Gotchas

- **The module cuts the bass heavily.** With BASS at its default, 60 Hz is about 16 dB quieter than 250 Hz.
- **The output is 512 samples late**, about 11 ms at 48 kHz. To mix it with the dry signal without comb filtering, delay the dry signal to match. Bypassed sound isn't delayed, so switching bypass shifts the timing.
- **The output is silent for about 1 second after the module loads**, then fades in.
- **The BYPASS trigger input must fall to 0 V before it works again.** A gate or LFO that rests above 0 V switches bypass only once.

[RXG100ChanA in the VCV Library](https://library.vcvrack.com/NYSTHI/RXG100ChanA)
