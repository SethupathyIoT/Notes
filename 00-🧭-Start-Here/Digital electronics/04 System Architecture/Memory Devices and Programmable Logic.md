---
title: Memory Devices and Programmable Logic
tags:
  - digital-logic
  - memory
  - ram
  - rom
  - fpga
  - pld
created: 2026-12-19
type: concept-note
related:
  - "[[04 System Architecture/Converters Memory and PLDs|Converters Memory and PLDs]]"
  - "[[04 System Architecture/Logic Families and CPU Architecture|Logic Families and CPU Architecture]]"
---

# Memory Devices and Programmable Logic

> [!abstract] At a glance
> Memory stores data or instructions. Programmable logic devices configure digital logic functions after manufacture, ranging from simple array structures to complex FPGA fabrics.

**Contents:** [[#Memory organization]] · [[#RAM types]] · [[#ROM and nonvolatile memory]] · [[#Programmable logic]] · [[#FPGA architecture]] · [[#Selection parameters]] · [[#Interview questions]] · [[#Sources]]

---

## Memory organization

![Memory device block diagram](../_assets/memory-organization.svg)

A memory device is characterized by capacity, word width, address count, interface, read/write behavior, speed, and power. If a memory has $n$ address bits, it can address $2^n$ locations. If each location is $m$ bits, total capacity is $m\times2^n$ bits.

![Memory organization diagram](../_assets/memory-organization.svg)

## RAM types

| Type | Storage mechanism | Volatile? | Main trade-off |
|---|---|---:|---|
| SRAM | Bistable latch cell | Yes | Fast, low density, no refresh |
| DRAM | Capacitor-based cell | Yes | High density, requires refresh |

SRAM is commonly used for caches and small fast buffers; DRAM is common for main memory. Exact access timing and interfaces depend on device generation.

## ROM and nonvolatile memory

| Type | Programming/erase behavior |
|---|---|
| Mask ROM | Programmed during fabrication |
| PROM | Program once after manufacture |
| EPROM | Erased by UV exposure in older devices |
| EEPROM | Electrically erasable, often byte/word granularity |
| Flash | Electrically erased in blocks/sectors |

Flash endurance and retention depend on technology, temperature, write/erase cycles, and controller algorithms. For embedded devices, also consider brownout behavior, atomic updates, wear leveling, and boot recovery.

## Programmable logic

| Device | Structure / use |
|---|---|
| PROM | Fixed address decode with programmable output data |
| PLA | Programmable AND and OR arrays |
| PAL | Programmable AND array with fixed OR structure (classic form) |
| CPLD | Multiple programmable logic blocks with interconnect |
| FPGA | Configurable logic blocks, routing, I/O and often embedded memory/DSP |

## FPGA architecture

![Conceptual FPGA architecture](../_assets/fpga-architecture.svg)

![FPGA block diagram](../_assets/fpga-architecture.svg)

An FPGA usually includes configurable logic blocks or LUTs, programmable routing, I/O blocks, clock networks, and optional embedded memory/DSP resources. The exact architecture is vendor- and family-specific. A design is typically described in HDL, synthesized, placed, routed, and programmed into the device.

## Selection parameters

- Required capacity and word width.
- Volatility and data-retention requirements.
- Read/write latency and bandwidth.
- Endurance and erase granularity.
- Interface voltage and timing.
- Power consumption and package.
- For PLDs: LUT/logic capacity, I/O count, memory/DSP resources, clocking, transceivers, toolchain and lifecycle support.

## Interview questions

> [!question]- What is the difference between SRAM and DRAM?
> SRAM stores bits in latch-like cells and does not require refresh; DRAM stores charge and must be refreshed.

> [!question]- Why is Flash nonvolatile?
> Its storage mechanism retains information without continuous power.

> [!question]- What is the difference between a CPLD and FPGA?
> They use different programmable logic architectures and resource scales; FPGAs typically provide much larger configurable fabrics and specialized blocks. Compare actual device families rather than relying only on labels.

## Sources

- *Practical Electronics for Inventors*, 4th ed., memory and programmable logic sections (user-provided textbook).
- [AMD Adaptive Computing documentation](https://www.amd.com/en/products/adaptive-socs-and-fpgas.html)
- [Intel FPGA documentation](https://www.intel.com/content/www/us/en/products/details/fpga.html)
- [Microchip memory and FPGA documentation](https://www.microchip.com/)

## Related Notes

- [[04 System Architecture/Converters Memory and PLDs|Converters Memory and PLDs]]
- [[04 System Architecture/Logic Families and CPU Architecture|Logic Families and CPU Architecture]]
