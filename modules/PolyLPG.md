# Polyphonic LPG

**Tags:** [Filter](../TAGS.md#filter), [Hardware clone](../TAGS.md#hardware-clone), [Low-pass gate](../TAGS.md#low-pass-gate), [Polyphonic](../TAGS.md#polyphonic), [Voltage-controlled amplifier](../TAGS.md#voltage-controlled-amplifier)

Polyphonic LPG is a polyphonic low-pass gate with simulated vactrol response, for up to 16 voices. Each voice is the same circuit as one gate of [208 LPG](b208_dualLPG.md), which is modeled on the Buchla 208. The sound is identical, but the speed and nonlinearity settings are buttons on the panel, not menu items.

![Polyphonic LPG panel](images/PolyLPG.png)

*The default mode and speed, with a polyphonic CV opening each voice by a different amount.*

## Controls

| Control | Function |
|---|---|
| **LEVEL** | How far the gate is open with no CV. |
| Small knob under LEVEL | Depth of the CV. |
| Unlabeled jack | CV, which adds to LEVEL. At full depth, 10 V opens the gate fully. |
| **res** | Resonance. Works only in vcf mode. |
| **MODE** | Selects the mode. |
| **SPEED** | Selects the vactrol speed. |
| **non-linearities** | Makes the resonance saturate, as in an analog circuit. |
| **IN**, **OUT** | Audio. |

The number of voices follows the audio input. A mono CV controls all the voices. If a polyphonic CV has fewer channels than the audio, the remaining voices get only the LEVEL setting. A mono audio input stays mono even with a polyphonic CV.

## Modes

| Lights | Mode | Character |
|---|---|---|
| Both (default) | VCA and filter | The classic low-pass gate. |
| **vcf** | Filter only | Darker, with a steeper filter. The only mode with resonance. |
| **vca** | VCA only | Little change in tone. |

[208 LPG](b208_dualLPG.md#modes) has a table of the gain in each mode.

## Speed

These are typical times in the default mode. They vary slightly from one copy of the module to another.

| Light | Opens in | Falls to a tenth in |
|---|---|---|
| **!** | 1 ms | 0.13 s |
| **!!** (default) | 2 ms | 0.45 s |
| **!!!** | 5 ms | 0.75 s |

<!-- bugs
## Bugs

- **A new module runs at the wrong speed.** It shows **!!** but responds at the faster **!** speed until you press SPEED or non-linearities, or reopen the patch. A patch can therefore sound different the next time you open it. When you add the module, press SPEED three times to return to !! at the correct speed.
- **High res settings are dangerously loud.** In vcf mode with res above about 80%, a normal 5 V sawtooth comes out at 10 to 30 V, and a tone at the resonant frequency can build up to several hundred volts. It also keeps ringing after the input stops. Turn on **non-linearities** before you turn up res. It keeps the same sawtooth under 5 V and stops the ringing.
- **Large negative CVs open the gate again.** A negative CV closes the gate until LEVEL and the CV cancel out. Beyond that point the gate reopens. With LEVEL at the middle and full CV depth, −5 V closes it and −10 V opens it as far as 0 V does. With LEVEL at 0, any negative CV opens it. Use a unipolar CV, or clip the negative part.
-->

## Gotchas

- **It never opens or closes completely.** In the default mode, 10 kHz is 21 dB down at full level, and at level 0 a 30 Hz tone is only 28 dB down.
- **The bottom tenth of LEVEL does nothing.**

[Polyphonic LPG in the VCV Library](https://library.vcvrack.com/NYSTHI/PolyLPG)
