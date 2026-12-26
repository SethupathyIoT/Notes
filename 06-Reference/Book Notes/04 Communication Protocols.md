---
title: "04 Communication Protocols"
type: reference
tags: [embedded, uart, i2c, spi, can, book-notes]
status: done
created: 2026-11-03
difficulty: beginner
date: 2026-11-05
cssclasses: [lab-note]
---

# [[Communication Protocols]] — General + UART/I2C/SPI In Depth

Tags: #embedded-systems #protocols #study-notes
Sources: general + Pont Sem8 (RS-232 verified) + DAY14–16/22–26 (F411 verified).
Rule honored: general concept first, MCU specifics second, never mixed.

## UART (general)
- Async serial: TX, RX, GND common. Frame 8N1 = Start(0) + 8 data LSB-first +
  optional parity + Stop(1). Full duplex (separate TX/RX). Both ends run matched
  clocks re-synced per Start bit.
- Baud: 9600 safe default; set {75…115200+}. Mismatch → framing errors; async
  tolerance ≈ ±2%. Errors: framing, parity, overrun (unread before next byte),
  noise, break (line held low).
- Flow control: RTS/CTS hardware, XON/XOFF software. Ring buffers decouple ISR
  vs task; receive state machines parse frames without blocking.
- Levels (never mix): TTL/CMOS (0/5 V or 0/3.3 V, MCU pins, USB-to-UART
  CP2102-class) vs RS-232 (±12 V, PC COM, needs Max232/233) vs RS-485
  differential A/B (multidrop, long distance). Cross TX→RX, share GND.
- Uses: GPS/GSM modules (AT commands), bootloader + debug console + logging,
  PC telemetry. Debug: scope bit width = 1/baud; check baud, GND, TX/RX swap,
  overrun flags first.

## UART book-verified (Pont 8051)
- TIA-232-F, ≤115/330 kbaud, 15 m+ (30 m modern), peer-to-peer, no HW error
  check. Thresholds +3/−3 V inverted, max ±15 V. Crystal mandatory (ceramic
  too unstable). `SCON=0x42`, T1 mode-2 auto-reload, portable TH1 formula,
  `TI=1` kick, 5 ms polled update with timeout guards; printf() discouraged
  (blocks, no timeouts).

## UART F411-verified
PA2 AF07 → USART2, BRR 0x0683 @16 MHz/9600, TE/RE then UE.

## I2C (general)
- Two wires SDA/SCL, open-drain + pull-ups (idle HIGH). Start (SDA fall @SCL
  high), Stop (rise), Repeated START for combined write-then-read. 7-bit addr
  + R/W bit (10-bit rare). Byte = 8 bits + ACK/NACK per byte.
- Register devices: [START, addr+W, reg, RESTART, addr+R, data…, NACK, STOP].
  Clock stretching (slave holds SCL), arbitration (multi-master, SDA wired-AND).
- Pull-up sizing vs bus capacitance and speed (100 k/400 k/1 M/3.4 M modes).
  Failures: stuck SDA/SCL (slave mid-byte) → recovery = clock SCL till release
  + STOP; address conflicts; missing pull-ups (lines never rise).
- Devices: EEPROM, RTC, OLED, IMU (ADXL345), temp sensors. Logic-analyzer:
  decode addr/RW/ACK per byte.

## I2C F411-verified
100 kHz @PCLK1 16 MHz: CR2=16, CCR=80 (0x50), TRISE 17; GPIOB AF open-drain
pull-up; configure with PE=0. ADXL345 0x53; init FORMAT 4 g, POWER measure;
BurstRead 6 bytes from 0x32, ×0.0078 g/LSB.

## SPI (general)
- Four wires SCLK/MOSI/MISO/CS, full duplex shift registers both ends.
  CPOL (idle level) × CPHA (sample edge) = Modes 0–3; both sides must match.
  MSB-first default; CS per slave, timing: CS↓ → clocks → CS↑; multiple slaves
  = multiple CS (daisy-chain shifts through all).
- Speed to tens of MHz, short distance, no addressing/ACK. Setup/hold per
  datasheet; scope SCLK vs MOSI/MISO alignment per mode.
- Devices: Flash, TFT/OLED, SD, ADC/DAC, LoRa, W5500, IMU. DMA for streams;
  interrupt per-transfer-complete; polling only for bring-up.

## SPI F411-verified
NSS roles (slave in / master out-or-guard); CR1 mode bits; SR TXE/RXNE/BSY;
Tx-only/Rx-only modes.

## [[Communication Protocols#Comparison at a glance|UART vs I2C vs SPI]] + selection
- Wires: UART 3 (TX/RX/GND, point-to-point) · I2C 2 (bus, ~112 nodes) ·
  SPI 4+ (bus, CS per slave). Clock: async / shared SCL / master SCLK.
  Duplex: full / half / full. Speed: baud-bound / ≤3.4 M / tens of MHz.
  Distance: RS-232 15 m+ / RS-485 1 km+ / I2C cm-board / SPI cm-board.
- Choose: PC/console/GPS/GSM → UART. Many small sensors on 2 wires → I2C
  (watch capacitance + address map). Fast stream/display/flash → SPI (+DMA).
  Noisy multidrop → RS-485/Modbus; automotive → CAN; audio → I2S; network →
  Ethernet/TCP-IP/MQTT/HTTP (IoT phase).
- Failure cheat-sheet: UART garbage → baud/GND/swap/overrun. I2C NACK/hang →
  addr/pull-ups/stuck-bus recovery. SPI garbage → mode mismatch/CS timing.

## TODO
Loopback each (UART echo, I2C scan + WHO_AM_I, SPI loopback), capture all three
on logic analyzer, then build: UART terminal + I2C OLED + SPI Flash logger.

> [!question] Self-test
> 1. Explain **I2C F411-verified** in your own words.
> 2. What goes wrong on an MCU when **SPI (general)** is handled carelessly?
> 3. Give one embedded example of **SPI F411-verified**.
> 4. How would you test **[[Communication Protocols#Comparison at a glance|UART vs I2C vs SPI]] + selection** on the bench?
