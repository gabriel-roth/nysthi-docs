# 4Hands

**Tags:** [Controller](../TAGS.md#controller), [Slew limiter](../TAGS.md#slew-limiter)

4Hands is a bank of 20 programmable voltages with preset memory, for changing many settings in a patch at once. The voltages are in two groups of ten, **A** and **B**, each with its own outputs. Group A changes instantly. Group B can glide, at a rate set for each output with **PORTA** (portamento).

A **scene** stores all 20 voltages and the ten PORTA settings. Step between scenes by hand, select them by voltage, or trigger **NEXT**, for example from [Janneker](Janneker.md).

![4Hands panel](images/4Hands.png)

*Two scenes are stored, and the second, "chorus," is loaded.*

## Basic use

1. Patch outputs to the parameters you want to control.
2. Drag the voltage displays to set the voltages, then press **ADD** to store a scene. Repeat for each scene.
3. Press **NEXT**, **PREV**, or **RESET TO 1**, or trigger them, to move between scenes.

## Voltages

| Control | Function |
|---|---|
| **VOLTAGE** | The voltage, −10 to 10 V. Drag to change it. Hold Option and Shift while dragging to set all ten in the group. |
| **PORTA** (group B) | Glide time, 0 to 1.00. Drag to change it. Hold Option and Shift while dragging to set all ten. |
| **IN** | With ENABLE INs on, the incoming voltage replaces the stored one. See *Capturing voltages*. |
| **OUT** | The voltage, after any glide. |
| **ENABLE INs** | Turns the IN jacks on or off. |
| **RANDOM** | Sets all 20 voltages to random values from −10 to 10 V, and all ten PORTA settings to random values too. |
| **RESET** | Sets all voltages and PORTA settings to 0. Scenes aren't affected. |
| **PORTA GLOBAL** | Scales every PORTA setting. At maximum (the default) they're used as set, and at 0 there is no glide. |
| **CV** and its small knob | Adds to PORTA GLOBAL. At the small knob's default setting, 10 V covers the full range. |

## Glide times

These times are for a 10 V change. Smaller changes take less time: a 1 V change at 0.50 takes about 0.1 seconds.

<!-- graph: hands -->
<!-- fold -->
| PORTA | Time to go 90% of the way | With *Use Old Portamento Scaling* |
|---|---|---|
| 0.10 | 0.01 s | none |
| 0.20 | 0.03 s | none |
| 0.30 | 0.08 s | almost none |
| 0.50 | 0.8 s | 0.1 s |
| 0.70 | 7 s | 2 s |
| 0.80 | 21 s | 11 s |
| 0.90 | 1 min | 55 s |
| 1.00 | More than 2 min | More than 2 min |

## Capturing voltages

With ENABLE INs on, each patched IN jack overwrites its stored voltage continuously. When you unplug the cable or turn ENABLE INs off, the last voltage stays, and you can store it in a scene.

IN voltages aren't limited to ±10 V, and only the first channel of a polyphonic cable is used.

## Scenes

Where a button has a jack beside it, a trigger there does the same thing.

| Control | Function |
|---|---|
| Text field | Title of the scene. |
| **CURRENT** | Current scene. Drag to choose another, then press LOAD. |
| **COUNT** | Number of scenes stored. |
| **LOAD** | Recalls the current scene. |
| **ADD** | Stores the panel as a new scene at the end of the list. |
| **INSERT** | Stores the panel as a new scene before the current one. |
| **SAVE** | Stores the panel in the current scene. |
| **DELETE** | Deletes the current scene. The panel doesn't change. |
| **DEL ALL** | Deletes every scene. Works only while you hold Option and Shift. See *Gotchas*. |
| **PREV**, **NEXT** | Loads the previous or next scene, wrapping around at the ends. |
| **RESET TO 1** | Loads scene 1. |
| **SEL CV** | Chooses and loads a scene by voltage. 0–10 V is divided evenly among the scenes. |

## Menu

**Use Old Portamento Scaling** switches PORTA to an older curve, which leaves the bottom third of the range with almost no effect.

<!-- bugs
## Bugs

- **ENABLE INs may not turn off.** On a newly added 4Hands, this button can start on or off, and can be stuck on. If it's stuck, save the patch and reopen it. After that it works normally.
-->

## Gotchas

- **Option alone doesn't work.** Rack scrolls the view when you Option-click, so the module never gets the click. Hold Shift as well.
- **ADD doesn't move to the new scene.** After you add scenes 1 to 3, scene 1 is still current, so SAVE overwrites scene 1.
- **Loading a scene doesn't override patched inputs.** While ENABLE INs is on, any voltage with a cable in its IN jack keeps following that cable.
- **PREV and NEXT have no effect while SEL CV is patched.** SEL CV immediately reselects its own scene.
- **SEL CV works differently from Jooper's.** Jooper counts semitones from −1 V by default. To drive both from one voltage, turn on *USE OLD STYLE CV SELECT* in Jooper.
- **Initialize keeps the scenes.** Only the voltages go to 0. Use DEL ALL to delete the scenes.

[4Hands in the VCV Library](https://library.vcvrack.com/NYSTHI/4Hands)
