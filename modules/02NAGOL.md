# 02NAGOL UN-logger

**Tags:** [Utility](../TAGS.md#utility)

02NAGOL plays back a CSV file made by [LOGAN20](LOGAN20.md), or any file in the same format, as up to 20 voltages. It follows the times in the file at a variable speed, moves one row per trigger, or selects rows by voltage. It only reads files and never writes them.

![02NAGOL UN-logger panel](images/02NAGOL.png)

*Stopped, with ONESHOT on and the speed set to 2. The first four outputs have titles.*

## Basic use

1. Choose **OPEN a LOGAN CSV** from the menu. The titles appear beside the outputs, and the first row's voltages are sent right away.
2. Press **START**. The file loops until you press **STOP-CONTINUE**.

## Controls

| Control | Function |
|---|---|
| **ONESHOT** | Stops at the last row and holds it, instead of looping. |
| **START** | Plays from the first row. |
| **STOP-CONTINUE** | Stops, holding the current voltages. Press it again to continue. |
| **RELOAD** | Reads the file again, along with its titles. |
| Time display | Position in the file. |
| **TIME RATE**, red display | Playback speed: 1 is the original speed and 2 is twice as fast. Drag to change it, from 0.01 to 999.99. |
| **TIME RATE**, green display | The speed after CV. |
| **TIME RATE** jack and knob | CV for the speed. With the knob fully up, 5 V adds 1 to the speed and −5 V subtracts 1. In the center, it takes 10 V. |
| **CV ADDR** | Selects a row by voltage. See below. |
| **TRIG TO NEXT** | When patched, each trigger moves to the next row, and the times in the file are ignored. |
| **LOG VALUES** 1–20 | The outputs, with their titles. |

START, STOP-CONTINUE, and RELOAD also have trigger inputs.

**TRIG TO NEXT** works only during playback, so press START first. The first trigger sends row 1, and the next one moves to row 2.

**CV ADDR** divides 0–10 V evenly among the rows, and works whether or not the file is playing. Negative voltages work like positive ones. Playback resumes when you unpatch it.

## File format

The first line holds the titles and is never played. Each row after it holds a sample count, which isn't used, a time in milliseconds, and up to 20 voltages. Extra columns are ignored.

```
ticks,msecs,kick env,filter LFO
0,10,5,-1.2
0,250,0,0.8
```

Empty cells and text play as 0 V. If a row ends early, the remaining outputs keep their previous voltages. Voltages aren't limited, so check a file made elsewhere before you play it.

The length of a loop is the time in the last row. The voltages change in steps, with no interpolation between rows.

The patch saves the location of the file, not its contents. When you reopen the patch, the file is read again from the same place, and playback is stopped.

## Menu

| Item | Function |
|---|---|
| **OPEN a LOGAN CSV** | Chooses the file. |
| **LOGGING IMPORT SEPARATOR** | The character between columns. It must match the file, or all outputs stay at 0 V. |

<!-- bugs
## Bugs

- **CV ADDR ignores a move to the next row up.** A slowly rising voltage skips every second row, and stepping up one row at a time doesn't always change the output. Falling voltages and larger jumps work. To step through every row, use TRIG TO NEXT.
- **Files with very short times between rows play too slowly.** A log made on every sample takes roughly 40% longer than the original, and one made every 10 samples takes about 3% longer. Log every 100 samples or more, or raise TIME RATE to compensate.
-->

## Gotchas

- **START and STOP-CONTINUE respond to any voltage above 0 V and must return to 0 V before they respond again.** TRIG TO NEXT also needs to return to 0 V. A signal with a small offset can trigger them by accident or block them.
- **RELOAD replaces any titles you've typed with the ones in the file.**

[02NAGOL UN-logger in the VCV Library](https://library.vcvrack.com/NYSTHI/02NAGOL)
