# complexSimpler Sampler

**Tags:** [Polyphonic](../TAGS.md#polyphonic), [Recording](../TAGS.md#recording), [Sampler](../TAGS.md#sampler)

complexSimpler is a sampler that plays and records up to 16 channels. It loops or plays one-shots in either direction, with 1 V/octave pitch, linear FM, a built-in LFO, and voltage control of the start point. A loaded file also gives access to every other audio file in the same folder, which [SimplerFileControlExpander](SimplerFileControlExpander.md) can step through by trigger or CV.

[slimSimpler](slimSimpler.md) is a 1 HP player with the same engine. [QuadSimpler](QuadSimpler.md) plays four samples and suits drums better, because complexSimpler fades in every note. See *Fades and sound quality*.

![complexSimpler Sampler panel](images/complexSimpler.png)

*A one-second loop is playing between START at 25% (green line) and END at 75% (red line).*

## Basic use

1. Choose **Open WAV or AIFF File...** from the menu, or drop a file or folder on the module. The file starts looping.
2. Patch **out L** and **out R**. A mono file plays on both.
3. For one-shots, turn CYCLE off and patch a trigger to **TRIG START**.

To record, patch a signal to **L in**, press **REC**, and press it again to stop. The recording replaces the current sample and starts playing. Save it before you close the patch, as described in *Recording*.

## Controls

| Control | Function |
|---|---|
| **REC** (button and jack) | Starts or stops recording. Each trigger toggles it. It does nothing unless an input is patched. |
| **SPEED** | Playback speed, −2 to 2. Default 1. Negative values play backward, and 0 stops the sound. |
| **FINE** | Adds −0.2 to 0.2 to the speed. |
| **SPEED CV-VCA** (jack and knob) | Linear speed CV. At the default of 1, 1 V adds 1 to the speed, so −1 V stops normal playback and −2 V reverses it. The knob is an attenuverter from −5 to 5. The channels of a polyphonic cable are added together. |
| **CV** | 1 V/octave pitch. 0 V leaves the speed unchanged. |
| **OCTAVE** | Transposes by −2 to 2 octaves. |
| **FM IN** (knob and jack) | Linear FM. With the knob fully up, 5 V adds 1 to the speed. The knob is an attenuverter. |
| **LFOWAVE** | LFO shape, morphing from sine through triangle, saw, and square, then back to sine at the maximum. |
| **LFO FREQ** | 0.001 to 15 Hz. Default 1 Hz. |
| **MODINDEX** | How much the LFO changes the speed. See *Speed*. |
| **GATED** | Plays only while TRIG START is high. |
| **CYCLE** | Loops. On by default. When it's off, the sample plays once per trigger. |
| **TRIG START** (jack and button) | Plays from the start, or from the end if the speed is negative. |
| **TRIG STOP-CONT** (button and jack) | Stops, then continues from the same place on the next trigger. |
| **EOC** | Triggers at the end of the sample or loop. |
| **CV-START** | Sets the start point. 0 to 10 V covers the whole sample. It replaces the START knob while patched, and negative voltages act like positive ones. |
| **START**, **END** | Start and end points. |
| **ZOOM** | Height of the waveform in the display. It doesn't zoom in time or change the sound. |
| **ANTI-CLICK** | Has no effect. <!-- bugs: See *Bugs*. --> |

The time display shows the length of the sample, or the elapsed time while recording. In the waveform display, the green line is the start, the red line is the end, and the magenta line is the playback position.

A full-scale file plays at ±5 V. If only out L is patched, it carries all the channels of the file as a polyphonic cable. With out R also patched, out R carries the second channel.

## Speed

SPEED, FINE, SPEED CV, and the LFO are added together. The result is multiplied by the 1 V/octave CV and OCTAVE, and FM IN is added last. FM therefore has the same absolute depth at every pitch.

MODINDEX is steeply curved. Useful vibrato is in the lower part of its range:

<!-- graph: modindex -->
<!-- fold -->
| MODINDEX | Change in speed |
|---|---|
| 0.25 | ±0.1 |
| 0.5 | ±3 |
| 0.75 | ±24 |
| 1 | ±100 |

## Fades and sound quality

Every start fades in over 1,000 samples of the file, or 21 ms for a 48 kHz file at normal speed. The end of a loop crossfades into its start over the same length. Both get longer at lower speeds: at half speed, the fade takes 42 ms. This softens the attack of percussive samples and can't be turned off.

Playback doesn't interpolate between samples, so any speed other than a whole number adds audible aliasing. A 1 kHz sine played at 1.5 times its speed has false tones only about 30 dB below it. The same happens when the file and Rack run at different sample rates, even at normal speed. [QuadSimpler](QuadSimpler.md) interpolates and stays clean.

## Recording

The cables patched when you start recording set the number of channels:

| Patched | Recorded |
|---|---|
| A mono cable in L or R | One channel |
| Mono cables in L and R | Stereo |
| A polyphonic cable of 3 to 16 channels in L | Every channel |
| The same, plus a cable in R | Every channel, with R replacing channel 2 |

The inputs aren't passed to the outputs while recording. The previous sample keeps playing until you stop. Levels above 5 V are recorded without clipping.

A recording exists only in memory: when you reopen the patch, it's gone. To keep it, choose **Save WAV File...**, which writes a 32-bit float WAV, and then open the saved file.

## Menu

| Item | Function |
|---|---|
| **MAX IMPORTABLE FILE SIZE** | Leaves files over the limit, 1 to 50 MB, out of the list. If you open a file over the limit, the first allowed file in the folder loads instead. No limit by default. |
| **Open WAV or AIFF File...** | Loads a file. |
| **Save WAV File...** | Saves the current sample. |
| **CURRENT FILES** | Lists the audio files in the same folder. Choose one to load it. |
| **Can Use Negative FM CV** | Reverses the base speed while the FM IN voltage is negative, even with the FM knob at 0. Off by default. |
| **Speed CV input reducer** | Divides the speed CV by 2, 5, or 10. With 5, a 5 V signal changes the speed by 1. |
| **BUSY mode** | Ignores TRIG START while the sample is playing. |
| **Autoplay on LOAD** | Starts playing when a patch opens or the first file loads, if CYCLE is on. On by default. |
| **Reset Playhead When Changing Sample** | On: a newly chosen file starts from its beginning. Off: it continues from the same position. On by default. In both cases a stopped sampler stays stopped. |

<!-- bugs
## Bugs

- **A 2-channel polyphonic cable in L records silence.** Split it and patch the channels to L and R.
- **ANTI-CLICK does nothing.** The fades have a fixed length.
- **A saved recording isn't linked to the patch.** After **Save WAV File...**, reopening the patch brings back the previously loaded file, or nothing. Open the saved file from the menu before you save the patch.
-->

## Gotchas

- **A stopped sample holds its last voltage.** This happens after TRIG STOP-CONT, when a gate ends, or when a one-shot ends on a nonzero sample, and it can leave a DC offset at the output. Follow the module with a VCA or a DC blocker.
- **An END point before START gives no sound.** The two aren't swapped.
- **TRIG START and TRIG STOP-CONT respond to any voltage above 0 V**, and must return to 0 V before they respond again. An LFO or a clock with a small offset can misfire or trigger only once.

[complexSimpler Sampler in the VCV Library](https://library.vcvrack.com/NYSTHI/complexSimpler)
