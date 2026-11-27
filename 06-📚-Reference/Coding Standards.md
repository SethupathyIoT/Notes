---
title: Coding Standards
tags: [reference, standards, quality]
status: evergreen
difficulty: intermediate
date: 2026-11-05
cssclasses: [lab-note]
---

# 🧷 Firmware Coding Standards

Firmware fails in the field, not in review. These rules exist to make failure visible.

## Naming

| Thing | Convention | Example |
|---|---|---|
| Module | lower_snake | `i2c_bus.c` |
| Function | `module_verb_noun` | `i2c_read_reg` |
| Type | `snake_t` | `ring_t` |
| Macro | `UPPER_SNAKE` | `I2C_TIMEOUT_MS` |
| Static | `s_` prefix | `s_head` |

## Headers

```c
#ifndef I2C_BUS_H
#define I2C_BUS_H
#include <stdint.h>
#include <stdbool.h>

bool i2c_read_reg(uint8_t addr, uint8_t reg, uint8_t *out);
#endif
```

> [!warning] No `#include` of `.c` files
> One definition per symbol, one header per module.

## ISR rules

- Short: set a flag or push to a queue.
- No `malloc`, `printf`, blocking waits.
- Clear the interrupt flag first.
- `volatile` every shared flag.
- Measure duration with a pin.

```mermaid
flowchart LR
    I[ISR] --> F[Set flag]
    F --> Q[Queue event]
    Q --> T[Task does work]
```

## Error handling

- Return an enum, not `-1`.
- Check every bus return value.
- Timeout every wait loop.
- Assert only unrecoverable states.
- Log a reset cause.

> [!tip] `-Wconversion -Wshadow -Wdouble-promotion`
> Turn them on in CI. A warning budget of zero is cheaper than a field bug.

> [!example] Bounded wait
> ```c
> for (uint32_t t = 0; t < I2C_TIMEOUT_MS; t++) {
>   if (i2c_flag()) return OK;
>   delay_ms(1);
> }
> return ERR_TIMEOUT;
> ```

## Key Takeaways

- Naming carries the module.
- Headers guard with include guards.
- ISRs set flags only.
- Every wait is bounded.
- Zero warnings in CI.

> [!question] Self-test
> 1. What prefix marks a static?
> 2. What belongs in a header?
> 3. Name three ISR bans.
> 4. How is a timeout written?
> 5. Which warnings are enabled?
