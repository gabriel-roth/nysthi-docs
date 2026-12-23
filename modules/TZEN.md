# TZEN Envelope

**Tags:** [Envelope generator](../TAGS.md#envelope-generator), [Expander](../TAGS.md#expander), [Polyphonic](../TAGS.md#polyphonic), [Voltage-controlled amplifier](../TAGS.md#voltage-controlled-amplifier)

TZEN is a polyphonic ADSR with a stereo VCA, similar to [PolyAttackDecaySustainRelease](PolyAttackDecaySustainRelease.md) but made to sit beside [TZOP](TZOP.md) and [µOPERATOR](OP.md). It controls the level of the operator to its right without cables, and passes its gate along the chain to other envelopes. It also has a one-shot AR mode that can loop. [µENVELOPE](EN.md) does the same job in 1 HP.

![TZEN Envelope panel](images/TZEN.png)

*A three-note chord is being held, with SUSTAIN at 0.7.*

## Controls

| Control | Function |
|---|---|
| Lights in the top corners | Left, purple: an operator is attached on the left. Right, blue: an operator is attached on the right, and TZEN controls its level. |
| **GATE-TRIG IN** (button) | Manual gate for every voice. |
| **GATE-TRIG IN** (jack) | Gate or trigger input. |
| **AR MODE** | Runs ATTACK and RELEASE once per trigger, however long the gate is. |
| **LOOP** | Repeats the envelope. Works only in AR MODE. |
| **CURVNESS** | Curve of the attack, decay, and release, from linear to exponential. Default 0.5. The lower half of the knob makes little difference. |
| **ATTACK** | Attack time. Default 0. |
| **DECAY** | Decay time. Default 0.1. |
| **SUSTAIN** | Sustain level, 0 to 10 V. Default 0.5, which is 5 V. |
| **RELEASE** | Release time. Default 0.5, which is 5 seconds from full level. |
| **SCALE** | Output scaling, −2 to 2. Default 1, which gives a 10 V envelope. |
| Small knobs and the jacks beside them | CV inputs with attenuators. The attenuators default to 0. |
| **STEREO VCA** (left jacks) | VCA inputs. |
| **STEREO VCA** (knob) | VCA gain, −2 to 2. Default 1. It sets both channels. |
| **STEREO VCA** (right jacks) | VCA outputs. |
| **INVERSE OUT** | Inverted envelope, 0 to −10 V. |
| **ADSR OUT** | Envelope output. |

With an attenuator fully up, 1 V adds 0.1 to ATTACK, DECAY, SUSTAIN, RELEASE, or SCALE.

## Times

The **Time Range** menu sets the scale of ATTACK, DECAY, and RELEASE. The longest time is twice the number in the menu.

<!-- graph: tzen -->
<!-- fold -->
| Setting | 1 second | 10 second (default) | 100 second |
|---|---|---|---|
| 0.05 | 5 ms | 50 ms | 0.5 seconds |
| 0.1 | 20 ms | 0.2 seconds | 2 seconds |
| 0.2 | 80 ms | 0.8 seconds | 8 seconds |
| 0.5 | 0.5 seconds | 5 seconds | 50 seconds |
| 1 | 2 seconds | 20 seconds | 150–310 seconds |

These are times for the full distance between 0 and 10 V. A decay that stops at the sustain level, or a release that starts from it, usually takes less. In the 100 second range, the upper part of the knob moves the time in large jumps, and the longest times depend on the sample rate.

## Beside an operator

TZEN controls the level of the operator directly to its **right**. It doesn't affect an operator on its left. SCALE applies to the operator too: at 2 it's twice as loud, and at −1 it sounds at rest and goes silent at the peak of the envelope.

These are two useful orders:

| Order | Result |
|---|---|
| TZOP, TZEN, TZOP | The left TZOP is the carrier. TZEN shapes the modulator, so it controls the FM depth. |
| TZEN, TZOP, TZEN, TZOP | The first TZEN shapes the carrier's level, and the second shapes the FM depth. |

You need to patch a gate only to the leftmost envelope. It's passed through the operators to every TZEN and µENVELOPE further right, with all its voices, and so is the leftmost GATE-TRIG IN button. An envelope with its own gate cable responds to both gates. The gate doesn't pass between two envelopes that touch each other, or through other kinds of modules.

## Voices

The gate cable sets the number of voices, up to 16. Each VCA has as many channels as the cable in its input, and no more than there are voices, so a mono signal is shaped only by the first voice's envelope.

With nothing patched to a VCA input, its output carries a copy of the envelope, but only while ADSR OUT is also patched.

## Menu

- **EXPONENTIAL MODE**: applies a steep exponential curve to the output. It also changes the sustain level: 0.9 gives 3.3 V, 0.75 gives 0.6 V, and 0.5 is practically silent.
- **Time Range**: 1, 10, or 100 second. See *Times*.

<!-- bugs
## Bugs

- **Turning SUSTAIN down can make the decay very slow or stop it early.** This happens once you've moved DECAY. With CURVNESS fully up, the envelope may never reach the new level, and holds near the old one instead. After you lower SUSTAIN, move DECAY slightly to correct it.
- **A patch saved with DECAY or RELEASE fully up opens with that stage instant.** This happens in the default 10 second range. Move the knob slightly to correct it.
-->

## Gotchas

- **A loop needs a trigger to start**, including each time you open a patch, even though the lights are on.
- **Negative SCALE rests high.** At −1, the output rests at 10 V, so the VCA is open at rest.
- **GATE-TRIG IN responds to any voltage above 0 V**, and stays on until the voltage returns to 0 V.

[TZEN Envelope in the VCV Library](https://library.vcvrack.com/NYSTHI/TZEN)
