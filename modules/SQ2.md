# µSEQUENCER2

**Tags:** [Clock generator](../TAGS.md#clock-generator), [Sequencer](../TAGS.md#sequencer)

µSEQUENCER2 is a step-entry sequencer in the style of the Roland MC-4. You enter a sequence as a list of *stages*, each with a note, a second voltage (CV2), a gate length, and a duration. Because each stage has its own duration, rhythms aren't tied to a grid.

You can store sequences as *patterns* and play them one after another.

![µSEQUENCER2 panel](images/SQ2.png)

*A four-stage sequence, stopped. The NOTE, CV2, GATE, and LENGTH fields are a workspace for entering the next stage.*

## Basic use

1. Drag up or down on **NOTE**, **CV2**, **GATE**, and **LENGTH** to set up a stage. For a rest, choose the note REST, which is below the lowest note.
2. Right-click and choose **ADD STAGE**. NUM STAGES goes up by one.
3. Repeat for the other stages.
4. Press **START**.

To change a stage, stop the sequence and drag **CURR STAGE** to its number. µSEQUENCER2 plays it and loads its values. Any change you make is then stored in that stage right away.

## Controls

| Control | Function |
|---|---|
| **START (STOP)** (button and jack) | Starts, or stops where it is. |
| **RESET** (button) | Goes back to stage 1. If the sequence is running, stage 1 plays at once. |
| **RESET** (jack) | An *output*: sends a trigger at each reset. |
| **CLK** | Speed, 0.25 to 8 quarter notes per second (15 to 480 BPM). The default, 2, is 120 BPM. |
| **CLK OUT** | A trigger on each quarter note. <!-- bugs: See Bugs. --> |
| **CLK IN** | Sets the tempo from an external clock, one trigger per quarter note. |
| **SYNC** | A trigger here does the same as the RESET button. |
| **NUM STAGES** | How many stages the sequence has. Display only. |
| **CURR STAGE** | The stage being edited or played. |
| **NOTE** | REST, or C-1 to D#20. C4 is 0 V. |
| **CV2** | 0 to 9.99 V. |
| **GATE** | Gate length as a percentage of the stage, in steps of one eighth. At 100% the gate runs into the next stage without closing. |
| **LENGTH** | Duration, from 1/384 to 4/1. The list includes triplet values such as 1/12 and 1/24. |
| **PATTERN SEQ** | On: plays the stored patterns in order. |
| **NUM PATTERNS** | How many patterns are stored. Display only. |
| **CURR PATTERN** | The pattern that the menu commands act on. |
| **TRIG** | Trigger at each stage, except rests. |
| **GATE** (jack) | Gate at each stage, except rests. |
| **CV1** | The note, at 1 V/octave. |
| **CV2** (jack) | The stage's CV2. |
| **EOP** | Meant to fire at the end of each pattern. <!-- bugs: See Bugs. --> |

Where you grab a field sets how fast it changes: large jumps from the left third, normal steps from the middle, and fine steps from the right third. Right-click a field to return it to its starting value.

## Patterns

1. Program a sequence and choose **ADD PATTERN**. It is stored as pattern 1.
2. Change the sequence, or enter a new one, and choose **ADD PATTERN** again.
3. Turn on **PATTERN SEQ** and press **START**. The patterns play in order and repeat.

You need at least two patterns. Playing patterns replaces the sequence you were working on, so store it as a pattern first.

To edit a stored pattern, turn PATTERN SEQ off, choose it with **CURR PATTERN**, and choose **LOAD PATTERN TO SEQUENCE**. Make your changes, then choose **UPDATE CURR PATTERN FROM SEQUENCE**.

## Menu

| Item | Function |
|---|---|
| **SHOW RUNNING STAGE** | On by default. The display follows the sequence as it plays. |
| **CONTINUOUS EDIT** | On by default. While µSEQUENCER2 is stopped, changes are stored in the current stage right away. Off: they are stored only when you choose **UPDATE CURR STAGE FROM SCREEN**. |
| **TRANSPOSE +12**, **+1**, **−1**, **−12** | Moves every note in the sequence by that many semitones. |
| **TRANSPOSE PATTERN** | Transposes the sequence on screen, not the stored pattern. Don't use it: see *Gotchas*. |
| **COPY**, **PASTE SEQUENCE** | Copies the sequence, also from one µSEQUENCER2 to another. |
| **CUT SEQUENCE**, **DELETE SEQUENCE**, **DELETE ALL PATTERNS** | Hold Option while choosing these to erase. |
| **COPY**, **CUT**, **PASTE**, **DELETE CURR PATTERN** | Work on the pattern shown in CURR PATTERN. |
| **ADD STAGE** | Adds the values on screen as a new last stage. |
| **INSERT STAGE** | Adds them before the current stage. |
| **LOAD CURR STAGE TO SCREEN**, **DELETE STAGE** | Work on the current stage. |
| **ADD PATTERN**, **INSERT PATTERN** | Stores the sequence as the last pattern, or before the current one. |

## Keyboard

With the mouse over the module and the sequence stopped:

| Key | Function |
|---|---|
| **N**, **D**, **G**, **C** | Chooses the field to edit: note, duration, gate, CV2. |
| Keypad digits | Types a value into that field. |
| Keypad **+**, **−** | Raises or lowers it. |
| Keypad **.** | Returns it to a default. |
| **R** | Rest. |
| Keypad **Enter** | Add the stage. |
| **Return** | Update the current stage. |
| **I** | Insert the stage. |
| **Page Up**, **Page Down** | Next or previous stage. Both wrap around. |
| **Esc** | Reload the current stage. |
| Option-**A** | Add the sequence as a pattern. |

Option-**P** deletes every stage.

<!-- bugs
## Bugs

- **EOP never fires.** If you don't need CV2 for anything else, you can use it as a marker: set it to 9.99 on a pattern's first stage and to 0 on the others.
- **CLK OUT runs at the wrong speed** unless Rack's sample rate is 44.1 kHz. At 48 kHz, it is about 9% too fast, and at 96 kHz, it runs at more than twice the correct speed. The sequence itself keeps time. Clock other modules from the same source as µSEQUENCER2 instead.
- **Initialize doesn't erase anything.** The counters show 0, but the stages and patterns are still there and still play. Use DELETE SEQUENCE and DELETE ALL PATTERNS with Option held.
- **The START/STOP output listed in the menu's legend doesn't exist.**
-->

## Gotchas

- **TRANSPOSE PATTERN can crash Rack.** It changes the sequence on screen, not the stored pattern, and it crashes when the pattern has more stages than the sequence. Load the pattern, use the ordinary TRANSPOSE, then update the pattern.
- **An external clock sets the tempo but not the position.** µSEQUENCER2 measures the clock and then plays on its own timer, so it keeps going when the clock stops and slowly drifts out of sync. Send a trigger to SYNC every bar or so to realign it. It needs about three clocks to find the tempo.
- **Rests send 0 V.** CV1 and CV2 both drop to 0 during a rest, so a note with a long release jumps to C4.
- **Changes made while the sequence is playing aren't stored.** Stop it first.
- **Notes at the end of the range stay put when you transpose**, which changes the melody.
- **Copied sequences are lost when you quit Rack.**
- **The START/STOP output listed in the menu's legend doesn't exist.**
- **RESET doesn't return to the first pattern.** With PATTERN SEQ on, it restarts the pattern that is playing.

[µSEQUENCER2 in the VCV Library](https://library.vcvrack.com/NYSTHI/SQ2)
