---
title: Converters, Memory, and Programmable Logic
tags: [digital-logic, adc, dac, memory, fpga]
---

# Converters, Memory, and Programmable Logic

> [!abstract] At a glance
> ADC/DAC blocks connect digital systems to analog signals; memory stores bits; PLDs configure logic to implement a design.

> [!tip] Selection habit
> Resolution is not accuracy. Check converter errors, memory behavior, timing, and device data sheets.


## Analog-to-digital converters

An ADC produces a digital code for an analog input. A system may include an anti-alias filter, sample-and-hold, quantizer, and encoder.

![[adc-conversion.svg|782]]

For an ideal N-bit unipolar ADC covering V_low to V_high, there are 2^N codes and nominal LSB is approximately (V_high−V_low)/2^N. Example: 12-bit over 0–3.3 V gives 3.3/4096≈0.806 mV per code. Ideal quantization error is often modeled as ±0.5 LSB.

Sampling must exceed twice the highest frequency of a band-limited input (Nyquist condition); practical systems need an anti-alias filter and margin. Aliasing makes higher-frequency content appear as a false lower frequency.

Architectures:
- **Flash:** many comparators operate in parallel; very fast, high hardware/power.
- **SAR:** comparator, internal DAC, and successive-approximation logic; common speed/power balance.
- **Pipeline:** high throughput with conversion latency.
- **Sigma-delta:** oversampling and noise shaping; high resolution at lower bandwidth, with digital filter latency.

Bit count is resolution, not total accuracy. Reference error, offset, gain, noise, INL/DNL, settling, source impedance, and layout also matter.

## Digital-to-analog converters

A DAC maps a code to voltage or current. Architectures include binary-weighted resistors, R–2R ladders, current steering, and PWM followed by a low-pass filter. Check output range, settling time, load, monotonicity, INL/DNL, reference quality, and glitch energy. Exact full-scale code depends on the architecture and data sheet.

## Memory organization

If an address contains A bits, it can select up to 2^A locations. For W bits per word, raw capacity is 2^A×W bits, before reserved space or error-correction overhead.

| Memory | Volatile? | Typical properties |
|---|---|---|
| SRAM | Yes | Fast, no refresh, larger cell |
| DRAM | Yes | Dense, requires refresh |
| ROM | No | Fixed contents |
| PROM | No | Program once |
| EPROM | No | UV-erasable legacy type |
| EEPROM | No | Electrically rewritable |
| Flash | No | Nonvolatile, block erase |

Cache keeps blocks close to the CPU to exploit temporal locality (reuse of recent data) and spatial locality (nearby addresses). Cache policy includes mapping, replacement, write-through/write-back, and coherence.

## Programmable logic devices

- **PROM:** fixed decode with programmable output selection.
- **PAL:** programmable AND plane with fixed OR plane.
- **PLA:** programmable AND and OR planes.
- **CPLD:** multiple programmable logic blocks and interconnect; often predictable timing for medium-sized designs.
- **FPGA:** configurable logic, routing, block RAM, clock resources, and often DSP blocks; supports larger parallel structures.

A microcontroller executes software on a fixed processor. An FPGA is configured into hardware logic. Choose by timing, I/O, power, cost, size, available peripherals, and development needs. Both require reset, timing, clock-domain, and electrical interface design.

## Related study notes

[[29 Logic Families and CPU Architecture]] · [[27 Sequential Circuits and State Machines]]
