# 208 LPG

**Tags:** [Filter](../TAGS.md#filter), [Hardware clone](../TAGS.md#hardware-clone), [Low-pass gate](../TAGS.md#low-pass-gate), [Quad](../TAGS.md#quad), [Voltage-controlled amplifier](../TAGS.md#voltage-controlled-amplifier)

208 LPG is four independent low-pass gates with simulated vactrol response, modeled on those in the Buchla 208, the sound module of the Music Easel. Each can work as a combined VCA and filter, a filter with resonance, or a VCA. The simulation is based on [a published model](http://research.spa.aalto.fi/publications/papers/dafx13-lpg/DAFx2013-LPG.pdf) by Julian Parker and Stefano D'Angelo.

![208 LPG panel](images/b208_dualLPG.png)

*Gates 1 and 4 are in the default mode, with both lights on. Gate 2 is in vcf mode with some resonance, and gate 3 is in vca mode.*

## Controls

| Control | Function |
|---|---|
| **IN**, **OUT** | Audio. |
| **vcf / vca** button | Selects the mode. See below. |
| **level** (right slider) | How far the gate is open with nothing patched to mod. |
| **mod** (left slider) | Depth of the mod input. |
| **mod** (jack) | Adds to level. With the mod slider all the way up, 10 V opens the gate fully. <!-- bugs: For negative voltages, see *Bugs*. --> |
| **res** | Resonance. Works only in vcf mode. |

## Modes

The button steps through three modes. The lights show which is active.

| Lights | Mode | Character |
|---|---|---|
| Both (default) | VCA and filter | The classic low-pass gate. |
| **vcf** | Filter only | Darker, with a steeper filter. The only mode with resonance. |
| **vca** | VCA only | Little change in tone. |

This is the gain of each mode at various level settings:

<!-- graph: lpg -->
<!-- fold -->
| Level | Both: 100 Hz | Both: 1 kHz | vcf: 100 Hz | vcf: 1 kHz | vca: 100 Hz | vca: 1 kHz |
|---|---|---|---|---|---|---|
| 10 | 0 dB | −3 dB | −1 dB | −9 dB | −1 dB | −1 dB |
| 7.5 | −1 dB | −6 dB | −1 dB | −15 dB | −7 dB | −7 dB |
| 5 | −2 dB | −15 dB | −6 dB | −30 dB | −16 dB | −17 dB |
| 2.5 | −12 dB | −37 dB | −26 dB | −63 dB | −33 dB | −39 dB |
| 0 | −41 dB | −80 dB | −68 dB | −107 dB | −63 dB | −83 dB |

## Menu

The menu has the same settings for each gate. LPG A to D are gates 1 to 4.

**Vactrol FAST**, **NORMAL** (default), and **SLOW** set how quickly the gate responds. These are typical times in the default mode. Each gate varies slightly, like a real vactrol.

| Setting | Opens in | Falls to a tenth in |
|---|---|---|
| FAST | 1 ms | 0.15 s |
| NORMAL | 2 ms | 0.5 s |
| SLOW | 5 ms | 0.7 s |

**Non linear mode** makes the resonance saturate, as in an analog circuit. It makes a difference only in vcf mode with res turned up. <!-- bugs: See *Bugs*. -->

<!-- bugs
## Bugs

- **High res settings are dangerously loud.** In vcf mode with res above about 80%, a normal 5 V sawtooth comes out at 15 to 40 V, and a tone at the resonant frequency can build up to several hundred volts. It also keeps ringing for seconds after the input stops. Turn on **Non linear mode** before you turn up res. It keeps the same sawtooth under 5 V and stops the ringing.
- **Large negative voltages at mod open the gate again.** A negative voltage closes the gate until it cancels out the level slider. Beyond that, the gate reopens. With level at the middle and the mod slider all the way up, −5 V closes it, and −10 V opens it as far as 0 V does. With level at 0, any negative voltage opens it. Use a unipolar signal.
-->

## Gotchas

- **It never opens completely.** At full level in the default mode, 3 kHz is already 9 dB down and 10 kHz is 21 dB down. The vca mode is the brightest.
- **It never closes completely.** At level 0 in the default mode, deep bass still leaks through: 30 Hz is only 28 dB down. The other two modes close further.
- **The bottom tenth of the level slider does nothing.**
- **The gates are mono.** Only the first channel of a polyphonic cable is used.

[208 LPG in the VCV Library](https://library.vcvrack.com/NYSTHI/b208_dualLPG)
