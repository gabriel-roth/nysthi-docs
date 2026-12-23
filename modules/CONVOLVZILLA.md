# CONVOLVZILLA reverb

**Tags:** [Effect](../TAGS.md#effect), [Reverb](../TAGS.md#reverb)

CONVOLVZILLA is a stereo convolution reverb with early reflections and a predelay. It loads WAV and AIFF impulse responses from a shared folder and can use files at least 11 seconds long. It comes with no impulses, so you have to supply your own.

![CONVOLVZILLA reverb panel](images/CONVOLVZILLA.png)

*The default settings, with no impulse loaded.*

## Basic use

1. Drop an impulse file on the large display, or right-click the display and choose **ADD/OPEN an IMPULSE file**.
2. Click **−24dB**, because reverb impulses can be very loud: see *Level*.
3. Patch your sound to **in L** and **in R**. To use a mono sound with a stereo impulse, patch it to both.
4. Drag the **DRY-WET** slider to set the balance.
5. Adjust the level of the reverb with the **OUT** fader.

## Impulse files

A file you add is copied to a folder named `RTimpulse` in Rack's user folder. Everything in that folder is listed when you right-click the display, and subfolders one level deep are listed under **SUB DIRECTORIES**. The patch stores only the file name, so to share a patch you must also share the file.

Files are converted to Rack's sample rate.

**Stereo impulses need both inputs patched.** The left input uses the left channel of the file, and the right input uses the right channel. If only one input is patched, both outputs play that side's reverb, in mono.

## Level

Impulses are normalized to their loudest peak, so the longer and denser the impulse, the louder the reverb. There's no limiter. With a dense 2-second impulse and DRY-WET at the middle, a 5 V sawtooth peaks at these levels:

| LEVEL button | Peak |
|---|---|
| **0dB** | about 150 V |
| **−6dB** (default) | about 75 V |
| **−24dB** | about 20 V |

Start with −24dB and lower **OUT** until the level is right.

## Controls

| Control | Function |
|---|---|
| **ACTIVE** | Turns processing on or off. On by default. When it's off, both outputs are silent, even with BYPASS on. |
| **RESET** | Restarts the convolution. |
| **Impulse display** | Shows the impulse. Drop a file on it to load it, or right-click for the menu. |
| **BYPASS** button and trigger input | Switch bypass on and off. The light is on when the effect is bypassed. |
| **EARLY REFL** mix | Fades the reverb's input from the plain sound to a cluster of short echoes spread over about 60 ms. Default 0.5. |
| **PREDELAY** msecs | Gap before the reverb, 1 to 400 ms. Default 100 ms. |
| **PREDELAY** mix | Fades the reverb's input from undelayed to delayed. At the default of 0.5, the reverb starts twice, once directly and once after the predelay. Set it to 1 for an ordinary predelay, or 0 for none. |
| **IN** fader | Input level, from silent to double. It affects the dry sound too. Drag to set it, or right-click to reset it. |
| **OUT** fader | Level of the reverb, from silent to double. Drag to set it, or right-click to reset it. |
| **DRY-WET** slider | Crossfades from dry to reverb. Drag to set it, or right-click to return it to the middle. |
| **D-W CV** | Sets DRY-WET, from 0 V (dry) to 10 V (wet). It **replaces** the slider's setting, and when you unplug the cable, the slider stays where the CV left it. |
| **LEVEL** buttons | Level of the reverb: **0dB**, **−6dB**, or **−24dB**. The last setting is actually −18 dB. |
| **in L**, **in R** | Audio inputs. The channels of a polyphonic cable are added together. |
| **out L**, **out R** | Outputs. |

## Menu

Right-click the impulse display, not the panel, to open this menu.

| Item | Function |
|---|---|
| **ADD/OPEN an IMPULSE file** | Loads a WAV or AIFF file. |
| **Processing BLOCK SIZE** | 256 to 4096 samples. Sets the latency. Default 1024. |
| **Tight Loop** | Timing option for the processing thread. It doesn't change the sound. |
| **Impulse Normalized** | Normalizes the impulse when it loads. On by default. |
| **Remove Zero Tails From Impulse** | Trims silence from the impulse. On by default. |
| **Remove Direct Current (DC block)** | Removes DC offset from the reverb. On by default. |
| **AVAILABLE Impulses** | Lists the files in the `RTimpulse` folder. |

## Latency

The dry sound and the reverb are both late by an amount set by the block size. At 48 kHz:

| Block size | 256 | 512 | 1024 (default) | 2048 | 4096 |
|---|---|---|---|---|---|
| Latency | 11 ms | 21 ms | 43 ms | 85 ms | 171 ms |

Bypassed sound isn't late.

<!-- bugs
## Bugs

- **The −24dB button lowers the level by 18 dB, not 24 dB.** Lower the OUT fader to make up the difference.
- **Bypass changes the level.** The bypassed sound still goes through IN, OUT, and the LEVEL buttons, so it's 6 dB quieter than the input at the default settings. For a bypass at the original level, use a switch outside the module, or turn DRY-WET to dry.
-->

## Gotchas

- **The BYPASS trigger input must fall to 0 V before it works again.** A gate or LFO that rests above 0 V switches bypass only once.

[CONVOLVZILLA reverb in the VCV Library](https://library.vcvrack.com/NYSTHI/CONVOLVZILLA)
