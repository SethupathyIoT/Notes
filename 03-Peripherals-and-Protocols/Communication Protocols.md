---
title: Communication Protocols
type: reference
tags: [embedded, communication, uart, spi, i2c, can, usb, networking]
status: evergreen
difficulty: intermediate
---

# Communication Protocols

This guide groups common MCU interfaces by where they are used. A protocol name alone does not specify every electrical limit, supported feature, or maximum speed. Check the MCU manual, transceiver data sheet, device specification, and wiring requirements for the actual design.

For shared terminology and electrical basics, see [[Communication Fundamentals]]. For on-chip communication blocks, see [[MCU Peripherals]]. The [[I2C]] note contains a detailed bus walkthrough and PIC example.

## Protocol families

| Family | Examples | Typical setting | Important distinction |
|---|---|---|---|
| Asynchronous serial | UART/USART | Console or module link | Framing peripheral; it does not define a universal addressing or electrical standard |
| Synchronous chip-level serial | SPI, I²C | MCU to nearby sensors, memory, displays | Clocked buses with different topology and signaling rules |
| Serial electrical standards | RS-232, RS-485 | RS-232 point link (single-ended); RS-485 multi-drop (differential) | Electrical standards; a higher-level protocol may be carried on them |
| Robust shared control bus | CAN | Vehicle or industrial nodes | Message identifiers participate in arbitration; physical layer and bitrate depend on network design |
| Host/peripheral connection | USB | Host to peripheral, hubs | Host schedules communication; connector, version, speed, and power capability are distinct |
| Local and wide-area networking | Ethernet, Wi-Fi, Bluetooth, Zigbee, LoRa/LoRaWAN | Device to network or nearby devices | These cover different physical and network layers, ranges, power budgets, and stacks |
| Application messaging | MQTT, HTTP, Modbus | Commands, telemetry, services | Runs above lower-level links; Modbus also has defined serial and TCP/IP variants |

## UART / USART

A UART commonly provides asynchronous transmit and receive channels. A USART may support synchronous operation too; the feature set varies by MCU. A direct logic-level UART connection is commonly point-to-point and needs compatible signal levels and frame settings. TX and RX are crossed, with a suitable signal reference unless isolation or another interface changes the design.

A typical non-inverted UART line idles high, uses a low start bit, then data bits, optional parity, and one or more high stop bits. `8N1` means eight data bits, no parity, and one stop bit; with its start bit, the line carries ten bit-times per data byte. Many UART formats transmit the least-significant data bit first, but bit order can vary by peripheral. Some USARTs support 5–9 data bits, while other peripherals offer different subsets. Parity options, stop-bit choices, sampling/oversampling implementation, and supported baud rates depend on the peripheral. Receivers commonly use oversampling (often 8× or 16× on particular implementations), but that is not a universal requirement.

![[Attachments/UART_Frame_wikimedia.svg]]

**What to check:** matching baud and frame format; clock error tolerance; buffering/FIFO depth and overrun behavior; electrical interface; and flow control if the receiver can fall behind. Parity detects odd numbers of bit flips within the checked word but not every possible error. A parity/framing indication detects a problem; it does not recover the lost byte. A receive overrun means new data arrived before software or the receive buffer could accept it. Hardware RTS/CTS or software XON/XOFF flow control can help when both ends support and correctly configure it. UART is commonly used for debug consoles, GPS receivers, modems, and serial bridges.

**RS-232 and RS-485 are not “UART modes.”** They define electrical interfaces commonly used to carry UART-style asynchronous data:

- **RS-232** is a point-to-point single-ended interface with voltage and polarity rules that differ from MCU logic UART. Use an RS-232 transceiver, not a direct GPIO connection.
- **RS-485** is a differential electrical interface often used with UART framing and a higher-level protocol such as Modbus RTU. Two-wire half-duplex and four-wire full-duplex arrangements are common. The standard baseline is 32 unit loads; transceivers with reduced unit loading can permit more nodes, subject to loading and design limits. Termination is normally placed at the two physical ends of a properly laid-out bus; 120 Ω is common for cable near that characteristic impedance, but choose the value for the actual cable and transceiver design. Data rate and distance trade off against each other; a quoted maximum for one is not simultaneously guaranteed with the maximum of the other. Industrial controllers, energy meters, and building automation are common applications.

See [Microchip USART documentation](https://onlinedocs.microchip.com/oxy/GUID-B990D80E-52D0-4869-8631-E8A045F89631-en-US-4/GUID-1447F96F-ECA4-46C7-8B6D-AC9D5057C689.html) and TI's [RS-485 Design Guide](https://www.ti.com/lit/an/slla272d/slla272d.pdf).

## SPI

SPI is a family of synchronous serial interfaces rather than one universal, fully specified multi-vendor protocol. A common arrangement uses:

- `SCLK/SCK` — clock from the controller
- `MOSI` — controller output, target input
- `MISO` — target output, controller input
- `CS/SS` — select signal, often active low, usually one per target

The selected device and clock behavior depend on the peripheral and target. `CPOL` describes the clock's idle level; `CPHA` selects which clock edge is used for sampling. Together they define four common modes. Verify the required mode in the target data sheet. The usual numbering is: mode 0 = CPOL 0/CPHA 0, mode 1 = 0/1, mode 2 = 1/0, and mode 3 = 1/1.

![[Attachments/SPI_timing_diagram_wikimedia.svg|1104]]

A conventional SPI exchange shifts data in both directions on each clock, though the application may ignore one direction or send dummy bytes to receive data. SPI itself does not define a common address field, acknowledgement, retry, or error-checking scheme. Some targets support daisy chains; others require independent select lines. Maximum clock rate and allowable wiring length are device and board dependent. Common targets include display controllers, external Flash, SD cards, and ADC/DAC chips.

## I²C

I²C is a clocked, address-based bus commonly using `SCL` and `SDA`. In standard I²C modes, devices use open-drain/open-collector signaling and pull-ups. Controllers initiate transfers; targets respond to their address. Multiple controllers and targets are supported by the specification, but the devices and software must support the required features.

A 7-bit address is followed by a direction bit in the address phase; 10-bit addressing uses an extended sequence. Bytes are transferred most-significant bit first and are followed by an acknowledge slot. A NACK means no receiver pulled the line low in that slot; it may indicate an address/data was not accepted or may be the controller's normal end-of-read response. A target that supports clock stretching can hold SCL low to delay the next clock until it is ready. During multi-controller arbitration, a controller that releases SDA to high but observes low loses bus ownership without corrupting the winning transfer. The optional general-call address is `0000000` with the write direction; only devices that implement general-call behavior respond.

![[Attachments/I2C_data_transfer_wikimedia.svg]]

| I²C mode | Maximum clock rate in NXP UM10204 | Note |
|---|---:|---|
| Standard-mode | 100 kbit/s | Device support still needs checking |
| Fast-mode | 400 kbit/s | Rise time and capacitance matter |
| Fast-mode Plus | 1 Mbit/s | Requires compatible devices and electrical design |
| High-speed mode | 3.4 Mbit/s | Special mode entry and compatible devices |
| Ultra Fast-mode | 5 Mbit/s | Unidirectional push-pull variant; electrically different from ordinary bidirectional open-drain I²C |

These are specification mode limits, not a promise that every MCU, board, cable, or device can operate at the listed rate. Pull-up resistance and bus capacitance determine rise time and current. I²C is commonly used for nearby sensors, RTCs, EEPROMs, and I/O expanders. See the [NXP I²C-bus specification UM10204](https://www.nxp.com/docs/en/user-guide/UM10204.pdf) and [[I2C]].

## 1-Wire

1-Wire is a timed, low-speed bus that uses a single data conductor plus a return path. Devices share the line by pulling it low or releasing it; a pull-up restores the high level. Many Analog Devices/Maxim 1-Wire parts use a factory-programmed 64-bit ROM identifier, but check the specific device. Some devices can draw power from the data line during designated intervals (parasitic power); this is not supported or suitable for every device and may require a strong pull-up. A useful rule of thumb is 15.4 kbit/s standard speed and roughly 90–125 kbit/s overdrive, but the supported rate is device-specific. For example, the DS28EC20 specifies 15.4 or 90 kbit/s, while the cited Analog Devices design note gives approximate values of 15 and 111 kbit/s. Check the exact part data sheet and network conditions. Temperature sensors and identification/authentication devices are common examples.

See the [DS28EC20 data sheet](https://www.analog.com/en/products/ds28ec20.html) and Analog Devices' [1-Wire overview and design note](https://www.analog.com/en/resources/design-notes/add-control-memory-security-and-mixedsignal-functions-with-a-single-contact.html).

## CAN

CAN is a multi-node message bus. In Classical CAN (CAN CC), identifiers participate in bit-wise, non-destructive arbitration: lower numerical identifier values have higher priority under the same frame-format conditions. The identifier is a message label/priority, not necessarily a unique node address. Nodes can receive messages based on acceptance filters. Vehicle ECUs and industrial control networks are common applications.

Classical CAN frames include error-detection and signalling mechanisms such as CRC, frame checks, bit monitoring, acknowledgement, and bit stuffing. An ACK means at least one node acknowledged the frame at the link layer; it does not confirm that a particular application processed the message. Fault confinement can move persistently faulty nodes to a bus-off state.

Classical CAN is commonly specified up to 1 Mbit/s, but achievable rate depends on topology, cable, transceivers, timing, and network length. CAN FD permits a faster data phase when supported by all relevant hardware and the network design; its arbitration phase remains subject to bus timing and topology limits. A conventional high-speed CAN bus is terminated at its two physical ends, commonly with 120 Ω to match the cable; the exact network must follow the transceiver and system design. CAN error handling normally signals a detected frame error and causes the failed frame to be retried, subject to node error state and bus conditions.

See [CAN in Automation: CAN CC](https://www.can-cia.org/can-knowledge/can-cc), [CAN FD basic idea](https://www.can-cia.org/can-knowledge/can-fd-the-basic-idea), and [physical-layer options](https://www.can-cia.org/can-knowledge/physical-layer-options).

## USB

USB is a host-managed connection. A host detects and enumerates attached devices, assigns addresses, and schedules transactions. Hubs form a tiered star topology. USB 2.0 has 127 non-zero device addresses available; hubs and attached functions consume address and topology resources, so this is not a guarantee that any setup can attach that many usable devices. Common USB 2.0 links use D+ and D−; SuperSpeed generations add separate high-speed data pairs. USB defines transfer types including control, bulk, interrupt, and isochronous; those names describe transfer behavior, not a guarantee of a particular latency or application-level reliability.

USB 2.0 low-, full-, and high-speed signaling rates are 1.5, 12, and 480 Mbit/s. USB 3.2 defines 5, 10, and 20 Gbit/s rates. Actual operating speed is negotiated from the capabilities of the host, device, hub, and cable. USB-C names a connector/cable ecosystem; it does not by itself tell you which USB data rate or power capability a product supports. USB power delivery and available current depend on the applicable USB version, port, cable, and negotiation rules.

Typical USB applications include programming/debug adapters, human-interface devices, storage, and USB-to-serial bridges. See USB-IF's [USB 2.0 specification](https://www.usb.org/document-library/usb-20-specification), [USB 2.0 rate FAQ](https://www.usb.org/node/214), and [USB 3.2 overview](https://www.usb.org/usb-32-0).

## Networking and application protocols

- **Ethernet** is a family of wired networking standards used for local networks and industrial links. IP may run over Ethernet, but Ethernet does not mean TCP/IP is the only possible higher-layer protocol.
- **Wi-Fi** is a family of wireless LAN technologies commonly used for higher-throughput local networking; the supported bands, rate, range, and power behavior depend on generation, region, hardware, and environment.
- **Bluetooth** includes BR/EDR (often called Bluetooth Classic), commonly used for peripheral links and audio, and Bluetooth Low Energy (LE), commonly used for small-data, low-power links. Bluetooth LE is not simply “Bluetooth Classic at lower power.”
- **Zigbee** is a low-power networking stack commonly used over IEEE 802.15.4 radios for home and industrial automation; mesh and device roles depend on the stack and product.
- **LoRa** refers to a radio physical-layer technology. **LoRaWAN** is a network protocol/architecture built around LoRa physical-layer parameters for low-rate, long-range sensor links; the names are not interchangeable.
- **MQTT** is a client/server publish-subscribe messaging transport protocol, commonly used over TCP/IP.
- **HTTP** is an application protocol for request/response interactions, commonly carried over TCP or, for HTTP/3, QUIC.
- **Modbus** is an application-layer request/reply protocol that can be carried over serial links or TCP/IP. Modbus RTU is not itself the RS-485 electrical standard.

Official references: [Bluetooth technology overview](https://www.bluetooth.com/learn-about-bluetooth/tech-overview/), [LoRa Alliance LoRaWAN overview](https://lora-alliance.org/lorawan-for-developers/), [OASIS MQTT 5.0](https://docs.oasis-open.org/mqtt/mqtt/v5.0/mqtt-v5.0.html), and [Modbus specifications](https://www.modbus.org/modbus-specifications).

## Comparison at a glance

| Interface | Separate clock? | Common signal set | Selection / addressing | Typical data flow | Built-in feedback or error detection |
|---|---|---|---|---|---|
| UART | No, asynchronous timing | TX, RX, often a signal reference | No universal address field; commonly point-to-point | Often full-duplex, depending on peripheral and wiring | Peripheral may report parity, framing, or overrun errors; no universal ACK/CRC |
| SPI | Yes, controller supplies SCK | SCK, MOSI, MISO, select per target in common wiring | Usually chip-select; no universal address field | Bits shift both ways on clock edges | No universal ACK or error check |
| I²C | Yes, SCL | SCL, SDA, pull-ups in standard modes | 7-bit or 10-bit address sequences | Shared, bidirectional data line; transfer direction is selected per transaction | ACK/NACK and arbitration rules; no general-purpose CRC in baseline transfers |
| RS-485 | Depends on protocol carried; UART-style links are commonly asynchronous | Differential pair for two-wire bus; four-wire variants exist | Not defined by the electrical standard; higher-level protocol decides | Half- or full-duplex wiring | Electrical interface only; framing and error checks come from the carried protocol |
| CAN | Timing is embedded in the bus signaling | CAN_H, CAN_L through a suitable transceiver | Message identifier and acceptance filtering | Multi-node, shared bus | CRC, ACK slot, bit monitoring, frame checks, bit stuffing, and fault confinement in Classical CAN |
| USB | No separate clock pin; timing is encoded | Version-dependent data pairs plus power/ground as applicable | Host assigns device addresses during enumeration | Host schedules bus transactions | Link/protocol checks and retries depend on transfer type and USB version |

“Common signal set” describes typical systems, not every variant. Interface speeds, node counts, and distance depend on the exact device, transceiver, cable, topology, and standard revision.

## Choosing a protocol

| Requirement | Candidate to investigate | Qualification |
|---|---|---|
| Simple console between nearby MCU and module | UART | Confirm both ends' logic voltage, framing, and baud error |
| Several nearby low-rate sensors with few wires | I²C | Address conflicts, pull-ups, capacitance, device mode support |
| Fast local link to display, flash, or converter | SPI | Pin count, clock mode, chip-select behavior, target timing |
| Robust serial link over a longer/noisier cable | RS-485 plus an agreed framing/protocol | Transceiver, topology, termination, biasing, bus access, and rate/length trade-off |
| Multi-node real-time control network | CAN | Node transceivers, termination, bit timing, message design, and Classical CAN/FD compatibility |
| Standard host connection to a PC or peripheral | USB | Host/device role, connector, cable, version, class, and power needs |
| Networked telemetry or services | IP link plus an application protocol | Security, provisioning, coverage, power, and message delivery semantics |

No row gives a universal distance or throughput. Validate the requirements against the exact devices and wiring.

## Image credits

- `UART_Frame_wikimedia.svg` — “UART Frame,” AmenophisIII, [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:UART_Frame.svg), CC0 1.0.
- `SPI_timing_diagram_wikimedia.svg` — “SPI timing diagram,” Cburnett, [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:SPI_timing_diagram.svg), CC BY-SA 3.0 or GFDL 1.2+.
- `I2C_data_transfer_wikimedia.svg` — “I2C data transfer,” Marcin Floryan, [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:I2C_data_transfer.svg), public domain.

## Related notes

- [[Communication Fundamentals]]
- [[MCU Peripherals]]
- [[Data Movement and Event Handling]]
- [[I2C]]
