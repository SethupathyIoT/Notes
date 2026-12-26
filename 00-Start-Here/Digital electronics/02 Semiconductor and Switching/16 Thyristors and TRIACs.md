---
title: Thyristors and TRIACs
tags:
  - electronics
  - thyristor
  - scr
  - triac
created: 2026-12-19
type: concept-note
related:
  - "[[02 Semiconductor and Switching/09 Diode|08 Diode]]"
  - "[[07 Hardware Interfaces/36 Power, Regulators and Protection|Power Regulators and Protection]]"
---

# Thyristors and TRIACs

> [!abstract] At a glance
> SCRs and TRIACs are latching power-semiconductor switches. They are supporting power-electronics components rather than core Boolean logic elements, but they are useful when digital control must switch larger AC or DC loads.

**Contents:** [[#SCR structure and terminals]] · [[#Latching behavior]] · [[#TRIAC operation]] · [[#Digital control interface]] · [[#Safety]] · [[#Interview questions]] · [[#Sources]]

---

## SCR structure and terminals

An SCR (silicon-controlled rectifier) has anode, cathode and gate. It blocks forward voltage until triggered (under specified conditions), then conducts and remains on while current stays above its holding-current requirement. It turns off when current falls below the holding level or through a suitable commutation method.

![SCR and TRIAC symbols](../_assets/thyristor-symbols.svg)

## Latching behavior

Important parameters include:
- Latching current: minimum anode current needed immediately after triggering to remain on.
- Holding current: minimum current needed to keep the SCR conducting.
- Gate trigger current/voltage.
- Repetitive off-state voltage and on-state current.
- $di/dt$, $dv/dt$, surge current and thermal limits.

A short gate pulse may trigger an SCR, but removing the gate signal does not normally turn it off.

## TRIAC operation

A TRIAC is a bidirectional thyristor commonly used for AC switching. It can conduct in both current directions after suitable gate triggering. Trigger sensitivity depends on quadrant and device characteristics. Inductive loads complicate commutation and can cause unwanted triggering.

## Digital control interface

A microcontroller GPIO must not drive a power SCR/TRIAC gate directly unless the manufacturer's requirements and isolation architecture explicitly allow it. A driver/opto-triac may be required. Design the load path, snubber, fuse, thermal management, creepage and clearance for the actual AC voltage and load.

## Safety

> [!danger] Mains voltage
> AC mains circuits can cause fatal shock and fire. This note is conceptual only, not a mains construction guide. Use certified isolated driver modules and have mains designs reviewed and tested by qualified personnel.

## Interview questions

> [!question]- Why is an SCR called a latching device?
> Once triggered, it continues conducting after the gate drive is removed, provided anode current remains above the holding current.

> [!question]- What is the difference between an SCR and a TRIAC?
> An SCR is normally a unidirectional controlled switch; a TRIAC is a bidirectional AC switch.

> [!question]- What is holding current?
> The minimum main-terminal current required to maintain conduction after the device has latched.

## Sources

- *Practical Electronics for Inventors*, 4th ed., semiconductor and thyristor sections (user-provided textbook).
- [STMicroelectronics thyristor and triac datasheets](https://www.st.com/)
- [Littelfuse thyristor application resources](https://www.littelfuse.com/)

## Related Notes

- [[02 Semiconductor and Switching/09 Diode|08 Diode]]
- [[07 Hardware Interfaces/36 Power, Regulators and Protection|Power Regulators and Protection]]
