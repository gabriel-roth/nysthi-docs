# LFOMultiPhase

**Tags:** [Low-frequency oscillator](../TAGS.md#low-frequency-oscillator), [Polyphonic](../TAGS.md#polyphonic)

LFOMultiPhase is an LFO with eight outputs spaced 45° apart, plus a ninth with adjustable phase. The waveform can be switched or morphed, pulse width works on every waveform, and the frequency can be typed in Hz or as a tempo, tapped, or taken from a clock.

[LFOMultiPhase2](LFOMultiPhase2.md) is the same module with six outputs 60° apart.

![LFOMultiPhase panel](images/LFOMultiPhase.png)

*A triangle wave at 1 Hz.*

## Controls

| Control | Function |
|---|---|
| Wave knob (top right) | Sine, triangle, falling sawtooth, or square. The four lights show the choice. |
| **CV** (jack and knob, top) | CV for the wave. With the knob all the way up, 5 V moves one wave to the right. |
| **DISCRETE / MORPH** | DISCRETE switches from one wave to the next. MORPH blends between neighbors, and the last quarter of the wave knob blends the square back into a sine. |
| **UNI / BI** | UNI: 0 to 10 V. BI: −5 to 5 V. Starts at BI. |
| **TAP SYNC** (button and jack) | Restarts the cycle. |
| **TAP TRIG** (button and jack) | Sets the frequency from the time between taps or triggers. <!-- bugs: See *Bugs*. --> |
| Yellow-green field | Type a frequency. See below. |
| **FREQ** | 0 to 50 Hz. Default 0.5 Hz. |
| **FINE** | Changes the frequency by up to 1% either way. |
| **x10 / x1** | x10 multiplies the frequency by ten, for up to 500 Hz. |
| **FM IN** (knob and jack) | CV for the frequency. The knob starts at zero; all the way up, it is 1 V/octave. |
| **PW** (left knob) | Pulse width, 5% to 95%. |
| **PWM** (right knob and jack) | CV for the pulse width. With the knob all the way up, 5 V moves it from the middle to the end. |
| **0°** to **315°** | The wave at eight phases. Each output is ahead of the 0° output by the number of degrees shown. |
| **CV-VCA-FREE-PHASE** | The ninth output. From left to right: phase CV input, CV amount, phase (0 to 360°), and output. |
| **SCALE** | Level of all outputs. Default full. |
| **OFFSET** | Adds −10 to 10 V to all outputs, after SCALE. |

On waves other than the square, PW stretches one half of the cycle and squeezes the other.

With the ninth output's CV amount all the way up, 10 V moves the phase through a full 360°.

## Typing a frequency

Click the yellow-green field and type. A plain number is in Hz. You can also give a tempo:

| Typed | Meaning | Result |
|---|---|---|
| `2` | Hz | 2 Hz |
| `120 bpm` or `120 qpm` | One cycle per quarter note | 2 Hz |
| `120 epm` | One cycle per eighth note | 4 Hz |
| `120 spm` | One cycle per sixteenth note | 8 Hz |

The x10 switch multiplies this frequency too.

## With BZ-MAPPER

Put [BZ-MAPPER](BZ-MAPPER.md) directly to the right to draw your own LFO shape. It reads the LFO's phase without a cable and plays its curve once per cycle. Leave BZ-MAPPER's IN unpatched.

## Menu

| Item | Function |
|---|---|
| **USE -10v to 10V BIPOLAR mode** | Doubles the BI range to −10 to 10 V. Doesn't affect UNI. Off by default. |
| **Set Output 1 to Poly 8** | The 0° output carries all eight phases on one polyphonic cable. The other outputs still work. Off by default. |

<!-- bugs
## Bugs

- **TAP TRIG gets the tempo wrong at first.** It counts the time before your first tap as if it were a beat, so tapping four or five times can give a frequency far too low, or too high in a newly added module. It's right after about eleven steady taps. It's easier to type the tempo, or to patch in a clock and let it run.
-->

## Gotchas

- **Tapping or triggering moves the FREQ knob.** TAP TRIG matches the clock's frequency but not its phase. To line them up, patch the clock to TAP SYNC as well.
- **Leave x10 / x1 at x1 when you use TAP TRIG.** At x10, the LFO runs ten times faster than you tap.
- **The TAP SYNC and TAP TRIG buttons don't work while their jacks are patched.**
- **It aliases as an oscillator.** FM IN can push it into the audio range and it tracks 1 V/octave, but above roughly 800 Hz the sawtooth has clearly audible aliasing.
- **OFFSET can take the outputs well outside Rack's usual range,** up to 20 V.

[LFOMultiPhase in the VCV Library](https://library.vcvrack.com/NYSTHI/LFOMultiPhase)
