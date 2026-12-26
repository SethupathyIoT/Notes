---
title: BJT Transistor
tags:
  - electronics
  - transistor
  - bjt
  - switching
created: 2026-12-19
type: concept-note
related:
  - "[[01 Electrical Foundations/07 Semiconductor and Discrete Devices|Semiconductor and Discrete Devices]]"
  - "[[01 Electrical Foundations/04 Resistor|Resistor]]"
  - "[[02 Semiconductor and Switching/12 MOSFET|MOSFET]]"
---

# BJT Transistor

> [!abstract] At a glance
> A bipolar junction transistor (BJT) is a current-controlled semiconductor device with emitter, base, and collector terminals. In digital interfaces it is commonly used as a saturated switch or open-collector driver.

**Contents:** [[#Symbol and terminals]] · [[#How it works]] · [[#BJT as a digital switch]] · [[#Worked design example]] · [[#Ratings and selection]] · [[#Troubleshooting]] · [[#Interview questions]] · [[#Sources]]

---

## Symbol and terminals

![NPN and PNP transistor symbols](../_assets/bjt-symbols.svg)

![NPN low-side switch](../_assets/bjt-low-side.svg)

The emitter arrow identifies conventional emitter-current direction: NPN arrow points out; PNP arrow points in. Always verify the actual transistor pinout from its datasheet. TO-92 pin order is not universal.

## How it works

A BJT has three semiconductor regions:
- **Emitter:** injects carriers.
- **Base:** thin control region.
- **Collector:** collects carriers.

The two common polarities are NPN and PNP. In a simplified active-region model, a small base current controls a larger collector current:

$$I_C\approx\beta I_B$$

Here $\beta$ is current gain under specified conditions. It varies widely with device, current, temperature, and collector-emitter voltage. Do not rely on a typical $\beta$ value to guarantee a saturated switch.

## BJT as a digital switch

### NPN low-side switch

Connect the load between positive supply and collector, connect emitter to ground, and drive base through a resistor. A logic HIGH supplies base current and turns the transistor on. The collector is pulled low in saturation.

![NPN low-side switch schematic](../_assets/bjt-low-side.svg)

For inductive loads such as relays, add a flyback path or another suitable clamp. The base resistor limits GPIO/base current.

### Saturation design

For a switching design, use a conservative forced beta from the transistor datasheet or application guidance:

$$I_B\geq\frac{I_C}{\beta_{forced}}$$

Then calculate:

$$R_B\leq\frac{V_{OH}-V_{BE(sat)}}{I_B}$$

Check that the GPIO can safely source the required base current and that the transistor's $V_{CE(sat)}$, power, and thermal limits are satisfied.

## Worked design example

Assume a 5 V logic output drives an NPN low-side switch for a 50 mA load. Use an illustrative forced beta of 10 and assume $V_{BE(sat)}=0.8\text{ V}$ and a logic HIGH of 4.5 V at the required current.

$$I_B=\frac{50\text{ mA}}{10}=5\text{ mA}$$

$$R_B\leq\frac{4.5-0.8}{0.005}=740\ \Omega$$

A 680 Ω resistor would request about 5.4 mA under these assumptions. Verify the transistor datasheet and the actual output-high capability of the controller. If the controller cannot provide this current, use a MOSFET or a driver stage.

## Ratings and selection

| Parameter | Meaning |
|---|---|
| $V_{CEO}$ | Collector-emitter breakdown rating with base open |
| $I_C$ | Collector current rating under specified thermal conditions |
| $V_{CE(sat)}$ | Collector-emitter voltage when saturated |
| $h_{FE}$ / $\beta$ | DC current gain at stated test conditions |
| $P_D$ | Power dissipation under stated mounting/temperature |
| $f_T$ | Transition frequency, useful for high-frequency behavior |
| SOA | Safe operating area |

A transistor's maximum current and maximum power ratings cannot generally be used simultaneously. Check safe operating area, pulse duration, temperature, and heatsinking.

## Troubleshooting

| Symptom | Likely issue |
|---|---|
| Load stays ON | Base floating, wrong pinout, base drive stuck high |
| Load never turns ON | Wrong pinout, insufficient base current, wrong polarity |
| Transistor heats | Excess current, not saturated, high switching loss |
| MCU resets | Load current shares return path; supply/ground layout issue |
| Inductive switching damages transistor | Missing or unsuitable clamp |

> [!warning] GPIO protection
> Do not connect a load directly to a GPIO just because its voltage is “5 V” or “3.3 V”. Check current limits, inductive transients, common ground, and driver ratings.

## Interview questions

> [!question]- What are the three BJT terminals?
> Emitter, base, and collector.

> [!question]- What is the difference between NPN and PNP?
> Their semiconductor layer order and conventional emitter-current direction differ; their typical bias and switching arrangements are complementary.

> [!question]- Why is a base resistor required?
> To limit base current and protect both the driving output and the transistor.

> [!question]- Why use forced beta for switching?
> Datasheet current gain varies. A conservative forced beta provides enough base drive to reach saturation under the design load.

## Sources

- *Practical Electronics for Inventors*, 4th ed., transistor and semiconductor sections (user-provided textbook; check the book's relevant chapter/page for the specific device discussed).
- [onsemi transistor datasheets](https://www.onsemi.com/)
- [Texas Instruments analog and transistor interface resources](https://www.ti.com/)

## Related Notes

- [[01 Electrical Foundations/07 Semiconductor and Discrete Devices|Semiconductor and Discrete Devices]]
- [[01 Electrical Foundations/04 Resistor|Resistor]]
- [[02 Semiconductor and Switching/12 MOSFET|MOSFET]]
