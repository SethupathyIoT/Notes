---
title: IoT Journey Index
tags: [index, journey, boards, moc]
status: evergreen
difficulty: intermediate
date: 2026-11-05
cssclasses: [moc]
---

# 🚀 IoT Journey — Board Tracks

One track per board: bring-up, GPIO, timers, buses, then a project. Work a track **after** the matching core stage in [[Learning-Path]].

| Board | Track | Use it for |
|---|---|---|
| 8051 | [[8051 - Overview]] | 5 V basics, ports, timers |
| PIC16F877A | [[PIC - Overview]] | peripherals, ADC, EEPROM |
| LPC2148 | [[LPC2148 - Overview]] | ARM7, PLL, UART |
| STM32 | [[STM32 - Overview]] | Cortex-M4 bare metal |
| Pico | [[Pico - Overview]] | RP2040, PIO, Wi-Fi |
| ESP32 | [[ESP32 - Overview and Projects]] | networked sensors |

## Track shape

```mermaid
flowchart LR
    A[Overview] --> B[Power + clock]
    B --> C[GPIO]
    C --> D[Timer + ISR]
    D --> E[Bus]
    E --> F[Project]
```

> [!warning] One track at a time
> Register names and toolchains differ per vendor. Switching weekly erases the muscle memory you are building.

> [!tip] Reference shelf
> [[01 Embedded Fundamentals]] · [[04 Communication Protocols]] · [[05 RTOS and FreeRTOS]] · [[Datasheets and Books]]

## Key Takeaways

- Tracks are applied practice.
- Match track to core stage.
- Overview → power → GPIO → ISR → bus.
- One board at a time.
- Book notes are the reference layer.

> [!question] Self-test
> 1. When do you start a board track?
> 2. What is the first step of a track?
> 3. Why not rotate boards weekly?
> 4. Which track for a 5 V MCU?
> 5. Where are the book summaries?
