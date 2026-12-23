# µDELAY

**Tags:** [Delay](../TAGS.md#delay), [Dual](../TAGS.md#dual), [Effect](../TAGS.md#effect)

µDELAY is two independent delays with feedback, a dry/wet mix, and a second input. D1 has times of up to about 100 ms, for doubling, slapback, and flanging. D2 goes up to about 1 second. The displays show the audio held in each delay.

![µDELAY panel](images/DL.png)

*D1 is set to 50 ms and D2 to 500 ms, both with feedback at half. Each has a low-frequency sine at IN 1.*

## Controls

D1 and D2 have the same controls. Only the times differ.

| Control | Function |
|---|---|
| **IN 1** | Audio input. |
| **IN 2** knob and the jack below it | A second input with its own level, 0 to 2, added to IN 1. Default 1. You can use it for feedback loops through other modules. |
| **DELAY** knob | D1: 0 to about 100 ms. D2: 0 to about 1 s. Only the lower half of the knob works. <!-- bugs: See *Bugs*. --> |
| Jack below DELAY | Bipolar time CV. Adds 20 ms per volt on D1 and 200 ms per volt on D2. |
| **FB** knob | Feedback, 0 to 1.05. Default 0. Repeats last forever at 1 and grow above it. |
| Jack below FB | Bipolar feedback CV. Adds 0.2 per volt. |
| Bottom left knob, beside **MIX** | Dry/wet mix. Default half. |
| **OUT** | The dry/wet mix. |

<!-- bugs
## Bugs

- **The top half of DELAY does nothing.** The knobs are scaled for 200 ms and 2 s, but the delays stop at 104 ms and 1.04 s at a 48 kHz sample rate. At 96 kHz, the limits are half as long. For longer times, use [ClockableDelay](ClockableDelay.md) or [XattoDelayer](XattoTime.md).
- **DELAY at zero doesn't give zero.** In a new or reopened patch, it gives the *longest* delay instead. At other times, reaching zero with the knob or CV leaves the previous time running. Keep the time slightly above zero.
-->

## Gotchas

- **Feedback above 1 grows without limit.** The output can reach thousands of volts in a second. Avoid the last few degrees of the FB knob, and remember that CV adds to it.
- **Only the first channel of a polyphonic cable is used.**

[µDELAY in the VCV Library](https://library.vcvrack.com/NYSTHI/DL)
