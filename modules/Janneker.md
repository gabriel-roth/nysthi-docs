# Janneker

**Tags:** [Clock modulator](../TAGS.md#clock-modulator), [Sequencer](../TAGS.md#sequencer)

Janneker is a programmable clock counter for moving a patch through sections of different lengths. It plays a list of **scenes** and sends a trigger as each one ends. A scene is only a length, in clock pulses. It doesn't store notes, voltages, or knob settings.

Use the trigger to advance a sequential switch, [Jooper](Jooper.md) (which switches signal routings), or [4Hands](4Hands.md) (which switches sets of voltages). [JannekerTimed](JannekerTimed.md) counts seconds instead of clock pulses.

![Janneker panel](images/Janneker.png)

*Three scenes are stored. Scene 2 is current and lasts 8 pulses, none of which have been counted yet.*

## Basic use

1. Patch a clock to **INCR +1**.
2. Turn ACTIVE off, so the clock doesn't interfere while you set up.
3. Set **PULSES** to the length of the first scene and press **ADD**. Repeat for each scene.
4. Press **RESET**, then turn ACTIVE on.

**END OF PULSES** triggers at the end of every scene. **EOL** triggers at the end of the whole list.

With no scenes stored, Janneker is a clock divider: both outputs trigger every PULSES pulses.

## Controls

Every button has a trigger input beside it that does the same thing.

| Control | Function |
|---|---|
| **ACTIVE** | On/off. When off, INCR and DECR are ignored; the other controls still work. On by default. |
| **LOOP** | On: returns to scene 1 after the last scene. Off: see *Without LOOP*. On by default. |
| **REC** | Turns recording on or off. See *Recording*. |
| **PULSES** | Length of the current scene, 1 to 9999. Editable. |
| **CURRENT** (upper) | Pulses counted so far in this scene. |
| **DECR −1** | Counts one pulse backward. |
| **INCR +1** | Counts one pulse forward. |
| **SCENES** | Number of scenes stored. |
| **CURRENT** (lower) | Current scene. Editable. |
| **RESET** | Returns to the start of scene 1. |
| **PREV**, **NEXT** | Moves to the start of the previous or next scene. With LOOP on, they wrap around. |
| **ADD** | Stores PULSES as a new scene at the end of the list. |
| **LOAD** | Restores PULSES from the current scene and restarts the count. |
| **UPDATE** | Stores PULSES in the current scene. |
| **DELETE** | Deletes the current scene. |
| **DEL ALL** | Deletes every scene. |

| Output | Function |
|---|---|
| **END OF PULSES** | 10 V, 1 ms trigger when a scene finishes counting. |
| **EOL** | 10 V, 1 ms trigger at the end of the list. PREV and NEXT also fire it when they go past either end. |

## Editing scenes

A new PULSES value affects the current scene right away, but it is lost when the scene changes unless you store it with UPDATE.

## Without LOOP

Janneker repeats the last scene, sending both triggers each time. To make it stop instead, turn on **Auto Deactivate on End of Loop** in the menu. ACTIVE then turns off at the end of the list. To play again, press RESET and turn ACTIVE on. This setting does nothing while LOOP is on.

## Counting backward

DECR counts down from 0 into negative numbers. After PULSES pulses it triggers END OF PULSES and moves to the *start* of the previous scene. With LOOP on, going back from scene 1 wraps to the last scene and triggers EOL. With LOOP off, it stays on scene 1 and doesn't trigger EOL.

## Recording

Recording sets scene lengths by counting the clock as you play. ACTIVE must also be on.

1. Turn REC on. Each INCR pulse now adds 1 to PULSES, and each DECR pulse subtracts 1. Scenes don't advance.
2. Press ADD when you want the scene to end. It is stored on the **next** INCR pulse, and PULSES goes back to 1.
3. Repeat for each scene, then turn REC off.

## Keyboard shortcuts

Point the mouse at the module. Shortcuts don't work while REC is on.

| Key | Function |
|---|---|
| Keypad 0–9 | Type a PULSES value |
| Keypad `.` | Set PULSES to 1 |
| Keypad `+` / `-` | Add or subtract 1 |
| Keypad Enter, Option-A, or Option-keypad `+` | ADD |
| Return, or Option-keypad Enter | UPDATE |
| Esc | LOAD |
| I | Insert a scene before the current one |
| Page Up | NEXT |
| Page Down | PREV |
| Option-keypad `-` | DELETE |
| Option-P | DEL ALL |

<!-- bugs
## Bugs

- **A single scene with LOOP on doesn't repeat properly.** After the first time through, END OF PULSES fires on every pulse and EOL never fires. Turn LOOP off, or store two identical scenes.
- **DELETE leaves the old length running.** The scene that takes the deleted one's place first plays with the deleted scene's length. Press LOAD after DELETE.
- **Initialize doesn't erase scenes.** They seem to be gone, but come back when you press ADD or reopen the patch. Use DEL ALL.
- **Two Jannekers recording at once interfere.** Pressing ADD on one can store the scene in the other, whichever gets a pulse first.
-->

## Gotchas

- **RESET does nothing when no scenes are stored**, so it can't restart the count in clock-divider use. To use RESET, store two identical scenes instead.
- **The position within a scene is lost when you reopen a patch.** Janneker saves the pulse count but doesn't restore it, so it starts at the beginning of the current scene.

[Janneker in the VCV Library](https://library.vcvrack.com/NYSTHI/Janneker)
