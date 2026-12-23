# Dica33 303 filter

**Tags:** [Distortion](../TAGS.md#distortion), [Filter](../TAGS.md#filter)

Dica33 is a resonant low-pass filter with built-in distortion, in the style of a TB-303. It has a 12 dB/octave slope.

![Dica33 303 filter panel](images/Dica33.png)

*Resonance is turned up, with the cutoff a little above the middle.*

## Controls

| Control | Function |
|---|---|
| **RISORSTORE** knob | Resonance. |
| **RISORSTORE** jack | Changes the cutoff, not the resonance. <!-- bugs: See *Bugs*. --> |
| **CUTOFF** knob | Cutoff frequency. |
| **CUTOFF** jack | Multiplies the CUTOFF knob setting. See below. |
| **in**, **out** | Audio. |

## Cutoff

Most of the useful range is in the middle of the knob:

<!-- graph: dica -->
<!-- fold -->
| CUTOFF | Frequency |
|---|---|
| 0.3 | 115 Hz |
| 0.4 | 470 Hz |
| 0.5 (default) | 1.4 kHz |
| 0.6 | 3.6 kHz |
| 0.7 | 7.8 kHz |
| 0.8 | 15 kHz |

**The cutoff also depends on the sample rate.** This table is for 48 kHz. At 96 kHz every frequency doubles, so a patch sounds different if you change the rate.

**With a cable in the CUTOFF jack, 5 V gives the knob's own setting and 0 V closes the filter.** The CV multiplies the knob setting, so an envelope from 0 to 10 V sweeps from closed to twice the setting. With the knob at its default:

<!-- graph: dicacv -->
<!-- fold -->
| CV | Cutoff |
|---|---|
| 0 V | Closed |
| 2.5 V | 45 Hz |
| 4 V | 470 Hz |
| 5 V | 1.4 kHz |
| 6 V | 3.6 kHz |
| 7.5 V | 11 kHz |

It doesn't track 1 V/octave.

## Resonance

Resonance starts to be audible at about the middle of the knob. The peak is about 9 dB at 0.6, 25 dB at 0.8, and 40 dB at maximum. High settings ring, but the filter doesn't self-oscillate. Below the middle there's no peak, and the sound gets much duller.

## Distortion

Quiet signals are amplified by 13 dB, and louder ones saturate toward ±5 V. A 5 V input is heavily distorted. For a cleaner sound, attenuate the input to 0.5 V or less, which comes out at about 1.7 V.

<!-- bugs
## Bugs

- **The RISORSTORE jack changes the cutoff.** The CV multiplies the cutoff frequency and leaves the resonance as it is. With 0 V at the jack the filter is silent, and about 6 V gives the normal cutoff. Leave it unpatched and set the resonance with the knob. The filter has no working CV control of resonance.
-->

## Gotchas

- **Polyphonic inputs are summed to mono.**

[Dica33 303 filter in the VCV Library](https://library.vcvrack.com/NYSTHI/Dica33)
