# mix4

**Tags:** [Limiter](../TAGS.md#limiter), [Mixer](../TAGS.md#mixer), [Panning](../TAGS.md#panning), [Polyphonic](../TAGS.md#polyphonic)

mix4 is a stereo mixer with four channels, or strips, for audio or control voltages. Each strip has volume, pan, solo, and mute, all with CV inputs. It can also spread the voices of a polyphonic cable across its strips, so that each voice gets its own volume and pan. [mix8](mix8.md) and [mix16](mix16.md) are the same mixer with 8 and 16 strips.

![mix4 panel](images/mix4.png)

*Four sounds at different volumes and pan positions. Strips 1 and 2 are soloed, so strip 3 is silent. Strip 4 is muted.*

## Basic use

1. Patch a mono signal to **L** on any strip, or a stereo pair to **L** and **R**.
2. Take the mix from the dark **L** and **R** jacks at the top right.
3. Drag a colored bar up or down for volume, and a circle for pan. Right-click to reset either one.

## Controls

These are on every strip, from top to bottom:

| Control | Function |
|---|---|
| **L**, **R** | Inputs. A mono signal can go to either. |
| Colored bar | Volume, 0 to 2. Default 1 (unity gain). 2 is +6 dB. The meter is drawn over it. |
| **V** (jack and knob) | Volume CV and its amount. |
| Circle | Pan, 0 (left) to 1 (right). Default 0.5. |
| **P** (jack and knob) | Pan CV and its amount. |
| **S** (button and jack) | Solo. |
| **M** (button and jack) | Mute. |

The strip on the right is the master:

| Control | Function |
|---|---|
| **L**, **R** | Outputs. |
| Gray bar, **V** | Master volume, 0 to 2, and its CV. |
| **chain** | Left (upper) and right (lower) inputs, added to the mix. Patch another mixer's outputs here. |
| **M** | Mutes the strips. |
| **HM** | Hides the meters, to save some processing. |
| **CV COMP** | Lets steady voltages through. Turn it on to mix control voltages. Off, the mixer removes everything below about 10 Hz and clips at about 20 V. Off by default. |

## CV

Every V and P knob starts at zero, so CV does nothing until you turn it up. These are the results with the knob at maximum:

| Input | Effect |
|---|---|
| **V** | Adds to the bar's volume: 10 V adds 1, −10 V subtracts 1. To use a strip as a VCA, set its bar to 0. The total stays between 0 and 2. |
| **P** | Adds to the pan position: 5 V moves from center to right, −5 V from center to left. |

A trigger at S or M switches solo or mute on, and the next one switches it off.

## Pan

| Position | Mono signal | Stereo signal |
|---|---|---|
| 0 | Left only | Left side only |
| 0.5 | −6 dB on each side | Both sides unchanged |
| 1 | Right only | Right side only |

With a stereo signal, pan is a balance control: it turns one side down and doesn't move that side's signal to the other.

## Polyphony

Only strip 1 accepts polyphonic cables. If you patch one to its **L** input, voice 1 uses strip 1, voice 2 uses strip 2, and so on, each with its own volume, pan, solo, and mute. Any inputs on the strips in use are ignored; the remaining strips work normally. Patch a second polyphonic cable to **R** for stereo voices.

Polyphonic cables in strip 1's V, P, S, and M jacks work the same way: channel 2 controls strip 2, and so on. The strips keep their own CV amount knobs.

mix4 plays up to four voices, mix8 eight, and mix16 sixteen. Extra voices aren't heard.

## Post outputs

**SHOW POST OUTPUTS** in the menu adds a pair of small outputs to each strip, left above right, under the inputs. They carry the strip's signal after its volume, pan, and mute, but before the master volume and the limiter. Use them to send single strips to effects.

Strip 1's post outputs are polyphonic. They carry every strip in the mixer, one per channel, unless you change **Polyphony channels POST OUT Channel 1**. For strip 1 alone, set it to **Monophonic**.

## Menu

| Item | Function |
|---|---|
| **SHOW POST OUTPUTS** | See above. Off by default. |
| **POST OUT won't SOLO** | Post outputs keep playing when another strip is soloed. Off by default. |
| **Polyphony channels POST OUT Channel 1** | See above. The default is the number of strips. |
| **INPUT ATTENUATION** | Turns all the strips down: **0 dB** (default), **-6 dB**, **-12 dB**, or **-24 dB**. The last setting is actually −18 dB. |
| **LIMITER** | Limits the main outputs, including the chain inputs. See the next table. |

| Limiter | Highest output |
|---|---|
| **No limiter** (default) | No limit |
| **Hard limit +0dB** | 10 V |
| **Hard limit +3dB** | 14 V |
| **Hard limit +6dB** | 20 V |
| **Soft limit +0dB** | 8 V |
| **Soft limit +3dB** | 11 V |

<!-- bugs
## Bugs

- **The -24 dB attenuation is really −18 dB.** The other attenuation settings are correct.
-->

## Gotchas

- **The mixer does nothing until you patch an output.** The displays stay blank, and the buttons don't respond.
- **Solo clicks.** Mutes fade over 1 millisecond, but solo switches instantly.
- **The master M and master volume don't affect the chain inputs.** Control that level on the mixer the chain comes from. Solo doesn't silence the chain either.
- **The soft limiters get quieter if you push them too hard.** At three times the limit, the output is distorted and lower than the limit itself.

[mix4 in the VCV Library](https://library.vcvrack.com/NYSTHI/mix4)
