---
title: Digital Systems and Signals
tags: [digital-logic, fundamentals]
---

# Digital Systems and Signals

> [!abstract] At a glance
> A digital circuit carries real voltages but interprets them as discrete states. Thresholds, noise margin, and timing determine whether a bit is read reliably.

> [!tip] Focus
> Separate the physical waveform from its logical meaning; 1 is not one universal voltage.


## What a digital system does

A system is an arrangement of components that accepts inputs, processes them, stores state or data, and produces outputs. Digital systems represent information using a finite set of symbols, commonly binary 0 and 1. A physical wire carries a continuous voltage; the receiving circuit interprets voltage ranges as LOW or HIGH.

Typical blocks are:

- **Inputs:** buttons, sensors, communication receivers, or other circuits.
- **Processing:** combinational logic, arithmetic units, control logic, processor.
- **Storage:** latches, flip-flops, registers, RAM, or nonvolatile memory.
- **Outputs:** displays, motors, relays, communication transmitters.
- **Support:** clock, reset, power, ground, and interconnect.

A microcontroller combines processor, memory, and peripherals. A counter is a small digital system. An FPGA implements a configurable network of logic and storage.

## Analog, digital, sampled, and quantized signals

An analog signal varies continuously in time and amplitude. A digital signal is interpreted as a member of a finite set of states. Sampling takes measurements at discrete time instants; quantization maps amplitudes to discrete levels. An ADC performs both, while a DAC reconstructs an analog quantity from codes.

Digital representation can resist moderate noise because a receiver recognizes a range as one value. The signal is still subject to noise, attenuation, timing errors, and threshold violations.

## Combinational and sequential systems

A combinational circuit has no memory. Once propagation delay passes, output depends on current inputs: Y=f(X). Gates, decoders, multiplexers, adders, and comparators are combinational.

A sequential circuit stores state. Its next state depends on present state and inputs: S_next=f(S,X). Flip-flops, registers, counters, and finite-state machines are sequential.

![[combinational-blocks.svg|920]]

![[sequential-feedback.svg|920]]

## Logic levels and polarity

Logic 0 and logic 1 do not correspond to one universal voltage. A device data sheet defines:

- VIL(max): largest input voltage guaranteed to be read as LOW.
- VIH(min): smallest input voltage guaranteed to be read as HIGH.
- VOL(max): largest guaranteed output LOW.
- VOH(min): smallest guaranteed output HIGH.
- Supply range and absolute maximum input voltage.

The gap between VIL and VIH is undefined. A valid interface needs output levels to meet the receiving input thresholds. Noise margins are NML=VIL(max)−VOL(max) and NMH=VOH(min)−VIH(min).

An active-low signal is asserted at 0. It may be marked with an overbar, slash, or suffix _n (for example RESET_n). Always confirm the convention in the schematic and data sheet.

## Pulse and clock measurements

For a repeating waveform, period T is the time for one full cycle and frequency f=1/T. Duty cycle is tHIGH/T, often expressed as a percentage. Rise and fall times describe edge speed; propagation delay measures the time from an input change to the corresponding output change.

![[digital-waveform.svg|920]]

A clock coordinates state changes. A flip-flop may respond to a rising edge, falling edge, or active level. Setup time specifies how long data must be stable before an edge; hold time specifies how long it must remain stable after it. A clock with a suitable frequency can still fail if setup/hold, skew, or propagation limits are violated.

## Advantages and limitations

Digital systems are repeatable, easy to store and copy, and can implement complex behavior using logic and software. They can tolerate noise within their margins and can be tested systematically. Limitations include quantization error, conversion delay, finite voltage/timing margins, clocking complexity, and the need for analog interfaces to real-world sensors and actuators.

## Related study notes

[[18 Number Systems and Binary Codes]] · [[20 Boolean Algebra and Logic Gates]] · [[22 Combinational Logic]] · [[27 Sequential Circuits and State Machines]]
