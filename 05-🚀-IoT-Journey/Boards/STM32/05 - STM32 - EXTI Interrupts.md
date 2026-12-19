---
title: "05 - STM32 - EXTI Interrupts"
aliases: ["STM32 - EXTI Interrupts"]
type: project
tags: [embedded, stm32, stm32f4, stm32f1, cortex-m4, exti, interrupt, nvic, syscfg, cmsis, hal]
board: "STM32F411RE Nucleo"
source: "STM32/Github/Code/CMSIS_init_testing, STM32/HAL_Bluepill/EXIT"
status: done
created: 2026-11-03
difficulty: advanced
date: 2026-11-05
cssclasses: [lab-note, project-note]
---

# STM32 - EXTI Interrupts

> [!abstract] Summary
> Two programs that make a button run code without polling it. The first sets up EXTI by hand with CMSIS registers on PC13, the second lets CubeMX do it with HAL on PB10.
> What I learn: a pin is a pin, but an interrupt is a line through SYSCFG, EXTI and the NVIC, and each part must be switched on in the right order.

## Hardware and wiring

| Project | Input | Output | Board |
|---|---|---|---|
| `CMSIS_init_testing` | PC13, **falling edge**, pull-up inside the chip | PA5 (toggles in `main`), PA6 (blinks in the ISR) | Nucleo-F411RE |
| `HAL_Bluepill/EXIT` | PB10, **rising edge**, pull-down | PB11, push-pull, low at start | Blue Pill STM32F103C8 |

![[Attachments/stm32_pinout.png]]

**How it works**, in plain words:

1. A pin cannot raise an interrupt by itself. It first has to be **connected** to an EXTI line. `SYSCFG->EXTICR` does that job: one 4-bit field per line.
2. The EXTI block has one line per pin number, 0 to 15, and a few extra ones (16 to 22) for PVD, RTC, USB and so on. Line 13 listens to **any** port's pin 13, because the port is chosen in SYSCFG, not in EXTI.
3. `EXTI->IMR` unmasks the line, so the line is allowed to reach the NVIC. `EXTI->FTSR` and `EXTI->RTSR` choose the falling and/or rising edge.
4. The NVIC is the interrupt controller of the core. It has to be told the **priority** and that the line is **enabled**. Then the CPU can jump to the handler.
5. In the handler, the code must **write 1 into `EXTI->PR`** for its line. The pending bit clears itself when written 1, and writing 1 only clears that one line. Forget it and the handler runs again for ever.

```mermaid
flowchart LR
    PIN["PC13 pin level"] --> EDGE{"Edge detect<br/>FTSR bit 13"}
    EDGE -->|"falling edge"| PEND["EXTI->PR bit 13 = 1"]
    PEND --> MASK{"IMR bit 13"}
    MASK -->|"unmasked"| NVIC["NVIC<br/>EXTI15_10_IRQn"]
    NVIC -->|"priority 2"| CPU["CPU jumps to<br/>EXTI15_10_IRQHandler"]
    CPU --> CLEAR["write 1 to PR<br/>(clears the bit)"]
    CLEAR --> WORK["blink PA6"]
    WORK --> RET["return to main"]
```

## `Github/Code/CMSIS_init_testing` - PC13 falling edge, by hand

`Embedded/STM32/Github/Code/CMSIS_init_testing/Core/Src/main.c`

The project is CMSIS only, so `stm32f411xe.h` gives the register names but no HAL functions.

```c
void Delay_ms(uint32_t ms)
{
    for(uint32_t i = 0; i < (ms * 16000); i++)
    {
        __NOP();
    }
}
void EXIT_INIT(void){
    RCC->AHB1ENR |= RCC_AHB1ENR_GPIOCEN; //CLOCK FOR GPIOC
    RCC->APB2ENR |= RCC_APB2ENR_SYSCFGEN; //EN SYSCFG

    //EXIT SET-UP ON PC13
    GPIOC->MODER &=~ (3U <<(13 * 2)); //INPUT SET
    GPIOC->PUPDR &=~(3U<<(13* 2));  //PULL UP
    GPIOC->PUPDR |=(1u<<(13* 2));

    //SYSCFG CONFIG
   SYSCFG->EXTICR[3] &=~(0xF<<4);
   SYSCFG->EXTICR[3] |= (0X2<<4);
   //EN INT
   EXTI->IMR |=(1<<13);
   //FTSR SET
   EXTI->RTSR &=~(1u<<13);
   EXTI->FTSR |=(1u<<13);
   EXTI->PR = (1U << 13);

   NVIC_SetPriority(EXTI15_10_IRQn,2);
   NVIC_EnableIRQ(EXTI15_10_IRQn);
}
void gpio(){
	RCC->AHB1ENR |= RCC_AHB1ENR_GPIOAEN; //CLOCK FOR GPIOA
    /* PA5 -> Output */
    GPIOA->MODER &= ~(3U << (5 * 2));
    GPIOA->MODER |=  (1U << (5 * 2));
    GPIOA->MODER &= ~(3U << (6 * 2));
    GPIOA->MODER |=  (1U << (6 * 2));
}

int main(void)
{
	EXIT_INIT();
	gpio();

    while (1)
    {
        GPIOA->ODR ^= (1U << 5);
        Delay_ms(100);
    }
}

void EXTI15_10_IRQHandler(void){
	if(EXTI->PR & (1U<<13)){
		EXTI->PR=(1U<<13);
		GPIOA->ODR &=~(1U<<5);
		for(uint8_t i=0;i<10;i++){
		GPIOA->ODR ^=(1U<<6);
		Delay_ms(70);  }
		GPIOA->ODR &=~ (1U<<6);
		Delay_ms(20);
	}
}
```

**How it works**

1. `RCC->AHB1ENR |= RCC_AHB1ENR_GPIOCEN;` switches on the GPIO C clock. `RCC->APB2ENR |= RCC_APB2ENR_SYSCFGEN;` switches on SYSCFG, which lives on APB2 and sits between the pin and the EXTI line.
2. `MODER &= ~(3 << 26)` makes PC13 an input. `PUPDR` is cleared, then bit 26 is set, which is the **pull-up** code `01` for pin 13.
3. `SYSCFG->EXTICR[3]` holds pins 12 to 15, four bits each. PC13 is field 1, at bits 7:4. The clear makes it `0000`, the set puts `0x2`, the code for port C. (Port A is 0, port B is 1, port C is 2.)
4. `EXTI->IMR |= (1 << 13)` unmasks line 13, so the line is no longer ignored.
5. `RTSR` bit 13 is cleared and `FTSR` bit 13 is set, so only a **falling edge** triggers. With a pull-up, that falling edge is the button press.
6. `EXTI->PR = (1U << 13);` clears any pending bit left from reset. Because `PR` is write-1-to-clear, writing 1 clears it, and writing 0 leaves it alone. This is why `|=` would be wrong here: it reads the set bits and writes them back, which clears nothing.
7. `NVIC_SetPriority(EXTI15_10_IRQn, 2)` gives priority 2, and `NVIC_EnableIRQ` lets the NVIC listen. Lines 10 to 15 share one vector, `EXTI15_10_IRQHandler`.
8. `main()` toggles PA5 every 100 ms. The `__NOP()` intrinsic emits a no-operation instruction, but loop overhead and clock configuration make this a poor calibrated delay.
9. On the press the CPU leaves `main`; the handler turns PA5 off and toggles PA6 ten times, with 70 ms after each toggle. That is five full on/off cycles if the starting level is low, followed by a forced low level.

> [!warning] The handler is slow
> The loop toggles PA6 ten times and delays 70 ms after each toggle: about 700 ms, not 1.4 s. It then drives PA6 low and delays another 20 ms, so the handler blocks for at least about 720 ms with the stated timing assumption. A toggle is half of a full on/off blink cycle.
> An ISR should do a small job and return. Here the small job is "note the press", for example `pressed = 1;` and then `main()` does the `for` loop.
> `Delay_ms(70)` is a software loop, not a calibrated timer delay. Its duration depends on the clock, compiler, and generated instructions. The final `Delay_ms(20)` also blocks the ISR for an additional delay.

> [!bug] No debounce, and the ISR blocks for hundreds of milliseconds
> A mechanical press can bounce for several milliseconds, so one press may trigger multiple edges. While this handler runs, main cannot proceed and lower-priority work is delayed.
> Fix: have the handler clear the pending bit, record the event or timestamp, and return. Debounce in the main loop or a timer using the pin level and elapsed time. A capacitor or Schmitt-trigger circuit can also be used when designed for the pin's input limits and the switch's RC behavior; 100 nF is not a universal debounce value.

## `STM32/HAL_Bluepill/EXIT` - PB10 rising edge, CubeMX and HAL

The `.ioc` file has `PB10.Signal=GPXTI10` with `GPIO_PULLDOWN` and `PB11` as a plain output. CubeMX writes the setup into `Core/Src/main.c`:

```c
  /*Configure GPIO pin : PB10 */
  GPIO_InitStruct.Pin = GPIO_PIN_10;
  GPIO_InitStruct.Mode = GPIO_MODE_IT_RISING;
  GPIO_InitStruct.Pull = GPIO_PULLDOWN;
  HAL_GPIO_Init(GPIOB, &GPIO_InitStruct);

  /*Configure GPIO pin : PB11 */
  GPIO_InitStruct.Pin = GPIO_PIN_11;
  GPIO_InitStruct.Mode = GPIO_MODE_OUTPUT_PP;
  GPIO_InitStruct.Pull = GPIO_NOPULL;
  GPIO_InitStruct.Speed = GPIO_SPEED_FREQ_LOW;
  HAL_GPIO_Init(GPIOB, &GPIO_InitStruct);

  /* EXTI interrupt init*/
  HAL_NVIC_SetPriority(EXTI15_10_IRQn, 0, 0);
  HAL_NVIC_EnableIRQ(EXTI15_10_IRQn);
```

Two empty user blocks in `Core/Src/main.c`:

```c
  /* USER CODE BEGIN 2 */

  /* USER CODE END 2 */
```

```c
  while (1)
  {
    /* USER CODE END WHILE */

    /* USER CODE BEGIN 3 */
  }
  /* USER CODE END 3 */
```

And this is the whole interrupt handler in `Core/Src/stm32f1xx_it.c`:

```c
void EXTI15_10_IRQHandler(void)
{
  /* USER CODE BEGIN EXTI15_10_IRQn 0 */

  /* USER CODE END EXTI15_10_IRQn 0 */
  HAL_GPIO_EXTI_IRQHandler(GPIO_PIN_10);
  /* USER CODE BEGIN EXTI15_10_IRQn 1 */

  /* USER CODE END EXTI15_10_IRQn 1 */
}
```

**How it works**

1. `HAL_GPIO_Init` with `GPIO_MODE_IT_RISING` sets the pin to input with a pull-down, sets the rising trigger in `EXTI->RTSR`, unmasks the line in `EXTI->IMR` and enables the IRQ in the NVIC.
2. `HAL_GPIO_EXTI_IRQHandler(GPIO_PIN_10)` checks that bit 10 of `EXTI->PR` is set. If it is, it clears it, checks the line and calls `HAL_GPIO_EXTI_Callback(10)`.
3. `HAL_GPIO_EXTI_Callback` is a **weak** function in `stm32f1xx_hal_gpio.c`: an empty body with `__weak`. The project has no strong version.

> [!bug] The callback is never written, so the press does nothing
> The chain runs correctly: the edge arrives, the IRQ is entered, the pending bit is cleared, and `HAL_GPIO_EXTI_Callback` is called. The function is empty, so it returns. PB11 never changes.
> Fix: add your own body somewhere in `main.c` or a new `.c` file and it replaces the weak one:
> ```c
> void HAL_GPIO_EXTI_Callback(uint16_t GPIO_Pin)
> {
>     if (GPIO_Pin == GPIO_PIN_10)
>         HAL_GPIO_TogglePin(GPIOB, GPIO_PIN_11);
> }
> ```
> Then check inside the callback **which pin** came in, because lines 10 to 15 share this one callback.

> [!warning] Rising edge on a pull-down: the pin only sees the press, not the release
> With `GPIO_PULLDOWN` the pin sits at 0. A press to 3V3 gives the rising edge and the callback runs. Releasing the button gives a falling edge, and this setup does not look at it at all.
> Also, if the button already pulls to 3V3, the internal pull-down fights it slightly. Both are around 40 k, so either one wins the level but the current is doubled. If the board already has a pull-up, choose `GPIO_MODE_IT_FALLING` and `GPIO_PULLUP` instead.

> [!bug] The project folder is called `EXIT`
> `EXIT` and `EXTI` differ in one letter. The IRQ name has nothing to do with the folder name, and the compiler never sees the folder name. Rename it to `EXTI` before the same mistake appears in a `#include`.

## What I learned

- I learned that an interrupt needs three switches on in order: the port clock, the SYSCFG clock, and the EXTI line mask.
- I learned that `EXTICR[3]` bits 7:4 pick the port for pin 13, and `0x2` is port C.
- I learned that `IMR` is "let the line through" and `RTSR`/`FTSR` is "which edge counts".
- I learned that `PR` is write-1-to-clear, so the handler writes 1 into the bit, never `0`.
- I learned that a long job inside an ISR stops everything else for as long as it runs.
- I learned that a `__NOP()` loop delay does not know the clock frequency.
- I learned that HAL's `HAL_GPIO_EXTI_Callback` does nothing until I write it, and that the weak function is easy to overlook.

## Same idea on other boards

- [[Pico - GPIO, Buttons and Interrupts]]
- [[8051 - Buttons and Logic Gates]]
- [[PIC - Timers, Interrupts and PWM]]
- [[LPC2148 - Overview]]
- [[ESP32 - Overview and Projects]]

## Key Takeaways

- Two programs that make a button run code without polling it.
- The first sets up EXTI by hand with CMSIS registers on PC13, the second lets CubeMX do it with HAL on PB10.
- What I learn: a pin is a pin, but an interrupt is a line through SYSCFG, EXTI and the NVIC, and each part must be switched on in the right order.

> [!question] Self-test
> 1. Explain **`Github/Code/CMSIS_init_testing` - PC13 falling edge, by hand** in your own words.
> 2. What goes wrong on an MCU when **`STM32/HAL_Bluepill/EXIT` - PB10 rising edge, CubeMX and HAL** is handled carelessly?
> 3. Give one embedded example of **What I learned**.
> 4. How would you test **Same idea on other boards** on the bench?

## Related

- [[Interrupts and ISRs]]
- [[GPIO]]
- [[Clock System]]
- [[Memory-Mapped IO]]
- [[Writing a Peripheral Driver]]
- [[HAL vs LL vs Bare-Metal]]
- [[STM32 - Overview]], [[STM32 - Bare-Metal GPIO]], [[STM32 - Clock, SysTick and Timers]]
- [[0.Embedded C Index]], [[00 - IoT Journey Index]], [[Same Task on Every Board]]
