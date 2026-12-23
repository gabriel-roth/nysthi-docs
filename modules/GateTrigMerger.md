# GateTrigMerger

**Tags:** [Logic](../TAGS.md#logic), [Quad](../TAGS.md#quad), [Utility](../TAGS.md#utility)

GateTrigMerger has four groups, each of which merges up to four gates or triggers into one output. The inputs are added together, and the output is 10 V while the sum is at least 10 V and 0 V otherwise.

![GateTrigMerger panel](images/GateTrigMerger.png)

*Four groups, each with four inputs and one output.*

## Controls

| Control | Function |
|---|---|
| **IN** (four per group) | Gates or triggers. |
| **OUT** | The merged gates, at 0 or 10 V. |

The groups in the gate and trigger colors work the same way.

## Gotchas

- **A 5 V gate doesn't get through on its own.** Because the voltages are added, two 5 V gates produce an output only while they overlap, like an AND. Use 10 V gates, or boost weaker ones first with a utility such as [Scale and Offset](ScaleOffset.md). [Logic](Logic.md) has OR gates that accept 1 V or more.
- **Overlapping triggers merge into one.** The output stays high until the last one ends, so the module after it sees a single trigger.
- **A negative voltage at one input can block the others.** 10 V and −5 V add up to 5 V, which isn't enough.
- **Every input is mono.**

[GateTrigMerger in the VCV Library](https://library.vcvrack.com/NYSTHI/GateTrigMerger)
