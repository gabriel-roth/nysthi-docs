# PolyRecorder64 64 tracks

**Tags:** [Polyphonic](../TAGS.md#polyphonic), [Recording](../TAGS.md#recording)

PolyRecorder64 is [Polyphonic Recorder](PolyRecorder.md) with four polyphonic inputs, for recordings of up to 64 channels. The file names, formats, overwriting behavior, and menu are the same.

![PolyRecorder64 64 tracks panel](images/PolyRecorder64.png)

*Stopped, with no recording made yet.*

## Controls

| Control | Function |
|---|---|
| **POLY IN 16** | Channels 1–16. |
| **POLY IN 32** | Channels 17–32. |
| **POLY IN 48** | Channels 33–48. |
| **POLY IN 64** | Channels 49–64. |
| **RECORDING** | Lit while recording. |
| **PROCESSING** | Lit while any NYSTHI recorder in the patch is converting its files. |
| Display | Recording time. |
| **START(STOP)** | Starts recording. Pressing it again stops, unless you turn that off in the menu. The jack does the same with a trigger. |
| **STOP** | Stops recording. The jack does the same with a trigger. |

## Channels

The file runs from channel 1 to the last channel of the last patched jack, and unused channels in between are silent. For example, two channels at the first jack and three at the third make a 35-channel file. **Consolidate Tracks after Recording** removes the silent ones.

A mono cable fills all 16 channels of its jack, except at the last patched jack, where it records as one channel. Four mono cables therefore make a 49-channel file, and Consolidate doesn't remove the copies. To record mono signals efficiently, merge them into polyphonic cables first.

A 64-channel recording at 16 bits and 48 kHz takes about 6 MB per second. During the recording, the temporary file takes twice that.

<!-- bugs
## Bugs

- **Choosing Initialize while recording turns off the recording light, but the `.pcm` file keeps growing and is never converted.** Press STOP before initializing.
-->

## Gotchas

- **The AUTO ENUMERATE SAVES setting isn't saved with the patch.** It's on again when you reopen it, so turn it off again if you don't want numbered files.
- **If every channel was silent, Consolidate leaves a WAV file with no audio in it.**

[PolyRecorder64 64 tracks in the VCV Library](https://library.vcvrack.com/NYSTHI/PolyRecorder64)
