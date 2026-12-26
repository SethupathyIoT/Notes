---
title: Same Task on Every Board
type: index
tags: [reference, boards, exercises, index]
status: evergreen
date: 2026-11-17
---

# Same Task on Every Board

This index groups existing board projects that teach similar ideas. “Comparable” means the learning goal overlaps; it does not mean the wiring, voltage, pin mapping, peripheral, or code can be copied between boards.

## GPIO, buttons, and LEDs

- 8051: [[8051 - Buttons and Logic Gates]], [[8051 - LED Patterns]]
- PIC16F877A: [[PIC - LED, Buttons and 7-Segment]]
- LPC2148: [[LPC2148 - GPIO, 7-Segment and Traffic Light]]
- STM32F411: [[STM32 - Bare-Metal GPIO]]
- RP2040: [[Pico - GPIO, Buttons and Interrupts]]

## 7-segment displays

- 8051: [[8051 - 7-Segment Display and Traffic Light]]
- PIC16F877A: [[PIC - LED, Buttons and 7-Segment]]
- LPC2148: [[LPC2148 - GPIO, 7-Segment and Traffic Light]]
- RP2040: [[Pico - 7-Segment and LED Patterns]]

## Character LCDs and keypads

- 8051: [[8051 - LCD and Keypad Calculator]]
- PIC16F877A: [[PIC - LCD and Keypad Calculator]]
- LPC2148: [[LPC2148 - LCD]] (LCD project; no keypad calculator in this track)
- RP2040: [[Pico - UART, I2C LCD and Wi-Fi]] (I2C LCD project; no keypad calculator in this track)

## Motors and timing

- 8051: [[8051 - Motors (DC, Stepper, Servo)]]
- PIC16F877A: [[PIC - Motors (DC, Stepper, Servo)]]
- LPC2148: [[LPC2148 - PLL, Timer and Servo]]
- PIC16F877A timers, interrupts, and PWM: [[PIC - Timers, Interrupts and PWM]]
- STM32F411 timers and external interrupts: [[STM32 - Clock, SysTick and Timers]], [[STM32 - EXTI Interrupts]]
- RP2040 button interrupts: [[Pico - GPIO, Buttons and Interrupts]]

## UART and EEPROM buses

- UART: [[LPC2148 - UART]], [[PIC - UART]], [[Pico - UART, I2C LCD and Wi-Fi]]
- I²C EEPROM: [[LPC2148 - I2C EEPROM]], [[PIC - I2C EEPROM]]
- SPI EEPROM: [[LPC2148 - SPI EEPROM]], [[PIC - SPI EEPROM]]

## How to compare them

1. Start with each board's overview and exact part number.
2. Compare the peripheral behavior and the learning objective.
3. Recheck pin mapping, logic voltage, current limits, clock setup, and device-specific timing before adapting code.
4. Treat simulator results and hardware results as separate evidence; a project note may not include a verified board test.
