# DYNAMO

**Tags:** [Compressor](../TAGS.md#compressor), [Dynamics](../TAGS.md#dynamics), [Effect](../TAGS.md#effect), [Limiter](../TAGS.md#limiter)

DYNAMO is a stereo compressor that can also work as an expander, a ducker, or a hard limiter. A second pair of inputs and outputs applies the same gain changes to another signal.

![DYNAMO panel](images/DYNAMO.png)

*A ratio of 4 and a threshold of 2 V, with a louder signal on the left than on the right.*

## Basic use

1. Patch audio to the inputs. A single input feeds both sides.
2. Turn **RELEASE** up from its default, which is so short that the gain follows individual cycles of bass notes and distorts them.
3. Lower **THRESHOLD** until the gain changes, set **RATIO**, and make up the level with **POST**.

There are no CV inputs for the knobs. The module is silent for the first second after you add it or open a patch.

## Controls

| Control | Function |
|---|---|
| Input and output, left and right | Main audio. Its level controls the gain. |
| Sidechain in and out, left and right | A second signal that gets the same gain changes. See *Sidechain*. |
| **ATTACK**, **RELEASE** | 1 ms to 0.5 s. |
| **RATIO** | 0.2 to 20. Below 1, it expands. |
| **THRESHOLD** | 0.05 to 5 V. The knob's range is 0.01 to 1, where 1 is 5 V. |
| **KNEE** | Meant to soften the transition at the threshold. Leave it at 0. <!-- bugs: See *Bugs*. --> |
| **LOOKAHEAD** | Delays the audio. Leave it at 0. <!-- bugs: See *Bugs*. --> |
| **PRE** | Gain before the compressor, 0.01 to 10. |
| **POST** | Gain after it, 0.01 to 10. It doesn't affect the sidechain outputs. |
| **DUCKING** button and jack | Turns the output down as the input rises. |
| **WALLED** | Keeps ducking from inverting the signal. On by default. |
| **LIMITER** button and jack | Clips the signal at the threshold. |
| **BYPASS** button and jack | Sends all the inputs straight to their outputs. |
| **SHOW INFO** button | Hides the meters and the curve, and shows the settings in larger text. |

The display shows the settings and the compression curve, with the threshold at the bend. On either side are four stereo meters: the input, the signal after PRE, the compressed signal, and the output after POST.

## Compression

Above the threshold, the output is the threshold plus the excess divided by RATIO. The calculation is in volts, not decibels, so loud peaks are held back less than on a decibel-based compressor with the same ratio. With the threshold at 2.5 V:

<!-- graph: dynamo -->
<!-- fold -->
| Input | Ratio 0.5 | Ratio 2 | Ratio 4 | Ratio 20 |
|---|---|---|---|---|
| 2.5 V | 2.5 V | 2.5 V | 2.5 V | 2.5 V |
| 5 V | 7.5 V | 3.8 V | 3.2 V | 2.7 V |
| 10 V | 15 V | 6.3 V | 4.4 V | 2.9 V |

The output is limited to about 15 V.

## Ducking

With DUCKING on, the output falls below the threshold by the excess divided by RATIO. **Low ratios duck the most.** With the threshold at 2.5 V and a ratio of 2, a 5 V input comes out at 1.3 V and a 7.5 V input is silent.

Above that level the calculation goes below 0. With WALLED on, the output stays silent. With it off, the signal comes back inverted.

## Limiter

LIMITER doesn't turn the gain down smoothly. While the level is above the threshold, it replaces the signal with a square wave at the threshold voltage, which distorts heavily. It overrides DUCKING and doesn't affect the sidechain. For cleaner limiting, use a ratio of 20.

## Sidechain

**The sidechain works the other way around from most compressors.** The main input is always the one that controls the gain, and the sidechain input is the one that's processed along with it. To duck a pad with a kick drum, patch the kick to the main input and the pad to the sidechain input, turn on DUCKING, and take the pad from the sidechain output.

Patch both sidechain inputs for stereo, since a single one doesn't feed both sides.

<!-- bugs
## Bugs

- **When one side is above the threshold, the other side is boosted if it's quieter.** The left and right gains are calculated separately, but both are applied when either side is over the threshold. With 5 V on the left and almost nothing on the right, the noise on the right comes out at more than 1 V. If the right input is patched but completely silent, that side's output fails while the left is over the threshold, and the sidechain output can jump to an extreme voltage. For signals that differ between the sides, use a separate DYNAMO for each, with only one input patched. LIMITER isn't affected.
- **LOOKAHEAD only delays the sound.** Any setting above 0 delays the audio by one second minus the setting, so 0.1 gives a delay of 0.9 s. The compressor hears the delayed audio too, so it doesn't react any earlier. The sidechain signal isn't delayed.
- **KNEE makes some levels louder.** Just below the top of the knee, the signal comes out louder than it went in, then drops sharply as the level rises further. With a threshold of 1 V, a ratio of 4, and KNEE at maximum, a 4.9 V input comes out at 5.7 V, and 5.1 V comes out at 2 V.
-->

## Gotchas

- **The trigger jacks need pulses that return to 0 V.** If the voltage stays even slightly above 0 between pulses, only the first one works.
- **BYPASS doesn't copy a single input to both outputs**, as normal operation does.
- **The inputs are mono.** Only the first channel of a polyphonic cable is used.

[DYNAMO in the VCV Library](https://library.vcvrack.com/NYSTHI/DYNAMO)
