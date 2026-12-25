# PolySevenSeas2

**Tags:** [Oscillator](../TAGS.md#oscillator), [Polyphonic](../TAGS.md#polyphonic)

PolySevenSeas2 is a polyphonic wavetable oscillator with a large grid of waves: 64 **banks** of 64 waves each. **WAVES** moves along a bank and **BANKS** moves between banks, both under voltage control. It can load wavetables from WAV files or record them from an input, and it has a stereo **swarm** mode that stacks detuned copies of each voice.

A set of 4,096 waves loads automatically. Its first bank is the simplest: wave 0 is a sine, wave 1 is a sine an octave higher, and each wave after that is the next harmonic.

![PolySevenSeas2 panel](images/PolySevenSeas2.png)

*Bank 20 and wave 12 are selected. The red displays show your settings and the green ones show the values after CV.*

There are two older, deprecated versions: [PolySevenSeas](PolySevenSeas.md) and [SevenSeas](SevenSeas.md), which is mono.

## Basic use

1. Patch pitch to **CV IN 1V/OCT** and listen to **OUTPUT**. Set the octave to 2 to match oscillators that play C4 at 0 V.
2. Drag the red **WAVES** and **BANKS** displays to find a tone, or drag inside the big display to move through both at once.
3. To modulate the position, patch CV to the WAVES or BANKS input and turn up the small knob beside it.

## Controls

### Pitch

| Control | Function |
|---|---|
| **CV IN 1V/OCT** | Pitch. 0 V is C2 (65.41 Hz). A polyphonic cable gives one voice per channel. |
| **FINE** | ±6 semitones. |
| **FM** jack and knob | Exponential FM. With the knob fully up, 5 V raises the pitch one octave. |
| **LIN FM** jack and knob | Linear FM. |
| **OCTAVE** jack, knob, and displays | Drag the red display to set the octave. CV moves it in whole octaves, one per volt with the knob fully up. |

### Tone

| Control | Function |
|---|---|
| **PULSE WIDTH** | Compresses one half of the wave and stretches the other. 0.5 leaves it unchanged. The effect stops at 5% and 95%. With the knob fully up, 5 V covers the whole range. |
| **WAVES** | Position within the bank. With the knob fully up, 10 V covers the whole range. |
| **BANKS** | The bank. With the knob fully up, 10 V covers the whole range. |
| **MORPH ON-OFF** | On (the default): blends neighboring waves at in-between positions. Off: jumps from wave to wave. |

PULSE WIDTH, WAVES, and BANKS each have a CV jack, a knob for the CV amount, a red display you drag, and a green display of the result. CV is added to the red value.

### Swarm

**SWARM ON-OFF** replaces each voice with a group of 8 copies, spread across the two outputs. The four knobs set how much the copies differ. Turn up at least one of them.

| Control | Function |
|---|---|
| **SWARM FREQ** | Detunes the copies, by a few tens of cents at most. |
| **SWARM PW** | Gives them different pulse widths. |
| **SWARM WAVE** | Gives them different waves. |
| **SWARM BANK** | Gives them different banks. |

Each has a CV jack and a small knob for the CV amount. CV is added to the main knob.

### Recording and output

| Control | Function |
|---|---|
| **REC** trigger input and button | Starts or stops recording. See *Recording your own waves*. |
| **REC** audio input | The sound to record. |
| **OUTPUT** knob | Level. The default gives 5 V peaks; fully up gives 10 V. |
| **OUTPUT** jacks | Left and right. They carry the same signal unless SWARM is on. |

## Loading waves

Load WAV files from the menu, or drop them on the module. The files must contain only single-cycle waves laid end to end.

| Menu item | File |
|---|---|
| **LOAD BANK** 0 to 63 | One bank: 64 waves of 256 samples, or 16,384 samples in all. |
| **LOAD GLOBAL BANK** | Everything at once: 1,048,576 samples. |
| **SAVE ALL BANKS** | Writes everything to one WAV file, which you can load again with LOAD GLOBAL BANK. |
| **REMOVE ALL BANKS** | Clears the grid. |

The patch stores the location of each file, not the waves. If you move the files, the patch can't find them.

### Other grid sizes

Some wavetables have more samples per wave, such as Serum's, with 2,048. **POINTS in WAVE** (256 to 8,192) and **WAVES in BANK** (8 to 64) in the menu change the grid to suit. The number of banks is whatever fits: 2,048 points and 16 waves give 32 banks; 8,192 points and 64 waves give only 2. Choose the grid size first, then load your files.

## Recording your own waves

REC fills the grid from the REC audio input, starting at bank 0. It takes 256 samples per wave, so a full grid takes about 22 seconds at a 48 kHz sample rate. Recording stops by itself when the grid is full, or when you press REC again.

A 5 V signal fills the waves completely. For each stored wave to hold exactly one cycle, the recorded note must be at the sample rate divided by 256: 187.5 Hz at 48 kHz.

Recorded waves are **not** saved with the patch. Use SAVE ALL BANKS, then LOAD GLOBAL BANK to load the saved file.

## Menu

| Item | Function |
|---|---|
| **LOW POWER**, **MEDIUM POWER**, **HCF MODE** | Sound quality. In LOW, the default, bright waves alias at high pitches. MEDIUM reduces the aliasing and HCF reduces it most, and both use more CPU. |
| **MULTITHREADED**, **Tight Loop**, **PROCESSING BLOCK SIZES** | Performance settings. MULTITHREADED is off by default. |
| **SWARMING VCOs COUNT** | Copies per voice, 4 to 24. More copies aren't louder. |
| **STOP GRAPHIC ANIMATIONS** | Freezes the displays to save CPU. |

<!-- bugs
## Bugs

- **Initialize silences the module.** It empties the grid without reloading the waves. Save and reopen the patch, or load a global bank.
- **With MORPH off, a whole number usually plays the wave below it.** For example, 5 plays wave 4. Set 5.5 to be sure of wave 5.
- **Pulse width 0 sounds the same as 0.5.** Use 0.05 for the narrowest setting.
- **The octave display goes from −8 to 8, but nothing changes beyond −5 and 5.**
-->

## Gotchas

- **The octave display goes from −8 to 8, but nothing changes beyond −5 and 5.**
- **With PULSE WIDTH away from 0.5, the output has a DC offset of up to about 3 V.**
- **With SWARM on and SWARM FREQ at 0, the copies stay in step and the output can be quiet.**
- **Swarm peaks can go somewhat over 5 V.**

[PolySevenSeas2 in the VCV Library](https://library.vcvrack.com/NYSTHI/PolySevenSeas2)
