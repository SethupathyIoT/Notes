---
title: Data Movement and Event Handling
type: concept
tags: [embedded, polling, interrupts, dma, firmware]
status: evergreen
difficulty: intermediate
---

# Data Movement and Event Handling

Firmware can notice peripheral activity by checking for it, reacting to an interrupt, or arranging for hardware to move a block of data. These approaches can be combined; none is best for every workload.

![[Attachments/polling-interrupt-dma.svg]]

## Polling

The CPU reads a status bit or register at chosen intervals.

**Useful when:** the wait is short and predictable, the program is simple, or a peripheral has no practical interrupt route.

**Costs and risks:** a busy-wait consumes CPU time and may delay other work. Polling less often saves CPU time but increases worst-case detection delay. A sleep between checks can reduce power if the system permits it.

```c
while ((UART_STATUS & RX_READY) == 0) {
    // Busy-wait; this occupies the CPU until data arrives.
}
```

## Interrupt-driven handling

A peripheral or external pin requests service when an event occurs. The CPU pauses normal execution according to the processor's interrupt rules, runs a handler, then resumes or schedules other work.

A typical handler should acknowledge the source as required by that MCU, capture essential data or state, and return quickly. Defer lengthy processing, blocking calls, and operations with unbounded execution time. If the handler shares data with foreground code, define ownership and synchronization carefully; `volatile` alone does not make a multi-step update atomic or race-free.

Interrupts can avoid repeated status checks, but they add timing and shared-state complexity. High interrupt rates or long handlers can consume substantial CPU time and delay other events.

## DMA transfers

A **DMA** controller can copy a configured block between a peripheral and memory without the CPU moving each item. Typical uses include ADC sample buffers, serial receive/transmit buffers, and display updates.

DMA reduces per-item CPU work; it does not make a transfer free. Firmware still configures channels and buffers, handles completion and error events, and ensures that the CPU and DMA do not use the same buffer inconsistently. Cache coherency, bus contention, alignment, transfer limits, and circular/double-buffer behavior depend on the MCU.

## Choosing an approach

| Need | Often a good starting point | Check |
|---|---|---|
| A single low-rate event | Polling or interrupt | Required response time and CPU sleep behavior |
| A periodic action | Hardware timer, with polling or interrupt for follow-up | Jitter and whether the action can happen directly in hardware |
| A steady stream with short bursts | Interrupt-driven FIFO or buffered I/O | FIFO depth and maximum service latency |
| A high-rate or large transfer | DMA, often with interrupts for buffer events | Buffer ownership, cache, bus load, and error recovery |

The best choice depends on the data rate, latency target, power budget, buffer size, and MCU implementation. See [[MCU Peripherals]] for the related hardware blocks.
