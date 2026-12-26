---
title: Boolean Algebra and Logic Gates
tags:
  - digital-logic
  - boolean-algebra
  - logic-gates
  - diode-logic
created: 2026-12-19
type: concept-note
related:
  - "[[18 Number Systems and Binary Codes]]"
  - "[[21 Logic Minimization]]"
  - "[[22 Combinational Logic]]"
  - "[[09 Diode]]"
---

# Boolean Algebra and Logic Gates

> [!abstract] At a glance
> Boolean algebra describes the function; gates implement it. Truth tables, De Morgan's laws, and SOP/POS forms connect the two.

> [!tip] Focus
> Track complements carefully. NAND and NOR can each implement any Boolean function.

## Boolean variables and gate behavior

Boolean variables have two values, 0 and 1. AND is written $AB$, OR as $A+B$, NOT as $A'$, and XOR as $A \oplus B$.

| A | B | AND | OR | NAND | NOR | XOR | XNOR |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 0 | 0 | 0 | 0 | 1 | 1 | 0 | 1 |
| 0 | 1 | 0 | 1 | 1 | 0 | 1 | 0 |
| 1 | 0 | 0 | 1 | 1 | 0 | 1 | 0 |
| 1 | 1 | 1 | 1 | 0 | 0 | 0 | 1 |

AND is 1 only when all inputs are 1; OR is 1 when any input is 1; XOR is 1 when inputs differ; XNOR is 1 when they match. NAND and NOR are inverted AND and OR. A small bubble on a logic symbol denotes inversion.

![[logic-gates-truth.svg|782]]

## Laws of Boolean algebra

| Law | Identities |
|---|---|
| Identity | $A+0=A$; $A\cdot1=A$ |
| Domination | $A+1=1$; $A\cdot0=0$ |
| Idempotent | $A+A=A$; $AA=A$ |
| Complement | $A+A'=1$; $AA'=0$ |
| Involution | $(A')'=A$ |
| Commutative | $A+B=B+A$; $AB=BA$ |
| Associative | $(A+B)+C=A+(B+C)$; $(AB)C=A(BC)$ |
| Distributive | $A(B+C)=AB+AC$; $A+BC=(A+B)(A+C)$ |
| Absorption | $A+AB=A$; $A(A+B)=A$ |
| De Morgan | $(AB)'=A'+B'$; $(A+B)'=A'B'$ |

Example: $AB+AB'=A(B+B')=A$. De Morgan's rules move inversion through an expression by swapping AND with OR.

## SOP, POS, minterms, and maxterms

- **SOP (sum of products):** OR of AND terms, e.g. $A'B+AC$.
- **POS (product of sums):** AND of OR terms, e.g. $(A+B')(A'+C)$.
- **Minterm:** product containing every input variable once; it is true for one truth-table row.
- **Maxterm:** sum containing every input variable once; it is false for one row.

For a stated variable order, list rows where $F=1$ to write canonical $F=\Sigma m(...)$. List rows where $F=0$ to write $F=\Pi M(...)$. Canonical forms include every variable in each term; simplified forms may omit variables.

## Universal gates

NAND alone can form NOT, AND, and OR:

- NOT: $A$ NAND $A=A'$.
- AND: invert the NAND output.
- OR: $A'$ NAND $B'=A+B$.

NOR alone is also universal. Use De Morgan's theorem to transform a gate network while preserving inversion bubbles. SOP maps naturally to AND-OR or NAND-NAND; POS maps to OR-AND or NOR-NOR.

## Diode-resistor logic

Before integrated logic families became common, **diodes and resistors** could implement simple logic functions. This is called diode-resistor logic (DRL).

![Diode OR and AND gate circuits](../_assets/diode-logic.svg)

### Diode OR

Each input connects through a diode to the output node. A pull-down resistor holds the output LOW when every input is LOW. With positive logic, any HIGH input forward-biases its diode and raises the output.

$$
Y=A+B
$$

### Diode AND

The diode directions are reversed and a pull-up resistor holds the output HIGH. Any LOW input conducts through its diode and pulls the output LOW. Only when all inputs are HIGH does the output remain HIGH.

$$
Y=A\cdot B
$$

| A | B | OR | AND |
|---:|---:|---:|---:|
| 0 | 0 | 0 | 0 |
| 0 | 1 | 1 | 0 |
| 1 | 0 | 1 | 0 |
| 1 | 1 | 1 | 1 |

> [!warning] Why DRL is limited
> A conducting diode causes a voltage drop. Diode logic does not provide inversion, gain, or logic-level restoration. Cascading stages can reduce noise margin, and loading/fan-out are limited. Modern logic is generally implemented with transistor-based families such as CMOS or TTL.

See [[09 Diode]] for the PN junction, diode symbols, forward/reverse bias, practical diode circuits, and component selection.

## CMOS logic and threshold functions

Static CMOS uses complementary p-channel and n-channel networks. In a stable state, one network pulls the output to a supply rail while the other is mostly off. NAND/NOR gates combine these networks. Real delay and power depend on transistor sizing, voltage, load capacitance, temperature, and switching frequency.

A threshold function outputs 1 when a weighted sum of input bits reaches a threshold. Majority logic is an example: output is 1 if more than half of the inputs are 1.

## Gate design checklist

1. Define each signal's meaning and active polarity.
2. Build the truth table.
3. Derive a canonical SOP/POS.
4. Simplify with algebra or a K-map.
5. Select gate types and account for fan-in, delay, load, and power.
6. Verify all input rows, including invalid combinations.

---

## Related study notes

- [[18 Number Systems and Binary Codes]]
- [[21 Logic Minimization]]
- [[22 Combinational Logic]]
- [[09 Diode]]
