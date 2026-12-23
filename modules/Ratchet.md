# Ratchet

**Tags:** [Clock modulator](../TAGS.md#clock-modulator), [Random](../TAGS.md#random)

Ratchet turns each incoming trigger into a burst of one to nine evenly spaced triggers that together fill one clock beat. The number in each burst is picked at random between a minimum and a maximum you set, and triggers can also be skipped at random.

![Ratchet panel](images/Ratchet.png)

*Bursts of 2 to 4 triggers. RND is on and PROBABILITY is at 75%, so about one trigger in four is skipped.*

## Basic use

1. Patch a clock to **IN CLOCK**. Ratchet uses it only to measure the tempo.
2. Patch the triggers you want to repeat to **TAP TRIG IN**.
3. Set **MIN** and **MAX**. For a fixed number of repeats, set both to the same number.
4. Take the result from **PULSE OUT**.

## Controls

| Control | Function |
|---|---|
| **IN CLOCK** | The clock. One clock beat is the length of a burst. |
| **TAP TRIG IN** (jack and button) | Starts a burst. |
| **RND ON OFF** | On: PROBABILITY applies. Off: every trigger plays. Off by default. |
| **PROBABILITY** | The chance that a trigger plays when RND is on, from never to always. |
| **RANGE MIN**, **MAX** | The smallest and largest number of triggers in a burst, 1 to 9. Drag the displays up or down. Defaults 1 and 9. |
| MIN and MAX jacks | CV for the same numbers: 1 V is 1, 3 V is 3, and so on to 9 V. |
| **PULSE OUT** | The burst. |

The first trigger of a burst comes at once, wherever you are in the beat. The rest follow at equal distances:

| Triggers | Spacing |
|---|---|
| 1 | A single trigger, unchanged |
| 2 | Half a beat |
| 3 | A third of a beat |
| 4 | A quarter of a beat |
| 9 | A ninth of a beat |

A trigger that arrives during a burst starts a new one.

A voltage at the MIN or MAX jack replaces the number in the display, and the number stays when you unplug it. If MIN is above MAX, both use MIN.

<!-- bugs
## Bugs

- **The first bursts have the wrong speed.** For about four beats after the clock starts, or starts again after a pause, the triggers can be twice as fast as they should be, much too slow, or missing. After a tempo change it takes up to three beats to catch up. Let the clock run for a few beats before you need the ratchets.
-->

## Gotchas

- **A new Ratchet is random even with RND off.** RND affects only the skipping. The number of repeats is always picked at random between MIN and MAX.
- **Nothing comes out without a clock.** If the clock stops after it has been measured, bursts continue at the last tempo.

[Ratchet in the VCV Library](https://library.vcvrack.com/NYSTHI/Ratchet)
