---
title: Capacitor
tags:
  - electronics
  - components
  - capacitor
created: 2026-12-18
type: concept-note
related:
  - "[[03 Ohms Law]]"
  - "[[04 Resistor]]"
  - "[[05 Capacitor]]"
  - "[[09 Diode]]"
---

# Capacitor

> [!abstract] In one line
> A **capacitor** stores energy in an electric field; its capacitance is measured in farads, with charge $Q = CV$ and stored energy $E = \frac{1}{2}CV^2$.

> [!note] Companion note
> This is the longer book-extract version. The vault's working lesson is [[05 Capacitor]]; this page keeps the detailed explanation and page scans.

**Contents:** [[#What is a Capacitor?]] · [[#Why do we use it?]] · [[#Main Concepts]] · [[#Practical Example]] · [[#Key Points]] · [[#Interview Questions]] · [[#Quick Revision]]

---

## What is a Capacitor?

A **capacitor** is a passive electronic component that stores energy in an **electric field**. A simple capacitor has two conductive plates separated by an insulating material called a **dielectric**.

When a voltage is applied, equal and opposite charges build up on the plates. The capacitor can later release energy back into a circuit.

In simple terms:
- A capacitor stores separated electric charge and energy.
- It resists sudden changes in its voltage.
- It does not behave like a battery: it stores a limited amount of energy and its voltage changes as it charges or discharges.

### Basic construction

- **Conductive plates:** surfaces on which charge accumulates.
- **Dielectric:** insulating material between the plates. It may be air, ceramic, plastic film, oxide, or another material.
- **Terminals:** connections to the two plates.

For an ideal parallel-plate capacitor, capacitance increases with plate area and dielectric permittivity, and decreases as the plate spacing increases.

![[Attachments/Capacitor/Book Page 355.png]]

*Reference image: Practical Electronics for Inventors, 4th Edition, capacitor fundamentals, printed page 326.*

## Why do we use it?

1. **Energy storage:** temporarily stores energy for backup or pulse applications.
2. **Decoupling:** supplies short bursts of current near an IC and reduces supply disturbance.
3. **Filtering:** reduces unwanted ripple or noise in power supplies.
4. **Coupling:** passes changing AC signals between stages while blocking steady DC.
5. **Timing:** works with a resistor to create delays and timing intervals.
6. **Frequency selection:** forms filters, oscillators and resonant circuits with resistors or inductors.
7. **Transient suppression:** helps absorb or shape voltage transients in suitable protection networks.
8. **Power-factor and motor circuits:** selected capacitor types are used in AC equipment for phase shifting and power-factor correction.

## Main Concepts

### 1. Units of Capacitance

The SI unit of capacitance is the **farad**, symbol F.

One farad is a very large capacitance for many ordinary circuits, so smaller units are common.

| Unit | Symbol | Equivalent in farads |
|---|---:|---:|
| Farad | F | $1\,\text{F}$ |
| Millifarad | mF | $10^{-3}\,\text{F}$ |
| Microfarad | µF | $10^{-6}\,\text{F}$ |
| Nanofarad | nF | $10^{-9}\,\text{F}$ |
| Picofarad | pF | $10^{-12}\,\text{F}$ |

Useful conversions:

- $1\,\text{F} = 1{,}000\,\text{mF}$
- $1\,\text{mF} = 1{,}000\,\mu\text{F}$
- $1\,\mu\text{F} = 1{,}000\,\text{nF}$
- $1\,\text{nF} = 1{,}000\,\text{pF}$
- $1\,\mu\text{F} = 1{,}000{,}000\,\text{pF}$

### 2. Capacitance

**Capacitance** is the ability of a capacitor to store charge per unit voltage.

$$
\boxed{C = \frac{Q}{V}}
$$

Rearranging:

$$
Q = CV
$$

| Symbol | Meaning | Unit |
|---|---|---|
| $C$ | Capacitance | Farad (F) |
| $Q$ | Charge | Coulomb (C) |
| $V$ | Voltage across capacitor | Volt (V) |

For an ideal parallel-plate capacitor:

$$
C = \frac{\varepsilon A}{d}
$$

Here, $\varepsilon$ is the dielectric permittivity, $A$ is the overlapping plate area, and $d$ is the distance between plates.

This means:
- Larger plate area gives higher capacitance.
- A dielectric with higher permittivity gives higher capacitance.
- Greater plate spacing gives lower capacitance.

> [!example] Calculate charge
> Given: $C = 100\,\mu\text{F}$ and $V = 5\,\text{V}$.
>
> Convert capacitance:
>
> $$
> C = 100 \times 10^{-6}\,\text{F}
> $$
>
> Use $Q = CV$:
>
> $$
> Q = 100 \times 10^{-6} \times 5
> $$
>
> $$
> Q = 500 \times 10^{-6}\,\text{C}
> $$
>
> $$
> \boxed{Q = 500\,\mu\text{C}}
> $$

### 3. Current and Voltage Relationship

The current through an ideal capacitor is related to how quickly its voltage changes.

$$
\boxed{i(t) = C\frac{dv(t)}{dt}}
$$

- If capacitor voltage is constant, ideal capacitor current is zero.
- If voltage changes quickly, current can be large.
- A capacitor opposes an instantaneous change in its own voltage.

For constant current:

$$
\boxed{\Delta V = \frac{I\Delta t}{C}}
$$

This is useful for estimating voltage droop when a capacitor supplies a load for a short time.

### 4. Energy Stored in a Capacitor

Energy is stored in the electric field between the plates.

$$
\boxed{E = \frac{1}{2}CV^2}
$$

| Symbol | Meaning | Unit |
|---|---|---|
| $E$ | Stored energy | Joule (J) |
| $C$ | Capacitance | Farad (F) |
| $V$ | Voltage | Volt (V) |

> [!example] Calculate stored energy
> Given: $C = 100\,\mu\text{F}$ and $V = 5\,\text{V}$.
>
> $$
> E = \frac{1}{2}\times 100\times10^{-6}\times 5^2
> $$
>
> $$
> E = 0.5\times100\times10^{-6}\times25
> $$
>
> $$
> \boxed{E = 1.25\,\text{mJ}}
> $$

### 5. Capacitors in Parallel

When capacitors are connected in parallel, each capacitor has the same voltage. Their capacitances add.

$$
\boxed{C_T = C_1 + C_2 + C_3 + \cdots}
$$

> [!example] Parallel calculation
> Given: $C_1 = 10\,\mu\text{F}$ and $C_2 = 22\,\mu\text{F}$.
>
> $$
> C_T = 10 + 22
> $$
>
> $$
> \boxed{C_T = 32\,\mu\text{F}}
> $$

### 6. Capacitors in Series

When capacitors are connected in series, the same charge magnitude appears on each ideal capacitor, and the total voltage is shared. The equivalent capacitance is smaller than the smallest individual capacitance.

$$
\boxed{\frac{1}{C_T} = \frac{1}{C_1}+\frac{1}{C_2}+\frac{1}{C_3}+\cdots}
$$

For two capacitors:

$$
\boxed{C_T = \frac{C_1C_2}{C_1+C_2}}
$$

> [!example] Series calculation
> Given: $C_1 = 10\,\mu\text{F}$ and $C_2 = 20\,\mu\text{F}$.
>
> $$
> C_T = \frac{10\times20}{10+20}
> $$
>
> $$
> C_T = \frac{200}{30}
> $$
>
> $$
> \boxed{C_T \approx 6.67\,\mu\text{F}}
> $$

![[Attachments/Capacitor/Book Page 356.png]]

*Reference image: Practical Electronics for Inventors, 4th Edition, printed page 327.*

### 7. RC Time Constant

An **RC circuit** contains a resistor and a capacitor. The time constant tells us how quickly the capacitor charges or discharges through the resistor.

$$
\boxed{\tau = RC}
$$

| Symbol | Meaning | Unit |
|---|---|---|
| $\tau$ | Time constant | Second (s) |
| $R$ | Resistance | Ohm (Ω) |
| $C$ | Capacitance | Farad (F) |

For a capacitor charging from an ideal DC source:

$$
V_C(t)=V_S\left(1-e^{-t/RC}\right)
$$

For a capacitor discharging from initial voltage $V_0$:

$$
V_C(t)=V_0e^{-t/RC}
$$

At approximately:
- $1\tau$: charging reaches 63.2% of final voltage; discharging falls to 36.8%.
- $3\tau$: charging reaches about 95%; discharging falls to about 5%.
- $5\tau$: charging reaches about 99.3%; discharging falls to about 0.7%.

> [!example] RC time constant
> Given: $R = 10\,\text{k}\Omega$ and $C = 100\,\mu\text{F}$.
>
> $$
> \tau = RC
> $$
>
> $$
> \tau = 10{,}000 \times 100\times10^{-6}
> $$
>
> $$
> \boxed{\tau = 1\,\text{s}}
> $$
>
> The capacitor reaches about 63.2% of its final voltage after one second under the ideal charging conditions.

![[Attachments/Capacitor/Book Page 357.png]]

*Reference image: Practical Electronics for Inventors, 4th Edition, printed page 328.*

### 8. Capacitive Reactance

**Capacitive reactance** is the opposition a capacitor presents to AC current. It depends on frequency and capacitance.

$$
\boxed{X_C = \frac{1}{2\pi fC}}
$$

| Symbol | Meaning | Unit |
|---|---|---|
| $X_C$ | Capacitive reactance | Ohm (Ω) |
| $f$ | Frequency | Hertz (Hz) |
| $C$ | Capacitance | Farad (F) |

Important:
- At DC steady state, frequency is zero and ideal capacitive reactance tends toward infinity.
- As frequency increases, capacitive reactance decreases.
- For a larger capacitance, reactance is lower at the same frequency.

> [!example] Calculate capacitive reactance
> Given: $C = 100\,\text{nF}$ and $f = 1\,\text{kHz}$.
>
> $$
> X_C = \frac{1}{2\pi \times 1000 \times 100\times10^{-9}}
> $$
>
> $$
> \boxed{X_C \approx 1.59\,\text{k}\Omega}
> $$

![[Attachments/Capacitor/Book Page 358.png]]

*Reference image: Practical Electronics for Inventors, 4th Edition, printed page 329.*

### 9. Real Capacitors: ESR, ESL and Leakage

A real capacitor is not ideal. It has parasitic resistance, inductance and leakage.

| Parameter | Meaning | Why it matters |
|---|---|---|
| ESR | Equivalent Series Resistance | Causes heating and loss under ripple current |
| ESL | Equivalent Series Inductance | Limits high-frequency performance |
| Leakage current | Small current through the dielectric | Matters in long-term storage and high-impedance circuits |
| Tolerance | Allowed capacitance variation | Determines actual capacitance range |
| Dielectric absorption | Some charge appears to recover after discharge | Can cause errors in precision sample-and-hold circuits |
| Temperature coefficient | Capacitance change with temperature | Matters in temperature-sensitive circuits |
| Ripple-current rating | Permitted AC current through the capacitor | Prevents excessive internal heating |
| Self-resonant frequency | Frequency where capacitive and inductive effects balance | Above it, the part may behave inductively |

ESR-related power loss for sinusoidal ripple current:

$$
\boxed{P_{\text{loss}} = I_{\text{RMS}}^2 \times ESR}
$$

The book explains that low ESR is important in high-ripple-current power supplies. It also explains that low ESL and short connections matter for high-frequency decoupling.

### 10. Capacitor Specifications

Before choosing a capacitor, check its datasheet for:

1. **Capacitance:** nominal value, such as $100\,\mu\text{F}$.
2. **Tolerance:** permitted deviation, such as ±10%.
3. **Rated voltage:** maximum specified operating voltage under stated conditions.
4. **Polarity:** whether the capacitor is polarized.
5. **Temperature range:** permitted operating temperatures.
6. **ESR and dissipation factor:** losses at specified frequency and temperature.
7. **Ripple-current rating:** maximum permitted ripple current.
8. **Leakage current:** important for storage and precision circuits.
9. **Frequency behavior:** ESR, ESL and self-resonance.
10. **Lifetime:** especially important for electrolytic capacitors.

> [!warning] Voltage and polarity
> Never exceed the capacitor's rated voltage. A polarized electrolytic or tantalum capacitor must be connected with the correct polarity. Reversing polarity or exceeding ratings can cause failure, venting, or rupture. Use a capacitor specifically safety-rated for mains AC; an ordinary DC-rated capacitor is not a substitute.

### 11. Types of Capacitors

| Type | Main characteristics | Common uses |
|---|---|---|
| Ceramic | Small, low inductance; properties depend strongly on dielectric class | Decoupling, filtering, high-frequency circuits |
| Aluminum electrolytic | High capacitance per cost and volume; polarized; comparatively higher leakage and ESR | Bulk supply filtering and energy buffering |
| Tantalum | Compact, polarized; requires careful voltage and surge-current derating | Compact filtering and decoupling where datasheet conditions are met |
| Polyester film | Stable, low leakage; moderate tolerance | Audio coupling, timing and general signal circuits |
| Polypropylene film | Low loss and good stability | Precision timing, filtering and pulse applications |
| Silver mica | Very stable and low loss, often low capacitance and relatively expensive | RF and resonant circuits |
| Supercapacitor | Extremely high capacitance, low voltage per cell, significant leakage and balancing considerations | Short-duration backup and energy buffering |
| Variable / trimmer | Capacitance can be adjusted | Tuning and calibration |

#### Ceramic capacitor classes

Ceramic capacitors are not all interchangeable:
- **C0G/NP0:** very stable, low loss, useful for precision and RF circuits.
- **X7R:** higher capacitance per size, but capacitance changes with temperature and applied DC bias.
- **Y5V/Z5U:** larger variation with temperature and voltage; avoid where stable capacitance is required.

#### Polarized and non-polarized capacitors

- **Polarized:** has positive and negative terminals. Examples include many aluminum electrolytic and tantalum capacitors.
- **Non-polarized:** can generally be connected either way within its ratings. Examples include ceramic and film capacitors.

![[Attachments/Capacitor/Book Page 364.png]]

*Reference image: Practical Electronics for Inventors, 4th Edition, printed page 335.*

### 12. Capacitor Applications

#### A. Coupling and DC blocking

A coupling capacitor is connected in series with a signal path. It passes changing AC signal components while blocking steady DC, provided the circuit is designed for the relevant frequency range.

For a simple high-pass RC network:

$$
\boxed{f_c = \frac{1}{2\pi RC}}
$$

The actual cutoff depends on the source and load impedances, not just one resistor in every practical circuit.

#### B. Bypass capacitor

A bypass capacitor provides a path for unwanted AC components around a circuit node or component. It can reduce noise in a signal or supply path.

#### C. Power-supply decoupling

A decoupling capacitor is placed close to an IC's power and ground pins. It supplies brief local current demand and helps reduce supply-voltage disturbances.

Practical layout:
- Place the small ceramic capacitor close to the IC supply pin.
- Keep the loop area and trace length small.
- Use a suitable ground return.
- Add bulk capacitance when required by the load and power source.
- Follow the IC manufacturer's recommended capacitor values and layout.

![[Attachments/Capacitor/Book Page 374.png]]

*Reference image: Practical Electronics for Inventors, 4th Edition, printed page 345.*

![[Attachments/Capacitor/Book Page 375.png]]

*Reference image: Practical Electronics for Inventors, 4th Edition, printed page 346.*

#### D. Power-supply ripple filtering

A capacitor after a rectifier stores charge near voltage peaks and supplies the load between peaks, reducing ripple. The required capacitance depends on load current, ripple frequency, and allowed ripple voltage.

For a simple capacitor-input filter approximation:

$$
\boxed{\Delta V \approx \frac{I_{\text{load}}}{f_{\text{ripple}}C}}
$$

For a full-wave rectifier, ripple frequency is twice the AC mains frequency. This is an approximation; real transformer resistance, diode drops, capacitor ESR and load behavior affect the result.

![[Attachments/Capacitor/Book Page 378.png]]

*Reference image: Practical Electronics for Inventors, 4th Edition, printed page 349.*

#### E. Timing and sample-and-hold

- RC networks create delays and timing behavior.
- Sample-and-hold circuits capture an analog voltage and retain it briefly for conversion or processing.
- Low leakage and low dielectric absorption are important for accurate hold circuits.

#### F. Snubber and transient networks

An RC snubber can reduce voltage spikes and ringing across suitable switching loads. Values and component safety ratings must be selected for the actual circuit. Mains-connected snubbers require correctly rated safety components and competent design.

#### G. Supercapacitor backup

Supercapacitors can provide short backup energy for low-power systems. Check cell voltage limits, leakage, balancing requirements for series cells, charging current and usable energy.

### 13. Practical Example: Capacitor for an ESP32 Board

A typical ESP32 development board may use:
- A small ceramic capacitor near the 3.3 V supply pin for high-frequency decoupling.
- A bulk capacitor on the supply rail to support slower load changes.
- Additional capacitance near a sensor or module if its current demand causes supply dips.

Example calculation for a capacitor supplying a brief current pulse:

Given:
- Load current change: $I = 100\,\text{mA}$
- Duration: $\Delta t = 1\,\text{ms}$
- Allowed voltage drop: $\Delta V = 0.1\,\text{V}$

Use:

$$
C = \frac{I\Delta t}{\Delta V}
$$

$$
C = \frac{0.1\times0.001}{0.1}
$$

$$
\boxed{C = 1000\,\mu\text{F}}
$$

This is an ideal estimate. A real design must account for regulator response, capacitor ESR, wiring inductance, tolerance and the actual current waveform. A large capacitor alone does not guarantee a stable ESP32 supply.

### 14. Practical Capacitor Testing

1. Disconnect power before measuring resistance or capacitance.
2. Safely discharge the capacitor through a suitable resistor. Do not short a large capacitor directly with a screwdriver.
3. Confirm voltage is near zero using a meter.
4. Isolate at least one terminal from the circuit for reliable capacitance measurement.
5. Use a multimeter capacitance mode or an LCR meter.
6. Compare the measured value with the marked value and tolerance.
7. Inspect for bulging, leakage, cracks, corrosion or discoloration.
8. For electrolytics, check ESR with a suitable ESR meter when relevant.

> [!warning] Stored energy
> A capacitor can retain a dangerous charge after power is removed. High-voltage and large-energy capacitors require proper discharge procedures and verification with a meter. Do not handle mains or high-voltage capacitor circuits without appropriate training and equipment.

## Practical Example

### Components / Requirements

- [ ] ESP32 development board or low-voltage test circuit
- [ ] Ceramic capacitor, for example 100 nF
- [ ] Electrolytic capacitor, for example 100 µF, with suitable voltage rating
- [ ] Breadboard and jumper wires
- [ ] Multimeter
- [ ] Regulated low-voltage DC supply

### Steps

1. Connect the ESP32 board to a suitable regulated supply.
2. Connect the 100 nF ceramic capacitor between 3.3 V and GND, close to the board's supply pins where practical.
3. Add the 100 µF capacitor across the supply rail, observing polarity if it is electrolytic.
4. Verify that the capacitor voltage rating exceeds the actual rail voltage with suitable design margin.
5. Power the circuit and measure the supply voltage.
6. If testing noise or transient response, use an oscilloscope and compare the supply waveform with and without the capacitors.
7. Do not connect capacitors directly across mains or an unknown supply.

```mermaid
flowchart TD
    A["Switch off the power"] --> B["Check capacitor voltage rating"]
    B --> C["Check polarity if polarized"]
    C --> D["Connect across supply and ground"]
    D --> E["Place ceramic capacitor close to IC"]
    E --> F["Power on and measure supply"]
    F --> G["Observe ripple or noise"]
```

> [!success] Expected result
> - The capacitor provides a local path for high-frequency supply noise.
> - Bulk capacitance can reduce short supply dips, if correctly selected.
> - Actual performance must be verified in the circuit.

## Key Points

1. The SI unit of capacitance is the farad (F).
2. Capacitance is charge divided by voltage: $C = Q/V$.
3. Charge is $Q = CV$.
4. Stored energy is $E = \frac{1}{2}CV^2$.
5. Capacitors add directly in parallel.
6. Reciprocal capacitances add in series.
7. The RC time constant is $\tau = RC$.
8. Capacitive reactance is $X_C = 1/(2\pi fC)$.
9. Real capacitors have ESR, ESL, leakage and tolerance.
10. Capacitor selection depends on capacitance, voltage, dielectric, frequency, ripple current, temperature and lifetime.
11. Ceramic capacitors are common for local high-frequency decoupling; bulk capacitors support lower-frequency load changes.
12. Polarized capacitors must be connected with correct polarity.
13. Always verify component selection using the manufacturer's datasheet.

## Interview Questions

> [!question]- Q1. What is a capacitor?
> A capacitor is a passive component that stores energy in an electric field between two conductive plates separated by a dielectric.

> [!question]- Q2. What is the SI unit of capacitance?
> The SI unit is the farad (F).

> [!question]- Q3. Define capacitance.
> Capacitance is the charge stored per unit voltage: $C = Q/V$.

> [!question]- Q4. What is the formula for charge?
> $Q = CV$.

> [!question]- Q5. What is the formula for energy stored?
> $E = \frac{1}{2}CV^2$.

> [!question]- Q6. What happens when capacitors are connected in parallel?
> Their capacitances add: $C_T = C_1 + C_2 + \cdots$.

> [!question]- Q7. What happens when capacitors are connected in series?
> The reciprocal capacitances add. The equivalent capacitance is less than the smallest individual capacitor.

> [!question]- Q8. What is the RC time constant?
> It is $\tau = RC$, which describes the charging and discharging speed of an RC circuit.

> [!question]- Q9. What is capacitive reactance?
> It is the opposition a capacitor presents to AC current, given by $X_C = 1/(2\pi fC)$.

> [!question]- Q10. Why does a capacitor block DC but pass AC?
> After charging under steady DC, ideal capacitor current becomes zero. With a changing AC voltage, current flows; the amount depends on frequency and capacitance.

> [!question]- Q11. What is a decoupling capacitor?
> It is a capacitor placed near an IC's supply pins to reduce supply disturbances and provide local transient current.

> [!question]- Q12. What is ESR?
> Equivalent Series Resistance models the capacitor's internal resistive losses. It can cause heating under ripple current.

> [!question]- Q13. What is ESL?
> Equivalent Series Inductance models the inductance of the capacitor structure and leads. It limits high-frequency behavior.

> [!question]- Q14. Why must electrolytic capacitor polarity be checked?
> Many electrolytic capacitors are polarized. Reverse voltage can damage them and may cause venting or rupture.

> [!question]- Q15. Which capacitor is commonly used for high-frequency decoupling?
> A suitable low-ESL ceramic capacitor, often a multilayer ceramic type, is commonly used. The exact dielectric and value depend on the circuit and datasheet.

> [!question]- Q16. What is a supercapacitor?
> A supercapacitor is an energy-storage component with very high capacitance, commonly used for short-duration backup and energy buffering.

> [!question]- Q17. What does the voltage rating mean?
> It is the maximum specified operating voltage under the manufacturer's stated conditions. It must not be exceeded.

> [!question]- Q18. Why is capacitor placement important?
> Long traces add inductance and reduce high-frequency effectiveness. Place decoupling capacitors close to the IC supply and ground pins.

## Quick Revision

> [!summary] Cheat sheet
> **Units:** F, mF, µF, nF, pF.
>
> **Capacitance:** $C = Q/V$
>
> **Charge:** $Q = CV$
>
> **Energy:** $E = \frac{1}{2}CV^2$
>
> **Current:** $i = C(dv/dt)$
>
> **Parallel:** $C_T = C_1 + C_2 + \cdots$
>
> **Series:** $1/C_T = 1/C_1 + 1/C_2 + \cdots$
>
> **Time constant:** $\tau = RC$
>
> **Reactance:** $X_C = 1/(2\pi fC)$
>
> **Ripple estimate:** $\Delta V \approx I/(f_{\text{ripple}}C)$
>
> **ESR loss:** $P = I_{\text{RMS}}^2 ESR$

---

## Related Notes

- [[03 Ohms Law]] — voltage, current and resistance
- [[05 Capacitor]] — the vault lesson
- [[09 Diode]]
- [[04 Resistor]]

## Sources and Verification

### Main reference

- Paul Scherz and Simon Monk, *Practical Electronics for Inventors*, 4th Edition, McGraw-Hill Education, 2016.
- Chapter 2, Section 2.23, “Capacitors,” printed pages 94–113: basic operation, charge, energy, RC behavior, AC reactance and capacitive divider.
- Chapter 3, Section 3.6, “Capacitors,” printed pages 324–352: capacitance, series/parallel combinations, RC time constant, reactance, real capacitor parameters, specifications, capacitor types and applications.

### Source audit and clarifications

- The book's fundamental equations are retained. Practical selection guidance is supplemented with modern datasheet-oriented cautions.
- Ceramic capacitors are not all equally stable. C0G/NP0, X7R and Y5V/Z5U have different temperature and DC-bias behavior.
- A capacitor's rated voltage is not a target operating voltage. Use appropriate margin and check the manufacturer's derating guidance.
- Ripple-filter equations are approximations. The relevant ripple frequency depends on rectifier topology.
- The RC cutoff formula assumes a simple first-order network. Real source and load impedances can change the cutoff.
- A capacitor does not automatically stabilize an ESP32 supply. Regulator capability, wiring, transient current and capacitor ESR/ESL also matter.
- The capacitor images are selected page illustrations from the user-provided textbook. They are included as separate image files in the accompanying ZIP.
