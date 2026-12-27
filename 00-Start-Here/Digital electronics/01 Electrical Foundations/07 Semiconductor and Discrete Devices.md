---
title: Semiconductor and Discrete-Device Foundations
tags:
  - electronics
  - semiconductors
  - diode
  - transistor
created: 2026-12-19
type: reference
related:
  - "[[09 Diode]]"
  - "[[29 Logic Families and CPU Architecture]]"
  - "[[04 Resistor]]"
  - "[[05 Capacitor]]"
  - "[[06 Inductor]]"
---

# Semiconductor and Discrete-Device Foundations

> [!abstract] At a glance
> Doping and junctions create the diodes and transistors that act as switches inside digital logic and around microcontrollers.

> [!warning] Hardware limits
> Use the datasheet for transistor gate drive, current, voltage, thermal limits, and diode reverse ratings.

These concepts explain the physical switches used to build logic gates and the common components surrounding digital circuits.

## Materials and energy bands

Electrons occupy allowed energy ranges in a solid. The valence band contains bound valence electrons; the conduction band contains mobile carriers. The energy gap between them helps explain conductivity:

- Conductors have overlapping or partially filled bands, allowing many mobile carriers.
- Semiconductors have a relatively small gap; temperature, light, or doping can create mobile carriers.
- Insulators have a much larger gap under ordinary conditions.

![Conceptual semiconductor energy bands and PN junction structure](../_assets/semiconductor-foundations.svg)

![[Attachments/energy-bands.svg|1104]]

Silicon and germanium are elemental semiconductors. A pure material is intrinsic; adding controlled impurities creates an extrinsic semiconductor.

### Intrinsic semiconductor

An **intrinsic semiconductor** is a pure semiconductor with no intentional impurity doping.

- At absolute zero, the valence band is full and the conduction band is empty.
- At ordinary temperatures, thermal energy can move some electrons into the conduction band.
- Each freed electron leaves a **hole** in the valence band, so electrons and holes are generated in pairs.
- Electron and hole concentrations are equal: **n = p**.
- Its conductivity is relatively low and increases as temperature rises.

![Intrinsic silicon crystal and energy-band concept](../_assets/intrinsic-semiconductor.svg)

### Extrinsic semiconductor

An **extrinsic semiconductor** is made by adding a small, controlled amount of impurity atoms to a pure semiconductor. This process is called **doping**. Doping increases conductivity by increasing the number of available charge carriers.

- **Donor impurity:** usually a Group V atom, such as phosphorus. It contributes an extra electron and produces **N-type** material.
- **Acceptor impurity:** usually a Group III atom, such as boron. It can accept an electron, leaving a hole, and produces **P-type** material.
- N-type material has electrons as majority carriers; P-type material has holes as majority carriers.
- Both types still contain electrons and holes. Doping changes their relative concentrations; the semiconductor as a whole remains electrically neutral.

![N-type donor doping and P-type acceptor doping](../_assets/extrinsic-semiconductor.svg)

**Key distinction:** Intrinsic means pure semiconductor; extrinsic means intentionally doped semiconductor.

## N-type and P-type material

Donor dopants contribute extra mobile electrons, making electrons the majority carriers in N-type material. Acceptor dopants create holes, making holes the majority carriers in P-type material. Both electrons and holes exist in either type; “majority” and “minority” describe their relative concentrations.

A hole is a useful model for a missing valence electron that behaves like a positive mobile carrier. Conventional current direction is defined as positive-charge flow, opposite electron drift.

## PN junction and diode behavior

Joining P and N regions causes carriers to diffuse and recombine near the boundary. This leaves a depletion region with fixed ionized dopants and an internal electric field.

- **Forward bias:** P is driven positive relative to N. The barrier narrows and substantial current can flow after the device's forward characteristic is reached.
- **Reverse bias:** P is driven negative relative to N. The depletion region widens; only leakage flows until breakdown at sufficient reverse voltage.

![PN junction, depletion region and semiconductor structure](../_assets/diode-bias.svg)

A diode has an anode and cathode; the band on a common physical diode marks the cathode. Real diodes are not ideal switches: forward voltage depends on current and temperature, reverse leakage exists, and reverse voltage/current have limits. Continue to the dedicated [[09 Diode]] note for symbols, I–V characteristics, rectifiers, Zener and Schottky types, protection circuits, diode logic, calculations, and troubleshooting.

## BJT transistor

An NPN or PNP bipolar junction transistor has emitter, base, and collector. A small base-emitter drive controls a larger collector current within device limits. For switching, the usual target states are cutoff (off) and saturation (on). For amplification, the transistor is biased in its active region.

![NPN and PNP transistor schematic symbols](../_assets/bjt-symbols.svg)

![BJT low-side switching circuit](../_assets/bjt-low-side.svg)

When a microcontroller drives a transistor switch, check GPIO voltage/current, base resistor, collector current, saturation voltage, power dissipation, and startup behavior. An inductive load such as a relay coil needs a flyback path to limit the voltage spike when switched off.

## MOSFET

A MOSFET uses an insulated gate to control a conductive channel between drain and source. Gate voltage controls channel formation; almost no steady DC gate current flows ideally, but gate capacitance must be charged/discharged during switching.

For a low-side N-channel switch, source is usually grounded, load is connected between supply and drain, and the gate is driven relative to source. Choose by $R_{DS(on)}$ at the actual gate voltage, gate charge, drain voltage/current, thermal limits, and safe operating area. A logic-level MOSFET must be specified for the MCU's drive voltage; threshold voltage alone does not promise low on-resistance.

## Hall effect

A current-carrying material in a magnetic field develops a transverse Hall voltage. Hall sensors can detect magnetic field, position, speed, or current. Sensor output may be analog or digitally switched; check sensitivity, polarity, bandwidth, and calibration.

---

## Related notes

- [[09 Diode]]
- [[29 Logic Families and CPU Architecture]]
- [[04 Resistor]]
- [[05 Capacitor]]
- [[06 Inductor]]
