---
title: "01 Embedded Fundamentals"
type: reference
tags: [embedded, fundamentals, book-notes]
status: done
created: 2026-11-03
difficulty: beginner
date: 2026-11-05
cssclasses: [lab-note]
---

# [[Embedded Systems Fundamentals]] — In Depth

Tags: #embedded-systems #study-notes #fundamentals
Sources: From Book - Embedded C — Seminar 1 (Pont v1.4a) + DAY1 slides. Full read 2026-09-12.
Prerequisites: none. Next: [[Digital Electronics]], [[C Programming Fundamentals]].

## 1. Definition (book-derived)
An embedded system is a computer inside a product that performs one dedicated
function, is hidden from the user, and interacts with the physical world via
sensors and actuators. Pont's anchor example: central-heating controller
(temperature sensor + user dial in, boiler drive out). DAY1 phrasing: hardware
+ software + mechanical parts for a specific task (printer, induction stove,
washing machine, wearable).

## 2. Embedded vs desktop vs IoT (book-derived + general)
- Desktop: OS to return to, many apps, user-facing. Firmware super-loop never
  returns — it loops until power is removed.
- IoT = embedded + network + cloud (telemetry, dashboards, OTA). Every IoT
  device is embedded; not every embedded device is IoT.

## 3. MCU vs MPU vs SoC vs DSP vs FPGA vs ASIC (book-derived)
- MCU: CPU + RAM + Flash + IO on chip. 8051 (32 IO, 256 B RAM, 64 KB ROM,
  3×16-bit timers, 9 interrupts), PIC16F877A, STM32F411.
- MPU: CPU only, external memory, runs Linux (Raspberry Pi class).
- SoC: full system on chip — ESP32-S3, TI OMAP (GPP + DSP, asymmetric multiprocessing).
- DSP: math on chip with MAC (TMS320C6000/2000), hard real-time streams.
- FPGA (Xilinx Coolrunner/ZYNQ): field-programmable; ASIC (Movidius): fixed silicon.
- Stack terms: firmware (Flash-resident bootable code), software (tasks/libs),
  hardware (MCU + crystal + reset + drivers), device driver (owns one
  peripheral), BSP (one board's adaptation), HAL (portable API), bare-metal
  (direct registers, no OS).

## 4. Real-time (book-derived + general)
- Pont evidence: super-loop cannot sample exactly every 2 ms when task duration
  varies; it also burns full power always. sEOS (Timer 2 tick: 60 ms demo,
  5 ms serial tasks) + PCON idle sleep fixes both.
- Hard real-time: miss = failure (airbag, boiler interlock). Soft: miss =
  degraded (display refresh). Firm (general): miss makes result useless.
- Determinism, latency (event→response), jitter (latency spread — grows if
  timer reloads forgotten or ISR runs long), throughput, response-time budget.
- Pont timeout law: never wait forever on a flag — ADC `while(ADCI==0)` and
  switch-release `while(pin==0)` both need loop (`++Timeout_loop`) or hardware
  (TF0) timeouts.

## 5. Constraints + co-design (book-derived)
- Power: AT89S53 11 mA run / 2 mA idle / 60 µA power-down. Sleep between ticks.
- Memory: 256 B RAM forces static allocation, no heap.
- EMI + current rise with clock → lowest usable frequency wins.
- Co-design proof: 11.0592 MHz chosen for exact 9600 baud (TH1 0xFD), not speed;
  12 MHz gives 0.16% error. Reliability: DS1812 supervisor beats RC reset.

## 6. Building blocks + control (book-derived)
- Sensors (switch to GND on P3.2 with pull-up, temp, goat beam), processing
  (super-loop → sEOS → state machine), comms (RS-232 9600 8N1 via Max232),
  storage (Flash), UI (LED + 330R, bell relay, PC Hyperterminal).
- Open-loop: timed only (traffic RED 20 / RA 5 / GREEN 30 / AMBER 5 — code
  values, audit-corrected). Closed-loop: feedback + timeout (washer level
  sensor with MAX_FILL→ERROR; pasteurizer temp hold).

## 7. Lifecycle (DAY1 + Pont)
Choose processor → dev tool → RTOS-or-bare → packages → schematic (DFT/DFM) →
layout → assembly/debug/test → enclosure → certification → test jig. Pont code
flow: Main.H (OSC_FREQ, OSC_PER_INST, tByte/tWord) → Port.H (all pin maps,
P3.0/P3.1 reserved for RS-232) → modules with _Init/_Update → Keil build →
flash → analyzer verify.

## 8. Interview + practice
- Q: Why is super-loop weak for real-time? Q: Machine cycle at 12 MHz? (1 µs.)
  Q: Why 11.0592 MHz? Q: Pull-up released-switch read with vs without? (1 vs 0.)
  Q: Bounce window and fix? (5–20 ms, double-read + release wait.)
- TODO (in order): minimal 8051 breadboard (crystal 30 pF, RST 10k/10u, EA=VCC)
  → LED blink measured → switch counter → sEOS traffic → RS-232 echo.

> [!question] Self-test
> 1. Explain **5. Constraints + co-design (book-derived)** in your own words.
> 2. What goes wrong on an MCU when **6. Building blocks + control (book-derived)** is handled carelessly?
> 3. Give one embedded example of **7. Lifecycle (DAY1 + Pont)**.
> 4. How would you test **8. Interview + practice** on the bench?
