# QuadSimpler

**Tags:** [Drum](../TAGS.md#drum), [Mixer](../TAGS.md#mixer), [Panning](../TAGS.md#panning), [Quad](../TAGS.md#quad), [Sampler](../TAGS.md#sampler)

QuadSimpler plays four samples, each with its own trigger, stop, speed, start point, pan, level, and output, plus a stereo mix. A chain input adds the mix of another QuadSimpler. It has no recording.

Unlike [complexSimpler](complexSimpler.md), it interpolates, so it stays clean at any speed, and its fade-in is short enough for drums.

![QuadSimpler panel](images/QuadSimpler.png)

*Slot 1 loops. Slot 2 is in GATE mode, slot 3 is in 1-SHOT mode, and slot 4 is empty.*

## Basic use

1. Load a sample with **Open WAV or AIFF File SLOT 1...** in the menu, or drop a file on the slot. It starts looping.
2. For drums, turn on **1-SHOT** and patch a trigger to **TRIG**.
3. Patch **out L** and **out R** for the mix, or use each slot's **OUT**.

## Controls

The four slots are identical.

| Control | Function |
|---|---|
| **START-CV** | Sets the start point. 0 to 10 V covers the whole sample. It replaces the START knob while patched. |
| **EOC** | Triggers at the end of the sample or loop. |
| **GATE** | Plays only while TRIG is high. |
| **1-SHOT** | Plays once per trigger. When it's off, the sample loops. |
| **TRIG** (button and jack) | Plays from the start. |
| **STOP** | Stops the sample. |
| **START** | Start point. |
| **FM - CV** (knob and jack) | Pitch CV. At the default of 1, it's 1 V/octave for positive voltages. The knob goes from −2 to 2, but the sign has no effect. <!-- bugs: See *Bugs*. --> |
| **SPEED** | Playback speed, −2 to 2. Default 1. Negative values play backward. |
| **PAN** | Position in the mix. A centered sample is 6 dB lower in each channel. |
| **VOL** | Level, 0 to 4. Default 1, which plays a full-scale file at ±5 V. It affects both OUT and the mix. |
| **OUT** | The slot's own output, before PAN. |

At the bottom:

| Control | Function |
|---|---|
| **CHAIN MIXER** (jacks) | Left and right inputs added to the mix. |
| **CHAIN MIXER** (knob) | Level of the chain inputs, 0 to 2. Default 1. <!-- bugs: Default 1, which is four times too loud. See *Bugs*. --> |
| **out L**, **out R** | The mix. |

All inputs and outputs are mono. A stereo file plays only its left channel.

## Menu

| Item | Function |
|---|---|
| **DECLICK ON START** | Length of the fade-in on each trigger, 5 to 1,000 samples or disabled. The default of 10 samples is about 0.2 ms. |
| **Can Use Negative FM CV** | Plays backward while the FM voltage is negative. The speed is the same as for the positive voltage. Off by default. |
| **BUSY mode** | Ignores TRIG while the sample is playing. |
| **Exclude Connected SAMPLES from MIX** | Removes a slot from the mix when its OUT is patched. Off by default. |
| **Autoplay on LOAD** | Starts playing when a sample or patch loads, unless the slot is in GATE mode. On by default. |
| **Open WAV or AIFF File SLOT 1...** to **SLOT 4...** | Loads a file. |

<!-- bugs
## Bugs

- **Negative pitch CV raises the pitch.** −1 V plays an octave up, the same as 1 V. To play below a sample's original pitch, offset the CV so that it stays positive and turn SPEED down to match. For example, add 2 V and set SPEED to 0.25.
- **An inverted FM - CV knob doesn't invert.** −1 gives the same result as 1.
- **The chain inputs are four times too loud.** At the default setting, 1 V in gives 4 V out. Set the CHAIN MIXER knob to 0.25 for unity gain.
-->

## Gotchas

- **A stopped sample holds its last voltage.** This happens after STOP, when a gate ends, or when a one-shot ends on a nonzero sample. The result can be a click or a DC offset in the mix. Use samples that end in silence.
- **With autoplay on, 1-SHOT samples all play once when you open the patch.** Turn off **Autoplay on LOAD** if you don't want that.
- **TRIG and STOP must return to 0 V** before they respond again.

[QuadSimpler in the VCV Library](https://library.vcvrack.com/NYSTHI/QuadSimpler)
