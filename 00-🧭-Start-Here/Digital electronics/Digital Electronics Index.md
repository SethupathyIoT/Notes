---
title: Digital Electronics
aliases:
  - Digital Electronics for Firmware
  - Digital Logic
tags:
  - index
  - electronics
  - digital-logic
  - embedded
type: index
status: evergreen
---

# ⚡ Digital Electronics

> [!abstract] Start here
> A structured path from electrical signals and semiconductor devices to logic design, memory, processors, and embedded hardware.

## 🧭 Learning route

| Stage | Learn | Open |
|---|---|---|
| **01 · Fundamentals** | Signals, logic levels, number systems, binary arithmetic, and codes | [[01 Fundamentals/Digital Systems and Signals|Signals & systems]] · [[01 Fundamentals/Number Systems and Binary Codes|Numbers & codes]] · [[01 Fundamentals/Code Converters|Code converters]] |
| **02 · Logic design** | Gates, Boolean algebra, simplification, combinational functions, arithmetic | [[02 Logic Design/Boolean Algebra and Logic Gates|Gates & Boolean algebra]] · [[02 Logic Design/Logic Minimization|Minimization]] · [[02 Logic Design/Combinational Logic|Combinational logic]] · [[02 Logic Design/Arithmetic Circuits|Arithmetic circuits]] |
| **03 · Sequential logic** | Storage, clocking, registers, counters, and state machines | [[03 Sequential Logic/Sequential Circuits and State Machines|Sequential logic & FSMs]] |
| **04 · System architecture** | ADC/DAC, memory, programmable logic, CPU structure, logic families | [[04 System Architecture/Converters Memory and PLDs|Converters, memory & PLDs]] · [[04 System Architecture/Logic Families and CPU Architecture|Logic families & CPU]] |
| **05 · Physical components** | Semiconductor physics, diodes, resistors, capacitors, inductors, transistors, and switches | [[05 Components/04.Semiconductor and Discrete Devices|Semiconductor foundations]] · [[05 Components/Diode|Diode]] · [[05 Components/01.Resistor|Resistor]] · [[05 Components/02.Capacitor|Capacitor]] · [[05 Components/03.Inductors|Inductor]] |

## 🎯 Recommended study order

1. Start with [[01 Fundamentals/Digital Systems and Signals|Digital Systems and Signals]].
2. Learn [[01 Fundamentals/Number Systems and Binary Codes|Number Systems and Binary Codes]] and [[01 Fundamentals/Code Converters|Code Converters]].
3. Study [[05 Components/04.Semiconductor and Discrete Devices|semiconductor foundations]], then the [[05 Components/Diode|diode]], [[05 Components/01.Resistor|resistor]], and [[05 Components/02.Capacitor|capacitor]] notes.
4. Continue to [[02 Logic Design/Boolean Algebra and Logic Gates|Boolean Algebra and Logic Gates]] and [[02 Logic Design/Logic Minimization|Logic Minimization]].
5. Study [[02 Logic Design/Combinational Logic|Combinational Logic]] and [[02 Logic Design/Arithmetic Circuits|Arithmetic Circuits]].
6. Continue to [[03 Sequential Logic/Sequential Circuits and State Machines|Sequential Logic and State Machines]].
7. Finish with [[04 System Architecture/Converters Memory and PLDs|Converters, Memory and PLDs]] and [[04 System Architecture/Logic Families and CPU Architecture|Logic Families and CPU Architecture]].

## 🧪 Practical learning

- Draw every circuit again from its symbol and connection rules.
- Build diode OR/AND circuits and verify every input combination.
- Measure voltage across components and current through branches correctly.
- Build an LED driver, transistor switch, relay flyback circuit, and RC timing circuit.
- Implement logic functions first with a truth table, then with gates, and finally test them on a breadboard or simulator.
- For microcontroller interfaces, verify voltage thresholds, absolute maximum ratings, current limits, and timing in the exact device datasheet.

## 📚 Course coverage

The [[Course Syllabus]] preserves the supplied topic checklist. The detailed notes cover the core digital-electronics subjects, while the component reference notes explain the physical devices used around digital systems.

## 🧠 Study loop

1. Read the **At a glance** callout.
2. Identify the symbols and draw the circuit from memory.
3. Work through one numerical example without looking at the solution.
4. Explain the operation in terms of current paths and logic states.
5. Answer the interview questions.
6. Verify real hardware against component datasheets before building.

> [!note] Asset location
> Original educational diagrams used by the notes are stored in the local `_assets` folder. Obsidian embeds them directly from the relevant notes.

## Related notes

[[Course Syllabus]] · [[01 Fundamentals/Digital Systems and Signals]] · [[05 Components/Diode]] · [[02 Logic Design/Boolean Algebra and Logic Gates]]
