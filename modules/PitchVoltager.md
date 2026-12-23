# Pitch2Voltage

**Tags:** [Tuner](../TAGS.md#tuner), [Utility](../TAGS.md#utility)

Pitch2Voltage detects the pitch of a monophonic audio signal and outputs it at 1 V/octave, with transposition and smoothing. It responds faster than the voltage output of [HotTuna](HotTuna.md), and lets you trade low-note range for speed.

![Pitch2Voltage panel](images/PitchVoltager.png)

*A 440 Hz sine wave, transposed down an octave and up seven semitones. The output is 0.33 V, or E4.*

## Controls

| Control | Function |
|---|---|
| **in signal out** (left) | Audio to follow. |
| **in signal out** (right) | Passes the audio through unchanged. |
| **octave offset** | Transposes the output by −4 to +4 octaves. Drag to change. |
| **semitone offset** | Transposes the output by −11 to +11 semitones. Drag to change. |
| **fine offset** | Transposes the output by up to a semitone either way. |
| **voltage smoothing** | Glides between pitches. Default 0. See below. |
| **voltage out** | The detected pitch, with the offsets added. With no offsets, 0 V is C4. |

## Voltage smoothing

Smoothing has little effect in the lower half of the knob. The delays here are for reaching 90% of a new pitch at the default detection setting and a 48 kHz sample rate:

<!-- graph: p2v -->
<!-- fold -->
| Knob | Delay |
|---|---|
| 0 | 0.05 s |
| 0.4 | 0.12 s |
| 0.5 | 0.3 s |
| 0.6 (maximum) | 1.4 s |

## Menu

**DETECTION PRECISION ON LOW & SPEED** sets the lowest pitch the module can follow. The default is **Detect from 60Hz**. The delays named in the menu are lower than the real ones:

| Setting | Lowest sine wave detected | Total delay |
|---|---|---|
| 30Hz | 39 Hz | 0.09 s |
| 45Hz | 38 Hz | 0.06 s |
| 60Hz (default) | 78 Hz | 0.05 s |
| 90Hz | 72 Hz | 0.04 to 0.05 s |
| 120Hz | 155 Hz | 0.04 s |
| 180Hz | 145 Hz | 0.03 s |
| 240Hz | 310 Hz | 0.03 s |
| 360Hz | 305 Hz | 0.03 s |
| 480Hz | 625 Hz | 0.03 s |
| 720Hz | 575 Hz | 0.03 s |

Square waves are detected down to the named frequency or lower. For sine waves, 45Hz is the best setting for low notes: it's faster than 30Hz and reaches just as low. In the same way, 90Hz reaches lower than 60Hz, 180Hz lower than 120Hz, and so on.

These limits are for 44.1 and 48 kHz. At 96 kHz, the lowest pitch is about twice as high.

The steps in the output also get coarser with the higher settings. The pitch is accurate to 1 or 2 cents at 60Hz, but it can be off by about 20 cents at 720Hz.

<!-- bugs
## Bugs

- **Notes above about 1,400 Hz (F6) give a wrong voltage**, usually much too low. Transpose the source down, then add the octaves back with **octave offset**.
- **Saw waves aren't detected at certain pitches**, such as 640, 905, and 1,016 Hz at a 48 kHz sample rate. The output stays at the previous note or jumps to a wrong one. Use a sine or square wave, or filter the source.
-->

## Gotchas

- **The output holds the last pitch** when the signal stops or is unplugged.
- **Only the first channel of a polyphonic cable is used.**

[Pitch2Voltage in the VCV Library](https://library.vcvrack.com/NYSTHI/PitchVoltager)
