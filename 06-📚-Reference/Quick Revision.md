---
title: Quick Revision
tags: [reference, cheat-sheet, revision]
status: evergreen
difficulty: advanced
date: 2026-11-05
cssclasses: [lab-note, cheat]
---

# ⚡ Quick Revision Cheat Sheet

One screen. Print it, pin it, then close the laptop and reproduce it from memory.

## C traps

| Trap | Correct habit |
|---|---|
| Integer widths vary by target/compiler | check the ABI; use an exact-width type when the interface requires it |
| `if (a = b)` | compile with `-Wall` |
| `x < 0` when `x` is unsigned | the comparison is always false; fix the type or condition |
| Shift count ≥ promoted operand width | validate the count; such a shift is undefined in C |
| Signed overflow | widen before arithmetic |
| Local array too large | check the stack budget |

```c
/* set / clear / toggle / test */
REG |=  (1u << n);
REG &= ~(1u << n);
REG ^=  (1u << n);
if (REG & (1u << n)) { }
```

## Registers

- Read-modify-write can race with another context or peripheral update. Prefer hardware set/clear registers; otherwise protect the specific competing access with suitable synchronization.
- Write-1-to-clear bits: write 1, not 0.
- Reserved bits: keep the reset value.
- Declare memory-mapped register objects with the vendor's required volatile-qualified type. `volatile` does not make an access atomic or synchronize threads/tasks.

## Buses

| Bus | Wires | Speed | Address |
|---|---|---|---|
| UART | TX, RX | set by both endpoints and their hardware limits | none, point-to-point |
| I2C | SCL, SDA | standard 100 kHz / fast 400 kHz are common modes | typically 7-bit |
| SPI | SCK, data lines, CS | set by the master, board, and target limits | chip-select |

> [!danger] Never debug a bus by guessing pin swaps. Probe first.

## RTOS

- Priority: rate-monotonic, shorter period = higher priority.
- Shared data: choose synchronization by context; a flag alone is not sufficient unless it is atomic and its ordering semantics are defined.
- ISR → task: queue or semaphore, never a long body.
- Stack: measure worst-case use and reserve a justified margin for the target and workload.
- Tick period and jitter depend on the RTOS configuration; check the configured rate.

## Debug decision table

| Symptom | Instrument |
|---|---|
| No boot | supply current, reset pin |
| Random reset | watchdog flag, brownout, stack canary |
| Bus NACK | analyser on SCL/SDA, pull-ups |
| ISR late | spare pin toggle + scope |
| Heap fragmenting | allocator trace, static pools |

## Commands

```bash
arm-none-eabi-gcc -mcpu=cortex-m4 -mthumb -Wall -Wextra -Wconversion -O2 ...
arm-none-eabi-objdump -h firmware.elf
arm-none-eabi-nm --size-sort firmware.elf | tail
arm-none-eabi-gdb firmware.elf
```

> [!tip] 115200 8N1 is the default console.
> [!warning] Current-limit before every new board.

## Key Takeaways

- Use explicit types when width matters; check arithmetic and signedness.
- Validate shift counts and signed arithmetic.
- MMIO accesses need the right qualifiers; register atomicity is peripheral-specific.
- Probe buses, don't guess.
- Measure stack and current.

> [!question] Self-test
> 1. Which type for a 16-bit counter?
> 2. Why is `REG |= bit` non-atomic?
> 3. Which bus needs a chip-select?
> 4. How does an ISR hand work to a task?
> 5. What instrument for a NACK?
