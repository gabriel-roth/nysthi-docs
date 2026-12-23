# Simpliciter

**Tags:** [Recording](../TAGS.md#recording), [Sampler](../TAGS.md#sampler)

Simpliciter is a stereo sampler and looper with overdubbing and a large waveform display. It cuts a sample into slices in three ways: at positions you store by hand, into equal parts, or at detected peaks. Triggers and CV then choose the slice to play.

[Simpliciter Multi](Simpliciter2.md) is the version for polyphonic cables and also records CV. [confusingSimpler](confusingSimpler.md) is a narrow version of Simpliciter without peak detection. For tape-style starts, stops, and reverses, place [SimplerTapeControl](SimplerTapeControl.md) directly to its right.

![Simpliciter panel](images/Simpliciter.png)

*The loop is stored as four slices, and the second one is playing at half speed with a little LFO modulation.*

## Basic use

1. Choose **Open WAV or AIFF File...** from the menu, or drop a file on the module. It starts looping.
2. Patch **L out** and **R out**. A mono file plays on both.
3. For one-shots, turn **loop** off and patch a trigger to **start**.

To record, patch a signal to **L in** and **R in**, turn **sos** off, press **rec**, and press it again to stop. The recording replaces the sample and starts playing. Save it before you close the patch, as described in *Recording*.

## Controls

### INPUT

| Control | Function |
|---|---|
| **L in**, **R in** | Audio inputs. L isn't copied to R. Only the first channel of a polyphonic cable is used. |
| **rec** (button and jack) | Starts or stops recording. Each trigger toggles it. |
| **mix** (knob and jack) | Balance between the sample at 0 and the input at 1. Default 0.5. 5 V at the jack adds a full turn of the knob. |
| **sos** | Sound on sound: a recording includes the current sample. On by default. |
| **line** | Passes the input to the output while **sos** is on. On by default. |

### PLAY HEAD

| Control | Function |
|---|---|
| **start** (button and jack) | Plays from the start of the selection, or from its end if the speed is negative. |
| **varispeed** | Playback speed, −2 to 2. Default 1. Negative values play backward. |
| **pause** (button and jack) | Stops, then continues from the same place on the next trigger. |
| **gate** (button and jack) | Gate mode: the sample plays only while start is high, and restarts with every gate. Each trigger at the jack toggles the mode. |
| **cv** (knob and jack) | Linear speed CV. With the knob fully up, 5 V adds 1 to the speed. The knob starts at 0. |
| **oct** (knob and jack) | The knob transposes by −6 to 6 octaves. The jack is 1 V/octave, and 0 V leaves the speed unchanged. |
| **loop** (button and jack) | Loops. On by default. Each trigger at the jack toggles it. |

### OUTPUT

| Control | Function |
|---|---|
| **ramp** | The playback position as 0 to 10 V, across the selection or the whole sample, depending on the menu. |
| **peak** (blue jack) | An envelope follower for the sample. |
| **peak** (red jack) | A trigger at each detected peak. |
| **eoc** | A trigger at the end of the sample or loop. |
| **L out**, **R out** | Audio outputs. A full-scale file plays at ±5 V. |
| **click** | Smooths the jump when the sample starts or loops. It glides from the last voltage to the new one over 0 to 33 ms. |
| **yummer** (button, number, and knob) | Adds 1 to 20 short echoes of the output. Drag the number to set how many. The knob sets their level. See *Yummer*. |

### Display and GRID

| Control | Function |
|---|---|
| **zoom** | Height of the waveform in the display. |
| **slice**, **total** | The current stored slice and the number of slices. |
| **slice**, **grid** | The current grid part and the number of parts. Drag the second number to set it, from 1 to 999. |
| **on** (button and jack) | Turns the grid on or off. |
| **peak** | Uses detected peaks instead of equal parts. Turn on the grid as well. <!-- bugs: See *Bugs*. --> |
| **rnd** | Picks a random part each time the current one ends. |
| **sel** (knob and jack) | Selects a part. 0 to 10 V covers all of them. The jack replaces the knob. |

### SLICE MAKER and SLICE ASSEMBLER

| Control | Function |
|---|---|
| Start and end (knobs and jacks, at the left and right) | The start and end of the selection. 0 to 10 V covers the whole sample. Each jack replaces its knob. |
| **save** | Stores the selection as a new slice. |
| **rset** | Returns the selection to the current slice as stored. |
| **upd** | Stores the selection in the current slice. |
| ◀, ▶ | The previous or next slice. Both wrap around. |
| **sel** (knob and jack) | Selects a slice. The jack takes one semitone per slice, starting from C3 (−1 V). |
| **rnd** (button and jack) | Picks a random slice, or a random part when the grid is on. |
| Small button above **rnd** | Picks a random slice each time the current one ends. |
| **del** | Deletes the current slice. |

Every button in these two sections has a trigger jack below it.

### ENGINE MOD

| Control | Function |
|---|---|
| **rate** | LFO frequency, 0.001 to 15 Hz. Default 1 Hz. |
| **clock** | Sets the LFO to one cycle per clock pulse. It takes about five pulses to settle. |
| **sync** | Restarts the LFO cycle. |
| **wave** | Sine, triangle, falling saw, square, or sample and hold. |
| **depth** (knob and jack) | How much the LFO changes the speed, up to ±2. 10 V at the jack adds a full turn of the knob. |
| **uni** | Makes the LFO unipolar. |
| **inv** | Inverts the LFO. |
| **mod** (knob and jack) | Linear FM. With the knob fully up, 5 V adds 1 to the speed. The knob is an attenuverter. |

The LFO keeps the clock's rate after the clock stops, until you move **rate**.

## Speed

The sum of varispeed, its CV, and the LFO is multiplied by the octave knob and the 1 V/octave CV. FM is added last, so it has the same absolute depth at every pitch.

Playback interpolates between samples. A 1 kHz sine at other speeds has false tones about 60 dB below it. Higher pitches are less clean: at 5 kHz, they're only 30 to 40 dB down.

## Slices, grid, and peaks

**Stored slices.** Set the start and end, press **save**, and repeat. Selecting a slice moves the playhead there at once, but doesn't start a stopped sample.

**Grid.** The grid divides the whole sample into equal parts, whatever the current selection is. ◀ and ▶ don't work while it's on. Moving start or end overrides the current part until you select another. When you turn the grid off, the selection stays where it was.

**Peaks.** With **on** and **peak** both lit, the parts run from one detected peak to the next. The peak settings are in the display's menu:

| Setting | Default |
|---|---|
| Detection level | 5 |
| Minimum distance between peaks | 200 ms |
| Multiplier for the envelope output | 10 |
| Smoothing for the envelope output | 1 |

Lower the level to catch quieter hits. The envelope output reaches about 5 V for a loud hit at the default multiplier.

## Recording

| **sos** | What is recorded |
|---|---|
| Off | The input alone |
| On, input patched | The input and the sample, balanced by **mix** |
| Either, nothing patched | Simpliciter's own output |

The old sample keeps playing until you stop recording. The new one then starts at once, with the whole recording selected. Levels above 5 V are recorded without clipping. For a correct overdub, turn **line** off. <!-- bugs: See *Bugs*. -->

**A recording exists only in memory.** It isn't saved with the patch. When you reopen the patch, the module is empty, and the file you had loaded before is also forgotten. Choose **Save WAV File...** to keep a recording. That links it to the patch, so it loads the next time. The suggested file name includes the date and time, and nothing on disk is overwritten unless you choose an existing file. Simpliciter saves 32-bit float stereo WAV files. The start of each slice is stored as a cue point. When a WAV file with cue points is loaded, each slice runs from one cue to the next.

**Pre-record mode** makes every recording the same length. Press **rec** to begin and press it again when something good has happened: you keep only the last few seconds, as set by the slider. If you stop sooner than that, the recording begins with silence. Nothing from before the first press is kept.

## Yummer

The echoes are extremely close together. The first follows after 0.5 ms, and with 8 echoes the last arrives after 6 ms. With 20, they spread over about 375 ms, for a rough reverb. Lower counts color the sound like a comb filter. The total level can reach two to three times the original, so turn the knob down if it's too loud.

## Menu

| Item | Function |
|---|---|
| **DRAG & DROP files are appended** | Joins a dropped file to the end of the sample instead of replacing it. On by default. |
| **Open WAV or AIFF File...**, **APPEND WAV or AIFF File...** | Loads a file, or joins it to the end of the sample. |
| **Save WAV File...** | Saves the sample. See *Recording*. |
| **Gate REC mode** | Records only while the **rec** button or jack is held high. |
| **Long press/gate REC delete** | Deletes the sample when **rec** is held for 3 seconds. It has no effect in gate REC mode. |
| **USE OLD STYLE CV SELECT (all range)** | Makes the slice **sel** jack cover all the slices with 0 to 10 V. |
| **START and LENGTH mode** | The end knob and jack set the length of the selection instead of its end. |
| **RAMP OUT MODE** | Makes the ramp cover the selection (default) or the whole sample. |
| **Output 0V when stopped** | Fades to 0 V when the sample stops, and fades in when it starts. On by default. See *Gotchas*. |
| **PRE-RECORD MODE** and its time slider | See *Recording*. |
| **TIME DISPLAY MODE** | Shows the length of the sample or selection, or the playback time. |
| **REC to PLAY crossfade time** | Fades from the old sound to a finished recording, over 0 to 2 seconds. Default 0. |

While recording, the menu also has commands to abort, to stop and save, and to stop and add the recording to the end of the sample.

Right-click the display for more:

| Item | Function |
|---|---|
| **PING PONG** | Plays forward and backward in turn. |
| **BUSY** | Ignores **start** while the sample is playing. |
| **Autoplay on LOAD** | Starts playing when a file or patch loads. On by default. |
| **Declick on start** | A short fade at each start, 5 to 1,000 samples. Default 10. It applies when **click** is at 0. |
| **RESET To MAX**, **TRIM**, **UN-TRIM** | Selects the whole sample, or makes the start and end controls cover only the current selection. |
| **RENDER Selection to Sample** | Discards everything outside the selection. |
| Edit commands | Cut, copy, paste, delete, silence, invert, normalize, amplify, fade, and random chopping, with undo. |
| **GENERATE n EQUAL SLICES** | Fills the slice list with equal slices. |
| **DELETE ALL Slices** | Works only while you hold Option. |

Edits change the sample in memory and not the file. Save it to keep them.

<!-- bugs
## Bugs

- **The peak button without the grid can crash Rack.** If **peak** is lit and **on** isn't, moving the grid's **sel** knob or CV selects a region past the end of the sample. Turn the grid on first.
- **The LFO waveform isn't restored.** It returns to sine when you reopen a patch. Press **wave** again.
- **Overdubs with line on come out too quiet.** The old sample goes through **mix** twice: at the default setting it's recorded at a quarter of its level instead of half. Turn **line** off while you overdub.
- **Appended files with a different sample rate play at the wrong pitch.** A 44.1 kHz file added to a 48 kHz sample plays about 9% fast. Convert the files first.
- **An appended file isn't saved with the patch.** Only the first file loads again. Use **Save WAV File...** and open the saved file.
- **clock runs about 1% slow** at some tempos, so the LFO drifts against it. Send the clock to **sync** as well.
-->

## Gotchas

- **Every start fades in over 21 ms.** This is part of **Output 0V when stopped** and softens drums and other sharp attacks. Turn it off in the menu for percussion. A stopped sample then holds its last voltage, so follow the module with a VCA or a DC blocker.
- **Turning loop off doesn't stop a sample from playing when it loads.** It plays once. Turn off **Autoplay on LOAD** to prevent that.
- **Unplugging the start or end CV leaves the selection where it was.** Move the knob to take over.
- **The start can't pass the end.** The selection becomes empty and silent. If you want to move both, move the end first.
- **start and pause re-arm only at 0 V.** A clock or LFO with an offset triggers them only once.

[Simpliciter in the VCV Library](https://library.vcvrack.com/NYSTHI/Simpliciter)
