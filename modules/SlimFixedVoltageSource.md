# SlimFixedVoltageSource

**Tags:** [Utility](../TAGS.md#utility)

SlimFixedVoltageSource outputs one steady voltage that you type in. It's a single row of [FixedVoltageSource](FixedVoltageSource.md) in a narrow panel. The number is written sideways, reading from bottom to top.

![SlimFixedVoltageSource panel](images/SlimFixedVoltageSource.png)

*Set to output 2.5 V.*

## Controls

| Control | Function |
|---|---|
| Blue jack | The voltage. Always mono. |
| Yellow jack | Gate. With a cable in it, the module outputs its voltage only while the gate is at 10 V or more, and 0 V otherwise. With nothing patched, it's always on. |
| Number | Click it and type a voltage. It takes effect as you type. Default 0. |

<!-- bugs
## Bugs

- **Erasing the number doesn't set it to 0.** The display shows a dim 0.0, but the output keeps the last voltage until you type a new one or reopen the patch. Type 0 instead.
-->

## Gotchas

- **The gate needs a full 10 V.** A 5 V or 8 V gate never turns the voltage on.
- **Use a period for decimals.** `1,5` is read as 1. Text that isn't a number gives 0 V.

[SlimFixedVoltageSource in the VCV Library](https://library.vcvrack.com/NYSTHI/SlimFixedVoltageSource)
