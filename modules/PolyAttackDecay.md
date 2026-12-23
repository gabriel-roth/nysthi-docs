# PolyAttackDecay Polyphonic AD

**Tags:** [Envelope generator](../TAGS.md#envelope-generator), [Function generator](../TAGS.md#function-generator), [Polyphonic](../TAGS.md#polyphonic)

PolyAttackDecay is the polyphonic version of [AttackDecay](AttackDecay.md): up to 16 attack-decay envelopes that share one set of knobs, each with its own trigger. A paraphonic mode copies one envelope to every channel.

The [times](AttackDecay.md#times), [shapes](AttackDecay.md#shape), and [looping](AttackDecay.md#looping) are the same as on AttackDecay.

![PolyAttackDecay Polyphonic AD panel](images/PolyAttackDecay.png)

*Set to four channels, with ATTACK at 0.1 and DECAY at 0.5.*

## Basic use

1. Right-click the module and set the number of polyphony channels. It starts at 1, and extra voices are silent until you change it.
2. Patch a polyphonic trigger or gate to the orange **TRIG** jack.
3. Patch **ENV OUT** to a polyphonic VCA.

## Controls

| Control | Function |
|---|---|
| **ATTACK** | Attack time, 0 to 10 seconds. Default 0, which is instant. |
| **CV** (below ATTACK) | CV for ATTACK. Polyphonic. |
| **DECAY** | Decay time, 0 to 10 seconds. Default 0.1, which is 0.1 seconds. |
| **CV** (below DECAY) | CV for DECAY. Polyphonic. |
| **LIN-EXP** | Shape of both stages, from nearly straight to sharply curved. Default 0.5. |
| **SCALE** | Height of the envelope, −2 to 2. Default 1, which is 10 V. |
| **TRIG** (button) | Starts every envelope. |
| **TRIG** (orange jack) | Starts the envelope of each channel that receives a trigger. |
| **LOOP** (button) | Repeats every envelope, once it has been triggered. |
| **EOC** (red jack) | End of cycle: a trigger when each decay finishes. |
| **ENV OUT** | The envelopes. |

## Channels

ENV OUT has as many channels as the trigger cable, up to the number set in the menu.

Mono CV affects every channel. If a polyphonic CV cable has fewer channels than there are envelopes, the rest get no CV.

## Menu

- **Polyphony channels**: 1 to 16. Default 1.
- **Paraphonic mode**: one envelope for all channels. Every channel set in the menu carries a copy of the first envelope, so a mono trigger can open a whole chord. Only the first channel of the trigger cable counts.

<!-- bugs
## Bugs

- **A SCALE of exactly −1 is ignored when you open a patch.** The envelope isn't inverted, as if SCALE were 1. Use −0.99, or move the knob and return it.
- **Turning SCALE from negative to exactly 0 can leave the output stuck.** If the knob jumps there, for example when you type 0, the output keeps its old resting voltage. Set SCALE slightly above 0 to clear it.
-->

## Gotchas

- **TRIG responds to any voltage above 0**, and must return to 0 V before it can fire again. AttackDecay needs 1 V.
- **A loop doesn't start by itself when you open a patch.** It waits for a trigger.
- **With negative SCALE, the output rests high**, as on AttackDecay.

[PolyAttackDecay Polyphonic AD in the VCV Library](https://library.vcvrack.com/NYSTHI/PolyAttackDecay)
