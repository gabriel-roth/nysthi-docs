# 208 envelope

**Tags:** [Dual](../TAGS.md#dual), [Envelope generator](../TAGS.md#envelope-generator), [Hardware clone](../TAGS.md#hardware-clone)

208 envelope is a pair of independent envelope generators modeled on the one in the Buchla 208, the sound module of the Music Easel. Each has linear attack, **duration**, and decay stages. Duration is the time the envelope holds at 10 V between the attack and the decay. There is no adjustable sustain level.

![208 envelope panel](images/b208_envelope.png)

*The top half is in trans mode, the bottom half in sust. The sliders are at their defaults.*

## Two modes

| Mode | Function |
|---|---|
| **trans** (transient, the default) | A trigger plays the whole envelope: attack, duration, and decay. The length of the trigger doesn't matter. |
| **sust** (sustained) | The envelope holds at 10 V for as long as the gate is high, then decays. The dur slider isn't used. If the gate ends during the attack, the decay starts from the current level. |

## Controls

| Control | Function |
|---|---|
| **GATE** (jack and button) | Starts the envelope. |
| **sust**, **trans** | Select the mode. |
| **attack**, **dur**, **decay** (sliders) | Length of each stage, 0.002 to 10 seconds. The *top* is shortest. |
| **attack**, **dur**, **decay** (jacks) | Voltage control of each length. |
| **ENV** | Envelope output, 0 to 10 V. |
| **EOC** | 10 V, 1 ms trigger at the end of the decay. |

The sliders use the same scale as the [208 pulser](b208_pulser.md#period-settings). 1 V at a CV jack moves the time by one row of that table.

## Looping

Patch **EOC** to **GATE** in trans mode and press the button once to start it. At the shortest settings it loops at \~170 Hz.

## Menu

**Restart from ZERO on Retrig:** a trigger that arrives while the envelope is running normally starts a new attack from the current level. With this on, the envelope jumps to 0 V first, which can click. It applies to both halves.

## Gotchas

- **Positive voltage makes stages longer.** For shorter ones, use a negative voltage.
- **The default attack is slow.** It takes 1 second.
- **A retriggered attack takes its full time**, even when it starts from partway up.
- **GATE responds to any voltage above 0**, and must return to 0 V or below before it responds again.

[208 envelope in the VCV Library](https://library.vcvrack.com/NYSTHI/b208_envelope)
