---
title: Multiplexers and Demultiplexers
tags:
  - digital-logic
  - multiplexer
  - demultiplexer
  - combinational
created: 2026-12-19
type: concept-note
related:
  - "[[04 Combinational Logic/22 Combinational Logic|25 Combinational Logic]]"
  - "[[03 Digital Foundations/20 Boolean Algebra and Logic Gates|23 Boolean Algebra and Logic Gates]]"
  - "[[06 System Architecture/29 Logic Families and CPU Architecture|32 Logic Families and CPU Architecture]]"
---

# Multiplexers and Demultiplexers

> [!abstract] At a glance
> A multiplexer (MUX) selects one of many data inputs and forwards it to one output. A demultiplexer (DEMUX) routes one data input to one of many outputs.

**Contents:** [[#Multiplexer concept]] · [[#4-to-1 MUX]] · [[#Demultiplexer concept]] · [[#MUX vs DEMUX vs decoder]] · [[#Boolean implementation]] · [[#IC selection]] · [[#Interview questions]] · [[#Sources]]

---

## Multiplexer concept

An $N$-input MUX requires $\log_2(N)$ select bits when $N$ is a power of two. Select lines determine which input is connected to the output.

![Multiplexer block diagram](../_assets/mux-demux.svg)

### 4-to-1 MUX

For select inputs $S_1,S_0$:

| $S_1$ | $S_0$ | Output |
|---:|---:|---|
| 0 | 0 | $D_0$ |
| 0 | 1 | $D_1$ |
| 1 | 0 | $D_2$ |
| 1 | 1 | $D_3$ |

The output equation is:

$$Y=\overline{S_1}\overline{S_0}D_0+\overline{S_1}S_0D_1+S_1\overline{S_0}D_2+S_1S_0D_3$$

## Demultiplexer concept

A DEMUX has one data input, select inputs, and multiple outputs. For a 1-to-4 DEMUX, one of four outputs receives the input when enabled; other outputs remain inactive according to the device's polarity.

| $S_1S_0$ | Selected output |
|---|---|
| 00 | $Y_0$ |
| 01 | $Y_1$ |
| 10 | $Y_2$ |
| 11 | $Y_3$ |

The DEMUX can be used for channel routing, chip selects, and serial-to-parallel control signals. A decoder with an enable often performs a similar function.

## MUX vs DEMUX vs decoder

| Block | Direction | Function |
|---|---|---|
| MUX | Many inputs to one output | Select data source |
| DEMUX | One input to many outputs | Route data |
| Decoder | Binary code to one-of-many outputs | Address or instruction decode |

## Boolean implementation

A MUX can implement arbitrary Boolean functions by tying each data input to logic 0, logic 1, or another variable based on the truth table. This is a systematic design technique: choose select variables, then assign each data input the corresponding residual function.

## IC selection

Common families include 74HC157 (quad 2-to-1 MUX), 74HC153 (dual 4-to-1 MUX), 74HC151 (8-to-1 MUX), and 74HC154 (4-to-16 decoder/demultiplexer-style device). These are examples, not universal pin-compatible substitutes. Check manufacturer datasheets for supply voltage, enable polarity, output polarity, propagation delay, and pinout.

## Interview questions

> [!question]- How many select lines does an 8-to-1 MUX need?
> Three, because $2^3=8$.

> [!question]- Can a MUX implement a logic function?
> Yes. Tie its data inputs to 0, 1, or variables according to the function's truth table.

> [!question]- How is a DEMUX different from a decoder?
> A DEMUX routes a data signal to one output. A decoder activates an output corresponding to a binary input code; a decoder with enable can act like a DEMUX.

## Sources

- *Practical Electronics for Inventors*, 4th ed., digital logic/combinational circuit sections (user-provided textbook).
- [Nexperia logic IC product data](https://www.nexperia.com/)
- [Texas Instruments logic selection and datasheets](https://www.ti.com/logic-circuit/overview.html)
- [Electronics Tutorials: Demultiplexer](https://www.electronics-tutorials.ws/combination/comb_3.html)

## Related Notes

- [[04 Combinational Logic/22 Combinational Logic|25 Combinational Logic]]
- [[03 Digital Foundations/20 Boolean Algebra and Logic Gates|23 Boolean Algebra and Logic Gates]]
- [[06 System Architecture/29 Logic Families and CPU Architecture|32 Logic Families and CPU Architecture]]
