# CV Spread

**Tags:** [Hardware clone](../TAGS.md#hardware-clone), [Polyphonic](../TAGS.md#polyphonic), [Utility](../TAGS.md#utility)

CV Spread derives six evenly spaced voltages from two inputs. The spacing is the difference between **INPUT A** and **OFFSET B**: the top three outputs step away from A by that amount, and the bottom three step the other way. If A and B are equal, all six outputs are the same. It's a Serge-style module based on the CGS CV Spread.

For example, patch a pitch to A and the same pitch plus a small voltage to B, and send the outputs to six oscillators. As the difference grows, the oscillators spread from a unison to a detuned cluster to a wide chord.

![CV Spread panel](images/CVSpread.png)

*There are no controls: everything depends on the two inputs.*

## Jacks

The last two columns are examples, from top to bottom of the panel.

| Jack | Function | A = 3 V, B = 2 V | A = 2 V, B unpatched |
|---|---|---|---|
| **A+(A-B)\*3** | Three steps away from B | 6 V | 8 V |
| **A+(A-B)\*2** | Two steps | 5 V | 6 V |
| **A+(A-B)\*1** | One step | 4 V | 4 V |
| **INPUT A** | Center of the spread | | |
| **A-(A-B)\*1** | One step toward B, which is always equal to B | 2 V | 0 V |
| **A-(A-B)\*2** | Two steps, past B | 1 V | −2 V |
| **A-(A-B)\*3** | Three steps | 0 V | −4 V |
| **OFFSET B** | Sets the spacing | | |

An unpatched input counts as 0 V.

## Gotchas

- **Outputs quickly get large.** With A at 5 V and B at −5 V, they run from −25 to 35 V. To keep them small, keep A and B close together.
- **B is not a spread amount.** What counts is its distance from A. With A at 5 V, raising B from 0 *narrows* the spread until B reaches 5 V, and then widens it again with the order of the outputs reversed.
- **A mono cable applies only to channel 1 of a polyphonic one.** If A is polyphonic and B is mono, B counts as 0 V for channels 2 and up. The number of output channels follows the input with the most.

[CV Spread in the VCV Library](https://library.vcvrack.com/NYSTHI/CVSpread)
