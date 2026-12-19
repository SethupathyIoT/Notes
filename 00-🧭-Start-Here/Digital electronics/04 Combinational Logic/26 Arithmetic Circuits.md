---
title: Arithmetic Circuits
tags: [digital-logic, arithmetic, adder, subtractor]
---

# Arithmetic Circuits

> [!abstract] At a glance
> Half-adders handle two input bits; full-adders also accept carry-in. Chaining stages makes wider arithmetic, with a speed–area trade-off.

> [!warning] Common trap
> Carry-out is an unsigned condition. Signed overflow uses operand and result signs.


## Half-adder and full-adder

A half-adder adds A and B and has no carry-in:

- Sum: S=A XOR B
- Carry: C_out=AB

| A | B | S | C_out |
|---:|---:|---:|---:|
| 0 | 0 | 0 | 0 |
| 0 | 1 | 1 | 0 |
| 1 | 0 | 1 | 0 |
| 1 | 1 | 0 | 1 |

A full-adder also adds incoming carry C_in:

- S=A XOR B XOR C_in
- C_out=AB + AC_in + BC_in
- Equivalent: C_out=AB+(A XOR B)C_in

A full-adder can be built from two half-adders and an OR gate. It is the basic bit-slice for multi-bit addition.



![[full-adder.svg|720]]

## Multi-bit adders

A ripple-carry adder connects each stage's carry-out to the next stage's carry-in. It is compact and easy to build; worst-case delay grows with bit width because carry may pass through every stage.

Carry-lookahead computes carry signals in parallel. For each bit, generate G_i=A_iB_i and propagate P_i=A_i XOR B_i, so C_(i+1)=G_i+P_iC_i. Expanding the recurrence produces group logic, reducing delay at the expense of area and wiring.

A serial adder reuses one adder over multiple clock cycles with shift registers. A parallel adder uses one stage per bit. Serial saves hardware but takes more cycles.

## Half-subtractor and full-subtractor

A half-subtractor computes A−B without borrow-in:

- Difference D=A XOR B
- Borrow B_out=A'B

A full-subtractor includes borrow-in B_in:

- D=A XOR B XOR B_in
- B_out=A'B + A'B_in + BB_in

A full-subtractor can be assembled from two half-subtractors and OR logic.

## Adder-subtractor

Two's-complement subtraction uses A−B=A+(~B)+1. A shared circuit XORs each B bit with a control SUB and sets the adder carry-in to SUB. SUB=0 leaves B unchanged and adds; SUB=1 complements B and adds the extra one.

Specify operand width and signedness. Carry-out describes unsigned arithmetic; signed overflow is a separate condition.

## Where these blocks appear

Adders and subtractors are used in processors, counters, address generation, checksums, and ALUs. An ALU adds operation-select logic and may produce flags such as zero, carry, negative, and signed overflow. Read the CPU's definition of each flag.

## Related study notes

[[20 Boolean Algebra and Logic Gates]] · [[22 Combinational Logic]] · [[18 Number Systems and Binary Codes]]
