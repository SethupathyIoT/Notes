---
title: Debug Toolkit
tags: [reference, debugging, tools]
status: evergreen
difficulty: advanced
date: 2026-11-05
cssclasses: [lab-note]
---

# 🧰 Debug Toolkit

Debugging is measurement, not intuition. Pick the instrument before touching the code.

## Order of operations

```mermaid
flowchart TD
    A[Symptom] --> B{Power rails good?}
    B -->|no| P[Fix supply]
    B -->|yes| C{Clock running?}
    C -->|no| Q[Fix clock / boot]
    C -->|yes| D{Reproducible?}
    D -->|yes| E[Bisect last change]
    D -->|no| F[Add trace + trigger]
    E --> G[Fix + regression test]
    F --> G
```

## Instruments

| Tool | Answers |
|---|---|
| Bench supply (current limit) | how much current, where does it spike |
| Multimeter | rail volts, continuity, coil resistance |
| Logic analyser | what is actually on the wire |
| Oscilloscope | rise time, noise, ISR duration |
| SWD/JTAG | registers, stack, breakpoints |
| Spare GPIO + scope | ISR entry/exit timing |

> [!warning] `printf` lies in ISRs
> It blocks, allocates and can re-enter. Toggle a pin or push to a ring buffer instead.

## Bisect the last change

1. `git diff` — one change or many?
2. Revert half.
3. Still broken? The fault is in the other half.
4. Repeat until one line remains.

> [!tip] Keep a symptom log
> Time, supply current, rail volts, last change, instrument. A pattern appears by the third entry.

> [!example] Bus NACK
> Analyser on SCL/SDA, trigger on start, decode addresses. Check pull-ups (4.7 kΩ), ground continuity, and whether two devices share an address.

## Safety net

- Watchdog enabled in every release build.
- Stack canary in debug builds.
- Assert on impossible states.
- Log the reset cause at boot.

## Key Takeaways

- Rails, clock, reproducibility, then code.
- Measure with the right instrument.
- Never `printf` inside an ISR.
- Bisect rather than stare.
- Watchdog and reset-cause logging.

> [!question] Self-test
> 1. What do you check before code?
> 2. Why is `printf` bad in an ISR?
> 3. How do you bisect a change?
> 4. What goes in a symptom log?
> 5. Name two release safety nets.
