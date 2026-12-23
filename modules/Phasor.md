# Phasor

**Tags:** [Low-frequency oscillator](../TAGS.md#low-frequency-oscillator), [Oscillator](../TAGS.md#oscillator)

Phasor is an additive oscillator with 16 harmonics. Each one has its own level, phase, and detuning, all with CV, plus an audio output and a slow copy for modulation. You draw the spectrum as a row of bars.

It can also store the bars, phases, and detuning as keyframes and glide from one to the next, so a tone can change shape over time.

![Phasor panel](images/Phasor.png)

*The harmonic levels of a sawtooth. The even-numbered harmonics are set to −, so they rotate the opposite way. The red line across the bars marks a level of 1.*

## Basic use

1. Patch 1 V/octave pitch to **CV** and listen to **OUTPUT**. A new module plays a single sine wave.
2. Right-click the display and choose **Reset to SAW** to start from a fuller spectrum.
3. Drag the bars up and down.

## Controls

### Pitch and output

| Control | Function |
|---|---|
| **OUTPUT** knob and jack | Level and main output. |
| **ODD**, **EVEN** | The odd-numbered and even-numbered harmonics separately. |
| **BASE FREQ Hz** | Frequency at 0 V. Drag to change it. 65.41 Hz (C2) by default. <!-- bugs: by default, but see *Bugs*. --> |
| **OCTAVE** | Drag the display to set −5 to 5. CV also sets it, rounded to whole octaves. With the knob fully up, 1 V is one octave. |
| **LIN FM** knob and jack | Linear FM. With the knob fully up, 5 V doubles the frequency and −5 V stops it. |
| **EXP FM** knob and jack | Exponential FM. With the knob fully up, it tracks 1 V per octave. |
| **CV** | Pitch, 1 V per octave. Phasor is mono. |

### The 16 harmonics

Each column is one harmonic, from top to bottom:

| Control | Function |
|---|---|
| Upper output | This harmonic alone. The OUTPUT knob doesn't affect it. |
| Lower output | The same harmonic at one-thousandth of the frequency, for use as an LFO. |
| **+** or **−** | The direction in which the harmonic's phase rotates. |
| **MAGNITUDE** | Level. The red line is 1. |
| **MAGNITUDE CV ATTEN** and **CV** | Add to the level. The knob is an attenuverter. With it fully up, 5 V adds 1. |
| **PHASE** | Phase, 0° to 360°. |
| **PHASE CV** | Adds to PHASE. 5 V adds 360°. |
| **FREQUENCY TRIM** | Detunes the harmonic by up to ±20%. |
| **TRIM ATTENUATOR** and **CV IN** | Add to the trim. With the knob fully up, 1 V reaches the 20% limit. |

### Moving all the bars

| Control | Function |
|---|---|
| **TILT** | Raises all the harmonics. Turned right, it raises the high ones most; turned left, the low ones. |
| **OFFSET** | Raises or lowers every harmonic by the same amount. |

Both have a CV jack with an attenuverter.

## Keyframe animator

A **keyframe** is a snapshot of all the magnitudes, phases, and trims. Phasor glides from each keyframe to the next.

1. Set **NEXT KF TIME**: the time taken to reach the keyframe you're about to store.
2. Draw a sound and press **SNAP KF !**.
3. Repeat for each keyframe. You need at least two.
4. Press **RUN/HALT**.

The animation starts from the sound of the last keyframe and glides to keyframe 1, then 2, and so on. After the last one, it stops and the sound jumps back to the settings on the display.

| Control | Function |
|---|---|
| **SNAP KF !** | Stores a keyframe at the end of the list. |
| **RUN/HALT** | Starts or stops the animation. |
| **PAUSE/CONT** | Freezes or continues the animation. |
| **RESET** | Restarts a running animation. |
| **LOOP** | On: repeats the animation until you press RUN/HALT. |
| **KF COUNT**, **TOT TIME** | Number of keyframes and total length in seconds. Dragging TOT TIME stretches the whole animation. |
| **CURRENT KF** | Selects a keyframe. |
| **CURR KF TIME** | Time taken to reach the selected keyframe. |
| **CURR KF DEL**, **DELETE ALL KF** | Delete the selected keyframe, or all of them. |

SNAP, RUN, PAUSE, and RESET have trigger inputs. LOOP doesn't. The keyframes are saved with the patch, and so is whether the animation is running.

## Menu

Right-click the display, not the panel.

| Item | Function |
|---|---|
| **Full Reset** | Clears the magnitudes, phases, and trims, and centers the MAGNITUDE CV ATTEN knobs. |
| **Set Harmonics ratio to…** | Changes which frequencies the 16 columns play. See below. |
| **Low Power Mode** | Turns off the 16 slow outputs and uses less CPU. |
| **Frequency Trimmers as FM inputs** | Removes the 20% limit from the TRIM CV inputs, for FM of individual harmonics. |
| **Zoom Reset**, **Show Phasor**, **Show Path**, **Show Wave** | Set what the display shows. |
| **Reset to SAW**, **SQUARE**, or **TRIANGLE** | Preset spectra. |
| **Load Current Frame To Screen**, **Save Screen To Current Frame** | Edit a stored keyframe. |
| **Add 1**, **10**, or **100 Random KFs** | Adds random keyframes. The settings of harmonics 1 and 2 are the limits of the random range, and NEXT KF TIME is the longest time. |
| **Randomize All…**, **Zero All…**, **Reset All…** | Change a whole row at once. |

| Harmonics ratio | Frequencies |
|---|---|
| **standard tuning** | 1, 2, 3, 4… times the note. |
| **square of position** | 1, 4, 9, 16… |
| **cube of position** | 1, 8, 27, 64… Columns too high to hear go silent. |
| **square root of position** | 1, 1.41, 1.73, 2… |
| **Hammond B3 wheels** | About 0.5, 1.5, 1, 2, 3, 4, 5, 6, and 8. Columns 10 to 16 are silent. |

<!-- bugs
## Bugs

- **Phasor is only in tune when Rack runs at 44.1 kHz.** At 48 kHz, it's about one and a half semitones sharp. At 96 kHz, it's more than an octave sharp. To get C2 at 0 V, set BASE FREQ to 60.09 at 48 kHz or 30.04 at 96 kHz.
- **If you save a patch with harmonic 1 at zero, it comes back at full level.** The bar still shows zero. Move the bar and return it to zero after loading, or save it very slightly above zero.
-->

## Gotchas

- **A single harmonic at 1 is only a 1 V signal, and OUTPUT can only double it.** The harmonics add up, though: all 16 at full level reach 12 V or more.
- **SNAP stores what you hear, including the effect of any CV, TILT, and OFFSET.** If these are still active when the animation runs, they're applied a second time. Center TILT and OFFSET and unplug the CVs before you run it.
- **A voltage at the OCTAVE input replaces the number on the display, and the new number stays when you unplug the cable.**
- **Initialize keeps the keyframes.** Use DELETE ALL KF to delete them.

[Phasor in the VCV Library](https://library.vcvrack.com/NYSTHI/Phasor)
