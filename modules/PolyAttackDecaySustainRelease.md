# PolyAttackDecaySustainRelease PolyADSR

**Tags:** [Envelope generator](../TAGS.md#envelope-generator), [Polyphonic](../TAGS.md#polyphonic), [Voltage-controlled amplifier](../TAGS.md#voltage-controlled-amplifier)

PolyAttackDecaySustainRelease is a polyphonic ADSR envelope generator for up to 16 voices, with two built-in VCAs, an inverted output, and trigger outputs for the end of each stage. Every envelope control has a CV input with its own amount knob, and a menu sets the longest time to 2, 20, or 200 seconds.

For triggered envelopes, see [PolyAttackDecay](PolyAttackDecay.md) and [PolyDelayAttackHoldDecay](PolyDelayAttackHoldDecay.md).

![PolyAttackDecaySustainRelease PolyADSR panel](images/PolyAttackDecaySustainRelease.png)

*A three-note chord is being held, with S at 0.7.*

## Basic use

1. Patch a gate to **GATE** (the first of its two jacks).
2. Patch your oscillator to the **VCA1** input and take the sound from the VCA1 output.
3. Turn **R** down. The default release is several seconds long.

## Controls

| Control | Function |
|---|---|
| **A** | Attack time. Default 0, which is instant. |
| **D** | Decay time. Default 0.1. |
| **S** | Sustain level, 0 to 10 V. Default 0.5, which is 5 V. |
| **R** | Release time. Default 0.5. |
| **LIN-EXP** | Shape of the attack, decay, and release, from nearly straight to sharply curved. Default 0.5. The lower half of the knob makes little difference. |
| **SCALE** | Height of the envelope, −2 to 2. Default 1, which is 10 V. |
| Blue jacks beside the knobs | CV inputs. |
| Small knobs beside the blue jacks | CV amount, 0 to 1. Default 0. |
| **ZERO** | A new gate restarts the envelope from 0 instead of from the current level. |
| **BUSY** | A new gate has to wait until the release has finished. |
| **GATE** (button) | Starts every envelope, and holds while you press it. |
| **GATE** (first jack) | Gate input. |
| **GATE** (second jack) | A 10 V copy of the gate. |
| **VCA1**, **VCA2** | Input, amount, and output of a VCA controlled by the envelope. The amount goes from −2 to 2. Default 1. |
| **CHAIN IN** | Adds another voltage, such as a second envelope, to the output. |
| **inv OUT** (middle jack) | The inverted envelope, 0 to −10 V. |
| **OUT** (right jack) | The envelope. |
| **EOA**, **EOD**, **EOS**, **EOR** | Triggers at the end of the attack, decay, sustain, and release. |

## Times

The **Time Range** menu sets the scale of A, D, and R. The longest time is twice the number in the menu.

<!-- graph: adsr -->
<!-- fold -->
| Setting | 1 second | 10 second (default) | 100 second |
|---|---|---|---|
| 0.05 | 5 ms | 50 ms | 0.5 seconds |
| 0.1 | 20 ms | 0.2 seconds | 2 seconds |
| 0.2 | 80 ms | 0.8 seconds | 8 seconds |
| 0.5 | 0.5 seconds | 5 seconds | 50 seconds |
| 1 | 2 seconds | 20 seconds | 150–310 seconds |

These are times for the full distance between 0 and 10 V. A decay that stops at the sustain level, or a release that starts from it, usually takes less. In the 100 second range, the upper part of the knob moves the time in large jumps, and the longest times depend on the sample rate.

Short times are much easier to set in the 1 second range.

## CV

The CV amount knobs start at 0, so a cable does nothing until you turn one up. At full amount, 1 V adds 0.1 to the A, D, S, R, or LIN-EXP setting, and 10 V adds 1 to SCALE.

## Voices

The gate cable sets the number of voices. A mono cable in a CV jack or in CHAIN IN affects them all.

Each VCA has as many channels as the cable in its input, and no more than there are voices. A mono sound is therefore shaped only by the first voice. To shape a mono sound with all of them, copy it to several channels first.

With nothing patched to a VCA input, its output carries a copy of the envelope at the level its knob sets, but only while OUT is also patched.

## Menu

- **EXPONENTIAL MODE**: applies a steep exponential curve to the whole output, which pushes lower levels far down and makes fades drop away much faster at first. It also changes S: 0.9 gives 3.3 V, 0.75 gives 0.6 V, and 0.5 is practically silent. Turn S up to compensate.
- **Time Range**: 1, 10, or 100 second. See *Times*.

<!-- bugs
## Bugs

- **Turning S down can make the decay very slow or stop it short.** Once you've turned D, lowering S stretches the decay. With LIN-EXP at 0.5, a decay to 2 V took 1.7 seconds instead of 0.7. With LIN-EXP at 0.8 or more, the envelope may never reach the new level, and holds near the old one instead. After you lower S, move D or LIN-EXP slightly. CV for S causes the same stretching.
- **It doesn't work directly to the right of [TZOP](TZOP.md) or [µOPERATOR](OP.md).** The output stays at 0 V while they touch. Leave a gap, put another module between them, or place PolyAttackDecaySustainRelease on the left.
- **A patch saved with D or R fully up opens with that stage instant.** This happens in the default 10 second range. Move the knob slightly to correct it.
-->

## Gotchas

- **With BUSY on, a gate that arrives during the release isn't lost.** If it's still high when the release ends, the envelope starts then.
- **If the gate ends during the attack, the release starts from the level reached.** Short gates with a slow attack give quiet notes.
- **With negative SCALE, the output rests high.** At −1, it sits at 10 V and dips when a note plays.
- **CV can take SCALE beyond the knob's range.** With SCALE at 1 and 20 V at its jack, the envelope reaches 30 V.
- **GATE responds to any voltage above 0.**

[PolyAttackDecaySustainRelease PolyADSR in the VCV Library](https://library.vcvrack.com/NYSTHI/PolyAttackDecaySustainRelease)
