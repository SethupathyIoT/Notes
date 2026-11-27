---
title: Logic Families and CPU Architecture
tags: [digital-logic, logic-families, cpu]
---

# Logic Families and CPU Architecture

> [!abstract] At a glance
> Logic families define electrical compatibility. A CPU combines registers, control, buses, memory access, and an ALU to execute instructions.

> [!warning] Interface check
> Compare output levels with input thresholds and absolute-maximum ratings before connecting chips.


## Logic families and compatibility

TTL and CMOS are foundational digital logic families; most current logic ICs use CMOS variants. A family defines supply range, input thresholds, output drive, speed, and power behavior.

Important data-sheet values include VIL(max), VIH(min), VOL(max), VOH(min), supply range, and absolute maximum input voltage. Compare a driver's guaranteed VOH/VOL with the receiving device's VIH/VIL. Same nominal supply does not guarantee compatible logic thresholds.

**Fan-out** describes the load an output can drive while meeting voltage and timing limits. Input capacitance, wiring, and edge rate matter. Propagation delay changes with load and temperature. Open-drain/open-collector outputs need pull-ups and can share a wired line when designed for it; push-pull outputs actively drive both levels and should not be tied together. Tri-state outputs share a bus only with controlled enables.

Approximate CMOS dynamic power is P≈αCV²f, where α is switching activity, C is switched capacitance, V is supply, and f is frequency. Leakage and short-circuit current add power.

Interfacing example: a 5 V output may exceed an MCU pin's maximum rating; a 3.3 V output may not meet another chip's HIGH threshold. Use a proper level shifter where required. A resistor divider is not automatically suitable for high-speed or bidirectional buses.

## CPU blocks

A simple CPU contains:

- Program counter: address of next instruction.
- Instruction register/decoder: stores and interprets instruction.
- Register file: small, fast operands and results.
- ALU: arithmetic/logic operations and status flags.
- Control unit: generates sequencing signals.
- Buses/interconnect: carry address, data, and control.
- Memory interface, clock, and reset.

![[cpu-block-diagram.svg|782]]

## Fetch–decode–execute

1. Program counter supplies instruction address.
2. Instruction memory returns an instruction; PC advances or is redirected.
3. Decoder selects operands and operation.
4. ALU or another unit executes.
5. Result is written to a register or memory; control may branch.

A pipelined CPU overlaps stages, improving throughput but requiring hazard handling, forwarding, stalls, or branch prediction.

## Architecture vocabulary

- **ISA:** software-visible instructions, registers, exceptions, and memory behavior.
- **Microarchitecture:** internal implementation of an ISA.
- **Von Neumann organization:** instructions and data conceptually share a memory path.
- **Harvard organization:** separate instruction and data paths; MCUs often use modified variants.
- **Memory-mapped I/O:** peripheral registers occupy addresses and use load/store access.
- **Interrupt:** event transfers execution to a handler after saving required state.

A microcontroller combines CPU, memory, and peripherals. Digital logic provides the gates, registers, arithmetic, and control structures beneath software.

## Related study notes

[[Digital Systems and Signals]] · [[Converters Memory and PLDs|Converters, memory, and PLDs]] · [[Sequential Circuits and State Machines]]
