---
title: Number Systems and Binary Codes
tags: [digital-logic, number-systems, binary-codes]
---

# Number Systems and Binary Codes

> [!abstract] At a glance
> Radix determines place weights; bit width and encoding determine how a pattern is interpreted. Binary, BCD, Gray, and character codes solve different representation problems.

> [!tip] Focus
> Write the base and bit width beside every conversion or signed-arithmetic example.


## Positional notation

In radix r, each digit d_i contributes d_i r^i. Digits are valid from 0 to r−1:

$$(d_n...d_0.d_{-1}...)_r=\sum_i d_i r^i$$

| Radix | Name | Digits |
|---:|---|---|
| 2 | Binary | 0, 1 |
| 8 | Octal | 0–7 |
| 10 | Decimal | 0–9 |
| 16 | Hexadecimal | 0–9, A–F |

Example: 101101.01₂ = 1·32+1·8+1·4+1·1+1·0.25 = 45.25₁₀.

![[binary-place-values.svg|782]]

## Base conversion methods

**Base r to decimal:** multiply every digit by its place weight and add.

**Decimal integer to base r:** repeatedly divide by r and read the remainders from last to first. Example: 173₁₀ = AD₁₆ because 173 ÷ 16 leaves remainder 13 (D), then quotient 10 (A).

**Decimal fraction to base r:** repeatedly multiply the fractional part by r and record integer parts in order. Some fractions do not terminate in the target base.

**Binary and octal:** group bits in threes around the radix point. 11010110₂ = 011 010 110₂ = 326₈.

**Binary and hexadecimal:** group bits in fours. 11010110₂ = 1101 0110₂ = D6₁₆. Pad with zeroes at the outside if needed. For octal↔hexadecimal, convert through binary.

## Binary arithmetic

One-bit addition: 0+0=0; 0+1=1; 1+0=1; 1+1=0 with carry 1. Multi-bit addition works from least significant bit to most significant bit with carry propagation.

Subtraction can use borrow rules, or fixed-width two's-complement addition: A−B=A+(~B)+1. Multiplication can be performed with shifted partial products; division uses compare, subtract, and shift steps.

## Unsigned and signed binary

N-bit unsigned range: 0 to 2^N−1. For 8 bits, that is 0…255.

N-bit two's-complement range: −2^(N−1) to 2^(N−1)−1. For 8 bits, that is −128…127. Negate by inverting all bits and adding one: +5=00000101; −5=11111011.

Carry-out is not the same as signed overflow. Overflow occurs when adding two same-sign operands produces a result with the opposite sign. In 8 bits, 01111111 (+127)+00000001 (+1)=10000000, which wraps to −128. One's-complement and sign-magnitude are alternative encodings but have two zero representations and less convenient arithmetic.

## Codes

A code assigns bit patterns to symbols or meanings. It does not necessarily make the bit pattern an ordinary binary number.

- **8421 BCD:** encode each decimal digit separately in four bits. 59₁₀ becomes 0101 1001 (BCD), whereas ordinary binary is 00111011. Nibbles 1010–1111 are invalid BCD digits.
- **Excess-3:** add 3 to each decimal digit, then encode the result in four bits. Encode each decimal digit separately.
- **Gray code:** adjacent values differ in one bit, reducing transition ambiguity in encoders. Binary-to-Gray: G=B XOR (B shifted right one place). To decode, copy the top Gray bit; each next binary bit is the previous decoded bit XOR the current Gray bit.
- **ASCII:** historical 7-bit character code; 8-bit extensions vary. UTF-8 is a variable-length encoding for Unicode.
- **EBCDIC:** 8-bit character code used in some IBM environments; its character ordering differs from ASCII.
- **Parity:** choose a parity bit so total ones are even or odd. It detects odd-numbered bit errors, not all multi-bit errors, and cannot correct an error.
- **Hamming code:** check bits can locate and correct a single-bit error. Extended Hamming can detect two-bit errors (SECDED).

A converter maps valid values from one code to another. Specify what happens on invalid patterns; use don't-care cases only when those cases are truly unreachable or don't affect safety.

## Related study notes

[[17 Digital Systems and Signals]] · [[20 Boolean Algebra and Logic Gates]] · [[19 Code Converters]]
