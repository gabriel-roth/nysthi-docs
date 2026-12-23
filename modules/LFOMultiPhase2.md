# LFOMultiPhase2

**Tags:** [Low-frequency oscillator](../TAGS.md#low-frequency-oscillator), [Polyphonic](../TAGS.md#polyphonic)

LFOMultiPhase2 is [LFOMultiPhase](LFOMultiPhase.md) with six outputs 60° apart instead of eight outputs 45° apart, for dividing a cycle by three or six. That page has more detail on each control, and on [typing a frequency](LFOMultiPhase.md#typing-a-frequency).

![LFOMultiPhase2 panel](images/LFOMultiPhase2.png)

*A falling sawtooth at 1 Hz.*

## Controls

| Control | Function |
|---|---|
| Wave knob (top right) | Sine, triangle, falling sawtooth, or square. |
| **CV** (jack and knob, top) | CV for the wave. |
| **DISCRETE / MORPH** | Switches between waves, or blends them. |
| **UNI / BI** | 0 to 10 V, or −5 to 5 V. |
| **TAP SYNC** (button and jack) | Restarts the cycle. |
| **TAP TRIG** (button and jack) | Sets the frequency from the time between taps or triggers. |
| Yellow-green field | Type a frequency in Hz, or a tempo such as `120 bpm`. |
| **FREQ** | 0 to 50 Hz. Default 0.5 Hz. |
| **FINE** | Changes the frequency by up to 1% either way. |
| **x10 / x1** | x10 multiplies the frequency by ten. |
| **FM IN** (knob and jack) | CV for the frequency, 1 V/octave with the knob all the way up. |
| **PW** (left knob) | Pulse width, 5% to 95%. Works on every wave. |
| **PWM** (right knob and jack) | CV for the pulse width. |
| **0°** to **300°** | The wave at six phases. |
| **CV-VCA-FREE-PHASE** | A seventh output with adjustable phase. From left to right: phase CV input, CV amount, phase, and output. |
| **SCALE** | Level of all outputs. |
| **OFFSET** | Adds −10 to 10 V to all outputs. |

Like LFOMultiPhase, it can drive a [BZ-MAPPER](BZ-MAPPER.md) placed directly to its right, with no cable, so that you can draw your own LFO shape. Leave BZ-MAPPER's IN unpatched.

## Menu

| Item | Function |
|---|---|
| **USE -10v to 10V BIPOLAR mode** | Doubles the BI range to −10 to 10 V. Off by default. |
| **Set Output 1 to Poly 6** | The 0° output carries all six phases on one polyphonic cable. Off by default. |

<!-- bugs
## Bugs

- **TAP TRIG gets the tempo wrong at first,** and is right only after about eleven steady taps. Type the tempo instead, or patch in a clock and let it run.
-->

## Gotchas

The [gotchas for LFOMultiPhase](LFOMultiPhase.md#gotchas) all apply here.

[LFOMultiPhase2 in the VCV Library](https://library.vcvrack.com/NYSTHI/LFOMultiPhase2)
