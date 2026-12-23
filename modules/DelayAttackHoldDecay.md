# DelayAttackHoldDecay DAHD

**Tags:** [Envelope generator](../TAGS.md#envelope-generator), [Function generator](../TAGS.md#function-generator), [Voltage-controlled amplifier](../TAGS.md#voltage-controlled-amplifier)

DelayAttackHoldDecay is a triggered delay-attack-hold-decay envelope with two built-in VCAs and a trigger output for the end of each stage. It can loop, or hold at the top until you release it. Several can be chained to build longer shapes. [PolyDelayAttackHoldDecay](PolyDelayAttackHoldDecay.md) is the polyphonic version, and [AttackDecay](AttackDecay.md) is a simpler envelope without the delay and hold.

![DelayAttackHoldDecay DAHD panel](images/DelayAttackHoldDecay.png)

*HANGED is on, and the envelope is holding at 10 V.*

## Controls

| Control | Function |
|---|---|
| **DELAY** | Wait before the attack, 0 to 10 seconds. Default 0. |
| **ATTACK** | Attack time, 0 to 10 seconds. Default 0. |
| **HOLD** | Time at the top, 0 to 10 seconds. Default 0. |
| **DECAY** | Decay time, 0 to 10 seconds. Default 0.2, which is 0.4 seconds. |
| **LIN to EXP** | Shape of the attack and decay, from nearly straight to sharply curved. Default 0.5. It works [as on AttackDecay](AttackDecay.md#shape). |
| **SCALE** | Height of the envelope, −2 to 2. Default 1, which is 10 V. |
| Blue jacks | CV for the knob beside them. |
| **TRIG** (button and jack) | Starts the envelope. |
| **CHAIN TRIG OUT** | Repeats every trigger and button press, for starting another envelope. |
| **LOOPED** (button and jack) | Repeats the envelope. A trigger at the jack switches it on or off. |
| **HANGED** (button and jack) | Makes the hold last until you switch it off. A trigger at the jack switches it on or off. |
| **ZERO** | A new trigger restarts the envelope from 0 instead of from the current level. |
| **BUSY** | Ignores new triggers until the envelope has finished. |
| **VCA in out** (two) | VCAs controlled by the envelope. |
| **ENVELOPE CHAIN IN** | Adds another voltage, such as a second envelope, to the output. |
| **OUT** | The envelope. |
| **EOD**, **EOR**, **EOH**, **EOC** | Triggers at the end of the delay, the rise, the hold, and the whole cycle. |

## Times

DELAY and HOLD use a different scale from ATTACK and DECAY, with far more of the knob given to short times.

<!-- graph: dahd -->
<!-- fold -->
| Setting | DELAY and HOLD | ATTACK and DECAY |
|---|---|---|
| 0.1 | Practically 0 | 0.1 seconds |
| 0.2 | 3 ms | 0.4 seconds |
| 0.3 | 24 ms | 0.9 seconds |
| 0.4 | 0.1 seconds | 1.6 seconds |
| 0.5 | 0.3 seconds | 2.5 seconds |
| 0.6 | 0.8 seconds | 3.6 seconds |
| 0.7 | 1.7 seconds | 4.9 seconds |
| 1 | 10 seconds | 10 seconds |

1 V of CV adds 0.1 to the DELAY, ATTACK, or HOLD setting, but only 0.05 to DECAY. For SCALE, 10 V adds 1, and the total stays within −2 to 2.

## Looping and hanging

**LOOPED** needs one trigger to start. When you turn it off, the current cycle finishes.

**HANGED** stops the envelope at the top. When you switch it off, the decay follows. Turning it on during a decay has no effect on that decay.

## The VCAs

At a SCALE of 1, the VCAs have unity gain while the envelope is at the top. A SCALE of 2 doubles the level.

With nothing patched to a VCA in, its out carries a copy of the envelope, but only while OUT is also patched.

## Chaining

To add two envelopes together, patch the first module's **CHAIN TRIG OUT** to the second's TRIG, and the first's **OUT** to the second's **ENVELOPE CHAIN IN**. The second module's OUT then carries both. With different delays, the sum can have two peaks. The chained voltage reaches OUT but doesn't affect the VCAs.

<!-- bugs
## Bugs

- **A SCALE of exactly −1 is ignored when you open a patch.** The envelope isn't inverted, as if SCALE were 1. Use −0.99, or move the knob and return it.
- **Turning SCALE from negative to exactly 0 can leave the output stuck.** If the knob jumps there, for example when you type 0, the output keeps its old resting voltage. Set SCALE slightly above 0 to clear it.
-->

## Gotchas

- **A loop doesn't start by itself when you open a patch.** It waits for a trigger.
- **With negative SCALE, the output rests high.** At −1, it sits at 10 V and dips to 0, and the VCAs are open at rest.
- **With DELAY up, a new trigger freezes the envelope at its current level** for the length of the delay, and then the attack continues from there.
- **BUSY doesn't affect CHAIN TRIG OUT**, which still repeats every trigger.
- **TRIG, LOOPED, and HANGED need at least 1 V.**
- **Only the first channel of a polyphonic cable is used.**

[DelayAttackHoldDecay DAHD in the VCV Library](https://library.vcvrack.com/NYSTHI/DelayAttackHoldDecay)
