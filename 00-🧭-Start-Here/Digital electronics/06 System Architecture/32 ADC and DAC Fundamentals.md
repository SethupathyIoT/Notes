---
title: ADC and DAC Fundamentals
tags:
  - digital-electronics
  - adc
  - dac
  - data-conversion
created: 2026-12-19
type: concept-note
related:
  - "[[06 System Architecture/31 Converters Memory and PLDs|34 Converters Memory and PLDs]]"
  - "[[03 Digital Foundations/17 Digital Systems and Signals|20 Digital Systems and Signals]]"
---

# ADC and DAC Fundamentals

> [!abstract] At a glance
> An ADC converts an analog input into a digital code. A DAC converts a digital code into an analog voltage or current. Resolution, reference accuracy, sampling, noise, and settling time determine real performance.

**Contents:** [[#ADC fundamentals]] · [[#DAC fundamentals]] · [[#Worked resolution example]] · [[#Common architectures]] · [[#Practical design checks]] · [[#Interview questions]] · [[#Sources]]

---

## ADC fundamentals

![ADC and DAC signal path](../_assets/adc-dac.svg)

An ADC samples an analog signal and maps its amplitude to a finite digital code. For an ideal unipolar n-bit converter with reference $V_{REF}$, the number of codes is $2^n$.

An ideal code width is often approximated as:

$$LSB=\frac{V_{REF}}{2^n}$$

The exact transfer endpoints and code transition convention depend on the ADC architecture and datasheet. Ideal quantization uncertainty is commonly described as approximately ±0.5 LSB under a specified model.

### Sampling and Nyquist

A band-limited signal must be sampled above twice its highest frequency component to avoid aliasing in the ideal Nyquist model. Practical systems require an analog anti-alias filter and margin for filter transition band.

## DAC fundamentals

A DAC maps a digital code to analog voltage or current. Key specifications include resolution, offset error, gain error, integral/differential nonlinearity, settling time, glitch impulse, output range, reference dependence, and output drive.

![ADC and DAC block diagram](../_assets/adc-dac.svg)

## Worked resolution example

An ideal 12-bit ADC uses a 3.3 V reference:

$$LSB=\frac{3.3}{4096}=0.0008057\text{ V}\approx0.806\text{ mV}$$

An input near 1.65 V would be near mid-scale, around code 2048, subject to the converter's coding and transition convention.

## Common architectures

| ADC architecture | Typical use / trade-off |
|---|---|
| Flash | Very high speed, many comparators |
| SAR | General-purpose control and embedded sensing |
| Sigma-delta | High resolution / oversampling, bandwidth trade-off |
| Pipeline | High throughput at moderate/high resolution |
| Integrating | Strong rejection of selected noise frequencies, slower conversion |

Common DAC architectures include binary-weighted resistor, R-2R ladder, current-steering, and sigma-delta. Selection depends on speed, resolution, linearity, output range, and cost.

## Practical design checks

- Verify the ADC input range and absolute maximum ratings.
- Use a suitable reference and decoupling.
- Respect source impedance and acquisition time.
- Add anti-alias filtering where needed.
- Check sample rate, resolution, ENOB, noise and linearity.
- For DACs, check output drive and settling before sampling downstream.
- Keep analog return currents and switching digital currents under control.

## Interview questions

> [!question]- What is the resolution of an n-bit ADC?
> It has $2^n$ possible output codes.

> [!question]- What is an LSB?
> The least significant bit step, representing the smallest ideal change in input represented by one output-code increment.

> [!question]- Why is an anti-alias filter used?
> It attenuates input frequency components that would otherwise fold into the sampled bandwidth.

> [!question]- What is ENOB?
> Effective number of bits, a measure of practical converter resolution including noise and distortion under specified conditions.

## Sources

- *Practical Electronics for Inventors*, 4th ed., analog/digital conversion sections (user-provided textbook).
- [Analog Devices ADC fundamentals](https://www.analog.com/en/resources/technical-articles.html)
- [Texas Instruments data converter resources](https://www.ti.com/data-converters/overview.html)

## Related Notes

- [[06 System Architecture/31 Converters Memory and PLDs|34 Converters Memory and PLDs]]
- [[03 Digital Foundations/17 Digital Systems and Signals|20 Digital Systems and Signals]]
