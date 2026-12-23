# VectorMixer

**Tags:** [Controller](../TAGS.md#controller), [Function generator](../TAGS.md#function-generator), [Mixer](../TAGS.md#mixer), [Polyphonic](../TAGS.md#polyphonic)

VectorMixer crossfades four stereo sources according to the position of a dot in a square, like the joystick of the Prophet VS synthesizer. In a corner you hear one source alone, and in the center all four equally.

You can move the dot with the mouse or with CV, or record a path for it. The **keyframe animator** stores a series of positions and glides between them, once or in a loop. The position is also available as voltages, so the module can serve as a complex envelope or LFO with nothing patched to the mixer.

![VectorMixer panel](images/VectorMixer.png)

*Four keyframes are playing in a loop, a quarter of a second apart. The trail shows the path.*

## Basic use

1. Patch sources to the outer jacks beside **A**, **B**, **C**, and **D**. For stereo, see *Inputs and outputs*.
2. Take the mix from the **output** jacks.
3. Drag the dot.

To record a path:

1. Drag the dot to the first position and press **SNAP KF !**.
2. Set **NEXT KF TIME** and repeat for each position.
3. Turn on **LOOP** if you want it to repeat, then press **RUN**.

## Inputs and outputs

Each corner has three jacks: left and right inputs, and a blue output.

| Corner | Left input | Right input |
|---|---|---|
| **A** (top left) | outer jack | inner jack |
| **B** (top right) | inner jack | outer jack |
| **C** (bottom right) | inner jack | outer jack |
| **D** (bottom left) | outer jack | inner jack |

| Output | Function |
|---|---|
| **output** | The mix: left and right. Signals in the left inputs appear only on the left output, and signals in the right inputs only on the right. |
| Blue jack at each corner | That corner's share of the mix, 0 to 10 V. The four always add up to 10 V. Use them to control four VCAs. |
| **X**, **Y** | The dot's position. See **UNI** and **x10**. |
| **GATE** | 10 V while you hold the mouse button on the square. |

## Position controls

| Control | Function |
|---|---|
| **UNI** | On (default): X and Y are unipolar, with 0 V at the left and bottom. Off: they are bipolar, with 0 V in the center. |
| **x10** | On (default): X and Y cover 10 V. Off: 1 V. |
| **X POSITION** | 0 V is left, 10 V is right. |
| **Y POSITION** | 0 V is the bottom, 10 V is the top. |
| **AZIMUTH** | Direction from the center: 0 V is bottom, 2.5 V right, 5 V top, 7.5 V left. |
| **MAGNITUDE** | Distance from the center: 0 V is the center, 10 V the edge. |
| **SCALE** | Attenuverter for the CV jack beside it, −2 to 2. Default 1. |
| **OFFSET** | Offsets that CV by −10 to 10 V. Default 0. |

X and Y take priority over AZIMUTH and MAGNITUDE. If only AZIMUTH is patched, the dot circles halfway out from the center. Dragging with the mouse overrides both while you hold the button. Movements are smoothed over about 0.1 second.

## Keyframe animator

A **keyframe** (KF) is a stored position plus a time. The time is how long the dot takes to travel *from* that keyframe to the next one.

| Control | Function |
|---|---|
| **DELETE ALL KF** | Deletes every keyframe, and stops. |
| **KF COUNT** | Number of keyframes stored. |
| **TOT TIME** | Total time in seconds, including the trip from the last keyframe back to the first. Drag it to stretch or squeeze the whole animation. |
| **CURRENT KF** | The keyframe to edit. Drag to choose. |
| **CURR KF DEL** | Deletes the current keyframe. |
| **CURR KF TIME** | The current keyframe's time, 0.01 to 100 seconds. Drag to change. |
| **NEXT KF TIME** | The time that the next new keyframe will get. Default 0.2 seconds. |
| **SNAP KF !** | Adds a keyframe at the end of the list, at the dot's position. |
| **AUTOREC KFs** | While this is on, dragging the dot adds keyframes automatically, one every NEXT KF TIME. |
| **RUN** | Plays from the first keyframe. |
| **PAUSE/CONT** | Pauses and continues. Works only while playing. |
| **RESET** | Goes back to the first keyframe without stopping. |
| **LOOP** | On: loops until you stop it. Off (default): stops at the last keyframe. |

Keyframes can't be added while the animation is running. SNAP KF !, AUTOREC KFs, RUN, PAUSE/CONT, and RESET have trigger inputs.

## Menu

**Voltages**

- **Use input range -5V to +5V**: X and Y POSITION take −5 to 5 V, with 0 V in the center. Off by default.

**Trails**

- **HIDE History Trail** hides the dot's trail.
- **History Fades exponentially** changes how the trail fades.

**X-Y modes** decide what happens when X or Y POSITION is patched while the animation is running:

- **PRIORITY to the X-Y POSITIONS inputs** (default): the CV controls the dot.
- **MIX X-Y POSITIONS inputs with KF ANIMATOR if running**: the two are added.
- **PRIORITY to the KF ANIMATOR if running**: the animation controls the dot.

**Commands**

- **Lowpass output**: a gentle filter on the mix, starting at about 800 Hz. Off by default.

## Polyphony

The mix has as many channels as the input with the most. Mono inputs reach only the first channel. The corner, X, and Y outputs repeat the same voltage on every channel.

<!-- bugs
## Bugs

- **AZIMUTH and MAGNITUDE work only while the square is visible on screen.** They're read when the square is drawn, so the dot freezes when you scroll the module out of view, and it moves in steps at the screen's frame rate. For dependable movement, use X and Y with two sine LFOs 90° apart.
- **AZIMUTH doesn't match [QuadPanner](QuadPanner.md)**, where 0 V is the top and the dot turns clockwise. Here it starts at the bottom and turns counterclockwise.
- **The dot's position isn't saved.** It's back in the center when you reopen a patch. Keyframes are saved, and a running animation starts again from the first one.
- **In MIX mode, the dot can leave the square.** Some sources are then too loud, and others are inverted. Use the SCALE knobs to keep the CV small.
-->

## Gotchas

- **RUN doesn't stop the animation.** Pressing it again starts over. To stop, press PAUSE/CONT, or turn LOOP off and let it finish.
- **The last keyframe's time is used only with LOOP on.** Without it, the animation ends on reaching the last keyframe, sooner than TOT TIME says.
- **The SCALE and OFFSET knobs do nothing until a cable is in the jack beside them.**
- **Wait a moment after moving the dot before you press SNAP KF !** It stores the smoothed position, which lags slightly.
- **Trigger inputs must return to 0 V before they respond again.**
- **Initialize keeps the keyframes, and an animation that's running continues.** Use DELETE ALL KF to delete them.

[VectorMixer in the VCV Library](https://library.vcvrack.com/NYSTHI/VectorMixer)
