---
title: Communication Fundamentals
type: concept
tags: [embedded, communication, serial, electrical, protocols]
status: evergreen
difficulty: beginner
---

# Communication Fundamentals

A communication interface is more than its name. A design must match the protocol, electrical signaling, transceiver, wiring, and application behavior at both ends.

## Think in layers

A useful working model is:

1. **Electrical / physical interface:** voltage or differential signaling, connector, cable, termination, and transceiver.
2. **Bit and frame rules:** timing, encoding, frame boundaries, and error checks.
3. **Transaction rules:** who starts, how devices are selected, acknowledgement, arbitration, and retries.
4. **Application meaning:** what a command, address, register, or payload means to the devices.

Real specifications do not always map neatly to these layers. The model is a checklist to find mismatches. For example, UART framing does not specify what the bytes mean, and RS-485 defines an electrical interface rather than a complete message protocol.

## Serial and parallel

- **Serial** sends bits over one or a few signal paths over time. Fewer signal wires can simplify routing and connectors, but achievable rate and distance depend on the electrical interface, encoding, clocking, and implementation.
- **Parallel** sends multiple bits on multiple signal paths at once. It can transfer a word per beat, but skew, crosstalk, connector size, and timing alignment become design concerns as rates and distances rise.

Neither is inherently faster in every system. Modern high-speed links often serialize data and use differential signaling.

## Synchronous and asynchronous

- **Synchronous links** provide a clock or timing reference along with data. SPI and ordinary I²C use a clock signal; other synchronous interfaces may embed timing in the signal.
- **Asynchronous UART** sends framed data without a separate clock wire. Both ends configure compatible bit timing and frame settings; start and stop bits help the receiver find each frame.

![[Attachments/uart_frame.svg]]

The labels describe how timing is coordinated, not whether a system is reliable or fast.

## Direction of data flow

- **Simplex:** data flows in one direction.
- **Half duplex:** both directions are possible, but not at the same time on the shared channel.
- **Full duplex:** both directions can operate at once if the interface provides separate or otherwise simultaneous paths.

A peripheral may shift data in and out simultaneously while the application uses only one direction. Protocol-level duplex and physical signal activity are related but not always identical.

## Baud rate and bit rate

- **Bit rate** counts bits per second.
- **Baud rate** counts symbols per second.

A symbol can represent one or more bits. In a conventional binary UART frame, each symbol interval represents one bit, so the configured baud rate corresponds to the serial bit rate on the line. The useful payload rate is lower because framing bits and optional parity use line time.

## Addressing, acknowledgement, and integrity

- An **address** identifies a bus participant or destination according to that protocol. Some interfaces, such as basic UART and SPI, do not define a universal device-address field.
- An **acknowledgement** confirms a particular event at a particular layer. It does not necessarily prove that an application command was understood or completed.
- **Parity**, checksums, and CRCs detect some errors; their guarantees differ. They do not automatically correct damaged data or guarantee delivery.

## Electrical signaling and wiring

### Single-ended

A single-ended input interprets a signal voltage relative to a reference/return conductor. The receiver and transmitter need compatible logic thresholds and a valid reference path. Cable resistance, ground offset, coupling, and edge speed affect signal quality.

### Differential

A differential receiver responds primarily to the voltage difference between a pair of conductors. This can reject some noise coupled similarly onto both wires, within the receiver's common-mode range and system limits. Differential does not mean noise-proof. Cable construction, termination, grounding, isolation, transceivers, and data rate still matter.

A differential pair does not by itself make a protocol: RS-485 and CAN are examples of physical signaling standards used with higher-level rules. USB uses differential signaling as part of a larger host/device protocol.

### Pull-ups and termination

- A **pull-up** biases a released/open-drain line high. Its value affects rise time and sink current; choose it for the bus voltage, capacitance, speed, and device limits. Pull-ups are common on I²C and are not a general requirement for every serial bus.
- **Termination** reduces reflections on a transmission line when the cable and signaling speed require it. Value and placement depend on cable impedance and topology. RS-485 and CAN buses are commonly terminated at the two physical ends; this is not a blanket rule for short, slow links or star wiring.

### Logic-level compatibility

Do not assume “3.3 V” and “5 V” pins can be connected directly or that a level shifter is always necessary. Compare the transmitting output levels with the receiver's `VIH` and `VIL` requirements, absolute maximum ratings, pin tolerance, and power-up behavior. Use a proper translator or transceiver when required.

An MCU's logic-level UART pins are not RS-232 signal pins. RS-232 uses its own voltage levels and polarity conventions, while RS-485 uses differential signaling. A suitable transceiver is used between the MCU and those physical interfaces.

## Quick selection questions

1. Is the link inside a board, between boards, or across a long cable?
2. How many endpoints need to communicate, and which endpoint controls each transfer?
3. What data rate, latency, distance, and error behavior are required?
4. What electrical interface and transceiver do the pins need?
5. Is the selected protocol supported by every device and the chosen MCU peripheral?

See [[Communication Protocols]] for protocol families and [[MCU Peripherals]] for the hardware blocks that implement them.
