# RodentV2

**Tags:** [Distortion](../TAGS.md#distortion), [Effect](../TAGS.md#effect), [Hardware clone](../TAGS.md#hardware-clone)

RodentV2 is a stereo distortion that emulates the ProCo Rat guitar pedal. It's a port of Valdemar Erlingsson's Rodent V2 plugin. Four switches for circuit modifications change the gain, the bass, and the clipping, and they affect the sound more than the knobs do. All four are on by default, which is one of the cleaner combinations.

The other distortion modules based on Erlingsson's plugins are [SmashMaster](SmashMaster.md), [MagisterFuzz](MagisterFuzz.md), and [RXG100](RXG100ChanA.md).

![RodentV2 panel](images/RodentV2.png)

*The default settings, with all four switches on.*

## Basic use

1. Patch a sound to **in L**, **in R**, or both. A single input feeds both outputs.
2. Set the distortion with **GAIN**.
3. Turn up **FILTER** to darken it.
4. Turn **RUETZ** off for much more distortion, then try the other switches.

## Controls

Each knob has a CV input and a CV amount knob.

| Control | Function |
|---|---|
| **GAIN** | Amount of distortion. Default 0.5. |
| **FILTER** | Low-pass filter that gets darker as you turn it **up**. At 0 it's brightest. At 1 it cuts above about 500 Hz. Default 0.5. |
| **VOLUME** | Output level, 0 to 2, default 1. The curve is steep: 1.5 is about 5 times as loud as 1, and 2 is about 20 times as loud. |
| **RUETZ**, **TURBO**, **TIGHT**, **OD** buttons and trigger inputs | Switch each modification on and off. All on by default. |
| **BYPASS** button and trigger input | Switch bypass on and off. The light is on when the effect is **bypassed**. |
| **CV amount knobs** | 0 to 0.2, default 0.1. At the default, 5 V moves GAIN or FILTER by half its range, and VOLUME by 1. At maximum, 5 V covers the full range. |
| **in L**, **in R** | Audio inputs. A polyphonic cable uses its first channel. |
| **out L**, **out R** | Limited to ±20 V. |

## The switches

| Switch | Effect when on |
|---|---|
| **RUETZ** | Lowers the gain by about 14 dB, for a cleaner sound. |
| **TURBO** | Raises the clipping level, so distorted sounds are louder. |
| **TIGHT** | Cuts the bass. |
| **OD** | Makes loud signals louder and much cleaner. |

Distortion of a 220 Hz sine wave with the knobs at their defaults:

| Switches | 0.05 V in | 0.5 V in | 5 V in |
|---|---|---|---|
| All on (default) | 0% | 6% | 29% |
| All off | 34% | 40% | 40% |
| Only RUETZ on | 29% | 40% | 40% |
| Only TURBO on | 29% | 40% | 40% |
| Only TIGHT on | 4% | 31% | 40% |
| Only OD on | 32% | 24% | 4% |
| All but RUETZ | 0% | 23% | 32% |

With OD on and TIGHT off, a 5 V input comes out at about 5 V instead of 1 V.

## Input level

Distortion of the same sine wave with all four switches on:

<!-- graph: rodent -->
<!-- fold -->
| Input peak | GAIN 0.1 | GAIN 0.5 | GAIN 1 |
|---|---|---|---|
| 0.05 V | 0% | 0% | 1% |
| 0.5 V | 0% | 6% | 35% |
| 1 V | 0% | 21% | 37% |
| 5 V | 7% | 29% | 30% |

For mild distortion at normal Rack levels, keep GAIN below 0.25. The output of a distorted sound stays at about 1 V. Set VOLUME to about 1.5 for a 5 V output.

## Gotchas

- **The output is 512 samples late**, about 11 ms at 48 kHz. To mix it with the dry signal without comb filtering, delay the dry signal to match. Bypassed sound isn't delayed, so switching bypass shifts the timing.
- **The output is silent for about 1 second after the module loads**, then fades in.
- **The trigger inputs must fall to 0 V before they work again.** A gate or LFO that rests above 0 V switches BYPASS or a modification only once.

[RodentV2 in the VCV Library](https://library.vcvrack.com/NYSTHI/RodentV2)
