# Logic AND, OR, XOR, NOT

**Tags:** [Logic](../TAGS.md#logic)

Logic has eight gates: two each of AND, NOT, OR, and XOR. Every input and output has a light.

![Logic AND, OR, XOR, NOT panel](images/Logic.png)

*Each pair shows both results: the first AND, OR, and XOR are on and the second ones are off. The first NOT is off and the second is on.*

## Gates

| Gate | The output is high when |
|---|---|
| **AND** | Both inputs are high. |
| **NOT** | The input is low. |
| **OR** | At least one input is high. |
| **XOR** | Exactly one input is high. |

An input is high at 1 V or more. An unpatched input counts as low, so a NOT with nothing patched is always high.

## Menu

**Use 10 Volts levels** changes the outputs from 5 V, the default, to 10 V. The item then changes to **Use 5 Volts levels**. The setting is saved with the patch.

## Gotchas

- **The outputs are 5 V by default.** Some NYSTHI gate inputs need more than that, such as those on [Infinite Melody](InfiniteMelody.md) and [Bridges](Bridges.md). [GateTrigMerger](GateTrigMerger.md) needs 10 V. Choose 10 V in the menu for these.
- **It isn't suited to audio.** It updates only once every 8 samples.
- **Every input is mono.**

[Logic AND, OR, XOR, NOT in the VCV Library](https://library.vcvrack.com/NYSTHI/Logic)
