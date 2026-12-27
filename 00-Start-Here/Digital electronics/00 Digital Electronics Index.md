---
title: Digital Electronics
aliases:
  - Digital Electronics for Firmware
  - Digital Logic
  - Digital Electronics
tags:
  - index
  - electronics
  - digital-logic
  - embedded
type: index
status: evergreen
---

# Digital Electronics

<badge color="success">Start here first</badge>

**Recommended learning sequence:** [[01 Digital Electronics Study Order|Open the numbered 36-step study order]]. Follow it from Step 1 to Step 36. Use this index as the topic directory, not as the lesson order.

> [!abstract] Start here
> A structured reference for digital electronics, from signals and semiconductor components to logic design, state machines, converters, memory, programmable logic, and processor architecture. Core digital logic is separated from supporting electronics used to build reliable hardware.

![[Attachments/study-roadmap.svg|1104]]

## Learning route

Follow the folders in this order. The note numbers continue from 03 through 36.

| Folder                                                              | Learning category                |                                                     Number range |       |
| ------------------------------------------------------------------- | -------------------------------- | ---------------------------------------------------------------: | ----- |
| [[01 Electrical Foundations/03 Ohms Law                             | 01 Electrical Foundations]]      |    Voltage, current, passive components and semiconductor basics | 03–08 |
| [[02 Semiconductor and Switching/09 Diode                           | 02 Semiconductor and Switching]] |                     Diodes, transistors, switching and isolation | 09–16 |
| [[03 Digital Foundations/17 Digital Systems and Signals             | 03 Digital Foundations]]         | Signals, number systems, codes, gates and Boolean simplification | 17–21 |
| [[04 Combinational Logic/22 Combinational Logic                     | 04 Combinational Logic]]         |               MUX, decoders, comparators and arithmetic circuits | 22–26 |
| [[05 Sequential Logic/27 Sequential Circuits and State Machines     | 05 Sequential Logic]]            |                 Latches, flip-flops, counters and state machines | 27–28 |
| [[06 System Architecture/29 Logic Families and CPU Architecture     | 06 System Architecture]]         |           Logic families, IC selection, ADC/DAC, memory and PLDs | 29–33 |
| [[07 Hardware Interfaces/34 Switches Displays and Interface Devices | 07 Hardware Interfaces]]         |                 Switches, displays, timing, power and protection | 34–36 |

**Learning rule:** Finish one folder's checkpoint in the Study Order before moving to the next folder.

## Core digital electronics

### Foundations
- [[03 Digital Foundations/17 Digital Systems and Signals|Digital systems, analog/digital signals, logic levels, pulse waveforms]]
- [[03 Digital Foundations/18 Number Systems and Binary Codes|Binary, decimal, octal, hexadecimal, signed arithmetic, complements and codes]]
- [[03 Digital Foundations/19 Code Converters|BCD, Gray, Excess-3 and code conversion]]

### Logic design
- [[03 Digital Foundations/20 Boolean Algebra and Logic Gates|AND, OR, NOT, NAND, NOR, XOR, XNOR, Boolean laws, De Morgan, SOP/POS, diode logic]]
- [[03 Digital Foundations/21 Logic Minimization|Karnaugh maps, don't-care conditions, Quine–McCluskey]]
- [[04 Combinational Logic/22 Combinational Logic|MUX, DEMUX, encoder, decoder, comparator, parity, seven-segment and ALU overview]]
- [[04 Combinational Logic/23 Multiplexers and Demultiplexers|MUX and DEMUX design, truth tables and equations]]
- [[04 Combinational Logic/24 Decoders and Encoders|Decoders, priority encoders and seven-segment decoding]]
- [[04 Combinational Logic/25 Comparators and Parity|Magnitude comparators, parity generation and checking]]
- [[04 Combinational Logic/26 Arithmetic Circuits|Half/full adders, subtractors and arithmetic design]]

### Sequential logic
- [[05 Sequential Logic/27 Sequential Circuits and State Machines|Latches, SR/D/JK/T flip-flops, timing, registers and FSMs]]
- [[05 Sequential Logic/28 Counters and Shift Registers|Ripple/synchronous counters, modulo counters, SISO/SIPO/PISO/PIPO]]

### System architecture
- [[06 System Architecture/29 Logic Families and CPU Architecture|TTL, CMOS, 74xx families and CPU architecture]]
- [[06 System Architecture/32 ADC and DAC Fundamentals|Sampling, quantization, resolution and converter architectures]]
- [[06 System Architecture/31 Converters Memory and PLDs|Course overview of converters, memory and programmable logic]]
- [[06 System Architecture/33 Memory Devices and Programmable Logic|SRAM, DRAM, ROM, Flash, PLA, PAL, CPLD and FPGA]]

## Supporting electronics for digital hardware

These subjects are essential for building and interfacing digital circuits, but not all are themselves digital logic blocks.

- [[01 Electrical Foundations/04 Resistor|Resistors]]
- [[01 Electrical Foundations/05 Capacitor|Capacitors]]
- [[01 Electrical Foundations/06 Inductor|Inductors]]
- [[01 Electrical Foundations/07 Semiconductor and Discrete Devices|Semiconductor foundations]]
- [[02 Semiconductor and Switching/09 Diode|PN junction diode and diode circuits]]
- [[02 Semiconductor and Switching/10 Diode Types and Applications|Rectifier, signal, Schottky, Zener, TVS, LED, photodiode and varactor]]
- [[01 Electrical Foundations/08 Passive Components Quick Reference|Passive component quick reference]]
- [[02 Semiconductor and Switching/11 BJT Transistor|BJT switching and interfacing]]
- [[02 Semiconductor and Switching/12 MOSFET|MOSFET switching and gate drive]]
- [[02 Semiconductor and Switching/13 JFET|JFET operation and applications]]
- [[07 Hardware Interfaces/35 Clock, Timers and Oscillators|555 timer, RC, crystal and clock circuits]]
- [[07 Hardware Interfaces/34 Switches Displays and Interface Devices|Switches, debouncing, LED/LCD/OLED displays, relays, buzzers and optocouplers]]
- [[07 Hardware Interfaces/36 Power, Regulators and Protection|Linear/LDO/switching regulators, fuses, PTC, TVS and reverse polarity protection]]

## Common digital IC reference

| Function | Example | Use |
|---|---|---|
| NAND | 74HC00 / 74HCT00 | Universal logic gate |
| Inverter | 74HC04 | Logic inversion |
| AND / OR | 74HC08 / 74HC32 | Basic gates |
| XOR | 74HC86 | Parity, adders |
| D flip-flop | 74HC74 | Single-bit storage |
| Shift register | 74HC595 / 74HC165 | Serial/parallel expansion |
| MUX | 74HC151 / 74HC153 / 74HC157 | Data selection |
| Decoder | 74HC138 / 74HC154 | Address/output selection |
| Comparator | 74HC85 | Magnitude comparison |
| BCD display driver | CD4511 family | Seven-segment control |
| Counter | CD4017 / 74HC family counters | Counting and sequencing |
| Timer | NE555 family | Pulse/timing generation |

> [!warning] IC compatibility
> Part numbers are examples, not universal pin-compatible replacements. Before wiring, check the exact manufacturer datasheet for supply voltage, input thresholds, output current, pinout, active-low controls, timing, and absolute maximum ratings. Never assume a 5 V logic output is safe for a 3.3 V MCU.

## Recommended study order

1. Signals, logic levels and number systems.
2. Binary arithmetic and codes.
3. Semiconductor basics, diode operation and passive components.
4. Logic gates and Boolean algebra.
5. Logic minimization.
6. MUX/DEMUX, encoders/decoders, comparator and parity.
7. Adders, subtractors and ALU.
8. Latches, flip-flops, registers and counters.
9. Logic families and digital IC interfacing.
10. ADC/DAC, memory, PLDs and CPU architecture.
11. Switches, displays, timers, power and protection.
12. Build and test circuits; verify each part against its datasheet.

## Practical laboratory checklist

- Identify diode, LED, BJT, MOSFET, resistor and capacitor symbols and physical polarity.
- Build diode OR/AND circuits and measure their degraded logic levels.
- Build an LED indicator with a calculated resistor.
- Drive a load using an NPN transistor and a logic-level MOSFET.
- Add a flyback diode to a relay driver.
- Build a debounced button input with pull-up.
- Test basic gates, MUX, decoder, flip-flop, counter and shift register ICs.
- Measure a clock and verify its period, frequency and duty cycle.
- Use a 555 timer for astable and monostable operation.
- Test ADC resolution and a DAC output with a measured reference.
- Practice checking datasheets before connecting real hardware.

## Course coverage audit

The [[02 Course Syllabus]] is the detailed source checklist. Existing broad notes were retained; the new notes split out several important topics for easier study. Some syllabus subjects remain embedded inside combined notes rather than having their own file, including advanced K-map variants, Quine–McCluskey worked problems, flip-flop conversion, FSM/ASM exercises, cache design, and detailed CPU datapath/control-unit design. These should be expanded as separate lessons during a later syllabus-by-syllabus audit.

## Source policy

The primary book reference is the user-provided *Practical Electronics for Inventors*, 4th edition. Its component and digital-electronics coverage is used as a foundation. Exact part specifications and pinouts must come from the selected manufacturer's current datasheet. Additional manufacturer and university references are included inside each relevant note. Where exact page references were not verified in the current pass, notes identify the textbook at chapter/topic level rather than inventing page numbers.

## Related notes

[[02 Course Syllabus]] · [[03 Digital Foundations/17 Digital Systems and Signals]] · [[03 Digital Foundations/20 Boolean Algebra and Logic Gates]] · [[04 Combinational Logic/22 Combinational Logic]] · [[05 Sequential Logic/27 Sequential Circuits and State Machines]] · [[02 Semiconductor and Switching/09 Diode]] · [[02 Semiconductor and Switching/11 BJT Transistor]] · [[02 Semiconductor and Switching/12 MOSFET]]

---
