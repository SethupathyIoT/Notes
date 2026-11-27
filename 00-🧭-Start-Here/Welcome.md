---
title: Welcome to the Firmware Lab
tags: [start-here, orientation]
status: evergreen
difficulty: beginner
date: 2026-11-05
cssclasses: [lab-note]
---

# 👋 Welcome to the Firmware Lab

This vault is a **bottom-up embedded systems course**: portable C, register-level work, bus debugging, and RTOS fundamentals. Board and peripheral notes include practical exercises; conceptual notes can be studied without hardware.

> [!tip] Follow the path, not the folder order
> [[Learning-Path]] is the route. Folders are the library.

> [!warning] Read the safety note before powering a board
> [[03 - Bench Safety]] covers low-voltage bring-up, inductive loads, and mains boundaries.

## What you are building toward

```mermaid
flowchart LR
    A[Portable C] --> B[Bare-metal GPIO]
    B --> C[Timers + interrupts]
    C --> D[UART · I2C · SPI]
    D --> E[RTOS tasks]
    E --> F[Board bring-up]
    F --> G[Shipped device]
```

## Your bench

| Item                                       | Why                                                                                             |
| ------------------------------------------ | ----------------------------------------------------------------------------------------------- |
| 8051 / PIC16F877A / LPC2148 / STM32 / Pico | one board per architecture stage                                                                |
| USB-UART adapter                           | serial console; match its logic levels to the board and verify TX/RX/GND before connecting      |
| Logic analyser (8 ch)                      | prove a bus before blaming code                                                                 |
| Multimeter                                 | rails, continuity, current                                                                      |
| Bench supply with adjustable current limit | useful for low-voltage bring-up; it does not replace a correctly rated fuse or other protection |

> [!question] No logic analyser?
> A second UART or spare-pin timing marker can help with stage 4. A logic analyser is useful for later bus work, but choose tools to match the signal and measurement you need; an oscilloscope can also help with timing and signal quality.

## How the vault is organised

| Folder | Contents |
|---|---|
| 🧭 Start Here | path, plan, this note |
| 💻 Embedded C | language core, bits, pointers, memory |
| 🧠 Microcontroller Architecture | cores, memory maps, boot |
| 🔌 Peripherals and Protocols | GPIO, timers, UART, I2C, SPI, ADC |
| ⏱️ RTOS and Firmware | tasks, scheduling, jitter, mutexes |
| 🚀 IoT Journey | board-by-board project logs |
| 📚 Reference | glossary, cheat sheet, debug toolkit |
| 🎨 Vault Design | theme, CSS, plugins |

> [!success] The rule of one change
> One code change, one wire change, one measurement. Two at a time and you learn nothing from the result.

## Key Takeaways

- This is a bottom-up course, not a link dump.
- Follow [[Learning-Path]] in order.
- Use a logic analyser or other suitable instrument when the measurement calls for it.
- One change at a time.
- Safety note before power.

> [!question] Self-test
> 1. What is the difference between the path and the folders?
> 2. Which tool proves a bus?
> 3. Which instrument could help you inspect a digital bus?
> 4. What is the rule of one change?
> 5. Which note comes before any powered build?
