---
title: Checklists
tags: [reference, checklist, release]
status: evergreen
difficulty: intermediate
date: 2026-11-05
cssclasses: [lab-note]
---

# ✅ Bench and Release Checklists

Copy into the build note. An unticked box is a bug waiting for a quiet moment.

## New board

- [ ] Supply current-limited
- [ ] Datasheet and pinout open
- [ ] 3.3 V/5 V domains identified
- [ ] Level shifters fitted
- [ ] Decoupling present
- [ ] Reset and boot pins known

## First power

- [ ] Current under expected idle
- [ ] Rails at nominal
- [ ] Clock measurable
- [ ] Console at 115200, 8N1
- [ ] Reset cause logged
- [ ] Board photographed

## ISR

- [ ] Flag cleared before work
- [ ] Shared data `volatile`
- [ ] Duration measured
- [ ] Priority set
- [ ] No blocking call

## RTOS

- [ ] Stack high-water measured + 30 %
- [ ] Mutex on every shared resource
- [ ] Priority ceiling or inheritance set
- [ ] Queue depths bounded
- [ ] Idle task fed (watchdog)

## Release

- [ ] `-Wall -Wextra -Wconversion` clean
- [ ] Watchdog enabled
- [ ] Brownout detector on
- [ ] Stack canary in debug
- [ ] 24 h soak passed
- [ ] BOM and schematic updated

```mermaid
flowchart LR
    A[New board] --> B[First power]
    B --> C[ISR]
    C --> D[RTOS]
    D --> E[Release]
```

> [!tip] The 24-hour rule
> A build is not done until it survives a day of normal use with no reset.

> [!warning] BOM drift
> Every part swapped while debugging goes into the BOM, or the next builder buys the wrong one.

## Key Takeaways

- Checklist before every new board.
- Measure current first.
- Bound every queue and stack.
- Soak for 24 hours.
- Keep the BOM truthful.

> [!question] Self-test
> 1. What is checked first on a new board?
> 2. When is a shared flag `volatile`?
> 3. How much stack headroom?
> 4. How long is a soak?
> 5. Why update the BOM?
