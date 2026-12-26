---
title: Firmware Lab — Home
tags: [home, moc, dashboard]
status: evergreen
difficulty: beginner
date: 2026-11-05
cssclasses: [home, cards]
---

<div class="vault-hero">
  <div class="hero-kicker">C · REGISTERS · BUSES · RTOS</div>
  <h1>Make the metal<br/>tell the truth.</h1>
  <p class="hero-sub">A measurement-first embedded course: portable C, bare-metal bring-up, debuggable buses and an RTOS you can prove. One change at a time.</p>
  <div class="hero-actions">
    <a class="hero-btn" href="obsidian://open?vault=Embedded&file=00-%F0%9F%A7%AD-Start-Here%2FLearning-Path">Start the path →</a>
    <a class="hero-btn ghost" href="obsidian://open?vault=Embedded&file=06-%F0%9F%93%9A-Reference%2FQuick%20Revision">Cheat sheet</a>
  </div>
</div>

> [!tip] First time here?
> Read [[Welcome]] and [[03 - Bench Safety]], then open [[Learning-Path]]. If circuits are new, start with the [[01 Digital Electronics Study Order|Digital Electronics study order]]. Nothing powers up before stage 4.

## 🗺️ The path

| Stage | Focus | Enter |
|---|---|---|
| 0 · Digital electronics | signals, components, gates, logic | [[00 Digital Electronics Index\|Digital Electronics]] |
| 1 · Portable C | types, casts, scope, functions | [[1.1.Data Types and Fixed-Width Integers]] |
| 2 · Bits + memory | masks, registers, endianness | [[1.3.Operators]] |
| 3 · Architecture | core, map, boot, vectors | [[2. Microcontroller Architecture]] |
| 4 · GPIO + interrupts | EXTI, timers, latency | [[STM32 - Bare-Metal GPIO]] |
| 5 · Buses | UART, I2C, SPI, decoding | [[00 - Peripherals Index]] |
| 6 · RTOS | tasks, mutexes, jitter | [[RTOS Fundamentals]] |
| 7 · Bring-up | one board, start to console | [[STM32 - Overview]] |
| 8 · Ship | test plan, soak, review | [[Checklists]] |

```mermaid
flowchart LR
    A0[🔌 Digital electronics] -.-> A[💻 C]
    A[💻 C] --> B[🔢 Bits] --> C[🧠 Core] --> D[⚡ GPIO] --> E[🔌 Buses] --> F[⏱️ RTOS] --> G[🚀 Ship]
    classDef hot fill:#0e7490,color:#fff,stroke:#0e7490
    class A hot
```

## 📊 Progress

- [ ] Stage 1 warning-clean
- [ ] Register read/write on a simulator
- [ ] Memory map annotated
- [ ] Button ISR latency measured
- [ ] UART console working
- [ ] I2C EEPROM read + write
- [ ] Two RTOS tasks with a mutex
- [ ] One board fully commissioned
- [ ] Test plan written
- [ ] 24 h soak passed

> [!tip] Track progress
> Check off completed items above. Use [[Master Syllabus]] to choose the next topic.

## 🗂️ Sections

| | | |
|---|---|---|
| 💻 [[1.C Topics\|Embedded C]] | 🧠 [[2. Microcontroller Architecture\|Architecture]] | 🔌 [[00 - Peripherals Index\|Peripherals]] |
| ⏱️ [[RTOS Fundamentals\|RTOS + Firmware]] | 🚀 [[00 - IoT Journey Index\|IoT Journey]] | 📚 [[Glossary\|Reference]] |
| 🧰 [[Debug Toolkit\|Debug]] | ✅ [[Checklists\|Checklists]] | 🎨 [[00 - Vault Design Index\|Vault design]] |

## 🧪 Recently touched

```dataview
TABLE type AS "Type", difficulty AS "Level", file.mtime AS "Changed"
FROM "02-🧠-Microcontroller-Architecture/01-💻-Embedded-C" OR "02-🧠-Microcontroller-Architecture" OR "03-🔌-Peripherals-and-Protocols" OR "04-⏱️-RTOS-and-Firmware"
SORT file.mtime DESC
LIMIT 8
```

## 🧵 Board tracks

- 8051 → [[8051 - Overview]]
- PIC16F877A → [[PIC - Overview]]
- LPC2148 → [[LPC2148 - Overview]]
- STM32 → [[STM32 - Overview]]
- Pico → [[Pico - Overview]]
- ESP32 → [[ESP32 - Overview and Projects]]

> [!info] Planned notes
> Unresolved links are intentional: they are future lesson or project pages. [[Learning-Path]] marks them with 📝, and [[Master Syllabus]] holds the full outline.

## 🔗 Utilities

[[Daily Planning]] · [[Master Syllabus]] · [[Study-Plan]] · [[Digital Electronics]] · [[Quick Revision]] · [[Debug Toolkit]] · [[Coding Standards]] · [[Board and Pin Index]] · [[Same Task on Every Board]] · [[Glossary]] · [[Embedded Notes Audit]] · [[Vault Audit 2026-12-26|Latest audit]]

> [!note] Scope
> General C, MCU architecture, buses and RTOS are the core. Board tracks are applied practice, not a substitute for the core.
