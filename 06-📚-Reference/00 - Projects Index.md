---
title: Projects and Interview Prep
tags: [index, moc, projects, interview]
status: evergreen
difficulty: advanced
date: 2026-11-05
cssclasses: [moc]
aliases: [6. Projects and Interview Prep, Projects Index]
---

# 🏁 Projects and Interview Prep

Apply the core, then defend it aloud.

## Project ladder

1. **Blink with a timer** — no `delay()`, prove the period on a scope.
2. **Button + EXTI** — debounce in a task, measure latency.
3. **UART console** — command parser, bounded input.
4. **I2C sensor** — timeout every transfer, recover a stuck bus.
5. **Two-task logger** — queue between ISR and task, mutex on the bus.
6. **Low-power node** — tickless idle, watchdog, 24 h soak.

## Interview

- [[08 Interview Flashcards]]
- [[01 Embedded Fundamentals]] · [[03 STM32 Cortex-M4]]
- [[04 Communication Protocols]] · [[05 RTOS and FreeRTOS]]
- [[Quick Revision]]

```mermaid
flowchart LR
    A[Core topics] --> B[Project ladder]
    B --> C[Explain aloud]
    C --> D[Interview]
```

> [!warning] Do not memorise without building
> A flashed answer collapses at the first "why did you choose that?".

> [!tip] Write the post-mortem
> Every project gets five lines: what broke, how you measured it, what fixed it, what you would change.
