---
title: Bench Safety
tags: [start-here, safety, hardware]
status: evergreen
difficulty: beginner
date: 2026-11-05
cssclasses: [lab-note]
---

# 🦺 Bench Safety

Embedded work mixes low-voltage logic, powered actuators, and sometimes equipment connected to mains. Check the board and component documentation before wiring or powering anything.

## The five rules

1. **For low-voltage bring-up, set a current limit** appropriate to the board and expected load.
2. **Plan return-current paths.** A star connection can help with sensitive analog or high-current circuits, but it is not a universal grounding rule.
3. **Check input voltage limits.** Use a level shifter or divider when a signal can exceed the receiving pin's ratings.
4. **Drive inductive loads with a suitable driver and clamp.** Select the clamp for the motor, relay, or solenoid topology.
5. **Mains stays off the breadboard.**

> [!danger] 230 V AC
> Relay contacts may be connected to mains even when the control side is low voltage. Do not probe exposed energized mains wiring. Mains work requires suitable training, isolation, enclosure, rated instruments, and procedures for the equipment and jurisdiction. A one-hand technique does not make live work safe.

## Before power

- [x] For low-voltage testing, supply limit chosen for this board and its expected inrush/load
- [x] Polarity checked twice
- [x] No 5 V on a 3.3 V pin
- [x] Inductive-load driver and clamp selected for the circuit
- [x] Nothing metal under the board

## Thermal checks

| Part | Check | Investigate |
|---|---|---|
| Linear regulator | temperature under expected load | near or above the part's rated operating limit |
| Motor driver | case temperature and fault status | thermal shutdown, unexpected heating, or smell |
| Electrolytic capacitor | polarity, voltage rating, and temperature | bulging, leakage, venting, or abnormal heating |

```mermaid
flowchart LR
    A[Smoke, smell, or unexpected heating] --> B[Switch off power safely]
    B --> C[Do not touch exposed or hot parts]
    C --> D[Wait and verify stored energy is discharged]
    D --> E[Find the cause before powering again]
```

> [!warning] Mains equipment
> Do not use a breadboard for mains wiring. Keep mains sections enclosed and inaccessible during operation. Do not treat current limiting, an isolation transformer, or a one-hand technique as permission to probe exposed live conductors.

> [!example] Low-voltage first power
> With the board disconnected, check polarity and the expected supply voltage. For a current-limited bench supply, choose a limit from the board documentation and expected load; start with optional modules disconnected, then add them one at a time while monitoring current and temperature.

## Key Takeaways

- Limit current first.
- Plan return-current paths.
- Level-shift 5 V to 3.3 V.
- Use a driver and suitable clamp for inductive loads.
- Mains off the breadboard.

> [!question] Self-test
> 1. What current limit before first power?
> 2. Where do grounds meet?
> 3. What protects a 3.3 V input?
> 4. What does a relay coil need?
> 5. What should you do before inspecting a board that smoked?
