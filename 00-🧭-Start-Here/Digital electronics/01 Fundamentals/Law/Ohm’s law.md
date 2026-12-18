---
title: Ohm's Law
aliases:
  - Ohms Law
  - V = IR
tags:
  - electronics
  - basics
  - esp32
  - formulas
created: 2026-12-18
type: concept-note
related:
  - "[[Voltage]]"
  - "[[Current]]"
  - "[[Resistance]]"
  - "[[Electrical Power]]"
  - "[[ESP32]]"
  - "[[LED]]"
---

# Ohm's Law

> [!abstract] In one line
> $V = I \times R$ — voltage, current and resistance are tied together in every electrical circuit.

**Contents:** [[#What is Ohm's Law?]] · [[#Why do we use it?]] · [[#Formula]] · [[#Rearrangements]] · [[#Electrical Power]] · [[#Practical: ESP32 + LED]] · [[#Key Points]] · [[#Interview Questions]] · [[#Quick Revision]]

---

## What is Ohm's Law?

Ohm's Law describes the relationship between [[Voltage]], [[Current]] and [[Resistance]] in an electrical circuit.

It states that the current flowing through a conductor is **directly proportional** to the voltage across it, provided temperature and other physical conditions stay constant.

In simple terms:
- Higher voltage → higher current (if resistance stays constant)
- Higher resistance → lower current (if voltage stays constant)

## Why do we use it?

Ohm's Law is used in electronics and electrical engineering to:

1. Calculate the current flowing through a circuit
2. Find the required resistance for an [[LED]]
3. Calculate voltage drops across components
4. Select suitable resistors for circuits
5. Protect LEDs and GPIO pins from excessive current
6. Understand and troubleshoot circuits

## Formula

$$
\boxed{V = I \times R}
$$

| Symbol | Meaning    | Unit        |
| ------ | ---------- | ----------- |
| V      | Voltage    | Volt (V)    |
| I      | Current    | Ampere (A)  |
| R      | Resistance | Ohm (Ω)     |

## Rearrangements

Starting from $V = I \times R$, we can solve for any of the three quantities.

### A. Find Voltage

$$
\boxed{V = I \times R}
$$

> [!example] Example
> Current = 2 A, Resistance = 5 Ω
> $$V = 2 \times 5 = 10\,V$$

### B. Find Current

Divide both sides by $R$:

$$
\boxed{I = \frac{V}{R}}
$$

> [!example] Example
> Voltage = 12 V, Resistance = 6 Ω
> $$I = \frac{12}{6} = 2\,A$$

### C. Find Resistance

Divide both sides by $I$:

$$
\boxed{R = \frac{V}{I}}
$$

> [!example] Example
> Voltage = 12 V, Current = 2 A
> $$R = \frac{12}{2} = 6\,\Omega$$

### Formula Summary

| Find       | Formula         |
| ---------- | --------------- |
| Voltage    | $V = I \times R$ |
| Current    | $I = V / R$      |
| Resistance | $R = V / I$      |

> [!note]
> These are algebraic rearrangements of Ohm's Law, not calculus derivatives.

## Electrical Power

Electrical power tells us how much electrical energy a component consumes per unit of time. Unit: **Watt (W)**.

Main formula:

$$
\boxed{P = V \times I}
$$

Using Ohm's Law, two more forms can be derived:

- Substitute $V = IR$:

$$
\boxed{P = I^2 R}
$$

- Substitute $I = V/R$:

$$
\boxed{P = \frac{V^2}{R}}
$$

| Know          | Use           |
| ------------- | ------------- |
| $V$ and $I$   | $P = VI$      |
| $I$ and $R$   | $P = I^2 R$   |
| $V$ and $R$   | $P = V^2 / R$ |

## Practical: ESP32 + LED

### Components Required

- [ ] [[ESP32]] development board
- [ ] One [[LED]]
- [ ] One 330 Ω resistor
- [ ] Jumper wires

### Circuit Connection

Connect everything **in series**:

`ESP32 GPIO 23` → `330 Ω resistor` → `LED Anode (+)`
`LED Cathode (−)` → `ESP32 GND`

```mermaid
flowchart TD
    A["ESP32 GPIO 23 (3.3 V)"] --> B["330 Ω Resistor"]
    B --> C["LED Anode (+)"]
    C --> D["LED Cathode (−)"]
    D --> E["GND"]
```

> [!question] Why do we need a resistor?
> An LED has very low resistance once it starts conducting. Connected directly to a GPIO pin, it can draw excessive current and damage the LED or the GPIO. The resistor **limits the current**.

### Step 1: Identify the values

| Quantity                    | Value  |
| --------------------------- | ------ |
| ESP32 GPIO voltage          | 3.3 V  |
| Red LED forward voltage ($V_f$) | 2.0 V  |
| Resistor                    | 330 Ω  |

### Step 2: Voltage across the resistor

$$
V_R = V_{GPIO} - V_f = 3.3 - 2.0 = 1.3\,V
$$

### Step 3: LED current

Using Ohm's Law:

$$
I = \frac{V_R}{R} = \frac{1.3}{330} = 0.00394\,A
$$

Convert to milliamperes:

$$
\boxed{I = 3.94\,mA}
$$

### Step 4: Resistor power

$$
P = I^2 R = (0.00394)^2 \times 330
$$

$$
\boxed{P \approx 0.0051\,W}
$$

A standard **1/4 W** resistor is more than enough.

### Final Result

> [!success] Result
> - GPIO voltage: **3.3 V**
> - LED forward voltage: **2.0 V**
> - Resistor: **330 Ω**
> - LED current: **≈ 3.94 mA**
> - Resistor power: **≈ 0.0051 W**
>
> A suitable low-current LED circuit, assuming the LED's datasheet supports this operating current.

> [!tip] Resistor formula for any LED
> $$R = \frac{V_{supply} - V_f}{I_{desired}}$$

## Key Points

1. Voltage is the electrical potential difference.
2. Current is the flow of electric charge.
3. Resistance opposes the flow of current.
4. Increasing resistance **decreases** current at constant voltage.
5. Increasing voltage **increases** current at constant resistance.
6. Always use a current-limiting resistor in a basic LED circuit.
7. Check the ESP32 GPIO current limits and the LED datasheet before choosing values.

> [!warning]
> Never connect an LED directly to a GPIO pin without a resistor.

## Interview Questions

> [!question]- Q1. What is Ohm's Law?
> Current is directly proportional to voltage and inversely proportional to resistance, under constant physical conditions.

> [!question]- Q2. What happens to current when resistance increases?
> Current decreases if voltage remains constant.

> [!question]- Q3. Why do we use a resistor with an LED?
> To limit the current and protect the LED from excessive current.

> [!question]- Q4. What is the SI unit of resistance?
> Ohm (Ω).

> [!question]- Q5. What is the difference between voltage and current?
> Voltage is the potential difference that drives current through a circuit. Current is the rate of flow of electric charge.

## Quick Revision

> [!summary] Cheat sheet
> $$V = IR \qquad I = \frac{V}{R} \qquad R = \frac{V}{I}$$
> $$P = VI = I^2R = \frac{V^2}{R}$$

**Remember:** Ohm's Law is one of the fundamental building blocks of electronics and embedded systems.

---

## Related Notes

- [[Voltage]]
- [[Current]]
- [[Resistance]]
- [[Electrical Power]]
- [[ESP32]]
- [[LED]]
