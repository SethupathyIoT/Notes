---
title: "Semaphores and Mutexes"
type: concept
tags: [embedded, rtos, freertos, synchronization]
aliases: [semaphore, mutex]
status: done
created: 2026-11-03
difficulty: advanced
date: 2026-11-05
cssclasses: [lab-note]
---

# Semaphores and Mutexes

> [!abstract] Summary
> A semaphore can signal an event or count available items. A FreeRTOS mutex guards a shared resource, tracks its owning task, and provides basic priority inheritance. Choose the primitive based on the synchronization requirement; neither protects against DMA, an ISR, another core, or an external device unless those contexts are coordinated too.

## How it works

A semaphore is a counter with a wait. `Give` adds one, `Take` removes one, and `Take` blocks when the count is zero. A mutex is a special semaphore with an owner: the task that took it must be the one that gives it back.

| Primitive | Created with | Count | Owner | Use it for |
|---|---|---|---|---|
| Binary semaphore | `xSemaphoreCreateBinary()` | 0 or 1 | no | an event from an ISR or a task |
| Counting semaphore | `xSemaphoreCreateCounting(max, init)` | 0 to max | no | counting free slots or queued events |
| Mutex | `xSemaphoreCreateMutex()` | 0 or 1 | yes | guarding a UART, an I2C bus, a shared struct |

**Binary semaphore.** It starts empty. One context gives, one context takes. An ISR gives after it puts a byte in a buffer, the task takes and processes it. Because there is no owner, a give from an ISR is legal.

**Counting semaphore.** It starts at a chosen value. If a pool has three buffers, the semaphore starts at 3. Taking one buffer takes one count, returning it gives one. A task that finds the count at zero blocks until a buffer comes back, which is backpressure without a busy loop.

**Mutex.** Only the owning task may give it. FreeRTOS provides basic priority inheritance: if a higher-priority task blocks on a mutex, the holder can inherit a higher priority. This reduces some priority-inversion delays; it does not remove all inversion, and inheritance can remain in effect until the task releases all mutexes it holds. See [[Priority Inversion and Deadlock]].

```mermaid
sequenceDiagram
    participant H as High task
    participant M as Mutex
    participant L as Low task
    L->>M: take (owner = L)
    H->>M: take, blocks, boosts L
    L->>M: give (back to normal priority)
    M-->>H: take succeeds
```

**Take with a timeout.** `xSemaphoreTake(mutex, portMAX_DELAY)` requests an indefinite wait when the configuration supports it. `xSemaphoreTake(mutex, pdMS_TO_TICKS(50))` waits up to 50 ticks after conversion, which is about 50 ms with a 1 kHz tick; actual timeout resolution and scheduling delay depend on the tick and system load. Timeouts are a valid part of a requirements-driven recovery design, but must not silently discard required work.

**The guard pattern.** Tasks that share a peripheral or data structure should use the same synchronization rule. Keep the lock duration within the response-time budget. Copy data while holding the lock, then do lengthy processing outside it when possible.

## Key APIs

| API | Context | What it does |
|---|---|---|
| `xSemaphoreCreateBinary()` | before the scheduler or in a task | create an empty binary semaphore |
| `xSemaphoreCreateCounting(max, init)` | before the scheduler or in a task | create a counting semaphore |
| `xSemaphoreCreateMutex()` | before the scheduler or in a task | create a mutex with basic inheritance |
| `xSemaphoreTake(s, ticks)` | task only | wait for the semaphore, with a timeout |
| `xSemaphoreGive(s)` | task, owner only for a mutex | release or signal |
| `xSemaphoreGiveFromISR(s, &woken)` | ISR | signal from an interrupt |
| `portYIELD_FROM_ISR(woken)` | ISR | switch to the woken task before returning |

There is no `xSemaphoreTakeFromISR`. An ISR may give a binary or counting semaphore but never take one, and never touch a mutex.

## Key registers or formulas

| Item | Value | Note |
|---|---|---|
| `configUSE_MUTEXES` | 1 | enables mutexes |
| `configUSE_RECURSIVE_MUTEXES` | 0 or 1 | allows the owner to take the same mutex twice |
| `configMAX_SYSCALL_INTERRUPT_PRIORITY` | set per board | ISR gives must come from an interrupt allowed to call the kernel |

A recursive mutex (`xSemaphoreCreateRecursiveMutex`) lets the owner take it more than once and tracks the nesting depth. It can be useful when nested calls share a lock, but often points to an interface that could be structured to avoid recursive locking. Memory cost depends on the FreeRTOS version and port.

## In my projects

| Board | Note | Shared resource |
|---|---|---|
| STM32F411RE Nucleo | [[STM32 - UART, printf and RS-485]] | one USART used by logging and by command handling |
| STM32F103 Blue Pill | [[STM32 - I2C (EEPROM and LCD)]] | one I2C bus with an EEPROM and an LCD |
| PIC16F877A | [[PIC - I2C EEPROM]] | a single I2C bus, no bus lock in the bare-metal code |

My bare-metal UART code sends from one place only, so it needs no mutex. With an RTOS and two tasks printing, it would.

## Common mistakes

- **Giving a mutex from a non-owner.** The ownership record breaks and the kernel asserts. Use a binary semaphore for signalling.
- **Giving a mutex from an ISR.** Not allowed at all. An ISR cannot own a mutex, so it has nothing to give back.
- **Using a binary semaphore as a lock.** There is no owner and no inheritance, so priority inversion is unbounded.
- **Blocking while holding a mutex.** Waiting on another event inside a guarded section can keep other users waiting and can create lock-order problems. Do so only when the design accounts for the resulting blocking time.
- **A missing give on one error path.** One early `return` without a give locks the resource forever. Use a single exit path.
- **Timeouts as logic.** A `take` that fails every now and then hides the real bug and makes timing flaky.

## Self-test questions

> [!question]- What is the difference between a binary semaphore and a mutex?
> A binary semaphore signals an event and has no owner. A mutex guards a resource, has an owner that must release it, and supports priority inheritance.

> [!question]- When do I use a counting semaphore?
> When more than one item is available: a pool of buffers, a count of queued events, or a limit on concurrent users.

> [!question]- Can an ISR take a semaphore?
> No. It can only give, with `xSemaphoreGiveFromISR`, then request a switch with `portYIELD_FROM_ISR`. Taking would block, and an ISR may not block.

> [!question]- What does priority inheritance do?
> It temporarily raises the holder's priority to reduce delay for a higher-priority waiter. FreeRTOS uses a basic implementation; priority can remain elevated until all held mutexes are released, and priority inheritance does not eliminate every inversion scenario.

> [!question]- Why is a `portMAX_DELAY` take dangerous?
> The task can wait forever if the event never comes. That is fine for a pure event wait, but a lost give then hangs the task with no error.

> [!question]- What is a critical section and how is it different from a mutex?
> A critical section masks the interrupt priorities defined by the port and protects against those interrupt contexts; it may not protect against NMI, DMA, another core, or hardware changes. A mutex blocks other tasks while allowing the scheduler to run. Use the narrowest suitable mechanism and keep interrupt-masked sections brief.

## Key Takeaways

- A semaphore signals that something happened.
- A mutex guards a shared resource and remembers who owns it.
- Both make a task wait, but only the mutex has an owner and priority inheritance.
- Using the wrong one turns a rare timing problem into a permanent hang or corrupted data.

## Related

- [[Priority Inversion and Deadlock]], [[Queues and Message Passing]], [[Event Flags and Task Notifications]]
- [[Race Conditions and Critical Sections]], [[ISR and RTOS Interaction]], [[Software Timers]]
- [[4. RTOS and Scheduling]], [[Book - Hands-On RTOS with Microcontrollers]]
