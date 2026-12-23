# EnvelopeFollower Envelope Follower

**Tags:** [Delay](../TAGS.md#delay), [Envelope follower](../TAGS.md#envelope-follower), [Visual](../TAGS.md#visual)

EnvelopeFollower is an envelope follower with separate rise and fall times, a scope, and scaling and offset for the output. It also passes the audio through, and can delay the audio and the envelope independently by up to 0.2 seconds.

![EnvelopeFollower Envelope Follower panel](images/NYEnvFollower.png)

*The scope is on, showing the input in gray and the envelope in green.*

## Basic use

1. Patch a sound to **SIGNAL IN**.
2. Set **REL** to about 0.6, so that the envelope holds steady between the cycles of a tone.
3. If the envelope is too low, turn up **GAIN IN** or **SCALE**.
4. For a slower release, turn REL up a little at a time. The top of the knob is extremely slow.

## Controls

| Control | Function |
|---|---|
| **SIGNAL IN** | Audio input. A polyphonic cable is summed to one channel. |
| **GAIN IN** | Gain ahead of the follower, 0 to 5 times. Default 1. Doesn't affect SIGNAL OUT. |
| **SMOOTHNESS** | Shape of the rise and fall. 0 (the default) is linear. Toward 1 it becomes a curve that slows down as it approaches its target, and takes about 5 times as long. |
| **ATT** | Rise time. Default 0.4. |
| **REL** | Fall time. Default 0.4. |
| **SCALE** (upper) | Multiplies the envelope by −5 to 5. Default 1. |
| **OFFSET** | Adds −5 to 5 V, after SCALE. Default 0. |
| **DELAY ENV** | Delays the envelope, 0 to 0.2 seconds. |
| **ENVELOPE OUT** | The envelope. |
| **DELAY SIGNAL** | Delays the audio, 0 to 0.2 seconds. |
| **SIGNAL OUT** | The audio, otherwise unchanged. |
| **OSZI ON-OFF** | Turns the scope on. |
| **SCALE** (lower left) | Vertical range of the scope. |
| **SCALE** (lower right) | Time range of the scope. Higher settings show less time. |

## ATT and REL times

These are the times for the envelope to move by 5 V with SMOOTHNESS at 0.

<!-- graph: follower -->
<!-- fold -->
| Setting | Time for 5 V |
|---|---|
| 0 | Instant |
| 0.2 | 0.2 ms |
| 0.3 | 1.3 ms |
| 0.4 | 8 ms |
| 0.5 | 50 ms |
| 0.6 | 0.3 seconds |
| 0.7 | 2 seconds |
| 0.8 | 13 seconds |
| 1 | Over 8 minutes |

These settings fix the slope, not the duration: with SMOOTHNESS at 0, a change of 1 V takes a fifth of these times and a change of 10 V takes twice as long.

With REL at 1, the envelope practically holds the highest level it has reached. With ATT at 1, it practically never rises.

## Ripple

The follower tracks the waveform itself, so with a fast REL the envelope dips between cycles. A ±5 V sine wave gives these results:

| ATT | REL | 50 Hz | 200 Hz | 1000 Hz |
|---|---|---|---|---|
| 0.4 | 0.4 (default) | 1.6 to 4.8 V | 3.1 to 3.9 V | 3.4 to 3.6 V |
| 0.2 | 0.5 | 4.2 to 5 V | 4.8 to 5 V | 5 V |
| 0.2 | 0.6 | 4.9 to 5 V | 5 V | 5 V |

To follow the true peak level, set ATT to 0.2 and REL to 0.6.

## Lookahead

To make a filter or VCA open before a sound arrives, turn up **DELAY SIGNAL** and use SIGNAL OUT as your audio.

## The scope

The scope draws the incoming audio in gray and the envelope in green. At the default settings, the full height is ±10 V and the width is about a quarter of a second. Each whole step on the lower SCALE knobs doubles or halves the range.

<!-- bugs
## Bugs

- **Unplugging SIGNAL IN freezes both outputs.** The envelope stays at its last level instead of falling. Turn the source down before you unplug it.
- **The scope setting isn't saved.** The scope is off whenever you open a patch. Press OSZI ON-OFF again.
-->

## Gotchas

- **OFFSET does nothing until something is patched to SIGNAL IN.** The output stays at 0 V.
- **The output isn't limited.** With SCALE and OFFSET at 5, a 10 V input gives 55 V.

[EnvelopeFollower Envelope Follower in the VCV Library](https://library.vcvrack.com/NYSTHI/NYEnvFollower)
