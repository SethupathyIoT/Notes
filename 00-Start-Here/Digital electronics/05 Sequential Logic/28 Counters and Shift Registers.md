---
title: Counters and Shift Registers
tags:
  - digital-logic
  - counter
  - shift-register
  - sequential
created: 2026-12-19
type: concept-note
related:
  - "[[05 Sequential Logic/27 Sequential Circuits and State Machines|30 Sequential Circuits and State Machines]]"
  - "[[04 Combinational Logic/26 Arithmetic Circuits|29 Arithmetic Circuits]]"
---

# Counters and Shift Registers

> [!abstract] At a glance
> Counters are sequential circuits that move through a defined state sequence. Shift registers store bits and move them between stages on clock events.

**Contents:** [[#Binary counters]] · [[#Ripple and synchronous counters]] · [[#Modulo counters]] · [[#Shift registers]] · [[#Timing and design checks]] · [[#Interview questions]] · [[#Sources]]

---

## Binary counters

A binary counter with n flip-flops has up to $2^n$ states. An n-bit up-counter increments modulo $2^n$ unless reset or modified.

| Clock count | Q2 | Q1 | Q0 |
|---:|---:|---:|---:|
| 0 | 0 | 0 | 0 |
| 1 | 0 | 0 | 1 |
| 2 | 0 | 1 | 0 |
| 3 | 0 | 1 | 1 |
| 4 | 1 | 0 | 0 |
| 5 | 1 | 0 | 1 |
| 6 | 1 | 1 | 0 |
| 7 | 1 | 1 | 1 |
| 8 | 0 | 0 | 0 |

## Ripple and synchronous counters

![Counter timing comparison](../_assets/counter-timing.svg)

### Ripple counter

Each stage is clocked from the preceding stage output. This is simple, but delays accumulate and outputs do not change simultaneously. Decoding ripple-counter outputs can produce transient glitches.

### Synchronous counter

All flip-flops share the same clock. Combinational logic computes each stage's next state. This is usually more predictable at higher speeds, though the next-state path must meet setup timing.

## Modulo counters

A modulo-N counter cycles through N states. A mod-10 counter requires four flip-flops but uses only ten states; unused states need defined recovery behavior. Counter reset polarity and whether reset is synchronous/asynchronous are device-specific.

A decade counter is often used in decimal counting and display circuits. A 4017 is a decoded decade counter with one active output at a time; verify its clock, reset, and enable behavior from the exact datasheet.

## Shift registers

| Type | Data input | Data output | Typical use |
|---|---|---|---|
| SISO | Serial | Serial | Delay line |
| SIPO | Serial | Parallel | Serial-to-parallel expansion |
| PISO | Parallel | Serial | Parallel-to-serial conversion |
| PIPO | Parallel | Parallel | Temporary storage |
| Bidirectional | Serial/parallel | Serial/parallel | Shift left or right |

A shift register can expand MCU GPIO, serialize outputs, capture serial inputs, or generate patterns. For cascaded serial devices, check clock polarity/phase, latch timing, setup/hold, and bit order.

## Timing and design checks

- Define active clock edge.
- Identify reset/set polarity and priority.
- Check maximum clock frequency and setup/hold time.
- Consider propagation delay and ripple effects.
- Define behavior for unused states.
- Ensure asynchronous inputs are synchronized before use in synchronous logic.

## Interview questions

> [!question]- How many states does a 4-bit binary counter have?
> $2^4=16$ states.

> [!question]- What is the difference between ripple and synchronous counters?
> Ripple stages are clocked from previous-stage outputs; synchronous stages share a common clock and use next-state logic.

> [!question]- What is a modulo-10 counter?
> A counter that cycles through ten defined states and then returns to its starting state.

> [!question]- What is a SIPO shift register used for?
> It converts serial data into parallel outputs, often reducing the number of MCU pins needed.

## Sources

- *Practical Electronics for Inventors*, 4th ed., digital sequential logic sections (user-provided textbook).
- [Nexperia logic IC documentation](https://www.nexperia.com/)
- [Texas Instruments shift-register and counter datasheets](https://www.ti.com/logic-circuit/flip-flops-latches-registers/overview.html)

## Related Notes

- [[05 Sequential Logic/27 Sequential Circuits and State Machines|30 Sequential Circuits and State Machines]]
- [[04 Combinational Logic/26 Arithmetic Circuits|29 Arithmetic Circuits]]
