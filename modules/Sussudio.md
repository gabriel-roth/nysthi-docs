# Sussudio

**Tags:** [Mixer](../TAGS.md#mixer), [Panning](../TAGS.md#panning), [Sampler](../TAGS.md#sampler)

Sussudio plays one sample with six independent playheads. Each playhead has its own section of the sample, speed, pitch, level, and pan. A built-in sequencer, the KEYFRAMER, stores and recalls the sections and levels of all six at once.

[MusicalBox](MusicalBox.md) has the same controls for eight different samples. Sussudio plays files only and can't record.

![Sussudio panel](images/Sussudio.png)

*The first four playheads loop a quarter of the sample each, at different speeds. The fifth is in gate mode, and the sixth is inactive.*

## Basic use

1. Choose **Open WAV or AIFF File...** from the menu, or drop a file on the module. All six playheads start looping the whole sample.
2. Patch the **GLOBAL OUTPUTS**.
3. Turn down **VOL**, or turn off **ACTIVE**, for the playheads you don't need.
4. Set a start and an end point for each of the others, and change their speeds.

## Controls for each playhead

| Control | Function |
|---|---|
| **ACTIVE** (jack and button) | Turns the playhead on or off. Each trigger toggles it. An inactive playhead keeps its position. All are on by default. |
| **GATED** | The playhead runs only while its start input is high, and restarts with every gate. |
| **CYCLED** | Loops. On by default. |
| ▶ (jack and button) | Plays from the start point, or from the end point if the speed is negative. |
| ❚❚ (jack and button) | Stops, then continues from the same place on the next trigger. |
| Start and end (jacks and knobs) | The section to play. 0 to 10 V covers the whole sample. Each jack replaces its knob. |
| **CV-SPEED** (jack, blue knob, and red knob) | The red knob is the speed, −2 to 2, with a default of 1. The blue knob sets how much the jack changes it: fully up, 5 V adds 1. The blue knob starts at 0. |
| **OCT** | Transposes by −6 to 6 octaves. |
| **CV** | 1 V/octave pitch. 0 V leaves the speed unchanged. |
| **EOC** | A trigger at the end of the section. |
| **CV-VCA** (jack and knob) | Level CV, added to VOL. At the default of 0.2, 5 V adds 1 to VOL and −5 V takes 1 away. |
| **VOL** | Level, 0 to 2. Default 1. |
| **L OUT R** | Individual outputs. Patching either one removes that side of the playhead from the global output. |
| **PAN** | Fades between the left and right channels. |

Only the first channel of a polyphonic cable is used.

## Global controls

| Control | Function |
|---|---|
| **SAMPLE SELECT BY MIDI-CV** | Selects a file from the folder of the loaded one, one file per semitone. 0 V (C4) is the first file. Negative voltages are ignored, and voltages past the end select the last file. |
| **PREV**, **NEXT** (jacks and buttons) | The previous or next file in the folder. Both wrap around. |
| **WAVE ZOOM** | Height of the waveform in the display. |
| **ANTICLICK** | Smooths the jump when a playhead starts or loops, over 0 to 33 ms. |
| **GLOBAL CV-SPEED** (jack, blue knob, and red knob) | Multiplies the speed of every playhead. The knobs and jack work like those of a single playhead. |
| **GLOBAL OUTPUTS** (knob and jacks) | The mix of all the playheads whose own outputs aren't patched, with a level from 0 to 2. |

A new sample keeps each section at the same proportion of its length, so a playhead that covered the second quarter still does.

PAN is a linear crossfade. In the center, each side is at half level, so a full-scale file plays at ±2.5 V on both. Panned fully, it plays at ±5 V on one side. The global output adds the playheads together without limiting: six full-scale playheads reach ±15 V at the default levels.

Playback interpolates between samples. A 1 kHz sine at other speeds has false tones about 60 dB below it.

## KEYFRAMER

A keyframe stores four settings for all six playheads: ACTIVE, start, end, and VOL. Speeds, pitches, PAN, GATED, CYCLED, and the choice of file aren't stored.

| Control | Function |
|---|---|
| **total frames**, **current frame** | The number of keyframes, and the current one. |
| **save** | Stores the settings as a new keyframe. |
| **reset** | Returns to the current keyframe as stored. |
| **upd** | Stores the settings in the current keyframe. |
| **del** | Deletes the current keyframe. |
| **first** | Selects the first keyframe. |
| ◀, ▶ | The previous or next keyframe. Both wrap around. |
| **rnd** | Selects a random keyframe. |
| **sel** (knob and jack) | Selects a keyframe. The jack takes one semitone per keyframe, starting from C3 (−1 V). |

Every button has a trigger jack below it. Recalling a keyframe moves the knobs, and restarts the playheads that are running unless you turn that off in the menu.

## Menu

| Item | Function |
|---|---|
| **Don't reset playhead on keyframe change (if possible)** | A playhead continues from its position if that's inside its new section. Off by default. |
| **Output 0V when stopped** | Fades a stopped playhead to 0 V over 20 ms. On by default. With it off, the output holds its last voltage. |
| **Open WAV or AIFF File...** | Loads a file. |
| **CURRENT FILES** | Lists the audio files in the same folder. Choose one to load it. |

Right-click the display for **BUSY mode**, which ignores the start inputs of playheads that are already running, for commands that select the whole sample for a playhead, and for **DELETE ALL Slices (option key down!)**, which deletes the keyframes.

<!-- bugs
## Bugs

- **Initialize leaves the module silent.** It keeps the name of the loaded file but empties every section, and moving the knobs doesn't bring the sound back. At most, ▶ puts out a constant voltage. Load a file again.
-->

## Gotchas

- **Start and end don't respond while a playhead is inactive.** The knobs take effect as soon as you turn ACTIVE on.
- **The start can't pass the end.** The section becomes empty and silent.
- **Unplugging the start or end CV leaves the section where it was.** Move the knob to take over.
- **The trigger inputs re-arm only at 0 V.** A clock or LFO with an offset triggers them only once.
- **A negative total at CV-VCA inverts the signal.** To close a playhead completely with a 0 to 10 V envelope, set VOL to 0 and CV-VCA to 0.1.

[Sussudio in the VCV Library](https://library.vcvrack.com/NYSTHI/Sussudio)
