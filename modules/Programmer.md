# Programmer

**Tags:** [Controller](../TAGS.md#controller), [Hardware clone](../TAGS.md#hardware-clone), [Polyphonic](../TAGS.md#polyphonic), [Sequencer](../TAGS.md#sequencer)

Programmer is a 16-stage sequencer and preset bank based on the 16-step CGS Serge programmer. Each *stage* is a column of four knobs, A to D, and one stage is active at a time. Its knobs set the voltages at the four outputs.

Clocks step through the stages forward or backward, and you can go straight to any stage with its button, a trigger, or a voltage. [Nudger](Nudger.md) is an expander for it.

![Programmer panel](images/Programmer.png)

*A melody on the first eight stages: row A holds notes, row B a second pattern, and stage 3 plays four repetitions. The red light under stage 9 stops the sequence from going past stage 8. The range is 0–2 V and the scale is Major.*

## Basic use

1. Patch a clock to **>**, and patch the **A** to **D** and **TRIG** outputs on the right.
2. For notes, right-click and choose **From 0V to 2V** under **Voltage mode**, and a scale under **Preset scales**. Each knob then covers two octaves of that scale. Both settings apply to all four rows.
3. Set the voltages with the knobs.

To play fewer than 16 stages, see [Shorter sequences](#shorter-sequences).

## Controls

Each stage, from top to bottom:

| Control | Function |
|---|---|
| **1**–**9** knob | Repetitions: how many triggers TRIG sends while the stage plays. The default is 1. |
| Green button | Lit (default): the stage sends triggers. Off: the stage sends its voltages but no triggers. |
| Orange jack | A trigger here goes straight to this stage. |
| Red jack | Sends one trigger when this stage starts. |
| **A**, **B**, **C**, **D** | The stage's four voltages. |
| Two small lights | What a clock does when it reaches this stage. See below. |
| Blue button | Goes straight to this stage. |

On the right:

| Jack | Function |
|---|---|
| **ADDR** | Chooses the stage by voltage. |
| **>** | Clock: moves to the next stage. After 16 comes 1. |
| **<** | Clock: moves to the previous stage. |
| **A**, **B**, **C**, **D** | The current stage's voltages. |
| **TRIG** | Trigger at each new stage, including repetitions. |
| **PUSH** | 10 V while you hold a blue button, or while a gate is held at an orange jack. A clock doesn't affect it. |

## Shorter sequences

The two small lights under each stage are buttons. The *right* one controls what happens when **>** reaches the stage, and the *left* one what happens when **<** does. Click to change the color:

| Color | Meaning |
|---|---|
| Green | The stage plays. |
| Red | Stop. The sequence can't enter this stage and stays on the one before it. |
| Gray | Skip. |

For an eight-step loop, make the right-hand lights of stages 9 to 16 gray. To play eight steps once and stop, make the right-hand light of stage 9 red. A trigger at stage 1's orange jack plays the sequence again.

## Repetitions

A stage set to 4 divides one clock period into four evenly spaced triggers. Only the main TRIG output repeats; the stage's own red jack fires once.

Programmer measures the clock to time the repetitions, so the first three beats after the clock starts aren't divided correctly. After a tempo change, it takes two or three beats to adjust.

## Choosing stages by voltage

With a cable at **ADDR**, the voltage decides the stage, one semitone (1/12 V) per stage: 0 V is stage 1, 1/12 V is stage 2, and 15/12 V is stage 16. Higher voltages start over from stage 1. Clocks, orange jacks, and buttons have no effect while ADDR is patched, unless you use the menu option described below.

Because there are 16 stages and 12 notes in an octave, the same note in the next octave selects a different stage.

## Menu

| Item | Function |
|---|---|
| **Preset scales** | Quantizer for all four outputs. It rounds *down* to the next lower note of the scale. The root is always C. |
| **Voltage mode** | What the A–D knobs cover: 0 to 10 V (default), ±5 V, 0 to 5 V, ±2.5 V, 0 to 2 V, ±1 V, or 0 to 1 V. |
| **ADDR: pulse out when stage change** | On by default. Off: moving by ADDR sends no triggers. |
| **Use PULSE > and/or PULSE < signals to sample incoming ADDR CV** | ADDR is read only when a clock arrives at **>** or **<**, instead of all the time. |
| **Channel A, TRIG and PUSH are poly 4 channel** | Output A carries A, B, C, and D as four polyphonic channels. TRIG and PUSH send four identical channels. The B, C, and D outputs still work normally. |
| **Copy TRACK** | Copies a row of knobs to another row. Tracks 1 to 4 are rows A to D. |
| **Nudge Forward** | Moves a row's values one stage to the right. Stage 16's value goes to stage 1. |
| **Nudge Backward** | Moves them one stage to the left. |

### Scales

Numbers are semitones above C. [SQUONK](SQUONK.md) and [TheCage](TheCage.md) use the same scales.

| Scale | Notes |
|---|---|
| AEOLIAN, DIATONIC MINOR, MINOR | 0 2 3 5 7 8 10 |
| BLUES | 0 3 5 6 7 10 |
| CHROMATIC | all 12 |
| DORIAN | 0 2 3 5 7 9 10 |
| HARMONIC MINOR | 0 2 3 5 7 8 11 |
| INDIAN | 0 1 4 5 8 10 |
| LOCRIAN | 0 1 3 5 6 8 10 |
| LYDIAN | 0 2 4 6 7 9 10 |
| MAJOR | 0 2 4 5 7 9 11 |
| MELODIC MINOR | 0 2 3 5 7 8 9 10 11 |
| MIXOLYDIAN | 0 2 4 5 7 9 10 |
| NATURAL MINOR | 0 2 3 5 7 8 10 11 |
| NEAPOLITAN MINOR | 0 2 4 5 8 9 10 |
| PENTATONIC | 0 2 4 7 9 |
| PHRYGIAN | 0 1 3 5 7 8 10 |
| TURKISH | 0 1 3 5 7 10 11 |

<!-- bugs
## Bugs

- **ADDR picks one stage too low at some exact semitones.** 5, 7, 10, 14, and 17 semitones give stages 5, 7, 10, 14, and 1 instead of 6, 8, 11, 15, and 2. Add about 0.03 V to the ADDR signal, for example with [Scale and Offset](ScaleOffset.md).
- **Some scales have wrong notes.** NATURAL MINOR has an extra note, 11; use MINOR instead. LYDIAN has 10 where a Lydian scale has 11, and NEAPOLITAN MINOR has a major third.
-->

## Gotchas

- **A gate held at an orange jack blocks the clock** until it ends. If several are held, the lowest-numbered stage wins. Use short triggers if the clock should keep running.
- **Copy and Nudge turn the real knobs**, so they overwrite what was there.
- **A patch always opens on stage 1**, not on the stage where you saved it.

[Programmer in the VCV Library](https://library.vcvrack.com/NYSTHI/Programmer)
