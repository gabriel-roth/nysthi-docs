# BIGBUTTON

**Tags:** [Controller](../TAGS.md#controller), [Dual](../TAGS.md#dual), [Switch](../TAGS.md#switch)

BIGBUTTON is two large on-screen buttons for use in performance. Each can send triggers, or switch a gate and a signal on and off.

The two halves are identical and independent. The jacks along the top belong to the upper button, and the jacks along the bottom to the lower one.

![BIGBUTTON panel](images/BIGBUTTON.png)

*The upper button is in trigger mode, the default. The lower one is in gate mode and switched on, which turns it red.*

## Controls

The jacks aren't labeled. From left to right in each row:

| Jack | Function |
|---|---|
| Trigger input (orange) | Does the same as clicking the button. |
| Trigger output (red) | Sends a short 10 V trigger at every click. |
| Signal input (blue and white, light center) | The signal to switch. |
| Signal output (blue and white, dark center) | The switched signal. Gate mode only. |
| Gate output (yellow) | 10 V while on. Gate mode only. |

## Modes

| Mode | Each click or incoming trigger |
|---|---|
| Trigger (default) | Sends one trigger. The gate and signal outputs stay at 0 V. |
| Gate | Toggles on or off. While on, the gate output is at 10 V and the signal input passes to the signal output unchanged. The trigger output fires both times. |

## Menu

Right-click the gray strip at the top or bottom of the panel. The big buttons don't open the menu.

- **BUTTON 1 AS GATE**, **BUTTON 2 AS GATE:** puts the upper or lower button in gate mode.

<!-- bugs
## Bugs

- **Initialize can leave a gate stuck on.** If a button is on when you choose Initialize, its gate output stays at 10 V. Click the button once to clear it.
-->

## Gotchas

- **Gate mode isn't momentary.** Releasing the mouse doesn't turn the button off, and neither does the end of an incoming gate.
- **Everything is off when a patch opens.** The mode is saved, but not whether the button was on.
- **The signal path is mono and switches without a fade**, so audio can click.

[BIGBUTTON in the VCV Library](https://library.vcvrack.com/NYSTHI/BIGBUTTON)
