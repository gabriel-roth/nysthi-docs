# confusingSimpler

**Tags:** [Recording](../TAGS.md#recording), [Sampler](../TAGS.md#sampler)

confusingSimpler is a stereo sampler and looper with overdubbing, stored slices, and an LFO for the playback speed. It has the engine of [Simpliciter](Simpliciter.md) in a much narrower panel, without peak detection, the ramp output, ping-pong, undo, or pre-recording.

[SimplerTapeControl](SimplerTapeControl.md) connects when you place it directly to the right.

![confusingSimpler panel](images/confusingSimpler.png)

*The loop is divided into eight parts, and 5 V at the GRID CV jack selects the fourth. The LFO varies the speed slightly.*

## Basic use

1. Choose **Open WAV or AIFF File...** from the menu, or drop a file on the module. It starts looping.
2. Patch **out L** and **out R**. A mono file plays on both.
3. For one-shots, turn **CYCLE** off and patch a trigger to **START**.

To record, patch a signal to **in L** and **in R**, turn SOS **ON** off, press **REC**, and press it again to stop. The recording replaces the sample and starts playing.

## Controls

| Control | Function |
|---|---|
| **in L**, **in R** | Audio inputs. L isn't copied to R. Only the first channel of a polyphonic cable is used. |
| **REC** (button and jack) | Starts or stops recording. Each trigger toggles it. |
| SOS **ON** | Sound on sound: a recording includes the current sample. On by default. |
| SOS **PRE-ON** | Passes the input to the output while SOS is on. On by default. |
| **CV-MIX** (jack and knob) | Balance between the sample at 0 and the input at 1. Default 0.5. 5 V at the jack adds a full turn of the knob. |
| **SPEED** | Playback speed, −2 to 2. Default 1. Negative values play backward. |
| Small knob and jack next to SPEED | Linear speed CV. With the knob fully up, 5 V adds 1 to the speed. The knob starts at 0. |
| **OCTAVE** | Transposes by −2 to 2 octaves. |
| **CV** (next to OCTAVE) | 1 V/octave pitch. 0 V leaves the speed unchanged. |
| **YUMMER** (button and number) | Adds 1 to 20 short echoes. See [Simpliciter](Simpliciter.md#yummer). |
| **LVL** | Level of the echoes. |
| **FM IN** (knob and jack) | Linear FM. With the knob fully up, 5 V adds 1 to the speed. The knob is an attenuverter. |
| **INVERT**, **UNI** | Invert the LFO, or make it unipolar. |
| **TIME** | Clock input for the LFO, one cycle per pulse. It takes about five pulses to settle. |
| **SYNC** | Meant to restart the LFO. <!-- bugs: See *Bugs*. --> |
| **LFO WAVEFORMS** | Click a shape: sine, triangle, falling saw, square, or sample and hold. |
| **FREQ** | LFO frequency, 0.001 to 15 Hz. Default 1 Hz. |
| **DEPTH** and **CV** | How much the LFO changes the speed, up to ±2. 10 V at the jack adds a full turn of the knob. |
| **GATED** | Plays only while START is high, and restarts with every gate. |
| **CYCLE** | Loops. On by default. |
| **START** (button and jack) | Plays from the start of the selection, or from its end if the speed is negative. |
| **STOP-CONT** (button and jack) | Stops, then continues from the same place on the next trigger. |
| **EOC** | A trigger at the end of the sample or loop. |
| **START**, **END** (jacks and knobs) | The start and end of the selection. 0 to 10 V covers the whole sample. Each jack replaces its knob. |
| **ZOOM** | Height of the waveform in the display. |
| **ANTI-CLICK** | Smooths the jump when the sample starts or loops, over 0 to 33 ms. |
| **out L**, **out R** | Audio outputs. A full-scale file plays at ±5 V. |

### GRID

The grid divides the whole sample into equal parts, whatever the current selection is.

| Control | Function |
|---|---|
| **GRID** (button and jack) | Turns the grid on or off. |
| **SLICES** | The number of parts, 1 to 999. Drag it to change it. |
| **CURR** | The current part. |
| **CV** | Selects a part. 0 to 10 V covers all of them. |
| **RND** button | Picks a random part each time the current one ends. |
| **RND** jack | Picks a random part at each trigger. |

### SLICES SEQ

Each slice stores a start and an end point.

| Control | Function |
|---|---|
| **SLICES SEQ**, **CURR** (displays) | The number of slices, and the current one. |
| **ADD** | Stores the selection as a new slice. |
| **LOAD** | Returns the selection to the current slice as stored. |
| **UPD** | Stores the selection in the current slice. |
| **DEL** | Deletes the current slice. |
| **PREV**, **NEXT** (buttons and jacks) | The previous or next slice. Both wrap around. |
| **CV** | Selects a slice. 0 to 10 V covers all of them. |
| **RND** button | Picks a random slice each time the current one ends. |
| **RND** jack | Picks a random slice at each trigger. |

Selecting a slice or part moves the playhead there at once, but doesn't start a stopped sample.

The speed controls combine and sound as they do in [Simpliciter](Simpliciter.md#speed).

## Recording

With SOS off, only the input is recorded. With SOS on, the input and the sample are combined, balanced by CV-MIX. With nothing patched, confusingSimpler records its own output. Levels above 5 V are recorded without clipping.

**A recording exists only in memory.** It isn't saved with the patch. When you reopen the patch, the module is empty, and the file you had loaded before is also forgotten. Choose **Save WAV File...** to keep a recording, which also links it to the patch. Nothing on disk is overwritten unless you choose an existing file. The file is a 32-bit float stereo WAV, with the start of each slice as a cue point.

## Menu

| Item | Function |
|---|---|
| **TIME DISPLAY MODE** | Shows the length of the sample or selection, or the playback time. |
| **REC to PLAY crossfade time** | Fades from the old sound to a finished recording, over 0 to 2 seconds. Default 1 second. It's in the time display submenu. |
| **Gate REC mode** | Records only while REC is held high. |
| **Long gate on REC delete** | Deletes the sample when REC is held for 3 seconds. It has no effect in gate REC mode. |
| **Open WAV or AIFF File...**, **APPEND WAV or AIFF File...** | Loads a file, or joins it to the end of the sample. |
| **Save WAV File...** | Saves the sample. |

While recording, the menu also has commands to abort, to stop and save, and to stop and add the recording to the end of the sample.

Right-click the display for BUSY mode, which ignores START while the sample is playing, **Autoplay on LOAD**, **Declick on start**, and the commands for the selection, editing, and slices. They work as they do in [Simpliciter](Simpliciter.md#menu), but there's no undo.

<!-- bugs
## Bugs

- **SYNC stops the LFO.** After one pulse, the LFO has no effect until you move FREQ, even if you unplug the cable. Leave SYNC unpatched.
- **Overdubs with PRE-ON lit come out too quiet.** The old sample goes through CV-MIX twice: at the default setting it's recorded at a quarter of its level instead of half. Turn PRE-ON off while you overdub.
- **Appended files with a different sample rate play at the wrong pitch.** Convert the files first.
- **An appended file isn't saved with the patch.** Only the first file loads again. Use **Save WAV File...** and open the saved file.
- **TIME runs about 1% slow** at some tempos.
-->

## Gotchas

- **A stopped sample holds its last voltage.** This happens after STOP-CONT, when a gate ends, or when a one-shot ends on a nonzero sample. Follow the module with a VCA or a DC blocker.
- **A new recording fades in over the old sound for one second.** Set **REC to PLAY crossfade time** to 0 for tight loops.
- **Unplugging the START or END CV leaves the selection where it was.** Move the knob to take over.
- **START can't pass END.** The selection becomes empty and silent.
- **START, STOP-CONT, and REC re-arm only at 0 V.** A clock or LFO with an offset triggers them only once.
- **The selection isn't restored with the patch.** START and END return to 0 and 1, and the sample plays in full. Store the selection as a slice and trigger LOAD after opening the patch.

[confusingSimpler in the VCV Library](https://library.vcvrack.com/NYSTHI/confusingSimpler)
