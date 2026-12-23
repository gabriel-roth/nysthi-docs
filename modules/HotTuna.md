# HotTuna TUNER

**Tags:** [Tuner](../TAGS.md#tuner), [Visual](../TAGS.md#visual)

HotTuna is a chromatic tuner for audio signals and for 1 V/octave pitch voltages. It also has an adjustable reference pitch with its own sine output, and an output that converts the detected pitch to 1 V/octave.

[GranTunismo](GranTunismo.md) is the large-screen version, with only the audio tuner.

![HotTuna TUNER panel](images/HotTuna.png)

*A 442 Hz sine wave is patched to the signal input. It reads as A4, 8 cents sharp.*

## Controls

| Control | Function |
|---|---|
| **TUNE A (LA)** (knob) | Reference pitch for A4, from 419 to 463 Hz. Default 440 Hz. |
| **TUNE A (LA)** (jack) | A ±5 V sine wave at the reference pitch, for tuning by ear. |
| **USE DO RE MI** | Shows note names as Do, Re, Mi instead of C, D, E. |
| **USE ♭** | Names the black keys as flats instead of sharps. |
| **LOW FREQUENCIES MODE** | Switches to a detector for low notes. See below. |
| **OCTAVE** | Shifts the reading of the voltage input by −2 to +2 octaves. It has no effect on the signal input. |
| **in voltage** (left) | Pitch voltage to read. 0 V is C4. |
| **in voltage** (right) | Passes the voltage through unchanged. |
| **in signal** (left) | Audio to tune. |
| **in signal** (right) | Passes the audio through unchanged. |
| **freq to voltage** (knob) | Transposes the voltage output by −2 to +2 octaves. |
| **freq to voltage** (jack) | The pitch of the signal input at 1 V/octave. 0 V is C4. |

If both inputs are patched, the display shows the signal input.

## Display

The scale covers one semitone either side of the note, and each mark is 20 cents. The display also shows the note and its neighbors, the frequency, the MIDI note number with the deviation in cents, and the reference pitch.

The note name turns green within 4 cents of the target and red within about half a cent. A red background means the reading is unstable.

## Detection range

| Mode | Range |
|---|---|
| Normal | About 30 Hz to 8 kHz. |
| LOW FREQUENCIES MODE | 10 Hz to about 1,200 Hz. Higher notes give a wrong reading. |

In normal mode the reading is accurate to a cent or two up to 2 kHz, and then drifts sharp: about 6 cents at 4 kHz and 18 cents at 8 kHz, at a 48 kHz sample rate. The voltage output has the same error. At 96 kHz, normal mode only reaches down to about 48 Hz.

The voltage output follows a change of pitch in about 0.1 seconds. For a faster response, use [Pitch2Voltage](PitchVoltager.md).

<!-- bugs
## Bugs

- **LOW FREQUENCIES MODE fails on saw waves at certain pitches.** A 440 Hz saw gives no reading at 48 kHz, for example, although neighboring pitches do. Tune with a sine or square wave, or use normal mode.
-->

## Gotchas

- **The voltage output holds its last value** when the signal stops or is unplugged.
- **Polyphonic signals are mixed together** before detection. The voltage input uses only the first channel.

[HotTuna TUNER in the VCV Library](https://library.vcvrack.com/NYSTHI/HotTuna)
