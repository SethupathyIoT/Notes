---
title: Logic Minimization
tags: [digital-logic, k-map, minimization]
---

# Logic Minimization

> [!abstract] At a glance
> K-maps and Quine–McCluskey find simpler equivalent functions. The goal is a correct, implementable circuit—not merely the shortest equation.

> [!warning] Common trap
> K-map neighbors use Gray-code order. Diagonal cells are not adjacent; edge cells can wrap around.


Minimization finds a simpler Boolean expression or circuit implementing the same truth table. It can reduce gates, literals, delay, wiring, area, or power. Fewer literals do not guarantee the fastest or lowest-power implementation; the target device matters.

## Karnaugh maps

K-map cells are arranged in Gray-code order so adjacent cells differ in exactly one variable. For an SOP result:

1. Enter a 1 for each minterm where output is 1.
2. Group adjacent 1s in rectangles of 1, 2, 4, 8, etc. cells.
3. Use large groups; groups may wrap around opposite map edges.
4. Every required 1 must be covered; groups can overlap.
5. Keep only variables that remain constant in each group.

For POS, group zeros instead. Diagonal cells are not adjacent.

Example: F(A,B,C)=Σm(1,3,5,7). The binary rows are 001, 011, 101, 111. C=1 in all four; A and B vary, so F=C.

![[three-variable-kmap.svg|782]]

K-maps are practical for small functions, commonly 2–4 variables and sometimes 5–6. More variables make grouping difficult.

## Don't-care conditions

A don't-care is an input combination whose output is irrelevant or impossible in the actual system. It may be assigned 0 or 1 to create a larger group. Do not label a code invalid merely because it is inconvenient: startup, fault, test, or corrupted input may make it occur. Define safe recovery behavior where needed.

## Quine–McCluskey method

This tabular method offers a systematic approach for larger functions:

1. Write minterms in binary and group them by number of ones.
2. Combine terms from neighboring groups that differ in one bit; replace that bit with a dash.
3. Repeat until no further combinations are possible.
4. Uncombined terms are prime implicants.
5. Build a chart of prime implicants versus required minterms.
6. Select essential prime implicants, then cover remaining minterms with a low-cost set.

It is well suited to automation but can grow exponentially. Modern synthesis tools use heuristic, technology-aware optimization.

## Canonical forms and verification

Canonical SOP is a sum of minterms; canonical POS is a product of maxterms. Standard forms may be simplified. State variable order and index convention before interpreting Σm or ΠM.

After simplifying, check the new expression against every truth-table row. Also examine path depth and hazards: different gate delays can produce short glitches. A consensus term or registered boundary may be needed where hazard-free behavior matters.

## Related study notes

[[23 Boolean Algebra and Logic Gates]] · [[25 Combinational Logic]]
