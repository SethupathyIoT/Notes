---
title: "08 Interview Flashcards"
type: reference
tags: [embedded, interview, flashcards]
status: done
created: 2026-11-03
difficulty: beginner
date: 2026-11-05
cssclasses: [lab-note]
---

# Interview + flashcards — verified facts only

Tags: #embedded-systems #interview #flashcards
Every answer below was verified against PDF text this session.

## 8051 / Embedded C
- Machine cycle @12 MHz? 1 µs (12/Fosc). @11.0592 MHz? ~1.085 µs.
- sbit syntax? `sbit LED = P1^5;` (Keil C51). Read-before-write rule? Write 1 first.
- SFR addresses? P0 0x80, P1 0x90, P2 0xA0, P3 0xB0, TCON 0x88, TMOD 0x89,
  SCON 0x98, SBUF 0x99.
- Pull-up released-switch read with vs without? 1 vs 0. Bounce window? 5–20 ms.
- TCON bits? TF1 TR1 TF0 TR0 IE1 IT1 IE0 IT0. TMOD 01? 16-bit timer.
- 50 ms @12 MHz preload? TH0 0x3C TL0 0xB0 (65536−50000).
- 11.0592 MHz why? Exact 9600 baud, TH1 0xFD. Book SCON init? 0x42.
- sEOS tick examples? 60 ms demo, 5 ms serial, 50 ms traffic. TF2? Cleared by hand.
- Traffic durations? 20/5/30/5 s. Intruder states? 5, password 1234, 60 s arming.
- RS-232 max/thresholds? ±15 V max, +3/−3 V inverted. Why no printf? Blocking, no timeouts.

## STM32 / Cortex-M4
- Region split for I/D-code vs System bus? 0x00000000–0x1FFFFFFC vs outside.
- Bases? AHB1/GPIOA 0x40020000, RCC 0x40023800, Flash 0x08000000, SRAM
  0x20000000. Stack type? Full Descending. Reset MSP source? Vector[0].
- Handler-mode stack? Always MSP. AAPCS split? R0–R3/R12/LR/PSR caller,
  R4–R11 callee. Auto-stacked frame? 8 words.
- NVIC enable math? ISER bit IRQ%32. Priority rule? Smaller = more urgent.
  EXC_RETURN role? In LR, BX LR unstacks. Linker trio? ENTRY/MEMORY/SECTIONS;
  VMA vs LMA for .data. Fault enable? SHCSR; HardFault default.
- BRR @16 MHz/9600? 1667 = 0x0683. I2C CCR @100 kHz/16 MHz? 80 = 0x50.
  SysTick reload @16 MHz/1 ms? 16000. ADXL345 addr + scale? 0x53, 0.0078 g/LSB.

## Protocols / RTOS
- 8N1 composition? Start + 8 LSB-first + Stop. I2C recovery? Clock SCL to
  release + STOP. SPI mode defined by? CPOL × CPHA. Sensor bus vs stream
  choice? I2C capacitance/addresses vs SPI speed/CS-per-slave.
- Inversion vs deadlock vs starvation? Inheritance fix / lock order+timeout /
  priority design. Why ISR APIs differ? ISR context can't block; defer to tasks.
- sEOS vs FreeRTOS? Cooperative tick tasks vs preemptive prioritized tasks.

> [!question] Self-test
> 1. Summarise the note in three sentences.
> 2. Which part is easiest to get wrong?
> 3. Where would this appear in firmware?
> 4. How would you verify this on hardware?
