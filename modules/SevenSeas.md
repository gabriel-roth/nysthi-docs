# SevenSeas

**Tags:** [Oscillator](../TAGS.md#oscillator)

SevenSeas is a mono wavetable oscillator with 64 banks of 64 waves. It's the original version of [PolySevenSeas2](PolySevenSeas2.md), whose page explains the wave grid, loading files, and recording. SevenSeas is deprecated, but it sounds a little different: its two outputs aren't quite identical, which adds a slight stereo width, and its swarm is bigger and louder.

![SevenSeas panel](images/SevenSeas.png)

*Bank 20 and wave 12 are selected. The red displays show your settings and the green ones show the values after CV.*

## Differences from PolySevenSeas2

- It's mono. Only the first channel of a polyphonic cable is used.
- The grid is fixed at 64 banks of 64 waves, with 256 samples per wave. A bank file shorter than 16,384 samples is ignored.
- It has a **DC BLOCK** button.
- Each SWARM setting has one knob instead of two.
- Initialize doesn't silence it, because the waves stay loaded. In PolySevenSeas2, it empties the grid.

## Controls

| Control | Function |
|---|---|
| **CV IN 1V/OCT** | Pitch. 0 V is C2 (65.41 Hz). |
| **FINE** | ±6 semitones. |
| **FM** jack and knob | Exponential FM. With the knob fully up, 5 V raises the pitch one octave. |
| **LIN FM** jack and knob | Linear FM. |
| **OCTAVE** jack, knob, and displays | Drag the red display to set the octave. CV moves it in whole octaves, one per volt with the knob fully up. |
| **SWARM** button | Replaces the oscillator with a group of copies, spread across the two outputs. |
| **SWARM FREQ**, **PW**, **BANK**, **WAVE** | How much the copies differ in pitch, pulse width, bank, and wave. With a cable in the jack, the knob sets the CV amount instead. |
| **PULSE WIDTH** | Compresses one half of the wave and stretches the other. 0.5 leaves it unchanged. With the knob fully up, 5 V covers the whole range. |
| **WAVES**, **BANKS** | Position in the grid. With the knob fully up, 10 V covers the whole range. |
| **DC BLOCK** | Removes the DC offset that PULSE WIDTH adds to the output. On by default. |
| **MORPH** | On: blends neighboring waves. Off: jumps between them. On by default. |
| **REC** jacks and button | Record waves from the audio input. |
| **OUTPUT** knob and jacks | Level and stereo outputs. The default gives about 5 V peaks with most waves; fully up doubles that. |

The menu has the same items as PolySevenSeas2, without the grid sizes, the number of swarm copies, and STOP GRAPHIC ANIMATIONS.

<!-- bugs
## Bugs

- **With MORPH off, a whole number can play the wave below it.** For example, 5 can play wave 4. Set 5.5 to be sure of wave 5.
- **The octave display goes from −8 to 8, but nothing changes beyond −5 and 5.**
-->

## Gotchas

- **SWARM is about four times louder than the plain oscillator, with peaks above 20 V.** Turn OUTPUT down to about a quarter of its usual level before you press the button.
- **Some waves peak above 8 V even without SWARM.**
- **Recorded waves aren't saved with the patch.** Use **SAVE ALL BANKS** in the menu, then load the saved file with **LOAD GLOBAL BANK**.
- **The patch stores the location of your wave files, not the waves.**
- **The octave display goes from −8 to 8, but nothing changes beyond −5 and 5.**

[SevenSeas in the VCV Library](https://library.vcvrack.com/NYSTHI/SevenSeas)
