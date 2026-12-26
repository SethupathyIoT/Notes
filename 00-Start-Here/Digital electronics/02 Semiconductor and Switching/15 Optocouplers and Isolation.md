---
title: Optocouplers and Isolation
tags:
  - electronics
  - optocoupler
  - isolation
  - interface
created: 2026-12-19
type: concept-note
related:
  - "[[07 Hardware Interfaces/34 Switches Displays and Interface Devices|18 Switches Displays and Interface Devices]]"
  - "[[02 Semiconductor and Switching/09 Diode|08 Diode]]"
  - "[[02 Semiconductor and Switching/11 BJT Transistor|10 BJT Transistor]]"
---

# Optocouplers and Isolation

> [!abstract] At a glance
> An optocoupler transfers a signal using light across an isolation barrier. Its input LED and output photosensitive device are optically coupled but electrically isolated within the rated construction.

**Contents:** [[#Structure and symbol]] · [[#Common output types]] · [[#Input resistor calculation]] · [[#Design parameters]] · [[#Isolation safety]] · [[#Interview questions]] · [[#Sources]]

---

## Structure and symbol

![Optocoupler conceptual symbol](../_assets/optocoupler-symbol.svg)

A typical phototransistor optocoupler contains an LED facing a phototransistor. Other output types include photodiodes, logic gates, and photo-triacs. Pin numbering is manufacturer-specific.

## Common output types

| Type | Behavior | Typical application |
|---|---|---|
| Phototransistor | Light controls collector current | Slow digital isolation, feedback |
| Photodiode | Light generates photocurrent | High-speed optical links |
| Logic-output optocoupler | Internal receiver and logic stage | Faster digital isolation |
| Photo-triac | Triggers a triac | AC load control (requires safety design) |

## Input resistor calculation

For an LED input, a first-order series resistor is:

$$R_{IN}=\frac{V_{DRIVE}-V_F}{I_F}$$

Use a specified LED drive current and check the controller output-current limit. Verify required output current using the device's minimum current transfer ratio (CTR), not a typical value alone.

For a phototransistor output, a pull-up resistor converts collector current into a logic voltage. It must balance speed, output swing, CTR variation and sink current.

## Design parameters

- Isolation working voltage and transient voltage rating.
- Creepage and clearance distances for the package and PCB.
- CTR minimum over input current, temperature and aging.
- Propagation delay, rise/fall time and bandwidth.
- LED forward current, reverse voltage and power.
- Output transistor voltage/current rating.
- Common-mode transient immunity for fast digital isolation.

## Isolation safety

An optocoupler's isolation rating does not make an entire PCB safe by itself. Maintain required creepage/clearance, slots/barriers, insulation system, fusing, enclosure, connector spacing and applicable product standards. Do not route copper or silkscreen across required isolation gaps. Mains work requires qualified design and testing.

## Interview questions

> [!question]- What is CTR?
> Current transfer ratio is output photocurrent divided by input LED current under stated test conditions.

> [!question]- Why does an optocoupler provide galvanic isolation?
> The signal crosses the barrier optically, without a direct conductive signal path between input and output.

> [!question]- Why can CTR not be treated as a fixed constant?
> It varies with device, LED current, temperature, aging and operating conditions.

## Sources

- *Practical Electronics for Inventors*, 4th ed., optoelectronic device section (user-provided textbook).
- [Vishay optocoupler application and datasheets](https://www.vishay.com/optocouplers/)
- [Broadcom optocouplers](https://www.broadcom.com/products/optocouplers)
- [Texas Instruments digital isolator resources](https://www.ti.com/isolation)

## Related Notes

- [[07 Hardware Interfaces/34 Switches Displays and Interface Devices|18 Switches Displays and Interface Devices]]
- [[02 Semiconductor and Switching/09 Diode|08 Diode]]
- [[02 Semiconductor and Switching/11 BJT Transistor|10 BJT Transistor]]
