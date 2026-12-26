---
title: "PIC - Overview"
type: project
tags: [embedded, pic, pic16f877a, midrange, mplab, xc8, proteus]
board: "PIC16F877A"
source: "Embedded/PIC"
status: done
created: 2026-11-03
difficulty: intermediate
date: 2026-11-05
cssclasses: [lab-note, project-note]
---

# PIC - Overview

> [!abstract] Summary
> One page for the PIC16F877A: what is inside the chip, which pins of the 40-pin PDIP package I use, how MPLAB and Proteus fit together, and which note holds which project.
> Every chip fact here comes from `pic16f877a datasheet.pdf` in the PIC folder.

## The chip

| Item                         | PIC16F877A                                                                  | Where in the datasheet  |
| ---------------------------- | --------------------------------------------------------------------------- | ----------------------- |
| Program memory               | **8K x 14 words** Flash                                                     | Device memory table     |
| Data memory (RAM)            | **368 x 8 bytes**, in 4 banks                                               | Device memory table     |
| Data EEPROM                  | **256 x 8 bytes**, 1,000,000 erase/write cycles, over 40 years              | Device memory table     |
| Instruction width            | 14 bits, 35 instructions, RISC                                              | Instruction set summary |
| I/O pins                     | 33, ports A, B, C, D and E                                                  | I/O section             |
| Analog inputs                | **8 channels**, **10-bit** ADC                                              | A/D section             |
| Timers                       | Timer0 (8-bit), Timer1 (16-bit), Timer2 (8-bit)                             | Timer sections          |
| Capture / Compare / PWM      | CCP1 and CCP2, PWM resolution max **10-bit**                                | CCP section             |
| Serial modules               | **MSSP** (SPI and I²C, master and slave) and **USART** (asynchronous or synchronous serial) | MSSP, USART |
| Comparators                  | 2 analog comparators and a voltage reference                                | Comparator section      |
| Speed                        | DC to **20 MHz**                                                            | device page             |
| Program memory in the family | 4K words (873A/874A) or 8K words (876A/877A)                                | device data sheet       |

> [!warning] "8K x 14" is words, not bytes
> The Flash holds 8192 words of 14 bits. In bytes that is 14 336, but the datasheet, the compiler and the programmer all count **words**. `13h` and `1FFFh` are the last locations of a 4K and an 8K device in words.
> Program memory is counted in 14-bit instruction words, while data RAM is counted in 8-bit bytes. Keep those units explicit when comparing capacities.

## Pinout

![[Attachments/pic16f877a_pinout.png]]

Ports on the 40-pin PDIP package, with the pins I use:

| Port  | Pins                                  | Notes for my code                                                                       |
| ----- | ------------------------------------- | --------------------------------------------------------------------------------------- |
| PORTA | RA0-RA5 = pins 2-7                    | RA0-RA3 are also **AN0-AN3**; RA4 is open drain                                         |
| PORTB | RB0-RB5 = pins 33-38, RB6/RB7 = 39/40 | RB0 is **INT**; RB6/RB7 are ICSP clock and data; RB3 is **PGM** when LVP is on          |
| PORTC | RC0-RC2 = 15-17, RC3-RC7 = 18, 23-26  | RC3=**SCL**, RC4=**SDA**; RC3=**SCK**, RC4=**SDI**, RC5=**SDO**; RC6=**TX**, RC7=**RX** |
| PORTD | RD0-RD7 = 19-22, 27-30                | keypad rows and LEDs                                                                    |
| PORTE | RE0-RE2 = 8-10                        | Digital I/O when configured for it; also PSP/analog functions                           |
| Power | VDD 11, 32; VSS 12, 31                | 5 V and ground, one 100 nF next to each VDD                                             |
| MCLR  | 1                                     | use a pull-up and reset network appropriate to the design; check ICSP/programmer guidance before adding a capacitor |
| OSC   | 13 OSC1, 14 OSC2                      | HS = 4-20 MHz crystal with 2 x 22 pF                                                    |

> [!warning] Port direction comes first
> `TRISx` has one direction bit per implemented pin: `1` is input and `0` is output. Check alternate analog/peripheral functions and configure those separately. Set direction before using the port as GPIO.
> Port B has weak internal pull-ups (off unless `OPTION_REG` RBPU is cleared). RB6 and RB7 are shared with ICSP and RB3 with LVP, so a pin used for a button on porta B can disturb programming.

> [!note] The config word
> `__CONFIG(0x3F3A);` encodes the configuration word at program-memory address `0x2007`. Decode the value against the exact device data sheet and compiler header before relying on it; `#pragma config` is the clearer XC8 form. The device data sheet calls it the Configuration Word.

## The toolchain

| Tool | What it does | Where in the folder |
|---|---|---|
| MPLAB 8 | the older IDE; project files `.mcp` and `.mcw` | almost every project: `led.mcp`, `button.mcp`, ... |
| MPLAB X | the newer IDE; project folders `*.X` with a `Makefile` | `test/led.X`, `COMMUNICATION/SPI/SPI WRITE/*.X` |
| HI-TECH C | compiler used by these MPLAB 8 projects: `#include <pic.h>`, `__CONFIG(...)`, `__delay_ms` | older `.c` files |
| XC8 | compiler used by the newer MPLAB X project: `#include <xc.h>`, `#pragma config` | `test/led.X/led.c` only |
| Proteus 8 | the simulator; the project is a `.pdsprj` | `pic.pdsprj`, `fan.pdsprj`, the rest |

`software/PICkit3-re` is **not** a firmware project. It is a workspace where the PICkit3 programmer installer was opened and analysed: the extracted `payload`, an `inventory.json`, the .NET code decompiled into `src/PICkit3.decompiled.cs`, and a `port/` folder with a `99-pickit3.rules` udev rule and `pk3tool` command line. It helps program the chip from Linux; it does not run on the chip.

## The projects

| Project                                      | What it does                              | Note                                  |
| -------------------------------------------- | ----------------------------------------- | ------------------------------------- |
| `LED/Task1`                                  | port B blinks                             | [[PIC - LED, Buttons and 7-Segment]]  |
| `Button/Task1`, `Task2`                      | RD0 drives port B                         | [[PIC - LED, Buttons and 7-Segment]]  |
| `7seg/7seg.c`                                | one digit, 0 to 9                         | [[PIC - LED, Buttons and 7-Segment]]  |
| `7seg/Task2` inc\|\|dec                      | two buttons count up and down             | [[PIC - LED, Buttons and 7-Segment]]  |
| `7seg/Task3` 0to99                           | two digits multiplexed                    | [[PIC - LED, Buttons and 7-Segment]]  |
| `7seg/Task 4` 0 to 9999                      | four digits multiplexed                   | [[PIC - LED, Buttons and 7-Segment]]  |
| `7seg/Task5` traffic                         | traffic light with a counter              | [[PIC - LED, Buttons and 7-Segment]]  |
| `16x2 lcd/Task1 lcd name print`              | name on an LCD                            | [[PIC - LCD and Keypad Calculator]]   |
| `LCD/lcd.c`, `LCD/Task 1`                    | working LCD, then one over the USART      | [[PIC - LCD and Keypad Calculator]]   |
| `KEYPAD/Task`                                | 4x3 keypad prints on the LCD              | [[PIC - LCD and Keypad Calculator]]   |
| `KEYPAD/Task1`                               | 4x4 calculator                            | [[PIC - LCD and Keypad Calculator]]   |
| `TIMER/TIMER 0/TASK1 DELAY`                  | Timer0 1:256 delay                        | [[PIC - Timers, Interrupts and PWM]]  |
| `TIMER/TIMER 0/TASK 2`                       | Timer1 16-bit delay                       | [[PIC - Timers, Interrupts and PWM]]  |
| `INT/TASK1` int.c, int - Copy.c              | RB0/INT interrupt                         | [[PIC - Timers, Interrupts and PWM]]  |
| `PWM/pwm.c`, `PWM/pwm INC and DEC`           | CCP1 PWM, duty by keys                    | [[PIC - Timers, Interrupts and PWM]]  |
| `moter/Task1` dc.c                           | DC motor pulse on RB0                     | [[PIC - Motors (DC, Stepper, Servo)]] |
| `moter/Task2` step.c                         | stepper, wave drive RB0-RB3               | [[PIC - Motors (DC, Stepper, Servo)]] |
| `moter/Task3` servo.c                        | servo 0-90-180                            | [[PIC - Motors (DC, Stepper, Servo)]] |
| `ADC/task1 pot with lcd`                     | pot value on the LCD                      | [[PIC - ADC and Internal EEPROM]]     |
| `EEPROM/task1`, `task 2 write`, `task3 READ` | data EEPROM write and read                | [[PIC - ADC and Internal EEPROM]]     |
| `UART/SEND 1 Let`, `UART/recive`             | USART send and receive                    | [[PIC - UART]]                        |
| `COMMUNICATION/2_TRANSMIT`                   | a key sends one of two strings            | [[PIC - UART]]                        |
| `COMMUNICATION/EEPROM with uart`             | each received byte to EEPROM, echo on LCD | [[PIC - UART]]                        |
| `COMMUNICATION/i2c/**`                       | I2C EEPROM: send, read, button            | [[PIC - I2C EEPROM]]                  |
| `COMMUNICATION/Multislave`                   | three EEPROM addresses                    | [[PIC - I2C EEPROM]]                  |
| `COMMUNICATION/SPI/**`                       | SPI EEPROM write                          | [[PIC - SPI EEPROM]]                  |
| `notes/`, `CAL/`, `Project Backups/`         | scratch files and backups                 | not a project                         |

File dates run from **2025-10-08** (the oldest ADC and LED files) to **2025-11-05** (last edits under `software/`).

## What the chip cannot do

1. No hardware multiply or divide of 16 bits: `a * 10` is a few instructions and a shift.
2. One interrupt vector for all sources: every handler must test its own flag.
3. The 8-level hardware stack is the limit of nested calls; `sprintf` and the LCD driver together may use several.
4. No DMA and no 32-bit registers.

## What I learned

- I learned that the chip name carries the memory: 877A is 8K words of Flash, 368 bytes of RAM and 256 bytes of data EEPROM.
- I learned that an 8-bit chip of 2003 still has a 10-bit ADC, two CCPs and a USART.
- I learned that the config word is a table, and every bit has a name.
- I learned that `TRISx` is the direction and `PORTx` is the level, and that reset makes all of them inputs.
- I learned to check the crystal on the board before I trust a `__delay_ms`.

## Same idea on other boards

- [[8051 - Overview]]
- [[LPC2148 - Overview]]
- [[STM32 - Overview]]
- [[Pico - Overview]]
- [[ESP32 - Overview and Projects]]

## Key Takeaways

- Every chip fact here comes from `pic16f877a datasheet.pdf` in the PIC folder.

> [!question] Self-test
> 1. Explain **The projects** in your own words.
> 2. What goes wrong on an MCU when **What the chip cannot do** is handled carelessly?
> 3. Give one embedded example of **What I learned**.
> 4. How would you test **Same idea on other boards** on the bench?

## Related

- [[GPIO]]
- [[06 PIC16F877A]]
- [[Datasheets and Books]]
- [[0.Embedded C Index]], [[00 - IoT Journey Index]], [[Same Task on Every Board]]
