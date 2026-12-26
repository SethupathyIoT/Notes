---
title: Resistor
tags:
  - electronics
  - resistor
  - passive-component
created: 2026-12-18
type: concept-note
related:
  - "[[03 Ohms Law]]"
  - "[[05 Capacitor]]"
  - "[[06 Inductor]]"
---

# Resistor

> [!abstract] In one line
> A **resistor** opposes the flow of electric current. It is used to control current and voltage. Its basic relationship is Ohm's Law: $V = IR$.

## Resistor Circuit Diagrams

![Resistor applications: LED current limiting and voltage divider](../_assets/resistor-circuit-guide.svg)

![Resistor schematic symbols: IEC, ANSI, variable resistor and potentiometer](../_assets/resistor-symbols.svg)

> [!tip] Read the circuits
> - **LED current limiting:** resistor in series with the LED; calculate $R=(V_S-V_F)/I_{LED}$.
> - **Voltage divider:** two series resistors create an output at their junction. Measure output across $R_2$.

## More Practical Applications

### Pull-up resistor

A pull-up resistor connects a digital input to its logic supply. With the switch open, the input is held HIGH. When the switch closes to ground, the input becomes LOW.

~~~mermaid
flowchart TD
    VCC["3.3 V"] --> R["Pull-up resistor"]
    R --> NODE["GPIO input"]
    NODE --> SW["Push button"]
    SW --> GND["GND"]
~~~

Select the resistance using the microcontroller input specifications and connected device requirements. Internal pull-up values are device-dependent.

### Potentiometer as a voltage divider

A potentiometer has two end terminals and a movable wiper. Connect the ends across a supply and use the wiper as an adjustable output. The textbook distinguishes this three-terminal voltage-divider use from a two-terminal variable-resistance use.

~~~mermaid
flowchart LR
    VCC["VCC"] --> A["Potentiometer end A"]
    A --> TRACK["Resistive track"]
    TRACK --> B["Potentiometer end B"]
    W["Wiper"] --> OUT["Adjustable Vout"]
    GND["GND"] --> B
~~~

> [!warning] Potentiometer ratings
> Do not exceed voltage, power, or wiper-current ratings. Its power rating assumes heat is distributed over the resistive element; using only a small portion can cause local overheating.

### Component-selection checklist

- Resistance value and tolerance
- Rated power and derating at operating temperature
- Maximum working voltage
- Pulse/surge capability where relevant
- Temperature coefficient (TCR)
- Package size, mounting, and environmental conditions

> [!info] Book reference
> *Practical Electronics for Inventors*, 4th ed., Chapter 2, §2.12, pp. 50–61; Chapter 3, §3.5, pp. 299–323. Circuit illustrations in this note are original redraws for study.

**Contents:** [[#What is a Resistor?]] · [[#Why do we use it?]] · [[#Main Concepts]] · [[#Practical Example]] · [[#Key Points]] · [[#Interview Questions]] · [[#Quick Revision]] · [[#Source Audit]] · [[#Sources]]

---

## What is a Resistor?

A **resistor** is a passive electronic component that opposes the flow of electric current. Its resistance is measured in ohms ($\Omega$).

A resistor does not generate electrical energy. When current flows through it, electrical energy is mainly converted into heat.

In simple terms:

- A resistor controls how much current flows in a circuit.
- A resistor can create a required voltage drop.
- A resistor can protect components from excessive current when correctly selected.

## Why do we use it?

1. **Current limiting:** Limits current through components such as LEDs.
2. **Voltage division:** Produces a fraction of an input voltage using a resistor network.
3. **Biasing:** Helps establish a required operating voltage or current in transistor circuits.
4. **Pull-up and pull-down:** Keeps a digital input at a defined HIGH or LOW level when no active signal is driving it.
5. **Signal conditioning:** Works with capacitors and other components to filter or shape signals.
6. **Current sensing:** A small resistor can produce a measurable voltage proportional to current.

## Main Concepts

### 1. Resistance and Ohm's Law

**Resistance** is the opposition a component provides to current. The relationship between voltage, current, and resistance is described by [[03 Ohms Law]].

$$
\boxed{V = IR}
$$

The same equation can be rearranged to calculate current or resistance:

$$
I = \frac{V}{R}
$$

$$
R = \frac{V}{I}
$$

| Symbol | Meaning | Unit |
| --- | --- | --- |
| $V$ | Voltage across the resistor | volt (V) |
| $I$ | Current through the resistor | ampere (A) |
| $R$ | Resistance | ohm ($\Omega$) |

> [!example] Example: Calculate current
> Given:
> - Supply voltage: $12\,\text{V}$
> - Resistance: $1\,\text{k}\Omega = 1{,}000\,\Omega$
>
> Using Ohm's Law:
>
> $$
> I = \frac{V}{R}
> $$
>
> $$
> I = \frac{12}{1{,}000}
> $$
>
> $$
> I = 0.012\,\text{A}
> $$
>
> $$
> \boxed{I = 12\,\text{mA}}
> $$

### 2. Resistor Power Rating

**Power** is the rate at which a resistor converts electrical energy into heat. The resistor must be selected so that its power dissipation stays within its rated limit.

The power equations are:

$$
P = VI
$$

Using Ohm's Law, they can also be written as:

$$
P = I^2R
$$

$$
P = \frac{V^2}{R}
$$

| Symbol | Meaning | Unit |
| --- | --- | --- |
| $P$ | Power dissipated | watt (W) |
| $V$ | Voltage across the resistor | volt (V) |
| $I$ | Current through the resistor | ampere (A) |
| $R$ | Resistance | ohm ($\Omega$) |

> [!example] Example: Calculate resistor power
> Given:
> - Resistance: $1\,\text{k}\Omega$
> - Current: $12\,\text{mA} = 0.012\,\text{A}$
>
> $$
> P = I^2R
> $$
>
> $$
> P = (0.012)^2 \times 1{,}000
> $$
>
> $$
> P = 0.144\,\text{W}
> $$
>
> $$
> \boxed{P = 144\,\text{mW}}
> $$
>
> A resistor rated at $0.25\,\text{W}$ is above the calculated dissipation, but its temperature rise and operating conditions must also be considered. A higher-rated part may be appropriate when extra thermal margin is needed.

### 3. Resistors in Series

Resistors are in **series** when they are connected end-to-end in one current path.

- The same current flows through every resistor.
- The supply voltage is shared between the resistors.
- Total resistance is the sum of the individual resistances.

$$
\boxed{R_T = R_1 + R_2 + R_3 + \cdots}
$$

![[Attachments/series-parallel.svg]]

> [!example] Example: Series resistance
> Given:
> - $R_1 = 100\,\Omega$
> - $R_2 = 220\,\Omega$
> - $R_3 = 330\,\Omega$
>
> $$
> R_T = 100 + 220 + 330
> $$
>
> $$
> \boxed{R_T = 650\,\Omega}
> $$

### 4. Resistors in Parallel

Resistors are in **parallel** when both ends of each resistor connect to the same two nodes.

- The voltage across every parallel resistor is the same.
- Current divides between the branches.
- Equivalent resistance is lower than the smallest individual branch resistance.

For two resistors:

$$
\boxed{R_T = \frac{R_1R_2}{R_1 + R_2}}
$$

For multiple resistors:

$$
\frac{1}{R_T} = \frac{1}{R_1} + \frac{1}{R_2} + \frac{1}{R_3} + \cdots
$$

> [!example] Example: Two resistors in parallel
> Given:
> - $R_1 = 1\,\text{k}\Omega$
> - $R_2 = 1\,\text{k}\Omega$
>
> $$
> R_T = \frac{1{,}000 \times 1{,}000}{1{,}000 + 1{,}000}
> $$
>
> $$
> R_T = \frac{1{,}000{,}000}{2{,}000}
> $$
>
> $$
> \boxed{R_T = 500\,\Omega}
> $$

### 5. Voltage Divider

A [[03 Ohms Law#Voltage-divider circuit|**voltage divider**]] uses two or more series resistors to produce a fraction of the input voltage. The output is taken across one part of the resistor chain.

For two resistors, with output measured across $R_2$:

$$
\boxed{V_{\text{out}} = V_{\text{in}}\frac{R_2}{R_1 + R_2}}
$$

![[Attachments/voltage-divider.svg]]

> [!example] Example: Voltage divider
> Given:
> - Input voltage: $12\,\text{V}$
> - $R_1 = 14\,\text{k}\Omega$
> - $R_2 = 10\,\text{k}\Omega$
>
> $$
> V_{\text{out}} = 12 \times \frac{10}{14 + 10}
> $$
>
> $$
> V_{\text{out}} = 12 \times \frac{10}{24}
> $$
>
> $$
> \boxed{V_{\text{out}} = 5\,\text{V}}
> $$
>
> This ideal calculation assumes the output is not significantly loaded. A connected load changes the effective lower resistance and can change the output voltage.
>
> [!warning]
> A voltage divider is not automatically a suitable power supply. Its output can change when a load is connected.

### 6. Tolerance

**Tolerance** is the permitted variation of a resistor's actual resistance from its stated nominal value.

For example, a $1\,\text{k}\Omega$ resistor with ±5% tolerance can have a resistance between:

$$
R_{\min} = 1{,}000 \times (1 - 0.05)
$$

$$
R_{\max} = 1{,}000 \times (1 + 0.05)
$$

$$
\boxed{950\,\Omega \leq R \leq 1{,}050\,\Omega}
$$

A lower tolerance percentage means the resistance is more precise.

### 7. Resistor Colour Code

Many through-hole resistors use coloured bands to show their resistance value and tolerance.

![[Attachments/resistor-color-code-chart.png]]

For a common four-band resistor:

| Band | Meaning |
| --- | --- |
| First band | First significant digit |
| Second band | Second significant digit |
| Third band | Multiplier |
| Fourth band | Tolerance |

Common colour values:

| Colour | Digit | Multiplier |
| --- | ---: | ---: |
| Black | 0 | $10^0$ |
| Brown | 1 | $10^1$ |
| Red | 2 | $10^2$ |
| Orange | 3 | $10^3$ |
| Yellow | 4 | $10^4$ |
| Green | 5 | $10^5$ |
| Blue | 6 | $10^6$ |
| Violet | 7 | $10^7$ |
| Grey | 8 | $10^8$ |
| White | 9 | $10^9$ |
| Gold | — | $10^{-1}$ |
| Silver | — | $10^{-2}$ |

Common tolerance bands include gold for ±5%, silver for ±10%, and brown for ±1%.

> [!example] Example: Read a four-band resistor
> Colour bands: Yellow, Violet, Red, Gold.
>
> - Yellow = 4
> - Violet = 7
> - Red = multiplier of $10^2$
> - Gold = ±5% tolerance
>
> $$
> R = 47 \times 10^2
> $$
>
> $$
> \boxed{R = 4{,}700\,\Omega = 4.7\,\text{k}\Omega \; (\pm 5\%)}
> $$

![[Attachments/resistor-color-code.svg]]

### 8. Common Types of Resistors

| Type | Main characteristic | Common use |
| --- | --- | --- |
| Carbon film | Low-cost general-purpose resistor | Basic circuits |
| Metal film | Good accuracy and stability | Precision circuits |
| Wirewound | Can handle relatively high power | Power and load circuits |
| Thick-film SMD | Compact surface-mount construction | Modern electronic boards |
| Potentiometer | Adjustable resistance with a movable contact | Setting a level or position |
| Thermistor | Resistance changes with temperature | Temperature sensing |
| Photoresistor (LDR) | Resistance changes with light level | Light sensing |

### 9. Pull-up and Pull-down Resistors

A digital input can behave unpredictably when it is left unconnected. This condition is called a **floating input**.

- A **pull-up resistor** connects the input to the logic supply through a resistor. The default input state becomes HIGH.
- A **pull-down resistor** connects the input to ground through a resistor. The default input state becomes LOW.

The resistor provides a defined logic state while allowing another circuit element, such as a switch or open-drain output, to change the signal.

![[Attachments/pull-up-resistor.svg]]

### 10. Resistor in an RC Circuit

A resistor works with a [[05 Capacitor]] to control how quickly the capacitor charges or discharges. This combination is called an **RC circuit**.

The time constant is:

$$
\boxed{\tau = RC}
$$

Where:
- $\tau$ is the time constant in seconds.
- $R$ is resistance in ohms.
- $C$ is capacitance in farads.

After one time constant, a charging capacitor reaches about 63.2% of its final voltage. During discharge, it falls to about 36.8% of its initial voltage.

> [!example] Example: Calculate the RC time constant
> Given:
> - $R = 10\,\text{k}\Omega = 10{,}000\,\Omega$
> - $C = 100\,\mu\text{F} = 0.0001\,\text{F}$
>
> $$
> \tau = RC
> $$
>
> $$
> \tau = 10{,}000 \times 0.0001
> $$
>
> $$
> \boxed{\tau = 1\,\text{s}}
> $$


### 11. Current Divider

A **current divider** describes how current splits between parallel branches. The branch with lower resistance carries more current. For two parallel resistors:

$$
I_1 = I_T\frac{R_2}{R_1+R_2} \qquad I_2 = I_T\frac{R_1}{R_1+R_2}
$$

The resistance in the numerator belongs to the *other* branch. This is a common place to make a formula mistake.

> [!example] Example: Current division
> A total current of $12\,\text{mA}$ enters two parallel resistors, $R_1=1\,\text{k}\Omega$ and $R_2=2\,\text{k}\Omega$.
> $$
> I_1=12\times\frac{2}{1+2}=8\,\text{mA}
> $$
> $$
> I_2=12\times\frac{1}{1+2}=4\,\text{mA}
> $$
> Check: $I_1+I_2=12\,\text{mA}$.

### 12. Reading SMD Resistor Codes

Small surface-mount resistors often use printed number codes instead of colour bands. In a common three-digit code, the first two digits are significant figures and the third digit is the power-of-ten multiplier.

| Marking | Calculation | Resistance |
| --- | --- | --- |
| `103` | $10\times10^3$ | $10\,\text{k}\Omega$ |
| `472` | $47\times10^2$ | $4.7\,\text{k}\Omega$ |
| `220` | $22\times10^0$ | $22\,\Omega$ |
| `4R7` | `R` is the decimal point | $4.7\,\Omega$ |

Some precision resistors use a four-digit code, and special EIA-96 codes also exist. Always check the manufacturer's marking convention when the code is unfamiliar.

### 13. Real Resistor Characteristics

An ideal resistor has only resistance. A real resistor has additional limits and non-ideal properties that matter when selecting it for a circuit.

- **Tolerance:** allowed initial deviation from nominal resistance.
- **Temperature coefficient (TCR):** how resistance changes with temperature, commonly stated in ppm/°C.
- **Rated power and derating:** the permitted power depends on ambient temperature, mounting, airflow, and the manufacturer's derating curve.
- **Maximum working voltage:** a resistor can exceed its voltage limit even when calculated power is below its wattage rating.
- **Pulse and surge capability:** short pulses may have different limits from continuous power; consult the datasheet.
- **Noise and stability:** important in low-level analogue and precision circuits.

> [!warning] Selection rule
> Do not treat “twice the calculated power” as a universal guarantee. It is a useful initial margin, but the actual choice must satisfy the resistor datasheet's power derating, working-voltage, pulse, temperature, and mounting limits.

### 14. Variable Resistors

A **potentiometer** has three terminals: two ends of a resistive track and a movable wiper. Used with all three terminals, it acts as an adjustable voltage divider. Used with the wiper and one end, it acts as a variable resistor (rheostat connection). A **trimmer** is a small preset variable resistor intended for occasional adjustment.

### 15. Resistance, Resistivity, and Geometry

For a uniform conductor, resistance depends on its material and dimensions:

$$
R=\rho\frac{L}{A}
$$

where $\rho$ is resistivity in $\Omega\,\text{m}$, $L$ is conductor length in metres, and $A$ is cross-sectional area in square metres. A longer conductor has greater resistance; a larger cross-sectional area has lower resistance, assuming the same material and temperature. This equation describes a uniform conductor and is not a replacement for a component's rated resistance specification.

## Practical Example

### Components / Requirements

- [ ] ESP32 development board
- [ ] One LED
- [ ] One $270\,\Omega$ resistor
- [ ] Breadboard and jumper wires

### Steps: Connect an LED to an ESP32 GPIO

Use a series resistor to limit the LED current.

![[Attachments/led-current-limit.svg]]

1. Connect an ESP32 GPIO output pin to one end of the $270\,\Omega$ resistor.
2. Connect the other end of the resistor to the LED anode, the longer leg.
3. Connect the LED cathode, the shorter leg, to GND.
4. Configure the selected GPIO as an output.
5. Set the GPIO HIGH to turn the LED on and LOW to turn it off.

```mermaid
flowchart LR
    A["ESP32 GPIO output"] --> B["270 ohm resistor"]
    B --> C["LED anode"]
    C --> D["LED cathode"]
    D --> E["GND"]
```

> [!example] Example: Estimate LED current
> Assume:
> - GPIO voltage: $3.3\,\text{V}$
> - LED forward voltage: $2.0\,\text{V}$
> - Series resistance: $270\,\Omega$
>
> Voltage across the resistor:
>
> $$
> V_R = 3.3 - 2.0 = 1.3\,\text{V}
> $$
>
> Current through the LED and resistor:
>
> $$
> I = \frac{V_R}{R}
> $$
>
> $$
> I = \frac{1.3}{270}
> $$
>
> $$
> I = 0.00481\,\text{A}
> $$
>
> $$
> \boxed{I \approx 4.8\,\text{mA}}
> $$
>
> Resistor power:
>
> $$
> P = I^2R
> $$
>
> $$
> P = (0.00481)^2 \times 270
> $$
>
> $$
> \boxed{P \approx 0.0062\,\text{W} = 6.2\,\text{mW}}
> $$
>
> A standard $0.25\,\text{W}$ resistor has a power rating well above this calculated dissipation. The actual LED current depends on its forward voltage and the GPIO output voltage under load.

> [!warning]
> - Never connect an LED directly to a GPIO output without checking and limiting its current.
> - Check the resistor's power rating and tolerance.
> - Check the voltage and current limits of the microcontroller GPIO. The resistor does not make an over-voltage connection safe in every situation.

## Key Points

1. A resistor opposes current and is measured in ohms ($\Omega$).
2. Ohm's Law relates voltage, current, and resistance: $V = IR$.
3. In a series connection, the same current flows through every resistor.
4. In a parallel connection, the voltage across every branch is the same.
5. Resistors dissipate electrical power as heat.
6. Power selection must follow the datasheet derating curve and voltage and pulse limits, not wattage alone.
7. Tolerance tells how far the actual resistance may vary from its nominal value.
8. A voltage divider produces a fraction of its input voltage, but loading affects the output.
9. Pull-up and pull-down resistors prevent digital inputs from floating.
10. A resistor and capacitor form an RC circuit with time constant $\tau = RC$.

## Interview Questions

> [!question]- Q1. What is a resistor?
> A resistor is a passive electronic component that opposes the flow of electric current. Its resistance is measured in ohms.

> [!question]- Q2. Why is a resistor used in series with an LED?
> It limits the current through the LED. Without suitable current limiting, excessive current can damage the LED or the GPIO output.

> [!question]- Q3. State Ohm's Law.
> At constant physical conditions, the voltage across an ohmic resistor is proportional to the current through it. The equation is $V = IR$.

> [!question]- Q4. What is the unit of resistance?
> The unit is the ohm, represented by the symbol $\Omega$.

> [!question]- Q5. What happens to total resistance when resistors are connected in series?
> The total resistance increases. It is the sum of all individual resistances.

> [!question]- Q6. What happens to total resistance when resistors are connected in parallel?
> The equivalent resistance is lower than the smallest individual branch resistance.

> [!question]- Q7. What is resistor power rating?
> It is the maximum power a resistor is designed to dissipate under specified operating conditions. Exceeding it can cause overheating or failure.

> [!question]- Q8. What is resistor tolerance?
> Tolerance is the permitted variation between the actual resistance and its nominal marked value.

> [!question]- Q9. What is a voltage divider?
> A voltage divider is a resistor network that produces a fraction of an input voltage. Its output depends on the resistor values and any connected load.

> [!question]- Q10. Why are pull-up and pull-down resistors used?
> They hold a digital input at a defined HIGH or LOW state when no active signal is driving it. This prevents a floating input.

> [!question]- Q11. What is the time constant of an RC circuit?
> It is the product of resistance and capacitance: $\tau = RC$. It describes the rate of capacitor charging or discharging.

> [!question]- Q12. What do the colour bands on a resistor indicate?
> They indicate the significant digits, multiplier, and tolerance. Some resistor types use additional bands for other information.

> [!question]- Q13. What is the difference between a fixed resistor and a potentiometer?
> A fixed resistor has a set nominal resistance. A potentiometer has a movable contact that allows its resistance or output voltage to be adjusted.

> [!question]- Q14. What is the temperature coefficient of resistance?
> TCR describes how much a resistor's resistance changes with temperature. It is commonly specified in ppm/°C.

> [!question]- Q15. What is a current divider?
> A current divider is a parallel resistor network in which the total current splits between branches. A lower-resistance branch carries more current.

> [!question]- Q16. What does the SMD code 103 mean?
> It means $10\times10^3\,\Omega$, which is $10\,\text{k}\Omega$ in the common three-digit marking system.

> [!question]- Q17. Why must maximum working voltage be checked separately from power rating?
> A resistor may be below its power limit but still exceed its permitted continuous voltage. Both limits must be checked in the datasheet.

## Quick Revision

> [!summary] Cheat sheet
> **Ohm's Law**
>
> $$
> V = IR \qquad I = \frac{V}{R} \qquad R = \frac{V}{I}
> $$
>
> **Power**
>
> $$
> P = VI = I^2R = \frac{V^2}{R}
> $$
>
> **Series**
>
> $$
> R_T = R_1 + R_2 + R_3 + \cdots
> $$
>
> **Parallel**
>
> $$
> \frac{1}{R_T} = \frac{1}{R_1} + \frac{1}{R_2} + \cdots
> $$
>
> **Two-resistor voltage divider**
>
> $$
> V_{\text{out}} = V_{\text{in}}\frac{R_2}{R_1 + R_2}
> $$
>
> **RC time constant**
>
> $$
> \tau = RC
> $$

---

## Source Audit

- **Textbook source:** *Practical Electronics for Inventors*, 4th edition, Paul Scherz and Simon Monk, sections 2.12 “Ohm’s Law and Resistors” (printed pages 50–58) and 3.5 “Resistors” (printed pages 299–323). The note follows its coverage of resistor functions, Ohm’s law, power, series/parallel networks, resistor construction/types, markings, and variable resistors.
- **Clarification:** The textbook gives a “twice the expected power” rule of thumb. This note keeps it as an initial design heuristic only and clarifies that the manufacturer's derating curve, maximum working voltage, pulse rating, and thermal conditions govern final selection.
- **Calculation check:** The examples in this note were recalculated. The LED example assumes a 3.3 V GPIO level and a 2.0 V LED forward voltage; actual current varies with the LED and GPIO characteristics.

## Sources

1. Scherz, Paul, and Simon Monk. *Practical Electronics for Inventors*, 4th ed., McGraw-Hill, 2016. Sections 2.12 and 3.5. User-provided textbook PDF.
2. Vishay, [Basics of Linear Fixed Resistors (Application Note)](https://www.vishay.com/docs/28771/basics.pdf). Used for nominal resistance, tolerance, temperature coefficient, stability, and real-resistor characteristics.
3. Vishay, [General Information for Fixed Film Resistors](https://www.vishay.com/docs/20103/geninfo.pdf). Used for rated dissipation, temperature coefficient, and derating terminology.
4. Panasonic, [Basic Knowledge of Resistors](https://industrial.panasonic.com/tw/ds/ss/technical/b1). Used to cross-check resistor markings, SMD codes, tolerance, TCR, and rated power.

---

## Related Notes

- [[03 Ohms Law]]
- [[05 Capacitor]]
- [[06 Inductor]]
