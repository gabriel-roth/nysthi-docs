# Pepper

**Tags:** [Utility](../TAGS.md#utility), [Visual](../TAGS.md#visual)

Pepper is a notepad with scenes, designed as a companion to [Jooper](Jooper.md). It has eight text fields for inputs and eight for outputs, one pair for each of Jooper's lines, so you can note what's patched where. The scene controls are the same as Jooper's. Send the same triggers and CV to both modules, and the notes change along with the routing.

Pepper handles only text. It has no outputs and doesn't affect any signal.

![Pepper panel](images/Pepper.png)

*Two scenes are stored, and the second, "chorus," is loaded.*

## Basic use

1. Type a title and your notes.
2. Press **ADD** to store them as a scene.
3. Change the text and press ADD again for each new scene.
4. Use **PREV** and **NEXT** to move among the scenes.

## Controls

| Control | Function |
|---|---|
| **INPUTS** 1–8, **OUTPUTS** 1–8 | Your notes. |
| **SCENES** text field | Title of the scene. |
| **COUNT** | Number of scenes stored. |
| **CURRENT** | Current scene. Drag to choose another, then press LOAD. |
| **SEL CV** | Chooses and loads a scene by voltage. See below. |
| **TO FIRST** | Loads scene 1. |
| **LOAD** | Recalls the current scene. |
| **ADD** | Stores the text as a new scene at the end of the list. |
| **DEL** | Deletes the current scene. The text on the panel doesn't change. |
| **DEL ALL** | Deletes every scene. The text on the panel doesn't change. |
| **PREV**, **NEXT** | Moves to the previous or next scene and loads it, wrapping around at the ends. |
| **UPDATE** | Stores the text in the current scene. |
| **INSERT** | Stores the text as a new scene before the current one. |

Every button has a trigger input that does the same thing.

## Selecting scenes by voltage

SEL CV reads a 1 V/octave note: −1 V (C3) selects scene 1, and each semitone up selects the next scene. Lower notes select scene 1, and notes above the last scene select the last scene.

With **USE OLD STYLE CV SELECT (all range)** on, 0–10 V is divided evenly among the scenes instead.

## Menu

| Item | Function |
|---|---|
| **PREV-NEXT SCENE AUTOLOAD** | On by default. When off, PREV and NEXT only change the scene number, and the text stays the same until you press LOAD. |
| **USE OLD STYLE CV SELECT (all range)** | See *Selecting scenes by voltage*. |

<!-- bugs
## Bugs

- **When you reopen a patch, the OUTPUTS fields show the notes from the last scene in the list, whichever scene is current.** The stored scenes are intact, so press LOAD to correct the display. Output notes that you hadn't stored in a scene are lost, so press ADD or UPDATE before saving.
-->

## Gotchas

- **ADD doesn't make the new scene current.** If CURRENT is 1 and you add scene 4, pressing UPDATE overwrites scene 1.
- **Loading a scene replaces the text on the panel, including changes you haven't stored.**
- **SEL CV loads a scene only when the number changes.** If CURRENT already shows the selected scene, press LOAD.
- **While SEL CV is patched, it overrides PREV, NEXT, and TO FIRST.**
- **The trigger inputs must return to 0 V before they respond again, and NEXT and PREV respond to any voltage other than 0 V.**
- **Initialize keeps the stored scenes.** Use DEL ALL to delete them.

[Pepper in the VCV Library](https://library.vcvrack.com/NYSTHI/Pepper)
