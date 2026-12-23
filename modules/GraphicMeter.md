# GraphicMeter

**Tags:** [Polyphonic](../TAGS.md#polyphonic), [Visual](../TAGS.md#visual)

GraphicMeter shows 16 voltages as horizontal bars. It's quick to read when you want to compare many CVs, such as the channels of a polyphonic cable. Each row passes its signal through, so you can insert it in a patch. For exact numbers, use [MultiVoltimetro](MultiVoltimetro.md).

![GraphicMeter panel](images/GraphicMeter.png)

*A 16-channel cable in the first input, with voltages from −10 V to +10 V.*

## Controls

| Control | Function |
|---|---|
| Left jacks | Inputs for rows 1 to 16. A polyphonic cable in the first input fills the rows below with its channels. |
| Right jacks | Outputs. Output 1 passes the first input, including all its channels. Outputs 2 to 16 send the voltage shown in their row. |

A cable in inputs 2 to 16 replaces whatever the polyphonic cable sends to that row. Only its first channel is used.

## Reading the bars

The scale at the top is linear and in volts. By default it runs from −10 to +10 V with 0 V in the middle. Positive voltages extend to the right in green, and negative voltages to the left in red. Voltages beyond the scale show as a full bar.

The bars show the voltage at the moment the screen is drawn, with no averaging or peak hold, so audio signals flicker.

## Menu

| Item | Function |
|---|---|
| **1 Volt Scale**, **10 Volts Scale**, **100 Volts Scale** | The voltage at the end of the scale. Default 10 V. |
| **UNIPOLAR MODE** | Puts 0 V at the left edge. Negative voltages show nothing. |
| **USE ABSOLUTE VALUES** | Shows negative voltages as positive, in green. With UNIPOLAR MODE, every voltage then uses the full width. |

<!-- bugs
## Bugs

- **The scale returns to 10 V when you reopen the patch.** Choose it again from the menu. The other two settings are restored.
-->

## Gotchas

- **Output 1 doesn't collect the rows.** It carries only the cable in input 1, even when other inputs replace some rows. MultiVoltimetro's first output does collect them.

[GraphicMeter in the VCV Library](https://library.vcvrack.com/NYSTHI/GraphicMeter)
