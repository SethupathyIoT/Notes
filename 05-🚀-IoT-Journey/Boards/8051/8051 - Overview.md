---
title: "8051 - Overview"
type: project
tags: [embedded, 8051, at89c51, keil, proteus, microchip]
board: "8051 (AT89C51)"
source: "Embedded/8051"
status: done
created: 2026-11-03
difficulty: intermediate
date: 2026-11-05
cssclasses: [lab-note, project-note]
---

# 8051 - Overview

> [!abstract] Summary
> My 8051 notes are programs for the AT89C51. I wrote them in Keil C51 and ran them in Proteus.
> The projects go in this order: one LED, LED patterns, a button, logic gates, the 7-segment display, a traffic light, an LCD, a keypad calculator and motors.

## The chip

![[Attachments/at89c51_pinout.png]]

| Item | Value | Where I checked it |
|---|---|---|
| Flash program memory | 4 KB | `at89c51_ds.pdf`, features list |
| Flash endurance | 1,000 write/erase cycles | datasheet, features list |
| Program memory lock | three-level lock | datasheet, features list |
| Internal RAM | 128 bytes | datasheet, features list |
| I/O lines | 32, in four 8-bit ports (P0-P3) | datasheet, features list |
| Timers / counters | two, 16-bit (Timer 0 timing + Timer 1 counting) | datasheet, features list |
| Interrupt sources | six (two external, two timer, two serial) | datasheet, features list |
| Serial port | "programmable serial channel": one UART, full duplex | datasheet, page 1 description |
| Clock | 0 Hz to 24 MHz (fully static) | datasheet, features list and oscillator table; it also lists 3-24 MHz for normal parts |
| Current | P1/P2/P3: `VOL ≤ 0.45 V` at 1.6 mA; P0: `VOL ≤ 0.45 V` at 3.2 mA. Maximum sink current: 10 mA per pin, 15 mA per P1/P2/P3 port, 26 mA for P0, 71 mA total | [AT89C51 data sheet](https://ww1.microchip.com/downloads/en/DeviceDoc/doc0265.pdf) |
| Low-power modes | idle and power-down | datasheet, features list |

> [!warning] Nothing here was checked on hardware
> Every project has a Proteus design file (`.pdsprj`) in its `Design/` folder, so each one was simulated. I did not run any of them on a real chip.

### Pins I use the most

| Pin group | What I use it for | Notes |
|---|---|---|
| P2 | LEDs, 7-segment segments, LCD data | a whole byte at once: `P2 = 0xAA;` |
| P1 | LCD control (older files), traffic-light lamps | `sbit RS = P2^0;` names one bit |
| P3 | buttons, traffic-light lamps | has the internal pull-ups |
| `sbit name = Px^y;` | any single pin | Keil C51 keyword. `sbit led = P3^0;` makes `led` one bit of port 3 |
| `reg51.h` / `reg52.h` | headers | only define the port and SFR names, nothing else |

> [!tip] Writing a 1 releases a quasi-bidirectional pin
> The 8051 ports are "quasi-bidirectional". To read a pin that a switch pulls to GND, the code must first write 1 to that pin. Then the internal pull-up holds it high, and the switch pulls it to 0 when pressed.
> Writing 0 pulls the pin low. P0 has no internal pull-up when used as GPIO. The AT89C51 data sheet explains the port behavior.

## Toolchain

| Tool | What is in my folders | What it does |
|---|---|---|
| Keil µVision, C51 compiler | `.uvproj` (one per task), `.uvopt`, `Listings/`, `Objects/` | writes and compiles the C code, makes the `.hex` file |
| `reg51.h` / `reg52.h` | included in every file | Keil header with `P0`, `P1`, `P2`, `P3`, `TMOD`, `SCON`, `IE` and the other SFR names |
| `delay.h` | included in `LED/Task6`, `7Seg/Task7/test.c`, `16x2 Lcd/*`, `Keypad/*`, `Moter/Task 2`, `Moter/Task 3` | a small header with `delay_ms()`, `delay_s()`, `delay_us()` and `delay()`. **Its source is not in this folder**, so I cannot show how it counts time |
| Proteus | one `.pdsprj` per project in `Design/` | draws the LED, switch, 7-segment, LCD or motor and simulates the `.hex` |

> [!warning] Define what happens after initialization
> Many example programs return from `main()` after one pass. The effect depends on the toolchain's startup/runtime code; it does not mean the PC or SP becomes undefined. For a continuously running application, use an explicit main loop or a documented low-power/termination path. Confirm the selected Keil runtime behavior if a program intentionally returns.

> [!tip] Delay loops are not time
> The early delays are two nested loops:
> ```c
> void delay()
> {
>     int i,j;
>     for(i=0;i<=300;i++)
>         for(j=0;j<=300;j++);
> }
> ```
> The loop count is not a number of seconds. The 8051 runs one machine cycle in 12 clock periods, so the length depends on the crystal, the compiler and the chip. The later files use `delay_ms()` from `delay.h` instead, which is easier to read but I still cannot see how it is built.
> A real delay in firmware: run a timer, or run Keil C51 `_nop_()` a known number of times, or count loop passes after reading the code at the end of the assembly list.

## Projects

| # | Project | Folder (`Embedded/8051/`) | What it shows | Note |
|---|---|---|---|---|
| 1 | One LED, two files | `LED/CODE`, `LED/task1` | `sbit` pin, a delay, on and off | [[8051 - LED Patterns]] |
| 2 | LED patterns | `LED/Task2` to `LED/Task5` | whole-port patterns `0x01`, `0xAA`, `0xCC`, `0x0F` | [[8051 - LED Patterns]] |
| 3 | First button | `Button/Task1` | `if (switch == 0) led = 1;` with no loop | [[8051 - Buttons and Logic Gates]] |
| 4 | Logic gates in C | `Button/Task2` to `Task7` | `\|\|` is OR, `&&` is AND, a set/reset latch | [[8051 - Buttons and Logic Gates]] |
| 5 | 7-segment counting | `7Seg/Task1`, `Task2` | segment byte table, a simple counter | [[8051 - 7-Segment Display and Traffic Light]] |
| 6 | Two and four digit multiplexing | `7Seg/Task3` to `Task7`, `7Seg/test` | digit select plus segment data, 10 ms per digit | [[8051 - 7-Segment Display and Traffic Light]] |
| 7 | Traffic light | `7Seg/Task6` | two lamps on P1, two counters on the display | [[8051 - 7-Segment Display and Traffic Light]] |
| 8 | LCD text | `16x2 Lcd/Task1`, `16x2 Lcd/Task` | HD44780 in 8-bit mode, RS and EN on P2 | [[8051 - LCD and Keypad Calculator]] |
| 9 | Keypad on the LCD | `Keypad/Task1` | 4x3 keypad scan, prints the key | [[8051 - LCD and Keypad Calculator]] |
| 10 | Calculator | `Keypad/Task2` | 282 lines: two numbers, four operations, `sprintf` | [[8051 - LCD and Keypad Calculator]] |
| 11 | DC motor | `Moter/Task1` | one pulse on P2.0 | [[8051 - Motors (DC, Stepper, Servo)]] |
| 12 | Stepper motor | `Moter/Task 2` | wave drive, `0x01, 0x02, 0x04, 0x08` | [[8051 - Motors (DC, Stepper, Servo)]] |
| 13 | Servo motor | `Moter/Task 3` | 1 ms, 1.5 ms, 2 ms pulses with 20 ms period | [[8051 - Motors (DC, Stepper, Servo)]] |

## Learning order

```mermaid
flowchart LR
    A["LED<br/>sbit and P2"] --> B["LED patterns<br/>hex numbers"]
    B --> C["Button<br/>read a pin"]
    C --> D["Logic gates<br/>AND OR latches"]
    D --> E["7-segment<br/>shifted bits"]
    E --> F["Multiplexing<br/>two and four digits"]
    F --> G["Traffic light<br/>state sequence"]
    G --> H["LCD<br/>HD44780 commands"]
    H --> I["Keypad<br/>row and column scan"]
    I --> J["Calculator<br/>numbers and sprintf"]
    J --> K["Motors<br/>pulses and drivers"]
```

## Dates

The file dates show one week of work. The values below come from the files themselves.

| Date | Folder |
|---|---|
| 2025-09-19 | one empty `LED/Task2/design/ES.c` |
| 2025-09-27 | `LED/CODE/led1.c`, `LED/CODE/LED.c`, `LED/task1/Code/led.c`, `LED/Task2/code/led2.c`, `LED/Task3`, `LED/Task4`, `LED/Task5` |
| 2025-09-29 | `Button/Task1`, `Task2`, `Task3`, `Task5`, `Task6`, `Task7` |
| 2025-09-30 | `7Seg/Task1`, `Task2`, `Task3` |
| 2025-10-02 | `7Seg/Task4`, `7Seg/Task6` |
| 2025-10-03 | `7Seg/Task5`, `7Seg/Task7/Code/task.c` and `test.c` |
| 2025-10-04 | `16x2 Lcd/Task1`, `16x2 Lcd/Task`, `7Seg/test/test.c` |
| 2025-10-06 | `Moter/Task1`, `Moter/Task 2`, `Moter/Task 3` |
| 2025-10-11 | `Embedded/8051/test.c` |
| 2025-10-14 | `Embedded/8051/te.c` |

## Two files that are not 8051 programs

`te.c` and `test.c` sit next to the datasheet, outside the project folders. Both include `<pic.h>` and use the PIC registers `RC0`, `RD0`, `TRISB`, `PORTB`, `__CONFIG` and `__delay_ms`. They are PIC16F877A programs, not 8051 code, and both stop before they work:

- `test.c` sends a name and "Welcome" to an LCD. The loop ends with `for(j=0;j<=6;j++0)`, a `0` that is not a keyword. The second loop also writes `a[i]` but increments `j`, and `lcd()` uses `PORTB` for RS and EN while the data goes to `PORTC`.
- `te.c` is the keypad test on ports C and D. It also has unfinished parts.

They look like an early attempt at the PIC calculator before the real files in `Embedded/PIC`. See [[PIC - LCD and Keypad Calculator]].

## What I learned

- I learned that `sbit pin = P2^0;` gives a name to one pin, so the code reads like the wiring.
- I learned that `P3 = 0xFF;` writes a whole port at once, and that each bit of the number is one pin.
- I learned that the 8051 ports sink current better than they source it, so the LED cathode usually goes to the pin.
- I learned to keep firmware in an explicit main loop or another defined runtime state.
- I learned that my early `delay()` loops were not calibrated, and that a timer is the honest way to count time.

## Same idea on other boards

- [[PIC - Overview]]
- [[LPC2148 - Overview]]
- [[STM32 - Overview]]
- [[Pico - Overview]]
- [[ESP32 - Overview and Projects]]
- [[Same Task on Every Board]]

## Key Takeaways

- My 8051 notes are programs for the AT89C51.
- I wrote them in Keil C51 and ran them in Proteus.

> [!question] Self-test
> 1. Explain **Projects** in your own words.
> 2. What goes wrong on an MCU when **Learning order** is handled carelessly?
> 3. Give one embedded example of **Dates**.
> 4. How would you test **Two files that are not 8051 programs** on the bench?

## Related

- [[GPIO]], [[Timers and Counters]], [[Interfacing Sensors and Displays]]
- [[State Machines in Firmware]]
- [[Digital Electronics for Firmware]]
- [[1.1.Data Types and Fixed-Width Integers]], [[1.4.Control Flow]]
- [[Toolchains and IDEs]], [[Compilation Process]]
- [[02 Embedded C on 8051]]
- [[0.Embedded C Index]], [[00 - IoT Journey Index]], [[3. Peripherals and Communication Protocols]]
