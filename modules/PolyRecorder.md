# Polyphonic Recorder

**Tags:** [Polyphonic](../TAGS.md#polyphonic), [Recording](../TAGS.md#recording)

Polyphonic Recorder records a polyphonic cable of up to 16 channels. It writes one multichannel file, or a separate mono or stereo file for each track. [PolyRecorder64](PolyRecorder64.md) does the same for up to 64 channels, and [Stereo Recorder vers 2](MasterRecorder2.md) is a stereo recorder with processing and MP3 output.

![Polyphonic Recorder panel](images/PolyRecorder.png)

*Stopped, with no recording made yet.*

## Basic use

1. Patch a polyphonic cable to **POLY IN**.
2. Choose **CHOOSE destination file...** from the menu and pick a folder and name. If you skip this, the first START opens the same dialog.
3. Press **START** to record and **STOP** to finish. The **PROCESSING** light stays on while the files are being converted.

## Controls

| Control | Function |
|---|---|
| **POLY IN** | The signal to record. |
| **RECORDING** | Lit while recording. |
| **PROCESSING** | Lit while any NYSTHI recorder in the patch is converting its files. |
| Display | Recording time. |
| **START(STOP)** | Starts recording. Pressing it again stops, unless you turn that off in the menu. The jack does the same with a trigger. |
| **STOP** | Stops recording. The jack does the same with a trigger. |

## Channels

The number of channels is set when recording starts. Channels added to the cable later aren't recorded, and channels that disappear are recorded as silence. If the cable becomes mono during a recording, its signal goes to every track. With nothing patched, the file has one silent channel.

## Files

Recordings go only to the folder and name you choose. The number of channels is added to the name. For the name `take` and a five-channel cable, the menu options produce these files:

| Options | Files |
|---|---|
| Default | `take.5chan.000.wav`, with five channels |
| **Save Tracks in Separated WAV Files** | `take.5chan.000.01.wav` to `take.5chan.000.05.wav` |
| Separated + **Save In Stereo Files** | One file for each pair of neighboring channels. If the count is odd, the last file has a silent right channel. |
| Separated + **Group Separated WAV Files in Directory** | The same files in a folder called `take.5chan.000` |

The stereo and folder options have no effect unless separated files are on.

**Consolidate Tracks after Recording** drops channels that were silent for the whole recording. It works with single and separated files. With stereo files, the remaining channels are paired up again in order, so a dropped channel changes which tracks share a file.

With **AUTO ENUMERATE SAVES** on (the default), the number goes up with each take. With it off, the number is left out, and every START asks for a new name.

**Existing files with the same name are overwritten without warning.** Numbering starts from 000 again each time you choose a file, and the file name isn't saved in the patch. If you choose `take` again in a new session, the first recording replaces an earlier `take.5chan.000.wav`. The save dialog doesn't warn you, because it doesn't check for the numbered files. Use a new name for each session.

While recording, the audio goes to a temporary `.pcm` file in the same folder. It's deleted after conversion. If you delete the module while it's recording, the file is finished normally.

| Format | Contents |
|---|---|
| WAV | 16-bit (default), 24-bit, or 32-bit float |
| Raw PCM | One `.pcm` file with no header: 32-bit float, all channels interleaved. The separated-file options don't apply. |

5 V is full scale. Louder signals clip in 16-bit and 24-bit files but not in 32-bit float or raw files.

## Menu

| Item | Function |
|---|---|
| **Use START button as TOGGLE (Start-Stop)** | On by default. When off, START is ignored during a recording. |
| **CHOOSE destination file...** | Sets the folder and name. |
| **AUTO ENUMERATE SAVES** | Numbers the files. |
| **Consolidate Tracks after Recording**, **Save Tracks in Separated WAV Files**, **Save In Stereo Files**, **Group Separated WAV Files in Directory** | See *Files*. |
| **SAVE FORMAT** | WAV or raw PCM. |
| **ENCODING wav** | Bit depth. |
| **INPUT ATTENUATION** | 0, −6, −12, or −24 dB. The last setting is actually −18 dB. |

<!-- bugs
## Bugs

- **Choosing Initialize while recording turns off the recording light, but the `.pcm` file keeps growing and is never converted.** Press STOP before initializing.
- **The -24 dB INPUT ATTENUATION setting is really −18 dB.**
-->

## Gotchas

- **If every channel was silent, Consolidate leaves a WAV file with no audio in it.**

[Polyphonic Recorder in the VCV Library](https://library.vcvrack.com/NYSTHI/PolyRecorder)
