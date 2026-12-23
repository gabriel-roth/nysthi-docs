# RXG100ChanB

**Tags:** [Distortion](../TAGS.md#distortion), [Effect](../TAGS.md#effect), [Equalizer](../TAGS.md#equalizer), [Hardware clone](../TAGS.md#hardware-clone)

RXG100ChanB is a stereo distortion that emulates channel B of the Randall RG100 guitar preamp. Compared with [RXG100ChanA](RXG100ChanA.md), it distorts more readily, sounds harsher, and has a **BOOST** switch. It's also much quieter, with an output of about 0.3 V at the default settings.

![RXG100ChanB panel](images/RXG100ChanB.png)

*The default settings, with BOOST on.*

## Basic use

1. Patch a sound to **in L**, **in R**, or both. A single input feeds both outputs.
2. Set the distortion with **INPUT** and **GAIN**. If either is at 0, there's no sound.
3. For a milder sound, turn off **BOOST**.
4. Raise **VOLUME**, and amplify the output with another module if you need more. <!-- bugs: **Don't raise VOLUME with CV**: see *Bugs*. -->

## Controls

Each knob has a CV input and a CV amount knob.

| Control | Function |
|---|---|
| **BASS** | At 60 Hz: −11 dB at 0, +4 dB at 1. |
| **MID** | At 1 kHz: −5 dB at 0, +2 dB at 1. |
| **TREBLE** | At 4 kHz: −7 dB at 0, +5 dB at 1. |
| **PRESENCE** | At 8 kHz: −9 dB at 0, +2 dB at 1. |
| **INPUT** | Level going into the preamp. Default 0.5. |
| **GAIN** | Level going into the distortion. Default 0.5. |
| **BOOST** button and trigger input | Adds about 16 dB of gain. On by default. |
| **VOLUME** | Output level, **0 to 1**, default 0.5. At 1, a distorted sound peaks at about 1.5 V. |
| **BYPASS** button and trigger input | Switch bypass on and off. The light is on when the effect is **bypassed**. |
| **CV amount knobs** | 0 to 0.2, default 0.1. At the default, 5 V moves a knob by half its range, except VOLUME, which moves by its full range. |
| **in L**, **in R** | Audio inputs. A polyphonic cable uses its first channel. |
| **out L**, **out R** | Outputs. |

The tone figures are relative to the default setting of 0.5.

## Boost

Distortion of a 220 Hz sine wave, with the knobs at their defaults. This shows distortion only, not loudness. BOOST also adds about 16 dB of gain, so quiet signals are much quieter with it off:

<!-- graph: rxgb -->
<!-- fold -->
| Input peak | BOOST on | BOOST off |
|---|---|---|
| 0.05 V | 13% | 16%, and much quieter |
| 0.5 V | 34% | 27% |
| 5 V | 35% | 32% |

At normal Rack levels, the sound is heavily distorted either way. Turn down INPUT for a cleaner sound.

<!-- bugs
## Bugs

- **CV that pushes VOLUME past 1 silences the module permanently.** At the default settings, any CV above 2.5 V does this. Removing the CV, turning down the knob, and choosing Initialize don't bring the sound back. To recover, duplicate the module or reopen the patch. Use a VCA after the module instead of the VOLUME CV input.
-->

## Gotchas

- **The output is 512 samples late**, about 11 ms at 48 kHz. To mix it with the dry signal without comb filtering, delay the dry signal to match. Bypassed sound isn't delayed, so switching bypass shifts the timing.
- **The output is silent for about 1 second after the module loads**, then fades in.
- **The module cuts the bass heavily**, even more than Channel A.
- **The BYPASS and BOOST trigger inputs must fall to 0 V before they work again.** A gate or LFO that rests above 0 V switches them only once.

[RXG100ChanB in the VCV Library](https://library.vcvrack.com/NYSTHI/RXG100ChanB)
