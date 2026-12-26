---
title: Power Regulators and Protection
tags:
  - electronics
  - power
  - regulator
  - protection
  - digital-hardware
created: 2026-12-19
type: concept-note
related:
  - "[[01 Electrical Foundations/05 Capacitor|Capacitor]]"
  - "[[02 Semiconductor and Switching/09 Diode|08 Diode]]"
  - "[[02 Semiconductor and Switching/12 MOSFET|MOSFET]]"
---

# Power Regulators and Protection

> [!abstract] At a glance
> Digital ICs need a clean, correctly rated supply. Regulators establish a voltage; protection devices limit damage from faults, reverse connection, ESD, and transients.

**Contents:** [[#Regulator types]] · [[#Linear regulator calculation]] · [[#Switching regulators]] · [[#Protection components]] · [[#Decoupling and layout]] · [[#Design checklist]] · [[#Interview questions]] · [[#Sources]]

---

## Regulator types

| Type | Principle | Strength | Limitation |
|---|---|---|---|
| Linear regulator | Pass element drops excess voltage | Simple, low noise | Dissipates voltage difference as heat |
| LDO | Linear regulator designed for low dropout | Operates with small input-output difference | Stability/capacitor requirements are device-specific |
| Buck | Switch-mode step-down | Efficient step-down | Ripple, EMI, layout complexity |
| Boost | Switch-mode step-up | Efficient step-up | Output may remain present with input and topology-specific startup behavior |
| Buck-boost | Step-up and step-down | Handles input above/below target | More complex, switching noise |

## Linear regulator calculation

Approximate linear-regulator dissipation:

$$P_D=(V_{IN}-V_{OUT})I_{OUT}$$

Example: 12 V to 5 V at 100 mA:

$$P_D=(12-5)(0.1)=0.7\text{ W}$$

That heat can be significant in a small package. Verify thermal resistance, ambient temperature, dropout voltage, and safe operating area. A regulator's current label does not guarantee it can deliver that current without heatsinking.

## Switching regulators

A buck converter transfers energy through a controlled switch, inductor, diode or synchronous switch, and capacitors. A boost converter stores energy in an inductor and transfers it to a higher output voltage. A buck-boost topology covers both sides of the setpoint.

Check:
- Input and output voltage range.
- Continuous and peak switch/inductor current.
- Switching frequency and inductor saturation current.
- Ripple and transient response.
- Efficiency over the actual load range.
- EMI, layout, thermal behavior, and startup.

## Protection components

| Component | Purpose | Important design parameter |
|---|---|---|
| Fuse | Opens during excess current | Rated current, voltage, interrupt rating, time-current curve |
| Resettable PTC | Increases resistance during overload | Hold/trip current, resistance, temperature |
| TVS diode | Clamps transient voltage | Standoff, clamp voltage, pulse power/energy |
| Series diode | Blocks reverse supply polarity | Forward loss, current, reverse rating |
| Ideal-diode MOSFET | Lower-loss reverse protection | $R_{DS(on)}$, controller, gate stress |
| Ferrite bead | Impedes high-frequency noise | Impedance vs frequency, current, DC resistance |
| ESD protection array | Clamps electrostatic events on I/O | Working voltage, capacitance, ESD rating |

## Decoupling and layout

![Capacitor circuit guide](../_assets/capacitor-circuit-guide.svg)

Place a local bypass capacitor between supply and ground close to the IC pins, following the device manufacturer's layout guidance. Decoupling capacitors are connected in parallel with the supply rails, not in series with the load. Use suitable bulk capacitance for slower load transients and local small capacitors for high-frequency current loops. Value alone does not determine performance: package ESL, ESR, placement, plane geometry, and return path matter.

## Design checklist

- Calculate worst-case input and load ranges.
- Estimate regulator dissipation/efficiency and thermal margins.
- Confirm startup, transient, and short-circuit behavior.
- Check capacitor voltage, ripple current, ESR, and temperature rating.
- Choose fuse/PTC by fault current and interruption requirements.
- Match TVS standoff and clamp voltage to the protected interface.
- Keep high-current and high-frequency loops compact.
- Do not work on exposed mains circuits without appropriate training, isolation, and safety procedures.

## Interview questions

> [!question]- Why does a linear regulator get hot?
> It dissipates approximately $(V_{IN}-V_{OUT})I_{OUT}$ as heat.

> [!question]- What is the main advantage of a buck converter over a linear regulator?
> A buck converter can be much more efficient when stepping down voltage, especially with a large input-output difference.

> [!question]- Why is a decoupling capacitor placed near an IC?
> It supplies short transient currents locally and reduces supply impedance at the IC over a frequency range.

> [!question]- Why must TVS clamp voltage be checked?
> The protected circuit must survive the actual clamped voltage at the surge current, including parasitic layout effects.

## Sources

- *Practical Electronics for Inventors*, 4th ed., passive components, semiconductor, and power-supply sections (user-provided textbook).
- [Texas Instruments power management resources](https://www.ti.com/power-management/overview.html)
- [Analog Devices power management resources](https://www.analog.com/en/product-category/power-management.html)
- [Littelfuse circuit protection](https://www.littelfuse.com/)

## Related Notes

- [[01 Electrical Foundations/05 Capacitor|Capacitor]]
- [[02 Semiconductor and Switching/09 Diode|08 Diode]]
- [[02 Semiconductor and Switching/12 MOSFET|MOSFET]]
