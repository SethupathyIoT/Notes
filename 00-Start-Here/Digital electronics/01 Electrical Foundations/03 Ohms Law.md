---
title: Ohms Law
aliases:
  - Ohms Law
  - Ohm's Law
tags:
  - electronics
  - digital-electronics
  - electrical-fundamentals
  - ohms-law
  - circuit-analysis
created: 2026-12-19
type: concept-note
related:
  - "[[04 Resistor]]"
  - "[[17 Digital Systems and Signals]]"
  - "[[05 Capacitor]]"
---

# Ohms Law

> [!abstract] In one line
> Ohm's Law describes the proportional relationship between voltage and current in an ohmic component when physical conditions, especially temperature, remain effectively constant: $V = IR$.

## Circuit Diagram: Measuring Ohm's Law

![Ohm's Law measurement circuit: ammeter in series and voltmeter in parallel](../_assets/ohms-law-measurement.svg)

> [!note] Reading the circuit
> - The **ammeter (A)** is in series, so branch current passes through it.
> - The **voltmeter (V)** is in parallel across the resistor.
> - Calculate resistance using $R=V/I$.
> - Use a low-voltage, current-limited supply for experiments.

## Textbook Reference: Resistor Networks

The textbook develops Ohm's law into practical circuit analysis: resistor power ratings, parallel networks, series networks, circuit reduction, and multiple voltage dividers.

### Voltage-divider circuit

For two series resistors connected across an input supply, the output is measured across the lower resistor:

$$
V_{out}=V_{in}\frac{R_2}{R_1+R_2}
$$

![[Attachments/voltage-divider.svg]]

> [!example] Divider calculation
> Let $V_{in}=12\,V$, $R_1=2\,k\Omega$, and $R_2=1\,k\Omega$.
>
> $V_{out}=12\times\frac{1}{2+1}=4\,V$.
>
> This is the unloaded ideal result. A load changes the effective lower resistance and therefore changes $V_{out}$.

### Resistor network rules

- **Series:** same current through each resistor; $R_T=R_1+R_2+\cdots$.
- **Parallel:** same voltage across each branch; reciprocal resistances add.
- **Power rating:** check derating, maximum working voltage, pulse rating, and ambient temperature.
- **Circuit reduction:** simplify series and parallel groups before calculating total current and branch values.

> [!warning] Practical design
> A divider is suitable for signal scaling or biasing only when output loading and source impedance are acceptable. Do not use a simple divider as a power supply for a significant or varying load.

> [!note] Book reference
> *Practical Electronics for Inventors*, 4th ed., Chapter 2, §2.5, “Resistance, Resistivity, Conductivity,” pp. 23–24, and §2.12, “Ohm's Law and Resistors,” pp. 50–61. The diagram above is an original study illustration.

**Contents:** [[#Circuit Diagram: Measuring Ohm's Law]] · [[#Textbook Reference: Resistor Networks]] · [[#What is Ohms Law?]] · [[#Why do we use it?]] · [[#Main Concepts]] · [[#Common Mistakes]] · [[#Key Points]] · [[#Interview Questions]] · [[#Quick Revision]] · [[#Source Audit]] · [[#Sources]] · [[#Related Notes]]

---

## What is Ohms Law?

**Ohm's Law** states that the voltage across an ohmic conductor is directly proportional to the current through it, provided its physical conditions remain constant.

The proportionality constant is its resistance, $R$:

$$
\boxed{V = IR}
$$

In simple terms:

- Voltage is the electrical potential difference across a component.
- Current is the rate at which electric charge flows through a component.
- Resistance describes how strongly a component opposes current.
- For a fixed ohmic resistance, increasing voltage increases current in the same proportion.

> [!note] Important distinction
> Ohm's Law is an experimentally observed relationship, not a rule that every electrical component must obey. A fixed resistor is usually treated as ohmic over its specified operating range. A diode, LED, thermistor, filament lamp, and many semiconductor devices can have a nonlinear or changing voltage-current relationship.

## Why do we use it?

1. **Calculate current:** Predict current from the voltage across a known resistance.
2. **Calculate voltage drop:** Find the voltage across a resistor carrying a known current.
3. **Choose a resistor:** Estimate the resistance needed to limit current through an LED or another load.
4. **Check circuit loading:** Estimate current drawn by a resistive load and whether a source can support it.
5. **Check power:** Calculate the heat dissipated by a resistor and select a suitable power rating.
6. **Troubleshoot circuits:** Compare expected voltage and current with measured values to identify open circuits, incorrect resistance, or unexpected loading.

## Main Concepts

### 1. The Ohm's Law formula

The main relationship is:

$$
\boxed{V = IR}
$$

Rearrange it depending on the quantity to calculate.

**Current:**

$$
\boxed{I = \frac{V}{R}}
$$

**Resistance:**

$$
\boxed{R = \frac{V}{I}}
$$

| Symbol | Meaning | SI unit |
| --- | --- | --- |
| $V$ | Voltage across the component | volt ($\text{V}$) |
| $I$ | Current through the component | ampere ($\text{A}$) |
| $R$ | Resistance of the component | ohm ($\Omega$) |

One ohm is the resistance that produces one ampere of current when one volt is applied across it:

$$
1\,\Omega = 1\,\frac{\text{V}}{\text{A}}
$$

> [!tip] Choosing the correct form
> - Need current? Use $I=V/R$.
> - Need voltage? Use $V=IR$.
> - Need resistance? Use $R=V/I$.
> - Use the voltage across the component, not automatically the power-supply voltage. Account for other components and voltage drops in the circuit.

> [!example] Example 1: Calculate current
> **Given:** A $12\,\text{V}$ supply is connected across a $10\,\text{k}\Omega$ resistor.
>
> **Step 1: Convert resistance to ohms.**
>
> $$
> 10\,\text{k}\Omega = 10{,}000\,\Omega
> $$
>
> **Step 2: Write the formula.**
>
> $$
> I = \frac{V}{R}
> $$
>
> **Step 3: Substitute the values.**
>
> $$
> I = \frac{12}{10{,}000}
> $$
>
> **Step 4: Calculate and convert amperes to milliamperes.**
>
> $$
> I = 0.0012\,\text{A} = 1.2\,\text{mA}
> $$
>
> $$
> \boxed{I = 1.2\,\text{mA}}
> $$

> [!example] Example 2: Calculate voltage
> A $2\,\text{k}\Omega$ resistor carries a current of $3\,\text{mA}$. Find the voltage across it.
>
> **Step 1: Convert the units.**
>
> $$
> 2\,\text{k}\Omega = 2{,}000\,\Omega,\qquad 3\,\text{mA}=0.003\,\text{A}
> $$
>
> **Step 2: Apply the formula.**
>
> $$
> V = IR = 0.003 \times 2{,}000
> $$
>
> $$
> \boxed{V = 6\,\text{V}}
> $$

> [!example] Example 3: Calculate resistance
> A component has $9\,\text{V}$ across it and carries $15\,\text{mA}$. Calculate its resistance at that operating point.
>
> $$
> I = 15\,\text{mA}=0.015\,\text{A}
> $$
>
> $$
> R = \frac{V}{I}=\frac{9}{0.015}
> $$
>
> $$
> \boxed{R = 600\,\Omega}
> $$
>
> This calculation gives the ratio $V/I$ at that operating point. It does not prove that the component is ohmic; that requires checking whether the ratio remains constant over the operating range.

### 2. Understanding voltage, current, and resistance

**Voltage ($V$)** is the potential difference between two points. It is measured across a component. A voltmeter is connected in parallel with the component.

**Current ($I$)** is the rate of flow of electric charge. It is measured through a branch. An ammeter is connected in series with that branch.

**Resistance ($R$)** is the opposition to current. It is measured in ohms. For an ohmic resistor under constant physical conditions, resistance is approximately constant over its specified operating range.

| Quantity | What it tells you | How it is measured |
| --- | --- | --- |
| Voltage | Potential difference between two points | Voltmeter in parallel |
| Current | Charge flow per unit time in a branch | Ammeter in series |
| Resistance | Voltage-to-current ratio for an ohmic resistor | Ohmmeter with power removed |

> [!warning] Multimeter connection
> Never connect a multimeter in current mode directly across a voltage source. Current mode has very low resistance and can cause a short circuit. Move the lead to the correct current socket, select the correct range, and place the meter in series. Measure resistance only in a de-energized circuit, after capacitors have been safely discharged.

### 3. Ohmic and non-ohmic components

An **ohmic component** has a linear voltage-current relationship over the range being considered. Its resistance remains approximately constant when temperature and other physical conditions are held constant.

A **non-ohmic component** does not have a constant ratio of voltage to current over its operating range. Its current-voltage curve is nonlinear or its effective resistance changes with operating conditions.

| Component | Typical behavior | Important qualification |
| --- | --- | --- |
| Fixed resistor | Approximately ohmic | Within rated voltage, power, and temperature limits |
| Metal wire | Often approximately ohmic | Resistance changes with temperature and geometry |
| Diode / LED | Non-ohmic | Current changes steeply with forward voltage; use current limiting |
| Incandescent lamp | Non-ohmic | Filament resistance rises as it heats |
| Thermistor | Non-ohmic over temperature | Resistance is intentionally temperature-dependent |

For an ohmic resistor, the $I$ versus $V$ graph is a straight line through the origin. If current is plotted vertically and voltage horizontally, the slope is $1/R$ (conductance). If voltage is plotted vertically and current horizontally, the slope is $R$.

```mermaid
flowchart TD
    A["Apply a voltage across a component"] --> B["Measure voltage and current"]
    B --> C["Repeat at several operating points"]
    C --> D["Plot current against voltage"]
    D --> E{"Is the graph linear through the origin?"}
    E -->|"Yes, under fixed conditions"| F["Ohmic behavior in this range"]
    E -->|"No"| G["Non-ohmic behavior or changing conditions"]
```

> [!note] Temperature matters
> A resistor can heat up as it dissipates power. Its resistance may then change. The statement “resistance is constant” is an approximation valid under specified conditions, not a promise that resistance never changes.

### 4. Ohm's Law and electrical power

**Electrical power** is the rate at which electrical energy is transferred or converted. For a DC resistive component:

$$
P = VI
$$

Substituting Ohm's Law gives two useful forms:

$$
\boxed{P = I^2R}
$$

$$
\boxed{P = \frac{V^2}{R}}
$$

| Symbol | Meaning | SI unit |
| --- | --- | --- |
| $P$ | Electrical power | watt ($\text{W}$) |
| $V$ | Voltage across the resistor | volt ($\text{V}$) |
| $I$ | Current through the resistor | ampere ($\text{A}$) |
| $R$ | Resistance | ohm ($\Omega$) |

> [!example] Example 4: Calculate resistor power
> A $1\,\text{k}\Omega$ resistor has $12\,\text{V}$ across it.
>
> **Step 1: Calculate current.**
>
> $$
> I = \frac{12}{1{,}000}=0.012\,\text{A}
> $$
>
> **Step 2: Calculate power.**
>
> $$
> P = \frac{V^2}{R}=\frac{12^2}{1{,}000}
> $$
>
> $$
> P = 0.144\,\text{W}=144\,\text{mW}
> $$
>
> $$
> \boxed{P = 144\,\text{mW}}
> $$
>
> The resistor must be selected using its datasheet limits, including power derating, maximum working voltage, ambient temperature, and mounting conditions. A nominal $0.25\,\text{W}$ rating alone does not guarantee safe operation in every environment.

### 5. Applying Ohm's Law in a series circuit

In a simple series circuit:

- The same current flows through every component.
- The source voltage is shared among the components.
- For ideal resistors, total resistance is the sum of their resistances.

$$
R_T = R_1 + R_2 + \cdots
$$

The circuit current is:

$$
I = \frac{V_S}{R_T}
$$

The voltage drop across each resistor is:

$$
V_1=IR_1,\qquad V_2=IR_2
$$

The sum of the resistor voltage drops equals the source voltage for this simple closed loop:

$$
V_S=V_1+V_2+\cdots
$$

> [!example] Example 5: Two resistors in series
> A $12\,\text{V}$ source is connected to $1\,\text{k}\Omega$ and $2\,\text{k}\Omega$ resistors in series.
>
> **Step 1: Find total resistance.**
>
> $$
> R_T=1{,}000+2{,}000=3{,}000\,\Omega
> $$
>
> **Step 2: Find circuit current.**
>
> $$
> I=\frac{12}{3{,}000}=0.004\,\text{A}=4\,\text{mA}
> $$
>
> **Step 3: Find each voltage drop.**
>
> $$
> V_1=0.004\times1{,}000=4\,\text{V}
> $$
>
> $$
> V_2=0.004\times2{,}000=8\,\text{V}
> $$
>
> **Check:** $4\,\text{V}+8\,\text{V}=12\,\text{V}$.
>
> $$
> \boxed{I=4\,\text{mA},\quad V_1=4\,\text{V},\quad V_2=8\,\text{V}}
> $$

### 6. Practical resistor selection for an LED

An LED is not an ohmic component. Its forward voltage depends on its current, temperature, and device characteristics. A series resistor is commonly used to limit the LED current.

![[Attachments/led-current-limit.svg]]

For a supply, LED forward voltage, and series resistor:

$$
R = \frac{V_S-V_F}{I_{LED}}
$$

Where:
- $V_S$ is the supply voltage.
- $V_F$ is the LED forward voltage at the intended operating current.
- $I_{LED}$ is the target LED current.

> [!example] Example 6: Choose a resistor for an LED
> **Assumptions:** Supply voltage is $5\,\text{V}$, LED forward voltage is approximately $2\,\text{V}$ at the chosen current, and target LED current is $10\,\text{mA}$.
>
> **Step 1: Calculate the voltage across the resistor.**
>
> $$
> V_R=V_S-V_F=5-2=3\,\text{V}
> $$
>
> **Step 2: Convert current.**
>
> $$
> 10\,\text{mA}=0.010\,\text{A}
> $$
>
> **Step 3: Calculate resistance.**
>
> $$
> R=\frac{3}{0.010}=300\,\Omega
> $$
>
> A common nearby standard value is $330\,\Omega$. The estimated current at the assumed LED forward voltage is:
>
> $$
> I=\frac{5-2}{330}=0.00909\,\text{A}
> $$
>
> $$
> \boxed{I\approx9.1\,\text{mA}}
> $$
>
> **Step 4: Check resistor power.**
>
> $$
> P=I^2R=(0.00909)^2\times330
> $$
>
> $$
> \boxed{P\approx27.3\,\text{mW}}
> $$
>
> Choose a resistor with an adequate power and voltage rating. The actual LED current will vary with the real LED forward voltage and supply tolerance.

> [!warning] Microcontroller GPIO caution
> When driving an LED from an ESP32 or another microcontroller GPIO, use the board/chip's actual output-voltage and pin-current limits. Do not assume the GPIO is an ideal $3.3\,\text{V}$ source. Check per-pin and total-port current limits in the exact device datasheet, and choose a conservative LED current. For larger loads, use a suitable transistor or driver instead of driving the load directly from the GPIO.

### 7. Measuring voltage, current, and resistance

To verify Ohm's Law on a resistor, use a low-voltage, current-limited DC supply and a resistor with a suitable power rating.

**Basic measurement setup:**

```mermaid
flowchart LR
    A["DC supply positive"] --> B["Ammeter"]
    B --> C["Resistor under test"]
    C --> D["DC supply negative"]
    E["Voltmeter"] -. "measure across" .-> C
```

1. Turn off the supply before changing connections.
2. Connect the resistor in series with the supply and ammeter.
3. Connect the voltmeter in parallel across the resistor.
4. Set a safe current limit and begin with a low supply voltage.
5. Turn on the supply and record the voltage across the resistor and the current through it.
6. Repeat for several voltage settings without exceeding the resistor's ratings.
7. For each reading, calculate $R=V/I$ and compare the results.
8. Turn off the supply before moving the meter leads or changing the circuit.

If the calculated resistance remains approximately constant, the resistor is behaving ohmically over the tested range. Small differences can result from resistor tolerance, meter accuracy, lead/contact resistance, and self-heating.

> [!warning] Measurement safety
> Do not measure resistance on a powered circuit. Never place an ammeter directly across a supply. Use a low-voltage isolated source for this learning experiment, and do not experiment on mains circuits.

## Common Mistakes

1. **Using the supply voltage instead of the component voltage:** use the actual voltage drop across the resistor.
2. **Mixing amperes and milliamperes:** convert units before substituting into equations.
3. **Treating every component as ohmic:** LEDs and diodes have nonlinear current-voltage characteristics.
4. **Forgetting resistor power:** calculate dissipation and check derating, working voltage, and temperature.
5. **Connecting an ammeter in parallel:** an ammeter belongs in series with the branch.
6. **Measuring resistance on a powered circuit:** remove power and safely discharge capacitors first.
7. **Assuming a voltage divider can power any load:** load current changes the output voltage; calculate the loaded divider when necessary.

## Key Points

1. Ohm's Law is $V=IR$ for an ohmic component under effectively constant physical conditions.
2. Voltage is measured across a component; current is measured through a branch.
3. The three useful forms are $V=IR$, $I=V/R$, and $R=V/I$.
4. The SI unit of resistance is the ohm, $\Omega$.
5. One ohm equals one volt per ampere.
6. An ohmic component has an approximately linear voltage-current relationship over its specified operating range.
7. A diode and LED are non-ohmic; do not treat their forward voltage as a fixed resistance.
8. Temperature and self-heating can change resistance.
9. Resistor power can be calculated using $P=VI$, $P=I^2R$, or $P=V^2/R$.
10. In a series circuit, the current is the same through every component and voltage drops add.
11. Use the voltage actually across the resistor, not automatically the full supply voltage.
12. A multimeter in current mode belongs in series; in voltage mode it belongs in parallel.
13. Measure resistance only with circuit power removed.

## Interview Questions

> [!question]- Q1. State Ohm's Law.
> Ohm's Law states that the voltage across an ohmic conductor is directly proportional to the current through it, provided physical conditions such as temperature remain constant. The equation is $V=IR$.

> [!question]- Q2. What are the three forms of Ohm's Law?
> Voltage: $V=IR$. Current: $I=V/R$. Resistance: $R=V/I$.

> [!question]- Q3. What is voltage?
> Voltage is the electric potential difference between two points. Its SI unit is the volt ($\text{V}$).

> [!question]- Q4. What is electric current?
> Electric current is the rate of flow of electric charge. Its SI unit is the ampere ($\text{A}$).

> [!question]- Q5. What is resistance?
> Resistance is the opposition to electric current. Its SI unit is the ohm ($\Omega$).

> [!question]- Q6. Define one ohm.
> One ohm is the resistance through which a current of one ampere flows when one volt is applied across it. $1\,\Omega=1\,\text{V}/\text{A}$.

> [!question]- Q7. If voltage increases while resistance remains constant, what happens to current?
> Current increases in the same proportion. For example, doubling the voltage doubles the current in an ohmic resistor, provided its resistance remains constant.

> [!question]- Q8. If resistance doubles while voltage remains constant, what happens to current?
> Current becomes half because $I=V/R$.

> [!question]- Q9. Does every electrical component obey Ohm's Law?
> No. Fixed resistors are usually approximately ohmic within their rated operating range. Diodes, LEDs, and many other components have nonlinear current-voltage behavior.

> [!question]- Q10. Why must temperature be considered when applying Ohm's Law?
> Temperature can change a material's resistance. Heating can therefore change the current even if the applied voltage remains constant.

> [!question]- Q11. A $12\,\text{V}$ source is connected across a $1\,\text{k}\Omega$ resistor. What is the current?
> $I=V/R=12/1{,}000=0.012\,\text{A}$. Therefore, the current is $12\,\text{mA}$.

> [!question]- Q12. A resistor carries $20\,\text{mA}$ from a $10\,\text{V}$ drop. Find its resistance.
> Convert $20\,\text{mA}$ to $0.020\,\text{A}$. Then $R=V/I=10/0.020=500\,\Omega$.

> [!question]- Q13. How is Ohm's Law related to electrical power?
> Power is $P=VI$. Using Ohm's Law gives $P=I^2R$ and $P=V^2/R$ for a resistor.

> [!question]- Q14. How should an ammeter be connected?
> In series with the branch whose current is being measured. An ammeter should not be connected directly across a voltage source.

> [!question]- Q15. How should a voltmeter be connected?
> In parallel across the component or two points whose voltage difference is being measured.

> [!question]- Q16. Why is a resistor connected in series with an LED?
> The resistor limits the LED current. The approximate value is $R=(V_S-V_F)/I_{LED}$, using the LED forward voltage at the intended current.

> [!question]- Q17. What is the difference between an ohmic and a non-ohmic component?
> An ohmic component has an approximately linear voltage-current relationship and nearly constant resistance under fixed conditions. A non-ohmic component does not maintain that relationship over its operating range.

> [!question]- Q18. How can you experimentally verify Ohm's Law?
> Apply several safe voltages across a resistor, measure voltage and current for each setting, and calculate $V/I$. A nearly constant ratio indicates ohmic behavior over the tested range.

## Quick Revision

> [!summary] Ohm's Law cheat sheet
> **Main equation**
>
> $$
> V=IR
> $$
>
> **Calculate current**
>
> $$
> I=\frac{V}{R}
> $$
>
> **Calculate resistance**
>
> $$
> R=\frac{V}{I}
> $$
>
> **Electrical power**
>
> $$
> P=VI=I^2R=\frac{V^2}{R}
> $$
>
> **LED series resistor estimate**
>
> $$
> R=\frac{V_S-V_F}{I_{LED}}
> $$
>
> **Unit conversions**
>
> - $1\,\text{A}=1{,}000\,\text{mA}$
> - $1\,\text{mA}=0.001\,\text{A}$
> - $1\,\text{k}\Omega=1{,}000\,\Omega$
> - $1\,\text{M}\Omega=1{,}000{,}000\,\Omega$
> - $1\,\text{W}=1{,}000\,\text{mW}$
>
> **Remember:** Voltage is across; current is through. Use the voltage drop across the component and check power and operating limits.

## Source Audit

- **User-provided textbook inspected:** Paul Scherz and Simon Monk, *Practical Electronics for Inventors*, 4th edition, Section 2.5 “Resistance, Resistivity, Conductivity,” printed pages 23–24. It defines resistance as the voltage-to-current ratio, explains the empirical nature of Ohm's Law, and distinguishes ohmic from non-ohmic devices. The text explicitly uses a diode as an example of non-ohmic behavior.
- **Independent verification:** OpenStax, *University Physics Volume 2*, Section 9.4, confirms the empirical and limited applicability of Ohm's Law, the $V=IR$ relationship, and the distinction between ohmic and non-ohmic components.
- **Additional verification:** OpenStax, *College Physics 2e*, Section 20.2 and its Section Summary, supports the simple-circuit interpretation, the unit relationship $1\,\Omega=1\,\text{V}/\text{A}$, and the resistor power equations.
- **Calculation audit:** All worked examples were recalculated. In particular, $12\,\text{V}$ across $10\,\text{k}\Omega$ gives $1.2\,\text{mA}$, not $12\,\text{mA}$. The LED example uses the resistor voltage $V_S-V_F$, not the full supply voltage.
- **Scope note:** The LED and multimeter examples are idealized learning examples. Actual component ratings, LED forward voltage, supply tolerance, and instrument instructions must be checked for the exact hardware used.

## Sources

1. Scherz, Paul, and Simon Monk. *Practical Electronics for Inventors*, 4th ed. McGraw-Hill, 2016. Chapter 2, §2.5, “Resistance, Resistivity, Conductivity,” printed pages 23–24; §2.12, “Ohm's Law and Resistors,” printed pages 50–61. User-provided textbook PDF.
2. OpenStax. [University Physics Volume 2, Section 9.4: Ohm's Law](https://openstax.org/books/university-physics-volume-2/pages/9-4-ohms-law). Accessed 2026-12-19.
3. OpenStax. [College Physics 2e, Section 20.2: Ohm's Law, Resistance and Simple Circuits](https://openstax.org/books/college-physics-2e/pages/20-2-ohms-law-resistance-and-simple-circuits). Accessed 2026-12-19.
4. OpenStax. [College Physics 2e, Chapter 20 Section Summary](https://openstax.org/books/college-physics-2e/pages/20-section-summary). Accessed 2026-12-19.

---

## Related Notes

- [[04 Resistor]]
- [[17 Digital Systems and Signals]]
- [[05 Capacitor]]
