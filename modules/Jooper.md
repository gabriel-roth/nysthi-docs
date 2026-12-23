# Jooper 8 channel

**Tags:** [Mixer](../TAGS.md#mixer), [Multiple](../TAGS.md#multiple), [Polyphonic](../TAGS.md#polyphonic), [Switch](../TAGS.md#switch)

Jooper is a bank of eight signal routers with preset memory. Each of its eight **lines** has four inputs and four outputs, both labeled A to D, and you choose which inputs go to which outputs. The lines are independent and never mix with each other.

A **scene** stores the inputs and outputs selected on all eight lines, plus the mode. Recalling a scene changes every routing at once. [Janneker](Janneker.md) can trigger **NEXT** to change scenes at the end of each section.

![Jooper 8 channel panel](images/Jooper.png)

*Two scenes are stored, and the second, "chorus," is loaded. The small lights show what's selected: lines 1 and 2 send input B to output A, for example.*

## Selecting inputs and outputs

Each line has two **TAP-TRIG** groups: the left one steps through its inputs, the right one through its outputs. Press the button or send a trigger to move to the next selection. The red jack in each group sends a trigger whenever the selection moves, which you can use to step another line or another module.

What a step does depends on the **mode**. The MODE button steps through the three modes, and the display below it shows which is active.

| Mode | Each step selects | Result |
|---|---|---|
| **EXCLUSIVE** (default) | One of A, B, C, D, in order | One input goes to one output. |
| **MULTIPLEXER** | The next combination of A to D: none, A, B, A+B, C, A+C, and so on, through all 16 | The selected inputs are summed, and the sum goes to every selected output. |
| **DUAL EXCLUSIVE A-B** | A and C together, or B and D together | Two pairs, for stereo signals. The input selected from A/B goes to output A or B; the input selected from C/D goes to output C or D. |

Changing mode converts the current selections where the new mode can't show them: for example, a MULTIPLEXER line with A and B selected becomes A and C in DUAL EXCLUSIVE.

All signals can be polyphonic. Switching has no fade, so audio can click.

## Controls

| Control | Function |
|---|---|
| **MODE** | Selects the mode. |
| **GLOBAL** (left) | Moves the input selection of all eight lines one step. |
| **GLOBAL** (right) | Moves the output selection of all eight lines one step. |
| **RESET** | Returns every line to its starting selection: A in EXCLUSIVE, A and C in DUAL EXCLUSIVE, and nothing at all in MULTIPLEXER. Option-Shift-click also returns the mode to EXCLUSIVE. |

Each of these except MODE has a trigger input and a trigger output beside it.

### Scenes

Every button has a trigger input beside it that does the same thing.

| Control | Function |
|---|---|
| Text field | Title of the scene. |
| **COUNT** | Number of scenes stored. |
| **CURRENT** | Current scene. Drag to choose another, then press LOAD. |
| **SEL CV** | Chooses and loads a scene by voltage. See below. |
| **LOAD** | Recalls the current scene. |
| **ADD** | Stores the panel as a new scene at the end of the list. |
| **INSERT** | Stores the panel as a new scene before the current one. |
| **UPDATE** | Stores the panel in the current scene. |
| **DEL** | Deletes the current scene. The panel doesn't change. |
| **DEL ALL** | Deletes every scene. |
| **PREV**, **NEXT** | Moves to the previous or next scene and loads it, wrapping around at the ends. |
| **TO FIRST** | Loads scene 1. |

## Selecting scenes by voltage

SEL CV reads a 1 V/octave note: −1 V (C3) selects scene 1, and each semitone up selects the next scene. Lower notes select scene 1, and notes above the last scene select the last scene.

With **USE OLD STYLE CV SELECT (all range)** on, 0–10 V is divided evenly among the scenes instead.

## Menu

| Item | Function |
|---|---|
| **PREV-NEXT SCENE AUTOLOAD** | On by default. When off, PREV and NEXT only change the scene number, and nothing changes until you press LOAD. |
| **USE OLD STYLE CV SELECT (all range)** | See *Selecting scenes by voltage*. |
| **Multiplex EXCLUSIVE mode (no summing)** | In MULTIPLEXER mode, sends A only to A, B only to B, and so on, without summing. A signal passes only if it's selected on both sides. |

## Gotchas

- **Option-clicking RESET does nothing.** Rack scrolls the view when you Option-click, so the module never gets the click. Hold Shift as well.
- **ADD doesn't move to the new scene.** After you add scenes 1 to 3, scene 1 is still current, so UPDATE overwrites scene 1.
- **RESET silences MULTIPLEXER mode**, because it deselects every input and output.
- **PREV and NEXT have no effect while SEL CV is patched.** SEL CV immediately reselects its own scene.
- **MULTIPLEXER sums signals at full level.** Four 5 V signals can reach 20 V.
- **Changes to the panel aren't stored in the scene** until you press UPDATE. Loading any scene discards them.
- **Initialize keeps the scenes.** Use DEL ALL to delete them.

[Jooper 8 channel in the VCV Library](https://library.vcvrack.com/NYSTHI/Jooper)
