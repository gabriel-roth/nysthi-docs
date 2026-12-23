# StereoPhaser Phaser

**Tags:** [Effect](../TAGS.md#effect), [Phaser](../TAGS.md#phaser)

StereoPhaser is a stereo phaser with 12 or 24 allpass stages per side. Each stage is a second- or fourth-order filter, so it produces between 10 and 40 notches. A built-in LFO sweeps them, or you can patch in your own modulator. [StereoPhaser2](StereoPhaser2.md) is a lighter version with 2 to 5 notches and a dry/wet control.

![StereoPhaser Phaser panel](images/NYStereoPhaser.png)

*A slow triangle LFO sweeps the lower part of the range. The green lights show how far the sweep reaches.*

## Basic use

1. Patch audio to one or both inputs. A single input feeds both sides.
2. **Turn CENTER FREQ and MOD FREQ down.** The defaults, 10 kHz and 5 Hz, give a fast, high sweep. For a classic slow phase, start with CENTER FREQ at about 0.25, BANDWIDTH at about 0.5, and MOD FREQ just above 0.
3. Turn up MOD DEPTH for a wider sweep, and RESONANCE for a stronger effect.

## Controls

| Control | Function |
|---|---|
| **STAGES** | 12 (down) or 24 (up) stages per side. |
| **ORDER** | Second-order (down) or fourth-order (up) stages. |
| **BYPASS** button and jack | Sends the inputs straight to the outputs. |
| Waveform knob | LFO waveform: sine, triangle, falling sawtooth, or square. The lights show which is selected. |
| **MOD FREQ** knob and jack | LFO speed, 0 to 10 Hz. At 0 the LFO stops. |
| **MOD DEPTH** knob and jack | How far the LFO or external modulator sweeps the notches. Negative settings sweep down instead of up. |
| **EXT MODULATOR** | Replaces the LFO on both sides. 0 to 5 V covers the full sweep. |
| **RESONANCE** knob and jack | Feedback. It has no further effect above 0.9. |
| **DEPTH** knob and jack | Level of the phased signal, and so the depth of the notches. At 0 you hear only the dry signal. |
| **BANDWIDTH** knob and jack | Width of the range the sweep can cover, 0 to 20 kHz. |
| **CENTER FREQ** knob and jack | Center of that range, 0 to 20 kHz. |

The CV inputs multiply their knobs: 5 V gives the knob's own setting, 10 V doubles it, and 0 V is the same as turning the knob to 0. If a knob is at 0, its CV does nothing.

## Notches

| STAGES | ORDER 2 | ORDER 4 |
|---|---|---|
| 12 | 10 notches | 20 notches |
| 24 | 20 notches | 40 notches |

The notches spread upward from well below the CENTER FREQ setting. These are the lowest three with 12 second-order stages:

<!-- graph: phaser1 -->
<!-- fold -->
| CENTER FREQ | Lowest notches |
|---|---|
| 0.1 (2 kHz) | 13, 41, and 74 Hz |
| 0.25 (5 kHz) | 70, 230, and 420 Hz |
| 0.5 (10 kHz) | 250, 770, and 1400 Hz |
| 1 (20 kHz) | 760, 2300, and 3900 Hz |

They're lower at higher sample rates. At 96 kHz, the first notch at a CENTER FREQ of 0.5 is at about 140 Hz.

## The sweep

The LFO is unipolar, so the sweep starts at CENTER FREQ and moves in one direction. With MOD DEPTH at 1 it goes up by half of BANDWIDTH, and at −1 it goes down by half. The sweep can't go below 100 Hz or above 20 kHz.

The right LFO runs 10% faster than the left, so the two sides drift in and out of step. An external modulator moves both sides together.

The row of green lights shows the range set by BANDWIDTH and CENTER FREQ.

<!-- bugs
## Bugs

- **Too much DEPTH CV silences the module permanently.** When RESONANCE and DEPTH are both high, the feedback runs away and the output fails. With RESONANCE at 0.7 and DEPTH at its default, 10 V at the DEPTH jack does it. With both at maximum, 7 V is enough. Turning the knobs down doesn't bring the sound back. Choose **Initialize** from the menu or reopen the patch. To avoid it, attenuate the DEPTH CV to about 5 V, or lower the knob.
- **The frequency labels on the green lights are wrong.** The lights are evenly spaced from 0 to 20 kHz, so the one in the middle is 10 kHz.
-->

## Gotchas

- **The effect is loud.** Resonant peaks add up to 10 dB, and with the default settings a 5 V sawtooth comes out at 11 to 12 V.
- **BYPASS isn't saved with the patch.**
- **EXT MODULATOR ignores negative voltages.** Offset a bipolar LFO first. The input is also read only about 50 times a second, so fast modulation is stepped.
- **Polyphonic inputs are summed to mono.**

[StereoPhaser Phaser in the VCV Library](https://library.vcvrack.com/NYSTHI/NYStereoPhaser)
