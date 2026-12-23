# slimSimpler Sample Player

**Tags:** [Polyphonic](../TAGS.md#polyphonic), [Sampler](../TAGS.md#sampler), [Voltage-controlled amplifier](../TAGS.md#voltage-controlled-amplifier)

slimSimpler is a 1 HP sample player with the engine of [complexSimpler](complexSimpler.md). It adds an output VCA, and one bipolar control sets either the start or the end point. It can't record, and it has no LFO, FINE, OCTAVE, or 1 V/octave input.

Loading, fades, aliasing, polyphonic output, and file browsing with [SimplerFileControlExpander](SimplerFileControlExpander.md) work as they do in complexSimpler.

![slimSimpler Sample Player panel](images/slimSimpler.png)

*A one-second loop is playing with START-SA at 0.25, which skips the first quarter.*

## Controls

From top to bottom:

| Control | Function |
|---|---|
| **FM-CV** (knob and jack) | Linear speed CV. With the knob fully up, 5 V adds 1 to the speed. The knob is an attenuverter. |
| **SPEED** | Playback speed, −2 to 2. Default 1. Negative values play backward. |
| **CYCLE** | Loops. On by default. |
| **GATED** | Plays only while TRIG-IN is high. |
| **TRIG-IN** (button and jack) | Plays from the start. |
| **TRIG-OUT** (button and jack) | An *input* that stops the sample. The next trigger continues from the same place. |
| **START-SA** (knob and jack) | Positive values move the start point forward, and negative values move the end point back. At −0.25, the last quarter is cut off. 10 V at the jack covers the whole sample, and the jack replaces the knob while patched. |
| **VCA** (knob and jack) | Output level, 0 to 5. Default 1, which plays a full-scale file at ±5 V. The jack adds 0.1 per volt, so for full voltage control, set the knob to 0 and use 0 to 10 V. A negative total inverts the signal. |
| **EOC** | Triggers at the end of the sample or loop. |
| **OUT-L+R** | Left output, with the right output below it. If only the left is patched, it carries all the channels of the file. |

## Menu

The menu is the same as [complexSimpler's](complexSimpler.md#menu), without the speed CV reducer.

<!-- bugs
## Bugs

- **START-SA doesn't restore the point it isn't controlling.** If it jumps from −0.5 to 0, the end point stays at the middle of the sample. This happens when you double-click the knob to reset it, when bipolar CV jumps between positive and negative, and when you unplug the jack. Turn the knob slowly through 0 from the negative side to restore the end point, and from the positive side to restore the start.
-->

## Gotchas

- **It doesn't track 1 V/octave.** Use complexSimpler or [QuadSimpler](QuadSimpler.md) to play a sample from a keyboard or a sequencer.
- **A high VCA setting is loud.** At 5, a full-scale file plays at ±25 V.
- **A stopped sample holds its last voltage**, which can leave a DC offset at the output. Set VCA to 0 and patch an envelope to its jack to avoid it.
- **TRIG-IN and TRIG-OUT respond to any voltage above 0 V**, and must return to 0 V before they respond again.

[slimSimpler Sample Player in the VCV Library](https://library.vcvrack.com/NYSTHI/slimSimpler)
