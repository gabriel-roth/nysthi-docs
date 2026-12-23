# Bridges

**Tags:** [Dual](../TAGS.md#dual), [Random](../TAGS.md#random), [Switch](../TAGS.md#switch)

Bridges has two on/off switches for audio or CV. In trigger mode, each trigger opens or closes a bridge with a probability you set. In gate mode, a gate holds it open. A one-shot option locks a bridge after it changes once.

![Bridges panel](images/Bridges.png)

*Bridge 1 is in trigger mode. It has opened, and its red light shows that the one-shot is used up. Bridge 2 is in gate mode and closed.*

## Controls

Both bridges have the same controls. The unlabeled white jacks at the top are the signal input and output, and the light between them is on when the bridge is open.

| Control | Function |
|---|---|
| **GATE MODE** | Lit: gate mode. Off (default): trigger mode. |
| **GATE IN** (button and jack) | Opens and closes the bridge in gate mode. The button works only while the jack is unpatched. |
| **TAP - TRIG IN** | In trigger mode, opens the bridge if it's closed and closes it if it's open. |
| **PROBABILITY** | Chance that a trigger has an effect. Default 0.5, or 50%. The jack adds 0.1 per volt. |
| **ONE SHOT** (button and jack) | When lit, the bridge changes once and then ignores triggers until you reset it. The red light means it's locked. |
| **RESET** (button and jack) | Closes the bridge and unlocks the one-shot. |
| **GLOBAL RESET** | Resets both bridges. |
| **SMOOTH** | Length of a fade that removes clicks when a bridge opens or closes, up to 2 ms. Default: no fade. |

PROBABILITY, ONE SHOT, and RESET have no effect on a bridge in gate mode.

## Menu

- **Invert bridge mode**: a bridge passes the signal when it would normally block it, and the other way around. The lights show the actual state.
- **Return last value**: a closed bridge holds the last voltage that passed through it instead of going to 0 V. With this on, it works as a track and hold.

<!-- bugs
## Bugs

- **Bridge 2 doesn't close until bridge 1 has been used.** After you open a patch, bridge 2 opens normally but then keeps passing the signal, though its light goes off. Once bridge 1 has opened, bridge 2 works. If you need only one bridge, use bridge 1. If you need both, tap bridge 1 open once after you load the patch.
-->

## Gotchas

- **GATE IN needs a 10 V gate.** Bridge 1 opens above 9 V, and bridge 2 above 8 V. A 5 V gate does nothing. Bridge 1 closes below 1 V, and bridge 2 below 2 V.
- **Trigger mode always starts closed.** Whether a bridge was open isn't saved, and neither is ONE SHOT.
- **TRIG IN must return to 0 V or below** before it responds again.
- **Every input is mono.**

[Bridges in the VCV Library](https://library.vcvrack.com/NYSTHI/Bridges)
