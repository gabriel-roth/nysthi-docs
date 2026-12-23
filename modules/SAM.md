# SAM

**Tags:** [Speech](../TAGS.md#speech)

SAM is a version of S.A.M., the speech synthesizer for the Commodore 64. Type a sentence, press **START**, and it speaks in a buzzy, robotic voice. You can also spell words out phonetically, and speed, pitch, and the character of the voice are all under CV control.

![SAM panel](images/SAM.png)

*The default sentence. ONESHOT is off, so the sentence repeats.*

## Basic use

1. Click the blue field and type a sentence. Keep it under about 90 characters.
2. Press **START**.
3. By default, the sentence repeats until you stop it. Press **ONESHOT** to have it spoken once per trigger.

## Controls

Every button except PHONETIC MODE has a trigger input that does the same thing.

| Control | Function |
|---|---|
| **START** | Speaks the sentence from the beginning. |
| **STOP** | Pauses. Press it again to continue from the same place. |
| **ONESHOT** | On: speaks once and stops. Off (the default): repeats. |
| **SPEED** | Speaking speed. The default sentence takes from about 6 seconds down to less than 1. |
| **PITCH** | Pitch of the voice, about 50 to 300 Hz. |
| **MOUTH**, **THROAT** | Change the character of the voice, like changing the shape of the speaker's mouth and throat. |
| **VOLUME** | Output level. The default gives 4 to 5 V peaks; fully up doubles that. |
| **SING MODE** | Changes how the pitch moves within words. |
| **PHONETIC MODE** | Reads the text as phonetic codes instead of English. See below. |
| **RANDOM** | Loads one of about 350 built-in sentences. |
| **ERROR** light | Lights when the phonetic text contains something SAM can't read. |

SPEED, PITCH, MOUTH, THROAT, and VOLUME each have a CV jack with a small knob for the amount.

| Output | Function |
|---|---|
| **out** | The voice. |
| **eoc** | End of cycle: a trigger each time the sentence ends. |

Changes to SPEED, PITCH, MOUTH, and THROAT take effect the next time the sentence starts or repeats, not in the middle of a word.

## Phonetic mode

SAM converts English into phonetic codes before it speaks, and it sometimes gets the pronunciation wrong. In phonetic mode, you write the codes yourself. "Hello, my name is SAM" looks like this:

`/HEHLOW, MAY NEYM IHZ SAEM.`

A number after a vowel adds stress: `/HEH4LOW`. If the ERROR light comes on, SAM stays silent until you fix the text.

## Menu

**Random Sentence Mode** is on by default: RANDOM picks any sentence. Turn it off and RANDOM steps through the list in order.

<!-- bugs
## Bugs

- **The voice changes with Rack's sample rate.** At 48 kHz, it's 9% faster and higher than at 44.1 kHz. At 96 kHz, it's more than twice as fast and high. For the intended voice, set Rack to 44.1 kHz. Otherwise, turn SPEED and PITCH down to compensate.
-->

## Gotchas

- **Typing nonsense words can crash or freeze Rack for good.** Repeating XXXX or QQQQ does it within 20 to 70 characters. SAM works out the pronunciation at every keystroke, so it happens while you type and unsaved work is lost. Ordinary text, unusual names, and long strings of digits are safe.
- **Positive voltage at the SPEED and PITCH inputs makes the voice slower and lower.** Invert the CV for the opposite.
- **PITCH isn't tuned to 1 V/oct.**
- **English text longer than about 100 characters is cut off.** Phonetic text can be longer, up to about 250 characters.

[SAM in the VCV Library](https://library.vcvrack.com/NYSTHI/SAM)
