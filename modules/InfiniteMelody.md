# Infinite Melody

**Tags:** [Hardware clone](../TAGS.md#hardware-clone), [Quantizer](../TAGS.md#quantizer), [Random](../TAGS.md#random)

Infinite Melody turns noise into melodies. It's based on a CGS design. It samples a signal into a row of six bits, one bit per clock, and on a second clock converts the row into a stepped voltage. It has a 1/f mode, in which small intervals are common and big leaps are rare.

It has no noise source or clock of its own. You need to patch both.

![Infinite Melody panel](images/InfiniteMelody.png)

*1/f mode is on, BIT 4 is switched off, and BIT 0 and BIT 5 are turned down in the mixer.*

## Basic use

1. Patch noise or any other changing voltage to **NOISE**.
2. Patch a fast clock to **CLOCK** and a slower one, at the speed of the melody, to **ADVANCE**. With six or more clocks between advances, each note is unrelated to the one before.
3. Take the melody from **DIATONIC** or **STAGE 1**.

## How it works

Each trigger at CLOCK shifts the row by one place and puts a new bit in position 0: a 1 if the voltage at NOISE is higher than **SENSE**, or a 0 if it isn't. The light beside NOISE shows which.

Each trigger at ADVANCE copies the row to stage 1, stage 1 to stage 2, stage 2 to stage 3, and stage 3 to a hidden fourth stage that feeds MIX.

The row is read as a number from 0 to 63, in which bits 0 to 5 count for 1, 2, 4, 8, 16, and 32 steps. A step is normally one semitone.

## Outputs

| Output | Voltage |
|---|---|
| **STAGE 1**, **2**, **3** | Chromatic, 0 to 5.25 V. Each has a trimmer that multiplies it by 0 to 2. Stages 2 and 3 repeat stage 1 one and two advances later. |
| **DIATONIC** | The same bits as stage 1, mapped to a major or natural minor scale. Bits 0 to 2 choose the note, and bits 3, 4, and 5 add 1, 2, and 4 octaves. The range is 0 to 8 V. |
| **MIX** | The bits of the hidden fourth stage, each with its own level. Three advances behind stage 1. |

## Controls

| Control | Function |
|---|---|
| **SPAN** knob | Size of a step, from a quarter of a semitone to 2 semitones. Default 1. |
| **SPAN** jack | Replaces the knob. 0.83 V is one semitone and 1.67 V is two. |
| **SENSE** | Threshold for NOISE, −10 to 10 V. Default 0. Raising it gives fewer 1s and lower notes. |
| **VC SENSE** | Replaces the SENSE knob. |
| **OCT**, **FINE** | Root of all the outputs: whole octaves from −4 to 4, plus up to an octave either way. |
| **ROOT** jack | Replaces both knobs. Limited to ±5 V. |
| **MODE** | Lit: 1/f mode. |
| **MAJ-MIN** | Scale of the DIATONIC output. Lit: major. Off (default): natural minor. |
| **BIT 3 ON**, **BIT 4 ON**, **BIT 5 ON** | Switch the three highest bits on and off for all outputs. Turning them off narrows the range. All on by default. |
| **BIT MIXER** | Level of each bit in the MIX output, 0 to 2. Default 1, which matches the other stages. |

The gate jacks beside the buttons override them. When you unplug a gate, the button keeps the gate's last state.

## 1/f mode

With MODE off, ADVANCE copies all the bits at once. With MODE lit, the lowest bit is copied on every ADVANCE and higher bits progressively less often, so the melody moves mostly in small steps. With white noise at the input, the average interval in the chromatic outputs drops from 16 semitones to 3.

<!-- bugs
## Bugs

- **Bit 2 is dead in 1/f mode.** It never changes, so the **BIT 2** knob has no effect on the melody and DIATONIC uses only four of its eight scale degrees. The only way to get them all is to turn MODE off.
-->

## Gotchas

- **Gate inputs need more than 5 V.** A 5 V gate counts as off.
- **DIATONIC is in tune only with SPAN at its default.** SPAN stretches the scale.
- **The melody isn't saved.** The bits and stages are empty when you open a patch.
- **Every input is mono.**

[Infinite Melody in the VCV Library](https://library.vcvrack.com/NYSTHI/InfiniteMelody)
