# µSEQUENCER1

**Tags:** [Clock generator](../TAGS.md#clock-generator), [Sequencer](../TAGS.md#sequencer)

µSEQUENCER1 is a 2 HP, 16-step sequencer with an internal clock. Each step is a sixteenth note with one voltage knob, and sends a trigger and a gate.

![µSEQUENCER1 panel](images/SQ1.png)

*An eight-step sequence, stopped on step 1. The yellow light shows the current step and the red light the last one.*

## Basic use

1. Turn **GATE LEN** down to about a tenth of the way up. At its default setting, the gate never closes.
2. Press **START**.
3. Set the voltages with the **STAGES** knobs. With **OFFSET** at 0, a knob at its center gives 0 V.

## Controls

| Control | Function |
|---|---|
| **START (STOP)** (button and jack) | Starts, or stops where it is. |
| **RESET** (button) | Goes back to the beginning. See below. |
| **RESET** (jack) | An *output*: sends a trigger at each reset. |
| **CLK** | Speed, 0.25 to 8 beats per second (15 to 480 BPM). There are four steps per beat. The default, 2, is 120 BPM. |
| **CLK OUT** | A trigger on each beat. |
| **CLK IN** | External clock. Each trigger moves one step. |
| **SYNC** | A trigger here resets the sequence. |
| **GATE LEN** (knob and jack) | Gate length. 1 V at the jack adds 20%. |
| **NUM STEPS** (knob and jack) | Number of steps, 1 to 16. 1 V at the jack adds about three steps. |
| **STAGES** | Voltage for each step. The left column is steps 1 to 8 and the right column 9 to 16. |
| **OFFSET** (knob and jack) | Raises all the steps. 1 V at the jack adds 0.2 V. |
| **STAGE SELECT** (button) | While stopped, moves one step and plays it. |
| **STAGE SELECT** (jack) | While stopped, selects the step: 0 V is step 1, and 5 V is step 16. |
| **PULSE** | Trigger at each step. |
| **GATE** | Gate at each step. |
| **CV** | The step's voltage. |
| **LAST OUT** | Trigger each time the sequence wraps around or changes direction. |

## Output voltage

Each STAGES knob goes from 0 to 10. µSEQUENCER1 adds OFFSET, limits the result to 10, and subtracts 5 V, so the output covers −5 to +5 V. The octave setting in the menu is added after that. The output isn't quantized.

## Clock and gate length

With an external clock, GATE LEN is a percentage of a step: at 50%, the gate is high for half of each step. µSEQUENCER1 also turns its CLK knob to match the incoming tempo.

With the internal clock, GATE LEN is a percentage of a *beat*, which is four steps. At 12%, the gate is high for about half of each step, and at 25% or more it never closes.

## Menu

- **OCTAVE + 1**, **OCTAVE − 1:** shifts the output by an octave, up to five either way.
- **NORMAL:** plays from step 1 to the last step and starts over.
- **REVERSE:** plays downward. <!-- bugs: See Bugs. -->
- **PENDULUM 1:** up and down, playing the end steps once.
- **PENDULUM 2:** up and down. The end steps last twice as long.
- **RANDOM:** any step up to NUM STEPS. The same step can come up twice in a row, and LAST OUT never fires.

<!-- bugs
## Bugs

- **The gate starts out stuck on.** In a new module, or when a patch opens with µSEQUENCER1 stopped, GATE is at 10 V until the sequence first moves. Press STAGE SELECT once to clear it.
- **REVERSE plays from step 16 down to NUM STEPS.** With NUM STEPS at 16 it stays on step 16. Set it to 1 to play all 16 steps backward, or to 9 to play 16 down to 9.
- **CLK OUT stops if you patch CLK IN after the internal clock has been running.** Press RESET to restart it.
- **PENDULUM 1 with NUM STEPS at 1 plays a wrong voltage.** Use NORMAL for a one-step sequence.
- **Stopping with GATE LEN at 100% leaves the gate on.** Set it lower than 100%.
-->

## Gotchas

- **The first step played after START is step 2.** Step 1's voltage is at the output from the beginning, but its trigger and gate come only when the sequence comes around again. To begin on step 1, press STAGE SELECT while stopped until the last step is lit, then START.
- **RESET while running jumps to the last step**, which plays at once. Step 1 follows. In the pendulum modes the sequence then runs downward from the last step. While stopped, RESET goes to step 1.
- **START doesn't reset.** It continues from where the sequence stopped.
- **The current step isn't saved.** A patch opens on step 1, running if it was running.
- **Trigger inputs must return to 0 V** before they respond again, and all the inputs are mono.

[µSEQUENCER1 in the VCV Library](https://library.vcvrack.com/NYSTHI/SQ1)
