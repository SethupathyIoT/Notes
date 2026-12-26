---
title: Logic Families and CPU Architecture
tags: [digital-logic, ttl, cmos, cpu, architecture]
---

# Logic Families and CPU Architecture

> [!abstract] At a glance
> Existing notes in this file cover TTL/CMOS families and CPU organization. This companion reference adds a practical component-selection checklist and common IC family examples.

**Contents:** [[#Logic IC family map]] · [[#Common logic IC functions]] · [[#Interface checklist]] · [[#Sources]]

---

## Logic IC family map

| Family | Meaning | Typical consideration |
|---|---|---|
| 74LS | Low-power Schottky TTL | Usually 5 V TTL levels; check exact device |
| 74HC | High-speed CMOS | Input thresholds depend on supply voltage |
| 74HCT | CMOS with TTL-compatible input thresholds | Useful when interfacing to TTL outputs |
| CD4000 | CMOS logic family | Broad supply ranges on many parts, but check exact device |
| 74LVC | Low-voltage CMOS family | Often suited to 1.8/3.3 V systems; check tolerance and pin compatibility |
| ECL/PECL | Emitter-coupled logic families | High-speed, specialized supply and termination needs |

Do not treat all devices in a named family as interchangeable. Some have different supply ranges, output drive, thresholds, pinouts, and input tolerance.

## CPU architecture

![[Attachments/cpu-block-diagram.svg]]

A processor fetches instructions, decodes them, executes the operation and writes the result. The program counter, registers, ALU and control logic form the core; memory and I/O sit on internal buses.

## Common logic IC functions

| Function | Example part family / device | Verify |
|---|---|---|
| Quad NAND | 74HC00 / 74HCT00 | Input threshold, supply, output drive |
| Hex inverter | 74HC04 | Output polarity, propagation delay |
| Quad AND | 74HC08 | Fan-out, loading |
| Quad OR | 74HC32 | Output current |
| XOR | 74HC86 | Threshold, propagation delay |
| D flip-flop | 74HC74 | Clock edge, preset/clear polarity |
| 8-bit shift register | 74HC595 | Latch and clock timing, output current |
| 8-bit serial input register | 74HC165 | Load and shift timing |
| Decade counter | CD4017 / 74HC4017 variant | Reset, clock inhibit, output drive |
| BCD-to-7-segment driver | CD4511 family | Display type, active polarity, segment current |
| Binary comparator | 74HC85 | Cascade inputs and output logic |
| 8-to-1 MUX | 74HC151 | Enable and output polarity |

These are representative examples, not guaranteed substitutes. Manufacturer suffixes and variants matter.

## Interface checklist

Before connecting logic ICs:
1. Confirm the exact supply voltage range.
2. Check $V_{IH}$ and $V_{IL}$ at that supply voltage.
3. Check $V_{OH}$ and $V_{OL}$ under the expected load.
4. Check whether inputs are 5 V tolerant; never infer this from a 3.3 V supply.
5. Provide a local bypass capacitor near each IC supply pin as recommended by the datasheet.
6. Avoid floating CMOS inputs; tie unused inputs to a defined logic level.
7. Check output current and fan-out instead of assuming an output can drive LEDs or relays directly.
8. Check propagation delay, setup/hold, clock, and reset requirements.

### TTL and CMOS thresholds

“TTL” and “CMOS” are technologies/families, not universal voltage promises. For classic 5 V TTL devices, common guaranteed input regions are LOW up to 0.8 V and HIGH from 2.0 V, but consult the particular datasheet. CMOS thresholds are generally related to supply voltage and device family. 74HCT devices have TTL-compatible input thresholds; 74HC devices generally do not share those same TTL thresholds.

## Sources

- *Practical Electronics for Inventors*, 4th ed., digital electronics and logic-family sections (user-provided textbook).
- [Texas Instruments logic guide](https://www.ti.com/logic-circuit/overview.html)
- [Nexperia logic IC portfolio](https://www.nexperia.com/products/logic)
