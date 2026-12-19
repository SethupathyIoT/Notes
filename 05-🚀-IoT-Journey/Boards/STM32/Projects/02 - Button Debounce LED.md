---
title: "02 - Button Debounce LED"
aliases: ["STM32 Project 02 - Button Debounce LED"]
type: project
tags: [embedded, stm32, stm32f411re, gpio, bare-metal, cmsis, button, debounce, led, project]
board: "STM32F411RE Nucleo"
status: learning
difficulty: beginner
cssclasses: [lab-note, project-note]
---

# 02 - Button Debounce LED

> [!abstract] Objective
> Read a push-button on PA8 and toggle an LED connected to PA9 once per press. Use an internal Pull-Down and software debounce, without HAL.

## Hardware and wiring

| Signal | STM32 pin | Configuration |
|---|---|---|
| Push-button | PA8 | Input with internal Pull-Down |
| External LED | PA9 | General-purpose output |

- Connect one button terminal to 3.3 V and the other terminal to PA8.
- The internal Pull-Down holds PA8 LOW while the button is not pressed.
- When pressed, the button connects PA8 to 3.3 V, so PA8 reads HIGH.
- Connect PA9 to a current-limiting resistor, then to the LED anode. Connect the LED cathode to GND.
- Connect the Nucleo GND to the circuit GND.
- The onboard LD2 LED is on PA5, so PA9 requires an external LED if you want to see the output directly.

## Original code

The following is the code as supplied, preserved without changing it:

```c
#include <stm32f4xx.h>

void delay(void){
    int volatile i,j;
    for(i=0; i<=500; i++){
        for(j=0; j<=500; j++);
    }
}

int main(){
    RCC->AHB1ENR |=(1<<0);
    GPIOA->MODER &=~(3<<16); //BUTTON SET IN
    GPIOA->MODER &=~(3<<18); //LED PORT CLE
    GPIOA->MODER |=(1<<18); //LED SET OUT
    GPIOA->PUPDR &=~(3<<16);
    GPIOA->PUPDR |= (2<<16); //PULL DOWN SET

    while(1){
        if((GPIOA->IDR & (1<<8))!=0){
            delay();

            if((GPIOA->IDR & (1<<8))!=0){
                GPIOA->ODR ^=(1<<9);

                while((GPIOA->IDR & (1<<8))!=0);
                delay();
            }
        }
    }
}
```

## GPIO configuration explained

### 1. Enable GPIOA clock

`RCC->AHB1ENR |= (1U << 0);` enables the GPIOA clock.

### 2. Configure PA8 as input

- PA8 uses MODER bits 17:16.
- `GPIOA->MODER &= ~(3U << 16);` clears both bits.
- The resulting mode is `00`, which means input.

### 3. Configure PA9 as output

- PA9 uses MODER bits 19:18.
- `GPIOA->MODER &= ~(3U << 18);` clears both bits.
- `GPIOA->MODER |= (1U << 18);` sets the mode to `01`, which means output.

### 4. Configure PA8 Pull-Down

- PA8 uses PUPDR bits 17:16.
- First, `GPIOA->PUPDR &= ~(3U << 16);` clears the two configuration bits.
- Then, `GPIOA->PUPDR |= (2U << 16);` writes `10`, which selects Pull-Down.

## Button logic

1. `GPIOA->IDR & (1U << 8)` reads PA8's input bit.
2. If the result is nonzero, the button input is HIGH.
3. The first `delay()` allows the initial mechanical contact bounce to settle.
4. The second PA8 read checks whether the button is still pressed.
5. If it is still HIGH, `GPIOA->ODR ^= (1U << 9);` toggles the LED output.
6. The `while` loop waits until PA8 becomes LOW, meaning the button has been released.
7. The final delay allows the release transition to settle before the program checks for another press.

> [!important] Why the second read matters
> A mechanical switch can rapidly alternate between HIGH and LOW for a short time during a press. The second read after the delay checks that the input is still HIGH before accepting the press. Waiting for release prevents a held button from toggling the LED repeatedly.

## Register summary

| Register | Purpose |
|---|---|
| `RCC->AHB1ENR` | Enables GPIOA clock |
| `GPIOA->MODER` | Configures PA8 as input and PA9 as output |
| `GPIOA->PUPDR` | Enables the internal Pull-Down on PA8 |
| `GPIOA->IDR` | Reads the button input on PA8 |
| `GPIOA->ODR` | Toggles the LED output on PA9 |

## Important details and review

> [!tip] IDR versus ODR
> PA8 is an input, so read it through `IDR`. PA9 is an output, so control it through `ODR`. The wait-for-release loop must keep reading `IDR`, not `ODR`.

> [!note] The masked value is not necessarily 1
> `GPIOA->IDR & (1U << 8)` returns either zero or the bit mask `0x100`. It does not return the integer 1 when PA8 is HIGH. Therefore, checking `!= 0` is the correct test.

> [!warning] Delay is approximate
> The counters are volatile, which helps prevent the compiler from removing the empty loop. However, this is still not a calibrated millisecond delay. Its duration depends on the clock, compiler, optimization settings, and generated instructions. Use a timer or SysTick when an accurate debounce interval is required.

> [!note] Pull-Down wiring
> With the internal Pull-Down enabled, the button should connect PA8 to 3.3 V when pressed. Do not connect the button between PA8 and GND for this wiring arrangement; that would not produce the expected HIGH-on-press behavior.

## Learning checklist

- [ ] Explain why PA8 is configured as input.
- [ ] Explain why PA9 is configured as output.
- [ ] Explain the PUPDR value `10` for Pull-Down.
- [ ] Explain why PA8 is read from IDR.
- [ ] Explain why PA9 is toggled through ODR.
- [ ] Explain the purpose of the first delay and the second input check.
- [ ] Explain why the code waits for button release.
- [ ] Test one short press and one long press. Each press should cause only one toggle.

## Key takeaways

- A Pull-Down gives the input a defined LOW level when the button is open.
- Pressing the button connects PA8 to 3.3 V, producing HIGH.
- Debouncing checks that the input remains active after a short delay.
- Waiting for release prevents repeated toggles while the button is held.
- IDR reads input pins; ODR controls output pins.

## Related notes

- [[01 - LED Blink]]
- [[04 - STM32 - Bare-Metal GPIO]]
- [[03 - STM32 - GPIO Architecture and Registers]]
- [[05 - STM32 - EXTI Interrupts]]
- [[02 - STM32 - Clock, SysTick and Timers]]
