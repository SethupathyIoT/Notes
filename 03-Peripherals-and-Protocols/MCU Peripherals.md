---
title: MCU Peripherals
type: reference
tags: [embedded, microcontroller, peripherals, gpio, timers, adc, dma]
status: evergreen
difficulty: intermediate
---

# MCU Peripherals

A **peripheral** is a hardware function in a microcontroller system that handles a task such as digital I/O, timing, conversion, communication, or data movement. Firmware commonly controls these blocks through **special function registers (SFRs)** or other device-defined interfaces. Some peripherals are integrated into the MCU; external chips and modules are devices connected to it. The exact set, register layout, pin routing, clocking, and behavior vary by part, so use the device datasheet and reference manual for implementation details.

> [!important] Architecture varies
> Many MCUs expose peripheral registers through a memory-mapped address space. Other architectures use separate I/O spaces or special instructions. A pin may also need to be routed through a pin-multiplexer before a peripheral can use it. Check the specific MCU manual.

## Categories at a glance

| Category | Typical blocks | What they provide |
|---|---|---|
| Storage and state | Flash, SRAM, EEPROM or other NVM, registers | Program storage and runtime state |
| Digital interface | GPIO, external interrupt/event inputs | Logic-level input, output, and event detection |
| Timing and signal generation | Timers, counters, capture/compare, PWM, RTC, watchdog | Measurement, periodic events, waveforms, recovery |
| Analog | ADC, DAC, analog comparator | Measurement and output of analog signals |
| Communication | UART/USART, SPI, I²C, CAN, USB and others | Data exchange with other devices |
| System support | Clock/reset, interrupt controller, DMA, power control | Coordination and efficient use of the MCU |

![[Attachments/mcu-peripherals.svg]]

## Storage and registers

- **Flash or other program NVM** retains code without power. Erase granularity, endurance, write time, and whether code can execute during programming are device-specific.
- **SRAM** is volatile working memory commonly used for stack, variables, and buffers. Capacity and access behavior depend on the MCU and memory system.
- **EEPROM** is non-volatile storage often used for small configuration data. Some devices provide byte-write EEPROM; others use page-based NVM or emulate EEPROM in Flash. Never assume a write size or endurance without checking the data sheet.
- **Boot ROM / bootloader** is optional startup or programming code on some MCUs. Reset behavior is defined by the device's reset vector and boot configuration; a bootloader does not universally run at every reset.
- **CPU and peripheral registers** hold immediate state and control bits. They are not a substitute for general-purpose RAM.

## Digital input and output

### GPIO and pin routing

A **GPIO** pin can be configured for input or output, subject to the pin's electrical limits and alternate functions. Many packages share physical pins among GPIO, timers, serial interfaces, analog inputs, and other functions; pin multiplexing selects the active route.

| Configuration | Behavior | Common use |
|---|---|---|
| Push-pull output | Actively drives both low and high | LEDs through suitable resistors, digital signals |
| Open-drain/open-collector output | Pulls low or releases the line; a pull-up supplies the high level | Shared wired-low buses such as conventional I²C |
| Input with pull-up/down | Weak internal resistor biases an otherwise open input | Buttons and simple logic inputs |
| Analog input | Digital input buffer may be disabled; pin is routed to analog circuitry | ADC or comparator inputs |
| Alternate function | Pin is connected to a peripheral signal | UART TX, timer output, SPI clock, etc. |

An unconnected high-impedance input can float and change state due to leakage or noise. A Schmitt-trigger input uses different rising and falling thresholds to improve switching with slow edges; it does not remove every kind of noise. Switch bounce is handled by suitable hardware or software debounce, with the interval chosen for the switch and application.

![[Attachments/pull-up-resistor.svg]]

GPIO is commonly used for buttons, LEDs with current-limiting components, chip-select signals, and simple digital sensors. Before connecting a load, compare the MCU's **absolute maximum ratings**, input thresholds, output-current limits, and aggregate port limits with the circuit. A GPIO pin is not a power driver: motors, relays, and other loads usually need a suitable driver stage and protection.

### External interrupt and event inputs

An external event may be detected by a dedicated interrupt pin or by GPIO lines connected to an interrupt controller. Depending on the MCU, supported triggers can include rising edge, falling edge, either edge, or a level. Interrupt lines may be shared or routed through configurable logic. Wake-from-sleep support and filtering options also vary. These inputs are commonly used for edge-triggered events, wake-up requests, and pulse/event detection.

## Timing, control, and clocks

### Timer/counter

A timer is a hardware counter driven by an internal clock or, on some parts, an external signal. Common features include:

- **Prescaler:** divides a clock before it reaches the counter.
- **Auto-reload / period:** establishes a count range or repeating interval.
- **Compare:** triggers an event or output change when the count reaches a programmed value.
- **Input capture:** records a timer count on an input event, useful for measuring intervals or pulse width.
- **External counting:** counts selected input transitions when the peripheral supports it.

Counter widths such as 8, 16, or 32 bits are common examples, not a promise for every timer in a chip. Update behavior, clock source, and resolution are device-specific. Timers are used for periodic scheduling, pulse counting, elapsed-time measurement, and waveform generation. A timer can generate precise events, but interrupt latency and software work still affect when the application responds.

### PWM

**Pulse-width modulation (PWM)** represents a control value through the fraction of each period that an output is active:

`duty cycle = active time / period × 100%`

A timer commonly generates PWM using a period and compare value. For an ideal logic waveform driving a suitable load, the average voltage before any filtering is approximately `duty fraction × high-level voltage`. This approximation is not the same as the load's actual voltage, current, power, or mechanical response; inductive loads need appropriate current paths and switching hardware.

PWM is used for LED brightness, buzzer tones, and motor control through a suitable driver. A hobby servo generally expects a specified pulse-width command repeated at an allowed frame rate; its commanded position is not determined by the average voltage of a generic PWM output. A filtered PWM signal can approximate a DAC output when ripple, load, and settling time are acceptable.

### Watchdog timer

A **watchdog timer (WDT)** can reset or otherwise recover a system if firmware fails to service it within a configured interval. The servicing policy must reflect real progress through the system. Servicing it unconditionally from a timer interrupt can keep a failed application alive without recovery.

### Real-time clock and clock system

An **RTC** maintains calendar or elapsed-time state and may keep running in a low-power mode. A 32.768 kHz crystal is a common RTC time base, but internal oscillators or other sources are also used. Backup power, alarm behavior, and retention depend on the chip and board.

An RTC is useful for timestamps, calendar alarms, scheduled wake-ups, and time-based data logging. MCUs may combine an internal oscillator, external crystal or clock input, and PLLs. Clock trees and peripheral clock gates determine which blocks receive clocks; frequencies and accuracy need to be checked for each peripheral and operating mode.

## Analog peripherals

### ADC

An **analog-to-digital converter (ADC)** samples an input voltage and returns a digital code. For an ideal, unipolar N-bit converter spanning 0 to `Vref`, the output code is from `0` through `2^N − 1`, and the nominal quantization step is `Vref / 2^N`. A convenient idealized code estimate is:

`code ≈ Vin / Vref × (2^N − 1)`

The actual transfer function, usable input range, reference limits, and endpoint behavior come from the datasheet. Resolution is not the same as accuracy. Offset, gain, nonlinearity, noise, reference error, input source impedance, and acquisition time all affect a measurement. A multiplexed ADC may need extra settling time when switching channels.

For a band-limited signal, sampling above twice its highest frequency is a theoretical minimum for reconstruction under ideal conditions; real systems also need suitable analog anti-alias filtering, margin, and correct sample-and-hold settling. The ADC architecture (for example, SAR or sigma-delta), speed, and tradeoffs are implementation-specific. Common applications include battery, temperature, light, pressure, current, and other sensor measurements, with appropriate input conditioning for the selected sensor.

### DAC and analog comparator

- A **DAC** converts a digital code to an analog output. Output range, reference, load drive, settling, and resolution are part-specific. Applications include control voltages and waveform or audio generation when the DAC and output circuitry meet the required bandwidth and accuracy.
- An **analog comparator** reports whether one input is above or below another according to the device's polarity and thresholds. It can support fast threshold detection without producing a multi-bit ADC result. Some MCUs can route its output to timers or interrupt logic. Common uses include threshold alarms, zero-crossing detection, and fast over/under-voltage events.

## Communication and system-support blocks

Communication peripherals include UART/USART, SPI, I²C, CAN, USB, and other interfaces. A peripheral may require external line drivers, transceivers, connectors, or level translation to connect to a physical bus. See [[Communication Protocols]] and [[I2C]].

An **interrupt controller** receives interrupt requests, applies enable, masking, and priority rules, and directs execution to handlers according to the CPU architecture. A vector table or equivalent mechanism maps an interrupt to its handler on many MCUs. In broad terms, an event is recognized, the processor saves or preserves the required execution state, runs the handler, then resumes or schedules other work. Vector layout, priorities, nesting, and latency are not universal. Keep interrupt handlers bounded: acknowledge or capture the event, store the minimum state needed, and defer longer work when practical.

**Direct memory access (DMA)** engines can transfer data between peripherals and memory, or between memory regions where supported, with less CPU copying. The CPU generally configures the transfer and handles completion or errors. DMA still consumes bus bandwidth and requires correct buffer ownership, alignment, cache maintenance where applicable, and error handling.

Power-management blocks may offer idle, sleep, or deeper low-power states. Which clocks and peripherals continue running, and which events can wake the MCU, are device-specific; common wake sources include enabled interrupts, timer events, RTC alarms, and external pins.

## Device-level references

- [Microchip AVR DA-family device documentation](https://onlinedocs.microchip.com/oxy/GUID-B990D80E-52D0-4869-8631-E8A045F89631-en-US-4/) is one concrete example of a device manual with separate chapters for USART, SPI, TWI, ADC, DAC, RTC, and other blocks. It is an example, not a universal MCU specification.
- [ST AN2834: How to optimize ADC accuracy in STM32 MCUs](https://www.st.com/resource/en/application_note/an2834-how-to-optimize-the-adc-accuracy-in-stm32-mcus-stmicroelectronics.pdf) discusses sample time, conversion, and ADC error sources for STM32 devices.

## Related notes

- [[Data Movement and Event Handling]]
- [[Communication Fundamentals]]
- [[Communication Protocols]]
- [[I2C]]
