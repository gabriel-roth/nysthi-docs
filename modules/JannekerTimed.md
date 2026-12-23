# JannekerTimed

**Tags:** [Clock generator](../TAGS.md#clock-generator), [Sequencer](../TAGS.md#sequencer)

JannekerTimed is a version of [Janneker](Janneker.md) that counts seconds instead of clock pulses. It plays a list of **scenes** and sends a trigger as each one ends. A scene is only a length, from 0.001 to 999.999 seconds. It doesn't store notes, voltages, or knob settings.

![JannekerTimed panel](images/JannekerTimed.png)

*Three scenes are stored. Scene 3 is playing, 6.461 seconds into its 8.*

## Basic use

1. Turn ACTIVE off while you set up.
2. Set **SECONDS** to the length of the first scene and press **ADD**. Repeat for each scene.
3. Press **RESET**, then turn ACTIVE on.

**E-O-SCENE** triggers at the end of every scene. **E-O-LOOP** triggers at the end of the whole list.

With no scenes stored, JannekerTimed is a clock: E-O-SCENE triggers every SECONDS seconds.

## Controls

Every button has a trigger input beside it that does the same thing.

| Control | Function |
|---|---|
| **ACTIVE** | On/off. When off, the timer pauses; the other controls still work. Turning it back on continues from the same point. On by default. |
| **LOOP** | On: returns to scene 1 after the last scene. Off: repeats the last scene. On by default. |
| **RECORD** | Turns recording on or off. See *Recording*. |
| **TIME SCALE** | Playback speed. 2 plays every scene twice as fast, 0.5 half as fast, and 0 stops time. Editable. |
| **SECONDS** | Length of the current scene. Editable. |
| **CURRENT** (upper) | Time elapsed in this scene. |
| **SCENES** | Number of scenes stored. |
| **CURRENT** (lower) | Current scene. Editable. |
| **RESET** | Returns to the start of scene 1. |
| **PREV**, **NEXT** | Moves to the start of the previous or next scene. With LOOP on, they wrap around. |
| **ADD** | Stores SECONDS as a new scene at the end of the list. |
| **LOAD** | Restores SECONDS from the current scene and restarts it. |
| **UPDATE** | Stores SECONDS in the current scene. |
| **DELETE** | Deletes the current scene. |
| **DELETE ALL** | Deletes every scene. |

| Output | Function |
|---|---|
| **E-O-SCENE** | 10 V, 1 ms trigger when a scene ends. |
| **E-O-LOOP** | 10 V, 1 ms trigger at the end of the list, when LOOP is on. PREV and NEXT also fire it when they go past either end. |
| **GATE** | 10 V while a scene is playing. Drops to 0 V for 1 ms between scenes, and stays at 0 V when ACTIVE is off or RECORD is on. |

There is no menu.

## Editing scenes

A new SECONDS value affects the current scene right away, but it is lost when the scene changes unless you store it with UPDATE.

## Recording

Recording sets scene lengths by timing you as you play. ACTIVE must also be on.

1. Turn RECORD on. SECONDS counts up in real time, whatever the TIME SCALE.
2. Press ADD when you want the first scene to end. The time is stored and SECONDS starts again from 0.
3. Repeat for each scene, then turn RECORD off.

<!-- bugs
## Bugs

- **The first recorded scene is too long.** Recording starts from whatever SECONDS already shows. On a new module that is 1 second, so a 5-second scene is stored as 6. Either correct the first scene afterward, or press ADD at the moment you begin, which restarts the count from 0, and delete that extra scene later.
- **DELETE leaves the old length running.** The scene that takes the deleted one's place first plays with the deleted scene's length. Press LOAD after DELETE.
- **Initialize doesn't erase scenes.** They seem to be gone, but come back when you press ADD or reopen the patch. Use DELETE ALL.
- **The position within a scene is lost when you reopen a patch.** Playback starts at the beginning of the current scene.
-->

## Gotchas

- **With LOOP off, it doesn't stop at the end.** It repeats the last scene, triggering E-O-SCENE each time but not E-O-LOOP. Unlike Janneker, it has no option to stop.
- **DELETE ALL doesn't stop the triggers.** With no scenes, the module becomes a clock with a period of 1 second. Turn ACTIVE off to stop it.

[JannekerTimed in the VCV Library](https://library.vcvrack.com/NYSTHI/JannekerTimed)
