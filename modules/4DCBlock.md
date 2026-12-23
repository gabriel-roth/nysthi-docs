# Quad DC Block

**Tags:** [Filter](../TAGS.md#filter), [Quad](../TAGS.md#quad), [Utility](../TAGS.md#utility)

Quad DC Block is four independent high-pass filters that remove DC offset from audio. All four have a 6 dB/octave slope and share one cutoff frequency, which you set in the menu.

![Quad DC Block panel](images/4DCBlock.png)

*The four channels, each with its own input and output.*

## Controls

| Control | Function |
|---|---|
| **IN** 1 to 4 | Inputs. |
| **OUT** 1 to 4 | The same signals without DC. |

## Menu

The menu sets the cutoff frequency for all four channels: 5, 10 (default), 15, 20, 25, or 30 Hz. Lower settings leave more bass, and higher ones remove an offset faster.

<!-- graph: dcblock -->
<!-- fold -->
| Setting | Loss at 50 Hz | Loss at 100 Hz |
|---|---|---|
| 10 Hz | 0.2 dB | Less than 0.1 dB |
| 30 Hz | 1.3 dB | 0.4 dB |

At 10 Hz, a 5 V offset falls below 0.5 V in about 40 ms.

## Gotchas

- **Don't use it on CV.** It pulls any steady voltage to 0.
- **A sudden change in offset still causes a thump**, because the jump passes through before it decays.
- **The inputs are mono.** Only the first channel of a polyphonic cable is used.

[Quad DC Block in the VCV Library](https://library.vcvrack.com/NYSTHI/4DCBlock)
