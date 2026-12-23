# DissonantVerb: Plate Reverb

**Tags:** [Effect](../TAGS.md#effect), [Reverb](../TAGS.md#reverb)

DissonantVerb is [PlateVerb](PlateVerb.md) with two parallel pitch shifters on the reverb's input. They shift upward by up to four octaves, so the tail sounds at different pitches from the dry sound. The shifters are outside the feedback loop: the tail stays at the shifted pitch and doesn't keep climbing as it does in a typical shimmer reverb.

Decay times, freeze, and the rest of the reverb work as described on PlateVerb's page.

![DissonantVerb: Plate Reverb panel](images/DissonantVerb.png)

*The default settings. Both shifters are half mixed in: the first adds almost no shift, and the second shifts by a little over two octaves.*

## Basic use

1. Patch a sound to **in L**, or a stereo pair to both inputs.
2. Turn **DISS 2 MIX** to 0 to hear the first shifter by itself.
3. Turn **DISS 1 MIX** to 1 and raise **DISSONANCE1** slowly past 0.4.
4. Turn DISS 2 MIX back up to add the second shifter, which covers higher intervals.
5. Set the amount of reverb with **DRY-WET**.

## The pitch shifters

The outputs of the two shifters are mixed equally. Both have a rough, fluttering tone.

<!-- graph: dissonant -->
<!-- fold -->
| Knob setting | DISSONANCE1 | DISSONANCE2 |
|---|---|---|
| 0.1 | none | 1½ octaves |
| 0.2 (default) | almost none | 2 octaves and 3 semitones |
| 0.3 | almost none | 2¾ octaves |
| 0.4 | just under 1 semitone | |
| 0.5 | 2 semitones | 3½ octaves |
| 0.6 | 5½ semitones | |
| 0.7 | 10 semitones | |
| 0.8 | 16 semitones | |
| 0.9 | 23 semitones | |
| 1 | 30 semitones | over 4 octaves |

These intervals are approximate.

## Controls

| Control | Function |
|---|---|
| **in L**, **in R** | Audio inputs. A single input feeds both sides. The channels of a polyphonic cable are added together. |
| **DISSONANCE1**, **DISSONANCE2** | Amount of upward shift. |
| **DISS 1 MIX**, **DISS 2 MIX** | Fade each shifter from unshifted to shifted. The reverb contains some unshifted sound unless both are at 1. |
| **EARLY REFLECTIONS** | Fades the dry sound from the plain input at 0 to a cluster of short echoes at 1. |
| **PREDELAY**, **PREDELAY MIX** | Gap before the reverb, 0 to 400 ms, and a fade of the reverb's input from undelayed to delayed. |
| **BANDWIDTH** | Low-pass filter on the reverb's input. |
| **DECAY** | Length of the tail, about 0.6 to 16 seconds. |
| **DAMPING** | Darkens the tail slightly. At maximum, it cuts the tail to about half a second. |
| **DRY-WET** | Amount of reverb. <!-- bugs: See *Bugs*. --> |
| **BOOST** | Output gain, from silent at 0 to unity at 0.5 and double at 1. |
| **FREEZE** button and trigger input | Sustains the tail for about a minute. While it's on, the shifter controls don't respond. |
| **out L**, **out R** | Limited to ±12 V. |

The four shifter controls, BANDWIDTH, DECAY, DAMPING, DRY-WET, and BOOST each have a CV input that adds to the knob. 10 V covers the full range.

<!-- bugs
## Bugs

- **DRY-WET never removes the dry sound, and makes it louder as you turn it up.** The reverb is also quieter than PlateVerb's, about 16 dB below the dry sound at the default settings. Turn down BOOST to compensate, or see PlateVerb's page for a way to get only the reverb.
- **A knob saved at exactly 0 is ignored when the patch opens**, until you move it. This affects EARLY REFLECTIONS, PREDELAY, PREDELAY MIX, DECAY, DRY-WET, and BOOST. Leave the knob slightly above 0 instead.
-->

## Gotchas

- **FREEZE isn't saved with the patch.**
- **The FREEZE trigger input must fall to 0 V before it works again.**

[DissonantVerb: Plate Reverb in the VCV Library](https://library.vcvrack.com/NYSTHI/DissonantVerb)
