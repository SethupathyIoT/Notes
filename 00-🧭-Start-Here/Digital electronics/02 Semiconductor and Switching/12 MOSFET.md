---
title: MOSFET
tags:
  - electronics
  - mosfet
  - transistor
  - switching
created: 2026-12-19
type: concept-note
related:
  - "[[02 Semiconductor and Switching/11 BJT Transistor|10 BJT Transistor]]"
  - "[[01 Electrical Foundations/04 Resistor|Resistor]]"
  - "[[01 Electrical Foundations/07 Semiconductor and Discrete Devices|Semiconductor and Discrete Devices]]"
---

# MOSFET

> [!abstract] At a glance
> A MOSFET is a voltage-controlled field-effect transistor. Its insulated gate controls the conductive channel between drain and source. Logic-level MOSFETs are widely used for efficient digital switching.

**Contents:** [[#Symbols and terminals]] · [[#Operating principle]] · [[#Logic-level switching]] · [[#Worked example]] · [[#Datasheet parameters]] · [[#Gate drive and protection]] · [[#Interview questions]] · [[#Sources]]

---

## Symbols and terminals

![N-channel and P-channel MOSFET symbols](../_assets/mosfet-symbols.svg)

Three main terminals are **Gate (G)**, **Drain (D)**, and **Source (S)**. Power MOSFETs also have a body diode; its direction matters in switching circuits. Four-terminal device models include the body/bulk connection.

## Operating principle

A voltage between gate and source controls channel formation. Enhancement-mode N-channel MOSFETs are normally off at $V_{GS}=0$ and conduct when sufficient positive gate-to-source voltage is applied. P-channel devices use the opposite polarity.

The gate is insulated, so steady-state DC gate current is very small, but the gate has capacitance and must be charged/discharged during switching.

> [!warning] Threshold voltage is not a full-on voltage
> $V_{GS(th)}$ is measured at a small specified drain current. It does not guarantee low $R_{DS(on)}$. For a microcontroller switch, check $R_{DS(on)}$ at the actual 3.3 V or 5 V gate drive.

## Logic-level switching

### N-channel low-side switch

Connect source to ground, drain to the load's low side, and the load's other side to its supply. Drive gate relative to source. Add a gate pull-down so the MOSFET remains off while the MCU resets.

A small series gate resistor can reduce ringing and peak GPIO current. For an inductive load, provide a rated clamp path. Keep high-current return paths away from sensitive signal grounds.

## Worked example: conduction loss

Assume a MOSFET's datasheet specifies $R_{DS(on)}=40\text{ m}\Omega$ at the selected gate voltage and temperature. At $I_D=2\text{ A}$:

$$P_{cond}=I_D^2R_{DS(on)}=(2)^2(0.040)=0.16\text{ W}$$

This is only the conduction-loss estimate. Switching loss, gate-drive loss, PCB thermal resistance, ambient temperature, and transient SOA must also be considered.

## Datasheet parameters

| Parameter | Why it matters |
|---|---|
| $V_{DS(max)}$ | Maximum drain-source voltage |
| $I_D$ | Current rating under specified conditions |
| $R_{DS(on)}$ | Conduction loss at a stated $V_{GS}$ and temperature |
| $V_{GS(max)}$ | Gate oxide voltage limit |
| $V_{GS(th)}$ | Threshold test point, not fully-on guarantee |
| $Q_g$ | Gate charge; affects drive and switching time |
| $C_{iss}$ | Input capacitance approximation |
| SOA | Safe operating area |
| $R_{\theta JA}$ / $R_{\theta JC}$ | Thermal path parameters |

## Gate drive and protection

- Use a gate voltage for which the datasheet specifies $R_{DS(on)}$.
- Never exceed absolute maximum gate-source voltage.
- Add a pull-down or pull-up appropriate to the circuit.
- Use a driver for large gate charge or high switching frequency.
- Consider Miller turn-on, ringing, common-source inductance, and layout.
- Protect inductive loads using a diode, TVS, snubber, or appropriate clamp topology.

## Interview questions

> [!question]- Why is a MOSFET called voltage-controlled?
> Gate-to-source voltage controls channel conductivity; ideal DC gate current is negligible, although the real gate is capacitive.

> [!question]- What does logic-level MOSFET mean?
> Its datasheet specifies useful on-resistance at a low gate drive such as 2.5 V, 3.3 V, or 4.5 V, depending on the part.

> [!question]- Why is $V_{GS(th)}$ not enough to select a MOSFET?
> Threshold is specified at a tiny drain current and does not prove that the MOSFET is fully enhanced at the chosen gate voltage.

> [!question]- Why is a gate pull-down useful?
> It defines the off state while the controller pin is high impedance during reset or startup.

## Sources

- *Practical Electronics for Inventors*, 4th ed., semiconductor and FET sections (user-provided textbook; confirm exact page references in the copy before quoting).
- [onsemi MOSFET documentation](https://www.onsemi.com/)
- [Infineon MOSFET application information](https://www.infineon.com/)
- [Texas Instruments gate-driver resources](https://www.ti.com/)

## Related Notes

- [[02 Semiconductor and Switching/11 BJT Transistor|10 BJT Transistor]]
- [[01 Electrical Foundations/04 Resistor|Resistor]]
- [[01 Electrical Foundations/07 Semiconductor and Discrete Devices|Semiconductor and Discrete Devices]]
