---
title: Learning Path
tags: [start-here, path, curriculum]
status: evergreen
difficulty: beginner
date: 2026-11-05
cssclasses: [lab-note]
---

# Learning Path

Eight stages, each removing a class of bugs from the next. Do not skip; the order is the safety rail.

An optional Stage 0 covers digital electronics for readers who are new to circuits. Links marked (planned) point to planned notes; the outline for each lives in [[Master Syllabus]].

```mermaid
flowchart TD
    S0[0 · Digital electronics] -.-> S1[1 · Portable C]
    S1 --> S2[2 · Bits + memory]
    S2 --> S3[3 · MCU architecture]
    S3 --> S4[4 · GPIO + interrupts]
    S4 --> S5[5 · Buses + debug]
    S5 --> S6[6 · RTOS]
    S6 --> S7[7 · Board bring-up]
    S7 --> S8[8 · Ship + review]
    classDef now fill:#0e7490,color:#fff,stroke:#0e7490
    class S1 now
```

## Stage 0 — Digital electronics (recommended foundation)

If circuits, components, or logic gates are new, work through the [[01 Digital Electronics Study Order|Digital Electronics study order]]. Use [[00 Digital Electronics Index]] as the topic directory. This track is supporting hardware knowledge; it can run in parallel with Stage 1 without changing the core order.

## Stage 1 — C that survives firmware

| Note | You can… |
|---|---|
| [[1.1.Data Types and Fixed-Width Integers]] | size every type on 8/16/32-bit |
| [[1.2.Type Conversion and Casting]] | predict truncation and sign extension |
| [[1.3.Operators]] | avoid precedence and shift traps |
| [[1.4.Control Flow]] | write a bounded polling loop |
| [[1.5.Functions in C]] | design a clean module interface |
| [[1.6.Variables, Scope and Lifetime]] | place data in the right segment |

> [!warning] Stage gate
> Compile all six exercises with `-Wall -Wextra -Wconversion` and zero warnings before stage 2.

## Stage 2 — Bits, registers, memory

- (planned) [[Bitwise Operations]] · (planned) [[Bit-Fields and Register Manipulation]]
- (planned) [[Endianness]] · (planned) [[Memory-Mapped IO]] · (planned) [[Type Qualifiers: const, volatile, restrict]]
- Pointers, arrays, structs, alignment, the linker map.

## Stage 3 — Microcontroller architecture

- [[2. Microcontroller Architecture]]
- [[01 Embedded Fundamentals]]
- Core registers, stack, vector table, boot sequence, memory map.

## Stage 4 — GPIO, timers, interrupts

- [[STM32 - Bare-Metal GPIO]]
- [[STM32 - EXTI Interrupts]] · [[STM32 - Clock, SysTick and Timers]]
- [[PIC - Timers, Interrupts and PWM]]
- (planned) [[Interrupts and ISRs]] · (planned) [[ISR and RTOS Interaction]]

> [!tip] Prove the ISR
> Toggle a spare pin at entry and exit. The scope tells you the real latency and duration.

## Stage 5 — Buses and protocol debug

- (planned) [[UART]] · [[I2C]] · (planned) [[SPI]]
- [[04 Communication Protocols]]
- (planned) [[Logic Analyser Basics]] · (planned) [[Protocol Decoding]]

## Stage 6 — RTOS

- [[RTOS Fundamentals]] · [[Task Management]] · [[Scheduling Algorithms]]
- [[Semaphores and Mutexes]] · [[Jitter]] · [[Real-Time Systems]]
- (planned) [[Firmware Architectures]] · (planned) [[State Machines in Firmware]]

## Stage 7 — Board bring-up

One board track, in this order: power → clock → GPIO → console → bus → sensor.

| Board | Track |
|---|---|
| 8051 | [[8051 - Overview]] |
| PIC16F877A | [[PIC - Overview]] |
| LPC2148 | [[LPC2148 - Overview]] |
| STM32 | [[STM32 - Overview]] |
| Pico | [[Pico - Overview]] |
| ESP32 | [[ESP32 - Overview and Projects]] |

## Stage 8 — Ship

- [[Debug Toolkit]] · [[Coding Standards]] · [[Checklists]]
- Pick a project, write a test plan, run a 24 h soak.

> [!success] Graduation
> You can hand someone a board, a schematic and a test plan, and they can reproduce your result.

## Key Takeaways

- Optional Stage 0 covers digital electronics; the core order is still C → buses → RTOS.
- Eight core stages, fixed order.
- Stage gates are compile-clean or test-clean.
- Interrupts are proven with a pin, not a print.
- One board track at a time.
- Shipping means reproducibility.

> [!question] Self-test
> 1. Why can stage 2 not precede stage 1?
> 2. What is the stage-1 gate?
> 3. How do you prove ISR timing?
> 4. Which order does board bring-up follow?
> 5. What defines graduation?
> 6. Which optional stage covers circuits before C?
