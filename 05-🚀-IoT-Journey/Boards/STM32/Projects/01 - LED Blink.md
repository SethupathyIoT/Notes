---
title: "01 - LED Blink"
aliases: ["STM32 Project 01 - LED Blink"]
type: project
tags: [embedded, stm32, stm32f411re, gpio, bare-metal, cmsis, led, project]
board: "STM32F411RE Nucleo"
status: learning
difficulty: beginner
cssclasses: [lab-note, project-note]
---

# 01 - LED Blink

> [!abstract] Objective
> Configure GPIOA pin PA9 as a digital output and repeatedly drive it LOW and HIGH using STM32 registers. This is the first bare-metal GPIO output exercise.

## Hardware and wiring

- Board: STM32 Nucleo-F411RE
- GPIO output: PA9
- LED: external LED, because the Nucleo-F411RE onboard LD2 is connected to PA5, not PA9.
- Connect PA9 to a current-limiting resistor, then to the LED anode. Connect the LED cathode to GND. A 220 Ω to 1 kΩ resistor is a reasonable starting range for a 3.3 V GPIO LED circuit; check the LED forward voltage and keep GPIO current within the board and MCU limits.
- Connect the Nucleo GND to the circuit GND.

## Original code

The following is the code as supplied, preserved without changing it:

```c
#include <stm32f4xx.h>

void delay(void){
    int i,j;
    for(i=0; i<=1000; i++){
        for(j=0; j<=1000; j++);
    }
}

int main(){
    RCC->AHB1ENR |= (1U<<0);
    GPIOA->MODER &= ~(3U<<18); //EN GPIO PA9
    GPIOA->MODER |= (1U<<18);

    while(1){
        GPIOA->ODR &= ~(1U<<9); //gpio PA9
        delay();
        GPIOA->ODR |= (1U<<9);
        delay();
    }
}
```

## How the code works

1. `#include <stm32f4xx.h>` provides CMSIS device definitions such as `RCC`, `GPIOA`, and their registers.
2. `RCC->AHB1ENR |= (1U << 0);` enables the GPIOA peripheral clock. Bit 0 is GPIOAEN.
3. Each GPIO pin uses two bits in `MODER`. PA9 uses bits 19:18 because 9 × 2 = 18.
4. `GPIOA->MODER &= ~(3U << 18);` clears both PA9 mode bits.
5. `GPIOA->MODER |= (1U << 18);` sets those bits to `01`, which selects general-purpose output mode.
6. `GPIOA->ODR &= ~(1U << 9);` writes a LOW level to PA9.
7. `GPIOA->ODR |= (1U << 9);` writes a HIGH level to PA9.
8. The two delay calls keep each output state for a period determined by the loop and the generated machine code.

## Register summary

| Register | Purpose in this project |
|---|---|
| `RCC->AHB1ENR` | Enables the GPIOA clock |
| `GPIOA->MODER` | Configures PA9 as output |
| `GPIOA->ODR` | Drives PA9 LOW or HIGH |

## Important code review

> [!warning] The original delay loop can be optimized away
> The loop counters in the supplied code are ordinary `int` variables, and the loop body has no observable side effect. With compiler optimization enabled, the compiler is allowed to remove the empty loops. The LED may then switch much faster than expected.

A minimal improvement is to make the counters volatile:

```c
void delay(void)
{
    volatile int i, j;

    for (i = 0; i <= 1000; i++)
    {
        for (j = 0; j <= 1000; j++)
        {
            /* Deliberately empty delay loop */
        }
    }
}
```

This prevents the compiler from simply deleting the counter accesses, but it does **not** create an accurate time delay. The duration still depends on the CPU clock, compiler, optimization level, and instruction execution. For accurate timing, use a hardware timer or SysTick.

> [!note] ODR access
> The `ODR |=` and `ODR &= ~` operations are read-modify-write operations. They are adequate for this simple single-owner exercise. For atomic set/reset operations, STM32 GPIO provides `BSRR`.

## Learning checklist

- [ ] Enable the GPIO port clock.
- [ ] Explain why PA9 uses MODER bits 19:18.
- [ ] Explain why `01` selects output mode.
- [ ] Explain the difference between `ODR` and `IDR`.
- [ ] Observe PA9 switching between LOW and HIGH with a logic analyzer or oscilloscope.
- [ ] Explain why an empty software loop is not a reliable timer.

## Key takeaways

- GPIO must be clock-enabled before configuring its registers.
- PA9 is configured by clearing its two MODER bits and setting the low bit.
- ODR controls the output level.
- The Nucleo-F411RE onboard LED is on PA5; this project uses PA9 and therefore needs an external LED circuit.
- A software delay loop is not a calibrated time source.

## Related notes

- [[04 - STM32 - Bare-Metal GPIO]]
- [[03 - STM32 - GPIO Architecture and Registers]]
- [[02 - STM32 - Clock, SysTick and Timers]]
- [[02 - Button Debounce LED]]
