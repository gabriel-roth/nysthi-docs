# Bivio

**Tags:** [Random](../TAGS.md#random), [Switch](../TAGS.md#switch)

Bivio has three probabilistic signal switches. **BIVIO 1** and **BIVIO 2** send one input to one of two outputs. **OIVIB 3** is the reverse, and sends one of two inputs to one output. Each trigger can switch the path, with a probability you set. A one-shot option locks a switch after it changes once.

![Bivio panel](images/Bivio.png)

*BIVIO 1 has switched to its second output and is locked by its one-shot. BIVIO 2 is on its first output. OIVIB 3 is on its second input.*

## Controls

The three switches have the same controls. The jacks at the top are the signal inputs and outputs, and the lights show which path is in use.

| Control | Function |
|---|---|
| **TAP TRIG** (button and orange jack) | Triggers the switch. |
| **CHAIN** | A trigger for each one received, whether or not the path changed. Patch it to another switch's TRIG to trigger both together. It stops while the one-shot is locked. |
| **PROBABILITIES** | Chance of switching. Default 0.5, or 50%. The jack adds 0.1 per volt. |
| **RESET** (button and jack) | Returns to the first path and unlocks the one-shot. |
| **ONE-SHOT** (button and jack) | When lit, the path changes once and then stays until you reset it. The red light means it's locked. |
| **GLOBAL RESET** | Resets all three. |

## Menu

**Unselected Voltage Output** sets what the unused output of BIVIO 1 and 2 does:

- **Last Voltage** (default): holds the last voltage it passed.
- **0 Volts**: goes to 0.

**Probability mode** sets the meaning of PROBABILITIES:

| Mode | At 0 | At 0.25 | At 1 |
|---|---|---|---|
| **A/B switching** (default) | Never switches | Switches on a quarter of triggers, and spends equal time on both paths | Alternates |
| **A/B routing** | Always takes the first path | Takes the second path a quarter of the time | Always takes the second path |

In routing mode, the current path makes no difference.

## Gotchas

- **The unused output holds a voltage by default.** With audio, that can leave a DC offset and cause a click. With gates, the output can stay high. Choose 0 Volts in the menu for both.
- **The path isn't saved.** Each switch starts on its first path when you open a patch. ONE-SHOT and the menu settings are saved.
- **Every input is mono.**

[Bivio in the VCV Library](https://library.vcvrack.com/NYSTHI/Bivio)
