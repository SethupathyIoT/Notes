---
title: "01 - STM32 - Overview"
aliases: ["STM32 - Overview"]
type: project
tags: [embedded, stm32, stm32f411, stm32f446, stm32f103, nucleo, blue-pill, cubeide, keil, cmsis, hal]
board: "STM32F411RE Nucleo"
source: "Embedded/STM32"
status: done
created: 2026-11-03
difficulty: advanced
date: 2026-11-05
cssclasses: [lab-note, project-note]
---

# STM32 - Overview

> [!abstract] Summary
> My STM32 code runs on three boards: the Nucleo-F411RE (most projects), the Nucleo-F446RE and a Blue Pill (STM32F103C8). I started with register code in Keil, moved to STM32CubeIDE, wrote my own GPIO driver, and then used ST's HAL for UART, I2C, SPI and CAN.
> This note covers the boards, the pins I use, the tools, the clock setups, my own written notes and the list of project notes.

## Hardware and wiring

### The three boards

| Item                 | Nucleo-F411RE                           | Nucleo-F446RE                    | Blue Pill                          |
| -------------------- | --------------------------------------- | -------------------------------- | ---------------------------------- |
| Chip                 | STM32F411RE                             | STM32F446RE                      | STM32F103C8                        |
| Core                 | Cortex-M4 with FPU                      | Cortex-M4 with FPU               | Cortex-M3                          |
| Clock in my projects | 16 MHz (no clock code) or 100 MHz (PLL) | 180 MHz                          | 72 MHz                             |
| Flash / RAM          | 512 KB / 128 KB                         | 512 KB / 128 KB                  | 64 KB / 20 KB                      |
| User LED             | LD2 = PA5, high = on                    | LD2 = PA5                        | PC13, low = on                     |
| User button          | B1 = PC13, low when pressed             | B1 = PC13                        | none (only reset)                  |
| Debugger             | ST-LINK on the board                    | ST-LINK on the board             | external ST-LINK on the SWD pins   |
| Used for             | almost every project                    | CAN, I2C LCD, I2C board-to-board | CAN, SPI master, EXTI, RS-485, LED |

Some words used in all STM32 notes:

- **HSI** is the 16 MHz RC oscillator inside the chip. After reset the chip runs from it.
- **HSE** is an external clock. The Nucleo gets 8 MHz from its ST-LINK chip. The Blue Pill has an 8 MHz crystal.
- **PLL** (phase-locked loop) multiplies a clock. It makes 100 MHz from 16 MHz or 8 MHz.
- **RCC** (reset and clock control) is the block that turns peripheral clocks on and off. A peripheral does not work until its RCC enable bit is 1.
- **CMSIS** is ARM's standard for Cortex-M software. In my code it means the device headers (`stm32f411xe.h`, `stm32f4xx.h`) that give every register a name, such as `GPIOA->MODER`.
- **HAL** (hardware abstraction layer) is ST's driver library on top of the registers, with functions such as `HAL_GPIO_WritePin()`. See [[HAL vs LL vs Bare-Metal]].

### Inside the STM32F411

![[Attachments/stm32f411_block_diagram.png|700]]

The diagram shows why each peripheral has its clock bit in a different RCC register:

| Bus                | Peripherals in my projects                | Clock enable register |
| ------------------ | ----------------------------------------- | --------------------- |
| AHB1               | GPIOA to GPIOE, GPIOH                     | `RCC->AHB1ENR`        |
| APB1 (max 50 MHz)  | TIM2, TIM5, USART2, I2C1, I2C3, SPI2, PWR | `RCC->APB1ENR`        |
| APB2 (max 100 MHz) | TIM1, USART1, ADC1, SPI1, SYSCFG          | `RCC->APB2ENR`        |

### Nucleo-F411RE pins in my projects

![[Attachments/nucleo_f411re_arduino_headers.png|650]]

![[Attachments/nucleo_f411re_morpho_headers.png|750]]

| Signal | Pin | Header pin | Notes |
|---|---|---|---|
| LD2 (green LED) | PA5 | D13 | high = on |
| B1 (blue button) | PC13 | CN7 pin 23 | low when pressed. My course notes say the board has an external pull-up on it |
| USART2 TX / RX | PA2 / PA3 | D1 / D0 | connected to the ST-LINK virtual COM port, so the PC sees it over the USB cable |
| USART1 TX / RX | PA9 / PA10 | D8 / D2 | not on the USB cable. Needs a 3.3 V USB-serial adapter |
| I2C1 SCL / SDA | PB8 / PB9 | D15 / D14 | needs pull-up resistors |
| I2C3 SCL / SDA | PA8 / PC9 | D7 / CN10 pin 1 | HAL I2C projects |
| SPI2 SCK / MISO / MOSI | PB10 / PC2 / PC3 | D6 / CN7 pin 35 / CN7 pin 37 | HAL SPI projects |
| TIM1 channel 1 (PWM) | PA8 | D7 | Keil PWM projects |
| ADC1 channel 0 | PA0 | A0 | ADC projects |
| CAN1 RX / TX | PA11 / PA12 | CN10 pins 14 / 12 | used on the Nucleo-F446RE, which has the same header layout |
| SWD (debugger) | PA13 / PA14 | CN7 pins 13 / 15 | the ST-LINK uses them. Do not change their mode |

### Blue Pill pins in my projects

| Signal | Pin | Used in |
|---|---|---|
| LED | PC13 | CAN receiver (low = on) |
| CAN RX / TX | PA11 / PA12 | all CAN projects. The same pins carry USB, so CAN and USB cannot be used together on this chip |
| SPI1 SCK / MISO / MOSI, CS | PA5 / PA6 / PA7, PB0 | SPI master |
| USART2, USART3 | PA2 / PA3, PB10 / PB11 | RS-485 setup |
| EXTI input, LED output | PB10, PB11 | EXTI test |
| SWD | PA13 / PA14 | external ST-LINK |

## Tools and files

| Tool | Files in the folders | What I used it for |
|---|---|---|
| Keil µVision 5 with Arm Compiler 6 (the build logs say "V6.24") | `.uvprojx`, `.uvoptx`, `MDK-ARM/` | my first register programs in `Embedded/STM32/code/CMSIS` (Feb to Apr 2026) |
| STM32CubeMX | `.ioc` | choose pins and clocks, then generate `main.c` with the `MX_..._Init()` functions |
| STM32CubeIDE (Eclipse with GCC) | `.project`, `.cproject`, `.launch`, `Debug/`, `Release/` | every project from Apr 2026. The SPI_EEPROM build output names the compiler "GNU Tools for STM32 14.3" |
| CMSIS device headers | `stm32f411xe.h`, `stm32f4xx.h` | register names for bare-metal code |
| STM32 HAL | `Drivers/STM32F4xx_HAL_Driver`, `Drivers/STM32F1xx_HAL_Driver` | the HAL projects (from Aug 2026) |
| VS Code with CMake | `Github/Code/VS/led` (`CMakeLists.txt`) | one CubeMX project exported for CMake. It has no code of my own |

> [!warning] CubeMX keeps only the code inside USER CODE blocks
> When I change the `.ioc` file and generate code again, CubeMX rewrites `main.c`. It keeps only the text between `/* USER CODE BEGIN ... */` and `/* USER CODE END ... */`. Everything else is replaced.
> Some of my projects have code outside these blocks, so a new code generation would delete it:
> - `SPI_EEPROM`: the `#include` lines, the function prototypes, the `EEPROM_WriteString()` call and the read loop.
> - `UART_Transmite` and `UART_REC_INIT`: the loop code sits between `USER CODE END WHILE` and `USER CODE BEGIN 3`, which is not a protected area.
> - `BluePill_SPI_Transmite`: the whole loop. The `BEGIN WHILE` and `END WHILE` markers are gone.
> - `I2C_olded`, `I2C_EEPROM_RW_INIT`, `Bluepill/HAL/I2C_EEPROM_READ`, `CAL_rec_BLUE`, `CAN_Transmite_f44re`: the `#include <stdio.h>` and `#include <string.h>` lines.
> - `I2c_16x2_HAL`: `main.c` has no USER CODE markers at all.
>
> Safe places: `Includes`, `PV` (variables), `PFP` (prototypes), `0` (functions before `main()`), `2` (after the init calls), `WHILE` (top of the loop), `3` (end of the loop) and `4` (functions after `main()`).

## Clock setups in my projects

SYSCLK = (input clock / M) × N / P. M, N and P are fields of `RCC->PLLCFGR`. The full math is in [[STM32 - Clock, SysTick and Timers]].

| Setup | Used in | Input | M, N, P | SYSCLK | APB1 | APB2 |
|---|---|---|---|---|---|---|
| no clock code | most bare-metal projects | HSI 16 MHz | PLL off | 16 MHz | 16 MHz | 16 MHz |
| `pll.c` | `Github/Code/SySTick` | HSI 16 MHz | 16, 400, 4 | 100 MHz | 50 MHz | 100 MHz |
| `clock_100mhz()` | `New_Final/PLL_100MHZ` | HSE 8 MHz from the ST-LINK | 4, 100, 2 | 100 MHz | 50 MHz | 100 MHz |
| CubeMX, F411 | `Timer` and most HAL projects | HSI 16 MHz | 8, 100, 2 | 100 MHz | 50 MHz | 100 MHz |
| CubeMX, F411, HSE | `SPI_Dot_Matrix` | HSE 8 MHz | 4, 100, 2 | 100 MHz | 50 MHz | 100 MHz |
| CubeMX, F411 | `F411re_SPI_REC` | HSI 16 MHz | 8, 72, 2 | 72 MHz | 36 MHz | 72 MHz |
| CubeMX, F446 | the F446RE projects | HSI 16 MHz | 8, 180, 2, plus over-drive mode | 180 MHz | 45 MHz | 90 MHz |
| CubeMX, F103 | the Blue Pill projects | HSE 8 MHz crystal | PLL × 9 | 72 MHz | 36 MHz | 72 MHz |

Every delay loop, timer prescaler, baud rate and I2C setting depends on these numbers. Many of my bugs came from code written for one clock and run at another.

## My written notes

| File (in `Embedded/STM32/`) | What it covers |
|---|---|
| `Doc/Own_Notes/ARM Cortex-M4 Core Architecture_ An In-Depth Analysis.docx` | Cortex-M4 features on the F411 (100 MHz, FPU, MPU, ART accelerator), thread and handler modes, registers R0 to R15, MSP and PSP stacks, AAPCS, the vector table, memory sections and the startup file. |
| `Doc/Own_Notes/Chapter 2_ RCC Clock System Deep Dive.docx` | The four clock sources (HSE, HSI, LSE, LSI), the main PLL and the audio PLL, bus domains, reset types and low-power modes. |
| `Doc/Own_Notes/Chapter 3_ General Purpose Input_Output (GPIO) Architecture and Configuration.pdf` | GPIO electrical facts (1.7 to 3.6 V, 5 V tolerant pins), port addresses and alternate function mapping. |
| `Doc/Own_Notes/Chapter 4_ UART Full Stack.docx` | USART features of the F411, the build stages, memory sections for buffers, and polling vs interrupt vs DMA. |
| `Doc/Own_Notes/I2C Protocol Theory and STM32F411 Implementation Guide.docx` | Open-drain bus, 100 and 400 kHz modes, the I2C1 to I2C3 addresses, and the register sequence (START, SB, ADDR cleared by reading SR1 then SR2, TXE). |
| `Doc/Own_Notes/Technical Report_ STM32F411 Serial Peripheral Interface (SPI) Integration.docx` | SPI features (5 SPI/I2S blocks, 50 Mbit/s), compiler flags, startup, NSS handling and AAPCS. |
| `STM32F411RE Course Notes.docx` | One large reference that joins the chapter notes, the course sessions, the datasheet and RM0383: core, clocks, GPIO, EXTI, timers, ADC, DMA, UART, I2C, SPI, watchdogs and the Nucleo board. |
| `Doc/I2C.odt` | A short I2C cheat sheet: pins, CCR = PCLK1 / (2 × speed) = 80, TRISE = 17, the master transmit and single-byte receive sequences, common mistakes and the EEPROM write steps. |
| `Notes/DAY*.pdf` (the same 24 files are also in `Doc/stm32/`) | The course slides, DAY1 to DAY26. DAY20 and DAY24 are missing. |

What the course days cover (from the table in my course notes):

| Days | Topics |
|---|---|
| 1 to 5 | skills and the lab kit (Nucleo, logic analyser, ESP8266, DHT11, ADXL345), MCU vs MPU and other chips, ARM cores, IDEs and debugging |
| 6 to 7 | GPIO theory, then a lab: LED and push-button in CubeIDE |
| 8 to 13 | memory map and buses, stack and AAPCS, exceptions and the NVIC, toolchain by hand, linker scripts, fault handlers |
| 14 to 17 | UART transmit and receive, interrupts vs polling with EXTI, SysTick delays |
| 18 to 19 | a small cooperative scheduler on SysTick |
| 21 to 26 | 16x2 LCD, PWM, I2C with the ADXL345 accelerometer, SPI |

Reference documents in the folders:

| Document | Path |
|---|---|
| RM0383 reference manual (all F411 registers) | `Embedded/STM32/Doc/stmicroelectronics.pdf` |
| STM32F411xC/xE datasheet (pins, alternate functions, electrical data) | `Embedded/Books/stm32f411re.pdf` (the same file is in `Embedded/STM32/Doc/`) |
| Nucleo-64 data brief | `Embedded/STM32/Doc/nucleo-f411re.pdf` |
| Cortex-M4 processor datasheet | `Embedded/STM32/Doc/Arm Cortex-M4 Processor Datasheet.pdf` |
| ST's STM32CubeF4 package (HAL, CMSIS, examples) | `Embedded/STM32/CMSIS_Driver/STM32CubeF4-master` |

More books and datasheets: [[Datasheets and Books]].

## Projects

Paths are relative to `Embedded/STM32/` unless they start with `STM32/` (the top-level `STM32` folder).

> [!info] Planned project notes
> Some rows link to planned project notes that are not written yet. They are kept here as the next-step list; a link becomes active when the note is created.

| Note | Main folders | File dates | What it covers |
|---|---|---|---|
| [[STM32 - Bare-Metal GPIO]] | `code/CMSIS/1.led` to `4.lcd`, `code/Cube_IDE/STM32/Led_Blink`, `Button_with_led`, `IDR_senosr`, `Github/Code/LED_Blink`, `Button_interface`, `driver_CMSIS`, `linux`, `LCD_16X2` | Feb to Oct 2026 | LED, buttons, 7-segment digit, 16x2 LCD, sensor input |
| [[STM32 - Arduino-Style GPIO Driver]] | `Github/Code/Driver_GPIO`, `driver_GPIO_Arduino`, `driver_GPIO_Arduino2_advanced` | Jul 2026 | my own `pinMode()` and `digitalWrite()` driver |
| [[STM32 - Clock, SysTick and Timers]] | `Github/Code/SySTick`, `SysTick`, `Systick_lib`, `UART`, `Timer2_delay`, `Github/New_Final/PLL_100MHZ`, `code/Cube_IDE/STM32/UART_FULL_Duplex`, `Timer_lib`, `Timer`, `code/CMSIS/SYSTiCK`, `Timmer`, `PWM` | Mar to Oct 2026 | PLL to 100 MHz, SysTick, TIM2 and TIM5 delays, TIM1 PWM |
| [[STM32 - EXTI Interrupts]] | `code/CMSIS/INT`, `Github/Code/CMSIS_init_testing`, `STM32/HAL_Bluepill/EXIT` | Mar to Jul 2026 | button interrupts on PC13 and PB10 |
| [[STM32 - UART, printf and RS-485]] | `code/CMSIS/protocols/UART`, `code/Cube_IDE/STM32/Serial_print`, `UART_send`, `I2C_SENSOR_UART_DEBUG`, `code/STM32_HAL/UART_*`, `RS485` | Mar to Sep 2026 | register UART, `printf()`, HAL polling and interrupts, RS-485 setup |
| [[STM32 - ADC]] | `code/CMSIS/ADC`, `code/Cube_IDE/STM32/DHT11` | Mar to May 2026 | potentiometer on PA0, value on an LCD, LED brightness |
| [[STM32 - I2C (EEPROM and LCD)]] | `code/CMSIS/protocols/I2C`, `code/Cube_IDE/STM32/I2c_*` and `I2C_*`, `code/STM32_HAL/I2C_*`, `Bluepill/HAL/I2C_EEPROM_READ`, `code/HAL_CAN/I2c_16x2_HAL` | Mar to Aug 2026 | 24-series EEPROM, PCF8574 LCD backpack, STM32 to ESP32 |
| [[STM32 - SPI (EEPROM, MAX7219, Board-to-Board)]] | `code/STM32_HAL/SPI_EEPROM`, `SPI_Dot_Matrix`, `BluePill_SPI_Transmite`, `F411re_SPI_REC` | Aug 2026 | 25-series EEPROM, LED matrix, Blue Pill to Nucleo |
| [[STM32 - CAN Bus]] | `code/HAL_CAN/CAL_rec_BLUE`, `CAN_Transmite_f44re`, `STM32/can`, `STM32/cantest`, `code/STM32_HAL/CAN_Test_blue` | Jul to Aug 2026 | Blue Pill and F446RE talking over CAN at 500 kbit/s |

Start with the numbered [[00 - STM32 Projects Index|STM32 projects sequence]]: LED blink, button debounce, then EXTI interrupts.

My path through these folders:

```mermaid
flowchart LR
    A["Keil + CMSIS<br/>Feb-Apr 2026"] --> B["CubeIDE bare-metal<br/>Apr-May 2026"]
    B --> C["Own GPIO driver, SysTick, PLL<br/>Jul 2026"]
    C --> D["HAL: UART, I2C, SPI, CAN<br/>Jul-Aug 2026"]
    D --> E["RS-485 setup, PLL rewrite<br/>Sep-Oct 2026"]
```

### Other folders

- `STM32/Github/STM32/*` has the same `Core` files as `Embedded/STM32/code/Cube_IDE/STM32/*`, so I skip the copies.
- `STM32/Led`, `STM32/Use_me` and `STM32/GPIO_DRIVER` are copies of the Led_Blink program. `code/Cube_IDE/STM32/copyme` is one more copy, and `copy_me` has an empty `main.c`.
- `Github/Code/led`, `use_me`, `PLL`, `Github/New_Final/use_me` and `STM32_LED_Blink` are templates with an empty `main()`.
- `Embedded/STM32/STM32_cmsis/*` has only Eclipse `.project` files.
- `Github/Code/HAL/Protocol/UART` has only IDE metadata. `FreeRTOS/` and `Temp/` are empty.
- `code/CMSIS/Stm32Bare.zip` and `code/CMSIS/protocols/I2C/I2C.zip` are backups of the Keil projects.
- `code/STM32_HAL/LED`, `code/HAL/Bluepill/HAL/LED` and `STM32/HAL_Bluepill/LED` are small HAL LED programs. They are listed in [[STM32 - Bare-Metal GPIO#HAL versions of the same tasks]].

## Issues found

> [!bug] Folder names that do not match the code
> Several folders were reused or renamed, so the name says something else than the code does:
> - `code/Cube_IDE/STM32/DHT11` reads ADC1 on PA0. It has no DHT11 code ([[STM32 - ADC]]).
> - `code/Cube_IDE/STM32/UART_FULL_Duplex` toggles PA5 with TIM2. It has no UART code ([[STM32 - Clock, SysTick and Timers]]).
> - `code/Cube_IDE/STM32/Timer` is a CubeMX project with no timer and no code of my own.
> - `Github/Code/UART` turns PA5 on once. It has no UART code.
> - `code/Cube_IDE/STM32/I2C_SENSOR_UART_DEBUG` only sends text on USART1. It uses no I2C.
> - `code/Cube_IDE/STM32/I2c_EEPROM_LED` drives an I2C LCD, not an LED.
> - `Embedded/STM32/Bluepill/HAL/I2C_EEPROM_READ` is an STM32F411 project in a Blue Pill folder.
> - `code/HAL_CAN/I2c_16x2_HAL` is an I2C LCD project inside the CAN folder.
> - `STM32/HAL_Bluepill/EXIT` is about EXTI (external interrupt).
>
> Clear names save time when I look for a project later.

## What I learned

- I learned that every peripheral needs its RCC clock bit before its registers work.
- I learned to check which clock (16 MHz HSI or 100 MHz PLL) a delay, prescaler or baud value assumes.
- I learned that the Nucleo's USART2 reaches the PC through the ST-LINK USB cable, and USART1 needs a separate adapter.
- I learned that CubeMX keeps only the code inside USER CODE blocks.
- I learned the same tasks three times (registers, my own driver, HAL), so I know what the HAL does underneath.

## Same idea on other boards

- [[8051 - Overview]]
- [[PIC - Overview]]
- [[LPC2148 - Overview]]
- [[Pico - Overview]]
- [[ESP32 - Overview and Projects]]
- [[Same Task on Every Board]]

## Key Takeaways

- My STM32 code runs on three boards: the Nucleo-F411RE (most projects), the Nucleo-F446RE and a Blue Pill (STM32F103C8).
- I started with register code in Keil, moved to STM32CubeIDE, wrote my own GPIO driver, and then used ST's HAL for UART, I2C, SPI and CAN.
- This note covers the boards, the pins I use, the tools, the clock setups, my own written notes and the list of project notes.

> [!question] Self-test
> 1. Explain **Tools and files** in your own words.
> 2. What goes wrong on an MCU when **Clock setups in my projects** is handled carelessly?
> 3. Give one embedded example of **My written notes**.
> 4. How would you test **Projects** on the bench?

## Related

- [[03 STM32 Cortex-M4]], [[2. Microcontroller Architecture]], [[Microcontroller vs Microprocessor]]
- [[Memory Map and Buses]], [[Clock System]], [[Flash, SRAM and EEPROM]], [[Memory-Mapped IO]]
- [[HAL vs LL vs Bare-Metal]], [[Writing a Peripheral Driver]], [[Toolchains and IDEs]], [[Compilation Process]]
- [[3. Peripherals and Communication Protocols]], [[5. Debugging and Tools]], [[Datasheets and Books]], [[0.Embedded C Index]]


## Recommended learning order

Follow these notes in sequence. Each note prepares you for the next one.

1. [[02 - STM32 - Clock, SysTick and Timers]] — understand RCC, HSI/HSE, PLL, bus clocks and basic timing first.
2. [[03 - STM32 - GPIO Architecture and Registers]] — learn the GPIO hardware, all ten registers, pin modes and electrical behaviour.
3. [[04 - STM32 - Bare-Metal GPIO]] — practise configuring pins, blinking LEDs, reading buttons and writing register-level code.
4. [[05 - STM32 - EXTI Interrupts]] — build on GPIO input and learn SYSCFG, EXTI, NVIC, edge detection and interrupt handlers.

Start with this overview to identify your exact STM32 board, pinout, tools and clock configuration. Then follow steps 1 to 4 above.

> [!tip] Learning rule
> Do not just read the code. For each topic, explain what each register does, predict the pin behaviour, build it on the Nucleo-F411RE, and verify the result with the oscilloscope or debugger.
