---
title: Inductors
aliases: [Inductor, Coil]
tags: [electronics, components, passive, hardware]
created: 2026-11-27
status: reference
---

# Inductors

> [!abstract] TL;DR
> An inductor stores energy in a magnetic field and opposes changes in its current. Its ideal voltage-current relation is $v_L = L\,di/dt$ under the passive sign convention. Unit: henry (H).

## How it works

Current through a coil creates magnetic flux. When the current changes, the flux changes and induces a voltage that opposes that change (Lenz's law). An ideal inductor therefore resists an instantaneous change in current.

- At DC steady state, an ideal inductor behaves like a short circuit; real winding resistance remains.
- For sinusoidal AC, inductive reactance increases with frequency: $X_L = 2\pi fL$.
- In an ideal inductor, current lags voltage by 90°.



![[Attachments/inductor-field.svg|1104]]

![Inductor schematic symbols, magnetic core and circuit applications](../_assets/inductor-symbols-and-circuits.svg)

**Reading the diagram:** current builds magnetic flux around the winding; the induced voltage opposes a change in current.

## Key equations

| Quantity | Formula | Note |
|---|---|---|
| Inductor voltage | $v_L = L\dfrac{di}{dt}$ | Passive sign convention |
| Stored energy | $E = \dfrac{1}{2}LI^2$ | Joules |
| Inductive reactance | $X_L = 2\pi fL$ | Ohms; ideal sinusoidal steady state |
| Series, uncoupled | $L_{eq}=L_1+L_2+\cdots$ | No significant mutual coupling |
| Parallel, uncoupled | $\dfrac{1}{L_{eq}}=\dfrac{1}{L_1}+\dfrac{1}{L_2}+\cdots$ | No significant mutual coupling |

The henry is a large unit for many circuit applications; practical inductors are commonly specified in mH or µH.

> [!warning] Coupled coils
> The simple series and parallel formulas assume negligible mutual inductance. When coils share magnetic flux, winding orientation and coupling change the equivalent inductance.

## Common forms

| Form | Typical use or trade-off |
|---|---|
| Air core | RF/high-frequency work; avoids magnetic-core saturation |
| Ferrite core | Compact inductors and high-frequency transformers |
| Laminated iron core | Lower-frequency power applications; limits eddy-current loss |
| Toroidal core | Contained magnetic path and reduced stray field |
| Power inductor | Energy storage in switching converters; check saturation and RMS-current ratings |

Package names alone do not determine performance. Check inductance tolerance, DCR, saturation current, RMS heating current, core loss, and frequency range in the datasheet.

## Circuit roles

- **Switching converters:** stores and transfers energy between switch intervals.
- **Filters and chokes:** impedes AC ripple/noise while passing DC within current and frequency limits.
- **Resonant circuits:** combines with a capacitor; ideal resonance is $f_0=\dfrac{1}{2\pi\sqrt{LC}}$.
- **Transformers:** coupled inductors transfer energy between windings; see transformers.

## Related notes

[[05 Capacitor]] · transformers · resonant circuits · switching regulators · EMI
