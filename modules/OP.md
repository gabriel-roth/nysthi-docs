# µOPERATOR

**Tags:** [Oscillator](../TAGS.md#oscillator), [Polyphonic](../TAGS.md#polyphonic)

µOPERATOR is a polyphonic sine oscillator for DX7-style FM. It's a narrower, simplified version of [TZOP](TZOP.md): modules placed side by side modulate each other without cables, as [described there](TZOP.md#side-by-side), and the two types can be mixed in one chain.

![µOPERATOR panel](images/OP.png)

*The default settings: a sine wave at C4.*

## Differences from TZOP

- The output is fixed at 2.5 V peak, half of TZOP's default. There's no level control.
- There's no SEMI knob, phase control, frequency display, feedback CV, or DETACH button. Detaching is a menu item.
- It has three linear FM inputs instead of five.

## Controls

From top to bottom:

| Control | Function |
|---|---|
| Lights | Blue: this is a modulator for the operator on its left. Yellow: detached. Purple: this is a carrier for the operator on its right. |
| **OCT** | ±8 octaves. |
| **TUNE** | ±1 semitone. |
| **SY-TM**, upper jack | Sync: a trigger resets the phase. |
| **SY-TM**, lower jack | Clock: sets the base frequency to one cycle per pulse. <!-- bugs: See *Bugs*. --> |
| **CVIO**, upper jack | Pitch input, 1 V per octave. A polyphonic cable gives one voice per channel. |
| **CVIO**, lower jack | Copy of the pitch input. |
| **FM** knob and jack | Exponential FM. With the knob fully up, 10 V raises the pitch one octave. |
| **LFM**, first jack | CV for the knob below it. 5 V adds 1. |
| **LFM** knob | Modulation index, 0 to 4. |
| **LFM**, next three jacks | Linear FM inputs, added together. |
| **FB** | Feedback. Low settings bend the sine toward a sawtooth. From about halfway up, it turns to noise. |
| **RATIO** | Multiplies the frequency by 0.1, 0.133, 0.167, 0.2, 0.25, 0.333, 0.5, 0.667, 1, 1.5, or any whole number from 2 to 13. Default 1. |
| **OUT** | Audio output. |

## Menu

| Item | Function |
|---|---|
| **Reset to C4**, **C3**, **C2**, **C1** | Sets the base frequency: the pitch at 0 V with the knobs centered. |
| **Detach Tuning from Left Expander** | Uses this module's own pitch instead of following the operator on its left. It still modulates that operator. |

The rest of the menu only shows information.

<!-- bugs
## Bugs

- **The clock input ignores a mono clock unless something is patched to the sync jack above it.** Patch any mono cable carrying 0 V to the sync jack. A polyphonic clock cable works by itself.
-->

## Gotchas

- **The oscillator keeps the clock's frequency when you unplug the clock.** To go back, choose **Reset to C4** in the menu. Turning TUNE doesn't do it.
- **Only the pitch input sets the number of voices.** With polyphonic cables at the FM inputs alone, you get one voice.

[µOPERATOR in the VCV Library](https://library.vcvrack.com/NYSTHI/OP)
