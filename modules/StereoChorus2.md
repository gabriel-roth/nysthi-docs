# Stereo Chorus and Tremolo

**Tags:** [Chorus](../TAGS.md#chorus), [Effect](../TAGS.md#effect)

Stereo Chorus and Tremolo is a stereo chorus with a built-in tremolo. Each side has three modulated delay lines. Besides the main LFO, whose waveform you can choose, a second set of sine LFOs makes the movement less regular. The **MOVEMENT** knob sets how much they contribute.

It has the same chorus controls as [StereoChorus](NYStereoChorus.md). <!-- bugs: , without that module's most serious bugs. -->

![Stereo Chorus and Tremolo panel](images/StereoChorus2.png)

*A sine LFO modulates the chorus at moderate depth, with some feedback and tremolo.*

## Controls

| Control | Function |
|---|---|
| **IN**, **OUT** | Stereo input and output. A single input feeds both sides. |
| Waveform knob | LFO waveform: sine, triangle, falling sawtooth, or square. The lights show which is selected. |
| **MOD FREQ** knob and jack | LFO speed, from about 0.5 Hz to 10 Hz. It never stops. <!-- bugs: See *Bugs* for the CV. --> |
| **MOD DEPTH** knob and jack | Depth of the pitch movement. |
| **MOVEMENT** knob and jack | Contribution of the second set of LFOs. **At 0 the chorus doesn't move at all.** |
| **FEEDBACK** knob and jack | Feeds the delays back into themselves. |
| **MIX** knob and jack | Dry/wet mix. |
| **BOOST** knob and jack | Output level, 0 to 5. The default, 1, is unity, and 5 adds 14 dB. |
| **TREMOLO** knob and jack | Depth of the tremolo. |
| **TREM EXT MOD** | Left and right modulation inputs for the tremolo, which replace its LFO. A single cable feeds both sides. |
| **BYPASS** button and jack | Sends the inputs straight to the outputs. |

The MOD DEPTH, MOVEMENT, FEEDBACK, and BOOST inputs multiply their knobs: 5 V gives the knob's own setting, 10 V doubles it, and 0 V is the same as turning the knob to 0. The MIX and TREMOLO inputs add 0.2 per volt.

## Chorus

The delays are about 8 ms on the left and 10 ms on the right. MOD DEPTH and MOVEMENT multiply each other. With both at maximum, the delay times swing by up to 2 ms in either direction.

If either knob is at 0, you hear a static comb filter, or a string of short echoes if FEEDBACK is up. At maximum FEEDBACK the echoes take several seconds to die away, but they don't run away.

The sawtooth and square waveforms make the delay time jump, which clicks at high MOD DEPTH settings.

## Tremolo

The tremolo affects only the wet signal, so it's strongest with MIX at maximum and does nothing with MIX at 0. Its speed follows MOD FREQ, but it doesn't depend on MOD DEPTH or MOVEMENT. The level swings both above and below normal. At maximum, a 5 V tone varies between almost nothing and almost 10 V.

At the TREM EXT MOD inputs, 0 V leaves the level unchanged and 5 V lowers it, almost to silence when TREMOLO is at maximum. Negative voltages do nothing.

<!-- bugs
## Bugs

- **The MOD FREQ input works only on the left side.** 5 V there is the same as setting the knob to 1, and 10 V is the same as setting it to 2. On the right, patching a cable makes the LFO run slower than the knob setting, and the CV doesn't affect it. If you need both sides to follow, set the speed with the knob.
- **FEEDBACK, MOD DEPTH, and MOVEMENT settings of exactly 0 are ignored when a patch opens.** The module uses a higher value until you move the knob. Set the knob slightly above 0 instead.
-->

## Gotchas

- **It's silent for the first second** after you add it or open a patch.
- **The delays are half as long at a sample rate of 96 kHz**, so the chorus sounds thinner.
- **BYPASS isn't saved with the patch.**
- **The BYPASS jack needs a trigger that returns to 0 V.** If the voltage stays even slightly above 0 between pulses, only the first one works.
- **Polyphonic inputs are summed to mono**, and the output is limited to ±12 V.

[Stereo Chorus and Tremolo in the VCV Library](https://library.vcvrack.com/NYSTHI/StereoChorus2)
