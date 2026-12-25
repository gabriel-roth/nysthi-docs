# Ambuance Reverb

**Tags:** [Effect](../TAGS.md#effect), [Reverb](../TAGS.md#reverb)

Ambuance is a stereo room reverb based on GigaVerb by Juhana Sadeharju, with separate levels for the early reflections and the tail. The room can be up to 625 m², and the reverb time runs from 0.1 seconds to 6 minutes. It includes presets.

The reverb is always dark. <!-- bugs: The reverb is always dark, because the two tone controls don't work. --> [PlateVerb](PlateVerb.md) is brighter.

![Ambuance Reverb panel](images/Ambuance.png)

*A 16 m² room with a 2-second reverb time. MIX is about a third wet, and the output level is −6 dB.*

## Basic use

1. Patch a sound to **INPUT L**, or a stereo pair to both inputs. A single input feeds both sides.
2. Turn on **Subtract Original Signal From WET** in the menu. Without it, MIX never removes the dry sound. <!-- bugs: , MIX never removes the dry sound: see *Bugs*. -->
3. Set the output level to −6 dB to compensate for the gain that option adds.
4. Choose a preset from the menu, or set **MIX DRY-WET**, **ROOM SIZE**, and **REVERB TIME** yourself.

## Controls

| Control | Function |
|---|---|
| **INPUT L**, **R** | Audio inputs. The channels of a polyphonic cable are added together. |
| **INPUT LEVEL** | Silent to +6 dB. Default 0 dB. |
| **BYPASS** button and trigger input | Switch bypass on and off. The input and output levels still apply. |
| **MIX DRY-WET** | Crossfades from dry to reverb, if the menu option above is on. Default 0.5. |
| **ROOM SIZE** | Up to 625 m². Default 16 m². |
| **REVERB TIME** | 0.1 to 361 seconds. Default 2 seconds. The tooltip shows the time. |
| **DAMPING**, **INPUT BW** | Do nothing. <!-- bugs: See *Bugs*. --> |
| **TAIL LEVEL** | Level of the tail, from silent to 0 dB. Default −11 dB. |
| **EARLY LEVEL** | Level of the early reflections, from silent to 0 dB. Default −9 dB. They include an undelayed copy of the input. |
| **FREEZE** button and trigger input | Mutes the input and lets the tail fade. <!-- bugs: See *Bugs*. --> |
| **OUPUT LEVEL** (spelled this way on the panel) | Silent to +6 dB. Default 0 dB. |
| **OUPUT L**, **R** | Outputs. There's no limiter, and with every level at maximum, the output can exceed 40 V. |

MIX, ROOM SIZE, REVERB TIME, TAIL LEVEL, and EARLY LEVEL each have a CV input with an amount knob. **The amount knobs are at 0 by default.** At full amount, 10 V has this effect:

| Control | Effect of 10 V at full amount |
|---|---|
| MIX DRY-WET | Full range |
| TAIL LEVEL, EARLY LEVEL | +12 dB |
| REVERB TIME | Small: raises 1 second to 4 seconds |
| ROOM SIZE | Small: raises 1 m² to 4 m² |

## Room size

A larger room has a longer gap before the tail begins, and a quieter reverb.

| ROOM SIZE | 1 m² or less | 4 m² | 16 m² | 100 m² | 625 m² |
|---|---|---|---|---|---|
| Gap before the tail | 2 ms | 7 ms | 28 ms | 175 ms | 1.1 s |

All settings of 1 m² or less sound the same. They also shorten the reverb: a REVERB TIME of 4 seconds gives about 3 seconds.

## Menu

| Item | Function |
|---|---|
| **Subtract Original Signal From WET** | Makes MIX a true crossfade between dry and wet. It also makes the output 6 dB louder and inverts it. Off by default. |
| **PRESETS** | Sets MIX, ROOM SIZE, REVERB TIME, TAIL LEVEL, and EARLY LEVEL. |

The presets are in an editable text file, `res/verb/ambuance.presets`, in the plugin's folder.

| Preset | Room | Time | Tail | Early | Mix |
|---|---|---|---|---|---|
| Mirror In The Bathroom | 0.03 m² | 2.45 s | −9 dB | −11 dB | 0.9 |
| The Quick Fix | 40 m² | 4 s | −11 dB | −22 dB | 0.5 |
| Bright Small Hall | 50 m² | 1.5 s | −20 dB | −10 dB | 0.65 |
| Nice Hall | 40 m² | 20 s | −30 dB | −10 dB | 0.5 |
| The Sewer | 6 m² | 15 s | −10 dB | −10 dB | 0.75 |
| Last Row In the Church | 200 m² | 9 s | −8 dB | −15 dB | 0.9 |
| Dalmine | 6 m² | 15 s | −6.5 dB | −48 dB | 0.75 |
| ResoVoice1 | 0.019 m² | 5.7 s | −25.5 dB | 0 dB | 0.18 |
| The Other Room | 12 m² | 1.4 s | −0.5 dB | −6 dB | 0.4 |

<!-- bugs
## Bugs

- **MIX DRY-WET never removes the dry sound** unless the menu option above is on. With the option off, turning toward wet adds reverb and also raises the dry sound by up to 6 dB.
- **DAMPING, INPUT BW, and their CV inputs do nothing.** At 48 kHz, the reverb is always about 6 dB down at 1.5 kHz and 18 dB down at 4 kHz. It's brighter at higher sample rates. To brighten it, boost the treble with an EQ after the module.
- **FREEZE doesn't sustain the sound.** It mutes the input and the dry sound, and the tail fades at its normal rate. For a long hold, turn REVERB TIME near maximum first.
- **FREEZE adds a DC offset** of up to 0.1 V to the output. Use a high-pass filter after the module if it causes trouble.
- **OUTPUT LEVEL is misspelled on the panel** as OUPUT LEVEL.
-->

## Gotchas

- **FREEZE isn't saved with the patch.** Bypass is.

[Ambuance Reverb in the VCV Library](https://library.vcvrack.com/NYSTHI/Ambuance)
