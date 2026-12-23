# 208 5 steps sequencer

**Tags:** [Dual](../TAGS.md#dual), [Hardware clone](../TAGS.md#hardware-clone), [Sequencer](../TAGS.md#sequencer)

208 5 steps sequencer is a pair of independent five-step sequencers modeled on the one in the Buchla 208, the sound module of the Music Easel. Each step, or **stage**, has a slider for its voltage and a button that sets whether it also sends a pulse.

![208 5 steps sequencer panel](images/b208_5steps.png)

*The top half plays all five stages and sends a pulse on stages 1 and 3. The bottom half plays three stages.*

## Controls

| Control | Function |
|---|---|
| **STAGES** | Number of stages to play, 2 to 5. Drag to change it. |
| **PULSE SEQ** buttons | Choose which stages send a pulse. All are off by default, so a new module sends nothing from PULSE OUT. The light above each button shows the current stage. |
| Sliders | Voltage for each stage, 0 to 10 V. |
| **trig** (jack and button) | Clock: moves to the next stage. |
| **reset** (jack and button) | Returns to stage 1. |
| **PULSE OUT** | 1 ms trigger when the sequencer moves to a stage whose PULSE SEQ button is on. |
| **CV OUT** | Voltage of the current stage, unquantized. It follows the slider if you move it. |

## Menu

**Reset to the next CLOCK IN:** a reset normally takes effect at once. With this on, the sequencer goes to stage 1 on the next clock pulse instead.

## Gotchas

- **An immediate reset skips stage 1's pulse, and usually shortens the stage.** Reset sends no pulse, and the next clock moves on to stage 2. For a reset that lands on the beat, use *Reset to the next CLOCK IN*.
- **The current stage isn't saved.** A reopened patch starts at stage 1.
- **trig and reset respond to any voltage above 0**, and must return to 0 V or below before they respond again. A clock that rests slightly above 0 V works only once.

[208 5 steps sequencer in the VCV Library](https://library.vcvrack.com/NYSTHI/b208_5steps)
