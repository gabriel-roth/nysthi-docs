# AttackSustainRelease16

**Tags:** [Envelope generator](../TAGS.md#envelope-generator), [Function generator](../TAGS.md#function-generator), [Mixer](../TAGS.md#mixer), [Polyphonic](../TAGS.md#polyphonic), [Voltage-controlled amplifier](../TAGS.md#voltage-controlled-amplifier)

AttackSustainRelease16 has sixteen envelopes, each with its own VCA. Every channel can run as a triggered AR, a looping AR, or a gated ASR. GLOBAL controls offset or trigger all the channels at once, and a mix output averages the envelopes you select.

[AttackSustainRelease8](AttackSustainRelease8.md) and [AttackSustainRelease4](AttackSustainRelease4.md) are smaller versions. [8 AD](8AttackDecay.md) is a similar module without the sustain.

![AttackSustainRelease16 panel](images/AttackSustainRelease16.png)

*A gate is held at the GLOBAL input. From left to right, there are four channels each with AR MODE on, AR MODE off, AR MODE and LOOP on, and BUSY and ZERO on with AR MODE off. The first eight channels are in the mix.*

## Channel controls

| Control | Function |
|---|---|
| **ATTACK**, **ATT CV** | Attack time and its CV input. Default 0. |
| **RELEASE**, **REL CV** | Release time and its CV input. Default 0.1. |
| **LIN-EXP** | Curve of both stages, from linear (left) to exponential (right). Default 0.5. |
| **SCALE** | Output scaling, −2 to 2. Default 1, which gives a 10 V envelope. |
| **TAPPER** | Manual trigger or gate. |
| **TRIGATE** | Trigger or gate input. |
| **AR MODE** | On (default): attack and release run once per trigger, however long the gate is. Off: the envelope sustains at its peak while the gate is high. |
| **BUSY** | Ignores new triggers until the envelope has finished. |
| **ZERO** | A new trigger restarts the envelope from 0 instead of from its current level. |
| **LOOP** | Repeats the envelope. Works only with AR MODE on. |
| **E O A** | Trigger at the end of the attack. |
| **E O R** | Trigger at the end of the release. |
| **VCA IN**, **VCA OUT** | VCA controlled by the envelope. The gain is 1 when the envelope is at 10 V. |
| **ENV OUT** | Envelope output. |
| **UNITY MIX** | Includes the envelope in the global mix. |

## GLOBAL controls

| Control | Function |
|---|---|
| **ATTACK**, **RELEASE** | Added to every channel's setting. ATTACK defaults to 0 and RELEASE to 0.1. |
| **ATT CV**, **REL CV** | CV for all the channels. |
| **LIN-EXP** | Combined with every channel's setting. Default 0.5. |
| **SCALE** | Multiplies every channel's SCALE, −2 to 2. Default 1. |
| **TAPPER**, **TRIGATE** | Trigger or gate all the envelopes. |
| **VCA IN**, **VCA OUT** | VCA controlled by the mix. |
| **UNITY MIX** (jack) | The average of the envelopes included in the mix. |

## Times

The time depends on the total of the channel's knob, the GLOBAL knob, and any CV. 1 V adds 0.2.

<!-- graph: asr -->
<!-- fold -->
| Total | Time |
|---|---|
| 0.05 | 50 ms |
| 0.1 | 0.2 seconds |
| 0.2 (default release) | 0.8 seconds |
| 0.3 | 1.8 seconds |
| 0.4 | 3.2 seconds |
| 0.5 | 5 seconds |
| 1 or more | 20 seconds |

For the shortest releases, turn the GLOBAL RELEASE knob to 0.

## Curve

The channel and GLOBAL LIN-EXP knobs work together. With both at their defaults, the envelope is already almost linear, so turning either one left makes almost no difference. Turning either one right makes the curve more exponential.

This is the effect on a release set to 0.8 seconds. The total length doesn't change.

<!-- graph: asrshape -->
<!-- fold -->
| Knobs | Falls to half in |
|---|---|
| Both at default | 0.31 seconds |
| One fully right | 0.15 seconds |
| Both fully right | 0.09 seconds |

## The mix

Because **UNITY MIX** is an average, it stays within the range of a single envelope. With two channels in the mix and only one of them playing, it reaches 5 V.

The GLOBAL VCA follows this mix, so it's silent if no channel's UNITY MIX is on.

## Menu

**Channel one is poly**: lets one polyphonic cable run all the envelopes. Channels 1 to 16 of the cable in the first TRIGATE trigger envelopes 1 to 16. The first ENV OUT, E O A, and E O R then carry all of them, and the first VCA becomes polyphonic. Each envelope still uses its own knobs, and the other jacks keep working. Off by default.

<!-- bugs
## Bugs

- **SCALE at 0 is ignored when you open a patch.** This applies to both the channel and GLOBAL knobs. The envelope plays at full height until you move the knob. Use a setting slightly above 0.
- **The UNITY MIX jack holds its last voltage when you take the last channel out of the mix**, until you add a channel again. Take the channel out while its envelope is at rest.
-->

## Gotchas

- **Loops need a trigger to start**, including each time you open a patch. The GLOBAL TAPPER starts them all.
- **Negative SCALE rests high.** At −1, the output rests at 10 V and falls to 0 V at the peak of the envelope, so the VCA is open at rest. Two negative SCALE settings cancel out.
- **With both SCALE knobs at 2, the envelope reaches 40 V.**
- **BUSY treats early gates differently in the two modes.** With AR MODE on, a gate that arrives during the envelope is lost. With AR MODE off, a gate that's still high when the release ends starts the envelope then.
- **With AR MODE off, the gate lasts until the voltage returns to 0 V.** Any positive offset on the cable keeps the envelope sustained.
- **Without the menu option, only the first channel of a polyphonic cable is used.**

[AttackSustainRelease16 in the VCV Library](https://library.vcvrack.com/NYSTHI/AttackSustainRelease16)
