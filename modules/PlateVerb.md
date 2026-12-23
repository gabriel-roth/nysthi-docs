# PlateVerb: Plate Reverb

**Tags:** [Effect](../TAGS.md#effect), [Reverb](../TAGS.md#reverb)

PlateVerb is a stereo plate reverb based on Jon Dattorro's design, with a smooth, dense tail, adjustable early reflections, a predelay of up to 400 ms, and a freeze button. The tail lasts from 0.6 to 16 seconds. There's no room size control.

[DissonantVerb](DissonantVerb.md) is the same reverb with two pitch shifters added.

![PlateVerb: Plate Reverb panel](images/PlateVerb.png)

*The default settings, which give a tail of about 7.5 seconds.*

## Basic use

1. Patch a sound to **in L**, or a stereo pair to both inputs. A single input feeds both sides.
2. Set the length with **DECAY**.
3. Set the amount of reverb with **DRY-WET**. The dry sound gets louder as you turn it up. <!-- bugs: as you turn it up: see *Bugs*. -->
4. Turn down **BOOST** to compensate.

## Controls

| Control | Function |
|---|---|
| **in L**, **in R** | Audio inputs, limited to ±5 V. The channels of a polyphonic cable are added together. |
| **EARLY REFLECTIONS** | Fades the dry sound from the plain input at 0 to a cluster of eight short echoes per side at 1. Default 0.7. |
| **PREDELAY** | Gap before the reverb, 0 to 400 ms. Default 80 ms. |
| **PREDELAY MIX** | Fades the reverb's input from undelayed to delayed. At the default of 0.5, the reverb starts twice, once directly and once after the predelay. Set it to 1 for an ordinary predelay. |
| **BANDWIDTH** | Low-pass filter on the reverb's input. Default 0.9, which is nearly flat. |
| **DECAY** | Length of the tail. See *Decay time*. |
| **DAMPING** | Darkens the tail slightly. At maximum, it cuts the tail to about half a second. |
| **DRY-WET** | Amount of reverb. <!-- bugs: See *Bugs*. --> |
| **BOOST** | Output gain, from silent at 0 to unity at 0.5 (the default) and double at 1. |
| **FREEZE** button and trigger input | Sustains the tail. See *Freeze*. |
| **out L**, **out R** | Limited to ±12 V. |

BANDWIDTH, DECAY, DAMPING, DRY-WET, and BOOST each have a CV input that adds to the knob. 10 V covers the full range.

## Decay time

Time for the tail to fade by 60 dB:

<!-- graph: platedecay -->
<!-- fold -->
| DECAY | 0 | 0.25 | 0.5 | 0.7 | 0.8 | 0.9 (default) | 0.95 | 0.98 (maximum) |
|---|---|---|---|---|---|---|---|---|
| Time | 0.6 s | 1 s | 1.7 s | 3 s | 4.4 s | 7.5 s | 11 s | 16 s |

## Bandwidth

Reduction at each frequency, compared with BANDWIDTH fully up:

<!-- graph: platebw -->
<!-- fold -->
| BANDWIDTH | 1 kHz | 2 kHz | 4 kHz | 8 kHz |
|---|---|---|---|---|
| 0 | −5 dB | −10 dB | −16 dB | −22 dB |
| 0.3 | | −2 dB | −5 dB | −9 dB |
| 0.5 | | | −2 dB | −5 dB |

## Freeze

FREEZE sustains the tail for about a minute, not indefinitely. The frozen sound is about 17 dB quieter after 10 seconds, 29 dB after 30 seconds, and 44 dB after a minute.

New sound still enters the reverb while it's frozen, and is sustained too. To hold only the current sound, mute the input first.

While FREEZE is on, only BANDWIDTH, DAMPING, and BOOST respond. The other knobs take effect when you turn it off.

<!-- bugs
## Bugs

- **DRY-WET never removes the dry sound.** Turning it up adds reverb and also makes the dry sound louder, up to twice the level (+6 dB) at fully wet. At the default settings the reverb is about 11 dB quieter than the dry sound; at fully wet it's about 5 dB quieter. Turn down BOOST to compensate. To get only the reverb, set DRY-WET to 1, EARLY REFLECTIONS to 0, and BOOST to 0.5, then cancel the dry sound by mixing in an inverted copy of the input at twice its level.
- **A knob saved at exactly 0 is ignored when the patch opens.** The module behaves as if the knob were at 0.5 until you move it. This affects EARLY REFLECTIONS, PREDELAY, PREDELAY MIX, DECAY, DRY-WET, and BOOST. Leave the knob slightly above 0 instead.
-->

## Gotchas

- **FREEZE isn't saved with the patch.**
- **The FREEZE trigger input must fall to 0 V before it works again.** A gate or LFO that rests above 0 V switches FREEZE only once.
- **The early reflections depend on the sample rate.** At 96 kHz their spacing is half what it is at 48 kHz.

[PlateVerb: Plate Reverb in the VCV Library](https://library.vcvrack.com/NYSTHI/PlateVerb)
