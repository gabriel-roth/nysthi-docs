# StereoChorus Chorus

**Tags:** [Chorus](../TAGS.md#chorus), [Effect](../TAGS.md#effect)

StereoChorus is a chorus with four modulated delay lines per side. It has the same chorus controls as [Stereo Chorus and Tremolo](StereoChorus2.md), which adds a tremolo. **Stereo Chorus and Tremolo is the safer choice**: StereoChorus can produce a burst of extremely high voltage when it starts, and it ignores its right input when both are patched.

![StereoChorus Chorus panel](images/NYStereoChorus.png)

*A sine LFO modulates the chorus at moderate depth, with some feedback.*

## Controls

| Control | Function |
|---|---|
| **in L**, **in R** | Input. Either one feeds both sides. <!-- bugs: feeds both sides, but see *Bugs*. --> |
| **out L**, **out R** | Stereo output. |
| Waveform knob | LFO waveform: sine, triangle, falling sawtooth, or square. The lights show which is selected. |
| **MOD FREQ** knob and jack | LFO speed, from about 0.5 Hz to 10 Hz. |
| **MOD DEPTH** knob and jack | Depth of the pitch movement. |
| **MOVEMENT** knob and jack | Contribution of a second set of LFOs. **At 0 the chorus doesn't move at all.** |
| **FEEDBACK** knob and jack | Feeds the delays back into themselves. |
| **MIX** knob and jack | Dry/wet mix. |
| **BOOST** knob and jack | Output level, 0 to 5. The default, 1, is unity, and 5 adds 14 dB. |
| **BYPASS** button and jack | Sends the inputs straight to the outputs. |

All the CV inputs except MOD FREQ multiply their knobs: 5 V gives the knob's own setting, 10 V doubles it, and 0 V is the same as turning the knob to 0. If a knob is at 0, its CV does nothing.

The delays are about 8 ms on the left and 11 ms on the right. [Stereo Chorus and Tremolo](StereoChorus2.md#chorus) explains how MOD DEPTH and MOVEMENT work together.

<!-- bugs
## Bugs

- **It sometimes starts with a dangerously loud burst.** About one new copy in ten puts out an enormous voltage, usually for up to a second, whether you add it to a patch or open a patch that contains it. Others start with a loud click. Mute your speakers before you do either.
- **The right input is ignored when both are patched.** Both outputs then process only the left input. For a stereo source, use Stereo Chorus and Tremolo.
- **The MOD FREQ input works only on the left side.** 5 V there is the same as setting the knob to 1, and 10 V is the same as setting it to 2. On the right, patching a cable makes the LFO run slower than the knob setting, and the CV doesn't affect it. Set the speed with the knob if you need both sides to follow.
- **MIX, FEEDBACK, MOD DEPTH, and MOVEMENT settings of exactly 0 are ignored when a patch opens.** For example, a MIX setting of 0 plays fully wet until you move the knob. Set the knob slightly above 0 instead.
-->

## Gotchas

- **The output isn't limited.** With FEEDBACK CV and high BOOST settings, it can reach 40 to 90 V.
- **MIX CV can overshoot.** If the knob setting times the CV comes to more than 1, the wet signal is boosted and the dry signal is inverted.
- **The delays are half as long at a sample rate of 96 kHz**, so the chorus sounds thinner.
- **BYPASS isn't saved with the patch.**
- **Polyphonic inputs are summed to mono.**

[StereoChorus Chorus in the VCV Library](https://library.vcvrack.com/NYSTHI/NYStereoChorus)
