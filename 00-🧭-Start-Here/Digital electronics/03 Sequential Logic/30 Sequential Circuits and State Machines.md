---
title: Sequential Circuits and State Machines
tags: [digital-logic, sequential, flip-flop, fsm]
---

# Sequential Circuits and State Machines

> [!abstract] At a glance
> Sequential logic stores state and changes it according to inputs and clock events. Flip-flops, registers, counters, and FSMs are built from that idea.

> [!warning] Timing matters
> Setup, hold, reset-release, and clock-domain rules are part of the logic design—not optional implementation details.


## State and storage

A sequential circuit stores state. Its next-state function uses current inputs and current stored state. Latches are level-sensitive; flip-flops are edge-triggered. A register groups flip-flops into a word; a counter stores a sequence index; a shift register moves bits from one stage to another.

## Latches and flip-flops

A typical active-high SR latch behaves as follows:

| S | R | Result |
|---:|---:|---|
| 0 | 0 | Hold previous state |
| 1 | 0 | Set Q=1 |
| 0 | 1 | Reset Q=0 |
| 1 | 1 | Forbidden/indeterminate |

NAND versions commonly use active-low set/reset inputs; polarity and forbidden state differ, so use the actual device's truth table.

| Type | Next-state behavior at active edge |
|---|---|
| D | Q_next=D |
| T | Q_next=Q XOR T |
| JK | 00 hold; 01 reset; 10 set; 11 toggle |
| SR | Set, reset, or hold; one combination is forbidden |

D flip-flops are common for pipeline and register storage. T flip-flops toggle when enabled and can divide a clock by two. JK flip-flops combine set/reset and toggle behavior.

## Triggering and timing

A level-sensitive latch may track input throughout its active level. An edge-triggered flip-flop samples around one clock edge. Setup time is required before the edge; hold time after it. Clock-to-Q is the delay before the stored output changes. Recovery/removal limits apply around asynchronous reset release.

Violating setup or hold may cause metastability. A two-flop synchronizer is a common way to lower the chance that a single asynchronous control bit's metastability reaches downstream logic. It does not guarantee zero risk and does not safely synchronize a multi-bit bus. Use a handshake, Gray-coded pointer, or asynchronous FIFO for multi-bit crossings.

Asynchronous preset/reset acts independent of the clock. Assertion can be asynchronous, but release often needs synchronization to avoid recovery/removal violations.

A level-triggered JK with J=K=1 may toggle repeatedly during a long active level: the race-around condition. Edge-triggered or master-slave designs restrict changes to defined events.

![[sequential-feedback.svg|782]]

![Binary counter timing sequence](../_assets/counter-timing.svg)

## Registers

SISO = serial-in serial-out; SIPO = serial-in parallel-out; PISO = parallel-in serial-out; PIPO = parallel-in parallel-out. Bidirectional shift registers shift left or right under control. Uses include serial conversion, temporary storage, delay, and sequence generation.

## Counters

A ripple (asynchronous) counter clocks each stage from the previous stage output. It is simple but propagation delays accumulate and decoded outputs can glitch. A synchronous counter clocks all flip-flops together and uses combinational next-state logic.

A modulo-N counter cycles through N states. Its design must define reset state and behavior from unused states. Up/down counters select counting direction. Ring and Johnson counters use shifted feedback and often have unused state combinations.

## Finite-state machines

An FSM consists of states, transitions, inputs, and outputs.

- **Moore:** output depends only on current state; outputs usually change after a state transition.
- **Mealy:** output depends on current state and current input; can respond sooner but may glitch with changing inputs.

Design process: specify behavior; draw the state diagram; write transition/output table; choose reset state; assign binary encodings; derive next-state/output equations; minimize; implement; verify legal and illegal state behavior.

![[fsm-state-diagram.svg|782]]

An algorithmic state machine chart represents state boxes, conditional decisions, and conditional outputs in a flow-like diagram. It is useful for describing synchronous controllers before deriving logic.

## Related study notes

[[25 Combinational Logic]] · [[24 Logic Minimization]] · [[20 Digital Systems and Signals]]
