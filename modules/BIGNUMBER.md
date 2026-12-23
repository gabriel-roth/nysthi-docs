# BIGNUMBER

**Tags:** [Clock modulator](../TAGS.md#clock-modulator), [Visual](../TAGS.md#visual)

BIGNUMBER counts triggers and shows the count as one large digit. It can count up or down, starting from 0 or 1, and it sends a trigger each time it wraps around, so it also works as a clock divider from 2 to 10.

![BIGNUMBER panel](images/BIGNUMBER.png)

*Counting, after seven pulses.*

## Controls

| Control | Function |
|---|---|
| **ACTIVE** (left jack, button) | Turns counting on or off. The button is lit while counting is on. |
| **ACTIVE** (right jack) | Sends a trigger each time counting is turned on or off. |
| **RESET** (left jack, button) | Returns to the first number. Works even when counting is off. |
| **RESET** (right jack) | Sends a trigger on each reset. |
| **PULSE IN** (button, jack) | Counts one step. |
| **O-F** | Overflow. Sends a trigger on the pulse that wraps the counter back to its first number. |

## Counting

The menu's overflow setting is the last number before the counter wraps. The default is 9.

| Mode | Sequence with overflow on 3 | O-F fires every |
|---|---|---|
| Normal | 0, 1, 2, 3, 0… | 4 pulses |
| Beat count | 1, 2, 3, 1… | 3 pulses |
| Decrement | 3, 2, 1, 0, 3… | 4 pulses |
| Decrement and beat count | 3, 2, 1, 3… | 3 pulses |

To count past 9, patch O-F to PULSE IN on a second BIGNUMBER to its left. The two show tens and units.

## Menu

| Item | Function |
|---|---|
| **Reset to the next CLOCK IN** | RESET waits for the next pulse, which then goes to the first number instead of counting. The display shows "NEXT PULSE RESET / RESET ARMED" until then. Use it to keep a reset in time with the clock. |
| **PULSE IN DECREMENT MODE** | Counts down. RESET goes to the highest number. |
| **BEAT COUNT MODE** | Starts at 1 instead of 0. The display shows the tenth beat as 0. |
| **Overflow on 0** to **9** | The highest number. In beat count mode, 0 means 10. |

<!-- bugs
## Bugs

- **Any voltage other than 0 V triggers the inputs, and they don't recover until the voltage is exactly 0 V.** A negative or tiny voltage counts as a pulse, and a gate that rests slightly above 0 V counts only once. Clean up such signals with a comparator or Schmitt trigger first.
-->

## Gotchas

- **If you lower the overflow number below the current count, the next pulse wraps to the first number.**

[BIGNUMBER in the VCV Library](https://library.vcvrack.com/NYSTHI/BIGNUMBER)
