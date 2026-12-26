---
title: Decoders and Encoders
tags:
  - digital-logic
  - decoder
  - encoder
  - combinational
created: 2026-12-19
type: concept-note
related:
  - "[[04 Combinational Logic/22 Combinational Logic|25 Combinational Logic]]"
  - "[[04 Combinational Logic/23 Multiplexers and Demultiplexers|26 Multiplexers and Demultiplexers]]"
---

# Decoders and Encoders

> [!abstract] At a glance
> A decoder converts an n-bit input code into one of up to $2^n$ output lines. An encoder performs the reverse mapping from an active input line to a binary code.

**Contents:** [[#Decoder]] · [[#2-to-4 decoder]] · [[#Encoder]] · [[#Priority encoder]] · [[#Seven-segment decoder]] · [[#Design checks]] · [[#Interview questions]] · [[#Sources]]

---

## Decoder

A decoder activates the output associated with its input code. Outputs may be active-high or active-low; enable inputs may also be present.

![Decoder and encoder block diagram](../_assets/decoder-encoder.svg)

### 2-to-4 decoder

Assume active-high outputs and an enabled decoder.

| A1 | A0 | Y0 | Y1 | Y2 | Y3 |
|---:|---:|---:|---:|---:|---:|
| 0 | 0 | 1 | 0 | 0 | 0 |
| 0 | 1 | 0 | 1 | 0 | 0 |
| 1 | 0 | 0 | 0 | 1 | 0 |
| 1 | 1 | 0 | 0 | 0 | 1 |

Equations:

$$Y_0=\overline{A_1}\overline{A_0},\quad
Y_1=\overline{A_1}A_0$$
$$Y_2=A_1\overline{A_0},\quad
Y_3=A_1A_0$$

## Encoder

A basic 4-to-2 encoder assumes exactly one input is active:

| D3 | D2 | D1 | D0 | A1 | A0 |
|---:|---:|---:|---:|---:|---:|
| 0 | 0 | 0 | 1 | 0 | 0 |
| 0 | 0 | 1 | 0 | 0 | 1 |
| 0 | 1 | 0 | 0 | 1 | 0 |
| 1 | 0 | 0 | 0 | 1 | 1 |

If multiple inputs can be asserted, the basic encoder's output may be ambiguous.

## Priority encoder

A priority encoder resolves simultaneous active requests by assigning priority, often to the highest-numbered input. A valid output indicates whether any request is active. A keyboard encoder may use a priority scheme, scanning, and debounce logic.

## Seven-segment decoder

A seven-segment display has LED segments labeled a through g. A decoder maps a BCD or binary-coded input to segment control outputs. Common-anode and common-cathode displays require different output polarity and driver behavior.

![Seven-segment display segment labels](../_assets/seven-segment.svg)

The exact glyph mapping for invalid BCD values is device-specific. Check the decoder IC truth table, blanking inputs, lamp-test behavior, and active output polarity.

## Design checks

- Is the output active-high or active-low?
- Is an enable pin active-high or active-low?
- What happens for invalid input codes?
- Is priority required?
- Does the decoder drive the display current directly, or is an external driver needed?
- Are propagation delay and glitches relevant to downstream latches?

## Interview questions

> [!question]- How many outputs can an n-to-2^n decoder have?
> Up to $2^n$ outputs.

> [!question]- Why is a priority encoder used?
> It produces an unambiguous code when multiple requests may be active simultaneously.

> [!question]- What is the difference between a decoder and demultiplexer?
> A decoder activates an output based on a code. A DEMUX routes an input data signal to the selected output; an enabled decoder can often be used as a DEMUX.

## Sources

- *Practical Electronics for Inventors*, 4th ed., digital logic sections (user-provided textbook).
- [Nexperia logic IC documentation](https://www.nexperia.com/)
- [Texas Instruments logic IC documentation](https://www.ti.com/logic-circuit/overview.html)

## Related Notes

- [[04 Combinational Logic/22 Combinational Logic|25 Combinational Logic]]
- [[04 Combinational Logic/23 Multiplexers and Demultiplexers|26 Multiplexers and Demultiplexers]]
