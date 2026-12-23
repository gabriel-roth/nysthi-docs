# 8 AD

**Tags:** [Envelope generator](../TAGS.md#envelope-generator), [Function generator](../TAGS.md#function-generator), [Mixer](../TAGS.md#mixer), [Polyphonic](../TAGS.md#polyphonic), [Voltage-controlled amplifier](../TAGS.md#voltage-controlled-amplifier)

8 AD is eight [AttackDecay](AttackDecay.md) envelopes in one module, each with its own trigger, attack, decay, shape, and VCA. A GLOBAL section adjusts or triggers all eight at once, and has a VCA controlled by a mix of the envelopes you choose.

![8 AD panel](images/8AttackDecay.png)

*Channels 1 and 2 are looping, 3 and 4 are decaying, 5 and 6 are in a slow attack, and 7 and 8 are idle. Channel 8 rests at 10 V because its SCALE is −1. The first four channels are in the mix.*

## Channel controls

| Control | Function |
|---|---|
| **ATTACK** | Attack time. Default 0. |
| **DECAY** | Decay time. Default 0.1. |
| **LIN - EXP** | Shape of both stages. Default 0.5. |
| **SCALE** | Height of the envelope, −2 to 2. Default 1, which is 10 V. |
| **TAP TRIG** | Starts the envelope. |
| **TRIG IN** | Starts the envelope. |
| **LOOPED** | Repeats the envelope, once it has been triggered. |
| **END RISE** | Trigger when the attack finishes. |
| **END CYCLE** | Trigger when the decay finishes. |
| **VCA IN**, **VCA OUT** | A VCA controlled by the envelope, with unity gain at 10 V. |
| **ENV OUT** | The envelope. |
| **UNITY MIX** | Includes the envelope in the global mix. |

## GLOBAL controls

| Control | Function |
|---|---|
| **ATTACK**, **DECAY** (knobs) | Added to every channel's setting. ATTACK starts at 0 and DECAY at 0.1. |
| **ATTACK**, **DECAY** (jacks) | CV for all channels. 1 V adds 0.1 to the knob setting. |
| **LIN - EXP** | Added to every channel's setting. Default 0.5. |
| **SCALE** | Multiplies every channel's SCALE, −2 to 2. Default 1. |
| **TAP TRIG**, **TRIG IN** | Start all eight envelopes. |
| **VCA IN**, **VCA OUT** | A VCA controlled by the mix of envelopes. |
| **UNITY MIX** (jack) | The average of the envelopes included in the mix. |

## Times

The time depends on the sum of the channel's knob, the GLOBAL knob, and any CV.

<!-- graph: ad8 -->
<!-- fold -->
| Total | Time |
|---|---|
| 0.05 | 25 ms |
| 0.1 | 0.1 seconds |
| 0.2 (default decay) | 0.4 seconds |
| 0.3 | 0.9 seconds |
| 0.4 | 1.6 seconds |
| 0.5 | 2.5 seconds |
| 1 or more | 10 seconds |

For the shortest sounds, turn the GLOBAL DECAY knob to 0.

## Shape

The channel and GLOBAL LIN - EXP settings are also added. Below a total of 1, the envelope is nearly straight, and turning the knobs changes nothing. Above 1 it becomes more curved. A total of 1.5 is like the middle setting on AttackDecay, and 2 is the sharpest, which also ends early.

## The mix

**UNITY MIX** is an average, not a sum, so it stays within 10 V however many channels you include. With two channels in the mix and only one playing, it reaches 5 V.

The GLOBAL VCA follows this mix. If you patch a bass line to it and include the kick and snare channels, the bass sounds only on those hits. It's silent if no channel's UNITY MIX is on.

## Menu

**Channel one is poly**: lets a single polyphonic cable run all eight envelopes. Channels 1 to 8 of the cable in the first TRIG IN start envelopes 1 to 8. The first ENV OUT, END RISE, and END CYCLE then carry all eight, and the first VCA becomes polyphonic. Each envelope still uses its own knobs, and the other jacks keep working. Off by default.

<!-- bugs
## Bugs

- **The default decay shape is unpredictable.** When a channel's LIN - EXP and the GLOBAL one add up to exactly 1, as they do on a new module, the decay may be straight or sharply curved, and can change each time you open the patch. The curved version sounds about half as long. Set the GLOBAL LIN - EXP to 0.49 for straight, or above 0.5 for curved.
- **Some zero settings are ignored when you open a patch.** If a channel's DECAY and the GLOBAL DECAY are both 0, the decay lasts more than a second instead of being instant. If SCALE is 0, the envelope plays at full height. Use a setting slightly above 0, or move the knob and return it.
- **Turning SCALE from negative to exactly 0 can leave the output stuck.** If the knob jumps there, for example when you type 0, the output keeps its old resting voltage. Set SCALE slightly above 0 to clear it.
- **The UNITY MIX jack holds its last voltage** after you take the last channel out of the mix. Take the channel out while its envelope is at rest.
-->

## Gotchas

- **Loops don't start by themselves when you open a patch.** Press the GLOBAL TAP TRIG to start them all.
- **With negative SCALE, the output rests high.** At −1, it sits at 10 V and dips to 0, and the VCA is open at rest. If the channel's SCALE and the GLOBAL SCALE are both negative, they cancel out.
- **Triggers need at least 1 V**, and must return to 0 V before they can fire again.

[8 AD in the VCV Library](https://library.vcvrack.com/NYSTHI/8AttackDecay)
