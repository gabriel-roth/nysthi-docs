# MagisterFuzz

**Tags:** [Distortion](../TAGS.md#distortion), [Effect](../TAGS.md#effect), [Hardware clone](../TAGS.md#hardware-clone)

MagisterFuzz is a stereo fuzz with CV control and triggered bypass. It's modeled on the diode version of the Maestro MFZ-1 guitar pedal and based on Valdemar Erlingsson's Mr Fuzz plugin. Like a pedal, it expects a quiet, guitar-level signal, and it behaves very differently at normal Rack levels.

![MagisterFuzz panel](images/MagisterFuzz.png)

*Default settings.*

## Getting a fuzz sound

**Turn hot signals down first.** The fuzz is strongest on quiet signals. A small amount of clean signal always passes through, and at normal Rack levels it becomes louder than the clipped signal, so raising DRIVE makes the sound louder and cleaner.

Distortion of a 220 Hz sine wave, with FILTER and VOLUME at their defaults (higher means more fuzz):

<!-- graph: magister -->
<!-- fold -->
| Input peak | DRIVE 0.1 | DRIVE 0.5 (default) | DRIVE 1 |
|---|---|---|---|
| 0.05 V | 18% | 51% | 36% |
| 0.5 V | 51% | 30% | 12% |
| 1 V | 46% | 22% | 7% |
| 5 V | 30% | 8% | 2% |

For a 5 V oscillator, attenuate it to about 0.05–0.5 V before the input, or keep DRIVE very low. Use VOLUME to restore the level.

## Controls

Each of the three main knobs has a small CV amount knob and a CV input to its right.

| Control | Function |
|---|---|
| **in L**, **in R** | Audio inputs. If only one is patched, it feeds both outputs. Only the first channel of a polyphonic cable is used. |
| **BYPASS** | The button or a trigger switches bypass on and off. The light is on when the effect is **bypassed**. |
| **DRIVE** | Gain before the clipping stage, 0.01 to 1. Default 0.5. |
| **FILTER** | Low-pass filter on the clipped signal, from about 1.6 kHz at 0 to 9.6 kHz at 1. Default 0.5 (about 3 kHz). It doesn't affect the clean signal. |
| **VOLUME** | Output level, 0 to 2. Default 1. The curve is steep: 1.5 is about 5 times as loud as 1. |
| **CV amount knobs** | 0 to 0.2, default 0.1. At the default, 5 V of CV moves DRIVE or FILTER by half its range, and VOLUME by 1. At maximum, 5 V covers the full range. |
| **out L**, **out R** | Limited to ±20 V. |

## Gotchas

- **It adds a delay of 512 samples**, about 11 ms at 48 kHz. Mixing the output with the dry signal causes comb filtering unless you delay the dry signal to match. Bypassed audio isn't delayed, so switching bypass shifts the timing.
- **It is silent for about 1 second after loading**, then fades in over about 0.2 seconds (at 48 kHz).
- **Low frequencies are reduced**: about 2 dB at 60 Hz and 7 dB at 30 Hz.

## Signal path

1. High-pass filter at 15 Hz.
2. DRIVE gain.
3. Fixed gain stage.
4. Diode clipping, using a lookup table.
5. FILTER low-pass.
6. A small amount of the signal from step 3 is mixed back in, unclipped (0.22%). This is the clean signal described above.
7. High-pass filter at 30 Hz.
8. VOLUME.

## Hidden setting

The delay comes from processing audio in blocks on a separate thread. No menu item controls this, but you can remove the delay by changing `m_multithreaded` to `false` in the patch file. Initialize turns the setting back on.

[MagisterFuzz in the VCV Library](https://library.vcvrack.com/NYSTHI/MagisterFuzz)
