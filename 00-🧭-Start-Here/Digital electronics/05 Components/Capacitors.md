---
title: Capacitors
aliases: [Capacitor, Cap, Condenser]
tags: [electronics, components, passive, hardware]
created: 2026-11-17
status: reference
---

# Capacitors

> [!abstract] TL;DR
> A passive two-terminal component that stores energy in an electric field. In the ideal steady-state model it carries no DC current after charging; its response to changing signals depends on capacitance and frequency. Uses include smoothing, filtering, decoupling, timing, and pulse energy.

## Core idea

	Voltage across electrodes → opposite charges build up → electric field in the dielectric → stored energy.



![[capacitor-field-and-curve.svg|760]]

The left panel shows stored electric-field energy; the right shows how an RC circuit approaches its final voltage over time.

## Key equations

| Quantity       | Formula                                                       | Note                                       |
| -------------- | ------------------------------------------------------------- | ------------------------------------------ |
| Capacitance    | $C = \dfrac{Q}{V}$                                            | Unit: farad (F)                            |
| Parallel plate | $C = \varepsilon_0 \varepsilon_r \dfrac{A}{d}$                | ↑ area, ↑ permittivity, ↓ separation → ↑ C |
| Energy         | $E = \tfrac{1}{2} C V^2$                                      |                                            |
| Current        | $I = C \dfrac{dV}{dt}$                                        | Ideal capacitor relation                   |
| Reactance      | $X_C = \dfrac{1}{2\pi f C}$                                   | ↑ f → ↓ impedance                          |
| Time constant  | $\tau = RC$                                                   | 63% at 1τ, ~99% at 5τ                      |
| Parallel       | $C_{eq} = C_1 + C_2 + \dots$                                  |                                            |
| Series         | $\dfrac{1}{C_{eq}} = \dfrac{1}{C_1} + \dfrac{1}{C_2} + \dots$ |                                            |

## Behavior

| Signal      | Behavior |
| :---------: | :------- |
| DC (steady) | An ideal capacitor carries no current after charging; real parts have leakage |
| AC          | Ideal capacitive reactance falls with frequency; real parts also have ESR and ESL |
| Step change | Voltage cannot change instantaneously without unbounded current in the ideal model |

## Types

| Family | Dielectric / construction | Polarized | Typical strengths | Selection concerns | Common uses |
|---|---|---|---|---|---|
| **Ceramic (MLCC)** | Ceramic | No | Small; many parts have low impedance at high frequencies | Class II capacitance can fall under DC bias; check part curves | decoupling, RF, general circuits |
| **Aluminum electrolytic** | Aluminum oxide + electrolyte | Usually | High capacitance per package | Polarity; ripple, temperature, voltage, and lifetime ratings | Bulk storage, power filtering |
| **Film** | Plastic film; foil or metallized electrode construction | No | Many series have low loss or good pulse behavior | Properties, size, and current capability vary by film and construction | Power supplies, lighting, audio |
| **Tantalum** | Tantalum oxide | Usually | Compact for a given capacitance | Observe polarity, derating, surge, and series-specific limits | Compact bulk capacitance |
| **Supercapacitor** | Electrochemical | Usually | Very high capacitance | Low cell voltage, leakage, balancing, and lifetime limits | Backup power, energy storage |

Film-and-foil is one construction within the film family. A high voltage rating is a component specification, not a separate dielectric type; verify the exact part's electrical, insulation, and safety ratings for the application.

> [!warning] Polarized caps
> Electrolytic and tantalum parts can vent or burst if reversed or over-voltage. Check the stripe/marking before powering.

## Applications

| Domain | Role |
|---|---|
| Power supplies | Smooth voltage, cut ripple, stabilize output |
| Renewable energy | Filtering and energy conversion in solar inverters / wind turbines; load balancing |
| Industrial | Motor drives, welding, robotics, automation: pulse storage, snubbing, power-factor correction |
| Automotive / military | ECUs, EVs, radar, comms; must survive harsh conditions |
| Signal / MCU | decoupling, coupling, timing (RC time constant), filters |

## Functional categories

- **DC filtering:** reduces ripple, stabilizes supply voltage
- **Snubber:** absorbs voltage spikes, limits transient energy at switching devices (see snubber circuit)
- **Pulse:** delivers rapid energy bursts (medical, laser, pulsed power)
- **AC motor run/start:** phase shift or starting torque for single-phase motors; start and run capacitors have different duty ratings and are not interchangeable
- **Decoupling / bypass:** local supply-noise path near IC power pins; choose values and placement from the IC data sheet and power-distribution design (0.1 µF ceramic is a common starting point)
- **Coupling:** passes AC, blocks DC bias between stages

## Selection checklist

- [ ] **Voltage rating:** meet the component's specified DC/AC, surge, temperature, and lifetime requirements; use the manufacturer's application guidance
- [ ] **Capacitance:** matches function and required energy storage
- [ ] **Tolerance:** check the data sheet; tolerance may be asymmetric and varies by technology and series
- [ ] **Frequency response:** check ESR/ESL and self-resonance in high-speed circuits
- [ ] **Operating conditions:** temperature, humidity, vibration, electrical stress
- [ ] **Polarity:** polarized or non-polarized for the AC/DC use case
- [ ] **Mechanical fit:** footprint, height, mounting
- [ ] **Lifetime:** check rated life and wear-out mechanisms for the chosen series and operating conditions

## Gotchas

> [!bug] Common failures
> - **DC bias derating:** Class II MLCC capacitance can fall substantially under DC bias; check the selected part’s curves at the actual voltage and temperature.
> - **Polarity reversal** on electrolytic/tantalum → failure, venting.
> - **Over-voltage** → dielectric breakdown.
> - **High ESR / heat** shortens electrolytic life.
> - **Stored charge:** isolate power, discharge through a suitable resistor, and verify voltage with a meter before handling. Do not short a charged capacitor with a tool.

## When custom is justified

Standard parts cannot meet one or more of:
1. Required capacitance or voltage
2. Mechanical fit / size
3. Environmental requirements (heat, vibration, humidity)

Give the manufacturer's engineering team the application details: voltage, capacitance, size, environment.

## Quick decision table

| Need                            | Pick                                                                                                                                    |
| ------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------- |
| Decouple an MCU/IC              | Follow the IC data sheet and layout guidance; 0.1 µF ceramics are common local bypass parts                                             |
| Bulk storage after rectifier    | Electrolytic                                                                                                                            |
| Mains EMI suppression           | Correctly certified X/Y safety capacitor selected for its connection and mains rating                                                   |
| Audio coupling or AC motor use  | A capacitor specified for that circuit's voltage, current, frequency, and duty; motor-start and motor-run parts are not interchangeable |
| Switching transient suppression | A designed snubber network with appropriately rated components                                                                          |
| High pulse current              | Film & foil / pulse capacitor                                                                                                           |
| Tiny backup power               | Supercapacitor                                                                                                                          |

## Related notes

[[Resistors]] · [[Inductors]] · RC time constant · ESR · dielectric · decoupling · snubber circuit · power-factor correction · ESP32 power design

