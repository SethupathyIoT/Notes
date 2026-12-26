---
title: Capacitor
tags:
  - electronics
  - capacitor
  - passive-component
created: 2026-12-18
type: concept-note
related:
  - "[[04 Resistor]]"
  - "[[06 Inductor]]"
  - "[[03 Ohms Law]]"
---

# Capacitor

> [!abstract] In one line
> A **capacitor** stores electrical energy in an electric field between two conductive plates separated by an insulating material called a dielectric.

## Capacitor Circuit Diagrams

![Capacitor applications: AC coupling, supply decoupling and RC timing](../_assets/capacitor-circuit-guide.svg)

![Capacitor schematic symbols: non-polarized, polarized and variable](../_assets/capacitor-symbols.svg)

![[Attachments/capacitor-field-and-curve.svg]]

> [!important] Two placements, two jobs
> - **Coupling:** capacitor in series with a signal path. It blocks steady DC while allowing changing signal components to pass.
> - **Decoupling/bypass:** capacitor in parallel between supply and ground. It provides a local path for supply noise and transient current.
> - **RC timing:** a resistor controls how quickly capacitor voltage changes.

## Practical Capacitor Circuits

### 1. AC coupling

A series capacitor connects signal stages while preventing the DC bias of one stage from directly shifting the next stage. Choose its value for the signal frequency range and the input resistance of the following stage.

For a simple first-order high-pass network with a resistive load:

$$
f_c=\frac{1}{2\pi RC}
$$

Below cutoff frequency, attenuation increases. The actual response depends on both stage impedances.

### 2. Supply decoupling

Connect a suitable capacitor from the IC supply rail to ground, physically close to the IC supply and ground pins. Keep the connection short. A common starting point for a digital IC is a 100 nF ceramic capacitor, but the exact value, dielectric, voltage rating, and placement must follow the IC datasheet and PCB design.

~~~mermaid
flowchart LR
    VCC["Supply rail"] --> IC["IC VDD"]
    VCC --> C["Decoupling capacitor"]
    C --> GND["Ground"]
    IC --> GND
~~~

The textbook discusses combining different capacitor values for different transient-frequency ranges. Treat those as design examples, not universal mandatory values.

### 3. RC timing example

Let $R=10\,k\Omega$ and $C=100\,\mu F$:

$$
\tau=RC=10{,}000\times100\times10^{-6}=1\,s
$$

After one time constant, the charging capacitor reaches about 63.2% of its final voltage. After about five time constants, it is near its final value for many practical purposes.

### 4. Power-supply smoothing

A capacitor after a rectifier stores charge near waveform peaks and supplies the load as the input falls between peaks. The remaining variation is ripple. Selection must consider capacitance, ripple-current rating, ESR, voltage rating, load current, and rectifier frequency.

> [!warning] Real capacitors are not ideal
> Check tolerance, voltage rating, polarity, leakage, ESR, ripple-current rating, temperature range, and frequency behavior. A polarized electrolytic capacitor must be connected with correct polarity. Never use an ordinary capacitor directly across mains.

> [!info] Book reference
> *Practical Electronics for Inventors*, 4th ed., Chapter 3, §3.6, pp. 324–349: capacitance, coupling, bypassing/decoupling, capacitor selection and placement, RC timing, ripple filtering, and arc suppression. Diagrams in this note are original study illustrations.

**Contents:** [[#What is a Capacitor?]] · [[#Why do we use it?]] · [[#Main Concepts]] · [[#Practical Example]] · [[#Key Points]] · [[#Interview Questions]] · [[#Quick Revision]]

---

## What is a Capacitor?

A **capacitor** is a passive electronic component that stores electric charge and energy in an electric field. It has two conductive plates separated by an insulating material called a **dielectric**.

The ability of a capacitor to store charge for a given voltage is called **capacitance**. Capacitance is measured in farads (F).

In simple terms:

- A capacitor stores energy; it does not generate energy.
- It stores energy in the electric field between its plates.
- It charges and discharges when connected to a circuit.
- An ideal capacitor opposes sudden changes in voltage.

## Why do we use it?

1. **Filtering:** Reduces unwanted voltage variations in power supplies.
2. **Decoupling:** Helps keep the supply voltage stable near ICs and microcontrollers.
3. **Coupling:** Passes changing signals between circuit stages while blocking steady DC, when used appropriately.
4. **Timing:** Works with a resistor to create charging and discharging delays.
5. **Energy storage:** Supplies short bursts of energy to a circuit.
6. **Signal processing:** Helps build filters, oscillators and waveform-shaping circuits.

## Main Concepts

### 1. Capacitance, Charge and Voltage

Capacitance is the ratio of the charge stored on either plate to the voltage across the capacitor.

$$
\boxed{C = \frac{Q}{V}}
$$

Rearranging the equation:

$$
Q = CV
$$

| Symbol | Meaning | Unit |
| --- | --- | --- |
| $C$ | Capacitance | farad (F) |
| $Q$ | Magnitude of charge on either plate | coulomb (C) |
| $V$ | Voltage across the capacitor | volt (V) |

> [!example] Example: Calculate stored charge
> Given:
> - Capacitance: $100\,\mu\text{F} = 100 \times 10^{-6}\,\text{F}$
> - Voltage: $5\,\text{V}$
>
> $Q = CV$
>
> $Q = (100 \times 10^{-6}) \times 5$
>
> $Q = 500 \times 10^{-6}\,\text{C}$
>
> $\boxed{Q = 500\,\mu\text{C}}$

### 2. Energy Stored in a Capacitor

A charged capacitor stores energy in its electric field.

$$
\boxed{E = \frac{1}{2}CV^2}
$$

| Symbol | Meaning | Unit |
| --- | --- | --- |
| $E$ | Stored energy | joule (J) |
| $C$ | Capacitance | farad (F) |
| $V$ | Voltage across the capacitor | volt (V) |

> [!example] Example: Calculate stored energy
> Given:
> - Capacitance: $100\,\mu\text{F} = 100 \times 10^{-6}\,\text{F}$
> - Voltage: $5\,\text{V}$
>
> $E = \frac{1}{2}CV^2$
>
> $E = \frac{1}{2} \times (100 \times 10^{-6}) \times 5^2$
>
> $E = 0.00125\,\text{J}$
>
> $\boxed{E = 1.25\,\text{mJ}}$

### 3. Capacitor Current

Current flows into or out of a capacitor when the voltage across it changes. For an ideal capacitor:

$$
\boxed{i = C\frac{dv}{dt}}
$$

- $i$ is capacitor current in amperes (A).
- $C$ is capacitance in farads (F).
- $\frac{dv}{dt}$ is the rate of change of capacitor voltage in volts per second (V/s).

A constant voltage gives zero current after the ideal capacitor has finished charging. A faster voltage change produces a larger current.

### 4. Charging and Discharging in an RC Circuit

An **RC circuit** contains a resistor and a capacitor. The resistor controls how quickly the capacitor charges or discharges.

The time constant is:

$$
\boxed{\tau = RC}
$$

| Symbol | Meaning | Unit |
| --- | --- | --- |
| $\tau$ | Time constant | second (s) |
| $R$ | Resistance | ohm ($\Omega$) |
| $C$ | Capacitance | farad (F) |

For a capacitor charging from zero through a resistor toward a constant supply voltage $V_S$:

$$
V_C(t) = V_S\left(1-e^{-t/RC}\right)
$$

For a capacitor discharging from an initial voltage $V_0$ through a resistor:

$$
V_C(t) = V_0e^{-t/RC}
$$

For a step input, the approximate charging progress is:

| Time | Charging voltage |
| --- | --- |
| $1\tau$ | 63.2% of final voltage |
| $2\tau$ | 86.5% |
| $3\tau$ | 95.0% |
| $4\tau$ | 98.2% |
| $5\tau$ | 99.3% |

> [!example] Example: Calculate the RC time constant
> Given:
> - Resistance: $10\,\text{k}\Omega = 10{,}000\,\Omega$
> - Capacitance: $100\,\mu\text{F} = 0.0001\,\text{F}$
>
> $\tau = RC$
>
> $\tau = 10{,}000 \times 0.0001$
>
> $\boxed{\tau = 1\,\text{s}}$
>
> The capacitor reaches about 63.2% of its final charging voltage after one second, under the stated ideal RC conditions.

### 5. Capacitive Reactance

A capacitor opposes alternating current. This opposition is called **capacitive reactance**, represented by $X_C$.

$$
\boxed{X_C = \frac{1}{2\pi fC}}
$$

| Symbol | Meaning | Unit |
| --- | --- | --- |
| $X_C$ | Capacitive reactance | ohm ($\Omega$) |
| $f$ | Signal frequency | hertz (Hz) |
| $C$ | Capacitance | farad (F) |

Important behaviour:

- At a higher frequency, capacitive reactance is lower.
- At a lower frequency, capacitive reactance is higher.
- For ideal DC in steady state, frequency is zero and the capacitor blocks current after charging.

> [!example] Example: Calculate capacitive reactance
> Given:
> - Frequency: $50\,\text{Hz}$
> - Capacitance: $100\,\mu\text{F} = 100 \times 10^{-6}\,\text{F}$
>
> $X_C = \frac{1}{2\pi fC}$
>
> $X_C = \frac{1}{2\pi \times 50 \times 100 \times 10^{-6}}$
>
> $X_C \approx 31.8\,\Omega$
>
> $\boxed{X_C \approx 31.8\,\Omega}$

### 6. Capacitors in Series and Parallel

**Parallel connection**

- The voltage across each capacitor is the same.
- The total capacitance is the sum of the individual capacitances.

$$
\boxed{C_T = C_1 + C_2 + C_3 + \cdots}
$$

**Series connection**

- The same magnitude of charge appears on each ideal series capacitor.
- The supply voltage is shared between the capacitors.
- The total capacitance is less than the smallest individual capacitance.

$$
\boxed{\frac{1}{C_T} = \frac{1}{C_1} + \frac{1}{C_2} + \frac{1}{C_3} + \cdots}
$$

For two capacitors in series:

$$
C_T = \frac{C_1C_2}{C_1+C_2}
$$

> [!example] Example: Two capacitors in parallel
> Given $C_1 = 10\,\mu\text{F}$ and $C_2 = 22\,\mu\text{F}$.
>
> $C_T = C_1 + C_2$
>
> $C_T = 10 + 22$
>
> $\boxed{C_T = 32\,\mu\text{F}}$

## Practical Example

### Decoupling a Microcontroller Supply

A capacitor is commonly connected between the supply and ground pins near a microcontroller. It helps supply short transient currents and reduces local supply-voltage disturbances.

### Components / Requirements

- [ ] Microcontroller development board, such as an ESP32 board
- [ ] One $100\,\text{nF}$ ceramic capacitor for local high-frequency decoupling
- [ ] One suitable bulk capacitor, for example $10\,\mu\text{F}$, if recommended by the board or circuit design
- [ ] Jumper wires or a breadboard

### Steps

1. Turn off the power before wiring.
2. Connect one capacitor terminal to the board's 3.3 V supply rail.
3. Connect the other terminal to GND.
4. Place the capacitor physically close to the supply pins or the circuit being decoupled.
5. Check the capacitor's voltage rating and polarity, if it is polarized, before applying power.

```mermaid
flowchart TD
    VCC["3.3 V rail"] --> MCU["Microcontroller VDD"]
    VCC --> CAP["100 nF decoupling capacitor"]
    CAP --> GND["GND rail"]
    MCU --> CORE["Microcontroller"]
    CORE --> GND
```

> [!success] What this does
> The capacitor provides a local path for fast changes in supply current and helps reduce supply noise. It does not replace a correctly designed power supply.

> [!warning] Important safety points
> - Never exceed the capacitor's rated working voltage.
> - Observe polarity for electrolytic and other polarized capacitors. Reversing polarity can damage them and may cause them to vent or rupture.
> - A capacitor can remain charged after power is removed. Discharge it safely before handling a circuit.
> - Do not connect an ordinary capacitor directly across mains voltage. Mains applications require correctly specified safety-rated components and suitable circuit design.
> - A capacitor's real behaviour is affected by tolerance, leakage, equivalent series resistance (ESR), temperature and frequency.

## Key Points

1. A capacitor stores energy in an electric field.
2. Capacitance is measured in farads (F).
3. The basic charge relationship is $Q = CV$.
4. Stored energy is $E = \frac{1}{2}CV^2$.
5. Capacitor current depends on how quickly its voltage changes: $i = C\frac{dv}{dt}$.
6. The RC time constant is $\tau = RC$.
7. Capacitive reactance decreases when frequency increases.
8. In parallel, capacitances add. In series, reciprocals add.
9. Electrolytic capacitors are generally polarized. Ceramic capacitors are generally non-polarized.
10. Always check capacitance, voltage rating, tolerance, temperature range and polarity where applicable.

## Interview Questions

> [!question]- Q1. What is a capacitor?
> A capacitor is a passive component that stores electrical energy in an electric field between two conductive plates separated by a dielectric.

> [!question]- Q2. What is capacitance, and what is its unit?
> Capacitance is the charge stored per unit voltage. Its SI unit is the farad (F).

> [!question]- Q3. What happens when a capacitor is connected to a DC supply?
> It initially draws charging current. As its voltage approaches the supply voltage, the current decreases. In an ideal circuit, current becomes zero after it is fully charged.

> [!question]- Q4. Why does a capacitor block DC but pass AC?
> In steady-state DC, the voltage is constant, so an ideal capacitor carries no current after charging. With AC, the voltage changes continuously, so current flows as the capacitor repeatedly charges and discharges. The amount of opposition depends on frequency and capacitance.

> [!question]- Q5. What is the time constant of an RC circuit?
> It is the product of resistance and capacitance, $\tau = RC$. It describes the speed of charging or discharging.

> [!question]- Q6. What happens to capacitive reactance when frequency increases?
> Capacitive reactance decreases because $X_C = \frac{1}{2\pi fC}$.

> [!question]- Q7. What is the difference between a ceramic and an electrolytic capacitor?
> Ceramic capacitors are generally non-polarized and commonly used for decoupling and filtering. Electrolytic capacitors provide relatively high capacitance in a compact size and are usually polarized.

> [!question]- Q8. Why is a capacitor placed near an IC's supply pins?
> It provides local transient current and helps reduce supply noise caused by rapid changes in current demand.

> [!question]- Q9. What happens if a polarized capacitor is connected in reverse?
> It may become damaged, overheat, leak or vent. The exact outcome depends on the capacitor and the reverse voltage. Correct polarity must be observed.

> [!question]- Q10. How are capacitors connected to increase total capacitance?
> Connect them in parallel. The total capacitance is the sum of the individual capacitances.

## Quick Revision

> [!summary] Capacitor cheat sheet
> - Charge: $Q = CV$
> - Capacitance: $C = \frac{Q}{V}$
> - Stored energy: $E = \frac{1}{2}CV^2$
> - Current: $i = C\frac{dv}{dt}$
> - RC time constant: $\tau = RC$
> - Charging: $V_C(t) = V_S(1-e^{-t/RC})$
> - Discharging: $V_C(t) = V_0e^{-t/RC}$
> - Capacitive reactance: $X_C = \frac{1}{2\pi fC}$
> - Parallel: $C_T = C_1 + C_2 + \cdots$
> - Series: $\frac{1}{C_T} = \frac{1}{C_1} + \frac{1}{C_2} + \cdots$

---

## Related Notes

- [[04 Resistor]]
- [[06 Inductor]]
- [[03 Ohms Law]]
- [[Capacitor]] — longer book extract with page scans
