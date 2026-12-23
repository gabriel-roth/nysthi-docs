# ScalaQuantizer

**Tags:** [Polyphonic](../TAGS.md#polyphonic), [Quantizer](../TAGS.md#quantizer)

ScalaQuantizer quantizes 1 V/octave pitch to microtonal scales stored in Scala (.scl) files. It comes with 36 scales and temperaments, and you can add your own. The main input and output are polyphonic, and there are 11 more mono quantizers that share the same settings.

[EqualDivisionQuantizer](EqualDivisionQuantizer.md) does the same for equal temperaments that you define with two numbers.

![ScalaQuantizer panel](images/ScalaQuantizer.png)

*Couperin's modified meantone temperament is selected. The input is 0.6 V, and the output is the nearest note, 0.58 V.*

## Controls

| Control | Function |
|---|---|
| **midinote map mode / pure quantize mode** | Chooses how input voltages select notes. See below. Default pure quantize mode. |
| **INPUT**, **OUTPUT** | The main quantizer, polyphonic. |
| **bypass** | Passes all inputs to their outputs unquantized. |
| Green display | The current note's octave and degree, its ratio or cents from the scale file, its frequency, and its voltage. |
| **OCTAVE** | Transposes the outputs by −4 to +8 octaves. Drag to change. |
| **OCTAVE CV** | Sets the octave directly, at 1 V per octave. Fractions are dropped. |
| **TUNING** | Adds up to ±0.999 V to the outputs. Drag to change. |
| **ROOT** | The frequency of the scale's first degree. Type a frequency in Hz or a note name, such as D4. Default C4 (261.63 Hz). |
| **ROOT CV** | Sets the root: 0 V is C3, 5 V is C4, 10 V is C5. |
| **11 extra Q in - out** | Eleven more quantizers, mono. |

The two CV inputs replace the panel settings, and the last value stays when you unplug the cable.

## Quantizing modes

**Pure quantize mode** outputs the note of the scale nearest to the input voltage. The notes run from −4 V to about +6 V, and voltages beyond that give the lowest or highest note.

**Midinote map mode** turns each semitone of the input into one step of the scale. A keyboard then plays successive degrees on successive keys, black and white alike, so a seven-note scale takes seven keys per octave.

In this mode, 0 V plays the lowest note of the scale, at −4 V, and lower voltages do too. For a 12-note scale, choose a **MIDINOTE MAP Voltage Offset** of +4.0V in the menu: C4 on the keyboard then plays C4. With other scales, the same offset makes 0 V play the 49th step from the bottom. Adjust with OCTAVE.

## Menu

- **Reset Root to C4**
- **MIDINOTE MAP Voltage Offset** adds 0 to 5 V to the input in midinote map mode. It has no effect in pure quantize mode.
- **Add New SCL File To The Library...** copies a Scala file into the plugin's folder and selects it.
- **SELECTED SCALE** shows the current scale. Choose another from the list below it.

<!-- bugs
## Bugs

- **In pure quantize mode, changing ROOT transposes the output.** With the root at D4, a D at the input comes out as C: the result is lowered by the interval from C4 to the root. To correct it, add the same interval with **TUNING**, such as 0.167 V for D4. Midinote map mode transposes correctly.
- **With nothing patched to INPUT, the output is −4 V** (before OCTAVE and TUNING), not the root note.
-->

## Gotchas

- **Scales that don't repeat at the octave don't include C4.** They're built up from −4 V, so their notes fall in different places in each octave. The Bulgarian bagpipe scale has notes at −0.02 and 0.97 V, for example, but none at 0 or 1 V.
- **A new mode or voltage offset takes effect when the input voltage next changes.** Changes to ROOT do too. OCTAVE and TUNING act immediately.
- **If a patch uses a scale file you've removed**, the first scale in the library is loaded instead.

[ScalaQuantizer in the VCV Library](https://library.vcvrack.com/NYSTHI/ScalaQuantizer)
