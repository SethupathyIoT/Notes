---
title: "LPC2148 - Overview"
type: project
tags: [embedded, lpc2148, arm7, gpio, keil, proteus]
board: "LPC2148"
source: "Embedded/LPC"
status: done
created: 2026-11-03
difficulty: intermediate
date: 2026-11-05
cssclasses: [lab-note, project-note]
---

# LPC2148 - Overview

> [!abstract] Summary
> My LPC2148 programs are bare-metal C, built in Keil µVision and simulated in Proteus. They go from one blinking LED to I2C and SPI EEPROMs.
> This note covers the chip, the GPIO and PINSEL registers that every project uses, the shared `delay.h`, and the list of project notes.

## Hardware and wiring

| Item | Value | Notes |
|---|---|---|
| Chip | NXP LPC2148 | 32-bit ARM7TDMI-S core |
| CPU clock | up to 60 MHz | my code runs it at 60 MHz |
| Flash | 512 KB | program memory |
| RAM | 32 KB | variables and stack |
| Crystal | 12 MHz | used on most boards, and the PLL code assumes it |
| Ports | port 0 (P0.x) and port 1 (P1.16-P1.31) | port 1 has only its upper 16 pins |
| Header | `lpc214x.h` | Keil header that defines the register names (`IODIR0`, `U0THR`, ...) |
| Startup file | `Startup.s` | startup code included in the project files; verify the selected project's exact copy and settings |

| Tool | Files in the folders | What I used it for |
|---|---|---|
| Keil µVision with the ARM compiler (toolset "ARM-ADS" in the project files) | `.uvproj`, `.uvopt`, `.plg` build logs, `.hex`, `.axf` | write, compile and link the C code |
| Proteus | `.pdsprj` designs | simulate the chip with LEDs, displays, an LCD and EEPROMs |

> [!warning] Two chip names
> The project inventory records the Keil projects as targeting the LPC2148 except `LED/TASK2`, which targets the LPC2138; the Proteus designs use an LPC2138 model. A simulation of that model does not verify an LPC2148 build or board. Check the exact device manual, package pinout, and project target before transferring results between them.

> [!tip] Proteus clock setting
> The later designs (servo, I2C, SPI, UART) set the chip clock to 12 MHz. That matches the crystal the PLL code expects. The early designs (LED, 7-segment, Keypad) use 60 MHz. If delays look wrong in an old design, check this property first.

## Clock chain: crystal, CCLK and PCLK

CCLK is the CPU clock. PCLK is the peripheral clock (Keil's files call it the VPB clock). PCLK drives the timers, UART, I2C and SPI. The VPBDIV register divides CCLK to make PCLK.

```mermaid
flowchart LR
    X["Crystal 12 MHz"] --> PLL["PLL0 multiplies by 5"]
    PLL --> C["CCLK 60 MHz, CPU"]
    C --> V{"VPBDIV"}
    V -->|reset value, divide by 4| P1["PCLK 15 MHz"]
    V -->|VPBDIV = 1, divide by 1| P2["PCLK 60 MHz"]
    P1 --> T["Timers, UART, I2C, SPI"]
    P2 --> T
```

| Stage | Who sets it | Result |
|---|---|---|
| Crystal | the board | 12 MHz |
| PLL0 | `Startup.s` (`PLLCFG_Val EQU 0x00000024`) before `main()`, and again `pll_init()` | CCLK = 60 MHz |
| VPBDIV | nobody (reset value 0x00, `VPBDIV_SETUP EQU 0` in `Startup.s`) | PCLK = CCLK / 4 = 15 MHz |
| VPBDIV | `pll_init()` writes 0x01 | PCLK = CCLK = 60 MHz |

So programs without `pll_init()` run their peripherals at 15 MHz, and programs with it run them at 60 MHz. Every timer prescaler and baud divisor depends on this. The math is in [[LPC2148 - PLL, Timer and Servo]].

## GPIO register model

Each port has four registers. Bit n controls pin n, so bit 7 of `IOSET0` is P0.7.

| Register | Access | What a 1 bit does | Example from my code |
|---|---|---|---|
| `IODIR0`, `IODIR1` | read and write | 1 = output, 0 = input | `IODIR0 = 0X000000FF;` makes P0.0-P0.7 outputs |
| `IOSET0`, `IOSET1` | write (a read gives the output latch) | drives the pin high | `IOSET0=(1<<1);` sets P0.1 high |
| `IOCLR0`, `IOCLR1` | write only | drives the pin low | `IOCLR0=(1<<1);` sets P0.1 low |
| `IOPIN0`, `IOPIN1` | read | shows the level on the pin | `(IOPIN0 & (1<<0))` reads P0.0 |

A 0 bit in `IOSET` or `IOCLR` does nothing. So `IOSET0 = (1<<1);` changes P0.1 and leaves every other pin alone. You do not need a read-modify-write.

`IOCLR` is write-only. Reading it does not give a useful value, so write masks to it with `=`, not `|=`. `IODIR` is a normal register, so there you use `|=` to set one bit and `&= ~` to clear one bit.

## PINSEL: choose what a pin does

Most pins can do up to four jobs: plain GPIO or a peripheral signal. The PINSEL registers choose the job. Each pin has 2 bits. The value 00 means GPIO, and that is the value after reset.

| Register | Pins | Bits for one pin |
|---|---|---|
| `PINSEL0` | P0.0-P0.15 | P0.n uses bits 2n+1 and 2n |
| `PINSEL1` | P0.16-P0.31 | P0.n uses bits 2(n-16)+1 and 2(n-16) |
| `PINSEL2` | P1.16-P1.31 | selects GPIO versus trace/debug functions for those pin groups; use read-modify-write and preserve unrelated bits ([UM10139](https://www.nxp.com/docs/en/user-guide/UM10139.pdf)) |

Example: P0.2 uses bits 5:4 and P0.3 uses bits 7:6. Writing 01 into both fields gives 0x10 + 0x40 = 0x50. That makes P0.2 = SCL0 and P0.3 = SDA0.

| Value written | Result | Used in |
|---|---|---|
| `PINSEL0 = 0X05` | P0.0 = TXD0, P0.1 = RXD0 | [[LPC2148 - UART]] |
| `PINSEL0 = 0X50` | P0.2 = SCL0, P0.3 = SDA0 | [[LPC2148 - I2C EEPROM]] |
| `0x00001500` OR-ed into `PINSEL0` | P0.4 = SCK0, P0.5 = MISO0, P0.6 = MOSI0 | [[LPC2148 - SPI EEPROM]] |
| `PINSEL2 = 0x00000000` | selects GPIO for P1.16-P1.25 and P1.26-P1.31; this also disables trace/debug pin functions | [[LPC2148 - LCD]] |

> [!tip] `=` or `|=` on PINSEL0
> `PINSEL0 = 0X50;` writes the function fields for all P0 pins, so earlier settings (for example UART pins) are lost. The SPI example ORs `0x00001500` into the register because those target fields start at GPIO; that is safe only when the fields are known to be zero. Robust setup clears the fields being changed, sets their function, and preserves unrelated pins:
> ```c
> #define SPI0_PINS_MASK ((3U << 8) | (3U << 10) | (3U << 12))
> PINSEL0 = (PINSEL0 & ~SPI0_PINS_MASK) | 0x00001500U;
> ```

## delay.h: shared 1-second delay

`Embedded/LPC/delay.h`

```c
#ifndef __DELAY_H__
#define __DELAY_H__
 #include<lpc214x.h>
/*
 * Controller : LPC2138
 * Clock      : CCLK = 60 MHz
 * PCLK       : 15 MHz (default = CCLK/4)
 * Method     : Timer0, hardware-based, exact delay
 *
 * Usage:
 *   delay(1);   // 1 second
 *   delay(5);   // 5 seconds
 */
static inline void delay(unsigned int sec)
{
    unsigned int i;
    T0CTCR = 0x00;      // Timer0 in timer mode
    T0PR   = 14999;     // Prescaler for 1 ms tick (15MHz / 15000)
    T0TCR  = 0x02;      // Reset Timer0
    T0TCR  = 0x01;      // Enable Timer0
    for (i = 0; i < sec; i++)
    {
        T0TC = 0;               // Clear timer counter
        while (T0TC < 1000);    // Wait 1000 ms = 1 second
    }
    T0TCR = 0x00;      // Stop Timer0
}
#endif /* __DELAY_H__ */
```

**How it works**

1. `T0CTCR = 0x00` puts Timer0 in timer mode. It counts PCLK cycles.
2. `T0PR = 14999` is the prescaler. The timer counter `T0TC` goes up by 1 every 14999 + 1 = 15000 PCLK cycles. At 15 MHz that is once every 1 ms.
3. `T0TCR = 0x02` resets the counter. `T0TCR = 0x01` starts it.
4. For each second, the loop clears `T0TC` and waits until it reaches 1000 (1000 ms).
5. `T0TCR = 0x00` stops Timer0 at the end.
6. `static inline` gives every `.c` file that includes the header its own private copy. That avoids a "defined twice" error at link time.

| PCLK | When | One tick (`T0PR = 14999`) | `delay(1)` |
|---|---|---|---|
| 15 MHz | only `Startup.s` ran, no `pll_init()` | 1 ms | 1 s |
| 60 MHz | after `pll_init()` sets `VPBDIV = 0x01` | 0.25 ms | 0.25 s (4x faster) |

`LED/TASK1/led.c` and `Lcd/lcd.c` use it. `7seg/Trafic/mic.c` includes it and clashes with its own `delay()` (see [[LPC2148 - GPIO, 7-Segment and Traffic Light#Issues found]]). The comment says "LPC2138", which is the chip model in my Proteus designs.

## Projects

| Note | Folders in `Embedded/LPC` | File dates | What it covers |
|---|---|---|---|
| [[LPC2148 - GPIO, 7-Segment and Traffic Light]] | `LED`, `BUTTON1`, `7seg`, `DOUBLE` | 19 Dec 2025 to 5 Jan 2026 | LEDs, buttons, OR gate, 1- and 2-digit 7-segment, traffic light |
| [[LPC2148 - LCD]] | `Lcd`, and the LCD code inside the I2C and SPI projects | 31 Dec 2025 to 12 Feb 2026 | 16x2 LCD in 8-bit mode, two versions |
| [[LPC2148 - PLL, Timer and Servo]] | `TImmer/tim0` | 12 Jan 2026 | PLL to 60 MHz, Timer0 µs and ms delays, servo pulses |
| [[LPC2148 - UART]] | `UART` | 3 Feb 2026 | UART0 at about 9600 baud |
| [[LPC2148 - I2C EEPROM]] | `I2C` | 9 to 10 Feb 2026 | write and read a 24AA512 EEPROM, two-slave attempt |
| [[LPC2148 - SPI EEPROM]] | `SPI` | 10 to 12 Feb 2026 | write and read a 25AA010A EEPROM, second chip select |

The source files are dated 19 Dec 2025 to 12 Feb 2026.

Folders without a note of their own:

- `button/` has only a Keil project. Its source file `but.c` is not in the folder.
- `Keypad/` has only a Proteus design with an LCD and a small calculator keypad. It loads `Lcd/lcd.hex`. No keypad code is saved.
- `I2C/multi - copy/` and `I2C/transmite 1 letter - copy/` are copies of `I2C/multi/multi_slave` and `I2C/transmite 1 letter` (the same `main.c`), so I skip them.

## Issues found

> [!bug] delay.h becomes 4x faster after pll_init()
> `delay.h` assumes PCLK = 15 MHz. `pll_init()` sets `VPBDIV = 0x01`, so PCLK becomes 60 MHz and `delay(1)` lasts only 0.25 s. No saved program uses both today, but it is easy to combine them by mistake. For PCLK = 60 MHz the 1 ms prescaler is:
> ```c
> T0PR   = 59999;     // 1 ms tick when PCLK = 60 MHz (after pll_init)
> ```

> [!bug] delay.h lives in the Keil install folder
> The build logs show that Keil took `delay.h` from `C:\Keil\ARM\INC\Philips\`. That copy is not the same file as `Embedded/LPC/delay.h` (the logs report different line numbers for it). On another PC the projects will not build, or they will build with a different delay. Keep `delay.h` next to `main.c`, or add its folder to the include path in the Keil project options.

## What I learned

- I learned that the LPC2148 has separate set and clear registers, so one write changes only the pins I pick.
- I learned that a pin needs the right PINSEL value before UART, I2C or SPI can use it.
- I learned that CCLK runs the CPU and PCLK runs the peripherals, and VPBDIV sets the ratio between them.
- I learned that Keil's `Startup.s` already starts the PLL before `main()` runs.
- I learned to check which clock a delay function expects before I reuse it.

## Same idea on other boards

- [[8051 - Overview]]
- [[PIC - Overview]]
- [[STM32 - Overview]]
- [[Pico - Overview]]
- [[ESP32 - Overview and Projects]]
- [[Same Task on Every Board]]

## Key Takeaways

- My LPC2148 programs are bare-metal C, built in Keil µVision and simulated in Proteus.
- They go from one blinking LED to I2C and SPI EEPROMs.
- This note covers the chip, the GPIO and PINSEL registers that every project uses, the shared `delay.h`, and the list of project notes.

> [!question] Self-test
> 1. Explain **Clock chain: crystal, CCLK and PCLK** in your own words.
> 2. What goes wrong on an MCU when **GPIO register model** is handled carelessly?
> 3. Give one embedded example of **PINSEL: choose what a pin does**.
> 4. How would you test **delay.h: shared 1-second delay** on the bench?

## Related

- [[GPIO]], [[Memory-Mapped IO]], [[Bitwise Operations]]
- [[Clock System]], [[Timers and Counters]], [[Memory Map and Buses]]
- [[Toolchains and IDEs]], [[Compilation Process]], [[HAL vs LL vs Bare-Metal]], [[Header Files and Modular Code]]
- [[Datasheets and Books]], [[0.Embedded C Index]], [[3. Peripherals and Communication Protocols]]
