---
title: "02 - STM32 - Clock, SysTick and Timers"
aliases: ["STM32 - Clock, SysTick and Timers"]
type: project
tags: [embedded, stm32, stm32f4, cortex-m4, clock, pll, rcc, systick, timer, delay, cmsis, hal]
board: "STM32F411RE Nucleo"
source: "Embedded/STM32/Github/Code/SySTick, Embedded/STM32/Github/New_Final/PLL_100MHZ, Embedded/STM32/Github/Code/SysTick, Embedded/STM32/Github/Code/Systick_lib, Embedded/STM32/Github/Code/UART, Embedded/STM32/Github/Code/Timer2_delay, Embedded/STM32/code/Cube_IDE/STM32/UART_FULL_Duplex, Embedded/STM32/code/Cube_IDE/STM32/Timer_lib, Embedded/STM32/code/Cube_IDE/STM32/Timer"
status: done
created: 2026-11-03
difficulty: advanced
date: 2026-11-05
cssclasses: [lab-note, project-note]
---

# STM32 - Clock, SysTick and Timers

> [!abstract] Summary
> Six small programs that make time on a Cortex-M4. First the PLL raises 16 MHz to 100 MHz, then SysTick counts 1 ms ticks to blink a LED, then TIM2 and TIM5 count instead.
> The lesson: a delay is only correct when it knows the clock that feeds it.

## Hardware and wiring

| Project | Signal | Pin | Board |
|---|---|---|---|
| `Github/Code/SySTick` | SysTick blink | PA5 | Nucleo-F411RE |
| `Github/New_Final/PLL_100MHZ` | clock only, no pin | - | Nucleo-F411RE |
| `Github/Code/SysTick` | `Sys_Delay_ms` blink | PA5 | Nucleo-F411RE |
| `Github/Code/Systick_lib` | `sys_delay_ms` blink | PA5 | Nucleo-F411RE |
| `Github/Code/UART` | `delay()` blink | PA5 | Nucleo-F411RE |
| `Github/Code/Timer2_delay` | TIM2 delay blink | PA5 | Nucleo-F411RE |
| `Cube_IDE/STM32/UART_FULL_Duplex` | TIM2 1 s blink | PA5 | Nucleo-F411RE |
| `Cube_IDE/STM32/Timer_lib` | TIM5 delay | PA9 | Nucleo-F411RE |
| `Cube_IDE/STM32/Timer` | CubeMX shell only | - | Nucleo-F411RE |

![[Attachments/stm32f411_block_diagram.png]]

**How it works**, in plain words:

1. The chip starts on its **HSI** internal clock at 16 MHz. CubeMX projects raise it with `SystemClock_Config()`; in the bare files here it stays 16 MHz unless the PLL startup runs.
2. The **PLL** multiplies it. On the F411 the chain is `HSI or HSE → /PLLM → xPLLN → /PLLP → SYSCLK`, plus a second output `→ /PLLQ` that feeds USB, SDIO and the RNG.
3. **HCLK** is SYSCLK after the AHB divider. **PCLK1** and **PCLK2** are HCLK after the APB dividers. The **timer clock** on APB1 is `PCLK1 x 2` when the APB1 divider is not 1, so at 50 MHz APB1 the TIM2-TIM5 clock is 100 MHz.
4. **SysTick** is a 24-bit counter inside the Cortex-M4 core. `LOAD` is the reload value, `VAL` counts down, `CTRL` has ENABLE (bit 0), TICKINT (bit 1), CLKSOURCE (bit 2) and COUNTFLAG (bit 16). With CLKSOURCE = 1 it counts HCLK.
5. **TIMx** is a peripheral counter: `PSC` prescaler, `ARR` auto-reload, `CNT` counter, `SR` status, `EGR` event generate, `CR1` control.

> [!tip] `SystemCoreClock` is a variable, not a measurement
> CMSIS initializes `SystemCoreClock` for the reset clock. If the hardware is changed to 100 MHz but the variable remains 16 MHz, the shown initializer loads 15,999 counts. At 100 MHz HCLK, that produces a tick of about **160 µs**, not 1 ms. Call `SystemCoreClockUpdate()` after configuring the clock, or set the variable to the verified HCLK. Check every peripheral's actual clock source separately; UART baud generation may use a peripheral clock rather than HCLK.

## `Github/Code/SySTick` - HSI to 100 MHz, then a 1 ms tick

`Embedded/STM32/Github/Code/SySTick/Core/Src/pll.c`

```c
void PLL_100MHz_Init(void)
{
    /* Enable HSI */
    RCC->CR |= RCC_CR_HSION;
    while (!(RCC->CR & RCC_CR_HSIRDY));

    /* Enable Power Interface Clock */
    RCC->APB1ENR |= RCC_APB1ENR_PWREN;

    /* Voltage Scale 1 */
    PWR->CR |= PWR_CR_VOS;

    /* Flash Configuration */
    FLASH->ACR =
          FLASH_ACR_ICEN
        | FLASH_ACR_DCEN
        | FLASH_ACR_PRFTEN
        | FLASH_ACR_LATENCY_3WS;

    /* AHB Prescaler = 1 */
    RCC->CFGR &= ~RCC_CFGR_HPRE;
    RCC->CFGR |= RCC_CFGR_HPRE_DIV1;

    /* APB1 Prescaler = 2 */
    RCC->CFGR &= ~RCC_CFGR_PPRE1;
    RCC->CFGR |= RCC_CFGR_PPRE1_DIV2;

    /* APB2 Prescaler = 1 */
    RCC->CFGR &= ~RCC_CFGR_PPRE2;
    RCC->CFGR |= RCC_CFGR_PPRE2_DIV1;

    /* Disable PLL */
    RCC->CR &= ~RCC_CR_PLLON;
    while (RCC->CR & RCC_CR_PLLRDY);

    /* PLL Source = HSI */
    RCC->PLLCFGR &= ~RCC_PLLCFGR_PLLSRC;

    /* PLLM = 16 */
    RCC->PLLCFGR &= ~RCC_PLLCFGR_PLLM;
    RCC->PLLCFGR |= (16U << RCC_PLLCFGR_PLLM_Pos);

    /* PLLN = 400 */
    RCC->PLLCFGR &= ~RCC_PLLCFGR_PLLN;
    RCC->PLLCFGR |= (400U << RCC_PLLCFGR_PLLN_Pos);

    /* PLLP = 4 (01) */
    RCC->PLLCFGR &= ~RCC_PLLCFGR_PLLP;
    RCC->PLLCFGR |= (1U << RCC_PLLCFGR_PLLP_Pos);

    /* PLLQ = 7 */
    RCC->PLLCFGR &= ~RCC_PLLCFGR_PLLQ;
    RCC->PLLCFGR |= (7U << RCC_PLLCFGR_PLLQ_Pos);

    /* Enable PLL */
    RCC->CR |= RCC_CR_PLLON;
    while (!(RCC->CR & RCC_CR_PLLRDY));

    /* Select PLL as System Clock */
    RCC->CFGR &= ~RCC_CFGR_SW;
    RCC->CFGR |= RCC_CFGR_SW_PLL;

    /* Wait until PLL is used as SYSCLK */
    while ((RCC->CFGR & RCC_CFGR_SWS) != RCC_CFGR_SWS_PLL);
}
```

Comments are dropped; the code logic is unchanged.

**The numbers**

| Step | Register | Value | Result |
|---|---|---|---|
| Input | - | HSI | 16 MHz |
| /M | PLLM | 16 | 1 MHz VCO input |
| xN | PLLN | 400 | 400 MHz VCO output |
| /P | PLLP | /4 | **100 MHz SYSCLK** |
| /Q | PLLQ | 7 | 57.1 MHz, (USB needs 48) |
| AHB | HPRE | /1 | HCLK 100 MHz |
| APB1 | PPRE1 | /2 | PCLK1 50 MHz, TIM clk 100 MHz |
| APB2 | PPRE2 | /1 | PCLK2 100 MHz |

Voltage scale 1 limits on the F411: VCO input 1 to 2 MHz, VCO output 100 to 432 MHz, SYSCLK 100 MHz, APB1 50 MHz, APB2 100 MHz. Every number above is inside its limit. The margins are thin on purpose: 400 MHz VCO out, divided by 4, gives 100 MHz.

> [!note] `PLLP` uses an encoded two-bit field
> On the STM32F411, `00 = /2`, `01 = /4`, `10 = /6`, and `11 = /8`. The code clears the field, then writes `1U << RCC_PLLCFGR_PLLP_Pos`, selecting `01` (`/4`) as its comment says. With a 400 MHz VCO output this gives 100 MHz SYSCLK. Writing zero would select `/2` and produce 200 MHz, above the device's 100 MHz SYSCLK limit. See the [STM32F411 reference manual, RM0383](https://www.st.com/resource/en/reference_manual/rm0383-stm32f411xce-advanced-armbased-32bit-mcus-stmicroelectronics.pdf).

> [!bug] `printf` runs before the UART is set up
> `main.c` calls `printf` at line 11, before any UART init. `print.c` has `UART2_Print_Init()`, but nothing calls it.
> `_write()` in `print.c` then writes to USART2 registers with the clock off: an empty write into a disabled peripheral.
> Fix: call `UART2_Print_Init();` before the first `printf`.

> [!bug] The printed `SystemCoreClock` is not the real clock
> `PLL_100MHz_Init()` never changes `SystemCoreClock`. So the first `printf` prints the CMSIS reset value, **16000000**, and the real clock is 100 MHz.
> Worse, the comment in `print.c` is wrong in a different way. It has `PCLK1 = 16 MHz -> BRR = 139` and `PCLK1 = 50 MHz -> BRR = 434`, and the code uses 434. But at 16 MHz APB1 the BRR is 139 (line 4), and 139 is what the F4 HAL computes for 16 MHz; 434 is the 50 MHz number. So after the PLL runs, 434 is right, and the reset comment is the wrong one.
> Fix: `SystemCoreClockUpdate();` at the end of `PLL_100MHz_Init`, or `SystemCoreClock = 100000000U;`, then print.

## `Github/Code/SysTick` - a small `systick.c` library

`Embedded/STM32/Github/Code/SysTick/Core/Src/systick.c`

```c
volatile uint32_t SysTick_Count = 0;

void SysTick_Init(uint32_t cpu_clock)
{
    SysTick->LOAD = (cpu_clock / 1000) - 1;

    SysTick->VAL = 0;

    SysTick->CTRL =
            (1 << 2) |     // Processor Clock
            (1 << 1) |     // Interrupt Enable
            (1 << 0);      // Enable Counter
}

void Sys_Delay_ms(uint32_t ms)
{
    uint32_t start = SysTick_Count;

    while ((SysTick_Count - start) < ms);
}

void Sys_Delay_us(uint32_t us)
{
    uint32_t load = SysTick->LOAD;
    uint32_t val;

    while(us--)
    {
        SysTick->LOAD = (SystemCoreClock / 1000000) - 1;
        SysTick->VAL  = 0;

        while((SysTick->CTRL & (1<<16)) == 0);

    }

    SysTick->LOAD = load;
}

uint32_t Sys_GetTick(void)
{
    return SysTick_Count;
}

void Sys_ResetTick(void)
{
    SysTick_Count = 0;
}
```

**How it works**

1. `SysTick_Init(cpu_clock)` computes `LOAD = clock / 1000 - 1`, so one tick is 1 ms for any clock. The `-1` is not cosmetic: the counter counts `LOAD` down to 0, so it needs `LOAD + 1` HCLK cycles per millisecond.
2. `Sys_Delay_ms(N)` saves the tick count at the start and spins while the difference is below N.
3. `Sys_Delay_us(N)` shrinks `LOAD` to `clock / 1e6 - 1`, restarts the counter with `VAL = 0`, and waits for the COUNTFLAG bit 16. That is a one microsecond count, with no interrupt needed.
4. When `Sys_Delay_us` returns, it writes the original `LOAD` back.

| Formula | Code | Result at 100 MHz |
|---|---|---|
| 1 ms tick | `LOAD = clk/1000 - 1` | 99999 |
| 1 us tick | `LOAD = clk/1000000 - 1` | 99 |

> [!bug] `Sys_Delay_us` breaks the millisecond tick while it runs
> While `LOAD` is 99, the SysTick interrupt fires every 1 us, so a 50 us delay runs about 50 interrupts. Each interrupt costs dozens of cycles, so the delay is much longer than 50 us of real time.
> Also, the counter never gets to count the way `Sys_Delay_us` imagines: `VAL = 0` reloads, then the very next cycle the value is 99 and COUNTFLAG has not set. The code works only on the small countdown left over, and 99 is not small next to a 100 MHz clock, so each pass round the loop is a real delay.
> After the function returns, `LOAD` goes back to 99999 but `VAL` keeps whatever value it had, so the next 1 ms tick is short or long by up to one microsecond count.
> Do not change `LOAD` while SysTick is also maintaining the millisecond tick. `VAL` reloads from the configured `LOAD`, so a wrap calculation must use that reload period and handle interrupt effects. Use a dedicated timer or a properly enabled cycle counter for microsecond timing, and document its range and clock source.

> [!bug] `SysTick_Handler` is not in `systick.c`
> The handler lives in CubeMX's `stm32f4xx_it.c`, not in `systick.c`. That works, but it makes `systick.c` not self-contained: copy the library file into a new project and nothing counts.

## `Github/Code/Systick_lib` and `Github/Code/UART` - both reset PA4

`Embedded/STM32/Github/Code/Systick_lib/Core/Src/main.c`

```c
#include<stm32f4xx.h>
#include"systick.h"

int main(){
	RCC->AHB1ENR |=(1<<0);

	GPIOA->MODER &=~(3<<10);
	GPIOA->MODER |=(1<<10);
	while(1){
	GPIOA->BSRR=(1<<5);
	sys_delay_ms(1000);
	GPIOA->BSRR=(1<<(5+15));
	sys_delay_ms(1000);
	}
}
```

`Embedded/STM32/Github/Code/UART/Core/Src/main.c` has the same two `BSRR` lines, with a plain `for` loop in place of the delay. And `UART/main.c` never opens a UART at all:

```c
void delay(){
	for(int i=0;i<=100000;i++);
}
int main(){
	...
	GPIOA->BSRR=(1<<5);
	delay();
	GPIOA->BSRR=(1<<(5+15));
	delay();
}
```

> [!bug] `1<<(5+15)` resets PA4, not PA5
> On STM32, the set half of BSRR is bits 0-15 and the reset half is bits 16-31. Bit N resets pin N. `BSRR = (1 << 5)` sets pin 5 low, it does not reset it. The correct reset bit is `16 + 5 = 21`, which is `1 << 21` (or CMSIS `GPIO_BSRR_BR5`).
> The code writes `1 << 20`, the reset bit of pin 20, so **PA4** goes low. PA5 stays high after its first set, and PA5 is the LED. If PA4 is unconnected, nothing at all happens on the LED. So the LED is seen as "on all the time", and the student starts to wonder about the delay function. The delay is fine. The output write is wrong.

> [!bug] `sys_delay_ms` is never declared
> The file includes `"systick.h"`, but the function it calls is `sys_delay_ms`, and the header declares `Sys_Delay_ms`. Different name, different case. The compiler sees a call with no prototype (an implicit declaration, an error in C99 and later GCC), and the linker looks for `sys_delay_ms`, which does not exist.
> If the implementation is called `Sys_Delay_ms`, the build stops on both counts, the compile error and the link error.
> Fix: one name everywhere, `Sys_Delay_ms`, and `#include "systick.h"`.

## `Github/Code/Timer2_delay` - a timer delay that ignores its argument

`Embedded/STM32/Github/Code/Timer2_delay/Core/Src/main.c`

```c
void Timer2_init(void){
	RCC->APB1ENR |=(1<<0);
	TIM2->PSC=15999;
}
void T_delay_ms(uint32_t ms){
	TIM2->ARR=999-1;
	TIM2->EGR =(1<<0);
	TIM2->SR &=~(1<<0);
	TIM2->CNT=0;
	TIM2->CR1 |=(1<<0);
	while(!(TIM2->SR &(1<<0)));
	TIM2->CR1 &=~(1<<0);
	TIM2->SR &=~(1<<0);
}
```

**The numbers**

| Item          | Value  | Calculation                    |
| ------------- | ------ | ------------------------------ |
| Timer clock   | 16 MHz | bare file, HSI, APB1 divider 1 |
| PSC           | 15999  | `TIM2->PSC = 15999`            |
| Counter clock | 1 kHz  | 16 000 000 / (15999 + 1)       |
| ARR           | 998    | `TIM2->ARR = 999 - 1`          |
| Period        | 999 ms | 999 counts × 1 ms              |

**How it works**

1. `RCC->APB1ENR |= (1 << 0)` is the TIM2 clock enable.
2. `PSC = 15999` divides the 16 MHz input by 16000, giving 1 kHz. A prescaler always adds 1.
3. The code writes `ARR = 998`, so the counter runs 0 through 998: 999 counts. `PSC` is buffered and takes effect at an update event. `ARR` is buffered only when `CR1.ARPE` is set; otherwise it is updated directly. `EGR.UG` forces an update and transfers the prescaler value.
4. `SR` bit 0, `UIF`, is cleared, so the wait starts fresh.
5. `CNT = 0` restarts the count. `CR1 |= 1` is `CEN`, the counter enable. The code then polls `UIF` until it is 1.
6. `CR1 &= ~1` stops the timer and `SR UIF` is cleared again for the next call.

The 999 ms delay is **independent** of the `ms` argument. `T_delay_ms(500)` and `T_delay_ms(1)` both take 999 ms. In `main` the half period is therefore not 500 ms but 999 ms.

> [!bug] The function ignores `ms`, and the restart order is loose
> `ms` is never read, so every call waits 999 ms with the shown clock and prescaler.
> The timer is also not stopped cleanly before the next start: `CNT = 0` comes before `CR1 &= ~1`, so the counter is still clocked for one more cycle. That is small, but the habit counts when the delay is a microsecond.
> Fix: one interrupt-free version with a real argument:

```c
void T_delay_ms(uint32_t ms)
{
    while (ms--)
    {
        TIM2->SR = ~TIM_SR_UIF;   /* clear UIF only */
        TIM2->CNT = 0;
        TIM2->CR1 |= TIM_CR1_CEN;
        while (!(TIM2->SR & TIM_SR_UIF));
        TIM2->CR1 &= ~TIM_CR1_CEN;
    }
}
```

Each pass waits for one timer update period. With the stated timer clock and prescaler that period is nominally 1 ms; register setup and polling add a small amount of execution time, so the function is not an exact 1 ms wall-clock delay.

##  `Cube_IDE/STM32/UART_FULL_Duplex` - a TIM2 1 s blink, no UART

`Embedded/STM32/code/Cube_IDE/STM32/UART_FULL_Duplex/Core/Src/main.c`

The folder name says UART. There is no UART here. The whole user code is a timer:

```c
void tim_init(){
    // Enable TIM2 clock
    RCC->APB1ENR |= (1<<0);

    // Prescaler ? 16MHz / 16000 = 1 kHz (1 ms)
    TIM2->PSC = 15999;

    // Auto reload ? 1000 counts = 1 sec
    TIM2->ARR = 999;

    // Reset counter (good practice)
    TIM2->CNT = 0;

    // Enable timer
    TIM2->CR1 |= (1<<0);
}

int main()
{
    RCC->AHB1ENR |= (1<<0);

    GPIOA->MODER &= ~(3<<10);
    GPIOA->MODER |=  (1<<10);

    tim_init();

    while(1)
    {
        // Wait for overflow (UIF flag)
        while(!(TIM2->SR & (1<<0)));

        // Clear flag
        TIM2->SR &= ~(1<<0);

        // Toggle LED
        GPIOA->ODR ^= (1<<5);
    }
}
```

**The numbers**

| Item | Calculation | Value |
|---|---|---|
| PSC | `PSC = 15999` | `/16000` |
| timer clock | `TIM2->PSC` on 16 MHz APB1 | 1 kHz, 1 count = 1 ms |
| ARR | `TIM2->ARR = 999` | 1000 counts per update |
| update | 1000 x 1 ms | 1000 ms, `1 s` |

**How it works**

1. `PSC` divides by `PSC + 1`.
2. `UIF` becomes 1 when `CNT` passes `ARR`. The `while` waits for that bit, then `SR &= ~UIF` clears it.
3. `ODR ^= (1 << 5)` flips PA5 with a read-modify-write, so the LED toggles 500 ms on, 500 ms off.

> [!bug] Wrong file name for a timer test
> `UART_FULL_Duplex` contains no `USART`, `BRR`, or `_write`. It is a timer lesson. "Full duplex" in STM32 words means TX and RX at the same time, and that would be two `HAL_UART_Transmit` and `HAL_UART_Receive` tasks or an `IRQHandler` that echoes. Mention the folder in the UART note; the timer being here, in the timer note.

> [!bug] `while (!(TIM2->SR & (1<<0)))` reads the wrong timer than `TIM2->PSC`
> `TIM2->PSC = 15999` and `TIM2->SR & (1<<0)` use the TIM2 registers, which agrees with the `RCC->APB1ENR |= (1<<0)` bit. But the TIM2 clock enable bit is bit 0 of APB1ENR, and `SR` bit 0 of TIM2 is `UIF`; both are right.

> [!bug] `TIM2->SR &= ~1` loses any other bits
> A compound `&=` on a status register is a read-modify-write. On TIM2 that works, but it is a bad habit in an interrupt handler, where another flag may set between the read and the write and then get written back as 0. CMSIS has `TIM_SR_UIF` for this bit; the clean write is `TIM2->SR = ~TIM_SR_UIF;` which clears that one flag and leaves the others.

## `Cube_IDE/STM32/Timer_lib` - TIM5 at 1 MHz, delay by CNT difference

`Embedded/STM32/code/Cube_IDE/STM32/Timer_lib/Core/Src/main.c`

```c
int main(void)
{
    // Enable GPIOA clock
    RCC->AHB1ENR |= (1 << 0);

    // PA9 as output
    GPIOA->MODER &= ~(3 << 18);
    GPIOA->MODER |=  (1 << 18);

    timer_init();

    while (1)
    {
        GPIOA->ODR ^= (1 << 9); // toggle LED

        delay_ms(500); // 500 ms delay
    }
}
```

`Core/Inc/timer.h`, always in the header as `static inline`:

```c
static inline void timer_init(void)
{
    RCC->APB1ENR |= (1 << 3);      // TIM5 clock
    TIM5->CR1 &= ~(1U << 0);      // keep timer stopped during setup
    TIM5->PSC = 15;               // assumes 16 MHz timer input: 1 MHz counter
    TIM5->ARR = 0xFFFFFFFF;       // free-running max
    TIM5->EGR = (1U << 0);        // load the prescaler with an update event
    TIM5->SR &= ~(1U << 0);       // clear UIF caused by the update event
    TIM5->CNT = 0;
    TIM5->CR1 |= (1 << 0);        // CEN
}

static inline void delay_us(uint32_t us)
{
    uint32_t start = TIM5->CNT;
    while ((TIM5->CNT - start) < us);
}
```

**The numbers**

| Item | Calculation | Value |
|---|---|---|
| timer clock | APB1 16 MHz, divider 1 | 16 MHz |
| PSC | `PSC = 15` | /16 |
| count clock | 16 MHz / 16 | **1 MHz** |
| one tick | 1 / 1 MHz | **1 us** |
| ARR | full 32-bit | 4 294 s before wrap |

**How it works**

1. This example assumes the timer input clock is 16 MHz. With `PSC = 15`, the counter clock is 1 MHz. Recalculate the prescaler from the actual APB1 timer clock if the clock tree changes.
2. `delay_us(N)` samples the counter, in a loop. When the difference reaches `N` counts it returns. The unsigned subtraction works when the counter wraps, as long as `N` is less than 2^32.
3. During the wait the CPU polls the timer in a loop. This example needs no interrupt or shared variable, but the loop and setup add overhead to the measured delay.
4. `ARR = 0xFFFFFFFF` makes TIM5 count through its full 32-bit range and wrap. Each polling iteration takes time, so the delay is at least the requested count and usually a little longer.

> [!warning] Bottom: `delay_us` is a lower bound, not an exact delay
> The raw timer input period at 16 MHz is 62.5 ns, but after `PSC = 15` the counter tick is 1 µs. The polling loop adds an implementation-dependent overhead, so short delays can exceed the requested time by a noticeable fraction. Do not claim a fixed error multiplier; measure or use a timer-output/compare design when tighter timing is required.

> [!bug] PA9 is not a LED on the Nucleo board
> The Nucleo-F411RE LED is PA5, not PA9; PA9 has no on-board LED and no function assigned to it in the source. **The pin is still a pin**. The comments say "LED" in `timer.h` and `main.c`, and this project shows no LED in the simulation. The code runs, the timing is fine, the user just sees nothing.
> Fix: use PA5 as in the other notes, or say the LED is on PA9 in my own circuit.

> [!tip] `static inline` in a header, inside a library
> Every function in `timer.h` is `static inline` (and `main.c` has no `timer.c` at all). So each `.c` file that includes the header gets its own copy of the function. That is fine for a small delay, but the code is in the header, and a library user cannot see it.

> [!bug] `delay_ms` has neither a "start" nor a real period
> The function calls `delay_us(1000)` a thousand times. Each call is a poll loop, so the error of one call is added a thousand times, and the delay runs long. The rest of the project does the same job three ways: an empty loop, `Sys_Delay_ms` on SysTick, and this one on TIM5. Pick one, measure it with the scope, and use it everywhere.

## `Cube_IDE/STM32/Timer` - CubeMX shell, no user code

`Embedded/STM32/code/Cube_IDE/STM32/Timer/Core/Src/main.c` has empty `USER CODE BEGIN` blocks from `1` to `PV` and `2` to `4`. The `.ioc` file shows only `RCC` as enabled, and the clock tree points to 100 MHz (`HCLK = 100 MHz`).

The lesson is in the `.ioc` settings, not in the code:

| CubeMX field in the `.ioc` | The address | Value |
|---|---|---|
| `RCC.AHBFreq_Value` | HCLK | 100000000 |
| `RCC.APB1CLKDivider` | PPRE1 | `RCC_HCLK_DIV2` |
| `RCC.APB1Freq_Value` | PCLK1 | 50000000 |
| `RCC.APB1TimFreq_Value` | TIM2-TIM5 | 100000000 |
| `RCC.APB2TimFreq_Value` | TIM1, TIM9-TIM11 | 100000000 |
| `RCC.FLatency-AdvancedSettings` | FLASH->ACR LATENCY | `FLASH_LATENCY_3` |
| `RCC.HSE_VALUE` | HSE | 8000000 |
| `RCC.48MHZClocksFreq_Value` | SAI, USB, SDIO | 50000000 |

Here I read the information from the `.ioc`: the timer clock is twice `PCLK1` clock. THis is the one thing I have to remember.

## What I learned

- I learned that the PLL is a chain of dividers and multipliers, and that `PLLM*` and *`PLLN` must ke * ep the VCO inside its allowed range.
- I learned that `PLLP` on the F4 has four codes for four dividers, not just `/2` knowing.
- I learned that the FLASH wait states must be ready **before** the CPU goes faster than the FLASH.
- I learned that `SystemCoreClock` is not changed by register writes; it must be set or updated by hand.
- I learned that SysTick has `LOAD`, `VAL`, `CTRL`, and one 24-bit down-counter.
- I learned that on APB1 below 100 MHz the timers count at twice the bus clock.
- I learned that `1<<(5+15)` is a mask for bit 20, not for pin 5, and it did not turn the LED off.
- I learned that a delay with no argument in the function body is not a delay function.
- I learned that `static inline` puts both the code and the memory in the header.

## Same idea on other boards

- [[8051 - Motors (DC, Stepper, Servo)]]
- [[PIC - Timers, Interrupts and PWM]]
- [[LPC2148 - PLL, Timer and Servo]]
- [[Pico - GPIO, Buttons and Interrupts]]
- [[ESP32 - Overview and Projects]]

## Key Takeaways

- Six small programs that make time on a Cortex-M4.
- First the PLL raises 16 MHz to 100 MHz, then SysTick counts 1 ms ticks to blink a LED, then TIM2 and TIM5 count instead.
- The lesson: a delay is only correct when it knows the clock that feeds it.

> [!question] Self-test
> 1. Explain **`Github/Code/SySTick` - HSI to 100 MHz, then a 1 ms tick** in your own words.
> 2. What goes wrong on an MCU when **`Github/Code/SysTick` - a small `systick.c` library** is handled carelessly?
> 3. Give one embedded example of **`Github/Code/Systick_lib` and `Github/Code/UART` - both reset PA4**.
> 4. How would you test **`Github/Code/Timer2_delay` - a timer delay that ignores its argument** on the bench?

## Related

- [[Clock System]]
- [[Timers and Counters]]
- [[Interrupts and ISRs]]
- [[STM32 - Overview]], [[STM32 - Bare-Metal GPIO]], [[STM32 - EXTI Interrupts]]
- [[0.Embedded C Index]], [[00 - IoT Journey Index]], [[Same Task on Every Board]]
