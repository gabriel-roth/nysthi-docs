# Bitshifter BOH!NGLER

**Tags:** [Clock generator](../TAGS.md#clock-generator), [Noise](../TAGS.md#noise), [Polyphonic](../TAGS.md#polyphonic), [Random](../TAGS.md#random), [Sample and hold](../TAGS.md#sample-and-hold)

Bitshifter is a 256-bit shift register with 16 voltage outputs. On each clock, 1 to 16 new bits enter the register and the same number fall off the end. Each output converts its own block of 16 bits to a voltage. The new bits come from a noise generator, a built-in triangle oscillator, or an external signal.

At a low **BITSHIFT** setting, each new voltage is related to the one before, and the outputs form long chains of related patterns. At 16, the module is a 16-stage analog shift register.

![Bitshifter BOH!NGLER panel](images/Bitshifter.png)

*Noise is feeding the register, 4 bits at a time, at 100 Hz. XOR is on.*

## Basic use

1. Patch output 1, at the top left, to the CV you want to modulate.
2. Press **USE RND** for random voltages. A new module uses the oscillator instead, at 0.017 Hz, so its voltages change slowly.
3. Set the clock speed on the top display, or patch a clock to **CLK IN**.
4. Raise **BITSHIFT** to make each voltage more independent of the last.

## Controls

Red displays are settings: drag up or down to change them, and right-click to restore the default. Green displays show the speed after CV.

| Control | Function |
|---|---|
| **CLK IN** | External clock, which replaces the internal one. |
| **CLOCK** (four outputs) | Trigger, square, rising ramp, and falling ramp, all 0 to 10 V. |
| **Hz**, upper pair | Clock speed, 0.01 Hz to 8 kHz. Default 10 Hz. |
| Knob and jack beside it | Clock speed CV and its amount. At maximum, 1 V doubles the speed, 2 V triples it, and −1 V stops the clock. |
| **USE RND**, **USE VCO** | Source of the new bits: noise or the inner oscillator. Pressing either button switches to the other source. A trigger at the jack does the same. |
| **BITSHIFT** | Number of bits to shift on each clock, 1 to 16. Default 1. |
| **INNER VCO** | Output of the oscillator, a ±5 V triangle. |
| **Hz**, lower pair | Oscillator speed, 0.01 Hz to 8 kHz. Default 0.017 Hz. |
| Knob and jack beside it | Oscillator speed CV and its amount, like those for the clock. |
| **XOR** (button and jack) | Feeds the end of the register back into the start. On by default. |
| **EXT IN** | External source. While it's patched, it replaces the noise and the oscillator. |
| Bit display | The 256 bits in the register. |
| Outputs 1 to 16 | Read left to right, top to bottom. Output 1 has the newest bits. |
| **SCALE-OFFSET** | Multiplies the outputs by 0 to 2 (default 1) and adds −5 to 5 V (default 0). The result is limited to ±10 V. |
| **UNIPOLAR** | Changes the output range from ±5 V to 0 to 10 V. |

SCALE, OFFSET, and UNIPOLAR take effect on the next clock.

## External input

The signal at EXT IN is converted to as many bits as BITSHIFT is set to, over a range of −5 to 5 V. At 1 bit, positive voltages up to 5 V enter a 1, and 0 V or less enters a 0.

At BITSHIFT 16, output 1 samples EXT IN on each clock and the earlier values move along to outputs 2 to 16. With UNIPOLAR off, they keep their original voltages.

## XOR

With XOR off, bits that reach the end are lost. With XOR on, each clock takes the bit falling off the end and, if it's a 1, flips one of the incoming bits.

You can use this to loop a pattern. Set BITSHIFT to 1, let the register fill with noise, and then patch a constant 0 V or −5 V to EXT IN. The incoming bits are now all 0, so the old ones come around unchanged and the pattern repeats every 256 clocks. At higher BITSHIFT settings only one bit in each group is fed back, and the pattern loses most of its variety.

## Menu

- **Clean All Bits** and **Set All Bits** fill the register with 0s or 1s.
- **Poly channels from output 1** turns output 1 into a polyphonic output that carries outputs 1 to 16, or as many of them as you choose. The other jacks keep working.

<!-- bugs
## Bugs

- **EXT IN wraps around outside ±5 V.** 6 V is read as −4 V, and at BITSHIFT 1 a 10 V gate is read as 0. Attenuate the signal to ±5 V.
-->

## Gotchas

- **BITSHIFT settings above 10 can crash Rack.** The module reads memory that doesn't belong to it. It's most likely at 16, and it isn't predictable. Stay at 10 or below, or save your patch before you try a higher setting.
- **The register isn't saved.** The settings are, but the outputs start from an empty register when you open a patch.
- **The jacks beside USE RND and XOR respond to any voltage above 0**, and must return to 0 V or below before they respond again. CLK IN must also return to 0.
- **The trigger output stays high at clock speeds above 1 kHz.** Its triggers are 1 ms long and run together. Use the square output.

[Bitshifter BOH!NGLER in the VCV Library](https://library.vcvrack.com/NYSTHI/Bitshifter)
