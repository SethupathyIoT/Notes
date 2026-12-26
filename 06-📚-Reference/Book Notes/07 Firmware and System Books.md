---
title: "07 Firmware and System Books"
type: reference
tags: [embedded, architecture, book-notes]
status: done
created: 2026-11-03
difficulty: beginner
date: 2026-11-05
cssclasses: [lab-note]
---

# System-firmware + automation books — Indexed

Tags: #embedded-systems #firmware #automation #study-notes
Status: TOC-verified; chapter deep passes PENDING. Nothing below is quoted
beyond verified headings.

> [!note] Planned topic links
> Topic names below are planned notes and are written as plain text until those notes exist. Book titles are plain text for the same reason.

## Firmware Development (Banik/Zimmer, Apress 2022)
6 chapters: 1 Spotlight on Future Firmware (boot firmware + payload framing) ·
2 Tools (build/config tooling) · 3 Infrastructure for Building Your Own
Firmware · 4 System Firmware Debugging (techniques) · 5 Security at Its Core
(closed firmware, signing concepts) · 6 Future of System Firmware.
- Maps to: Bootloaders (image validation, CRC, rollback, anti-rollback),
  Embedded Security (secure boot, threat model), Embedded Debugging.
- Use for: x86/UEFI-class system firmware perspective that MCU books skip;
  pair Ch4 with Pont printf/logging discipline and Ch5 with STM32 RDP/JTAG
  lockdown topics.

## Computer Interfacing and Automation (Antony, 2020, 33k-line text)
Verified chapters: RS-232 + multi-language interfacing; RS-485 + data logging
+ supervisory control via Modbus; SCADA with Wonderware InTouch; PLCs + HMI +
VFDs; Web Automation basics + accessories; CAMAC + VME buses; FPGAs + VHDL
basics; GPIB (init, controller, bus guidance); CAN (ch.18); LabVIEW FPGA +
cRIO (ch.19); LabVIEW programming + HTTP client/server + semaphores.
- Maps to: RS485 + Modbus, CAN, Industrial Embedded Systems
  (PLC/SCADA/DSC), 1-Wire-class buses via CAMAC/VME contrast, LabVIEW
  test rigs for Testing and Validation.
- Practical thread: ADAM-module addressing + Modbus101 links inside point to a
  Modbus data-logger project (pairs with Notes/04 selection guide).

## Reading plan (one book at a time, per rules)
Next deep pass candidate: Hands-On RTOS text (closest to current STM32 work),
then PIC datasheet §2/4/8/10/11/14, then Banik Ch4–5, then Antony Modbus/CAN
chapters. Each pass should produce a separate note named for the book, plus
topic updates only after a reviewable plan and confirmation.

> [!question] Self-test
> 1. Summarise the note in three sentences.
> 2. Which part is easiest to get wrong?
> 3. Where would this appear in firmware?
> 4. How would you verify this on hardware?
