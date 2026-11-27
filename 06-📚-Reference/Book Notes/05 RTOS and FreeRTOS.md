---
title: "05 RTOS and FreeRTOS"
type: reference
tags: [embedded, rtos, freertos, book-notes]
status: done
created: 2026-11-03
difficulty: beginner
date: 2026-11-05
cssclasses: [lab-note]
---

# [[RTOS]] + [[FreeRTOS]] — sEOS DEEP + FreeRTOS indexed

Tags: #embedded-systems #rtos #freertos #study-notes
Sources: Pont Sem6 (sEOS full read) + DAY18/19 (teaching scheduler full read)
+ Amos Hands-On RTOS 2ed (TOC-verified; full-text deep pass PENDING).

## Why RTOS (book evidence + general)
A blocking super-loop can delay other work and drift from intended timing; a
busy-wait delay can also waste power. A tick-based super-loop can still handle
simple periodic jobs. sEOS illustrates cooperative scheduling with periodic
ticks and an idle path. A preemptive RTOS such as FreeRTOS adds independently
scheduled tasks, priorities, blocking with timeouts, and inter-task
communication. These tools help when jobs have different rates or response
needs, but they still require careful timing and resource design.

## sEOS — cooperative reference (book-derived, DEEP)
- Timer 2 auto-reload (RCAP2H/L), ISR `sEOS_ISR() interrupt 5`, hand-clear TF2,
  tasks called in ISR, main sleeps on PCON. Tick: Inc=TICK_MS×(FOSC/1000)/
  PER_INST, Reload=65536−Inc. 12 MHz: 1–60 ms precise.
- Task = periodic function; cooperative: long tasks stall everything (milk
  pasteurizer keeps each under tick). Contrast target: preemptive kernel
  switches on priority/tick regardless of task cooperation.
- Bridge mapping sEOS→FreeRTOS: periodic tick source → scheduler tick; task
  function → `xTaskCreate()` task with a stack; shared flags → an appropriate
  queue, notification, or protected state; polled UART → queue-buffered driver.
  Tickless idle is an optional power feature supported by some ports.

## FreeRTOS book map (Amos, Packt 2023 2ed — TOC-verified)
Ch1 Real-Time Systems (hard/firm/soft, when RTOS pays) · Ch2 Dev-board
(STM32 + ST-LINK + docs) · Ch3 Tools (CubeIDE, J-Link, Ozone, SystemView) ·
Ch4–5 Super-loops (ISR/jitter, timed sleep, analysis) · Ch6–7 Tasks +
scheduler (states, Idle, create/delete/start, memory, SystemView traces) ·
Ch8 Protection+sync (semaphores, mutexes, priority inversion demo + fix,
race conditions, software timers) · Ch9 Communication (queues by value vs
reference, task notifications) · Ch10–11 Drivers/ISRs (polled → queue/buffer
→ DMA + stream buffers, third-party libs).
- Deep pass PENDING on 10461-line text: task API signatures, ISR-safe API set,
  DMA double-buffer details, SystemView procedures. Do not quote specifics
  beyond TOC until verified.

## Concept sheets (general, interview-grade)
- Task states: Ready/Running/Blocked/Suspended (+Idle task housekeeping).
- Sync: binary semaphore (event), counting (resource count), mutex (ownership
  + priority inheritance against inversion), recursive mutex; event groups
  (multi-flag), notifications (lightweight direct-to-task), queues (handoff),
  software timers (callback context limits).
- ISR boundary: deferred work to tasks, ISR-safe APIs only, keep ISRs short;
  UART-RX→queue→parser-task is the canonical pattern.
- Hazards: priority inversion (mitigated by priority inheritance when the
  selected mutex and port support it), deadlock (lock
  ordering + timeouts), starvation (aging/priority design), race (guard shared
  state), stack overflow (high-water check), heap fragmentation (static alloc
  preferred: `xTaskCreateStatic`, `xQueueCreateStatic`).
- Design: sensor/I2C-bus-mutex/UART/log/net tasks + watchdog task petting only
  when each task checks in; telemetry task batches MQTT/HTTP.

## Practical ladder (book-derived sEOS, with proposed FreeRTOS exercises)
1. sEOS 3-task build (switch/display/serial) — DONE pattern in notes 02.
2. FreeRTOS same app: sensor task → queue → UART task; I2C mutex; notification
   for button ISR; software timer LED; SystemView trace of all of it.
3. IoT telemetry: sensor → queue → filter → MQTT publish + OTA-ready layout.

## Follow-up study tasks
Run Ch5 super-loop timing captures first (oscilloscope), then Ch7 scheduler
trace, then Ch8 inversion demo. Interview: inversion vs deadlock vs starvation;
why ISR APIs differ; queue-by-value vs reference; static vs dynamic alloc.

> [!question] Self-test
> 1. Explain **Practical ladder (book-derived sEOS, with proposed FreeRTOS exercises)** in your own words.
> 2. What goes wrong on an MCU when **Follow-up study tasks** are handled carelessly?
> 3. Where would this appear in firmware?
> 4. How would you verify this on hardware?
