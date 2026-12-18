---
title: Resistors
aliases: [Resistor, Resistors, Ohm component]
tags: [electronics, components, passive, hardware]
created: 2026-11-17
status: reference
---

# Resistors

> [!abstract] TL;DR
> A resistor is a two-terminal component with a nominal resistance and tolerance. It can limit current, divide voltage, and bias I/O lines. An ideal resistor dissipates electrical power as heat. Unit: ohm (Ω). Core relation: $V = I \times R$ → see Ohm's law.

## 1. Basics

- A fixed resistor has a nominal value; actual resistance varies within its tolerance and with operating conditions such as temperature and self-heating.
- **Passive:** consumes power, can't generate it.
- Usually paired with active parts: op-amps, MCUs, ICs.
- Three classic jobs: **limit current**, **divide voltage**, **pull-up I/O lines**.
## 2. Units

| Symbol | Name | Example |
|---|---|---|
| mΩ | milliohm | rare |
| Ω | ohm | 720 Ω |
| kΩ | kilohm (10³) | 4,700 Ω = 4.7 kΩ |
| MΩ | megohm (10⁶) | 5,600,000 Ω = 5.6 MΩ |

1 Ω = the resistance where 1 V pushes 1 A.

## 3. Schematic symbol

![[Attachments/resistor-symbols.svg|782]]

![[Attachments/Pasted image 20261117130010.png|782]]

- Two terminals, one at each end.
- Label = `R` + unique number, plus value (e.g. `R1 4.7k`).

## 4. Types

### Mounting

|          | Through-hole (PTH)                        | Surface-mount (SMD/SMT)                 |
| -------- | ----------------------------------------- | --------------------------------------- |
| Form     | Long pliable leads, axial package         | Tiny black rectangle, silver end caps   |
| Best for | Breadboard, prototyping, hand soldering   | Mass production, tight space            |
| Sizes    | Body dimensions vary by series and rating | 0805 (0.08" × 0.05"), 0603, 0402        |
| Catch    | Big, leads need trimming                  | Needs steady hand / robot + reflow oven |

Size scales with power rating.

### Construction

| Style                    | Where        | Notes                                          |
| ------------------------ | ------------ | ---------------------------------------------- |
| Carbon film              | Through-hole | Standard no-frills                             |
| Metal / metal-oxide film | Through-hole | Standard no-frills                             |
| Wirewound                | Through-hole | Higher power rating, wider temp range, pricier |
| Metal foil               | Through-hole | High-end, special characteristics              |
| Thick film               | SMD          | Cheaper, less precise                          |
| Thin film                | SMD          | More precise                                   |

Film types: thin resistive film wrapped in a helix, insulated on top. SMD: film sandwiched between ceramic base and glass/epoxy coat.

### Special packages

- **Resistor arrays:** multiple resistors in one package; connection layouts include isolated elements and common-pin networks.
- **Rheostat:** variable resistor, adjustable between a range.
- **Potentiometer (pot):** two internal series resistors with a movable center tap → adjustable voltage divider. Used for volume knobs, analog inputs. See potentiometer.

## 5. Color bands (through-hole)

![[Attachments/resistor-color-code.svg|790]]
![[Attachments/Pasted image 20261117125942.png]]
### Band layout

| Bands | Meaning |
|---|---|
| **4-band** | digit 1, digit 2, multiplier, tolerance |
| **5-band** | digit 1, digit 2, **digit 3**, multiplier, tolerance (one extra significant digit; tolerance is shown separately) |
| **6-band** | 5-band + **temperature coefficient** (ppm per °C, very small) |

**Finding the first band:** tolerance band is spaced apart from the others, usually gold or silver. That's the last band.

### Decode steps

1. Read digits from band 1 (and 2, and 3 if 5/6-band).
2. Multiply by 10^(multiplier band).
3. Read tolerance.

> [!example] 4.7 kΩ
> yellow (4), violet (7), red (×10²) → 47 × 100 = **4,700 Ω**.

### Tolerance

Actual value may differ from nominal. A 1 kΩ ±5% is anywhere from **0.95 kΩ to 1.05 kΩ**.

> [!tip] Mnemonic
> Colors in order: Black, Brown, Red, Orange, Yellow, Green, Blue, Violet, Gray, White → 0 to 9.
> "**B**ig **B**oys **R**ace **O**ur **Y**oung **G**irls **B**ut **V**ery **G**enerous **W**ives" (any mnemonic that you will remember). Rainbow order ROYGBIV, minus indigo, with black and brown in front and gray and white at the back.

## 6. SMD markings

3-4 characters printed on top of the case. Three systems:

### E24 (3 digits)

First two digits = value, last digit = power of ten.

| Marking | Math | Value |
|---|---|---|
| 104 | 10 × 10⁴ | **100 kΩ** |
| 105 | 10 × 10⁵ | **1 MΩ** |
| 205 | 20 × 10⁵ | **2 MΩ** |
| 751 | 75 × 10¹ | **750 Ω** |
| 754 | 75 × 10⁴ | **750 kΩ** |

### E96 (2 digits + 1 letter)

- **Two digits** → look up a 3-digit value in the table below.
- **Letter** → multiplier.

| Letter | Multiplier | Letter | Multiplier | Letter | Multiplier |
|---|---|---|---|---|---|
| Z | 0.001 | A | 1 | D | 1000 |
| Y or R | 0.01 | B or H | 10 | E | 10000 |
| X or S | 0.1 | C | 100 | F | 100000 |

| Marking | Math | Value |
|---|---|---|
| 01C | 100 × 100 | **10 kΩ** |
| 01B | 100 × 10 | **1 kΩ** |
| 01D | 100 × 1000 | **100 kΩ** |
| 85A | 750 × 1 | **750 Ω** |
| 30C | 200 × 100 | **20 kΩ** |

> [!note]- E96 lookup table (code → 3-digit value)
> | Code | Val | Code | Val | Code | Val | Code | Val | Code | Val | Code | Val |
> |---|---|---|---|---|---|---|---|---|---|---|---|---|
> | 01 | 100 | 17 | 147 | 33 | 215 | 49 | 316 | 65 | 464 | 81 | 681 |
> | 02 | 102 | 18 | 150 | 34 | 221 | 50 | 324 | 66 | 475 | 82 | 698 |
> | 03 | 105 | 19 | 154 | 35 | 226 | 51 | 332 | 67 | 487 | 83 | 715 |
> | 04 | 107 | 20 | 158 | 36 | 232 | 52 | 340 | 68 | 499 | 84 | 732 |
> | 05 | 110 | 21 | 162 | 37 | 237 | 53 | 348 | 69 | 511 | 85 | 750 |
> | 06 | 113 | 22 | 165 | 38 | 243 | 54 | 357 | 70 | 523 | 86 | 768 |
> | 07 | 115 | 23 | 169 | 39 | 249 | 55 | 365 | 71 | 536 | 87 | 787 |
> | 08 | 118 | 24 | 174 | 40 | 255 | 56 | 374 | 72 | 549 | 88 | 806 |
> | 09 | 121 | 25 | 178 | 41 | 261 | 57 | 383 | 73 | 562 | 89 | 825 |
> | 10 | 124 | 26 | 182 | 42 | 267 | 58 | 392 | 74 | 576 | 90 | 845 |
> | 11 | 127 | 27 | 187 | 43 | 274 | 59 | 402 | 75 | 590 | 91 | 866 |
> | 12 | 130 | 28 | 191 | 44 | 280 | 60 | 412 | 76 | 604 | 92 | 887 |
> | 13 | 133 | 29 | 196 | 45 | 287 | 61 | 422 | 77 | 619 | 93 | 909 |
> | 14 | 137 | 30 | 200 | 46 | 294 | 62 | 432 | 78 | 634 | 94 | 931 |
> | 15 | 140 | 31 | 205 | 47 | 301 | 63 | 442 | 79 | 649 | 95 | 953 |
> | 16 | 143 | 32 | 210 | 48 | 309 | 64 | 453 | 80 | 665 | 96 | 976 |

## 7. Power rating

An ideal resistor dissipates electrical power as heat. The component's rated power depends on package, ambient temperature, PCB mounting, and derating rules; stay within its data-sheet limits.

| Package | Typical rating |
|---|---|
| 0402, 0603 (SMD) | 1/16 W |
| 0805 (SMD) | 1/10 W |
| Through-hole standard | ¼ W or ½ W |
| Range for common parts | ⅛ W (0.125 W) to 1 W |
| **> 1 W** | "Power resistors", often value and rating printed on body |

Power in watts:

$$P = I V = I^2 R = \frac{V^2}{R}$$

> [!example] Check the LED resistor below
> $P = I^2 R = (0.01)^2 \times 720 = 0.072\text{ W}$ → fine for a ¼ W part.

## 8. Series and parallel

![[Attachments/series-parallel.svg|720]]

| | Formula | Example |
|---|---|---|
| **Series** | $R_t = R_1 + R_2 + \dots$ | 12 kΩ + 330 Ω = **12.33 kΩ** |
| **Parallel** | $\dfrac{1}{R_t} = \dfrac{1}{R_1} + \dfrac{1}{R_2} + \dots$ | (conductances add) |
| **Two in parallel** | $R_t = \dfrac{R_1 R_2}{R_1 + R_2}$ | |
| **Two equal in parallel** | $R_t = R/2$ | 10 kΩ ∥ 10 kΩ = **5 kΩ** |

- `||` = "in parallel with": R1 || R2.
- Use combos to build a value you don't have in stock.

### Solving a resistor network

Work from the back end toward terminals A-B, collapsing series groups and parallel groups.

$$R_{AB} = R_1 + R_2 + R_3 \parallel \big(R_4 + R_5 + R_6 \parallel (R_7 + R_8 + R_9)\big)$$

1. R7 + R8 + R9 are in series → add.
2. That sum is in parallel with R6 → R6 || (R7+R8+R9).
3. R4 + R5 + that group → series → add.
4. That sum is in parallel with R3.
5. Add R1 + R2 + the result.

## 9. Example applications

### 9.1 LED current limiting

![[Attachments/led-current-limit.svg|560]]

Series resistor keeps current at a safe value.

| Term | Meaning | Typical |
|---|---|---|
| Vs | Source voltage | battery / supply |
| Vf | LED forward voltage | 1.7 V to 3.4 V (depends on color) |
| If | Desired LED current | Set from the LED and MCU/driver data sheets; do not assume a universal current |

$$R = \frac{V_s - V_f}{I_f}$$

> [!example] 9 V battery, red LED
> Vf ≈ 1.8 V, If = 10 mA → $R = \dfrac{9 - 1.8}{0.01} = 720\ \Omega$. Choose a suitable standard value and verify LED current and resistor dissipation at the supply extremes.

### 9.2 Voltage divider

![[Attachments/voltage-divider.svg|460]]

Creates a lower voltage from two series resistors when the output load is high impedance. A connected load changes the divider ratio and must be included in the calculation.

$$V_{out} = V_{in} \times \frac{R_2}{R_1 + R_2}$$

> [!example] 5 V → 3.3 V
> R1 = 1.7 kΩ, R2 = 3.3 kΩ → ideal unloaded output $5 \times \dfrac{3.3}{5.0} = 3.3\text{ V}$. Check the ADC input range, source impedance, and load.

**Sensor reading:** photocells, flex sensors, force-sensitive resistors. One half of the divider is the sensor, the other a fixed resistor. The middle node goes to the MCU's ADC.

### 9.3 Pull-up resistor

![[Attachments/pull-up-resistor.svg|520]]

- Biases an MCU input to a known **HIGH** so it doesn't **float** (floating pin is neither reliably 5 V nor 0 V).
- Common with buttons/switches: open switch → pin pulled to supply; closed → pin goes straight to GND. The resistor prevents a direct short when closed.
- Choose the value from input leakage, rise-time requirements, supply voltage, and the sink-current limit of the device pulling the line low. Around 10 kΩ is a common button starting point, not a universal value.

## 10. Cheat sheet

| Need | Do this |
|---|---|
| Read a through-hole value | Digits → ×10^multiplier → tolerance (gold/silver last) |
| Read SMD `104` | 10 × 10⁴ = 100 kΩ |
| Size an LED resistor | $(V_s - V_f)/I_f$ |
| Get 3.3 V from 5 V | Divider, R2/(R1+R2) = 0.66 |
| Make an odd value | Series add / parallel $R_1R_2/(R_1+R_2)$ |
| Check heat | $P = V^2/R$, stay under rating |
| Button input | Select a pull-up for the input and switch; 10 kΩ is a common starting value |

## Related notes

Ohm's law · [[Capacitors]] · voltage divider · pull-up resistor · LED · potentiometer · metric prefixes · multimeter

