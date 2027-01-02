---
title: Diode
aliases:
  - Diode
tags:
  - electronics
  - diode
  - semiconductor
  - rectifier
  - digital-logic
created: 2026-12-19
type: concept-note
related:
  - "[[01 Electrical Foundations/07 Semiconductor and Discrete Devices|Semiconductor and Discrete Devices]]"
  - "[[01 Electrical Foundations/04 Resistor|Resistor]]"
  - "[[01 Electrical Foundations/05 Capacitor|Capacitor]]"
  - "[[03 Digital Foundations/20 Boolean Algebra and Logic Gates|23 Boolean Algebra and Logic Gates]]"
  - "[[06 System Architecture/29 Logic Families and CPU Architecture|32 Logic Families and CPU Architecture]]"
---

# Diode

> [!abstract] At a glance
> A diode is a two-terminal semiconductor device that conducts readily when forward-biased and blocks most current when reverse-biased, until its reverse breakdown region is reached.

**Contents:** [[#What is a diode?]] · [[#Symbol, terminals, and polarity]] · [[#PN-junction operation]] · [[#Current-voltage characteristics]] · [[#Diode types]] · [[#Practical circuits]] · [[#Diode logic]] · [[#Selection and troubleshooting]] · [[#Key points]] · [[#Interview questions]] · [[#Quick revision]] · [[#Source audit]] · [[#Sources]]

---

## What is a diode?

A **diode** is a semiconductor component with two terminals: the **anode (A)** and **cathode (K)**. Its main function is to control the direction of current flow.

In the usual conventional-current model:
- Forward bias allows substantial current after the junction is sufficiently forward biased.
- Reverse bias allows only a small leakage current until breakdown.
- A diode is not an ideal one-way switch. Its voltage, current, temperature, leakage, capacitance, and switching speed matter.

Common uses include rectification, reverse-polarity protection, voltage clamping, transient suppression, signal detection, light emission, and simple diode-resistor logic.

## Symbol, terminals, and polarity

![Diode symbols and physical polarity](../_assets/diode-symbols.svg)

- The triangle-free diode symbol's **bar marks the cathode**.
- On many axial through-hole diodes, a painted band marks the cathode.
- Conventional current in forward operation flows from anode to cathode.
- The symbol's arrow-like triangle appearance is not a current arrow; use the bar to identify the cathode.

| Terminal | Meaning | Typical forward-bias connection |
|---|---|---|
| Anode (A) | P-side terminal of a PN diode | More positive |
| Cathode (K) | N-side terminal of a PN diode | More negative |

> [!tip] Quick identification
> On a common 1N400x axial rectifier diode, the banded end is the cathode. Confirm the exact package marking and datasheet for unfamiliar parts.

## PN-junction operation

A silicon PN-junction diode is made by joining P-type and N-type semiconductor regions. The junction develops a **depletion region** and a built-in electric field as mobile carriers diffuse and recombine.

![PN junction under forward and reverse bias](../_assets/diode-bias.svg)

### Forward bias

Connect the anode to a higher potential than the cathode. The external field reduces the junction barrier and narrows the depletion region. Current rises rapidly as forward voltage increases.

### Reverse bias

Connect the anode to a lower potential than the cathode. The depletion region widens and only a small reverse leakage current normally flows. If reverse voltage reaches the breakdown region, current can rise sharply. Ordinary rectifier diodes must not be operated beyond their ratings; Zener and avalanche devices are designed for controlled breakdown operation within specified limits.

> [!note] Conventional current and electron motion
> Conventional current is defined from positive to negative. Electron drift in the semiconductor is in the opposite direction. Do not mix these two direction conventions.

## Current-voltage characteristics

A diode has a nonlinear current-voltage characteristic. A fixed “0.7 V diode” is only a convenient approximation for some silicon PN diodes at a particular current and temperature.

![Diode current voltage characteristic](../_assets/diode-iv.svg)

| Parameter | Meaning                             | Why it matters                                       |
| --------- | ----------------------------------- | ---------------------------------------------------- |
| $V_F$     | Forward voltage at a stated current | Sets voltage drop and power                          |
| $I_F$     | Forward current                     | Must remain within continuous and surge limits       |
| $V_{RRM}$ | Repetitive peak reverse voltage     | Must exceed expected reverse stress                  |
| $I_R$     | Reverse leakage current             | Can matter in low-power or high-temperature circuits |
| $P_D$     | Power dissipation                   | Must remain within thermal limits                    |
| $t_{rr}$  | Reverse-recovery time               | Matters in fast switching and converters             |
| $C_J$     | Junction capacitance                | Affects high-speed and RF circuits                   |

For a conducting diode, a first-order power estimate is:

$$
P_D \approx V_F I_F
$$

The actual safe operating point must be checked against the datasheet's current, voltage, temperature, package, and thermal conditions.

> [!warning] Do not use a diode as a current limiter
> A diode's forward voltage is not a reliable current-control mechanism. A supply connected through a forward-biased diode still needs a load or current-limiting element. Excess current can destroy the diode.

## Diode types

| Type             | Main property                                                      | Common application                      |
| ---------------- | ------------------------------------------------------------------ | --------------------------------------- |
| PN rectifier     | General-purpose one-way conduction                                 | AC-to-DC rectifiers, reverse protection |
| Signal/switching | Small junction and fast switching                                  | Signal steering and logic               |
| Schottky         | Metal-semiconductor junction, often lower $V_F$ and fast switching | Low-voltage rectification, clamps       |
| Zener            | Specified reverse-breakdown operation                              | Reference and shunt regulation          |
| TVS              | Designed to clamp short transients                                 | ESD and surge protection                |
| LED              | Emits light under forward current                                  | Indicators and displays                 |
| Photodiode       | Converts light into photocurrent                                   | Optical sensing                         |
| Varactor         | Voltage-dependent junction capacitance                             | RF tuning                               |
| PIN              | Wide intrinsic region                                              | RF switching and photodetection         |

### Schottky versus PN diode

A Schottky diode often has a lower forward voltage and fast switching, but can have higher reverse leakage and different reverse-voltage limits. Select it from its datasheet rather than assuming it is always the better diode.

### Zener diode

A Zener or avalanche diode is normally used reverse-biased in its specified breakdown region. A series resistor or current-control circuit is required to keep current within limits.

For a simple shunt reference estimate:

$$
R_S = \frac{V_{IN}-V_Z}{I_Z+I_L}
$$

where $V_{IN}$ is the input supply, $V_Z$ is the specified Zener voltage at its test condition, $I_Z$ is the chosen Zener current, and $I_L$ is load current. Check worst-case input, load, tolerance, and power.

### LED

An LED emits light when forward current recombines carriers. It requires a series resistor or a constant-current driver.

$$
R = \frac{V_S-V_F}{I_{LED}}
$$

Use the LED datasheet's forward voltage at the target current, and check resistor power and GPIO limits.

## Practical circuits

### 1. Half-wave rectifier

![Half-wave rectifier schematic](../_assets/diode-rectifier.svg)

The diode conducts on one half-cycle and blocks the opposite half-cycle, producing pulsating DC across the load. A capacitor filter can reduce ripple, but its ripple current, voltage rating, inrush current, and discharge behavior must be considered.

For an ideal half-wave rectifier with a sinusoidal input and resistive load, the average output over a complete cycle is:

$$
V_{DC} = \frac{V_P}{\pi}
$$

This ideal result ignores the diode drop and transformer/source resistance.

### 2. Flyback diode across a relay coil

![Relay flyback diode circuit](../_assets/diode-flyback.svg)

A relay coil is inductive. When its transistor switch turns off, the coil attempts to maintain current and can create a high-voltage transient. A correctly oriented flyback diode provides a recirculation path for the coil current.

- Cathode connects to the positive coil supply.
- Anode connects to the transistor/low-side end of the coil.
- The diode is reverse-biased during normal energization.
- When the switch turns off, the coil voltage reverses and the diode conducts.

Choose a diode with suitable repetitive current, surge current, reverse voltage, and recovery characteristics. A basic flyback diode slows relay current decay and can delay contact release; use a suitable clamp arrangement if faster release is required.

### 3. Reverse-polarity protection

A series diode can prevent current flow when a supply is connected backwards, but it causes a forward voltage drop and power loss. A correctly designed MOSFET ideal-diode arrangement can reduce this loss. Check the maximum supply, fault current, and diode/MOSFET ratings.

### 4. Zener shunt reference

A reverse-biased Zener can hold a node near its specified breakdown voltage when current is controlled. It is not a substitute for a regulated supply in every application; output regulation depends on input range, load current, Zener dynamic resistance, and power dissipation.

## Diode logic

**Diode-resistor logic (DRL)** uses the one-way conduction of diodes and a pull-up or pull-down resistor to implement non-inverting logic functions.

![Diode OR and AND logic circuits](../_assets/diode-logic.svg)

### Diode OR gate

With positive logic, connect each input through a diode toward the output and use a pull-down resistor from output to ground. Any HIGH input can forward-bias its diode and raise the output.

$$
Y = A + B
$$

### Diode AND gate

Reverse the diode directions and use a pull-up resistor from output to the positive logic supply. Any LOW input can conduct through its diode and pull the output LOW. The output is HIGH only when all inputs are HIGH.

$$
Y = A \cdot B
$$

| A | B | OR output | AND output |
|---:|---:|---:|---:|
| 0 | 0 | 0 | 0 |
| 0 | 1 | 1 | 0 |
| 1 | 0 | 1 | 0 |
| 1 | 1 | 1 | 1 |

> [!warning] Real logic-level limitation
> The conducting diode introduces a forward drop, so the output HIGH of a diode OR gate is lower than its input HIGH. The output LOW of a diode AND gate may be above ground by a diode drop. Check the receiving gate's $V_{IH}$, $V_{IL}$, noise margins, loading, and current. Do not assume a 5 V DRL output is a valid 3.3 V MCU input or vice versa.

### Why diode logic is limited

- Diode logic can implement AND and OR in suitable positive-logic arrangements.
- It cannot provide inversion by itself, so it is not a complete logic family.
- It does not restore signal levels or provide gain.
- Cascaded stages lose voltage margin because of diode drops.
- Pull-up and pull-down resistors consume static power in some states.
- Fan-out and loading are limited.

Transistor-based logic families such as TTL and CMOS provide inversion, gain, and much more practical signal restoration. Diode logic is useful for learning and a few simple signal-steering tasks, not as a replacement for modern logic ICs.

## Selection and troubleshooting

Before choosing a diode, check:
1. Required function: rectification, switching, clamp, light emission, or sensing.
2. Maximum repetitive reverse voltage and transient voltage.
3. Average forward current, peak/surge current, and duty cycle.
4. Forward voltage at the actual current and temperature.
5. Reverse leakage and junction capacitance.
6. Switching or reverse-recovery requirements.
7. Power dissipation, thermal resistance, ambient temperature, and PCB copper.
8. Package, polarity, and datasheet pinout.

| Symptom | Possible cause | Check |
|---|---|---|
| Circuit does not conduct | Diode reversed, open diode, insufficient forward voltage | Polarity and diode-test reading |
| Diode overheats | Excess current, wrong series resistance, excessive ripple | Current, power, thermal rating |
| Supply is shorted | Diode shorted or incorrect wiring | Power off and test out of circuit |
| Logic output is unreliable | Diode drop, weak pull resistor, excessive load | Actual voltage and receiver thresholds |
| Switching circuit has spikes | Missing or unsuitable clamp path | Inductive current path and transient rating |

> [!warning] Safe testing
> Turn power off before using a multimeter's diode-test or resistance mode. Discharge capacitors safely. Never test unknown circuits connected to mains. A diode-test reading depends on the meter's test current and voltage.

## Key points

1. A diode has an anode and cathode; the cathode is marked by the bar in the symbol.
2. Forward bias means anode is more positive than cathode.
3. Reverse bias normally produces only a small leakage current.
4. Reverse breakdown is destructive for an ordinary diode if ratings are exceeded.
5. Forward voltage is current- and temperature-dependent, not one universal fixed value.
6. Rectifier diodes convert AC waveforms into unidirectional pulsating output.
7. Zener and TVS diodes are designed for controlled reverse-breakdown/clamping applications.
8. LEDs need current limiting.
9. Flyback diodes protect switches from inductive turn-off transients.
10. Diode logic can form OR and AND functions but cannot invert or restore logic levels.

## Interview questions

> [!question]- Q1. What is a diode?
> A two-terminal semiconductor device that conducts readily in forward bias and blocks most current in reverse bias until breakdown.

> [!question]- Q2. What are the two terminals of a diode?
> Anode and cathode. The cathode is represented by the bar in the circuit symbol.

> [!question]- Q3. What is forward bias?
> The anode is at a higher potential than the cathode, reducing the junction barrier and allowing substantial current.

> [!question]- Q4. What is reverse bias?
> The anode is at a lower potential than the cathode. The depletion region widens and only a small leakage current normally flows.

> [!question]- Q5. Is the forward voltage of every silicon diode exactly 0.7 V?
> No. Forward voltage depends on diode type, current, temperature, and construction. 0.7 V is only a rough circuit-analysis estimate for some silicon PN diodes.

> [!question]- Q6. What is reverse breakdown?
> It is the region where reverse current rises sharply. Zener and avalanche devices are designed for specified operation in this region; ordinary diodes must remain within reverse-voltage ratings.

> [!question]- Q7. What is the purpose of a rectifier diode?
> It conducts during the intended part of an AC waveform to produce a unidirectional, pulsating output.

> [!question]- Q8. Why is a flyback diode connected across a relay coil?
> It provides a path for inductive current when the switch turns off, limiting the voltage transient that could damage the switching transistor.

> [!question]- Q9. Why is a resistor connected in series with an LED?
> To control the forward current and prevent excessive current from damaging the LED or its driver.

> [!question]- Q10. What is a Zener diode used for?
> It is used in reverse breakdown for reference, regulation, or clamping when current and power are properly limited.

> [!question]- Q11. What is the advantage of a Schottky diode?
> It often has a lower forward voltage and fast switching, though reverse leakage and voltage ratings must also be considered.

> [!question]- Q12. Can diode logic implement a NOT gate?
> No. Diode-resistor logic can implement non-inverting AND and OR functions, but it cannot provide inversion or gain by itself.

> [!question]- Q13. What is PIV?
> Peak inverse voltage is the maximum reverse voltage a rectifier diode must withstand in the stated circuit condition. Modern datasheets commonly specify repetitive peak reverse voltage, $V_{RRM}$.

> [!question]- Q14. What happens if a diode is connected directly across a supply in forward bias?
> Current can become excessive because the diode has a low forward dynamic resistance. A suitable current-limiting load or resistor is required.

## Quick revision

| Topic | Remember |
|---|---|
| Terminals | Anode (A), Cathode (K) |
| Forward bias | Anode more positive than cathode |
| Reverse bias | Anode more negative than cathode |
| Approximate PN model | $V_F$ is not a fixed universal value |
| Diode power | $P_D \approx V_F I_F$ |
| LED resistor | $R=(V_S-V_F)/I_{LED}$ |
| Zener use | Reverse breakdown with current limiting |
| DRL | AND and OR; no NOT or signal restoration |
| Flyback | Clamp inductive turn-off transient |

---

## Source audit

- **Textbook basis:** *Practical Electronics for Inventors*, 4th edition, Chapter 4, Section 4.2, “Diodes,” especially Sections 4.2.1–4.2.9 (printed pages 407–426). The note follows the book's coverage of PN-junction operation, forward/reverse bias, diode types, protection, clamping, rectification, and Zener/varactor applications.
- **Clarification:** The book gives approximate threshold examples. This note emphasizes that forward voltage depends on current and temperature and must be taken from the selected diode's datasheet at the intended operating point.
- **Terminology:** “Peak inverse voltage” is retained as a teaching term; modern component datasheets commonly use $V_{RRM}$ for repetitive peak reverse voltage.
- **Additional digital-logic explanation:** Diode-resistor OR and AND circuits and their limitations are expanded using university laboratory teaching material and electronics references.

## Sources

1. Scherz, Paul, and Simon Monk. *Practical Electronics for Inventors*, 4th ed., McGraw-Hill, 2016. Chapter 4, Section 4.2, pp. 407–426. User-provided textbook PDF.
2. [NISER digital logic families laboratory manual](https://www.niser.ac.in/cmrp/storage/labManuals/Digital%20logic%20families.pdf) — diode-resistor logic, logic-family behavior, and practical limitations.
3. [University of Colorado Boulder: Digital Electronics, Logic and Clocks](https://physicslabs.colorado.edu/courses/phys-3330/lab-guides/lab9/) — logic levels, gates, timing, and digital-system context.
4. [All About Circuits: Diode Switching Circuits](https://www.allaboutcircuits.com/textbook/semiconductors/chpt-3/diode-switching-circuits/) — diode switching and logic applications.

---

## Related Notes

- [[01 Electrical Foundations/07 Semiconductor and Discrete Devices|Semiconductor and Discrete Devices]]
- [[01 Electrical Foundations/04 Resistor|Resistor]]
- [[01 Electrical Foundations/05 Capacitor|Capacitor]]
- [[03 Digital Foundations/20 Boolean Algebra and Logic Gates|23 Boolean Algebra and Logic Gates]]
- [[06 System Architecture/29 Logic Families and CPU Architecture|32 Logic Families and CPU Architecture]]
