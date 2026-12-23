# TZMX FM Operators mixers

**Tags:** [Mixer](../TAGS.md#mixer), [Polyphonic](../TAGS.md#polyphonic)

TZMX is a six-input polyphonic mixer for building DX7-style FM algorithms with the [TZOP](TZOP.md) oscillator. Use it to sum several modulators into another operator's modulation input, or to mix the carriers. It also works as a general-purpose polyphonic mixer for audio or CV.

![TZMX FM Operators mixers panel](images/TZMX.png)

*OP 1, OP 5, and MIX OUT are halfway up, which is unity gain. OP 2 is at −6 dB, OP 3 at +6 dB, and OP 4 is off. OP 6 is at its default, +3 dB.*

## Controls

| Control | Function |
|---|---|
| **OP 1** to **OP 6** (jacks) | Inputs. |
| **OP 1** to **OP 6** (knobs) | Input levels. |
| **MIX OUT** (knob) | Overall level. |
| **MIX OUT** (jack) | The mix. |

All seven knobs have the same range:

<!-- graph: tzmx -->
<!-- fold -->
| Knob | Tooltip | Real level |
|---|---|---|
| Fully left | −96 dB | Silent |
| A quarter | −18 dB | −6 dB (half) |
| Halfway | −6 dB | 0 dB (unity gain) |
| Default | 0 dB | +3 dB |
| Fully right | +6 dB | +6 dB (double) |

## Polyphony

The output has as many channels as the input with the most. A mono input goes only to channel 1; it isn't copied to the other voices.

<!-- bugs
## Bugs

- **The tooltips show the wrong levels**, except at the maximum. Use the table above.
-->

## Gotchas

- **It doubles the signal by default.** The input and output knobs each add 3 dB, so a 5 V signal comes out at 10 V. For unity gain, set both to halfway, where the tooltip says −6 dB.
- **The output is not limited.** Six 10 V signals at the default settings give 120 V.

[TZMX FM Operators mixers in the VCV Library](https://library.vcvrack.com/NYSTHI/TZMX)
