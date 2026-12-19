---
title: Logic IC Families and Selection
tags:
  - digital-logic
  - logic-ic
  - ttl
  - cmos
created: 2026-12-19
type: concept-note
related:
  - "[[04 System Architecture/Logic Families and CPU Architecture|Logic Families and CPU Architecture]]"
  - "[[02 Logic Design/Boolean Algebra and Logic Gates|Boolean Algebra and Logic Gates]]"
---

# Logic IC Families and Selection

> [!abstract] At a glance
> Logic ICs implement gates, storage, selection, decoding and timing as packaged circuits. Select a device using guaranteed electrical limits, not only the family name or typical voltage.

**Contents:** [[#Package and pin identification]] · [[#Logic family comparison]] · [[#Common IC categories]] · [[#Interfacing checklist]] · [[#Examples]] · [[#Interview questions]] · [[#Sources]]

---

## Package and pin identification

![Illustrative DIP pin numbering](../_assets/dip-pin-numbering.svg)

![Illustrative DIP IC pin numbering](../_assets/dip-pin-numbering.svg)

For a dual-inline package viewed from above, pin numbering usually starts at the pin-1 marker and proceeds counter-clockwise. Package styles and pin-1 indicators vary. Confirm the manufacturer drawing and package datasheet before wiring.

## Logic family comparison

| Family | Technology / characteristic | Practical note |
|---|---|---|
| 74 | Historical bipolar/TTL family naming | Suffix is important; old 74xx may not have modern CMOS properties |
| 74LS | Low-power Schottky TTL | Often 5 V logic; input/output current behavior differs from CMOS |
| 74HC | High-speed CMOS | CMOS thresholds depend on supply; not generally TTL-input compatible |
| 74HCT | CMOS with TTL-compatible input levels | Useful for accepting classic TTL outputs |
| 74AC / ACT | Advanced CMOS families | High speed; inspect drive and supply limits |
| 74LVC | Low-voltage CMOS | Common at low supply rails; tolerance depends on exact device |
| CD4000 | CMOS logic family | Many parts support broad supply ranges, but speed and drive vary |
| ECL / PECL | Emitter-coupled logic | High speed with specialized bias and termination |

## Common IC categories

| Category | Common example | Function |
|---|---|---|
| Basic gates | 74HC00, 74HC04, 74HC08, 74HC32 | NAND, inverter, AND, OR |
| XOR | 74HC86 | Parity and arithmetic logic |
| Flip-flops | 74HC74 | Edge-triggered D storage |
| Shift registers | 74HC595, 74HC165 | Serial/parallel transfer |
| Multiplexers | 74HC151, 74HC153, 74HC157 | Select one data source |
| Decoders | 74HC138, 74HC154 | Decode address/select lines |
| Comparator | 74HC85 | Compare binary words |
| Display driver | CD4511 family | BCD-to-seven-segment |
| Counters | 74HC family counters, CD4017 | Count and sequence |
| Timer | NE555 family | Time intervals and oscillation |

These are examples only. Do not infer pin compatibility from a similar part number.

## Interfacing checklist

Before connecting two logic devices, compare:
- $V_{IH(min)}$ and $V_{IL(max)}$ of the receiver.
- $V_{OH(min)}$ and $V_{OL(max)}$ of the driver at the actual load.
- Supply voltage and absolute maximum input ratings.
- Input leakage, output current and fan-out.
- Propagation delay, setup/hold and clock requirements.
- Enable/reset polarity and unused inputs.
- Power-up/reset behavior and decoupling recommendations.

### 3.3 V MCU to 5 V logic

A 3.3 V HIGH is not automatically valid for every 5 V logic family. It may be accepted by a TTL-threshold input such as a suitable HCT part, but not necessarily by a 5 V HC input. The reverse direction is also hazardous: a 5 V output may exceed a 3.3 V MCU input's absolute maximum rating. Use a specified level translator or divider/buffer where appropriate.

## Examples

### Example 1: 5 V TTL output to CMOS input
Check the receiver's guaranteed HIGH threshold. A 74HCT input is designed for TTL-compatible logic levels; a 74HC input at 5 V can require a higher HIGH level. Exact limits are datasheet-specific.

### Example 2: Unused CMOS inputs
Tie unused gate inputs to a defined HIGH or LOW state as recommended by the device manufacturer. Do not leave them floating.

## Interview questions

> [!question]- What does the T mean in 74HCT?
> It denotes TTL-compatible input thresholds in this CMOS logic family.

> [!question]- Why is a 5 V signal dangerous for some 3.3 V MCUs?
> It can exceed the pin's absolute maximum input voltage and damage the input structure.

> [!question]- What is fan-out?
> The number of standard logic inputs that one output can drive while maintaining specified logic levels and timing.

## Sources

- *Practical Electronics for Inventors*, 4th ed., digital logic and logic-family sections (user-provided textbook).
- [Texas Instruments logic guide](https://www.ti.com/logic-circuit/overview.html)
- [Nexperia logic product portfolio](https://www.nexperia.com/products/logic)
- Exact voltage limits must be checked in the selected part's datasheet.

## Related Notes

- [[04 System Architecture/Logic Families and CPU Architecture|Logic Families and CPU Architecture]]
- [[02 Logic Design/Boolean Algebra and Logic Gates|Boolean Algebra and Logic Gates]]
