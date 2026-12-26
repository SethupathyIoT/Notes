---
title: "RTOS Fundamentals"
type: concept
tags: [embedded, rtos, freertos, scheduling, stm32]
aliases: [RTOS, Real-Time Operating System]
status: done
created: 2026-11-03
difficulty: advanced
date: 2026-11-05
cssclasses: [lab-note]
---

# RTOS Fundamentals

> [!abstract] Summary
> An RTOS (Real-Time Operating System) kernel schedules multiple task contexts on a CPU, often using priorities and timeouts. It provides tools for managing concurrency and timing; meeting a deadline still depends on the system design and its worst-case response time.

## How it works

A simple bare-metal super-loop runs functions in a fixed order, so a long function delays later work in that loop. An RTOS lets the program use multiple **tasks**; each task normally has its own stack and can block while another task runs. The kernel tracks task states and selects a Ready task according to the port, configuration, and scheduling policy.

```mermaid
flowchart LR
    subgraph BM["Bare metal"]
        A1["func1"] --> A2["func2"] --> A3["func3"] --> A1
    end
    subgraph RT["RTOS"]
        S["Scheduler (configured tick source)"]
        S --> T1["Task A (high)"]
        S --> T2["Task B (medium)"]
        S --> T3["Task C (low)"]
        S --> T4["Idle task"]
    end
```

The switch from one task to another is a **context switch**. The port saves the running task's execution state and restores the next task's state. On many Cortex-M FreeRTOS ports, PendSV performs context switches and SVC starts the first task; the exact arrangement is port-specific. Every switch has execution and scheduling cost.

**Task states.** A task is in one of four states:

| State | Meaning | Leaves the state when |
|---|---|---|
| Running | owns the CPU now | blocks or yields; a higher-priority task can preempt it when preemption is enabled; tick preemption/time slicing depends on configuration |
| Ready | can run, waiting for the CPU | the scheduler picks it |
| Blocked | waiting for an event or timeout; some waits may be indefinite | the event arrives or timeout expires |
| Suspended | parked on purpose, with no timeout | another task or an enabled ISR-resume API resumes it |

```mermaid
stateDiagram-v2
    [*] --> Ready
    Ready --> Running: scheduler picks it
    Running --> Ready: preempted or yields
    Running --> Blocked: delay or wait with timeout
    Blocked --> Ready: event or timeout
    Running --> Suspended: vTaskSuspend
    Suspended --> Ready: vTaskResume
```

**Tick.** A configured timer interrupt supplies the kernel's time base; on Cortex-M it is often SysTick, but the tick source and rate depend on the port and project. Tick-based delays are quantized to this rate. `vTaskDelay(1)` requests a delay of one tick; its elapsed wall-clock time depends on when it is called relative to the next tick, and task dispatch can be delayed further by interrupts, critical sections, and higher-priority work.

**Idle task.** When the scheduler starts successfully, FreeRTOS creates an Idle task at priority 0. It runs when no other task is Ready. It reclaims memory for dynamically allocated deleted tasks and can run an idle hook; low-power behavior depends on the port and application.

**Preemptive vs cooperative.**

- Preemptive: when `configUSE_PREEMPTION` is enabled, a higher-priority Ready task can preempt a running lower-priority task. Equal-priority time slicing depends on `configUSE_TIME_SLICING` and the port.
- Cooperative: a task keeps the CPU until it blocks or calls `taskYIELD()`. A long loop in one task stops everything. This is simpler but easy to break.

**Tickless idle** is an optional port/configuration feature that suppresses periodic ticks during idle time and arranges a wake-up for the next known timeout. The details and timing accuracy depend on the tickless implementation and hardware timer.

## Key registers or formulas

There is no register to write by hand in application-level FreeRTOS code. The port configures its tick source and context-switch mechanism; Cortex-M ports often use SysTick and PendSV. What I tune is the project configuration and task priorities.

| Item | Typical value | Effect |
|---|---|---|
| `configTICK_RATE_HZ` | 1000 | one tick = 1 ms |
| `configMAX_PRIORITIES` | 5 to 7 | number of priority levels, 0 is the lowest |
| `configMAX_SYSCALL_INTERRUPT_PRIORITY` | set for the port and NVIC priority grouping | interrupt-priority boundary for ISRs that call FreeRTOS APIs; Cortex-M priority numbers run in the opposite direction from urgency |
| `configTOTAL_HEAP_SIZE` | based on all dynamically allocated objects | heap for task stacks/TCBs, queues, timers, and other dynamic kernel objects |
| `configCHECK_FOR_STACK_OVERFLOW` | 2 | enables method-2 checks where supported; calls the hook when an overflow is detected |

## In my projects

| Board | Note | What it shows |
|---|---|---|
| STM32F411RE Nucleo | [[STM32 - Clock, SysTick and Timers]] | SysTick as a 1 ms time base, written by hand before any RTOS |
| STM32F103 Blue Pill | [[STM32 - EXTI Interrupts]] | interrupt entry and exit, the same mechanism the kernel uses |
| PIC16F877A | [[PIC - Timers, Interrupts and PWM]] | timer interrupt as a tick on a small 8-bit chip |

I have not run a FreeRTOS project on my own boards yet. The book labs use a Nucleo-F767ZI, not my Nucleo-F411RE.

> [!tip] Why the tick matters
> My bare-metal SysTick delay loop and the FreeRTOS tick use the same hardware. The difference is who counts: my loop counts down a variable, the kernel counts tasks and timeouts.

## Common mistakes

- **Priority 0 for everything.** Equal-priority time slicing may share CPU time among Ready tasks when enabled, but urgency still needs an appropriate priority and blocking design.
- **Long work inside an ISR.** The tick interrupt has a priority too. If another ISR blocks it for too long, time is lost and delays stretch. Keep ISRs short, as in [[ISR and RTOS Interaction]].
- **Assuming tasks run in the order you create them.** Selection depends on priority, Ready state, scheduling policy, and equal-priority time-slicing settings; creation order alone does not guarantee run order.
- **Blocking forever with `portMAX_DELAY` in a task that must also handle a timeout.** The task never returns, so a lost event hangs it. Give every wait a timeout when recovery matters.
- **Assuming `vTaskStartScheduler()` cannot return.** It normally transfers control to tasks, but can return if required startup objects such as the Idle task cannot be created.

## Self-test questions

> [!question]- What is the difference between an RTOS and a general-purpose OS?
> An RTOS is designed for applications with timing requirements and provides scheduling and synchronization tools. Those tools do not guarantee deadlines by themselves; a general-purpose OS is usually optimized for throughput and fairness, though either kind of OS must be analyzed in its actual configuration.

> [!question]- What is a context switch and what does it cost?
> Saving and restoring the task execution state costs CPU time. Context switches may follow a tick when configured, a task blocking or yielding, or an ISR making a higher-priority task Ready; exact triggers depend on the port and scheduler mode.

> [!question]- Why does FreeRTOS need a tick?
> The configured tick source supports timeouts and tick-based delays. Tickless-idle ports may suppress periodic tick interrupts temporarily and use a timer to wake for the next deadline; task wake-up latency also depends on scheduling and interrupt load.

> [!question]- What does the Idle task do?
> It runs at priority 0 when no other task is Ready. It reclaims memory for dynamically allocated deleted tasks and can run an idle hook; entering low-power mode is application- and port-dependent.

> [!question]- Preemptive or cooperative: which one is FreeRTOS?
> The project setting controls the mode. With `configUSE_PREEMPTION` enabled, a higher-priority Ready task can preempt a lower-priority task. With it disabled, tasks continue until they block or yield; time slicing and port behavior are configuration-dependent.

## Key Takeaways

- An RTOS schedules multiple task contexts according to the selected port and configuration.
- Priorities and timeouts help organize work, but do not prove that deadlines will be met.
- Analyze worst-case execution, blocking, interrupts, and scheduler settings for timing requirements.

## References

- FreeRTOS, [Task scheduling](https://developer.freertos.org/Documentation/02-Kernel/02-Kernel-features/01-Tasks-and-co-routines/04-Task-scheduling).
- FreeRTOS, [Reference Manual v10](https://www.freertos.org/media/2018/FreeRTOS_Reference_Manual_V10.0.0.pdf) — task states, tick behavior, and `vTaskStartScheduler()`.

## Related

- [[4. RTOS and Scheduling]], [[Real-Time Systems]], [[Jitter]], [[Task Management]], [[Scheduling Algorithms]]
- [[Firmware Architectures]], [[State Machines in Firmware]]
- [[Interrupts and ISRs]], [[05 RTOS and FreeRTOS]], [[Book - Hands-On RTOS with Microcontrollers]]
- [[0.Embedded C Index]]
