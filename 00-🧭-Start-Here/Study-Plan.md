---
title: 12-Week Study Plan
tags: [start-here, planning]
status: evergreen
difficulty: beginner
date: 2026-11-05
cssclasses: [lab-note]
---

# 📅 12-Week Study Plan

One stage every one to two weeks, four sessions a week. The plan assumes bench access and a logic analyser from week 5.

| Weeks | Stage             | Deliverable                         |
| ----- | ----------------- | ----------------------------------- |
| 1–2   | Portable C        | six exercises, warning-clean        |
| 3     | Bits + memory     | register read/write on a simulator  |
| 4     | Architecture      | annotated memory map + vector table |
| 5     | GPIO + interrupts | button ISR with measured latency    |
| 6–7   | Buses             | UART console, I2C EEPROM read/write |
| 8–9   | RTOS              | two tasks, one mutex, one queue     |
| 10    | Bring-up          | one board fully commissioned        |
| 11    | Project           | schematic + firmware + test plan    |
| 12    | Soak + review     | 24 h run, post-mortem               |

> [!warning] The 20-minute rule
> Stuck for 20 minutes? Write the symptom, the last change and the measurement, then open [[Debug Toolkit]]. Do not re-flash blindly.

> [!tip] Sessions are 90 minutes
> 10 min recall, 60 min build, 10 min measure, 10 min notes. Stop at the bell even if it is going well.

> [!tip] Optional foundation track
> If circuits and logic are new, work through the [[01 Digital Electronics Study Order|Digital Electronics study order]] before week 1 or alongside Stage 1. It supports the plan; it does not replace it.

## Weekly ritual

- [ ] Recall last week's Key Takeaways
- [ ] Run the stage gate
- [ ] Log one measurement
- [ ] Update the Home progress
- [ ] Book bench time

## If a week collapses

Do the stage gate only. A gate passed is a week kept; a half-read chapter is not.

## Key Takeaways

- One stage per one to two weeks.
- Four sessions a week, 90 minutes each.
- The 20-minute rule ends a rabbit hole.
- A collapsed week still does the gate.
- Review and soak close the plan.
- Digital electronics is an optional foundation track, not a replacement stage.

> [!question] Self-test
> 1. Which week introduces the logic analyser?
> 2. What is the 20-minute rule?
> 3. How long is a session?
> 4. What happens in a collapsed week?
> 5. What ends the plan?
> 6. When can the optional digital electronics track run?
