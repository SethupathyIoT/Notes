---
title: "Task Management"
type: concept
tags: [embedded, rtos, freertos, tasks, stm32]
aliases: [FreeRTOS Tasks, task, xTaskCreate]
status: done
created: 2026-11-03
difficulty: advanced
date: 2026-11-05
cssclasses: [lab-note]
---

# Task Management

> [!abstract] Summary
> A FreeRTOS task is an independently scheduled function context with its own stack and priority. The scheduler selects Ready tasks according to its configuration. A task can still delay other work if it does not block, yield, or get preempted as the design requires.

## How it works

A FreeRTOS task function must not return to its caller. It normally runs in a loop until the task deletes itself or is deleted by another task. For example:

```c
void vSensorTask(void *pvParameters)
{
    for (;;) {
        read_sensor();
        vTaskDelay(pdMS_TO_TICKS(10));
    }
}
```

Four things separate a task from a function called in a super loop:

| Property | Super-loop function | RTOS task |
|---|---|---|
| Stack | shared with everything | private, sized by me |
| Priority | none, it runs in call order | set at creation, changeable at runtime |
| Preemption | only by an ISR | according to scheduler mode and priority; tick preemption depends on configuration |
| Long work | delays later functions in the loop | another Ready task may run according to priority and scheduling configuration |

**Round robin and preemption.** When time slicing is enabled, equal-priority Ready tasks share CPU time at scheduler opportunities. With preemption enabled, a newly Ready higher-priority task can preempt a lower-priority task. The effective behavior depends on the FreeRTOS configuration and port.

**Context switch.** At a switch the port saves the running task's execution state and restores the next task's state. The TCB and task stack hold this state; the exact saved registers depend on the port. A configured tick source, often SysTick on Cortex-M, can trigger periodic scheduling decisions.

```mermaid
flowchart TD
    C["xTaskCreate"] --> R["Task is Ready"]
    R -->|scheduler picks it| RUN["Running"]
    RUN -->|higher priority ready| R
    RUN -->|vTaskDelay / wait| B["Blocked"]
    B -->|timeout or event| R
    RUN -->|vTaskSuspend| S["Suspended"]
    S -->|vTaskResume| R
    RUN -->|vTaskDelete| D["Deleted; Idle reclaims dynamic memory"]
```

**Creating tasks.**

```c
xTaskCreate(taskFn, "name", stackDepth, params, priority, &handle);
```

`stackDepth` is counted in `StackType_t` units, not bytes. On common Cortex-M FreeRTOS ports `StackType_t` is 32 bits, so a depth of 128 requests 512 bytes. Check the selected port and FreeRTOS version.

`xTaskCreateStatic()` takes a stack array and a TCB that the application supplies; enable static allocation in the project configuration. It avoids dynamic allocation for that task, but the caller must size and retain the memory correctly; static allocation is not by itself a safety guarantee.

## Key APIs

| API | What it does | Note |
|---|---|---|
| `xTaskCreate(...)` | create a task with dynamic allocation | check the return value, `pdPASS` or `errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY` |
| `xTaskCreateStatic(...)` | create a task with application-supplied stack and TCB | uses no heap for that task when static allocation is enabled |
| `vTaskDelete(handle)` | delete a task | `NULL` deletes the calling task; Idle reclaims dynamically allocated task memory, while statically allocated memory remains application-owned |
| `vTaskDelay(ticks)` | block for a number of ticks | yields the CPU; elapsed wall-clock time is tick-quantized and depends on call phase and dispatch latency |
| `vTaskDelayUntil(&last, period)` | absolute-tick periodic delay | maintains the target phase when execution fits the period; if the target is already past, it returns without blocking |
| `vTaskSuspend(handle)` | park a task until resume | no timeout, it waits for an explicit resume |
| `vTaskResume(handle)` | wake a suspended task | |
| `vTaskPrioritySet(handle, prio)` | change priority at runtime | |

`xTaskGetTickCount()` returns the tick count since the scheduler started. `uxTaskGetStackHighWaterMark(handle)` reports the minimum unused stack observed so far (units and API details are port/version dependent). It is useful measurement, but only reflects code paths that have actually run.

## Key registers or formulas

| Item | Formula or value | Meaning |
|---|---|---|
| Stack size in bytes | `stackDepth * sizeof(StackType_t)` | stack units to bytes; check the selected port |
| Stack sizing | measured high-water mark plus an application-defined margin | exercise worst-case paths, compiler options, library calls, and port-specific exception stacking; there is no universal percentage |
| Tick to milliseconds | `ms = ticks * 1000 / configTICK_RATE_HZ` | `pdMS_TO_TICKS()` does it for me |
| Priority range | 0 to `configMAX_PRIORITIES - 1` | higher number = more urgent, Idle is 0 |

## In my projects

| Board | Note | What it shows |
|---|---|---|
| STM32F411RE Nucleo | [[STM32 - Clock, SysTick and Timers]] | SysTick as the 1 ms time base that a scheduler would use |
| STM32F103 Blue Pill | [[STM32 - EXTI Interrupts]] | an interrupt that could wake a task instead of setting a flag |
| PIC16F877A | [[PIC - Timers, Interrupts and PWM]] | a bare-metal timer interrupt doing the job of a tick |

No task code of mine exists yet. My bare-metal loops are the super-loop version of the same jobs.

## Common mistakes

- **Stack too small.** A depth of 64 stack units may be insufficient for `printf`, floating-point code, or a deep call chain; the actual need depends on the port, compiler, and code path. Enable `configCHECK_FOR_STACK_OVERFLOW`, exercise worst-case paths, and inspect the high-water mark with margin.
- **Counting stack in bytes.** `xTaskCreate` takes `StackType_t` units. On common Cortex-M ports the units are 32 bits; passing 512 for "512 bytes" requests about 2 KB there. Check the selected port.
- **Deleting a dynamically allocated task while Idle is starved.** If a higher-priority task loops without blocking, Idle cannot reclaim that task's kernel-allocated memory.
- **Forgetting `vTaskDelay` in a loop.** A task with no block point at the top priority stops every lower task, including Idle.
- **Sharing a global without synchronization.** Use a queue for message passing, or a suitable atomic, critical section, or mutex for shared state. `volatile` alone does not make multi-step access atomic or synchronize tasks.
- **Assuming creation order is run order.** Scheduler policy, priority, Ready state, and equal-priority time-slicing configuration determine selection; creation order alone is not a run-order guarantee.

## Self-test questions

> [!question]- What is in a TCB?
> The TCB contains the task's saved execution state and scheduler bookkeeping; exact fields vary by FreeRTOS version and port. It is the kernel's record of the task.

> [!question]- How big should a task stack be?
> Large enough for worst-case call depth, local data, library use, and any port-specific exception stacking. Exercise relevant paths, inspect the high-water mark, and add a margin based on the application's risk and analysis; no fixed percentage fits every task.

> [!question]- Static or dynamic task creation?
> Static when task memory should be allocated by the application at build time. Dynamic when runtime allocation is part of the design. Static allocation avoids that task's heap allocation failure, but does not replace stack analysis or other safety work.

> [!question]- What does `vTaskDelay(0)` do?
> `vTaskDelay(0)` does not block; it yields to a Ready task of equal priority, as `taskYIELD()` does. `vTaskDelay(1)` requests one tick, and its wall-clock duration depends on call phase and dispatch latency.

> [!question]- Can a task delete itself?
> Yes, with `vTaskDelete(NULL)`. The Idle task reclaims memory for dynamically allocated tasks, so it must get CPU time; memory supplied for a static task remains application-owned.

> [!question]- Why does a task need its own stack?
> The task can be preempted at any instruction, so its local variables and call chain must stay intact while it is not running. One shared stack would be overwritten by the next task.

## Key Takeaways

- Each FreeRTOS task has its own execution context and stack; the scheduler selects a Ready task based on priority and configuration.
- Blocking and preemption can let other work run, but long non-blocking work can still starve lower-priority tasks.
- Size stacks from worst-case paths and use an explicit margin; high-water measurements alone are not a proof.

## References

- FreeRTOS, [Task creation API](https://www.freertos.org/Documentation/02-Kernel/04-API-references/01-Task-creation/01-xTaskCreate).
- FreeRTOS, [`vTaskDelay()`](https://www.freertos.org/Documentation/02-Kernel/04-API-references/02-Task-control/01-vTaskDelay) and [`vTaskDelayUntil()`](https://freertos.org/Documentation/02-Kernel/04-API-references/02-Task-control/02-vTaskDelayUntil).

## Related

- [[Scheduling Algorithms]], [[RTOS Fundamentals]], [[Queues and Message Passing]], [[Event Flags and Task Notifications]]
- [[Firmware Architectures]], [[4. RTOS and Scheduling]], [[05 RTOS and FreeRTOS]]
- [[Book - Hands-On RTOS with Microcontrollers]], [[0.Embedded C Index]]
