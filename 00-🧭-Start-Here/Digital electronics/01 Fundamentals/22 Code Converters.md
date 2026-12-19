---
title: Code Converters
tags: [digital-logic, codes, conversion]
---

# Code Converters

> [!abstract] At a glance
> A code converter is a combinational mapping between valid bit patterns. Define valid inputs, output code, and safe behavior for invalid patterns before simplifying logic.

> [!tip] Focus
> Treat code conversion as a truth-table problem, not as ordinary arithmetic unless the encoding is positional.


A code converter is a combinational circuit that maps one valid representation to another. It has no memory: outputs depend on the current input code.

## General method

1. Define the source and destination code.
2. List valid input patterns and the intended output for each.
3. Decide what invalid patterns should do.
4. Derive output truth tables and Boolean expressions.
5. Simplify with algebra or K-maps.
6. Verify all valid cases and any chosen invalid-case behavior.

Never treat code conversion as a simple numeric base conversion unless both codes use the same positional interpretation.



![[code-conversion.svg|920]]

## Binary to Gray and Gray to binary

Gray code changes one bit between successive values. For binary bits B_(n−1)…B_0, Gray's most significant bit equals the binary MSB; each lower Gray bit is the XOR of adjacent binary bits:

G_(n−1)=B_(n−1), G_i=B_(i+1) XOR B_i.

To convert Gray to binary, copy the MSB, then cumulative-XOR downward: B_i=B_(i+1) XOR G_i.

Example: binary 1011 gives Gray 1110:
MSB 1; then 1 XOR 0=1; 0 XOR 1=1; 1 XOR 1=0.
Decoding 1110 gives binary 1011 by cumulative XOR.

## Decimal, BCD, and Excess-3

A binary-to-decimal display converter maps a binary value to decimal digits and then to BCD or a display pattern. A decimal-to-BCD converter encodes each decimal digit into its own 4-bit nibble. BCD-to-decimal decoding is only meaningful for 0000–1001; 1010–1111 are invalid nibbles.

Excess-3 conversion adds 3 to each decimal digit and stores each result as four-bit binary. Convert each digit separately. Example: decimal 27 becomes digits 2+3=5 (0101) and 7+3=10 (1010), so Excess-3 is 0101 1010.

## Examples of converter roles

- Binary ↔ Gray for shaft encoders or transition-safe counters.
- BCD ↔ Excess-3 for decimal arithmetic or code interfacing.
- Binary → 7-segment control for numeric displays.
- Keyboard encoders map key position to a code.
- Priority encoders map multiple request lines to the highest-priority binary index.

A converter's truth table should explicitly handle invalid input values or mark them unused only when the real system guarantees they cannot occur.

## Related study notes

[[21 Number Systems and Binary Codes]] · [[25 Combinational Logic]] · [[29 Arithmetic Circuits]]
