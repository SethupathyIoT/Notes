---
title: "Scheduling Algorithms"
type: concept
tags: [embedded, rtos, freertos, scheduling]
aliases: [FreeRTOS Scheduler, scheduler, SysTick, Idle task]
status: done
created: 2026-11-03
difficulty: advanced
date: 2026-11-05
cssclasses: [lab-note]
---

# Scheduling Algorithms

> [!abstract] Summary
> The scheduler chooses which Ready task runs. With the usual single-core, preemptive FreeRTOS configuration, it selects the highest-priority Ready task; configuration options change when tasks at the same priority are time-sliced and whether task preemption is enabled.

## How it works

The scheduler keeps tasks in lists. One list holds the Ready tasks per priority. Another holds tasks waiting for a delay. When the kernel needs a new task it looks at the highest non-empty Ready list and takes the first task in it.

**When the scheduler runs.**

- From the tick ISR, when the selected port and configuration use a tick-driven preemptive scheduler.
- When a task blocks: `vTaskDelay`, a queue receive with a timeout, a semaphore take.
- When a task yields: `taskYIELD()`.
- When an ISR wakes a task and asks for a switch with `portYIELD_FROM_ISR`.

**The four states and who moves them.**

| State | Set by | Left by |
|---|---|---|
| Running | the scheduler decision | tick, preemption, block, suspend |
| Ready | creation, unblock, timeout, resume | the scheduler picks it |
| Blocked | delay or wait on a primitive | timeout or the event arriving |
| Suspended | `vTaskSuspend` | `vTaskResume`; `xTaskResumeFromISR` when enabled |

Blocked and Suspended look similar from outside, but they differ: a Blocked task has a timeout running, a Suspended task has none. A suspended task never wakes by itself.

**The Idle task.** It runs when no higher-priority task is Ready. It reclaims memory for deleted tasks and calls the idle hook when that feature is enabled; a port or application can also use idle time for low-power operation. If a higher-priority task never blocks or yields under a cooperative configuration, Idle may not run.

```mermaid
flowchart TD
    T["SysTick (1 ms)"] --> S{"Any Ready task?"}
    S -->|yes| H["Run highest priority"]
    S -->|no| I["Run Idle task"]
    H --> B["Task blocks or is preempted"]
    B --> S
    I --> S
```

**Bring-up order.** The book repeats the same sequence in every chapter:

1. Init clocks and peripherals.
2. Write the task functions.
3. Call `xTaskCreate` for each task.
4. Call `vTaskStartScheduler()`. Normally it does not return after starting; it can return if the kernel cannot create required tasks, such as the Idle task (or the timer service task when enabled).

If the program stops silently before any task runs, the usual causes are a heap that is too small, a stack overflow during start, or a wrong interrupt priority.

**Troubleshooting tools.** Ozone shows the task list with state and stack use. SystemView records a timeline, so I can see who preempts whom and for how long. A GPIO toggle plus an oscilloscope shows the worst case for one function.

## The main algorithms (general knowledge)

The book uses FreeRTOS priority scheduling. The names below are the standard ones from scheduling theory, and interviewers ask for them.

| Algorithm | Rule | Strength | Weakness |
|---|---|---|---|
| Round robin | equal-priority tasks take turns when time slicing is enabled | fair within one priority | urgent work needs a higher priority |
| Fixed-priority preemptive | highest fixed priority always runs | matches urgency, predictable | a high-rate task can starve low ones |
| Rate monotonic (RM) | fixed priority, shorter period gets higher priority | useful for periodic tasks | classical utilization bound is below 100 percent |
| Earliest deadline first (EDF) | dynamic priority, nearest absolute deadline runs first | can schedule up to 100 percent utilization in the ideal model | implementation and overload behavior need analysis |

```text
RM utilization bound: U = sum(Ci / Ti) <= n * (2^(1/n) - 1)
n = 1 -> 1.00   n = 2 -> 0.83   n = 3 -> 0.78   n -> infinity -> 0.69
EDF: schedulable when U <= 1
```

The classical RM bound assumes independent, preemptive periodic tasks on one processor, with deadlines equal to periods and no blocking or scheduling overhead. It is **sufficient**, not necessary: a task set above the bound can still be schedulable. EDF's `U <= 1` result uses similarly ideal assumptions, including preemption and deadlines equal to periods. Both are scheduling-theory models; neither is FreeRTOS's default policy. Assigning priorities by period is an RM-style design choice, but blocking, jitter, and execution overhead still need analysis.

Fixed-priority scheduling is what makes **priority inversion** possible, so it links directly to [[Priority Inversion and Deadlock]].

## Key registers or formulas

| Item | Value | Effect |
|---|---|---|
| `configUSE_PREEMPTION` | 1 | preemptive scheduling on |
| `configUSE_TIME_SLICING` | 1 | round robin inside one priority |
| `configTICK_RATE_HZ` | 1000 | decision every 1 ms |
| `configMAX_PRIORITIES` | 5 to 7 | number of ready lists |
| `configIDLE_SHOULD_YIELD` | 1 | Idle yields to equal-priority user tasks |

These are example settings, not requirements; the actual values come from the project's `FreeRTOSConfig.h` and port.

## In my projects

| Board | Note | Scheduling shape |
|---|---|---|
| STM32F411RE Nucleo | [[STM32 - Clock, SysTick and Timers]] | a SysTick interrupt is the seed of a tick scheduler |
| STM32F103 Blue Pill | [[STM32 - EXTI Interrupts]] | an event-driven design with no scheduler |
| PIC16F877A | [[PIC - Timers, Interrupts and PWM]] | one interrupt vector, tasks run in a fixed order |

My STM32 LED and LCD code is a super loop with a fixed call order. It is cooperative sequencing, not round-robin task scheduling.

## Common mistakes

- **Giving every task the same priority.** Round-robin time slicing applies only if configured; tasks can also switch when they block or yield.
- **A high-priority task that never blocks.** Under preemptive scheduling it can starve lower-priority tasks and Idle.
- **Blaming the scheduler for a bad design.** If two tasks need the same CPU at the same moment, no scheduler can run both.
- **Measuring in the debugger only.** A breakpoint stops the tick. Use a trace or a GPIO pulse for timing.
- **Calling the kernel from a disallowed interrupt priority.** On Cortex-M, an ISR above the configured syscall threshold must not call FreeRTOS APIs; the result may be an assertion or kernel-state corruption, depending on the port and checks enabled.
- **Assuming `vTaskStartScheduler()` can never return.** It normally transfers control to tasks, but can return when required startup tasks cannot be created.

## Self-test questions

> [!question]- How does the FreeRTOS scheduler choose the next task?
> In the usual preemptive configuration it runs the highest-priority Ready task. Equal-priority time slicing depends on configuration. A reschedule can follow a tick, block, yield, or ISR request, as supported by the port and scheduler mode.

> [!question]- What is the difference between Blocked and Suspended?
> A Blocked task waits for an event or a timeout. A Suspended task has no timeout; it can be resumed with `vTaskResume` or, when enabled, `xTaskResumeFromISR`.

> [!question]- What is rate monotonic scheduling?
> In the classical single-processor model, the shortest-period task gets the highest priority. Its sufficient utilization bound is `n(2^(1/n) − 1)`, approaching about 69 percent as `n` grows; blocking and overhead require additional analysis.

> [!question]- What is the difference between RM and EDF?
> RM uses fixed priorities based on period. EDF schedules the Ready job with the earliest absolute deadline. In the ideal preemptive single-processor model with deadlines equal to periods, it is schedulable when utilization is at most 100 percent. Real systems need allowance for blocking, overhead, jitter, and overload handling.

> [!question]- Why is a 1 ms tick a limit on timing?
> Tick-based timeout resolution is quantized by the tick period. Actual task start latency also includes interrupt handling, critical sections, higher-priority work, and port behavior, so it is not generally bounded to one tick.

> [!question]- When does the Idle task run?
> When no higher-priority task is Ready. It reclaims deleted-task memory and runs the idle hook when enabled; low-power behavior depends on the port and configuration.

## Key Takeaways

- The scheduler is the part of the kernel that picks the next task.
- In FreeRTOS it runs the highest-priority Ready task.
- The decision is made at every tick, at every yield, and whenever a task blocks or unblocks.
- Timing guarantees are made or broken here.

## Related

- [[Task Management]], [[RTOS Fundamentals]], [[Jitter]], [[Priority Inversion and Deadlock]]
- [[Software Timers]], [[ISR and RTOS Interaction]], [[4. RTOS and Scheduling]]
- [[05 RTOS and FreeRTOS]], [[Book - Hands-On RTOS with Microcontrollers]]
