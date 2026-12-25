# TheCage

**Tags:** [Controller](../TAGS.md#controller), [Polyphonic](../TAGS.md#polyphonic), [Quantizer](../TAGS.md#quantizer), [Sequencer](../TAGS.md#sequencer), [Switch](../TAGS.md#switch)

TheCage is a set of 12 numbered stages, one of which is selected at a time. Each stage has a voltage that you type in, a gate, a trigger, and a signal switch called a **bridge**. It can work as:

- **A sequencer:** a clock steps through the stages.
- **A keyboard:** buttons, triggers, or a voltage select a stage directly.
- **A sequential switch:** 12 signals to one output, or one signal to 12 outputs.
- **A quantizer:** an incoming voltage goes to the nearest of your 12 voltages, which can be any tuning or set of levels.

![TheCage panel](images/TheCage.png)

*Stages 1, 3, 5, 8, and 10 are active, which makes a major pentatonic scale for the quantizer. Stage 5 is selected.*

## Controls

Top row:

| Control | Function |
|---|---|
| **INPUT TO QUANTIZE** | Voltage to quantize. Polyphonic. |
| **wrapped** | On (default): the voltages repeat in every octave. Off: they are used exactly as typed. |
| **common gate** | 10 V while any stage is selected. It doesn't dip between stages. |
| **QUANTIZED OUTPUT** | The quantized voltage. With nothing at INPUT TO QUANTIZE, the selected stage's voltage. |

The selecters:

| Control | Function |
|---|---|
| **by CV** | Selects a stage by voltage, one semitone per stage. 0 V is stage 1. It starts over each octave. |
| **by TRIG** (jack and button) | Moves to the next stage. |
| **reset** (jack and button) | Returns to the beginning. |
| **mode** (jack and button) | Changes the order: Forward, Backward, or Random. |

Each row of the grid:

| Control | Function |
|---|---|
| **Active** | Off: by TRIG, by CV, and the quantizer skip this stage. |
| **Select** (jack and button) | Selects this stage, even if it isn't active. |
| Voltage field | Click and type a voltage. The 13th field, at the bottom, is used only by the quantizer. See below. |
| **Last** | Makes this the last stage of the sequence. |
| **Bridge** (two jacks) | Input and output of this stage's switch. |
| **Gate** | 10 V while the stage is selected. |
| **Pulse** | Trigger when the stage is selected. |

The two jacks beside the Bridge columns are shared by all the stages: input on the left, output on the right.

## As a sequencer

1. Patch a clock to **by TRIG**.
2. Take the sequence from **QUANTIZED OUTPUT**. Leave INPUT TO QUANTIZE empty.
3. Type a voltage for each stage. A semitone is 0.08333 V.
4. Press **Last** on the final stage.

The common gate stays high throughout, so to trigger an envelope, use your clock or the Pulse outputs of individual stages.

## As a switch

- **Many signals to one output:** patch them to the left-hand Bridge jacks. The selected stage's signal goes to the shared output.
- **One signal to many outputs:** patch it to the shared input. It goes to the selected stage's right-hand Bridge jack.
- **Twelve separate on-off switches:** use both jacks of each row and leave the shared input empty.

Audio passes unchanged. Switching has no fade, so it can click.

## As a quantizer

1. Right-click and choose a scale under **Preset scales**.
2. Patch a voltage to **INPUT TO QUANTIZE** and take the result from **QUANTIZED OUTPUT**.

The output is the *nearest* active voltage, up or down. The quantizer also selects the matching stage, so its Gate and Pulse outputs fire. With a polyphonic input, the first channel selects the stage.

To remove a note, turn off its Active button.

**Other tunings.** With **wrapped** on, type voltages between 0 and 1 V, lowest first, and leave the 13th field at 1. The set repeats every octave, so tunings that repeat at another interval aren't possible this way.

**Fixed levels.** Turn **wrapped** off to use the voltages exactly as typed, for example −3, 0.7, 1.234, and 4 V. Turn off Active on the stages you don't need, and set the 13th field higher than your highest voltage. For inputs outside the range of your voltages, the output stays at the lowest or highest one and no stage is selected.

## Menu

**Preset scales** fills in the voltage fields with a scale. Scales with fewer than 12 notes repeat some of them. The notes are listed under [Programmer](Programmer.md#scales).

<!-- bugs
## Bugs

- **NATURAL MINOR, NEAPOLITAN MINOR, and LYDIAN have wrong notes.** See [Programmer](Programmer.md#bugs). Here you can correct the fields yourself.
- **Randomize does nothing.**
- **Negative voltages at by CV can land one stage too low** when they are exact semitones. Add 1 V to bring them above 0.
-->

## Gotchas

- **Voltages must be in ascending order for the quantizer.** Out of order, it gives wrong results. The order doesn't matter for a sequence.
- **reset goes to the stage before the first one:** the last stage in Forward, so that the next clock plays stage 1. The stage it lands on sends its gate and trigger.
- **by CV blocks the clock.** While it is patched, the voltage alone decides the stage.
- **by CV can select nothing.** If it lands on a stage that isn't active, it uses the next active one below. If there is none, all the gates go to 0 V. Keep stage 1 active to avoid this.
- **After you change Last, by CV spreads its octave over the shorter sequence.** With Last on stage 4, each stage takes a quarter of a volt.
- **Negative voltages at by CV can land one stage too low** when they are exact semitones. Add 1 V to bring them above 0.
- **Only the quantizer is polyphonic.** The bridges pass one channel.
- **Randomize does nothing.**

[TheCage in the VCV Library](https://library.vcvrack.com/NYSTHI/TheCage)
