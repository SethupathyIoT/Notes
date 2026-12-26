---
title: "Real-Time Systems"
type: concept
tags: [embedded, rtos, real-time, timing]
status: done
created: 2026-11-03
difficulty: advanced
date: 2026-11-05
cssclasses: [lab-note]
---

# Real-Time Systems

> [!abstract] Summary
> A real-time system is one whose correctness depends on both the result and when it is produced. A late result may be a system failure or may have reduced/no value, depending on the requirements. Timing guarantees require analysis; an RTOS alone does not provide them.

## How it works

The measure of a real-time system includes whether each result meets its deadline, not only average speed. If a control loop must sample every 20 ms, the design must meet that timing requirement under its specified operating conditions; a late sample may be a failure or degraded result according to the system contract.

Real-time work is usually split into three levels:

| Level | Rule | Example | What a miss costs |
|---|---|---|---|
| Hard | missing a deadline is a system failure under the specification | a safety interlock response | hazard or loss of required function |
| Firm | a result has no value after its deadline; occasional misses may be tolerated by the system contract | a frame or sampled-data job with a hard expiry | a dropped or discarded result |
| Soft | late results still have some value, often reduced as lateness grows | a noncritical display update | degraded responsiveness |

Real firmware may mix deadline types. These labels describe the consequence of missing a deadline; they do not by themselves determine task priority or guarantee that one task is safe to implement as shown.

```mermaid
flowchart TD
    E["Event happens"] --> D{"Handled before deadline?"}
    D -->|yes| OK["Correct result"]
    D -->|no| H["Hard: failure"]
    D -->|no| F["Firm: result degraded"]
    D -->|no| S["Soft: result late but usable"]
```

**What limits the deadline.** Feasibility depends on execution time, CPU architecture, the algorithm, interrupt load, blocking, and operating-system overhead. A deadline is reachable only if the worst-case work and interference fit within the available time.

**Two contrasts worth remembering.**

- A task can wait indefinitely for a mutex or event. Use a timeout when the requirements need a bounded wait, and define what recovery means.
- An RTOS can separate work by priority, but does not guarantee that a background job cannot delay control work. Interrupts, critical sections, blocking, resource sharing, and scheduler configuration all affect response time.

The required rate depends on the system's physical dynamics and requirements. A periodic controller and a high-speed instrument can both be real-time systems while needing very different rates.

## Key registers or formulas

There is no register here, only arithmetic. The basic check is:

```text
total work per period <= period
utilization U = sum(execution time of task i / period of task i)
```

For a single processor with sustained periodic work, `U > 1` means average demand exceeds capacity. `U <= 1` alone does not prove deadlines are schedulable. Account for interrupts, blocking, scheduler overhead, and worst-case execution time.

| Quantity | Formula | Example |
|---|---|---|
| Period | 1 / rate | 50 Hz gives 20 ms |
| Utilization of one task | C / T | 2 ms work in 20 ms = 0.1 |
| Response time | detection + ISR + blocking/interference + scheduling + task execution | simplified terms; must be analyzed against the deadline |

## In my projects

| Board | Note | Timing work it shows |
|---|---|---|
| STM32F411RE Nucleo | [[STM32 - Clock, SysTick and Timers]] | PLL to 100 MHz, SysTick and TIM2/TIM5 delays, so a period can be measured |
| PIC16F877A | [[PIC - Timers, Interrupts and PWM]] | Timer0/Timer1 delays measured in timer counts |
| 8051 (AT89C51) | [[8051 - LED Patterns]] | `delay()` loops with no time base, the opposite of a deadline-aware design |

My current projects are soft real-time at best. The LED blinks and the LCD updates do not fail if they are late.

## Common mistakes

- **Calling a fast loop "real-time".** Speed is not the point. A 1 ms loop with a 1 ms deadline that sometimes takes 5 ms misses its deadline.
- **Checking only the average.** A loop that usually takes 2 ms but sometimes 30 ms breaks a 20 ms deadline. The worst case is what matters.
- **Ignoring interrupt time.** An ISR steals CPU from every task. Long ISRs push a task past its deadline without any code change in the task.
- **Using delays as design.** A chain of `delay()` calls gives a period that drifts and depends on the code path.
- **An unbounded wait without a requirement.** If an event is required within a deadline, define a timeout and recovery path. An indefinite wait is appropriate only when waiting forever is part of the design.

## Self-test questions

> [!question]- What makes a system real-time?
> Correctness depends on both the result and its completion time. Whether a late answer is a fault, invalid result, or degraded service depends on the system requirements.

> [!question]- Hard, firm and soft real-time: what is the difference?
> Hard deadlines must be met under the system specification. A firm result has no value after its deadline, though a system may tolerate some misses. A soft result remains useful after its deadline, often with reduced value.

> [!question]- Why is worst-case execution time more useful than average execution time?
> The deadline is checked against the worst case. A good average with a bad worst case still misses deadlines.

> [!question]- Can a slow CPU be real-time?
> Yes, if the work fits the period. A 16 MHz chip can meet a 20 ms deadline if the task needs 5 ms. A fast chip that runs a long ISR can still miss it.

> [!question]- How does an RTOS help a real-time system?
> It provides scheduling and synchronization tools. A control loop still needs a response-time analysis that includes interrupts, higher-priority tasks, blocking, and scheduler settings.

## Key Takeaways

- A real-time system has timing requirements as part of correctness.
- Classify the consequence of missing a deadline from the system requirements.
- Analyze worst-case execution, blocking, interrupt load, and scheduler overhead.

## Related

- [[RTOS Fundamentals]], [[Jitter]], [[Firmware Architectures]], [[Task Management]]
- [[Priority Inversion and Deadlock]], [[4. RTOS and Scheduling]], [[05 RTOS and FreeRTOS]]
- [[Book - Hands-On RTOS with Microcontrollers]], [[0.Embedded C Index]]
