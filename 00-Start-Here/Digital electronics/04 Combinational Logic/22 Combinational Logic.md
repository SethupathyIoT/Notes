---
title: Combinational Logic
tags: [digital-logic, combinational, mux, decoder]
---

# Combinational Logic

> [!abstract] At a glance
> Combinational outputs depend on present inputs only. MUXes select, decoders activate outputs, encoders assign codes, and arithmetic blocks compute.

> [!tip] Design habit
> Start with a behavior table and define what invalid inputs should do.


A combinational circuit has no stored state. After propagation delay, outputs are functions of current inputs only. Examples include muxes, decoders, comparators, code converters, adders, and ALUs.

## A reliable design process

1. State the required behavior and define signal polarity.
2. List inputs and outputs; write a truth table.
3. Derive equations or select a standard block.
4. Simplify and implement.
5. Check invalid codes, delay, fan-out, output drive, and hazards.
6. Verify all rows and corner cases.

![[combinational-arithmetic.svg|782]]

![MUX and DEMUX block diagrams](../_assets/mux-demux.svg)

## Multiplexers and demultiplexers

A MUX selects one of 2^n inputs using n select bits and routes it to one output. A 4:1 MUX has two select bits. It can implement a Boolean function by assigning each data input to 0, 1, or a variable according to the truth table.

A DEMUX routes one data input to one selected output. A decoder converts n address bits to up to 2^n one-hot outputs; with an enable/data input it resembles a DEMUX. A MUX is many-to-one selection; a DEMUX is one-to-many routing.

![Decoder and encoder block diagrams](../_assets/decoder-encoder.svg)

## Encoders, decoders, comparators

An encoder maps an asserted input line to a binary code. A basic encoder assumes one active input; a priority encoder defines which input wins when several are active and often has a valid output. Keyboard encoders scan keys and usually need switch debouncing.

A comparator reports A>B, A=B, or A<B. Equality can be built by XNORing corresponding bit pairs and ANDing all results. A parity generator/checker uses XOR; parity can detect some errors but cannot correct them.

![Seven-segment display labels](../_assets/seven-segment.svg)

## Seven-segment displays and ALUs

A seven-segment display uses LEDs labeled a through g to draw numerals. Common-anode and common-cathode parts have opposite drive polarity. A resistor or current-regulating driver is needed; multiplexed displays scan one digit at a time.

An ALU combines operations such as add, subtract, compare, AND, OR, XOR, and shift. Status flags (zero, carry, negative, overflow) have architecture-specific definitions; unsigned carry and signed overflow are not interchangeable.

## Further study notes

[[19 Code Converters]] and [[26 Arithmetic Circuits]] · [[20 Boolean Algebra and Logic Gates]] · [[27 Sequential Circuits and State Machines]]
