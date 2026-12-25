# TUNATHOR

**Tags:** [External](../TAGS.md#external), [Tuner](../TAGS.md#tuner), [Utility](../TAGS.md#utility)

TUNATHOR corrects the tracking of an oscillator that doesn't follow 1 V/octave accurately, such as a hardware VCO connected through a DC-coupled audio interface. It plays the oscillator through a range of notes, measures the result, and records the voltage each note needs. This recording is called a *map*. Afterward, you play the oscillator through TUNATHOR, which replaces each pitch voltage with the one in the map.

<!-- bugs: In the current version the calibration itself is often inaccurate, and some of the ranges don't play back correctly. See Bugs before relying on it. -->

![TUNATHOR panel](images/TUNATHOR.png)

*A map is stored, so MAP IS AVAILABLE is lit. No calibration is running.*

## Basic use

1. Patch **CALIBRATION VOLTAGE OUT** to the oscillator's pitch input.
2. Patch a sine wave from the oscillator to **CALIBRATION SIGNAL IN**.
3. Right-click and choose octave or semitone mapping, and the range **C0 -> C8**, **C0 -> C5**, or **C0 -> C4**.
4. Press **START CALIBRATION** and wait for its light to go out. **MAP IS AVAILABLE** lights up.
5. Patch your sequencer to **IN VOLTAGE**, and **OUT VOLTAGE** to the oscillator's pitch input.

## Controls

| Control | Function |
|---|---|
| **CALIBRATION VOLTAGE OUT** | The test voltage for the oscillator. |
| **TARGET FREQ** | The frequency TUNATHOR is trying to reach. |
| **CALIBRATION SIGNAL IN** | Audio from the oscillator. |
| **DETECTED FREQ** | The frequency it detects. |
| **DEVIATION** | The difference between the two. |
| **START CALIBRATION** | Starts the calibration. Press again to cancel it. |
| **MAP IS AVAILABLE** | Lit when there's a map to play from. |
| **IN VOLTAGE** | The 1 V/octave pitch you want. 0 V is C4. |
| **OUT VOLTAGE** | The corrected voltage for the oscillator. 0 V until there's a map. |

## The map

| Mapping | Points | Time for C0 -> C4 | Time for C0 -> C8 |
|---|---|---|---|
| Octave | One per octave | About 10 s | About 30 s |
| Semitone | One per semitone | About 1 minute | 3 to 4 minutes |

Voltages between two points are interpolated. Voltages outside the calibrated range pass through without correction.

The map includes the oscillator's tuning at the time of calibration, so changing its tuning knob afterward transposes the result.

The map is saved with the patch and in presets.

## Menu

- **Use OCTAVE Mapping (faster)** and **Use SEMITONES Mapping** choose the number of points. The default is octave mapping.
- **RANGES** sets the notes to calibrate. The ranges can't be changed during a calibration. Those named C0 actually start at C1 (32.7 Hz), which is −3 V.

The heading LOGGING FREQUENCY above the mapping modes has nothing to do with logging.

<!-- bugs
## Bugs

- **Calibration often stores the wrong voltage.** With an oscillator that tracks perfectly, some points in octave mode are typically 20 to 70 cents off. With a saw or square wave, a point can be 2 semitones off. Semitone mapping is better: most points are within 10 cents, but some are 20 or more off. Check several octaves with a tuner such as [HotTuna](HotTuna.md), and calibrate again if they're wrong.
- **The ranges starting at C1 or C2 play back too high.** Maps made with C1 -> C7, C1 -> C6, and C1 -> C5 play an octave too high, and C2 -> C6 plays two octaves too high. The top of the range isn't corrected at all. Use only the ranges starting at C0.
- **With a saw or square wave, C0 -> C8 may never finish.** It gets stuck on the highest note. Use a sine or triangle wave, or a smaller range.
- **The ranges named C0 actually start at C1** (32.7 Hz), which is −3 V.
-->

## Gotchas

- **Calibration stops with an error if the voltage goes beyond ±20 V.** This happens when there's no signal, or when the oscillator doesn't respond to the voltage.
- **Only the first channel of a polyphonic cable is used.**
- **Initialize keeps the map.** To play without correction, patch around the module or replace it with a new one.

[TUNATHOR in the VCV Library](https://library.vcvrack.com/NYSTHI/TUNATHOR)
