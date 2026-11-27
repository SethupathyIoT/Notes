---
title: Board and Pin Index
tags: [reference, boards, pinout]
status: evergreen
difficulty: intermediate
date: 2026-11-05
cssclasses: [lab-note]
---

# 🔌 Board and Pin Index

Every board on the bench, its overview, and its pinout attachment. Check the voltage domain before wiring.

| Board | Core | Logic | Overview | Pinout |
|---|---|---|---|---|
| 8051 AT89C51 | 8051 | 5 V | [[8051 - Overview]] | `Attachments/at89c51_pinout.png` |
| PIC16F877A | PIC16 | 5 V | [[PIC - Overview]] | `Attachments/pic16f877a_pinout.png` |
| LPC2148 | ARM7TDMI-S | 3.3 V | [[LPC2148 - Overview]] | Use the exact LPC2148 package data sheet; no board pinout image is included |
| STM32 Nucleo F411RE | Cortex-M4 | 3.3 V | [[STM32 - Overview]] | `Attachments/stm32_nucleo_f411re_pinout.png` |
| Raspberry Pi Pico | RP2040 | 3.3 V | [[Pico - Overview]] | `Attachments/pico_pinout.png` |
| ESP32 DevKit | Xtensa | 3.3 V | [[ESP32 - Overview and Projects]] | `Attachments/esp32_dev_board.webp` |

\* use the LPC2148 datasheet for the exact package.

## Voltage rules

```mermaid
flowchart LR
    A[5 V board] -->|TX| B[Level shifter]
    B -->|3.3 V| C[3.3 V board]
    C -->|TX| D[Divider]
    D --> A
```

> [!warning] Check logic compatibility in both directions
> A 5 V output can exceed a 3.3 V input's absolute maximum, but some inputs are 5 V tolerant. Check both devices' VIH, VIL, and absolute-maximum ratings. Add a level shifter or divider where needed; verify that a 3.3 V output also meets the receiving device's VIH.

> [!tip] Pinout discipline
> Photograph the board with your wires and label the photo. Silkscreen labels are not a schematic.

## Attachments

- `Attachments/at89c51_pinout.png` · `Attachments/pic16f877a_pinout.png`
- `Attachments/stm32_nucleo_f411re_pinout.png` · `Attachments/stm32f411_block_diagram.png`
- `Attachments/pico_pinout.png` · `Attachments/picow_pinout.svg` · `Attachments/rp2040_block_diagram.png`
- `Attachments/esp32_dev_board.webp`

## Compare board exercises

Use [[Same Task on Every Board]] to find comparable exercises across the board tracks. The exercises share a learning goal; their wiring, peripherals, and code are not interchangeable.

## Key Takeaways

- Identify the logic voltage first.
- Check the voltage limits and logic thresholds of both devices.
- Use the datasheet, not a photo, for pin numbers.
- Label photographed harnesses.
- One board family at a time.

> [!question] Self-test
> 1. Which boards are 5 V?
> 2. What shifts a 5 V TX line?
> 3. Why not trust silkscreen alone?
> 4. Where is the STM32 block diagram?
> 5. What must a harness photo include?
