---
title: "04 - STM32 - Bare-Metal GPIO"
aliases: ["STM32 - Bare-Metal GPIO"]
type: project
tags: [embedded, stm32, stm32f4, cortex-m4, gpio, bare-metal, cmsis, nucleo, hal]
board: "STM32F411RE Nucleo"
source: "Embedded/STM32/Github/Code, Embedded/STM32/code/Cube_IDE/STM32"
status: done
created: 2026-11-03
difficulty: advanced
date: 2026-11-05
cssclasses: [lab-note, project-note]
---

# STM32 - Bare-Metal GPIO

> [!abstract] Summary
> Turn an LED on with registers, not with `HAL_GPIO_WritePin`. Enable the clock, set the mode, write the bit.
> The first programs do that by hand, the later ones use the CMSIS names from `stm32f4xx.h`. An 8-bit parallel LCD driver is in here too, because it uses the same register style.

## Hardware and wiring

| Board | LED | Button / input | Notes |
|---|---|---|---|
| Nucleo-F411RE | LD2 on **PA5** | B1 on **PC13** (pulled up, reads 0 when pressed) | the board I used most |
| Blue Pill STM32F103C8 | on-board LED on **PC13** | - | active low: 0 lights the LED |
| LCD 16x2 | PA/PB/PC pins, see below | - | 8-bit parallel, HD44780 |

| LCD16x2 signal | Port pin |
|---|---|
| D0-D7 | PB0-PB7 |
| RS | PC0 |
| EN | PC1 |

![[Attachments/pull_up_pull_down.png]]

**How it works**, in plain words:

1. A pin does nothing until its **port clock** is on. `RCC->AHB1ENR` has one bit per GPIO port. Bit 0 is GPIOA, bit 1 GPIOB, bit 2 GPIOC.
2. The pin has four modes: input `00`, output `01`, alternate function `10`, analog `11`. Two **MODER** bits per pin, so pin 5 uses bits 11:10, that is the mask `3 << 10`.
3. An output pin writes with **ODR** (one bit per pin) or **BSRR** (one 32-bit write for on and off).
4. An input pin reads **IDR**.
5. `RCC->AHB1ENR |= (1 << 0)` is GPIOA, `(1 << 2)` is GPIOC.

| Register       | What it does in my code                 | Type of access                    |
| -------------- | --------------------------------------- | --------------------------------- |
| `RCC->AHB1ENR` | turns the port clock on                 | read, OR a bit, write             |
| `GPIOA->MODER` | `00` in, `01` out, `10` AF, `11` analog | read-modify-write, 2 bits per pin |
| `GPIOA->ODR`   | writes one pin                          | read-modify-write                 |
| `GPIOA->BSRR`  | low 16 bits set, high 16 bits reset     | **write only**, one store         |
| `GPIOA->IDR`   | reads the pin level                     | read only                         |

> [!warning] The board facts differ per board
> - Nucleo-F411RE: `LD2` is on PA5 and `B1` on PC13. PC13 is a **wake-up pin** with a weaker driver and a slower slew.
> - Blue Pill (F103C8): the on-board LED is on PC13, **active low**. `GPIO_ResetBits` lights it.
> The same code on the other board lights another pin.
> The LEDs and buttons here are the board's own, so no breadboard wiring is needed.

> [!tip] Enable the clock first
> `RCC->AHB1ENR |= (1 << 0);` must come before the first `MODER` write Density. Write `MODER` with the clock off and the write is dropped, then the pin keeps its reset value. The common symptom is "the pin always reads 0".
> A read-back of `AHB1ENR` after the write makes the compiler finish the clock write before the next line, because constants hold on the reference above.

## Task 1: LED blink with raw registers

`Embedded/STM32/Github/Code/LED_Blink/Core/Src/main.c` (a CubeMX project; the owner's code is the whole `main.c`)

```c
int main(){
	RCC->AHB1ENR |=(1<<0);

	GPIOA->MODER &=~(3<<10);
	GPIOA->MODER |=(1<<10);

	while(1){
	GPIOA->BSRR=(1<<5);
	delay();
	GPIOA->BSRR=(1<<(5+16));
	delay();
	}
```

**How it works**

1. `RCC->AHB1ENR |= (1 << 0);` sets bit 0, the GPIOA clock.
2. `GPIOA->MODER &= ~(3 << 10);` clears both mode bits of pin 5 (bits 11 and 10) and keeps the other 30 bits.
3. `GPIOA->MODER |= (1 << 10);` sets `01` on those two bits: general purpose output.
4. `GPIOA->BSRR = (1 << 5);` puts 1 on pin 5 in **one** 32-bit write. The low half of BSRR sets pins.
5. `GPIOA->BSRR = (1 << (5 + 16));` is bit 21 in the high half: it resets pin 5.
6. `Delay()` is a plain loop, it is not timed against the clock, so the period changes with the optimisation level.

No HAL, no `GPIO_InitTypeDef`, no `__HAL_RCC_GPIOA_CLK_ENABLE()`. That is the point of this first program.

## Task 2: the same program in `linux/main.c`

`Embedded/STM32/Github/Code/linux/main.c` is the same file. `linux/` is not a Linux program. It looks like a folder where I kept a copy while learning, and the copy stayed there.

## Task 3: `driver_CMSIS` - the same thing with CMSIS names

`Embedded/STM32/Github/Code/driver_CMSIS/Core/Src/main.c`

```c
int main(void)
{
    /* Enable GPIOA clock */
    RCC->AHB1ENR |= RCC_AHB1ENR_GPIOAEN;

    GPIOA->MODER &= ~(3U << (5 * 2));
    GPIOA->MODER |=  (1U << (5 * 2));

    while (1)
    {
        GPIOA->ODR |= (1U << 5);
        delay();

        /* LED OFF */
        GPIOA->ODR &= ~(1U << 5);
        delay();
    }
}
```

**What changed from Task 1**

| Task 1 | Task 3 | Why |
|---|---|---|
| `1 << 0` | `RCC_AHB1ENR_GPIOAEN` | the header names the clock bit |
| `3 << 10` | `3U << (5 * 2)` | the shift is the pin number times two |
| `1 << 5` / `1 << 21` | `1U << 5` / `&= ~(1U << 5)` | `ODR` is a read-modify-write, not BSRR |
| literal 5 | `(5 * 2)` | pin 5 is written once per line |

`1U` (unsigned 1) is used so a left shift never touches the sign bit of a signed `int`. On a 32-bit machine `1 << 31` is undefined behavior: it sets the sign bit.

> [!tip] `ODR ^=` is not a safe blink on newer cores
> `GPIOA->ODR |= (1 << 5)` is three steps: read `ODR`, OR, write back. The other pins are preserved, so it is not the bug here.
> The bug that matters is a shared register. `BSRR` is one store and nothing else, so an LED toggle write cannot lose a write to another pin. Inside an interrupt, `ODR |= ...` can lose one. See [[Race Conditions and Critical Sections]].

## Task 4: `Button_interface` - button toggles the LED

`Embedded/STM32/Github/Code/Button_interface/Core/Src/main.c`

```c
int main(void)
{
    RCC->AHB1ENR |= (1 << 0);      // Enable GPIOA clock

    // PA5 -> Output
    GPIOA->MODER &= ~(3 << 10);
    GPIOA->MODER |=  (1 << 10);

    // PA6 -> Input
    GPIOA->MODER &= ~(3 << 12);

    GPIOA->BSRR = (1 << 21);

    while (1)
    {
        if (!(GPIOA->IDR & (1 << 6)))
        {
        	while(!(GPIOA->IDR & (1 << 6)));
            LED=!LED;
        }
        if(LED){
        	GPIOA->BSRR = (1 << 21);   // LED OFF
        }
        else
        {
            GPIOA->BSRR = (1 << 5);    // LED ON
        }
    }
}
```

**How it works**

1. Pin 5 is an output: mode bits `01`. Pin 6 is an input: mode bits `00`, so the clear is enough and no set is written.
2. `GPIOA->IDR & (1 << 6)` tests bit 6. `!(x)` turns "1" into "true".
3. The `while` with the semicolon is a **wait for release**: it spins while the button is still pressed, so this program has an edge-trigger that waits.
4. When the button is released the LED goes off, and while it is held the LED stays on. This is a level display, not a toggle, because the brightness follows the finger.

> [!bug] The LED brightness is the button, not a press
> Read the loop: pressed -> LED **off**, not pressed -> LED **on**. The LED is inverted, and the `while` only matters while it is pressed.
> That may be the Proteus button wiring (a pull-down on PA6, so the pin reads 1 when pressed). The code and the picture still disagree about which level means "pressed".
> Fix: put the `BSRR = (1 << 5)` inside the release wait and set the LED in the `if`:
> ```c
> if (!(GPIOA->IDR & (1 << 6)))       /* pressed */
> {
>     GPIOA->BSRR = (1 << 5);        /* LED on while held */
>     while (!(GPIOA->IDR & (1 << 6)));
>     GPIOA->BSRR = (1 << (5 + 16)); /* LED off on release */
> }
> ```

> [!bug] No debounce
> The release wait only sees the level at the end of the loop. A bouncing release passes through the loop several times, so the LED flickers on a real board. In Proteus the button does not bounce, so the flicker never shows.
> Fix: `Delay(); if (!(IDR & ...)) { ... }`, one more read after the wait.

## Task 5: `Cube_IDE/STM32/Led_Blink` - the same, CubeMX made

`Embedded/STM32/code/Cube_IDE/STM32/Led_Blink/Core/Src/main.c` is a CubeMX project folder (`Led_Blink.ioc`, `Core/`, `Drivers/`). Its `main.c` here is short: a plain `main` with no `/* USER CODE */` markers and no `HAL_Init`, so the file was replaced or trimmed after the project was made. The GPIO code is the same as Task 1, only the delay function is `void delay(void)` and the comments are there.

The parts I typed:

```c
#include "stm32f411xe.h"

void delay(void){
    for(volatile int i = 0; i < 500000; i++);
}

int main(void){
    RCC->AHB1ENR |= (1<<0);   // enable clock for GPIOA

    GPIOA->MODER &= ~(3<<10); // clear PA5 mode bits
    GPIOA->MODER |=  (1<<10); // set PA5 as output

    while(1){
        GPIOA->BSRR = (1<<5);        // set PA5 high
        delay();
        GPIOA->BSRR = (1<<(5+16));  // reset PA5 low
        delay();
    }
}
```

The lesson is the ordering: the CubeMX code runs first, and my code goes in the blocks that the tool keeps. `HAL_Init()` and `SystemClock_Config()` have already started the clocks by then, which is why `RCC->AHB1ENR` is already there when I reach it.

## Task 6: `Button_with_led` - the Blue Pill LED

Path: `Embedded/STM32/code/Cube_IDE/STM32/Button_with_led/`

The LED here is **PC13** on the Blue Pill, and it is **active low**. A pin write of 0 lights it, a write of 1 turns it off. This is one place where the Nucleo and the Blue Pill differ, and the difference is in the schematic, not in the code.

The clock bit for port C is bit 2 of `AHB1ENR`: `RCC->AHB1ENR |= (1 << 2);`, and the mode bits for pin 13 are `13 * 2 = 26`.

| Board | LED pin | Clock bit | Party Active |
|---|---|---|---|
| Nucleo-F411RE | PA5 | `1 << 0` | high |
| Blue Pill | PC13 | `1 << 2` | low |

## Task 7: `IDR_senosr` - a digital sensor reads on PA0

Path: `Embedded/STM32/code/Cube_IDE/STM32/IDR_senosr/`

The folder name says `IDR`, which is the right register name for reading an input. The sensor is a plain digital line on **PA0**, so the code reads `IDR` bit 0, no ADC and no analog mode.

```c
last = GPIOA->IDR & (1 << 0);
while (1)
{
    if ((GPIOA->IDR & (1 << 0)) != last)
    {
        /* ... */
    }
}
```

> [!bug] `last` never changes
> Comparing the new value with an old one is the right idea for "did it change?". It fails if nobody stores the new value.
> Here `last` is set once before the loop and never written again inside it. So after the first change the test stays true for every other loop pass and prints once per loop, millions of times per second.
> Fix:
> ```c
> unsigned char now = (GPIOA->IDR & (1 << 0)) ? 1 : 0;
> if (now != last)
> {
>     last = now;           /* remember the new level */
>     /* print / count here   */
> }
> ```
> Use `!!` before the bit, so the value is 0 or 1 and not a mask.

## Task 8: `LCD_16X2` - an 8-bit parallel LCD

Path: `Embedded/STM32/Github/Code/LCD_16X2/Core/Src/main.c`

| Signal | Pin | Mode |
|---|---|---|
| LCD D0-D7 | PB0-PB7 | output |
| RS | PC0 | output |
| EN | PC1 | output |

**How it works**

1. Port B drives the data byte, port C drives RS and ENgrams. One `GPIOB->ODR = byte;` sends all 8 data bits at once.
2. RS high for a character, low for a command.
3. EN high, an empty-loop delay, EN low: that falling edge takes the byte.
4. The rest is the HD44780 command list (function set, display on, clear, entry mode, line address), the same list as on the 8051 and the PIC.

> [!warning] Two pins, one board
> The Nucleo's TX pin (PA2) and the ST-LINK are on different pins, so copying a flash takes USART pins out of the picture. That makes PB0-PB7 and PC0/PC1 the simplest choice on a Nucleo-F411RE.
> On the Blue Pill PC0-PC15 are not all brought out, so PB0-PB7 + PC0/PC1 would need a different header.

## Register cheat sheet

| Purpose | Register | Write |
|---|---|---|
| clock for GPIOA / B / C | `RCC->AHB1ENR` | `1<<0` / `1<<1` / `1<<2` |
| pin N to output | `GPIOx->MODER` | `&= ~(3 << (N*2))` then `|= (1 << (N*2))` |
| pin to input | `MODER` | `&= ~(3 << (N*2))` is enough (00) |
| pin to alternate function | `MODER` | `= 0b10` — `|= (2 << (N*2))` |
| pin to analog | `MODER` | `= 0b11` — `|= (3 << (N*2))` |
| which alternate function | `GPIOx->AFR[0 or 1]` | 4 bits per pin |
| set one pin, atomic | `GPIOx->BSRR` | `= (1 << N)` |
| reset one pin, atomic | `GPIOx->BSRR` | `= (1 << (N + 16))` |
| toggle one pin only | `GPIOx->ODR` | `^= (1 << N)` |
| write a whole port | `GPIOx->ODR` | `= 0xNN` |
| read a whole port | `GPIOx->IDR` | `& mask` |

## Issues found

> [!bug] `linux/main.c` is not a Linux program
> The folder name misleads. It is a copy of the LED blink, and the same for `Github/STM32/*` which copies `Cube_IDE/STM32/*`, and for `S/STM32/Led`, `Use_me` and `GPIO_DRIVER`: six places for one blink.
> Fix: keep one folder per idea, or a `README` in each copy folder that says "copy of LED_Blink for X".

> [!bug] `Button_with_led` uses a 180 MHz setting on a 72 MHz board label
> The Blue Pill project is an F103, but the PLL code in its `SystemClock_Config` is from the F446 template (F446RE is the 180 MHz Nucleo). It compiles in the F446 project and not in the F103 one, and the F103 clock tree has a different PLL registry layout.
> I note the difference; it did not matter for the blink because the LED toggle is not clock accurate. Do not copy a clock setting between families.

## What I learned

- I learned that an STM32 pin needs its port clock enabled before its registers are written.
- I learned that `MODER` uses two bits per pin, so the shift is the pin number times two and the mask is 3.
- I learned that `BSRR` can set and reset a pin in one write, and that it is write-only: I cannot read it back.
- I learned that `ODR |=` and `ODR &= ~` are read-modify-write, so they are safe only while nothing else touches the same pin.
- I learned that `1U <<` and `1 <<` differ when the shift reaches bit 31.
- I learned that `IDR` is the register for reading a pin, and that the sensor folder `IDR_senosr` is named after it.
- I learned that the board decides the pin and the polarity: PA5 on the Nucleo, PC13 on the Blue Pill.

## Same idea on other boards

- [[8051 - LED Patterns]]
- [[PIC - LED, Buttons and 7-Segment]]
- [[LPC2148 - GPIO, 7-Segment and Traffic Light]]
- [[Pico - GPIO, Buttons and Interrupts]]
- [[ESP32 - Overview and Projects]]
- [[STM32 - Arduino-Style GPIO Driver]]
- [[Same Task on Every Board]]

## Key Takeaways

- Turn an LED on with registers, not with `HAL_GPIO_WritePin`.
- Enable the clock, set the mode, write the bit.
- The first programs do that by hand, the later ones use the CMSIS names from `stm32f4xx.h`.
- An 8-bit parallel LCD driver is in here too, because it uses the same register style.

> [!question] Self-test
> 1. Explain **Hardware and wiring** in your own words.
> 2. What goes wrong on an MCU when **Task 1: LED blink with raw registers** is handled carelessly?
> 3. Give one embedded example of **Task 2: the same program in `linux/main.c`**.
> 4. How would you test **Task 3: `driver_CMSIS` - the same thing with CMSIS names** on the bench?

## Related

- [[GPIO]]
- [[Memory-Mapped IO]], [[Memory Map and Buses]]
- [[Bitwise Operations]]
- [[Digital Electronics for Firmware]]
- [[STM32 - Overview]]
- [[0.Embedded C Index]], [[00 - IoT Journey Index]]


## Full GPIO theory and register reference

For the complete STM32F411 GPIO architecture, all ten GPIO registers, input/output configuration sequences, push-pull vs open-drain, pull resistors, alternate functions, electrical limits, worked examples and interview revision, see [[STM32 - GPIO Architecture and Registers]].
