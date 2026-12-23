# WORMHOLIZER

**Tags:** [Delay](../TAGS.md#delay), [Effect](../TAGS.md#effect)

WORMHOLIZER is a stereo multitap delay with up to 48 taps and no feedback. The timing of the taps is set by one knob, which bunches them together or spreads them out. A few taps give comb filtering, and all 48 give a burst of scattered echoes lasting up to 0.9 seconds.

A new module has only one tap, about 1 ms long, so its effect is subtle until you turn up the **WORMHOLIZER** knob.

![WORMHOLIZER panel](images/WORMHOLIZER.png)

*24 taps, with SPATIALIZER at half and an equal mix of dry and delayed sound.*

## Basic use

1. Patch a sound to **in L** and **in R**. Each input feeds only its own output, so patch a mono sound to both.
2. Turn up **WORMHOLIZER** to add taps.
3. Turn up **SPATIALIZER** to widen the stereo image.
4. Turn up **TUNNELIZER** to push the taps later.
5. Set the balance with **DRYWETIZER**.

## Controls

| Control | Function |
|---|---|
| **in L**, **in R** | Audio inputs. A polyphonic cable uses its first channel. |
| **BYPASSIZER** button and trigger input | Switch bypass on and off. The light is on when the effect is bypassed. |
| **WORMHOLIZER** | Number of taps, 1 to 48. Each added tap is later than the one before. The overall level stays about the same. |
| **SPATIALIZER** | Stereo width. Makes alternate taps quieter on one side than on the other. At 0, both sides have the same levels. |
| **TUNNELIZER** | Timing of the taps. See *Tap times*. |
| **DRYWETIZER** | Crossfades from dry at 0 to delayed sound only at 1. |
| **out L**, **out R** | Outputs. |

WORMHOLIZER, SPATIALIZER, and TUNNELIZER each have a CV input and an amount knob from 0 to 2, set to 1 by default. At 1, 5 V sweeps WORMHOLIZER or TUNNELIZER through its full range. SPATIALIZER's CV works differently. <!-- bugs: SPATIALIZER's CV works differently: see *Bugs*. -->

## Tap times

With TUNNELIZER low, the early taps are only a fraction of a millisecond apart. Turning it up pushes them later and leaves a gap before the first one. The last of the 48 taps always stays at 870 ms.

<!-- graph: taps -->
<!-- fold -->
| TUNNELIZER | First tap | 6th tap | 12th tap | 48th tap |
|---|---|---|---|---|
| Minimum | 0.1 ms | under 1 ms | 1 ms | 870 ms |
| Default | 1 ms | 3 ms | 6 ms | 870 ms |
| About ¾ | 78 ms | 100 ms | 140 ms | 870 ms |
| Maximum | 350 ms | 390 ms | 440 ms | 870 ms |

These are at 48 kHz. **The times depend on Rack's sample rate**: at 96 kHz they're half as long.

<!-- bugs
## Bugs

- **SPATIALIZER's CV amount knob does nothing.** Use an attenuator before the input instead.
- **SPATIALIZER's CV multiplies the knob instead of adding to it.** 5 V doubles the setting, and −5 V takes it to 0. The CV has no effect with the knob at 0, so turn the knob up first.
-->

## Gotchas

- **Bypass pauses the delay lines without clearing them.** When you turn bypass off, the old echoes finish playing.
- **The BYPASSIZER trigger input must fall to 0 V before it works again.** A gate or LFO that rests above 0 V switches bypass only once.

[WORMHOLIZER in the VCV Library](https://library.vcvrack.com/NYSTHI/WORMHOLIZER)
