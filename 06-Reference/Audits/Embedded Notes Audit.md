---
title: Embedded Notes Audit
tags: [reference, audit, embedded]
status: reviewed
date: 2026-11-17
---

# Embedded Notes Audit

> [!info] Historical audit
> This audit is dated 2026-11-17 and reflects the vault as it was then (91 notes). The technical corrections below remain valid. For the current structure, link state and cleanup see [[Vault Audit 2026-12-26]].

## Scope and confidence

The technical accuracy review covered 89 Markdown notes. The vault now contains 91 Markdown files (18,821 lines), including the daily-planning index, template, and today's plan added on 2026-11-18. The review was static. The original board projects and complete source trees are not in this vault, so project code could not be compiled or checked on hardware or in Proteus. This review improves accuracy; it cannot certify every statement as universally true or every example as working.

Structural checks found balanced Markdown code fences, 41 embedded image references with matching files, and 14 SVG files that parse as XML. A link scan found 496 unresolved destinations across 145 titles. Most are planned lesson and project pages; `Dielectric` is also referenced by the digital-electronics notes, but its file is currently missing from the vault. The C and master syllabi label planned topics explicitly. These checks do not establish that a circuit, code sample, or diagram works electrically.

## Corrections made

- **Safety and components:** removed advice to probe exposed live mains or retry a smoking board; made low-voltage current limits specific to the board and load; clarified mains capacitor safety classes, capacitor derating, stored charge, and motor capacitor duty.
- **8051:** corrected AT89C51 pin and port current guidance, active-low LED explanations, and claims about returning from `main()`.
- **8051 LCD/keypad calculator:** corrected keypad mapping and scan findings, clarified key-repeat behavior and LCD timing, and documented stale-result display and arithmetic-range bugs.
- **C and pointers:** added the missing pointer lesson, removed fixed-width pointer-size assumptions from the syllabus, and clarified aliasing and pointer-size guidance.
- **PIC16F877A:** corrected ADC timing and result scaling, I²C ACK status and final-byte handling, SPI mode and transfer flags, Timer0/Timer1 register descriptions, and EEPROM unlock order.
- **LPC2148:** corrected the I²C START-bit handling, address and status explanations, clock assumptions, EEPROM page behavior, and transcription errors. Added NXP and Microchip references to the I²C EEPROM note.
- **STM32:** corrected SysTick timing arithmetic, reload assumptions, timer prescaler/update behavior, EXTI delay/debounce guidance, and timer period descriptions.
- **RP2040, C, and RTOS:** clarified GPIO drive settings, fixed pointer and aliasing guidance, and qualified scheduling, timeouts, interrupt, and synchronization claims that had been stated too broadly.
- **Vault navigation:** corrected Home links and Dataview paths, fixed the board/pin index, added the missing resistor SVGs, distinguished available notes from planned topics, added a cross-board exercise index, and set up daily notes with a reusable planning template.
- **Proofreading:** fixed transcription residue found in component, board, and book notes.

Original snippets that demonstrate a real bug are generally retained as source examples and labeled with an explanation. A bug callout explains the finding; it does not mean the surrounding program has been repaired or tested. Use a section explicitly marked as a clean version when provided.

## Primary references consulted

- Electrical work practice: [OSHA 29 CFR 1910.333](https://www.osha.gov/laws-regs/regulations/standardnumber/1910/1910.333).
- Capacitor safety: [Vishay safety capacitor product information](https://www.vishay.com/en/product/28555/).
- 8051 limits: [Microchip AT89C51 data sheet](https://ww1.microchip.com/downloads/en/DeviceDoc/doc0265.pdf).
- PIC registers and timing: [Microchip PIC16F87XA data sheet](https://ww1.microchip.com/downloads/aemDocuments/documents/MCU08/ProductDocuments/DataSheets/39582C.pdf).
- LPC214x registers and pins: [NXP LPC214x User Manual UM10139](https://www.nxp.com/docs/en/user-guide/UM10139.pdf).
- I²C electrical and protocol rules: [NXP UM10204 I²C-bus specification](https://www.nxp.com/docs/en/user-guide/UM10204.pdf).
- Serial EEPROM behavior: [Microchip 24AA512 data sheet](https://ww1.microchip.com/downloads/en/DeviceDoc/24AA512-24LC512-24FC512-512K-Bit-I2C-Serial-EEPROM-20001754Q.pdf) and [25LC256 data sheet](https://ww1.microchip.com/downloads/en/DeviceDoc/20005715A.pdf).
- STM32F411 timer behavior: [ST reference manual RM0383](https://www.st.com/resource/en/reference_manual/rm0383-stm32f411xce-advanced-armbased-32bit-mcus-stmicroelectronics.pdf).
- RP2040 GPIO: [Raspberry Pi RP2040 data sheet](https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf).
- C pointer and object-access rules: [WG14 N1570, C11 committee draft](https://www.open-std.org/jtc1/sc22/wg14/www/docs/n1570.pdf); Keil's target-specific pointer behavior: [C51 pointer storage guidance](https://www.keil.com/support/docs/1012.htm).
- LCD timing and instruction behavior: [Hitachi HD44780U data sheet](https://cdn-shop.adafruit.com/datasheets/HD44780.pdf) (data sheet copy hosted by Adafruit).
- Keil C51 data types: [Arm/Keil Cx51 User's Guide](https://support.arm.com/documentation/101655/latest/Cx51-User-s-Guide/Language-Extensions/Data-Types).
- RTOS behavior: [FreeRTOS task scheduling](https://developer.freertos.org/Documentation/02-Kernel/02-Kernel-features/01-Tasks-and-co-routines/04-Task-scheduling), [task creation](https://www.freertos.org/Documentation/02-Kernel/04-API-references/01-Task-creation/01-xTaskCreate), [`vTaskDelay()`](https://www.freertos.org/Documentation/02-Kernel/04-API-references/02-Task-control/01-vTaskDelay), [`vTaskDelayUntil()`](https://freertos.org/Documentation/02-Kernel/04-API-references/02-Task-control/02-vTaskDelayUntil), [mutexes](https://adoption.freertos.org/Documentation/02-Kernel/02-Kernel-features/02-Queues-mutexes-and-semaphores/04-Mutexes), and [`xTaskResumeFromISR`](https://www.freertos.org/Documentation/02-Kernel/04-API-references/02-Task-control/09-xTaskResumeFromISR).

## Remaining verification limits

- **Project code:** source paths in the notes point to projects that are absent here. Compiler diagnostics, build settings, exact library versions, simulator models, board wiring, and hardware behavior remain unverified.
- **Part-specific details:** confirm voltage, package, clock, pin mapping, tolerances, and safety ratings against the exact device and revision being used. A family name alone may not identify those limits.
- **Planned notes:** some curriculum and related-topic links point to future pages. The C, master, digital-electronics, and peripherals indexes distinguish planned topics from existing articles.
- **Working examples:** delays based on polling, unchecked bus transactions, and excerpts with omitted functions may need substantial changes before use in a real product.

No automated test suite or hardware tests were run. The review used source inspection, primary documentation, and static consistency checks.
