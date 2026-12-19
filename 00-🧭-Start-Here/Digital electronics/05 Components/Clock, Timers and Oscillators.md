---
title: Clock Timers and Oscillators
tags:
  - electronics
  - digital-logic
  - clock
  - oscillator
  - timer
created: 2026-12-19
type: concept-note
related:
  - "[[03 Sequential Logic/Sequential Circuits and State Machines|Sequential Circuits and State Machines]]"
  - "[[05 Components/02.Capacitor|Capacitor]]"
  - "[[02 Logic Design/Boolean Algebra and Logic Gates|Boolean Algebra and Logic Gates]]"
---

# Clock Timers and Oscillators

> [!abstract] At a glance
> A clock provides timing events for sequential logic. Oscillators generate periodic signals; timer ICs create delays, pulses, or oscillations from external components.

**Contents:** [[#Clock signals]] · [[#Oscillator types]] · [[#555 timer]] · [[#Timing calculations]] · [[#Design cautions]] · [[#Interview questions]] · [[#Sources]]

---

## Clock signals

![Clock waveform](../_assets/clock-waveforms.svg)

A clock is a periodic signal characterized by frequency, period, duty cycle, rise/fall time, and jitter.

$$T=\frac{1}{f}$$

A 1 MHz clock has a period of 1 µs. Real digital circuits must satisfy setup/hold timing and clock-to-output constraints; a clock edge is not an instantaneous event.

![Clock timing diagram](../_assets/clock-waveforms.svg)

## Oscillator types

| Type | Timing element | Typical use | Caution |
|---|---|---|---|
| RC oscillator | Resistor-capacitor network | Low-cost approximate timing | Frequency varies with tolerance, temperature, supply |
| Crystal oscillator | Quartz resonator and oscillator circuit | Stable MCU/system clock | Load capacitance, drive level, layout |
| Ceramic resonator | Ceramic resonator | Moderate-cost clock source | Lower accuracy/stability than many crystals |
| Ring oscillator | Odd number of inverting stages | On-chip timing, testing | Frequency varies with process, voltage, temperature |
| MEMS oscillator | MEMS resonator | Clock generation | Check jitter, stability, supply and output format |

## 555 timer

![555 timer functional block diagram](../_assets/timer-555.svg)

A 555 timer can be used in monostable (one-shot) and astable (free-running) configurations. Pin assignments and control behavior must be verified against the exact manufacturer's datasheet and bipolar/CMOS variant.

![555 timer block and common circuits](../_assets/timer-555.svg)

### Astable approximation

For the classic astable connection:

$$t_H\approx0.693(R_A+R_B)C$$
$$t_L\approx0.693R_BC$$
$$f\approx\frac{1.44}{(R_A+2R_B)C}$$

These are approximate idealized relations. Actual frequency and duty cycle depend on discharge transistor behavior, thresholds, supply, leakage, and component tolerances.

### Monostable approximation

For the common monostable arrangement:

$$t\approx1.1RC$$

This estimates the output pulse duration. Check reset, trigger pulse width, threshold, and capacitor leakage.

## Timing calculations

Example: choose $R_A=10\text{ k}\Omega$, $R_B=47\text{ k}\Omega$, and $C=10\text{ nF}$.

$$f\approx\frac{1.44}{(10k+2\cdot47k)(10nF)}\approx1.38\text{ kHz}$$

The ideal duty cycle is:

$$D=\frac{R_A+R_B}{R_A+2R_B}\approx54.8\%$$

Use real measured values for precision work. A standard 555 astable often cannot generate exactly 50% duty cycle without modifying the charge/discharge paths.

## Design cautions

- Use a crystal manufacturer's recommended load capacitance and oscillator circuit.
- Keep crystal traces short and away from noisy switching nodes.
- Do not load an MCU clock pin beyond its specifications.
- Check timer output drive, supply range, reset state, and trigger thresholds.
- RC timing is not a precision clock unless tolerance and drift are acceptable.
- Use a timer peripheral or dedicated oscillator when software timing is too jittery.

## Interview questions

> [!question]- What is the relationship between frequency and period?
> $T=1/f$.

> [!question]- Why use a crystal instead of an RC oscillator?
> A crystal generally offers better frequency accuracy and stability.

> [!question]- What is the difference between astable and monostable operation?
> Astable produces a continuous periodic waveform; monostable produces one timed output pulse in response to a trigger.

## Sources

- *Practical Electronics for Inventors*, 4th ed., timing, capacitors, oscillators and IC sections (user-provided textbook).
- [Texas Instruments NE555 datasheet](https://www.ti.com/lit/ds/symlink/ne555.pdf)
- [Microchip oscillator design resources](https://www.microchip.com/)

## Related Notes

- [[03 Sequential Logic/Sequential Circuits and State Machines|Sequential Circuits and State Machines]]
- [[05 Components/02.Capacitor|Capacitor]]
- [[02 Logic Design/Boolean Algebra and Logic Gates|Boolean Algebra and Logic Gates]]
