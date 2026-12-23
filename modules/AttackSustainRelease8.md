# AttackSustainRelease8

**Tags:** [Envelope generator](../TAGS.md#envelope-generator), [Function generator](../TAGS.md#function-generator), [Mixer](../TAGS.md#mixer), [Polyphonic](../TAGS.md#polyphonic), [Voltage-controlled amplifier](../TAGS.md#voltage-controlled-amplifier)

AttackSustainRelease8 is the eight-channel version of [AttackSustainRelease16](AttackSustainRelease16.md). Every channel can run as a triggered AR, a looping AR, or a gated ASR, and has its own VCA. The controls work the same way in both modules, and the AttackSustainRelease16 page covers the times, curves, mix, and gotchas <!-- bugs: mix, bugs, and gotchas --> in full. There's also a version with [4 channels](AttackSustainRelease4.md).

![AttackSustainRelease8 panel](images/AttackSustainRelease8.png)

*A gate is held at the GLOBAL input. From left to right, there are two channels each with AR MODE on, AR MODE off, AR MODE and LOOP on, and BUSY and ZERO on with AR MODE off. The first four channels are in the mix.*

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
| **E O A**, **E O R** | Triggers at the end of the attack and the end of the release. |
| **VCA IN**, **VCA OUT** | VCA controlled by the envelope. |
| **ENV OUT** | Envelope output. |
| **UNITY MIX** | Includes the envelope in the global mix. |

## GLOBAL controls

| Control | Function |
|---|---|
| **ATTACK**, **ATT CV**, **RELEASE**, **REL CV** | Added to every channel's setting. ATTACK defaults to 0 and RELEASE to 0.1. |
| **LIN-EXP** | Combined with every channel's setting. Default 0.5. |
| **SCALE** | Multiplies every channel's SCALE. Default 1. |
| **TAPPER**, **TRIGATE** | Trigger or gate all eight envelopes. |
| **VCA IN**, **VCA OUT** | VCA controlled by the mix. |
| **UNITY MIX** (jack) | The average of the envelopes included in the mix. |

The default release lasts 0.8 seconds, and the longest is 20 seconds. See the [table of times](AttackSustainRelease16.md#times).

## Menu

**Channel one is poly**: lets one polyphonic cable in the first TRIGATE trigger all eight envelopes, one per channel. The first ENV OUT, E O A, and E O R then carry all of them, and the first VCA becomes polyphonic. Off by default.

<!-- bugs
## Bugs

- **SCALE at 0 is ignored when you open a patch**, until you move the knob. Use a setting slightly above 0.
- **The UNITY MIX jack holds its last voltage when you take the last channel out of the mix**, until you add a channel again.
-->

## Gotchas

- **With the poly option on, the first ENV OUT, E O A, and E O R always have 16 channels.** Only the first eight are useful.

[AttackSustainRelease8 in the VCV Library](https://library.vcvrack.com/NYSTHI/AttackSustainRelease8)
