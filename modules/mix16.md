# mix16

**Tags:** [Limiter](../TAGS.md#limiter), [Mixer](../TAGS.md#mixer), [Panning](../TAGS.md#panning), [Polyphonic](../TAGS.md#polyphonic)

mix16 is a stereo mixer with sixteen strips for audio or control voltages. Apart from the number of strips, it's the same as [mix4](mix4.md), whose page explains the pan law, CV amounts, limiter levels, and post outputs. There's also a [mix8](mix8.md).

![mix16 panel](images/mix16.png)

*All sixteen strips are in use, at rising volumes. Strips 1 to 8 are soloed, so 9 to 15 are silent. Strip 16 is muted.*

## Controls

On every strip, from top to bottom:

| Control | Function |
|---|---|
| **L**, **R** | Inputs. A mono signal can go to either. |
| Colored bar | Volume, 0 to 2. Default 1 (unity gain). Drag to change, right-click to reset. |
| **V** (jack and knob) | Volume CV and its amount. At maximum, 10 V adds 1. |
| Circle | Pan, 0 (left) to 1 (right). Default 0.5. Drag to change, right-click to reset. |
| **P** (jack and knob) | Pan CV and its amount. At maximum, 5 V moves from center to right. |
| **S** (button and jack) | Solo. |
| **M** (button and jack) | Mute. |

On the master strip:

| Control | Function |
|---|---|
| **L**, **R** | Outputs. |
| Gray bar, **V** | Master volume and its CV. |
| **chain** | Left and right inputs, added to the mix. |
| **M** | Mutes the strips. |
| **HideMeters** | Hides the meters, to save some processing. |
| **CV COMPATIBLE** | Lets steady voltages through. Turn it on to mix control voltages. |

## Polyphony

A polyphonic cable in strip 1's **L** spreads up to sixteen voices over the strips.

With **SHOW POST OUTPUTS** on in the menu, strip 1's post outputs carry all sixteen strips on one polyphonic cable, unless you change **Polyphony channels POST OUT Channel 1**.

## Menu

The same as on [mix4](mix4.md#menu), except that **Polyphony channels POST OUT Channel 1** goes up to 16.

<!-- bugs
## Bugs

- **The -24 dB attenuation in the menu is really −18 dB.**
-->

## Gotchas

- **The mixer does nothing until you patch an output.** The displays stay blank, and the buttons don't respond.
- **CV does nothing until you turn up the V and P knobs.** They start at zero.
- **The master M and master volume don't affect the chain inputs.**
- **Solo switches instantly and can click.** Mutes fade over 1 millisecond.

[mix16 in the VCV Library](https://library.vcvrack.com/NYSTHI/mix16)
