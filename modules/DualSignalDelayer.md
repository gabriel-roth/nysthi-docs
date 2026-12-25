# DualSignalDelayer Dual Signal Delay

**Tags:** [Delay](../TAGS.md#delay), [Dual](../TAGS.md#dual)

DualSignalDelayer is two independent delays for audio or CV, each up to 2 seconds long, or 4 seconds with CV. Each one plays its input back once at the same level, with no feedback and no mix control.

For delays with feedback, see [DualFeedbackEcho](DualFeedbackEcho.md), [µDELAY](DL.md), or [XattoDelayer](XattoTime.md).

![DualSignalDelayer Dual Signal Delay panel](images/DualSignalDelayer.png)

*DELAY1 is set to 500 ms and DELAY2 to 1500 ms.*

## Controls

DELAY1 and DELAY2 are identical.

| Control | Function |
|---|---|
| **IN** | The signal to delay, audio or CV. |
| **TIME** | Delay time, 0 to 2000 ms. The middle is 1000 ms. |
| **CV** | Multiplies the time. See below. |
| **OUT** | The delayed signal, at the same level as the input. |

## Time CV

With a cable in CV, the voltage multiplies the TIME setting. 5 V gives the time set by the knob.

| CV | With TIME at 2000 ms | With TIME at 1000 ms |
|---|---|---|
| 0 V | No delay | No delay |
| 1 V | 400 ms | 200 ms |
| 5 V | 2000 ms | 1000 ms |
| 10 V | 4000 ms | 2000 ms |

Negative voltages act like positive ones, so a bipolar LFO sweeps the time down and up twice per cycle. To modulate around the knob setting, offset the LFO by 5 V.

<!-- bugs
## Bugs

- **TIME at its default position, the middle, gives 500 ms instead of 1000 ms.** This lasts until you move the knob, and it happens again whenever you open a patch saved with TIME exactly at the middle. Set the knob slightly off the middle.
-->

## Gotchas

- **Polyphonic cables are mixed to mono.**
- **Unplugging IN freezes the output.** The output stays at its last voltage, and anything still in the delay is lost. To let it play out, silence the source instead of pulling the cable.

[DualSignalDelayer Dual Signal Delay in the VCV Library](https://library.vcvrack.com/NYSTHI/DualSignalDelayer)
