# µENVELOPE

**Tags:** [Envelope generator](../TAGS.md#envelope-generator), [Expander](../TAGS.md#expander), [Polyphonic](../TAGS.md#polyphonic), [Voltage-controlled amplifier](../TAGS.md#voltage-controlled-amplifier)

µENVELOPE is a 1 HP polyphonic envelope generator with a built-in VCA. It switches between ADSR and a one-shot AR that can loop, and it can control the level of a [TZOP](TZOP.md) or [µOPERATOR](OP.md) beside it without cables. [TZEN](TZEN.md) is a larger relative with attenuators on its CV inputs.

![µENVELOPE panel](images/EN.png)

*AR and LOOP are both on, so the envelope is repeating.*

## Controls

From top to bottom:

| Control | Function |
|---|---|
| Lights | Blue: an operator is attached on the left. Purple: an operator is attached on the right, and EN controls its level. |
| **AR ?** | Off: ADSR. On: AR, which runs once per trigger however long the gate is. |
| **LOOP** | Repeats the envelope. Works only in AR mode. |
| **GATE** (button) | Manual gate. |
| **GATE** (yellow jack) | Gate or trigger input. |
| **ADSR**, first knob and jack | Attack time. Default 0.05. |
| **ADSR**, second knob and jack | Decay time. Default 0.15. Not used in AR mode. |
| **ADSR**, third knob (green) and jack | Sustain level, 0 to 10 V. Default 0.1, which is 1 V. Not used in AR mode. |
| **ADSR**, fourth knob and jack | Release time. Default 0.6. |
| **LVL** | The level the envelope starts from and returns to, 0 to 10 V. Default 0. |
| **SCALE** | Output scaling, −2 to 2. Default 1, which gives a 10 V envelope. |
| **OUT** | Envelope output. |
| **VCA** (white jack, then black jack) | VCA input and output. The gain is 1 when the envelope is at 10 V. |
| **EOC** | Trigger at the end of the release. |

The CV inputs add to their knobs. 1 V adds 0.2 to the setting, so 5 V covers the whole range.

## Times

The **Time Range** menu sets the scale of the attack, decay, and release. The longest time is twice the number in the menu.

<!-- graph: en -->
<!-- fold -->
| Setting | 1 second | 10 second (default) | 100 second |
|---|---|---|---|
| 0.05 | 5 ms | 50 ms | 0.5 seconds |
| 0.1 | 20 ms | 0.2 seconds | 2 seconds |
| 0.2 | 80 ms | 0.8 seconds | 8 seconds |
| 0.5 | 0.5 seconds | 5 seconds | 50 seconds |
| 1 | 2 seconds | 20 seconds | 150–190 seconds |

These are times for the full distance between 0 and 10 V. A decay that stops at the sustain level takes less. In the 100 second range, the upper part of the knob moves the time in large jumps, and the longest times depend on the sample rate.

## LVL

LVL raises the resting level without raising the peak. With LVL at 0.2, the envelope rests at 2 V, rises to 10 V, and returns to 2 V. If the sustain level is lower than LVL, the envelope dips below its resting level while the gate is held.

## Beside an operator

Placed directly to the left of a TZOP or µOPERATOR, EN controls that operator's level. The operator is silent when the envelope is at 0 V and at its normal level when it's at 10 V. LVL affects the operator's level, but SCALE doesn't.

If there's another EN or TZEN further to the right, with only operators in between, it receives this module's gate too. [TZEN](TZEN.md#beside-an-operator) explains how to use this.

## Voices

The gate cable sets the number of voices, up to 16. Mono CV applies to every voice.

A mono signal in the VCA is shaped only by the first voice's envelope. With nothing patched to the VCA input, the VCA output carries a copy of the envelope.

## Menu

- **EXPONENTIAL MODE**: applies a steep exponential curve to the output. It also changes the sustain level: 0.9 gives 3.3 V, 0.75 gives 0.6 V, and 0.5 is practically silent.
- **Envelope Goes To Zero when TRIGGED/GATED**: a new gate restarts the envelope from the bottom instead of from its current level.
- **Envelope Triggerable Only When Stable**: a new gate has to wait until the release has finished. A short trigger that arrives earlier is ignored.
- **Time Range**: 1, 10, or 100 second. See *Times*.

The rest of the menu only shows information.

<!-- bugs
## Bugs

- **Turning the sustain down can make the decay very slow.** This happens once you've moved the decay knob. In one test, lowering the sustain from 0.8 to 0.2 made the decay take about 2 seconds instead of 0.65. After you lower the sustain, move the decay knob slightly to correct it.
- **A patch saved with decay or release fully up opens with that stage instant.** This happens in the default 10 second range. Move the knob slightly to correct it.
-->

## Gotchas

- **A loop needs a trigger to start**, including each time you open a patch, even though the lights are on.
- **Negative SCALE rests high.** At −1, the output rests at 10 V and falls to 0 V at the peak of the envelope, so the VCA is open at rest.
- **GATE responds to any voltage above 0 V**, and stays on until the voltage returns to 0 V.

[µENVELOPE in the VCV Library](https://library.vcvrack.com/NYSTHI/EN)
