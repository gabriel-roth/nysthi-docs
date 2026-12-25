# PolySevenSeas

**Tags:** [Oscillator](../TAGS.md#oscillator), [Polyphonic](../TAGS.md#polyphonic)

PolySevenSeas is a polyphonic wavetable oscillator with 64 banks of 64 waves. It's deprecated: use [PolySevenSeas2](PolySevenSeas2.md) in new patches. The instructions on that page apply here too, apart from the differences below.

![PolySevenSeas panel](images/PolySevenSeas.png)

*Bank 20 and wave 12 are selected. The red displays show your settings and the green ones show the values after CV.*

## Differences from PolySevenSeas2

- The grid is fixed at 64 banks of 64 waves, with 256 samples per wave.
- A bank file shorter than 16,384 samples is ignored.
- Initialize doesn't silence it, because the waves stay loaded. In PolySevenSeas2, it empties the grid.
- Pulse width 0 works properly. In PolySevenSeas2, it sounds the same as 0.5.

## Controls

| Control | Function |
|---|---|
| **CV IN 1V/OCT** | Pitch. 0 V is C2 (65.41 Hz). A polyphonic cable gives one voice per channel. |
| **FINE** | ±6 semitones. |
| **FM** jack and knob | Exponential FM. With the knob fully up, 5 V raises the pitch one octave. |
| **LIN FM** jack and knob | Linear FM. |
| **OCTAVE** jack, knob, and displays | Drag the red display to set the octave. CV moves it in whole octaves, one per volt with the knob fully up. |
| **SWARM ON-OFF** | Replaces each voice with a group of copies, spread across the two outputs. |
| **SWARM FREQ**, **PW**, **WAVE**, **BANK** | How much the copies differ in pitch, pulse width, wave, and bank. Each has a CV jack and a knob for the CV amount. |
| **MORPH ON-OFF** | On: blends neighboring waves. Off: jumps between them. On by default. |
| **PULSE WIDTH** | Compresses one half of the wave and stretches the other. 0.5 leaves it unchanged. With the knob fully up, 5 V covers the whole range. |
| **WAVES**, **BANKS** | Position in the grid. With the knob fully up, 10 V covers the whole range. |
| **REC** jacks and button | Record waves from the audio input. |
| **OUTPUT** knob and jacks | Level and stereo outputs. The default gives 5 V peaks; fully up gives 10 V. |

The menu has the same items as PolySevenSeas2, without the grid sizes.

<!-- bugs
## Bugs

- **With MORPH off, a whole number can play the wave below it.** For example, 5 can play wave 4. Set 5.5 to be sure of wave 5.
- **The octave display goes from −8 to 8, but nothing changes beyond −5 and 5.**
-->

## Gotchas

- **Recorded waves aren't saved with the patch.** Use **SAVE ALL BANKS** in the menu, then load the saved file with **LOAD GLOBAL BANK**.
- **The patch stores the location of your wave files, not the waves.**
- **The octave display goes from −8 to 8, but nothing changes beyond −5 and 5.**
- **With PULSE WIDTH away from 0.5, the output has a DC offset of up to about 3 V.**
- **With SWARM on and SWARM FREQ at 0, the output can be quiet.**

[PolySevenSeas in the VCV Library](https://library.vcvrack.com/NYSTHI/PolySevenSeas)
