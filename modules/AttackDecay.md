# AttackDecay AD

**Tags:** [Envelope generator](../TAGS.md#envelope-generator), [Function generator](../TAGS.md#function-generator)

AttackDecay is a triggered attack-decay envelope with a variable curve, an output scale that goes negative to invert the envelope, and a loop mode that runs up to audio rate.

[PolyAttackDecay](PolyAttackDecay.md) is the polyphonic version, and [8 AD](8AttackDecay.md) has eight in one module.

![AttackDecay AD panel](images/AttackDecay.png)

*LOOP is on, with ATTACK at 0.1 and DECAY at 0.5.*

## Controls

| Control | Function |
|---|---|
| **ATTACK** | Attack time, 0 to 10 seconds. Default 0, which is instant. |
| **CV** (below ATTACK) | CV for ATTACK. |
| **DECAY** | Decay time, 0 to 10 seconds. Default 0.1, which is 0.1 seconds. |
| **CV** (below DECAY) | CV for DECAY. |
| **LIN-EXP** | Shape of both stages, from nearly straight to sharply curved. Default 0.5. |
| **SCALE** | Height of the envelope, −2 to 2. Default 1, which is 10 V. |
| **TRIG** (button and orange jack) | Starts the envelope. |
| **LOOP** (button) | Repeats the envelope. |
| **EOC** (red jack) | End of cycle: a trigger when the decay finishes. |
| **ENV OUT** | The envelope. |

## Times

ATTACK and DECAY use the same scale:

<!-- graph: ad -->
<!-- fold -->
| Setting | Time |
|---|---|
| 0.05 | 25 ms |
| 0.1 | 0.1 seconds |
| 0.2 | 0.4 seconds |
| 0.3 | 0.9 seconds |
| 0.5 | 2.5 seconds |
| 1 | 10 seconds |

At the CV jacks, 1 V adds 0.1 to the knob setting. With DECAY at 0.2, for example, 1 V lengthens the decay from 0.4 to 0.9 seconds and −1 V shortens it to 0.1 seconds.

## Shape

LIN-EXP changes how quickly the decay falls at first. These figures are for a decay set to 0.4 seconds:

<!-- graph: adshape -->
<!-- fold -->
| LIN-EXP | Falls to half after | Ends after |
|---|---|---|
| 0 | 0.17 seconds | 0.4 seconds |
| 0.5 | 0.08 seconds | 0.4 seconds |
| 1 | 0.01 seconds | 0.18 seconds |

The attack curves the same way, rising fast and then slowing down. With LIN-EXP all the way up, both stages also finish early: the attack after about 30% of its set time, and the decay after about 45%.

## Looping

Turn on **LOOP**, then send a trigger or press TRIG to start it. When you turn LOOP off, the current cycle finishes and the envelope stops.

With ATTACK at 0 and DECAY at 0.1, it repeats 10 times a second. With both at 0.01, it runs at about 500 Hz.

<!-- bugs
## Bugs

- **Turning SCALE from negative to exactly 0 can leave the output stuck.** If the knob jumps there, for example when you type 0, the output keeps its old resting voltage, up to 20 V. Set SCALE slightly above 0 to clear it.
-->

## Gotchas

- **A loop doesn't start by itself when you open a patch.** The LOOP light is on, but the envelope waits for a trigger.
- **With negative SCALE, the output rests high.** At −1, it sits at 10 V, dips to 0 on each trigger, and returns to 10 V, so a VCA it controls is open at rest.
- **A trigger during the envelope starts a new attack from the current level**, not from 0.
- **TRIG needs at least 1 V**, and must return to 0 V before it can fire again.
- **Only the first channel of a polyphonic cable is used.**

[AttackDecay AD in the VCV Library](https://library.vcvrack.com/NYSTHI/AttackDecay)
