# 208 pulser

**Tags:** [Clock generator](../TAGS.md#clock-generator), [Dual](../TAGS.md#dual), [Hardware clone](../TAGS.md#hardware-clone)

208 pulser is a pair of independent trigger delays modeled on the pulser of the Buchla 208, the sound module of the Music Easel. A trigger starts the timer, which sends a pulse when the period ends. With **self** on, each pulse restarts the timer, so it runs as a voltage-controlled clock, from one pulse every 10 seconds to almost 500 a second.

![208 pulser panel](images/b208_pulser.png)

*The top half has self on. Both periods are at their default of 1 second.*

## Controls

| Control | Function |
|---|---|
| **TRIG** (jack and button) | Starts the timer. |
| **self** | On: the timer restarts itself after every pulse. |
| **period** (right slider) | Time from trigger to pulse, 0.002 to 10 seconds. The *top* is shortest. |
| **mod** (left slider) | Depth of the **mod** input. |
| **mod** (jack) | Voltage control of the period. |
| **OUT** | 10 V, 1 ms trigger at the end of the period. |

## Period settings

The panel's numbers are approximate. The slider's tooltip runs from 0 at the bottom to 10 at the top:

<!-- graph: pulser -->
<!-- fold -->
| Tooltip | Panel | Actual period |
|---|---|---|
| 10 | .002 | 0.002 s |
| 9 | | 0.013 s |
| 8 | .02 | 0.037 s |
| 7 | | 0.089 s |
| 6 | .2 | 0.20 s |
| 5 | | 0.46 s |
| 4 | 1 | 1.0 s |
| 3 | | 1.7 s |
| 2 | 3 | 3.0 s |
| 1 | | 5.4 s |
| 0 | 10 | 10 s |

At full mod depth, 1 V moves the period by one row of this table. At half depth (the default), it takes 2 V.

<!-- bugs
## Bugs

- **A self-running pulser doesn't start by itself.** After you turn self on, it needs one trigger to start. The same is true each time you reopen a patch, even though self is still lit. Press the button, or patch a trigger that fires when the patch starts.
-->

## Gotchas

- **Positive voltage makes the period longer.** To shorten it, use a negative voltage. [208 random + inverter](b208_random.md) has an inverter.
- **Triggers that arrive while the timer is running are ignored.**
- **Turning self off doesn't cancel the current period.** One more pulse follows when it ends.
- **TRIG responds to any voltage above 0**, and must return to 0 V or below before it responds again.

[208 pulser in the VCV Library](https://library.vcvrack.com/NYSTHI/b208_pulser)
