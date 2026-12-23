# NYECHOEcoeco

**Tags:** [Delay](../TAGS.md#delay), [Effect](../TAGS.md#effect), [Hardware clone](../TAGS.md#hardware-clone)

NYECHOEcoeco is a disc echo with six play heads, based on the Binson Echorec. It's the simpler sibling of [JIRAJIRAECHO](JIRAJIRAECHO.md), whose page explains how the disc and heads work.

Compared with JIRAJIRAECHO, it has simpler repeats, with no BIAS or repeat buttons to set up. It can't run away, and it uses far less memory. The input is mono, though, and there are fewer controls.

![NYECHOEcoeco panel](images/NYECHOEcoeco.png)

*Heads 1 and 3 are on, giving echoes at about 83 and 250 ms. The erase head is off, so the echoes repeat.*

## Basic use

1. Patch audio to **INPUT**.
2. Switch on one or more play heads with the buttons around the disc. **They're all off in a new module**, so at first you hear only the dry signal.
3. Set the time with **SPEED**, or tap the button beside it.
4. For repeats, switch the **ERASE HEAD** off and turn up **SWELL**.

## Differences from JIRAJIRAECHO

| | NYECHOEcoeco | JIRAJIRAECHO |
|---|---|---|
| Input | Mono | Stereo |
| Repeats | On for all active heads when ERASE is off | A button for each head |
| Loud signals | Input clips at 5 V, output saturates at about 5.5 V | Clean up to 20 V |
| Echo tone | Bright | Darker, with an LP control |
| Longest time (head 6) | 50 s at a 48 kHz sample rate | 10 minutes |
| BIAS, LP, BYPASS, repeat buttons, 10x menu item | No. The BIAS label has no knob. | Yes |

## Controls

| Control | Function |
|---|---|
| **SPEED** knob | Speed of the disc, 1 to 100 cm/s. At the default 12 cm/s, the heads are 83 ms apart. |
| **TAP-TRIG TEMPO** button and jack | Set the speed from taps or a clock. The time between taps becomes the time of head 4. |
| **CV** knob and jack | Speed CV and its amount. At full amount, 10 V doubles the speed and −5 V halves it. <!-- bugs: **See the warning under *Bugs*.** --> |
| **TIME x 0.1** | Makes the times ten times longer. |
| **PANIC** | Erases the whole disc at once. |
| **FINGER GATE** | A high gate slows the disc to a stop. It spins up again when the gate ends. |
| **ERASE HEAD** button, **ERASE** jack | On (the default): each head plays one echo. Off: echoes repeat. |
| **SWELL** | How long the repeats last with ERASE off. |
| **MAGNETIZATION** | How incompletely the erase head erases. Higher settings leave a faint extra echo one turn of the disc later. |
| Button on each head, **trig** jack | Switches the head on or off. |
| Knob beside each head | Moves the head up to half the distance to its neighbor. |
| **vol** | Level of the head, 0 to 2. |
| **tap out** | The head's own output, after vol. Silent when the head is off. |
| **tap in** | Replaces the head's signal, so you can insert an effect between tap out and tap in. |
| **INPUT**, **OUTPUT** knobs | Levels, 0 to 2. |
| **DRY-WET** | Dry/wet mix. Default half. |
| **LEFT**, **RIGHT** | Stereo output. The right side's heads sit slightly later, by a random amount that changes each time you open the patch. |

Setting the tempo works as described for [JIRAJIRAECHO](JIRAJIRAECHO.md), with the same limits.

## Repeats

SWELL's effect depends on how many heads are on.

| Heads on | SWELL at the middle | SWELL at maximum |
|---|---|---|
| One | Each repeat is about a third as loud as the last | Each repeat is about two-thirds as loud |
| All six | Fades over about three seconds | Never fades |

Even at maximum the output stays around 5.5 V.

<!-- bugs
## Bugs

- **Too much negative speed CV crashes Rack.** With the CV amount at maximum, anything below −10 V does it. With the amount at the middle, it takes −20 V. Keep the CV amount below maximum, or make sure the voltage can't go below −10 V.
- **The times are 20% too long after Initialize**, until you move SPEED.
-->

## Gotchas

- **Signals above 5 V distort**, even with DRY-WET at minimum. Turn INPUT down for hot signals.
- **Only the first channel of a polyphonic cable is used.**

[NYECHOEcoeco in the VCV Library](https://library.vcvrack.com/NYSTHI/NYECHOEcoeco)
