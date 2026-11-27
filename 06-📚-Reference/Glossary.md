---
title: Glossary
tags: [reference, glossary]
status: evergreen
difficulty: beginner
date: 2026-11-05
cssclasses: [lab-note]
---

# 📖 Glossary

Plain definitions, no hand-waving. Link the first use of a term in a note.

| Term | Meaning |
|---|---|
| **ACK/NACK** | receiver's low/high bit confirming or ending an I2C byte |
| **ADC** | analog-to-digital converter |
| **Alignment** | address boundary required for an object by its type and ABI; it need not equal the type's size |
| **BSS** | zero-initialised globals, cleared at startup |
| **Critical section** | code protected against specified concurrent access; the protection may be a lock, atomic operation, or interrupt mask |
| **DMA** | direct memory access; moves data without the CPU |
| **EXTI** | external interrupt line on STM32 |
| **Flyback diode** | clamps the coil spike when a relay or motor switches off |
| **HAL** | hardware abstraction layer shipped by a vendor |
| **ISR** | interrupt service routine |
| **Jitter** | variation in response latency |
| **Linker script** | places sections and symbols in memory |
| **Memory-mapped I/O** | registers accessed as addresses |
| **Mutex** | lock that serialises access to a shared resource |
| **NVIC** | Cortex-M interrupt controller |
| **Open drain** | pin that only pulls low; a resistor pulls high |
| **Priority inversion** | low-priority task blocks a high-priority one via a shared lock |
| **Race condition** | result depends on unsynchronised timing |
| **RTOS** | real-time operating system |
| **Stack overflow** | stack grows past its region and corrupts memory |
| **SysTick** | Cortex-M system timer |
| **Tail-chaining** | back-to-back interrupt entry without full unstack |
| **Vector table** | array of handler addresses at the memory-map base |
| **Volatile** | C qualifier that requires observable accesses to be performed as specified by the implementation; it does not provide atomicity or inter-thread synchronization |
| **Watchdog** | timer that resets a hung system |
| **WFE/WFI** | wait-for-event / wait-for-interrupt sleep instructions |

> [!tip] Look up, don't memorise
> `Ctrl/Cmd + O`, type the term, or link `[[Glossary#Term|term]]`.

> [!example] Correct usage
> "The coil needs a [[Glossary#Flyback diode|flyback diode]] or the driver sees a 60 V spike."

## Key Takeaways

- Definitions are lookup, not rote.
- Link the first use of each term.
- Open drain needs a pull-up.
- Critical sections should be short; their protection and timing effects depend on the mechanism.
- Watchdogs recover hangs.

> [!question] Self-test
> 1. What does open drain require?
> 2. What is priority inversion?
> 3. What does `volatile` prevent?
> 4. What is tail-chaining?
> 5. What does a watchdog do?
