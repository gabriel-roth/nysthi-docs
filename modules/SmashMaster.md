# SmashMaster

**Tags:** [Distortion](../TAGS.md#distortion), [Effect](../TAGS.md#effect), [Hardware clone](../TAGS.md#hardware-clone)

SmashMaster is a stereo high-gain distortion that emulates the Marshall Shred Master guitar pedal. It's a port of Valdemar Erlingsson's Smashmaster plugin. At normal Rack levels it's always saturated and its output level is nearly constant, so the four tone controls shape the sound more than GAIN does. [RodentV2](RodentV2.md) and [RXG100](RXG100ChanA.md) can also give clean and mildly distorted sounds.

![SmashMaster panel](images/SmashMaster.png)

*The default settings.*

## Basic use

1. Patch a sound to **in L**, **in R**, or both. A single input feeds both outputs.
2. Set the midrange with **CONTOUR**.
3. Adjust **BASS**, **TREBLE**, and **HAIR**.
4. Raise **VOLUME** to about 1.5 for an output of roughly 5 V.

## Controls

Each knob has a CV input and a CV amount knob.

| Control | Function |
|---|---|
| **BASS** | At 60 Hz: −13 dB at 0, +2 dB at 1. |
| **CONTOUR** | Midrange, from 500 Hz to 1 kHz: −12 dB at 0, +5 dB at 1. |
| **TREBLE** | At 8 kHz: −9 dB at 0, +5 dB at 1. |
| **HAIR** | High end of the distortion. At 12 kHz: −7 dB at 0, +10 dB at 1. |
| **GAIN** | Amount of distortion. It affects only quiet signals: see *Input level*. Default 0.5. |
| **VOLUME** | Output level, 0 to 2, default 1. The curve is steep: 1.5 is about 5 times as loud as 1, and 2 is about 20 times as loud. |
| **BYPASS** button and trigger input | Switch bypass on and off. The light is on when the effect is **bypassed**. |
| **CV amount knobs** | 0 to 0.2, default 0.1. At the default, 5 V moves a knob by half its range (VOLUME by 1). At maximum, 5 V covers the full range. |
| **in L**, **in R** | Audio inputs. A polyphonic cable uses its first channel. |
| **out L**, **out R** | Limited to ±20 V. |

The tone figures are relative to the default setting of 0.5.

## Input level

Distortion of a 220 Hz sine wave, with the other knobs at their defaults:

<!-- graph: smash -->
<!-- fold -->
| Input peak | GAIN 0 | GAIN 0.25 | GAIN 0.5 | GAIN 1 |
|---|---|---|---|---|
| 0.01 V | 0% | 2% | 2% | 15% |
| 0.05 V | 2% | 11% | 13% | 18% |
| 0.2 V | 12% | 16% | 17% | 19% |
| 1 V or more | 17% | 17–19% | 17–19% | 19% |

At normal Rack levels, GAIN has almost no effect, and the output stays at about 1 V whatever the input level. For a cleaner sound, **attenuate the input to about 0.05 V**. To keep a volume envelope intact, put its VCA after SmashMaster.

## Gotchas

- **The output is 512 samples late**, about 11 ms at 48 kHz. To mix it with the dry signal without comb filtering, delay the dry signal to match. Bypassed sound isn't delayed, so switching bypass shifts the timing.
- **The output is silent for about 1 second after the module loads**, then fades in.
- **The BYPASS trigger input must fall to 0 V before it works again.** A gate or LFO that rests above 0 V switches bypass only once.

[SmashMaster in the VCV Library](https://library.vcvrack.com/NYSTHI/SmashMaster)
