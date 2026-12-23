# JIRAJIRAECHO

**Tags:** [Delay](../TAGS.md#delay), [Effect](../TAGS.md#effect), [Hardware clone](../TAGS.md#hardware-clone)

JIRAJIRAECHO is a stereo disc echo based on the Binson Echorec. A record head writes the input onto a spinning magnetic disc. As the disc turns, the sound passes six play heads, and each head that's switched on plays an echo. An erase head then wipes the disc before it comes around again.

There's no delay time control. The speed of the disc sets the echo times, and changing it bends the pitch of the echoes. The heads are evenly spaced, so different combinations give different rhythms. [NYECHOEcoeco](NYECHOEcoeco.md) is a simpler version.

![JIRAJIRAECHO panel](images/JIRAJIRAECHO.png)

*Heads 2 and 4 are on, giving echoes at about 167 and 333 ms, and head 4 also repeats. BIAS is fully clockwise, so the repeats fade naturally.*

## Basic use

1. Patch audio to **IN**. With only one input patched, it feeds both sides.
2. Switch on one or more play heads with the buttons around the disc. **They're all off in a new module**, so at first you hear only the dry signal.
3. Set the time with **SPEED**, or tap the button beside it.
4. For repeats, turn **BIAS** fully clockwise, light the **repeat** button under a head that's on, and adjust **SWELL**.

## Echo times

At the default speed of 12 cm/s, the disc turns once a second.

| Head | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|
| Time at 12 cm/s | 83 ms | 167 ms | 250 ms | 333 ms | 417 ms | 500 ms |

Halving the speed doubles the times. The display under each head shows its time.

| Setting | Head 1 | Head 6 |
|---|---|---|
| Fastest, 100 cm/s | 10 ms | 60 ms |
| Slowest, 1 cm/s | 1 s | 6 s |
| Slowest, with **TIME x 0.1** | 10 s | 1 minute |
| Slowest, with TIME x 0.1 and the menu's 10x | 100 s | 10 minutes |

The disc takes up to half a second to reach a new speed.

On the right side, every head sits slightly later than on the left, by about 1 to 11%, which widens the stereo image. The amount is chosen at random and isn't saved, so the image changes a little each time you open the patch.

## Controls

### Disc

| Control | Function |
|---|---|
| **SPEED** knob | Speed of the disc, 1 to 100 cm/s. |
| **TAP-TRIG TEMPO** button and jack | Set the speed from taps or a clock. |
| **CV** knob and jack | Speed CV and its amount. At full amount, 10 V doubles the speed and −5 V halves it. The default amount is a tenth of that. <!-- bugs: **See the warning under *Bugs*.** --> |
| **TIME x 0.1** | Slows the disc to a tenth, making the times ten times longer. |
| **FINGER GATE** | A high gate slows the disc to a stop, like a finger on its edge, bending the pitch down into silence. The disc spins up again when the gate ends. |
| **PANIC** | Erases the whole disc at once. |

### Recording and erasing

| Control | Function |
|---|---|
| **BIAS** | A noise gate for the record head. See *BIAS and ERASE*. |
| **LP** knob and jack | Low-pass filter on the echoes. Fully counterclockwise is darkest. CV adds 100 Hz per volt. |
| **ERASE HEAD** button, **ERASE** jack | Switches the erase head on or off. On by default. |
| **MAGNETIZATION** | How incompletely the erase head erases. Higher settings leave a faint extra echo one turn of the disc later, up to about 14% of the original level. |

### Heads

| Control | Function |
|---|---|
| Button on each head, **trig** jack | Switches the head on or off. |
| Knob beside each head | Moves the head up to half the distance to its neighbor. At 12 cm/s that's about 40 ms either way. |
| **vol** | Level of the head, 0 to 2. |
| **tap out** | The head's own output, after vol. Silent when the head is off. |
| **tap in** | Replaces the head's signal, so you can insert an effect between tap out and tap in. |
| **repeat** | Feeds the head back to the record head. The head must also be on. |
| **SWELL** | Feedback level for the repeating heads. It does nothing unless a repeat button is lit. |

### Input and output

| Control | Function |
|---|---|
| **IN**, **OUT** knobs | Levels, 0 to 2. |
| **IN** and **OUT** jacks, **LEFT** and **RIGHT** | Stereo input and output. |
| **DRY-WET** | Dry/wet mix. Default half. |
| **BYPASS** button and jack | Sends the inputs straight to the outputs. |

## Setting the tempo

Tap the button in tempo or patch a clock. **The time between taps becomes the time of head 4**, so heads 1, 2, and 3 play a quarter, a half, and three-quarters of a beat after the input.

- The slowest speed you can tap is 6 cm/s, which gives head 4 a time of 667 ms. For slower beats, use a faster clock and later heads, or TIME x 0.1, which also multiplies tapped times by ten.
- The module averages several taps. If you start within 4 seconds of loading the module or of the last tap, or if the tempo changes, the speed is wrong for up to about ten pulses.
- While a cable is in the jack, the SPEED knob and the tap button do nothing.
- If you patch the jack before any tempo has been tapped, the disc slows to 1.2 cm/s until the clock has sent enough pulses.

## BIAS and ERASE

BIAS sets how loud the input must be to record. When the input stays below that level for a moment, the record head switches off. **At the default setting, repeats stop about a tenth of a second after you stop playing**, because they're no longer being recorded. Sounds below about a quarter of a volt get no echo at all.

| BIAS | Repeats after you stop playing |
|---|---|
| Fully clockwise | Fade naturally |
| Default | Stop after about 0.1 s |
| Fully counterclockwise | Stop after about 0.35 s. The input must be above 2.5 V to record. |

With ERASE off, the disc keeps whatever is on it while the record head is off. With BIAS at its default, this means the last turn of the disc loops from when you stop playing until you play again. With BIAS fully clockwise, switching ERASE off makes almost no difference.

## Keeping repeats under control

Each extra repeating head adds feedback. With BIAS fully clockwise and every vol at 1:

| Repeating heads | Safe SWELL | What happens above it |
|---|---|---|
| One | Any | Always fades |
| Two | Up to the middle | Runs away near maximum |
| All six | Up to about 0.2 | Runs away from about 0.3 |

Runaway echoes clip at ±20 V, or ±40 V with OUT at maximum, so turn your speakers down while you experiment. PANIC clears the disc, but lower SWELL first.

## Menu

**Multiply delay time by 10x** makes all the times ten times longer, on top of TIME x 0.1.

<!-- bugs
## Bugs

- **Repeat buttons distort.** As soon as a head's repeat is lit, the negative half of its waveform doubles in level, even with SWELL at zero. The echo gets louder and slightly gritty. For clean repeats, leave repeat off and patch the head's tap out back to the input through a mixer.
- **The echoes are wrong after Initialize.** Heads that were on fall silent until you switch them off and on, and the times are 20% too long until you move SPEED.
-->

## Gotchas

- **Too much negative speed CV crashes Rack.** With the CV amount at maximum, anything below −10 V does it. With the amount at the middle, it takes −20 V. Keep the CV amount below maximum, or make sure the voltage can't go below −10 V.
- **It uses a lot of memory**, nearly 900 MB for each copy, to make room for the longest times. [NYECHOEcoeco](NYECHOEcoeco.md) uses less than a tenth of that.
- **BYPASS isn't saved with the patch.** It also doesn't copy the left input to the right, as normal operation does.
- **Only the first channel of a polyphonic cable is used.**

[JIRAJIRAECHO in the VCV Library](https://library.vcvrack.com/NYSTHI/JIRAJIRAECHO)
