# TZOP

**Tags:** [Oscillator](../TAGS.md#oscillator), [Polyphonic](../TAGS.md#polyphonic)

TZOP is a polyphonic sine oscillator for FM, modeled on the operators of the Yamaha DX7. It has five linear FM inputs, a modulation index with CV, feedback, phase control, and frequency ratios. Its pitch can also follow a clock.

TZOPs placed side by side modulate each other without cables, so you can build a DX7-style algorithm by lining up modules. [µOPERATOR](OP.md) is a very narrow version of the same oscillator, and the two can be mixed. [TZEN](TZEN.md) is a matching envelope.

![TZOP panel](images/TZOP.png)

*The default settings: a 5 V sine wave at C4.*

## Basic use

1. Place two TZOPs side by side, touching. The left one is the carrier and the right one is the modulator. The lights at the top corners show each one's role.
2. Patch pitch to **CV-IN** on the left TZOP and listen to its **OUT**.
3. Turn up **MOD INDEX** on the left TZOP.
4. Set the modulator's frequency with **RATIO** on the right TZOP.

## Controls

### Pitch

| Control | Function |
|---|---|
| Yellow display | The base frequency: the pitch at 0 V with the pitch knobs centered. C4 (261.63 Hz) by default. Click it to type a new one. |
| **CV-IN** | Pitch, 1 V per octave. A polyphonic cable gives one voice per channel. |
| **OCT** | ±8 octaves. |
| **SEMI** | ±11 semitones. |
| **FINE** | ±1 semitone. |
| **RATIO** | Multiplies the frequency by 0.1, 0.133, 0.167, 0.2, 0.25, 0.333, 0.5, 0.667, 1, 1.5, or any whole number from 2 to 13. Default 1. |
| **EXP FM** jack and knob | Exponential FM. With the knob at its default, 10 V raises the pitch one octave. With it fully up, it takes 5 V. |
| **SYNC** | A trigger resets the phase. A mono trigger resets every voice. |
| **CLKIN** | Sets the base frequency from a clock. See *Following a clock*. <!-- bugs: See *Following a clock* and *Bugs*. --> |
| **DETACH** | Disconnects the pitch from the operator on the left. See *Side by side*. |

### Phase and FM

| Control | Function |
|---|---|
| **PHASE** | Phase offset, 0° to 360°. |
| **PHASE CV** jack and knob | Adds to PHASE. The knob is an attenuverter. With it fully up, 10 V adds 360°. |
| **LINEAR FM INPUTS** | Five identical inputs, added together. |
| **MOD INDEX** | Depth of the linear FM, from cables and from the operator on the right, 0 to 4. |
| **MOD INDEX CV** jack and knob | Adds to MOD INDEX. With the knob at 1, 5 V adds 1. |
| **FEEDBACK** | Self-modulation. Low settings bend the sine toward a sawtooth. From about halfway up, it turns to noise. |
| **FEEDBACK CV** jack and knob | Adds to FEEDBACK. The knob is an attenuverter. With it fully up, 10 V covers the whole range. |

### Output

| Control | Function |
|---|---|
| **LVL** | Output level. The default gives 5 V peaks; fully up gives 10 V. |
| **CV** jack and **VCA** knob | Level CV and its amount, added to LVL. |
| **OUT** | Audio output. |

LVL follows a curve. The middle gives 2.5 V peaks.

## Side by side

TZOPs and µOPERATORs that touch form a chain. Each one modulates its neighbor on the left, so you listen to the leftmost one. The MOD INDEX of the module being modulated sets the amount.

The module on the right takes its pitch cable, OCT, and SEMI settings from the module on its left. Its own OCT and SEMI do nothing while it's attached, but its FINE, RATIO, and EXP FM still work. FINE on the left module isn't passed along. To give the right module its own pitch, either patch its CV-IN or turn on its **DETACH** button. A detached module still modulates its neighbor. To stop that too, turn on *Detach is a FULL Detach from CARRIER/MODULATOR* in the menu.

A TZEN or [µENVELOPE](EN.md) placed directly to the left of an operator controls that operator's level. In the order TZOP, TZEN, TZOP, the envelope controls the level of the right TZOP, which still modulates the left one, so the envelope shapes the FM depth. The leftmost envelope's gate is passed along the chain to the others: see [TZEN](TZEN.md#beside-an-operator).

## Following a clock

With a clock in CLKIN, the base frequency becomes one cycle per clock pulse, so TZOP can work as a clock-synced sine LFO. CV-IN, RATIO, and the pitch knobs still apply on top. The frequency stays when you unplug the clock and is saved with the patch. To go back, type a frequency in the display or choose **Reset to C4** in the menu.

## The frequency display

Type a number in Hz, or a number followed by one of these:

| Suffix | Meaning |
|---|---|
| **bpm** or **qpm** | One cycle per beat. |
| **epm** | Two cycles per beat. |
| **spm** | Four cycles per beat. |

For example, `120 bpm` gives 2 Hz. If TZOP can't read the text, the old value comes back.

## Menu

| Item | Function |
|---|---|
| **Reset to C4**, **C3**, **C2**, **C1** | Sets the base frequency. |
| **Detach is a FULL Detach from CARRIER/MODULATOR** | DETACH also stops modulation between neighbors. |
| **Use Correlated Feedback** | Changes the character of FEEDBACK. The two settings differ most at high feedback. |
| **Randomize Base Phase** 10% or 20% | Gives each voice a slightly different starting phase. |
| **Reset Base Phase** | Puts the voices back in phase. |

<!-- bugs
## Bugs

- **CLKIN ignores a mono clock unless something is patched to SYNC.** Patch any mono cable carrying 0 V to SYNC, such as one from an idle envelope. A polyphonic clock cable works by itself.
-->

## Gotchas

- **Only CV-IN sets the number of voices.** With polyphonic cables at the FM inputs alone, you get one voice.
- **If an attached modulator gets its own mono pitch cable while the carrier is polyphonic, only the first voice uses that cable.** The others get 0 V.
- **Large voltages at the output CV jack can push the output well past 10 V.** A strongly negative voltage goes past silence, and the output gets loud again.
- **Initialize doesn't undo Randomize Base Phase.** Choose Reset Base Phase, or send a trigger to SYNC.

[TZOP in the VCV Library](https://library.vcvrack.com/NYSTHI/TZOP)
