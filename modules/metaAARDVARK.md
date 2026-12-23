# metaAARDVARK

**Tags:** [Clock generator](../TAGS.md#clock-generator), [Hardware clone](../TAGS.md#hardware-clone), [Low-frequency oscillator](../TAGS.md#low-frequency-oscillator), [Noise](../TAGS.md#noise), [Random](../TAGS.md#random), [Sample and hold](../TAGS.md#sample-and-hold)

metaAARDVARK is a clocked random voltage generator based on the random voltage cell of Warren Burt's Aardvark IV. Its random values pass through a simulated vintage digital-to-analog converter, which sets how many different voltages are possible and how unevenly they're spaced. The clock runs up to 8 kHz, so it also works as a noise source and as an LFO.

![metaAARDVARK panel](images/metaAARDVARK.png)

*The clock is set to 4 Hz, and CV raises it to 6 Hz. At 3 bits there are eight possible voltages. With a gain of 0.5 and an offset that CV raises from 1 to 3 V, they run from 3 to about 7.4 V.*

## Controls

Red displays are settings: drag up or down to change them, and right-click to restore the default. Green displays show the value after CV.

| Control | Function |
|---|---|
| **CLOCK OUT** (four jacks) | Trigger, square, rising ramp, and falling ramp, all 0 to 10 V. |
| **Hz** | Clock speed, 0.01 Hz to 8 kHz. Default 10 Hz. |
| **CLK IN** | External clock, which replaces the internal one. The ramps follow its speed. |
| **CLK FM** | Modulates the clock speed. With the knob at maximum, 10 V doubles the speed, −5 V halves it, and −10 V stops the clock. |
| **RESET** (button and purple jack) | Restarts the clock cycle. |
| **RESET** (red jack) | A trigger on each reset, for chaining modules. |
| **VOLTAGE OFFSET** | Adds −15 to 15 V. Default 0. With its CV knob at maximum, CV is added volt for volt. |
| **GAIN** | Multiplies the random voltage by −2 to 2. Default 1. With its CV knob at maximum, 5 V adds 1. |
| **PORTAMENTO** | Smoothing of the SMOOTH output, 0 to 1. Default 1, the slowest. |
| **BITS** | Resolution, 1 to 10 bits. Default 8. |
| **NUM VALUES** | The number of possible voltages at that resolution, 2 to 1,024. |
| **DEV %** | Inaccuracy of the simulated converter, 0 to 20%. Default 2. |
| **STEPPED** | The random voltage, 0 to 10 V before gain and offset. |
| **SMOOTH** | The same voltage with portamento. |
| **PULSE** (knob and jack) | A trigger each time a random voltage is above the knob's level. At 0.25 about three quarters of the clocks produce a trigger, at 0.75 about one quarter. Gain and offset don't affect it. |

The CV knobs are all at 0 in a new module, so CV has no effect until you turn them up.

## Resolution and deviation

The voltages divide the 10 V range evenly: 0 and 5 V at 1 bit, or 0, 2.5, 5, and 7.5 V at 2 bits. The top value is always one step below 10 V.

DEV % simulates resistors that aren't quite the right value, which shifts each voltage by a different amount. At high settings the shifts can reach a volt or more, and the highest voltages can go past 10 V. The pattern of errors is chosen at random. Changing DEV % picks a new one, and so does opening the patch.

## Portamento

<!-- graph: porta -->
<!-- fold -->
| Setting | Time to cover 90% of a jump |
|---|---|
| 0 | 50 ms |
| 0.5 | 0.1 seconds |
| 0.75 | 0.2 seconds |
| 0.9 | 0.5 seconds |
| 1 | 8 seconds |

These times are for a 48 kHz sample rate. At 96 kHz they're half as long.

<!-- bugs
## Bugs

- **The PORTAMENTO CV is inverted.** Positive voltages shorten the portamento and negative ones lengthen it. With the CV knob at maximum, −2.5 V moves the setting from 0.5 to 1. Invert the CV first if you want it the other way around.
- **The RESET output's trigger is only one sample long**, and some modules miss it. Send the original reset signal to the other modules instead of chaining them.
-->

## Gotchas

- **SMOOTH barely moves at the default settings.** Portamento starts at its slowest, so the output hovers around 4 to 5 V. Turn it down to 0.9 or less.
- **The trigger output stays high at clock speeds above 1 kHz.** Its triggers are 1 ms long and run together. Use the square output.
- **A reset gives you a new random voltage only in the second half of the clock cycle.** In the first half, the current voltage stays.
- **CLK IN must return to 0 V or below** before it responds again.
- **Every input is mono.**

[metaAARDVARK in the VCV Library](https://library.vcvrack.com/NYSTHI/metaAARDVARK)
