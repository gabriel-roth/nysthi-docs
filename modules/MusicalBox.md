# MusicalBox

**Tags:** [Mixer](../TAGS.md#mixer), [Panning](../TAGS.md#panning), [Sampler](../TAGS.md#sampler)

MusicalBox plays eight samples, each with its own section, speed, pitch, level, pan, and outputs. Every row can also step through the audio files in the folder its sample came from, by trigger or pitch CV.

[MusicalBox2](MusicalBox2.md) has 16 rows that share one folder. [Sussudio](Sussudio.md) plays one sample with six playheads. All three play files only and can't record.

![MusicalBox panel](images/MusicalBox.png)

*Rows 2, 4, and 5 are looping, and row 5 plays only the middle half of its sample. Rows 1 and 3 are one-shots, row 6 is inactive, and rows 7 and 8 are empty.*

## Basic use

1. Right-click a row of the display and choose **Open WAV or AIFF File...**, or drop a file on the row.
2. Patch a trigger to the row's ▶ input, or turn on **CYCLED** and press ▶.
3. Patch the row's **L OUT R**, or the **GLOBAL OUTPUTS** for a mix.

## Controls for each row

| Control | Function |
|---|---|
| **ACTIVE** (jack and button) | Turns the row on or off. Each trigger toggles it. An inactive row keeps its position. All are on by default. |
| **GATED** | The row plays only while its start input is high, and restarts with every gate. |
| **CYCLED** | Loops. Off by default. |
| ▶ (jack and button) | Plays from the start point, or from the end point if the speed is negative. |
| ❚❚ (jack and button) | Stops, then continues from the same place on the next trigger. |
| Start and end (jacks and knobs) | The section to play. 0 to 10 V covers the whole sample. Each jack replaces its knob. |
| **CV-SPEED** (jack, blue knob, and red knob) | The red knob is the speed, −2 to 2, with a default of 1. The blue knob sets how much the jack changes it: fully up, 5 V adds 1. The blue knob starts at 0. |
| **OCT** | Transposes by −6 to 6 octaves. |
| **CV** | 1 V/octave pitch. 0 V leaves the speed unchanged. |
| **EOC** | A trigger at the end of the section. |
| **CV-VCA** (jack and knob) | Level CV, added to VOL. At the default of 0.2, 5 V adds 1 to VOL and −5 V takes 1 away. |
| **VOL** | Level, 0 to 2. Default 1. |
| **L OUT R** | Individual outputs. Patching either one removes that side of the row from the global output. |
| **PAN** | Fades between the left and right channels. |
| **BY MIDI-CV** | Selects a file from the folder, one file per semitone. 0 V (C4) is the first file. Negative voltages are ignored, and voltages past the end select the last file. |
| **PREV**, **NEXT** (jacks and buttons) | The previous or next file in the folder. Both wrap around. |

Only the first channel of a polyphonic cable is used. Changing the file doesn't start a stopped row, and the section keeps its proportions in the new file.

## Global controls

| Control | Function |
|---|---|
| **WAVE ZOOM** | Height of the waveforms in the display. |
| **ANTICLICK** | Smooths the jump when a sample starts or loops, over 0 to 33 ms. |
| **GLOBAL CV-SPEED** (jack, blue knob, and red knob) | Multiplies the speed of every row. The knobs and jack work like those of a single row. |
| **GLOBAL OUTPUTS** (knob and jacks) | The mix of all the rows whose own outputs aren't patched, with a level from 0 to 2. |

PAN is a linear crossfade. In the center, each side is at half level, so a full-scale file plays at ±2.5 V on both. Panned fully, it plays at ±5 V on one side. The global output adds the rows together without limiting: eight full-scale rows reach ±20 V at the default levels.

Playback interpolates between samples. A 1 kHz sine at other speeds has false tones about 60 dB below it.

## Menu

| Item | Function |
|---|---|
| **NAMES more visible** | Draws the file names more boldly. |
| **Output 0V when stopped** | Fades a stopped row to 0 V over 20 ms. On by default. With it off, the output holds its last voltage. |
| **Exclusive Play Mode** | Only one row plays at a time. While a row is playing, triggers for the others are ignored. |

Right-click a row of the display for its own menu:

| Item | Function |
|---|---|
| **DELETE ALL** | Empties the row. |
| **BUSY MODE** | Ignores ▶ while the row is playing. |
| **SELECT ALL** | Selects the whole sample. |
| **Open WAV or AIFF File...** | Loads a file into the row. |
| **CURRENT SAMPLES** | Lists the audio files in the same folder. Choose one to load it. |

## Gotchas

- **Exclusive Play Mode doesn't choke.** A new trigger never cuts off the row that's playing, so it doesn't work for open and closed hi-hats.
- **Start and end don't respond while a row is inactive.** The knobs take effect as soon as you turn ACTIVE on.
- **The start can't pass the end.** The section becomes empty and silent.
- **Unplugging the start or end CV leaves the section where it was.** Move the knob to take over.
- **The trigger inputs re-arm only at 0 V.** A clock or LFO with an offset triggers them only once.
- **A negative total at CV-VCA inverts the signal.** To control the level with a 0 to 10 V envelope alone, set VOL to 0 and CV-VCA to 0.1.

[MusicalBox in the VCV Library](https://library.vcvrack.com/NYSTHI/MusicalBox)
