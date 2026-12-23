# MultiVoltimetro

**Tags:** [Polyphonic](../TAGS.md#polyphonic), [Utility](../TAGS.md#utility), [Visual](../TAGS.md#visual)

MultiVoltimetro is 16 digital voltmeters with five decimals. It can also catch the lowest and highest voltage in each row, merge its rows into one polyphonic cable, and sort them by voltage. [GraphicMeter](GraphicMeter.md) shows the same thing as bars.

![MultiVoltimetro panel](images/MultiVoltimetro.png)

*A four-channel cable in the first input fills rows 1 to 4. Rows 6 and 8 have their own cables. Positive voltages are green, and negative voltages are red.*

## Controls

| Control | Function |
|---|---|
| **MINMAX MODE** | Shows the lowest and highest voltage in each row instead of the current one. The button is lit while it's on. |
| **MINMAX RESET** (button, jack) | Starts the minimum and maximum over from the current voltage in every row. |
| Left jacks | Inputs for rows 1 to 16. |
| Right jacks | Outputs. Each sends the voltage of its row. Output 1 can carry all of them. See below. |

The channels of a polyphonic cable fill the rows downward from the input it's patched to. A cable in a lower row takes over from there: with three channels in row 1 and one cable in row 2, row 2 shows that cable. Rows without a signal are blank.

## Minimum and maximum

In this mode, each row shows its minimum after "m" and its maximum after "M". Every sample is checked, so it catches audio peaks and spikes that are too short to see otherwise. The outputs still pass the current voltage.

Nothing is recorded while the mode is off. When you turn it on again, the old values are still there, so press MINMAX RESET to start a new measurement. The values aren't saved with the patch.

## Merging and sorting

Output 1 carries the voltages of all the active rows as one polyphonic cable, in order and without gaps. With signals in rows 1 to 3 and 10 to 12, it has six channels.

With sorting on, the voltages are rearranged among the active rows, lowest first by default. The display and all the outputs follow the sorted order, so you can sort a chord into ascending notes.

## Menu

| Item | Function |
|---|---|
| **Port 1 Out is POLY for all active values** | On by default. Off, output 1 sends only the first row. |
| **Sort poly voltages** | Sorts the active rows by voltage. |
| **Sort voltages ascending** | On by default. Off, the highest voltage comes first. |

<!-- bugs
## Bugs

- **Output 1 stays polyphonic when you turn off its poly option.** The first channel is correct, but the others freeze at their last voltages. Unplug the cable from output 1 and patch it again.
-->

## Gotchas

- **Above 1,000 V or below −1,000 V, the last digit is cut off.**

[MultiVoltimetro in the VCV Library](https://library.vcvrack.com/NYSTHI/MultiVoltimetro)
