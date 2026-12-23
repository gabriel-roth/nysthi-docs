# DX7Envelope

**Tags:** [Envelope generator](../TAGS.md#envelope-generator), [Polyphonic](../TAGS.md#polyphonic), [Voltage-controlled amplifier](../TAGS.md#voltage-controlled-amplifier)

DX7Envelope is a polyphonic envelope generator with four rates and four levels, like the envelopes of the DX7. It has up to 16 voices and two VCAs.

- When the gate starts, the envelope goes to **LEVEL 1**, then **LEVEL 2**, then **LEVEL 3**, and stays there while the gate is high.
- When the gate ends, it goes to **LEVEL 4** and stays there.

**RATE 1** to **RATE 4** set the speed of each move. Any level can be higher or lower than the one before, so a note can, for example, decay and then swell again while you hold the key.

![DX7Envelope panel](images/DX7Envelope.png)

*A held note: LEVEL 1 is 1, LEVEL 2 is 0.95, and LEVEL 3 is 0.9, so the envelope settles at 3.6 V.*

## Basic use

1. Patch a gate to **GATE IN** and your oscillator to the **VCA 1** input. Take the sound from the VCA 1 output.
2. The default is a short pluck. To make notes sustain, turn **LEVEL 3** up to about 0.9.
3. Use **RATE 1** for the attack, **RATE 2** and **RATE 3** for the decay, and **RATE 4** for the release. Higher is faster.
4. Leave **LEVEL 4** at 0 unless you want sound between notes.

## Controls

| Control | Function |
|---|---|
| **RATE 1** to **RATE 4** | Speed of the move to the level with the same number, 0 to 1. *Higher is faster.* Defaults 0.8, 0.5, 0.4, and 0.3. |
| **LEVEL 1** to **LEVEL 4** | The four levels, 0 to 1. Defaults 1, 0.8, 0.3, and 0. |
| **SCALE** | Height of the envelope, −1 to 1. Default 1, which is 10 V. |
| **OFFSET** | Adds −10 to 10 V to the envelope. The knob goes from −1 to 1. Default 0. |
| **VCA 1**, **VCA 2** | Input and output of two VCAs controlled by the envelope. |
| **GATE IN** (button and jack) | Starts the envelope, and holds it while high. |
| **OUT** (yellow jack) | A 10 V copy of the gate. |
| **ENVELOPE OUT** | The envelope. |
| **INVERSE ENV OUT** | The inverted envelope, 0 to −10 V. |

<!-- graph: dx7 -->

## Levels

The LEVEL knobs are exponential, with most of the useful range near the top.

<!-- fold -->
| Setting | Voltage |
|---|---|
| 1 | 10 V |
| 0.95 | 6.4 V |
| 0.9 | 3.6 V |
| 0.8 | 1.2 V |
| 0.7 | 0.4 V |
| 0.6 | 0.1 V |
| 0.5 or less | Practically 0 |

## Rates

These are the times for a full rise, and for a full fall to 1% of the starting level, with Rack running at 48 kHz.

<!-- fold -->
| Setting | Rise | Fall |
|---|---|---|
| 0.1 | 8 seconds | 19 seconds |
| 0.2 | 3 seconds | 7 seconds |
| 0.3 | 0.9 seconds | 2 seconds |
| 0.4 | 0.3 seconds | 0.7 seconds |
| 0.5 | 90 ms | 0.2 seconds |
| 0.6 | 32 ms | 80 ms |
| 0.7 | 11 ms | 27 ms |
| 0.8 | 3 ms | 8 ms |
| 1 | 0.4 ms | 1 ms |

## Voices

The gate cable sets the number of voices. Each VCA uses one voice for each channel of the sound patched to it, so a mono sound is shaped only by the first voice.

The VCAs have unity gain when the envelope is at 10 V. OFFSET opens them too: at 0.5, sound comes through at half level even with no note playing.

<!-- bugs
## Bugs

- **Initialize breaks the envelope.** After you choose Initialize, the knobs look right but the envelope ignores them, and typically stays at 10 V after each note. Move all eight RATE and LEVEL knobs a little, or delete the module and add a new one.
- **The speed depends on Rack's sample rate.** At 96 kHz everything runs twice as fast as at 48 kHz, and at 44.1 kHz about 9% slower. If you change the sample rate, set the rates again.
-->

## Gotchas

- **Very short triggers may make no sound.** When the gate ends, the envelope heads for LEVEL 4 at once. At the default settings, a 1 ms trigger reaches only 0.02 V, while a 5 ms one reaches 10 V. Use gates longer than the attack.
- **LEVEL 3 can't be changed while a note is held.** The new setting applies from the next note.
- **Negative SCALE gives negative voltage**, 0 to −10 V, unlike [AttackDecay](AttackDecay.md) and [PolyAttackDecaySustainRelease](PolyAttackDecaySustainRelease.md), whose inverted envelopes stay positive. For the same result here, set SCALE to −1 and OFFSET to 1.
- **GATE IN responds to any voltage above 0.**

[DX7Envelope in the VCV Library](https://library.vcvrack.com/NYSTHI/DX7Envelope)
