---
title: JFET
tags:
  - electronics
  - jfet
  - transistor
  - semiconductor
created: 2026-12-19
type: concept-note
related:
  - "[[02 Semiconductor and Switching/12 MOSFET|MOSFET]]"
  - "[[02 Semiconductor and Switching/11 BJT Transistor|10 BJT Transistor]]"
---

# JFET

> [!abstract] At a glance
> A junction field-effect transistor (JFET) is a voltage-controlled device in which a reverse-biased gate-channel PN junction controls channel current. It is commonly used for analog signal handling, not as the default modern digital power switch.

**Contents:** [[#Symbol and terminals]] · [[#Operation]] · [[#JFET and MOSFET comparison]] · [[#Selection and precautions]] · [[#Interview questions]] · [[#Sources]]

---

## Symbol and terminals

![JFET symbols](../_assets/jfet-symbols.svg)

A JFET has Gate (G), Drain (D), and Source (S). The gate arrow convention distinguishes N-channel and P-channel symbols; check the symbol standard used in your schematic tool.

## Operation

In an N-channel JFET, the gate-channel junction is normally reverse-biased. Making gate voltage more negative increases depletion regions and narrows the channel, reducing drain current. At a sufficiently negative gate-source voltage, the channel is cut off.

A simplified Shockley relation for the transfer characteristic is:

$$I_D=I_{DSS}\left(1-\frac{V_{GS}}{V_{GS(off)}}\right)^2$$

This equation is an idealized model over its applicable region. Use the particular JFET datasheet and its parameter spread for design; $I_{DSS}$ and cutoff voltage vary substantially.

## JFET and MOSFET comparison

| Feature | JFET | MOSFET |
|---|---|---|
| Gate structure | Reverse-biased PN junction | Insulated gate |
| Typical input current | Very low reverse leakage | Very low DC gate current |
| Default enhancement type | Common JFET is depletion-mode | Enhancement-mode common in digital switching |
| Common role | Low-noise analog, constant-current circuits | Digital/power switching, analog |
| Gate caution | Avoid forward-biasing gate junction | Avoid exceeding gate oxide voltage |

## Selection and precautions

Check drain-source breakdown, gate reverse-voltage rating, $I_{DSS}$ range, cutoff voltage, noise, capacitance, and thermal limits. JFET device pinouts are not standardized across packages or vendors.

## Interview questions

> [!question]- How does a JFET control current?
> A reverse-biased gate junction creates a depletion region that changes the width of the conductive channel.

> [!question]- What is pinch-off?
> It describes the channel condition where increasing drain voltage no longer produces a proportional increase in drain current over the device's saturation region; it is distinct from cutoff by gate bias.

## Sources

- *Practical Electronics for Inventors*, 4th ed., semiconductor field-effect transistor sections (user-provided textbook).
- [onsemi device datasheets](https://www.onsemi.com/)
- [Vishay JFET and semiconductor documentation](https://www.vishay.com/)

## Related Notes

- [[02 Semiconductor and Switching/12 MOSFET|MOSFET]]
- [[02 Semiconductor and Switching/11 BJT Transistor|10 BJT Transistor]]
