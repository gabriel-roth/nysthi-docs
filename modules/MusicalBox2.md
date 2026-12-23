# MusicalBox2

**Tags:** [Drum](../TAGS.md#drum), [Mixer](../TAGS.md#mixer), [Panning](../TAGS.md#panning), [Sampler](../TAGS.md#sampler)

MusicalBox2 is a 16-row version of [MusicalBox](MusicalBox.md) in which every row plays a file from the same folder. Opening one file fills all 16 rows, which makes it quick to load a drum kit. It has no knobs or CV inputs for the start and end points: you set them in the display.

![MusicalBox2 panel](images/MusicalBox2.png)

*Every row has a sample. The even rows are looping, row 6 has a shorter section selected, and the last row is inactive.*

## Basic use

1. Choose **Open WAV or AIFF File...** from the menu, or drop a file or folder on the module. The file goes into the first row, and the files that follow it alphabetically go into the others. If the folder has fewer than 16, they repeat from the beginning of the folder.
2. Use **PREV** and **NEXT** to choose a different file for a row.
3. Patch triggers to the ▶ inputs and take the mix from the **GLOBAL OUTPUTS**.

## Controls for each row

These work as they do in [MusicalBox](MusicalBox.md#controls-for-each-row).

| Control | Function |
|---|---|
| **ACTIVE** (jack and button) | Turns the row on or off. Each trigger toggles it. On by default. |
| **GATED** | The row plays only while its start input is high. |
| **CYCLED** | Loops. Off by default. |
| ▶ (jack and button) | Plays from the start point. |
| ❚❚ (jack and button) | Stops, then continues from the same place on the next trigger. |
| **CV-SPEED** (jack, blue knob, and red knob) | Speed, −2 to 2 on the red knob. With the blue knob fully up, 5 V at the jack adds 1. |
| **OCT** | Transposes by −6 to 6 octaves. |
| **CV** | 1 V/octave pitch. |
| **EOC** | A trigger at the end of the section. |
| **VOL-VCA** (jack and knob) | Level CV, added to VOL. At the default of 0.2, 5 V adds 1. |
| **VOL** | Level, 0 to 2. |
| **L OUT R** | Individual outputs. Patching either one removes that side of the row from the global output. |
| **PAN** | Fades between the left and right channels. |
| **BY MIDI-CV** | Selects a file, one per semitone from C4 (0 V). |
| **PREV**, **NEXT** (jacks and buttons) | The previous or next file. |

The rows are numbered 1 to 8 twice on the panel.

## Global controls

| Control | Function |
|---|---|
| **ZOOM** | Height of the waveforms in the display. |
| **ANTICLICK** | Smooths the jump when a sample starts or loops, over 0 to 33 ms. |
| **GLOBAL CV-SPEED** (jack, blue knob, and red knob) | Multiplies the speed of every row. |
| **GLOBAL OUTPUTS** (knob and jacks) | The mix of all the rows whose own outputs aren't patched, with a level from 0 to 2. There's no limiting: 16 full-scale rows reach ±40 V. |

## Menu

| Item | Function |
|---|---|
| **REMOVE ALL DATA** | Empties the module. |
| **RESET ALL SELECTIONS** | Selects the whole sample in every row. |
| **BUSY MODE** | Ignores ▶ in rows that are already playing. |
| **Exclusive Play Mode** | Only one row plays at a time. While a row is playing, triggers for the others are ignored. |
| **USE MAX 2MB SAMPLES** | Leaves files over 2 MB out when you open a file or folder. On by default. |
| **Open WAV or AIFF File...** | Loads a file and fills every row. |

Right-click a row of the display to select the whole sample or to choose another file from the folder.

## Gotchas

- **Opening or dropping a file replaces all 16 rows.** To change one row, use PREV, NEXT, or its menu in the display.
- **Long files may be missing.** The 2 MB limit is about 11 seconds of 16-bit stereo at 44.1 kHz. Turn off **USE MAX 2MB SAMPLES** and open the file again.
- **A stopped row holds its last voltage.** Unlike MusicalBox, there's no option to return to 0 V. Follow it with a DC blocker if samples end on a nonzero value.
- **The trigger inputs re-arm only at 0 V.** A clock or LFO with an offset triggers them only once.

[MusicalBox2 in the VCV Library](https://library.vcvrack.com/NYSTHI/MusicalBox2)
