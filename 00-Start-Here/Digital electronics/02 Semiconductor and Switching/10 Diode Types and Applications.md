---
title: Diode Types and Applications
tags:
  - electronics
  - diode
  - zener
  - schottky
  - led
created: 2026-12-19
type: concept-note
related:
  - "[[02 Semiconductor and Switching/09 Diode|08 Diode]]"
  - "[[01 Electrical Foundations/04 Resistor|Resistor]]"
  - "[[01 Electrical Foundations/07 Semiconductor and Discrete Devices|Semiconductor and Discrete Devices]]"
---

# Diode Types and Applications

> [!abstract] At a glance
> This note compares common diode families and explains when to choose them. The symbol family resembles the basic PN diode, but construction, ratings, and intended operating region differ.

**Contents:** [[#Reference symbols]] · [[#Type comparison]] · [[#Applications and design checks]] · [[#Practical examples]] · [[#Troubleshooting]] · [[#Interview questions]] · [[#Sources]]

---

## Reference symbols

![Diode symbols](../_assets/diode-symbols.svg)

Symbols are functional identifiers, not package drawings. The exact symbol can differ by drafting standard. In a diode symbol, the bar identifies the cathode.

## Type comparison

| Type                   | Construction / behavior                      | Typical use                       | Important checks                                         |
| ---------------------- | -------------------------------------------- | --------------------------------- | -------------------------------------------------------- |
| General PN rectifier   | PN junction, moderate switching speed        | Rectification, reverse protection | $V_{RRM}$, average and surge current, thermal resistance |
| Small-signal switching | Small junction, low stored charge            | Signal steering, switching        | Forward current, capacitance, reverse recovery           |
| Schottky               | Metal-semiconductor junction                 | Low-voltage, fast rectification   | Leakage, reverse voltage, surge current                  |
| Zener                  | Controlled reverse breakdown                 | Shunt reference, clamp            | Zener voltage at test current, dynamic resistance, power |
| Avalanche              | Controlled avalanche breakdown               | Clamping, protection              | Pulse energy, waveform, clamping voltage                 |
| TVS                    | Optimized transient suppression              | ESD and surge protection          | Working standoff, breakdown, clamp voltage, pulse rating |
| LED                    | Radiative recombination                      | Indicator, display, illumination  | Forward current, $V_F$, thermal limits, optical ratings  |
| Photodiode             | Light generates photocurrent                 | Optical receiver, light sensing   | Responsivity, dark current, capacitance, bias            |
| Varactor               | Reverse voltage changes junction capacitance | RF tuning                         | Capacitance range, Q, voltage, RF parasitics             |
| PIN                    | Intrinsic layer between P and N              | RF switching, photodetection      | Frequency, bias, insertion loss, power                   |

## Applications and design checks

### Rectifier diode
Choose a rectifier based on peak inverse voltage, load current, surge current, frequency, temperature, and package cooling. A part marked “1 A” does not mean it can carry 1 A in every PCB and ambient condition. Read the thermal test conditions.

### Schottky diode
Low forward drop can improve efficiency in low-voltage circuits. The trade-off is often greater reverse leakage and more limited reverse-voltage capability than a comparable silicon PN rectifier.

### Zener diode
A Zener is connected reverse-biased with a current-limiting element. Approximate resistor selection:

$$R_S=\frac{V_{IN}-V_Z}{I_Z+I_L}$$

Check both minimum input / maximum load (to maintain regulation) and maximum input / minimum load (to avoid excessive Zener current). Zener power is approximately $P_Z=V_ZI_Z$.

### TVS diode
A TVS protects a node by conducting strongly during a transient. Select it so its working standoff voltage exceeds normal operation while its clamp voltage remains below the protected circuit's allowed transient voltage at the expected surge current. Layout matters: keep the surge-current path short and low-inductance.

### LED
A resistor-limited LED is suitable for simple indicators:

$$R=\frac{V_S-V_F}{I_F}$$

Use the worst-case supply and LED forward-voltage values. Verify resistor power $P=I_F^2R$ and the driving pin's current limits. For multiple LEDs, do not assume one resistor per parallel LED string can safely balance current.

### Photodiode
Photodiodes may operate in photovoltaic mode (no reverse bias) or photoconductive mode (typically reverse-biased for faster response and lower junction capacitance). A transimpedance amplifier converts small photocurrent into voltage.

## Practical examples

### Example: LED resistor
A red indicator has a nominal $V_F=2.0\text{ V}$ at $I_F=5\text{ mA}$ and is powered from 3.3 V.

$$R=\frac{3.3-2.0}{0.005}=260\ \Omega$$

Choose a standard value such as 270 Ω, then verify actual current and brightness. The 2.0 V value is an assumed operating point for this example, not a universal red-LED specification.

### Example: Zener resistor
Assume $V_{IN}=12\text{ V}$, $V_Z=5.1\text{ V}$, load current $I_L=5\text{ mA}$, and target Zener current $I_Z=5\text{ mA}$.

$$R_S=\frac{12-5.1}{0.010}=690\ \Omega$$

A nearby standard value may be selected only after checking input tolerance, load variation, Zener knee current, and resistor/Zener power. At the nominal point, $P_R=I^2R\approx69\text{ mW}$ and $P_Z\approx25.5\text{ mW}$.

## Troubleshooting

| Symptom | Check |
|---|---|
| LED brightness changes with supply | Supply range, resistor value, LED current |
| Zener voltage collapses | Insufficient current, excess load, wrong connection |
| TVS fails short | Surge energy, wiring inductance, wrong standoff voltage |
| Schottky supply drains when off | Reverse leakage at temperature |
| Photodiode signal is noisy | Ambient light, amplifier bandwidth, grounding, shielding |

> [!warning] Datasheet rule
> Never choose a diode only by its family name. Confirm the exact part number, package pinout, ratings, test conditions, and derating curves.

## Interview questions

> [!question]- Why does a Schottky diode often have a lower forward voltage?
> It uses a metal-semiconductor junction rather than a conventional PN junction, so its conduction mechanism and barrier are different.

> [!question]- Why is a TVS diode placed close to a connector?
> A short path reduces parasitic inductance and helps divert the transient before it reaches sensitive circuitry.

> [!question]- What is the difference between a Zener diode and a TVS diode?
> Both can use reverse breakdown, but a TVS is optimized and specified for transient clamping, while a Zener is commonly used as a reference or low-energy clamp.

> [!question]- Why does an LED need current control?
> Its current rises steeply with forward voltage; a small voltage change can cause a large current change.

## Sources

- *Practical Electronics for Inventors*, 4th ed., Chapter 4, Section 4.2, “Diodes,” pp. 407–426 (user-provided book).
- [Nexperia application notes and product data](https://www.nexperia.com/)
- [onsemi diode and TVS product documentation](https://www.onsemi.com/)
- [Vishay rectifier and optoelectronic documentation](https://www.vishay.com/)

## Related Notes

- [[02 Semiconductor and Switching/09 Diode|08 Diode]]
- [[01 Electrical Foundations/04 Resistor|Resistor]]
- [[01 Electrical Foundations/07 Semiconductor and Discrete Devices|Semiconductor and Discrete Devices]]
