# SlimDualFixedVoltageSource

**Tags:** [Dual](../TAGS.md#dual), [Utility](../TAGS.md#utility)

SlimDualFixedVoltageSource outputs two steady voltages that you type in. It's two rows of [FixedVoltageSource](FixedVoltageSource.md) in a 1 HP panel, with voltage 1 in the upper half and voltage 2 in the lower half. The numbers are written sideways, reading from bottom to top.

![SlimDualFixedVoltageSource panel](images/SlimDualFixedVoltageSource.png)

*Voltage 1 is 5 V and voltage 2 is −1 V. The upper output carries both, as a two-channel cable.*

## Controls

| Control | Function |
|---|---|
| Upper blue jack | Voltage 1 on channel 1 and voltage 2 on channel 2. Voltage 1 alone if the menu is set to Monophonic. |
| Upper yellow jack | Gate for the upper output, including both channels. |
| Lower blue jack | Voltage 2. Always mono. |
| Lower yellow jack | Gate for the lower output only. |
| Numbers | Click one and type a voltage. It takes effect as you type. Default 0. |

With a cable in a gate jack, that output carries its voltage only while the gate is at 10 V or more, and 0 V otherwise. With nothing patched, it's always on.

## Menu

**Polyphony channels** sets the upper output to **Monophonic** or **2** channels (default).

<!-- bugs
## Bugs

- **Initialize gives the upper output 16 channels**, 14 of them at 0 V. Choose **2** or **Monophonic** in the menu afterward. Reopening the patch also brings it back to 2.
- **Erasing a number doesn't set it to 0.** The display shows a dim 0.0, but the output keeps the last voltage until you type a new one or reopen the patch. Type 0 instead.
-->

## Gotchas

- **The upper output is polyphonic in a new module.** Choose **Monophonic** if the receiving module does something different with a polyphonic cable.
- **The gates need a full 10 V.** A 5 V or 8 V gate never turns a voltage on.
- **Use a period for decimals.** `1,5` is read as 1. Text that isn't a number gives 0 V.

[SlimDualFixedVoltageSource in the VCV Library](https://library.vcvrack.com/NYSTHI/SlimDualFixedVoltageSource)
