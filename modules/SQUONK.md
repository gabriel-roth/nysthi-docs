# SQUONK sequencer

**Tags:** [Sequencer](../TAGS.md#sequencer), [Switch](../TAGS.md#switch)

SQUONK is a 12-stage sequencer with five voltages per stage, loosely inspired by the Serge TKB. Each row is a *stage*, and one stage is active at a time. Its five knobs, A to E, set the voltages at the five main outputs.

Every stage also has its own trigger output, gate output, and signal switch. A clock can step through the stages, or you can select them directly with buttons, triggers, or a voltage. [Programmer](Programmer.md) is a similar module with 16 stages.

![SQUONK sequencer panel](images/SQUONK.png)

*An eight-step sequence. Row 9's red MODE light marks the end, row 5 (purple) is a rest, and rows 3 and 6 play four and two repetitions.*

## Basic use

1. Patch a clock to **CLK**. The main outputs are **OUTS A** to **E** and **TRIG** (the red jack in the same row).
2. Press **START**. Without it, the clock does nothing.
3. Set the voltages with the knobs. To quantize them, choose a scale in the menu.
4. For a shorter sequence, click **MODE** on the row after the last one you want until it turns red.

## Controls

Each row, from left to right:

| Control | Function |
|---|---|
| **TRIG IN** | Goes straight to this stage. |
| **STAGE** | Goes straight to this stage. Lit when active. |
| **x5** | Multiplies the row's five voltages by 5. |
| **A**, **B**, **C** | 0 to 2 V, or 0 to 10 V with x5. |
| **D**, **E** | −1 to +1 V, or −5 to +5 V with x5. |
| **MODE** | What the stage does. See below. |
| **REP** | Repetitions, 1 to 8: the number of triggers sent during the stage. |
| **TRIG OUT** | The stage's own trigger, including repetitions. |
| **GATE** | 10 V while the stage is active. |
| **BRIDGE** (two jacks) | The left jack's signal passes to the right jack while the stage is active. At other times the output is 0 V. |
| **OVER A** | Replaces this row's A knob with an incoming voltage. x5 and the scale don't apply to it. |

Along the bottom:

| Control | Function |
|---|---|
| **SEL** (knob and jack) | Chooses the stage. The jack takes one semitone per stage and starts over each octave, so the 12 notes of an octave select the 12 stages. |
| **OUTS A** to **E** | The current stage's voltages. |
| **CHAIN A** to **E**, **CHAIN TRIG** | While SQUONK is stopped, signals here replace the main outputs. Use them to chain one SQUONK after another. |
| **ROT** | Moves the MODE column down by this many rows (up, if negative) on *every* clock. |
| **ROT-CV** (knob and jack) | Voltage control of ROT. With the knob at 0.1, 10 V moves one row. |
| **LAST** | Trigger each time the sequence wraps around. |
| **TRIG** | Trigger for each stage, including repetitions. |
| **RND** | Picks a random stage at each clock instead of the next one. |
| **CLK** (two jacks) | Clock input, and a copy of it. The copy runs even when SQUONK is stopped. |
| **START**, **STOP** | Starts and stops the sequence where it is. |
| **RESET** | Goes to the end of the sequence, so that the next clock plays stage 1. |
| **UP** | Reverses direction. The normal direction is down the panel. |
| **RND ALL** | Randomizes knobs. See below. |

## Stage modes

Click **MODE** to step through these:

| Color | Meaning |
|---|---|
| Yellow | Normal: voltages and triggers. |
| Blue | Voltages only, no triggers. |
| Red | End marker. The sequence turns back to the start *before* playing this row. |
| Off | Skip. |
| Purple | Rest: no triggers, and the outputs keep the previous stage's voltages. |

## Randomizing

The **RND ALL** button works only with Shift held down. A trigger at its jack works without Shift. Rack's own Randomize command does the same thing.

The menu decides what changes and by how much. At first only columns A and B change, by any amount. With **RANDOMIZE 10%**, a knob moves by at most a tenth of its range from its current position.

## Menu

| Item | Function |
|---|---|
| **Preset scales** | Quantizer for all five columns. It rounds down to the next lower note. The notes in each scale are listed under [Programmer](Programmer.md#scales). |
| **RANDOMIZE FULL**, **20%**, **10%**, **5%** | The most a knob can move. |
| **RANDOMIZE CV LINE A** to **E**, **REP(etitions)**, **DIRECTION**, **x5 multiplier**, **MODE** | Which controls are included. |

<!-- bugs
## Bugs

- **Some scales have wrong notes.** See [Programmer](Programmer.md#bugs).
-->

## Gotchas

- **The first three clocks send no triggers.** SQUONK uses them to measure the tempo. The stages do move.
- **ROT keeps going.** It isn't a fixed offset. At 1, the MODE pattern moves one row at every step until you turn ROT back to 0. If all the rows have the same mode, you won't see any effect.
- **A cable at the SEL jack holds the sequence on one stage.** The clock still sends triggers, but the sequence doesn't advance.
- **A patch opens on stage 1**, whatever stage was playing when you saved it.
- **The BRIDGE and OVER A jacks are mono.**
- **TRIG IN responds to any voltage other than 0**, however small, including negative voltages. It then ignores everything until the voltage is exactly 0 again. An LFO won't work, and noise or a small offset can trigger it. Pass the signal through a comparator or a trigger generator first.
- **A gate held at RND ALL keeps randomizing**, about 190 times a second. Use a short trigger.
- **BRIDGE makes audio rough.** It updates only 3,000 times a second at a 48 kHz sample rate. Use it for CV and gates, or use [TheCage](TheCage.md), which passes audio cleanly.

[SQUONK sequencer in the VCV Library](https://library.vcvrack.com/NYSTHI/SQUONK)
