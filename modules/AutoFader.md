# AutoFader

**Tags:** [Mixer](../TAGS.md#mixer), [Voltage-controlled amplifier](../TAGS.md#voltage-controlled-amplifier)

AutoFader fades eight channels in or out together at the press of a button or on a trigger, with separate times for the fade in and the fade out. With **XFADING** on, the channels work in pairs, and each fade makes the two signals of a pair swap places.

![AutoFader panel](images/AutoFader.png)

*XFADING is on. The fade in takes 2 seconds and the fade out takes 5. A fade in is about halfway through.*

## Basic use

1. Patch signals to the inputs (light jacks) of channels **1** to **8** and take them from the outputs beside them.
2. Set the two times by dragging the numbers up or down.
3. Press **FADE IN**. The outputs are silent until you do.

## Controls

| Control | Function |
|---|---|
| **FADE STATUS** | Brightens as the level rises. |
| **FADE IN** | Fades in from the current level. |
| **FADE OUT** | Fades out from the current level. |
| **FADE EXP** | Changes the shape of the fades. See *Fade shapes*. Off by default. |
| **XFADING** | Switches from fading to crossfading. Off by default. |
| **FADE IN TIME**, **FADE OUT TIME** (numbers) | Time for a complete fade, 0.004 to 100 seconds. Default 1 second. Drag to change. Dragging a digit farther to the left changes the time faster. |
| **FADE IN TIME**, **FADE OUT TIME** (jacks) | CV for the time. Replaces the number. |
| **FADE IN TIME**, **FADE OUT TIME** (knobs) | CV amount. See *Times by voltage*. |

The two fades, FADE EXP, and XFADING each have a row of jacks:

| Column | Function |
|---|---|
| **TRIG** | Trigger input, the same as pressing the button. |
| **TAP** | The button. |
| **OUT** | Sends a trigger when the button is pressed or a trigger arrives. |
| **EOFade** | Sends a trigger when the fade finishes. FADE IN and FADE OUT only. |

## Fade shapes

<!-- graph: fader -->
<!-- fold -->
| Time elapsed in a fade in | Level | Level with FADE EXP |
|---|---|---|
| ¼ | 25% | 6% |
| ½ | 50% | 25% |
| ¾ | 75% | 56% |

A fade out follows the same curve in reverse.

If you reverse a fade halfway, it carries on from the current level and takes only the time needed for the rest.

## Crossfading

The pairs are 1 and 2, 3 and 4, 5 and 6, and 7 and 8. This is what the first pair does:

| | Output 1 | Output 2 |
|---|---|---|
| After FADE OUT, or in a new module | Input 1 | Input 2 |
| After FADE IN | Input 2 | Input 1 |

For a simple crossfade between two signals, patch them to inputs 1 and 2 and use only output 1.

## Times by voltage

A cable in a time jack replaces the time you dragged. The time depends on the voltage and the knob:

| Knob | 1 V | 10 V |
|---|---|---|
| 0.01 (default) | 0.1 s | 1 s |
| 0.1 | 1 s | 10 s |
| 1 | 10 s | 100 s |

Voltages at or below 0 V give the shortest time, 0.004 seconds. When you unplug the cable, the last time stays.

<!-- bugs
## Bugs

- **With FADE EXP on, changing direction partway makes the level jump.** Pressing FADE OUT when the level is at 25% drops it at once to 6%, which clicks. Pressing FADE IN again during a fade in does the same. Let fades finish, or turn FADE EXP off.
-->

## Gotchas

- **The time knobs do nothing without a cable in the jack.**
- **A change of time takes effect at the next fade**, not during the current one.
- **Trigger inputs must return to 0 V before they respond again.** A gate that rests slightly above 0 V works only once.
- **Only the first channel of a polyphonic cable is used.**
- **The level isn't saved.** A reopened patch is silent until something triggers FADE IN, or back to its starting positions if XFADING is on. Patch a trigger that fires when the patch starts.

[AutoFader in the VCV Library](https://library.vcvrack.com/NYSTHI/AutoFader)
