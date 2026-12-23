# StereoPhaser2 phaser

**Tags:** [Effect](../TAGS.md#effect), [Phaser](../TAGS.md#phaser)

StereoPhaser2 is a stereo phaser with 4 or 6 allpass stages per side. It's a lighter version of [StereoPhaser](NYStereoPhaser.md), with fewer notches, less CPU use, and a dry/wet control. The LFO, sweep, and CV inputs work in the same way.

![StereoPhaser2 phaser panel](images/StereoPhaser2.png)

*A slow sine LFO sweeps the lower part of the range. The green lights show how far the sweep reaches.*

## Controls

| Control | Function |
|---|---|
| **STAGES** | 4 (down) or 6 (up) stages per side. |
| **ORDER** | First-order (down) or second-order (up) stages. |
| **BYPASS** button and jack | Sends the inputs straight to the outputs. |
| Waveform knob | LFO waveform: sine, triangle, falling sawtooth, or square. |
| **MOD FREQ** knob and jack | LFO speed, 0 to 10 Hz. At 0 the LFO stops. The right side runs 10% faster than the left. |
| **MOD DEPTH** knob and jack | How far the LFO or external modulator sweeps the notches. Negative settings sweep down instead of up. |
| **EXT MODULATOR** | Replaces the LFO on both sides. 0 to 5 V covers the full sweep. |
| **RESONANCE** knob and jack | Feedback. |
| **DEPTH** knob and jack | Level of the phased signal. |
| **BANDWIDTH** knob and jack | Width of the range the sweep can cover, 0 to 20 kHz. |
| **CENTER FREQ** knob and jack | Center of that range, 0 to 20 kHz. |
| **DRY - WET** | Dry/wet mix. The notches are deepest at maximum. |

The CV inputs multiply their knobs, and 5 V gives the knob's own setting.

As on StereoPhaser, the sweep starts at CENTER FREQ and covers half of BANDWIDTH, and the default settings are fast and high. For a slow phase, turn MOD FREQ almost to 0 and CENTER FREQ to about 0.1.

## Notches

| STAGES | ORDER 1 | ORDER 2 |
|---|---|---|
| 4 | 2 notches | 3 notches |
| 6 | 3 notches | 5 notches |

With 4 first-order stages, these are their frequencies:

<!-- graph: phaser2 -->
<!-- fold -->
| CENTER FREQ | Notches |
|---|---|
| 0 | 26 and 150 Hz |
| 0.1 (2 kHz) | 530 Hz and 3 kHz |
| 0.25 (5 kHz) | 1.3 and 7 kHz |
| 0.5 (10 kHz) | 2.6 and 12 kHz |
| 1 (20 kHz) | 5 and 17 kHz |

<!-- bugs
## Bugs

- **Too much DEPTH CV silences the module permanently.** With RESONANCE at 0.7 and DEPTH at its default, 10 V at the DEPTH jack does it. With both at maximum, 7 V is enough. Choose **Initialize** from the menu or reopen the patch to get the sound back. To avoid it, attenuate the DEPTH CV to about 5 V, or lower the knob.
- **The frequency labels on the green lights are wrong.** The lights are evenly spaced from 0 to 20 kHz.
-->

## Gotchas

- **The effect is loud.** With the default settings, a 5 V sawtooth comes out at about 11 V.
- **BYPASS isn't saved with the patch.**
- **The BYPASS jack needs a trigger that returns to 0 V.** If the voltage stays even slightly above 0 between pulses, only the first one works.
- **EXT MODULATOR ignores negative voltages**, and is read only about 50 times a second.
- **Polyphonic inputs are summed to mono.**

[StereoPhaser2 phaser in the VCV Library](https://library.vcvrack.com/NYSTHI/StereoPhaser2)
