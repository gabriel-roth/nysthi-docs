# DeepNote

**Tags:** [Oscillator](../TAGS.md#oscillator)

DeepNote generates one sound: a slow, swelling chord in the style of the THX logo. 51 voices start as a low cluster, wander apart, and glide together into a chord spread over many octaves. It's a one-shot effect with an adjustable length, not a playable oscillator.

Four frequencies, **FREQ 1** to **FREQ 4**, set the notes of the final chord, and each one supplies several octaves. The voices move at random, so every run is slightly different.

![DeepNote panel](images/DeepNote.png)

*The default settings: a 25-second sweep that lands on frequencies 1, 2, and 3. Frequency 4 is off.*

## Basic use

1. Patch **LEFT** and **RIGHT** to a mixer with the level down. DeepNote is loud.
2. Press **START**.

The chord arrives between halfway and two-thirds of the way through **TIME**. It's loudest at that point, then fades to silence by the end.

## Controls

| Control | Function |
|---|---|
| **START** | Starts the sound from the beginning, even if it's already playing. The trigger input does the same. |
| **ATTACK RATE** | How quickly the voices fade in and spread out, 0.001 to 1. Default 1. Lower values are faster. The total length doesn't change. |
| **TIME** | Length of the whole sound, 0.001 to 999 seconds. Default 25. |
| **FREQ 1** to **FREQ 4** | The base frequencies of the final chord, in Hz. Each has an on/off button, which is lit when on. |

| Jack | Function |
|---|---|
| **TIME** input | Sets TIME: 10 seconds per volt. |
| **FREQ** inputs | Set each frequency: 10 Hz per volt, up to 100 Hz. This isn't 1 V/oct. |
| **CHAIN TRIG-OUT** | Sends a trigger when the sound starts. |
| **LEFT**, **RIGHT** | Audio outputs. |

A voltage at the TIME or FREQ inputs replaces the number on the display, and the new number stays when you unplug the cable. Negative voltages count as positive.

## The final chord

| | Default | On at start | Octaves in the chord |
|---|---|---|---|
| **FREQ 1** | 27.5 Hz (A0) | Yes | 2, 4, 8, 16, and 32 times the frequency |
| **FREQ 2** | 36.71 Hz (D1) | Yes | 1, 2, 4, 8, 16, and 32 times |
| **FREQ 3** | 46.25 Hz (F♯1) | Yes | 1, 4, and 16 times |
| **FREQ 4** | 30.87 Hz (B0) | No | 1, 4, and 16 times |

The defaults make a D major chord. Turning on FREQ 4 adds a B. Changing a frequency while the chord is holding moves the chord right away.

## Gotchas

- **Peaks reach 7 to 10 V.** Extremely short TIME settings are louder still.
- **CHAIN TRIG-OUT fires at the start, so chained DeepNotes all begin together.** No output marks the end.
- **There's no way to stop the sound.** Turn down the mixer to cut it short.

[DeepNote in the VCV Library](https://library.vcvrack.com/NYSTHI/DeepNote)
