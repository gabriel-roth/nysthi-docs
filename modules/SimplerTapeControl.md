# SimplerTapeControl

**Tags:** [Controller](../TAGS.md#controller), [Expander](../TAGS.md#expander), [Sampler](../TAGS.md#sampler)

SimplerTapeControl makes a sampler behave like a reel-to-reel tape machine. It starts and stops with adjustable inertia, runs at three speeds in both directions, adds wow, and makes the click of the transport buttons.

It connects without cables when placed directly to the right of [Simpliciter](Simpliciter.md), [Simpliciter Multi](Simpliciter2.md), or [confusingSimpler](confusingSimpler.md). The light at the top left shows the connection. While connected, the tape speed replaces the sampler's speed knob, but its octave and 1 V/octave controls still work. For any other module, patch **AUX OUT** to a speed input. See *Using AUX OUT*.

![SimplerTapeControl panel](images/SimplerTapeControl.png)

*The tape is running backward at half speed, with some wow and inertia.*

## Controls

| Control | Function |
|---|---|
| Reel | Drag it to move the tape by hand. The tape returns to its set speed when you let go. |
| **togl.** (button and jack) | Play and pause. The lights show which is active. A new module starts out playing. |
| **hold** | A gate that plays while it's high and pauses while it's low. It disables togl. while patched. |
| **wow** (knob and jack) | Speed variation in proportion to the speed, up to ±10%. 5 V at the jack adds a full turn of the knob, for up to ±20% in total. |
| **inert.** (knob and jack) | Time to reach a new speed, 0.1 to 2 seconds. 5 V at the jack adds 2 seconds. |
| ◁, ▷ (buttons and jacks) | Normal speed backward or forward. |
| ◁◁, ▷▷ (buttons and jacks) | Double speed backward or forward. |
| ◁/2, ▷/2 (buttons and jacks) | Half speed backward or forward. |
| Center jack, between ◁ and ▷ | Reverses the direction immediately, without inertia. |
| **select** | Selects the speed by pitch CV. See *Selecting speeds*. |
| **prev**, **next** | Steps through the speeds. |
| **rnd** | Picks one of the six speeds at random. It can pick the current one again. |
| **MOD IN** | Added to AUX OUT, volt for volt. |
| **CLICK OUT** | The sound of the transport buttons, about 5 V peak. |
| **HOLD OUT** | 10 V while playing and 0 V while paused. Patch it to another SimplerTapeControl's hold input to synchronize them. |
| **AUX OUT** | The tape speed as a voltage: 5 V is normal speed. |

You can choose a speed while paused. It takes effect when you press play.

## Selecting speeds

| Speed | select | AUX OUT |
|---|---|---|
| ◁◁ | C4 (0 V) | −10 V |
| ◁ | C♯4 | −5 V |
| ◁/2 | D4 | −2.5 V |
| ▷/2 | D♯4 | 2.5 V |
| ▷ | E4 | 5 V |
| ▷▷ | F4 | 10 V |

Notes from F♯ to B leave the speed unchanged. A trigger at **prev** moves *down* this table and one at **next** moves *up* it, and both wrap around.

## Using AUX OUT

| Sampler | Settings |
|---|---|
| [complexSimpler](complexSimpler.md) | Patch to SPEED CV. Set SPEED to 0, leave CV-VCA at 1, and choose **Divide by 5** in the menu. |
| [slimSimpler](slimSimpler.md) | Patch to FM-CV. Set SPEED to 0 and turn the FM-CV knob fully up. |

Speeds then match the panel exactly: 5 V plays at normal speed, and 10 V at double.

## Menu

| Item | Function |
|---|---|
| **TAPE SPEED** | Sets the wow rate: 0.5 Hz at 9.5 cm/s, 1 Hz at 19 cm/s (default), and 2 Hz at 38 cm/s. It doesn't change the playback speed. |
| **Send Tape Machine Sounds to the EXPANDER** | Mixes the button clicks into the output of the connected sampler. Off by default. |
| **Fast Fwd and Fast Bwd Superfast** | Makes ◁◁ and ▷▷ run at four times normal speed instead of twice. AUX OUT then reaches ±20 V. Off by default. |

<!-- bugs
## Bugs

- **The center jack starts a paused tape.** The tape runs in reverse at full speed, but the lights and HOLD OUT still show it as paused. Press play and then pause to stop it.
- **Letting go of the reel while paused leaves the tape running** at the speed you were dragging it. Press play and then pause to stop it.
- **The center jack cancels the superfast setting.** The tape drops from four times to twice normal speed. Press ◁◁ or ▷▷ to restore it.
- **select is unreliable outside C4 to F4.** The C in every higher octave is ignored, and some other notes select the neighboring speed. Keep the CV between 0 and 0.45 V.
-->

## Gotchas

- **A cable in select overrides the other speed controls** while its voltage is on one of the six notes. The buttons, prev, next, and rnd have no lasting effect, CLICK OUT is silent, and speed changes take two to three times as long.
- **hold pauses the tape as soon as you patch a cable that carries 0 V.** When you unplug it, the tape stays in its last state.

[SimplerTapeControl in the VCV Library](https://library.vcvrack.com/NYSTHI/SimplerTapeControl)
