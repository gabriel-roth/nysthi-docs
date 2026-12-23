# STKPitchShifter

**Tags:** [Effect](../TAGS.md#effect)

STKPitchShifter is a stereo pitch shifter with a range from more than two octaves down to two octaves up. It reads a short delay line at a different speed, so it's suited to effects and detuning more than to accurate transposition.

![STKPitchShifter panel](images/STKPitchShifter.png)

*The input is shifted up a fifth. A CV of 1 V raises the ratio further, as the lower display shows.*

## Controls

| Control | Function |
|---|---|
| **SHIFT %**, upper display (red) | The pitch ratio, 0.2 to 4. Drag up or down to change it. Drag on the decimals for fine steps, or to the left of them for coarse ones. Right-click to return to 1, which is no shift. |
| **SHIFT %**, lower display (green) | The ratio including the CV. |
| CV jack | Adds to the ratio. |
| CV knob | Depth of the CV, 0 to 2. |
| **DRY - WET** | Dry/wet mix. |
| **BYPASS** button and jack | Sends the inputs straight to the outputs. |
| Input and output, left and right | Audio. The two sides are independent, and a single input doesn't feed both. |

## Setting the interval

The displays show a frequency ratio, not a percentage or semitones:

| Interval | Down | Up |
|---|---|---|
| Fourth | 0.75 | 1.33 |
| Fifth | 0.67 | 1.5 |
| Octave | 0.5 | 2 |
| Two octaves | 0.25 | 4 |

The CV doesn't track 1 V/octave. With the CV knob at 1, each volt adds 0.2 to the ratio, so with the display at 1, 5 V shifts up an octave.

## Sound

- **Tuning is approximate.** Shifts are usually 10 to 50 cents off, by an amount that depends on the input pitch and the sample rate. Bass notes shifted by an octave can be more than a semitone off. Small shifts are more accurate.
- **The level flutters.** Shifted sounds vary in level by up to a third, slowly for small shifts and quickly for large ones.
- **The wet signal is about 20 ms late**, even with no shift. At intermediate DRY - WET settings, a small shift gives a chorus effect, and no shift gives a comb filter.

## Gotchas

- **The BYPASS jack responds to any voltage other than 0**, and needs to return to exactly 0 before it works again. Use a clean trigger that rests at 0 V.
- **The inputs are mono.** Only the first channel of a polyphonic cable is used.

[STKPitchShifter in the VCV Library](https://library.vcvrack.com/NYSTHI/STKPitchShifter)
