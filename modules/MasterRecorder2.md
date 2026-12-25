# Stereo Recorder vers 2

**Tags:** [Compressor](../TAGS.md#compressor), [Recording](../TAGS.md#recording)

Stereo Recorder vers 2 records a stereo signal to a WAV, MP3, or raw file. The signal passes through a small mastering chain on its way to disk, with level sliders, phase inversion, a mid/side width control called **stereo massaging**, and a stereo compressor. The monitor outputs carry the processed signal at all times, so the module also works as a stereo processor without recording anything.

![Stereo Recorder vers 2 panel](images/MasterRecorder2.png)

*Not recording. The left level slider is below unity, the compressor is on, STEREO MASSAGING is slightly to the left, and the right channel is inverted.*

## Basic use

1. Patch the mix to **in L** and **in R**. Listen through the monitor outputs if you want to hear the processing.
2. Choose **CHOOSE destination file...** from the menu and pick a folder and name. If you skip this, the first START opens the same dialog.
3. Press **START** to record and **STOP** to finish. The file is converted to its final format after you stop.

## Controls

| Control | Function |
|---|---|
| **START** | Starts recording. Pressing it again stops. |
| **STOP** | Stops recording. |
| Sliders at the edges | Left and right level, from silence to twice the input level (+6 dB). The default is unity. |
| **L R LEVEL LOCK** | The right slider sets both levels. |
| **phase invert** | Inverts the left or right channel. |
| **STEREO MASSAGING** | Stereo width. See below. |
| Small knob beside it | Depth of the CV input to its left. |
| **COMPRESSOR** | Turns the compressor on. |
| **At** | Attack, 1–20 ms. |
| **Re** | Release, 1–100 ms. |
| **Ra** | Ratio, 0.5–10. Settings below 1 expand the signal instead of compressing it. |
| **Th** | Threshold, 0.05–5 V. The default is 2.5 V. |

| Jack | Function |
|---|---|
| **in L**, **in R** | Audio inputs. An unpatched side records silence, and only the first channel of a polyphonic cable is used. |
| **L monitor R** | The processed signal, whether or not you're recording. |
| **START TRIG** in | Same as the START button. |
| **STOP TRIG** in | Same as the STOP button. |
| **START TRIG** out | Not active in this version. <!-- bugs: Doesn't work. --> <!-- bugs: See *Bugs*. --> |
| **STOP TRIG** out | Sends a trigger when recording stops. |
| Blue jack | CV for STEREO MASSAGING. |

## Files

Recordings go only to the folder and name you choose. The suggested name is the patch name followed by the date and time.

| Option | Files |
|---|---|
| **AUTO ENUMERATE SAVES** on (default) | `take.000.wav`, `take.001.wav`, and so on |
| **AUTO ENUMERATE SAVES** off | `take.wav`. The name is forgotten after each take, so every START asks for a new one. |

While recording, the audio goes to a temporary `.pcm` file with the same name in the same folder. After you stop, it's converted to the final file and deleted.

**An existing file with the same name is overwritten without warning.** Numbering starts from 000 again each time you choose a file, and the file name isn't saved in the patch. If you choose `take` again in a new session, the first recording replaces the old `take.000.wav`. The save dialog doesn't warn you, because it checks for `take.wav` and not for the numbered files. Use a new name for each session.

| Format | Contents |
|---|---|
| WAV | Stereo, 16-bit (default), 24-bit, or 32-bit float |
| Raw PCM | `.pcm` file with no header: 32-bit float, stereo interleaved |
| MP3 | Stereo, 128–320 kbps. <!-- bugs: See *Bugs*. --> |

WAV and raw files use Rack's sample rate. 5 V is full scale. Louder signals clip in 16-bit and 24-bit files but not in 32-bit float or raw files.

If you delete the module while it's recording, the file is finished normally.

## Processing

The signal passes through the level sliders, the input attenuation set in the menu, phase inversion, stereo massaging, and the compressor, in that order. The monitor outputs don't clip.

**Stereo massaging** subtracts some of each channel from the other, and needs both inputs patched.

| Knob | Result |
|---|---|
| Fully left | Both channels are L + R: mono, and up to twice as loud. |
| Center | No change. |
| Fully right | L − R on the left and R − L on the right. Anything in the center of the mix cancels. |

With the small knob fully up, 5 V at the CV input moves the setting from center to fully right. The CV can push it past the end of the knob.

**The compressor** uses the louder channel to set the gain of both. There's no makeup gain: at the default settings, 5 V comes out at 3.75 V and 10 V at 6.25 V.

## Menu

| Item | Function |
|---|---|
| **CHOOSE destination file...** | Sets the folder and name. |
| **AUTO ENUMERATE SAVES** | Numbers the files. |
| **SAVE FORMAT** | WAV, raw PCM, or MP3. |
| **ENCODING wav** | Bit depth. |
| MP3 bitrate | 128–320 kbps. The default is 192. |
| **INPUT ATTENUATION** | 0, −6, −12, or −24 dB. The last setting is actually −18 dB. |
| **VU Meters disabled** | Turns off the meters beside the sliders. |
| **RMS timing**, **PEAK HOLD timing** | Response of the meters. |

<!-- bugs
## Bugs

- **MP3 bitrates above 128 kbps, including the default of 192, produce a low-quality variable-bitrate file of about 50 kbps or less.** Choose 128 kbps, or record a WAV and convert it.
- **The START TRIG output never sends a trigger.** To start something along with the recording, send the same trigger to START TRIG and to the other module.
- **With only one input patched, the compressor applies the wrong gain, and signals just above the threshold can get louder.** Patch a mono signal to both inputs.
- **Choosing Initialize while recording turns off the recording light, but the `.pcm` file keeps growing and is never converted.** Press STOP before initializing.
- **The -24 dB INPUT ATTENUATION setting is really −18 dB.**
-->

[Stereo Recorder vers 2 in the VCV Library](https://library.vcvrack.com/NYSTHI/MasterRecorder2)
