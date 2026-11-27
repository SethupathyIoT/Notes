---
title: Debugging and Tools Index
tags: [index, moc, debugging]
status: evergreen
difficulty: advanced
date: 2026-11-05
cssclasses: [moc]
aliases: [5. Debugging and Tools, Debugging Index]
---

# 🧰 Debugging and Tools

Measure first. This index collects instruments, technique and the toolchain.

## Written

- [[Debug Toolkit]] · [[Checklists]]
- [[Coding Standards]]
- [[Jitter]] · [[Real-Time Systems]]

## Planned

- [ ] SWD and JTAG
- [ ] Logic analyser and protocol decoding
- [ ] Oscilloscope probe technique
- [ ] GDB and OpenOCD
- [ ] Map files and size budgets
- [ ] Fault handlers and core dumps
- [ ] Watchdog and reset-cause logging

```mermaid
flowchart LR
    A[Symptom] --> B[Rails]
    B --> C[Clock]
    C --> D[Reproduce]
    D --> E[Trace]
    E --> F[Fix + test]
```

> [!tip] Two-minute rule for tools
> If you cannot name the instrument that answers the question, you are guessing. Stop and pick one.
