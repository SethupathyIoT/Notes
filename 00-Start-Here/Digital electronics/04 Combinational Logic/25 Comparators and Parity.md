---
title: Comparators and Parity Circuits
tags:
  - digital-logic
  - comparator
  - parity
  - combinational
created: 2026-12-19
type: concept-note
related:
  - "[[04 Combinational Logic/22 Combinational Logic|25 Combinational Logic]]"
  - "[[03 Digital Foundations/20 Boolean Algebra and Logic Gates|23 Boolean Algebra and Logic Gates]]"
---

# Comparators and Parity Circuits

> [!abstract] At a glance
> A digital magnitude comparator determines whether one binary word is greater than, equal to, or less than another. Parity circuits use XOR logic to detect selected classes of bit errors.

**Contents:** [[#Magnitude comparator]] · [[#Equality with XNOR]] · [[#Parity generator and checker]] · [[#Limitations]] · [[#Interview questions]] · [[#Sources]]

---

![[Attachments/comparator-parity.svg]]

## Magnitude comparator

For two unsigned words A and B, a comparator produces three mutually exclusive results:
- $A>B$
- $A=B$
- $A<B$

For a one-bit comparator:

| A | B | A>B | A=B | A<B |
|---:|---:|---:|---:|---:|
| 0 | 0 | 0 | 1 | 0 |
| 0 | 1 | 0 | 0 | 1 |
| 1 | 0 | 1 | 0 | 0 |
| 1 | 1 | 0 | 1 | 0 |

For multi-bit numbers, compare from the most significant bit. The first differing bit determines the relation.

## Equality with XNOR

Two bits are equal when their XNOR output is 1. For n-bit equality:

$$EQ=\prod_{i=0}^{n-1}(A_i\odot B_i)$$

Here $\odot$ denotes XNOR and the product denotes AND.

## Parity generator and checker

Even parity makes the total number of 1 bits, including the parity bit, even. Odd parity makes it odd.

For data bits $D_0...D_{n-1}$, an even-parity bit is:

$$P_{even}=D_0\oplus D_1\oplus\cdots\oplus D_{n-1}$$

An odd-parity bit is its complement.

A parity checker XORs all received data bits and the parity bit. A zero result indicates correct even parity; a one result indicates a parity error.

## Limitations

Parity detects any odd number of bit flips, but it cannot detect all even-numbered errors and cannot correct an error. For robust communication/storage, use an error-detection/correction method appropriate to the risk, such as CRC or ECC.

## Interview questions

> [!question]- Why is XNOR useful in a comparator?
> XNOR returns 1 when two corresponding bits are equal.

> [!question]- Can parity correct an error?
> No. Basic parity only detects some errors; it does not identify or repair the erroneous bit.

> [!question]- What kind of errors can a parity bit miss?
> An even number of bit flips can preserve the parity and go undetected.

## Sources

- *Practical Electronics for Inventors*, 4th ed., digital logic sections (user-provided textbook).
- [Texas Instruments logic product documentation](https://www.ti.com/logic-circuit/overview.html)
- [Nexperia logic IC documentation](https://www.nexperia.com/)

## Related Notes

- [[04 Combinational Logic/22 Combinational Logic|25 Combinational Logic]]
- [[03 Digital Foundations/20 Boolean Algebra and Logic Gates|23 Boolean Algebra and Logic Gates]]
