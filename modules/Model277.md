# Model277 Buchla 277 imitation

**Tags:** [Delay](../TAGS.md#delay), [Effect](../TAGS.md#effect), [Hardware clone](../TAGS.md#hardware-clone)

Model277 is a mono delay line with four inputs and four outputs, based on the Buchla 277. The outputs tap the delay at the full time and at about a half, a third, and a quarter of it.

There's no internal feedback. Instead, you patch outputs back into spare inputs, whose knobs and CV inputs then control the feedback. Feeding back several taps at once gives denser rhythms, or metallic resonances at short times.

![Model277 Buchla 277 imitation panel](images/Model277.png)

*Input 1 is at full level, input 2 at half, input 3 at half and inverted, and input 4 off. The full delay time is 100 ms.*

## Basic use

1. Patch audio to **IN 1** and turn its knob fully clockwise.
2. Listen to **t** and set the time with the big knob.
3. For repeats, patch **t** to **IN 2** as well and raise that knob slowly.

The outputs are fully wet. Add the dry signal with a mixer.

## Controls

| Control | Function |
|---|---|
| **INPUT 1–4** knobs | Attenuverter for each input, −1 to +1. The default is only 0.25. The four inputs are added together. |
| Big **TIME** knob | Full delay time, 5 to 200 ms. Default 100 ms. |
| **x 10 / x 1** | At x 10, the range is 50 to 2000 ms. |
| **DEPTH** | Amount of time CV, −0.5 to +0.5. The default, 0.01, has almost no effect. |

| Input | Function |
|---|---|
| **IN** 1–4 | Audio inputs. |
| **CV** 1–4 | Level control for that input. 10 V gives the level set by the knob, 5 V half of it, and 0 V or less silence. |
| **CV** (TIME) | Changes the time in proportion to the knob setting. With DEPTH at 0.5, 10 V makes the time 50% longer and −10 V makes it 50% shorter. |

| Output | Delay | With the knob at 100 ms |
|---|---|---|
| **t** | The full time | 98 ms |
| **t/2** | About half | 51 ms |
| **t/3** | About a third | 34 ms |
| **t/4** | About a quarter | 27 ms |

The times aren't exact fractions, so the four outputs don't line up perfectly with a tempo.

## Feedback

Nothing limits the level. This is what happens with **t**, **t/2**, and **t/3** all patched back at the same knob setting:

| Knobs | Result |
|---|---|
| 0.25 | Dies away quickly |
| 0.33 | Rings for a long time |
| 0.4 | Grows steadily |
| 0.5 | Reaches thousands of volts in under two seconds |

Keep the total of the feedback knobs below 1, or put a limiter in the feedback path.

<!-- bugs
## Bugs

- **The input knobs' tooltips say "Dry-Wet."** They're level controls.
-->

## Gotchas

- **Time changes aren't smoothed.** The delay jumps straight to the new time.
- **Polyphonic cables are mixed to mono.**
- **The input knobs' tooltips say "Dry-Wet."** They're level controls.

[Model277 Buchla 277 imitation in the VCV Library](https://library.vcvrack.com/NYSTHI/Model277)
