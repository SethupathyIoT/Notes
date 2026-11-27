---
title: Peripherals and Protocols Index
tags: [index, moc, peripherals]
status: evergreen
difficulty: intermediate
date: 2026-11-18
aliases: [3. Peripherals and Communication Protocols, Peripherals Index]
---

# 🔌 Peripherals and Protocols

How MCU hardware connects to sensors, memory, displays, and other systems. Start with the peripheral blocks, learn the electrical and timing basics, then choose a protocol that fits the device and wiring.

## Core guides

- [[MCU Peripherals]] — on-chip memory, digital I/O, timing, analog, communication, and system-support blocks
- [[Data Movement and Event Handling]] — polling, interrupts, and DMA trade-offs
- [[Communication Fundamentals]] — serial timing, electrical signaling, and interface layers
- [[Communication Protocols]] — UART, SPI, I²C, 1-Wire, RS-485, CAN, USB, networking, and selection guidance
- [[I2C]] — detailed bus rules, addressing, ACK/NACK, and PIC example

## Board implementations and exercises

- [[PIC - I2C EEPROM]] · [[LPC2148 - I2C EEPROM]] · [[Pico - UART, I2C LCD and Wi-Fi]]
- [[PIC - SPI EEPROM]] · [[LPC2148 - SPI EEPROM]]
- [[PIC - UART]] · [[LPC2148 - UART]]
- [[PIC - ADC and Internal EEPROM]] · [[Pico - ADC and DHT11]]
- [[PIC - Timers, Interrupts and PWM]]

## Next study topics

- [ ] GPIO electrical limits and safe driver circuits
- [ ] UART baud-error calculation and buffering
- [ ] SPI multi-device wiring and timing checks
- [ ] ADC sampling, input settling, reference, and filtering
- [ ] DMA buffer ownership and cache handling
- [ ] Logic-analyzer workflow for UART, SPI, and I²C

```mermaid
flowchart LR
    A[MCU peripheral] --> B[Pin mux and GPIO]
    B --> C[Transceiver or level interface]
    C --> D[Wires and bus]
    D --> E[External device or network]
    E --> F[Application protocol]
```

> [!tip] Bring up one layer at a time
> Confirm power and pin routing first, then inspect the signal electrically, then check protocol framing and finally verify the application data.

> [!info] Sources
> Use the relevant MCU reference manual and peripheral/device datasheets for exact capabilities. Shared protocol references are linked in [[Communication Protocols]].
