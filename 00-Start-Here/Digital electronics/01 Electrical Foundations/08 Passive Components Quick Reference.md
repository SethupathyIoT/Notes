---
title: Passive Components Quick Reference
tags:
  - electronics
  - resistor
  - capacitor
  - inductor
created: 2026-12-19
type: reference-note
related:
  - "[[01 Electrical Foundations/04 Resistor|Resistor]]"
  - "[[01 Electrical Foundations/05 Capacitor|Capacitor]]"
  - "[[01 Electrical Foundations/06 Inductor|Inductor]]"
---

# Passive Components Quick Reference

> [!abstract] At a glance
> Resistors control current and voltage, capacitors store energy in an electric field, and inductors store energy in a magnetic field. Their ideal equations are useful, but real component ratings and parasitics matter.

**Contents:** [[#Symbols]] · [[#Comparison]] · [[#Core equations]] · [[#Digital circuit uses]] · [[#Selection checklist]] · [[#Sources]]

---

## Symbols

![Passive component symbols](../_assets/passive-symbols.svg)

## Comparison

| Component | Unit | Ideal behavior | Energy relation |
|---|---|---|---|
| Resistor | Ohm (Ω) | $V=IR$ | Dissipates heat |
| Capacitor | Farad (F) | $i=C\,dv/dt$ | $E=\frac12CV^2$ |
| Inductor | Henry (H) | $v=L\,di/dt$ | $E=\frac12LI^2$ |

## Core equations

### Resistor

$$P=VI=I^2R=\frac{V^2}{R}$$

### Capacitor

$$Q=CV,\qquad X_C=\frac{1}{2\pi fC}$$

### Inductor

$$X_L=2\pi fL,\qquad \tau_{RL}=\frac{L}{R}$$

## Digital circuit uses

- Resistors: pull-up/down, current limiting, dividers, biasing, termination.
- Capacitors: decoupling, bypassing, timing, filtering, supply bulk storage.
- Inductors: switch-mode converters, filters, EMI suppression, energy transfer.

## Selection checklist

Check tolerance, temperature coefficient, voltage/current, power, frequency response, package, pulse rating, ESR/ESL, ripple current, saturation current, derating and lifetime. For resistors in high-speed digital lines, consider termination impedance and signal integrity.

## Sources

- *Practical Electronics for Inventors*, 4th ed., Chapter 3, Sections 3.5–3.7 (user-provided textbook).
- [Vishay passive component technical resources](https://www.vishay.com/)
- [Murata capacitor and inductor resources](https://www.murata.com/)

## Related Notes

- [[01 Electrical Foundations/04 Resistor|Resistor]]
- [[01 Electrical Foundations/05 Capacitor|Capacitor]]
- [[01 Electrical Foundations/06 Inductor|Inductor]]
