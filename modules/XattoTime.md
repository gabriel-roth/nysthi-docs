# XattoDelayer

**Tags:** [Delay](../TAGS.md#delay), [Effect](../TAGS.md#effect), [Quad](../TAGS.md#quad)

XattoDelayer is four identical, independent delays with exact times, from 0.01 ms to 10 seconds. The times are set as numbers, by CV, or from a clock, and the delays work on both audio and CV.

Each delay has a second input with its own attenuverter, meant for cross-patching: for example, the output of delay 2 back into delay 1.

![XattoDelayer panel](images/XattoTime.png)

*Four delays at 125, 250, 375, and 500 ms. From top to bottom: feedback at half; negative feedback, which inverts every other repeat; a single echo, fully wet; and high feedback with the second input turned up.*

## Controls

The four sections are the same.

| Control | Function |
|---|---|
| **IN** | Audio or CV input. |
| **IN2-GAIN** jack and knob | A second input, added to IN, with an attenuverter from −1 to +1. Default 0. |
| **DRY-WET** | Dry/wet mix. Default half. |
| **MSEC DELAY** | Delay time in milliseconds, 0.01 to 9999.99. Default 100. |
| **CV** | Changes the time. See *Time CV*. |
| **FB** | Feedback, −0.9999 to +0.9999. Negative values invert every other repeat. The default, in the middle, is no feedback. |
| **CLK** | Sets the time from a clock. |
| **x** | Multiplies the clocked time, 0.01 to 99.99. Default 1. |
| **OUT** | The dry/wet mix. |

To change a number, drag up or down on it. The digit where you start sets the step: the rightmost digit is the finest, and each digit to the left moves ten times faster.

## Clocking the time

Patch a clock to CLK. The delay becomes the time between pulses × the multiplier: with a pulse every 250 ms, a multiplier of 3 gives 750 ms. The result appears in MSEC DELAY and stays there when you unplug the clock.

It takes four pulses to set the time, and three to follow a tempo change. CLK does nothing while a cable is in CV.

## Time CV

CV starts from the time in MSEC DELAY. The menu sets how voltage changes it, for all four delays at once. Voltages below 0 V are ignored.

<!-- graph: xatto -->

| Mode | Effect | 100 ms with 1 V | With 2 V |
|---|---|---|---|
| **Exponential** (default) | Halves the time for every volt | 50 ms | 25 ms |
| **Inverse Exponential** | Doubles the time for every volt | 200 ms | 400 ms |
| **Logaritmic** | Adds a lot at first, then less and less | 3.1 s | 4.9 s |
| **Linear** | Adds 10 s for every volt | 10.1 s | 20.1 s |

In Exponential mode, a very short delay with high feedback is a resonator that tracks 1 V/octave.

CV can take the time past what the display allows, up to 40 seconds at a 48 kHz sample rate. In Linear mode, the first 4 volts cover all of that, so attenuate the CV well.

## Menu

**Delay CV Input Mapping Modes** picks one of the four modes above.

<!-- bugs
## Bugs

- **Unplugging CV leaves the delay at the last CV value**, while the display shows something else. Change MSEC DELAY to correct it, or bring the CV to 0 V before unplugging.
- **Right-clicking MSEC DELAY changes the number but not the delay.** Drag the number to make the two agree.
-->

## Gotchas

- **High feedback can get very loud.** There's no limiter. With FB at maximum, a steady 5 V tone that matches the delay time can reach 240 V in a second.
- **The clock must return fully to 0 V between pulses**, or CLK never responds.
- **Only the first channel of a polyphonic cable is used.**
- **The display doesn't show the effect of CV.** It keeps showing the starting time.

[XattoDelayer in the VCV Library](https://library.vcvrack.com/NYSTHI/XattoTime)
