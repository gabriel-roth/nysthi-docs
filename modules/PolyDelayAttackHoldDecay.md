# PolyDelayAttackHoldDecay PolyDAHD

**Tags:** [Envelope generator](../TAGS.md#envelope-generator), [Function generator](../TAGS.md#function-generator), [Polyphonic](../TAGS.md#polyphonic), [Voltage-controlled amplifier](../TAGS.md#voltage-controlled-amplifier)

PolyDelayAttackHoldDecay is the polyphonic version of [DelayAttackHoldDecay](DelayAttackHoldDecay.md): up to 16 delay-attack-hold-decay envelopes that share one set of knobs, each started by its own channel of the trigger cable.

The panel is the same, and the DelayAttackHoldDecay page covers the times, looping, hanging, and chaining. The differences are below.

![PolyDelayAttackHoldDecay PolyDAHD panel](images/PolyDelayAttackHoldDecay.png)

*LOOPED and ZERO are on.*

## Differences from DelayAttackHoldDecay

- **HOLD goes up to 1 second, not 10**, and its scale is linear: 0.1 is 0.1 seconds, and 0.5 is half a second. 1 V of CV adds 0.1 seconds.
<!-- bugs: - **The LOOPED jack doesn't work.** See *Bugs*. -->
- **TRIG responds to any voltage above 0**, instead of needing 1 V.
- **Every signal is polyphonic.**

## Controls

| Control | Function |
|---|---|
| **DELAY** | Wait before the attack, 0 to 10 seconds. Default 0. |
| **ATTACK** | Attack time, 0 to 10 seconds. Default 0. |
| **HOLD** | Time at the top, 0 to 1 second. Default 0. |
| **DECAY** | Decay time, 0 to 10 seconds. Default 0.2, which is 0.4 seconds. |
| **LIN to EXP** | Shape of the attack and decay, from nearly straight to sharply curved. Default 0.5. |
| **SCALE** | Height of the envelope, −2 to 2. Default 1, which is 10 V. |
| Blue jacks | CV for the knob beside them. |
| **TRIG** (button) | Starts every envelope. |
| **TRIG** (jack) | Starts the envelope of each channel that receives a trigger. |
| **CHAIN TRIG OUT** | Repeats every trigger and button press. |
| **LOOPED** (button) | Repeats the envelopes, once they have been triggered. |
| **HANGED** (button and jack) | Makes the hold last until you switch it off. A trigger at the jack switches it on or off. |
| **ZERO** | A new trigger restarts the envelope from 0 instead of from the current level. |
| **BUSY** | Ignores new triggers until the envelope has finished. |
| **VCA in out** (two) | VCAs controlled by the envelopes. |
| **ENVELOPE CHAIN IN** | Adds another voltage to the output. |
| **OUT** | The envelopes. |
| **EOD**, **EOR**, **EOH**, **EOC** | Triggers at the end of the delay, the rise, the hold, and the whole cycle. |

## Channels

The trigger cable sets the number of envelopes. Mono CV affects them all.

Each VCA has as many channels as the cable in its input, and no more than there are envelopes. A mono sound is therefore shaped only by the first envelope. To shape a mono sound with all of them, copy it to several channels first.

A mono cable in ENVELOPE CHAIN IN is added only to the first envelope.

<!-- bugs
## Bugs

- **The LOOPED jack does nothing.** Use the button.
- **A SCALE of exactly −1 is ignored when you open a patch.** The envelope isn't inverted, as if SCALE were 1. Use −0.99, or move the knob and return it.
- **Turning SCALE from negative to exactly 0 can leave the output stuck.** If the knob jumps there, for example when you type 0, the output keeps its old resting voltage. Set SCALE slightly above 0 to clear it.
-->

## Gotchas

- **A loop doesn't start by itself when you open a patch.** It waits for a trigger.
- **With negative SCALE, the output rests high**, so the VCAs are open at rest.

[PolyDelayAttackHoldDecay PolyDAHD in the VCV Library](https://library.vcvrack.com/NYSTHI/PolyDelayAttackHoldDecay)
