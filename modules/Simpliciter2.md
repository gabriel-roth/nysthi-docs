# Simpliciter Multi

**Tags:** [Polyphonic](../TAGS.md#polyphonic), [Recording](../TAGS.md#recording), [Sampler](../TAGS.md#sampler)

Simpliciter Multi is [Simpliciter](Simpliciter.md) with a single polyphonic input and output instead of a stereo pair. It plays and records up to 16 channels at once and can also record CV. Everything not mentioned here works as it does in Simpliciter.

![Simpliciter Multi panel](images/Simpliciter2.png)

*A four-channel sample is loaded and divided into four grid parts. The last part is playing.*

## Differences from Simpliciter

- **in** and **out** are polyphonic. The cable patched when you start recording sets the number of channels, and a loaded file plays one channel of **out** per channel of the file. The speed, pitch, and other CV inputs still use only the first channel, so all the channels play in step.
- It has a CV recorder and a button to turn off interpolation.
- With **click** at 0, loops and retriggers have no fade at all.
- With peak detection on, the first part runs from the start of the sample to the first peak. In Simpliciter, the parts begin at the first peak.
- Its yummer is a different effect, and it's much louder. <!-- bugs: See *Bugs*. -->

## Controls

| Section | Controls |
|---|---|
| INPUT | **in**, **rec**, **mix**, **sos**, and **line** work as in Simpliciter. **cv** turns on the CV recorder. |
| PLAY HEAD | **start**, **varispeed**, **pause**, **gate**, **cv**, **oct**, and **loop** work as in Simpliciter. |
| OUTPUT | **ramp**, **peak**, **eoc**, and **click** work as in Simpliciter. The button under **ramp** turns interpolation on or off. **out** is the polyphonic output. **yummer** adds a chain of 1 to 20 echoes, 2 ms apart. |
| GRID | **on**, **peak**, **rnd**, and **sel** work as in Simpliciter. |
| SLICE MAKER | Start, **save**, **rset**, **upd**, and end work as in Simpliciter. |
| SLICE ASSEMBLER | ◀, ▶, **sel**, **rnd**, and **del** work as in Simpliciter. |
| ENGINE MOD | **rate**, **clock**, **sync**, **wave**, **depth**, **uni**, **inv**, and **mod** work as in Simpliciter. |

## Recording CV

Turn on **cv** in the INPUT section before you record. The recorder then stores 100 values per second, which suits knob movements, envelopes, and slow gates. Voltages play back unchanged if you record with **sos** off, or with **mix** at 1.

Interpolation, on by default, smooths the steps between values. It also rounds the edges of gates, so turn it off for gates and stepped sequences. Leave it on for audio, where turning it off adds audible aliasing at any speed other than 1.

A saved CV recording is a WAV file with a sample rate of 100 Hz.

## Recording audio

With nothing patched to **in**, Simpliciter Multi records silence rather than its own output.

While it records, it also writes to a temporary file in the `cache` folder inside the NYSTHI plugin folder, and deletes that file when you stop. No other files are touched. As in Simpliciter, the finished recording exists only in memory and is lost with the patch unless you choose **Save WAV File...**. The saved file has one channel per recorded channel, in 32-bit float format.

## Menu

The menus are Simpliciter's, without **Declick on start** and the choice of channels to display. The display's menu adds **Use AC wave draw style**, which changes how the waveform is drawn.

<!-- bugs
## Bugs

- **REC to PLAY crossfade time crashes Rack.** With any setting above 0, Rack crashes when you stop a recording. Leave it at 0, the default.
- **The peak button without the grid can crash Rack.** If **peak** is lit and **on** isn't, moving the grid's **sel** knob or CV selects a region past the end of the sample, which usually plays silence. Turn the grid on first.
- **yummer gets dangerously loud.** The level grows with every echo. With 5 echoes and the knob at maximum, where it starts, peaks reach about 45 V, and with 20 they pass 400 V. Turn the knob down to about 0.1 before you switch it on.
- **An appended file with a different sample rate changes the pitch of the sample already loaded.** Convert the files first.
- The bugs in Simpliciter's LFO waveform, clock, overdubs, and saving of appended files are also here. See [Simpliciter](Simpliciter.md#bugs).
-->

[Simpliciter Multi in the VCV Library](https://library.vcvrack.com/NYSTHI/Simpliciter2)
