# DOPPLAB Doppler simulator

**Tags:** [Effect](../TAGS.md#effect), [Panning](../TAGS.md#panning), [Physical modeling](../TAGS.md#physical-modeling)

DOPPLAB simulates a sound source moving past a listener. You draw a path on a map, and the source travels along it at the speed you set, with the pitch and level changes you would hear at the center of the map.

![DOPPLAB Doppler simulator panel](images/DOPPLAB.png)

*The source is partway along a path of five points that passes below the listener, at 60 km/h.*

## Basic use

1. Patch audio to an input. A single input feeds both sides.
2. **Right-click the map** and choose **Add Point**. Add at least two points. Each new point goes at the end of the path.
3. Press **START**.

The green dot in the center is the listener. Each square is 10 meters.

## Editing the path

| Action | Result |
|---|---|
| Right-click, **Add Point** | Adds a point at the end of the path. |
| Drag a point | Moves it. |
| Right-click a point, **Remove Point** | Removes it. |
| Right-click, **Clear All** | Removes the whole path. |

**ZOOM** changes the scale of the map, from 0.25 to 4. It doesn't affect the sound.

## Controls

| Control | Function |
|---|---|
| **SOUND SOURCE SPEED** display | Speed, 0.1 to 999 km/h. Drag up or down to change it, with larger steps toward the left of the display. Right-click to return to 60 km/h. |
| **SPEED CV** jack and knob | Adds to the speed. See *Speed CV*. |
| **START** | Starts from the beginning of the path. |
| **STOP-CONT** | Stops the source where it is, or lets it continue. |
| **RESET** | Moves the source to the beginning without starting or stopping it. |
| **LOOP** | On (default), the source jumps back to the beginning when it reaches the end. Off, it stays at the end. |
| **REVERSE** button and jack | Reverses the direction. |
| **PITCH SHIFT** | Turns the Doppler shift on or off. |
| **BINAURAL** | Turns the time difference between the ears on or off. |
| **VOLUME ATTEN** | Turns the change of level with distance on or off. |
| **SHOW INFO** | Shows the path length, speed, distance traveled, distance to the listener, and speed toward the listener. |
| **IN**, **OUT** | Stereo audio. |

START, STOP-CONT, and RESET each have a jack and a button.

## The effects

**Pitch.** The shift depends on how fast the source moves toward or away from the listener:

| Speed | Coming straight at you | Moving straight away |
|---|---|---|
| 60 km/h | +5.5% (about a semitone) | −5.5% |
| 120 km/h | +11% | −11% |
| 300 km/h | +27% | −27% |

While the pitch is shifted, the level flutters as well, most noticeably on steady tones. With PITCH SHIFT on, the sound is about 10 ms late.

**Level.** The source is at full level within 10 meters of the listener. Beyond that, each doubling of the distance lowers it by 12 dB:

<!-- graph: distance -->
<!-- fold -->
| Distance | 10 m | 20 m | 40 m | 80 m |
|---|---|---|---|---|
| Level | Full | −12 dB | −24 dB | −36 dB |

**Position.** BINAURAL delays the far ear by up to 0.65 ms. The levels on the two sides stay the same, so the movement from side to side is audible on headphones but faint on speakers. Sounds in front and behind are the same.

## Speed CV

The CV is exponential and adds to the speed on the display. With the knob at 1:

<!-- graph: dopcv -->
<!-- fold -->
| CV | Adds |
|---|---|
| 0 V | 1 km/h |
| 3 V | 8 km/h |
| 5 V | 32 km/h |
| 7 V | 128 km/h |
| 10 V | 1024 km/h |

At 2, the knob doubles the voltage. Negative voltages have the same effect as positive ones. For a source that's controlled entirely by CV, set the display to 0.1.

<!-- bugs
## Bugs

- **START doesn't work in reverse with LOOP off.** The source starts at the beginning of the path, is already at the limit, and stops. Turn LOOP on, or start forward and reverse on the way.
-->

## Gotchas

- **The source doesn't move when you open a patch.** Send a trigger to START or press the button.
- **Looping a path that doesn't end where it began causes a jump** in level and pitch, and sometimes a click. Put the last point on top of the first for a smooth loop.
- **The START, STOP-CONT, and RESET jacks need triggers that return to 0 V.** If the voltage stays even slightly above 0 between pulses, only the first one works.
- **The inputs are mono.** Only the first channel of a polyphonic cable is used.

[DOPPLAB Doppler simulator in the VCV Library](https://library.vcvrack.com/NYSTHI/DOPPLAB)
