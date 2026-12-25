# DualFeedbackEcho

**Tags:** [Delay](../TAGS.md#delay), [Dual](../TAGS.md#dual), [Effect](../TAGS.md#effect)

DualFeedbackEcho is two independent echoes with feedback. ECHO1 has times of up to 2 seconds, and ECHO2 is for slapback, flanging, and resonant effects, up to 200 ms.

Each echo can take its time from a clock, or from an audio-rate oscillator, which turns it into a resonator tuned to the oscillator's pitch.

![DualFeedbackEcho panel](images/DualFeedbackEcho.png)

*ECHO1 is set to 500 ms with feedback at half. ECHO2 is set to 50 ms with feedback at 0.9.*

## Controls

| Control | ECHO1 | ECHO2 |
|---|---|---|
| **IN** | Audio input. | The same. |
| **TIME** | 0 to 2 s. Default 1 s. | 0 to 200 ms, all in the bottom fifth of the knob. Default 200 ms. <!-- bugs: See *Bugs*. --> |
| **CV** | Adds 100 ms per volt to TIME. | Adds 10 ms per volt to TIME. |
| **TRIGTIME** | Sets the time from a clock or an oscillator. | The same. |
| **FB** | Feedback: 0 for a single echo, middle for repeats at half the level, maximum for almost endless repeats. | The same. |
| **OUT** | The echoes only. Add the dry signal with a mixer. | The same. |

Negative CV shortens the time. CV can't go past the maximum, 2 seconds or 200 ms.

## Clocking the time

Patch a clock to TRIGTIME, and the echo time becomes the time between pulses. While a cable is patched, TIME and CV do nothing. When you unplug it, the echo goes back to TIME.

The first few pulses give wrong times, so allow about five for the time to settle. After a tempo change, it takes about three. Clocked times can be longer than the knobs allow: both echoes, including ECHO2, can follow a clock with 3 seconds between pulses.

## Playing it as a resonator

Patch an oscillator to TRIGTIME, turn FB up high, and send short noise bursts or clicks to IN. The echo rings at the oscillator's pitch, like a plucked string. Tuning is accurate at low pitches but drifts higher up: 440 Hz is right to within half a hertz, while 1760 Hz gives about 1778 Hz.

<!-- bugs
## Bugs

- **Most of ECHO2's TIME knob does nothing.** Everything above the bottom fifth gives 200 ms. For finer control, leave the knob at zero and use CV, at 10 ms per volt.
-->

## Gotchas

- **High feedback can get very loud.** There's no limiter. With FB at maximum, a steady 5 V tone that matches the echo time can build up to over 100 V.
- **It can't delay CV.** The input blocks DC and thins the lowest bass. For CV, use [XattoDelayer](XattoTime.md) or [DualSignalDelayer](DualSignalDelayer.md).
- **The clock must return fully to 0 V between pulses**, or TRIGTIME stops responding.
- **Only the first channel of a polyphonic cable is used.**
- **Unplugging IN freezes the output.** The output stays at its last voltage and the echoes stop. To let them fade, silence the source instead of pulling the cable.

[DualFeedbackEcho in the VCV Library](https://library.vcvrack.com/NYSTHI/DualFeedbackEcho)
