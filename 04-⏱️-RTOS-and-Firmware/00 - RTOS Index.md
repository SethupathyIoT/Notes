---
title: RTOS and Scheduling Index
tags: [index, moc, rtos]
status: evergreen
difficulty: advanced
date: 2026-11-05
cssclasses: [moc]
aliases: [4. RTOS and Scheduling, RTOS Index]
---

# ⏱️ RTOS and Scheduling

Concurrency you can reason about: tasks, priorities, blocking and the cost of being late.

## Written

- [[RTOS Fundamentals]] · [[Task Management]] · [[Scheduling Algorithms]]
- [[Semaphores and Mutexes]] · [[Jitter]] · [[Real-Time Systems]]
- [[Firmware Architectures]] · [[State Machines in Firmware]]
- [[05 RTOS and FreeRTOS]]

## Planned

- [ ] Queues and mailboxes
- [ ] Priority inheritance
- [ ] Stack sizing and high-water marks
- [ ] Tickless idle and low power
- [ ] Watchdog integration
- [ ] ISR-to-task hand-off
- [ ] [[Software Timers]]
- [ ] [[Book - Hands-On RTOS with Microcontrollers]]

```mermaid
flowchart LR
    I[ISR] --> Q[Queue]
    Q --> T1[High task]
    M[Mutex] --> R[Shared resource]
    T1 --> R
    T2[Low task] --> R
```

> [!warning] No mutex, no shared bus
> Two tasks on one I2C bus without a lock produce garbage that looks like a wiring fault.

> [!tip] Prove it
> Track stack high-water and jitter on a pin. Numbers, not vibes.
