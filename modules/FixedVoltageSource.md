# FixedVoltageSource

**Tags:** [Polyphonic](../TAGS.md#polyphonic), [Utility](../TAGS.md#utility)

FixedVoltageSource outputs 16 steady voltages that you type in. Each has its own gate input to turn it on and off, and an output at the top gives the sum of all 16. The first output can also carry all 16 voltages in one polyphonic cable: for example, 0, 0.3333, and 0.5833 V make a major triad at a 1 V/oct input.

For just one or two voltages, [SlimFixedVoltageSource](SlimFixedVoltageSource.md) and [SlimDualFixedVoltageSource](SlimDualFixedVoltageSource.md) take less space.

![FixedVoltageSource panel](images/FixedVoltageSource.png)

*Sixteen voltages typed in. With the default menu setting, the first row's output carries all of them.*

## Basic use

1. Click a number and type a voltage. It takes effect as you type.
2. Take it from the blue jack at the right end of the row.

## Controls

| Control | Function |
|---|---|
| Numbers | The 16 voltages. Default 0. Negative values and decimals are fine. |
| Yellow jack in each row | Gate. With a cable in it, the row outputs its voltage only while the gate is at 10 V or more, and 0 V otherwise. With nothing patched, the row is always on. |
| Blue jack in each row | That row's voltage. The first row's output is polyphonic: see *Polyphony*. |
| **GATE - GLOBAL - VOLTAGE** (yellow jack) | Gate for the sum. Works like the others. It doesn't affect the 16 rows. |
| **GATE - GLOBAL - VOLTAGE** (blue jack) | The sum of all rows that are on. |

## Polyphony

In a new module, the first output has 16 channels, with row 1 on channel 1, row 2 on channel 2, and so on. The first row's gate turns all of its channels on and off; the other rows' gates affect only their own outputs. The other outputs are always mono.

## Menu

**Polyphony channels** sets how many channels the first output has, from **Monophonic** to **16** (default).

**PREFILL COMMANDS** replace the numbers with a ready-made set:

| Command | Values |
|---|---|
| **SEMITONES** | 0 to 1.25 V in semitones (1/12 V) |
| **VOLTAGES from -6v** | −6 to 9 V in steps of 1 V |
| **VOLTAGES from 0v** | 0 to 15 V in steps of 1 V |
| **Doubling VOLTAGES from 0.0625v** | 0.0625, 0.125, 0.25 … 2048 V |
| **Doubling VOLTAGES from 1v** | 1, 2, 4 … 32768 V |
| **Constants π, 2π, e, √2, 1/√2, φ** | These six numbers in rows 1 to 6. The other rows don't change. |

<!-- bugs
## Bugs

- **Erasing a number doesn't set it to 0.** The row keeps outputting the last voltage while the field is empty, and drops to 0 V when you reopen the patch. Type 0 instead.
-->

## Gotchas

- **Gates need a full 10 V.** A 5 V or 8 V gate never turns a row on. Amplify it first, for example with [ConstAddMult](ConstAddMult.md).
- **The first output is polyphonic even if you only want one voltage.** Set **Polyphony channels** to **Monophonic** if the receiving module does something different with a polyphonic cable.
- **The voltage follows every keystroke.** On the way to 12, it passes through 1. Edit with the sound down if that matters.
- **Use a period for decimals.** `1,5` is read as 1. Text that isn't a number gives 0 V.
- **Voltages are not limited**, and the doubling sets go far above what most modules expect.

[FixedVoltageSource in the VCV Library](https://library.vcvrack.com/NYSTHI/FixedVoltageSource)
