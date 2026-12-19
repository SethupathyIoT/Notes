---
title: Digital Electronics Study Order
aliases:
  - Digital Electronics Learning Sequence
tags:
  - index
  - study-plan
  - digital-electronics
created: 2026-12-19
type: learning-path
status: active
---

# Digital Electronics Study Order

> [!abstract] How to use this sequence
> Follow the numbered order. Do not jump straight to counters, CPU architecture, or MOSFET gate drivers before understanding voltage, current, binary numbers and logic gates. Complete the practice task at the end of each stage before moving on.

**Study rule:** Learn the concept → draw the symbol/block diagram → solve the example → build or simulate a small circuit → answer the interview questions.

## Stage 1 — Electrical foundations

1. [[01 Fundamentals/Law/Ohms Law|Ohm's Law]] — voltage, current, resistance and power.
2. [[05 Components/01.Resistor|Resistors]] — resistance, ratings, tolerance, color code and dividers.
3. [[05 Components/02.Capacitor|Capacitors]] — charge, capacitance, RC time constant and decoupling.
4. [[05 Components/03.Inductors|Inductors]] — magnetic energy, inductive reactance and transients.
5. [[05 Components/04.Semiconductor and Discrete Devices|Semiconductor fundamentals]] — conductors, insulators, energy bands, doping and PN junction.

**Checkpoint 1:** Calculate LED resistor values, resistor power, capacitor charge/time constant, and explain why an inductor resists a change in current.

## Stage 2 — Diodes and transistor switching

6. [[05 Components/Diode|PN junction diode]] — symbol, forward/reverse bias, I–V curve and ratings.
7. [[05 Components/Diode Types and Applications|Diode types and applications]] — rectifier, Zener, Schottky, TVS, LED and flyback.
8. [[05 Components/BJT Transistor|BJT transistor]] — NPN/PNP, operating regions and switch design.
9. [[05 Components/MOSFET|11 MOSFET]] — channel, gate charge, $V_{GS}$, $R_{DS(on)}$ and switching.
10. [[05 Components/JFET|12 JFET]] — depletion-mode operation and characteristics.
11. [[05 Components/Power Switching Devices|Power switching devices]] — relay drivers, transistor drivers and load protection.
12. [[05 Components/Optocouplers and Isolation|Optocouplers and isolation]] — galvanic isolation and CTR.
13. [[05 Components/Thyristors and TRIACs|SCR and TRIAC]] — latching and AC power switching.

**Checkpoint 2:** Explain why a GPIO cannot directly drive a relay or motor, design a low-side transistor/MOSFET switch, and select a flyback path for a DC inductive load.

## Stage 3 — Digital system foundations

14. [[01 Fundamentals/Digital Systems and Signals|Digital systems and signals]] — analog vs digital, pulses, frequency, period, duty cycle and logic levels.
15. [[01 Fundamentals/Number Systems and Binary Codes|Number systems and binary codes]] — binary, decimal, octal, hexadecimal, signed numbers and complements.
16. [[01 Fundamentals/Code Converters|Codes and code conversion]] — BCD, Gray, Excess-3 and conversion.
17. [[02 Logic Design/Boolean Algebra and Logic Gates|Logic gates and Boolean algebra]] — AND, OR, NOT, NAND, NOR, XOR, XNOR and Boolean laws.
18. [[02 Logic Design/Logic Minimization|Logic minimization]] — SOP, POS, Karnaugh maps and don't-care terms.

**Checkpoint 3:** Convert between number bases, perform binary addition/subtraction, construct truth tables, apply De Morgan's laws, and simplify a 3- or 4-variable Boolean function.

## Stage 4 — Combinational logic

19. [[02 Logic Design/Combinational Logic|Combinational logic overview]] — outputs depend on present inputs.
20. [[02 Logic Design/Multiplexers and Demultiplexers|Multiplexers and demultiplexers]] — data selection and distribution.
21. [[02 Logic Design/Decoders and Encoders|Decoders and encoders]] — code conversion, priority and address decoding.
22. [[02 Logic Design/Comparators and Parity|Comparators and parity]] — magnitude comparison and error detection.
23. [[02 Logic Design/Arithmetic Circuits|Arithmetic circuits]] — half/full adders, subtractors, carry and ALU basics.

**Checkpoint 4:** Design a 4:1 MUX function, a decoder truth table, a parity checker, and a full adder.

## Stage 5 — Sequential logic

24. [[03 Sequential Logic/Sequential Circuits and State Machines|Sequential circuits]] — latches, flip-flops, clocking, setup/hold and state machines.
25. [[03 Sequential Logic/Counters and Shift Registers|Counters and shift registers]] — asynchronous/synchronous counters, modulo counters and serial/parallel shifting.

**Checkpoint 5:** Explain the difference between combinational and sequential circuits, draw a D flip-flop timing diagram, and design a modulo counter.

## Stage 6 — IC families and system architecture

26. [[04 System Architecture/Logic Families and CPU Architecture|Logic families and CPU architecture]] — TTL, CMOS, thresholds, fan-out, noise margin, buses and processor blocks.
27. [[04 System Architecture/Logic IC Families and Selection|Logic IC families and selection]] — 74HC/HCT, CD4000, pinouts, datasheet limits and interfacing.
28. [[04 System Architecture/Converters Memory and PLDs|Converters, memory and PLD overview]] — architecture overview.
29. [[04 System Architecture/ADC and DAC Fundamentals|ADC and DAC fundamentals]] — sampling, quantization, resolution and conversion.
30. [[04 System Architecture/Memory Devices and Programmable Logic|Memory devices and programmable logic]] — SRAM, DRAM, ROM, Flash, PLA, PAL, CPLD and FPGA.

**Checkpoint 6:** Compare HC and HCT input thresholds, calculate memory capacity, calculate ADC resolution, and explain the difference between SRAM and DRAM.

## Stage 7 — Hardware interfaces and timing

31. [[05 Components/Switches Displays and Interface Devices|Switches, displays and interface devices]] — pull-ups, debouncing, LED displays, LCD/OLED, relays and buzzers.
32. [[05 Components/Clock, Timers and Oscillators|Clock, timers and oscillators]] — clock timing, 555 timer, RC and crystal oscillators.
33. [[05 Components/Power, Regulators and Protection|Power, regulators and protection]] — linear/LDO/switching regulators, fuses, TVS and reverse-polarity protection.

**Checkpoint 7:** Design a debounced button input, calculate a simple 555 timing interval, explain decoupling placement, and select basic supply protection.

## Stage 8 — Integration and interview preparation

34. [[00 Digital Electronics Index|Review the complete topic index]] and revisit every checkpoint.
35. Build a small digital system using logic ICs, switches, LEDs, a clock source and a regulated supply.
36. Explain each circuit without reading the notes: inputs, outputs, truth table, equations, timing, component ratings and failure modes.

## Weekly study rhythm

| Session | Work |
|---|---|
| Day 1 | Read the concept and write a one-paragraph explanation |
| Day 2 | Draw symbols, circuit diagrams and truth tables |
| Day 3 | Solve 5–10 numerical or logic problems |
| Day 4 | Simulate or build the circuit |
| Day 5 | Debug and record measurements |
| Day 6 | Answer interview questions from memory |
| Day 7 | Review weak topics and revise the notes |

## Progress tracker

- [ ] Stage 1 — Electrical foundations
- [ ] Stage 2 — Diodes and transistor switching
- [ ] Stage 3 — Digital system foundations
- [ ] Stage 4 — Combinational logic
- [ ] Stage 5 — Sequential logic
- [ ] Stage 6 — IC families and system architecture
- [ ] Stage 7 — Hardware interfaces and timing
- [ ] Stage 8 — Integration and interview preparation

> [!tip] Do not confuse reading with learning
> A topic is complete only when you can explain it in your own words, solve a fresh problem, and predict what the circuit will do before powering it.

## Related Notes

- [[00 Digital Electronics Index]]
- [[02 Course Syllabus]]
- [[Digital Electronics Learning Path.canvas]]
