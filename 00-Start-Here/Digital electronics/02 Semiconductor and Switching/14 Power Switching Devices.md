---
title: Power Switching Devices
tags:
  - electronics
  - power-electronics
  - relay
  - transistor
  - switching
created: 2026-12-19
type: concept-note
related:
  - "[[02 Semiconductor and Switching/11 BJT Transistor|10 BJT Transistor]]"
  - "[[02 Semiconductor and Switching/12 MOSFET|MOSFET]]"
  - "[[02 Semiconductor and Switching/16 Thyristors and TRIACs|15 Thyristors and TRIACs]]"
  - "[[07 Hardware Interfaces/34 Switches Displays and Interface Devices|18 Switches Displays and Interface Devices]]"
---

# Power Switching Devices

> [!abstract] At a glance
> Digital logic signals usually cannot drive motors, relays, lamps, solenoids or other power loads directly. A suitable driver stage translates a logic command into controlled load current.

**Contents:** [[#Device comparison]] · [[#Relay driver]] · [[#MOSFET driver]] · [[#Protection]] · [[#Design checklist]] · [[#Interview questions]] · [[#Sources]]

---

## Device comparison

| Device | Control | Advantages | Limits / concerns |
|---|---|---|---|
| BJT | Base current | Simple, low cost | Base-drive current, saturation loss |
| MOSFET | Gate voltage/charge | Low conduction loss when enhanced | Gate charge, $R_{DS(on)}$, switching transients |
| Relay | Coil current | Galvanic contact separation, AC/DC contact switching | Slow, mechanical wear, coil transient |
| SCR | Gate-triggered latch | High power handling | Latching, commutation |
| TRIAC | Gate-triggered bidirectional latch | AC control | Quadrant, commutation and EMI issues |

## Relay driver

A relay coil is inductive and typically needs a transistor or MOSFET driver plus a flyback/clamp circuit. Check coil voltage/current and contact ratings separately: coil ratings do not define the switchable contact load.

![Flyback diode example](../_assets/diode-flyback.svg)

## MOSFET driver

A small logic-level MOSFET may be driven directly from a GPIO only when its gate charge and switching requirements allow it. Large or fast-switching power MOSFETs need a proper gate driver. The gate voltage must be measured relative to source, not ground by assumption.

## Protection

- Inductive DC loads need a current path or clamp during turn-off.
- Motors can produce regenerative energy; a simple diode may not be enough for a bidirectional H-bridge.
- Use fuses or other overcurrent protection sized for wiring and load.
- Check transient ratings and layout inductance.
- Ensure power and logic grounds are arranged to control common impedance.

## Design checklist

1. Identify load type: resistive, inductive, capacitive or motor.
2. Determine nominal, startup, stall and surge current.
3. Select device voltage/current/SOA margin.
4. Calculate conduction and switching losses.
5. Select gate/base driver and default off state.
6. Add transient and overcurrent protection.
7. Verify thermal design and PCB copper.
8. Test at current-limited supply and measure waveforms.

## Interview questions

> [!question]- Why should a GPIO not directly drive a relay coil?
> The coil current may exceed GPIO limits and the inductive turn-off transient can damage the pin. Use a driver and clamp.

> [!question]- Why is MOSFET gate voltage measured relative to source?
> Channel enhancement is controlled by $V_{GS}$, not the gate voltage with respect to an unrelated ground point.

## Sources

- *Practical Electronics for Inventors*, 4th ed., transistor, relay and power-device sections (user-provided textbook).
- [Texas Instruments motor-driver resources](https://www.ti.com/motor-drivers/overview.html)
- [onsemi MOSFET and BJT documentation](https://www.onsemi.com/)
- [STMicroelectronics power switching resources](https://www.st.com/)

## Related Notes

- [[02 Semiconductor and Switching/11 BJT Transistor|10 BJT Transistor]]
- [[02 Semiconductor and Switching/12 MOSFET|MOSFET]]
- [[02 Semiconductor and Switching/16 Thyristors and TRIACs|15 Thyristors and TRIACs]]
- [[07 Hardware Interfaces/34 Switches Displays and Interface Devices|18 Switches Displays and Interface Devices]]
