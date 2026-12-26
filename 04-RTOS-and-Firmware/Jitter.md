---
title: "Jitter"
type: concept
tags: [embedded, rtos, timing, jitter]
status: done
created: 2026-11-03
difficulty: advanced
date: 2026-11-05
cssclasses: [lab-note]
---

# Jitter

> [!abstract] Summary
> Jitter is the variation in response latency. For example, if a task starts 10 µs after an event on one occasion and 2 ms after it on another, the latency spread is about 1.99 ms. Deadline performance depends on worst-case latency and the system's deadline, not jitter alone.

## How it works

Every event has a **latency**: the time from the event (a pin edge, a timer match, a message) to the moment the code starts to handle it. Jitter is how much that latency changes from event to event.

```text
event:     |        |        |        |
latency:   10 us    12 us    900 us   11 us
jitter = worst-case latency - best-case latency = 890 us
```

The formula above is a common latency-spread measure (general knowledge). Bounded jitter alone does not prove a deadline; analysis also needs a bound on baseline latency, execution time, blocking, and interference.

**Where jitter comes from.**

- **Super loop.** Each function runs once per pass. If function 1 takes 1 ms on one pass and 9 ms on another, the start time of function 2 moves by 8 ms. The jitter of function 2 equals the spread of the functions before it.
- **Interrupts.** An interrupt may be delayed by the current instruction, masking, and higher-urgency handlers. A higher-priority ISR can preempt a lower one when the core and configuration allow it, but no fixed latency follows without analyzing those conditions.
- **RTOS.** A task can become Ready after a tick, timeout, or event. Its dispatch latency depends on interrupt latency, scheduler configuration, higher-priority work, critical sections, and resource blocking; there is no universal microsecond bound.

**How Cortex-M can reduce it.** The NVIC lets an eligible higher-priority interrupt preempt a lower one. **Tail-chaining** can skip some exception return/entry work when another eligible interrupt is pending as a handler completes. The exact latency depends on the core, priorities, and system state.

```mermaid
sequenceDiagram
    participant E as Event
    participant I as Low-priority ISR
    participant H as High-priority ISR
    E->>I: start
    H->>I: preempt (higher NVIC priority)
    H-->>I: return
    Note over I: tail-chain: no full restore
    I-->>E: finish
```

Keeping ISRs short is one lever I control. A long ISR blocks eligible interrupts of equal or lower priority, so it can add jitter to them.

## Key registers or formulas

| Item | Meaning | Effect on jitter |
|---|---|---|
| NVIC priority (lower number = more urgent) | order of preemption | a wrong order lets a slow ISR delay a fast one |
| `configMAX_SYSCALL_INTERRUPT_PRIORITY` | port-specific boundary for ISRs that call FreeRTOS APIs | higher-urgency interrupts must not call kernel APIs; masking and other interrupts still affect their latency |
| Tick period | project-configured; 1 ms is common | tick-based timing is quantized by this interval; dispatch can be delayed beyond one tick by workload or interrupt blocking |
| Critical section length | time with interrupts masked | adds directly to the worst-case latency |

```text
simplified response-latency accounting: interrupt entry + higher-priority ISR time + masking/blocking + scheduler/dispatch delay
```

## In my projects

| Board | Note | Jitter source |
|---|---|---|
| STM32F411RE Nucleo | [[STM32 - Clock, SysTick and Timers]] | SysTick and TIM delays, where the interrupt entry time sets the floor |
| STM32F103 Blue Pill | [[STM32 - EXTI Interrupts]] | EXTI handler response, including the time spent in the handler |
| PIC16F877A | [[PIC - Timers, Interrupts and PWM]] | one interrupt vector, so every handler delays the others |

I have measured none of this with an oscilloscope yet. The book lab habit is to toggle a GPIO at the start and end of the suspect function and read the pulse width on a scope.

## Common mistakes

- **Reporting the average latency.** Compare the deadline with a defensible worst-case response-time bound. Measurements can reveal problems, but a measured maximum alone does not prove the worst case.
- **Long work inside an ISR.** It adds jitter to every interrupt at the same or lower priority.
- **Turning interrupts off for a long time.** A big critical section is a big jitter source, even if it is fast most of the time.
- **Blaming the RTOS for all jitter.** Jitter can come from task ordering in a super-loop or from scheduling, blocking, and interrupt load in an RTOS; analyze the actual design.
- **A tick that is too slow.** A 10 ms tick limits the resolution of tick-based delays; it does not cap total wake-up latency, which can be longer under load.

## Self-test questions

> [!question]- What is jitter?
> The variation in response latency between events. A common measure is worst-case latency minus best-case latency over the analyzed set of conditions.

> [!question]- Why is bounded jitter more important than low average latency?
> A low average with a large worst-case latency can miss it. Meeting a deadline requires a bound on the relevant response time and interference, not jitter alone.

> [!question]- What is tail-chaining?
> On Cortex-M, when another eligible interrupt is pending as a handler completes, tail-chaining can skip some exception return/entry work. The exact latency depends on the core, interrupt priorities, and system state.

> [!question]- How do I reduce jitter in a super loop?
> Shorten the longest function, split long work into states, or move fast events to interrupts with flags.

> [!question]- Can jitter be zero?
> A measured system may show zero variation at a chosen resolution, but interrupt entry and scheduling still have latency. The goal is to bound response time and variation tightly enough for the requirement.

## Key Takeaways

- Jitter is variation in response latency, commonly measured as a worst-case spread.
- Worst-case latency, not jitter alone, must meet the system's deadline.
- Bound interrupt, blocking, scheduler, and execution-time effects under the required operating conditions.

## Related

- [[Real-Time Systems]], [[RTOS Fundamentals]], [[Firmware Architectures]], [[Scheduling Algorithms]]
- [[Interrupts and ISRs]], [[ISR and RTOS Interaction]], [[4. RTOS and Scheduling]]
- [[Book - Hands-On RTOS with Microcontrollers]]
