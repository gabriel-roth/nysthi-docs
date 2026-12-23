# Strummer

**Tags:** [Delay](../TAGS.md#delay), [Utility](../TAGS.md#utility)

Strummer turns one trigger into six, spaced slightly apart like the strings of a strummed guitar chord. The time between strings can be set by hand or by CV. A strum can go down (string 1 to string 6) or up (6 to 1), and each string has its own trigger input that starts the strum from there.

![Strummer panel](images/Strummer.png)

*A slow downward strum, with the strings 0.25 seconds apart. String 5 has just played.*

## Basic use

1. Patch the six **OUT** jacks to six envelopes or trigger inputs.
2. Set **STRUM TIME** by dragging the display.
3. Patch a short trigger to the **STRUM GLOBAL** TRIG jack, or press its TAP button.

## Controls

| Control | Function |
|---|---|
| **STRUM MODE: DOWN** (jack and button) | Strums from string 1 to 6. The default. |
| **STRUM MODE: UP** (jack and button) | Strums from string 6 to 1. |
| **STRUM MODE: ALTERNATE** (jack and button) | Switches between down and up. |
| **STRUM TIME** display | Time between one string and the next, from 0 to 9.999 seconds. Default 0.010. At 0, all six fire together. |
| **STRUM TIME** jack and knob | CV for the strum time, and its amount. See below. |
| **STRUM GLOBAL**: TRIG, TAP | Starts a full strum. |
| **STRUM GLOBAL**: OUT | A trigger at the start of each full strum. |
| **1** to **6**: TRIG, TAP | Starts a strum from this string. With DOWN, string 4 plays 4, 5, and 6. With UP, it plays 4, 3, 2, and 1. |
| **1** to **6**: OUT | The trigger for this string. |

Drag the display up or down. The farther right you start, the finer the change. Right-click it to return to 0.010.

A new strum that starts before the last one has finished replaces it.

To alternate down and up strums, patch the same trigger to ALTERNATE and to STRUM GLOBAL. The first strum goes up.

## CV for the strum time

A cable in the STRUM TIME jack overrides the display. With the knob all the way up, 1 V sets 0.1 seconds and 10 V sets 1 second; lower knob settings shorten the time in proportion. Negative voltages give 0. When you unplug the cable, the last time stays.

<!-- bugs
## Bugs

- **A long gate at STRUM GLOBAL holds the strum back.** The first string sounds at once, but the others wait until the gate *ends*, and the first string's output stays high all that time. Use a short trigger here, not a gate or a square LFO. The six string inputs don't have this problem.
- **The strum time is wrong after you change Rack's sample rate.** Doubling the rate halves the time. Save and reopen the patch.
-->

## Gotchas

- **The STRUM TIME knob does nothing without a cable in its jack.** It isn't a manual time control.
- **The knob starts almost at zero**, at 1%, so CV seems to have no effect until you turn it up.
- **STRUM GLOBAL, UP, and DOWN respond to any voltage other than 0**, even a small or negative one. An LFO or a noisy signal keeps them on all the time.
- **While a gate holds UP or DOWN, ALTERNATE and the direction buttons have no effect.** If both are held, UP wins.

[Strummer in the VCV Library](https://library.vcvrack.com/NYSTHI/Strummer)
