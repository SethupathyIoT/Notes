---
title: "I2C"
type: concept
tags: [embedded, protocol, i2c, two-wire, eeprom, pic16f877a, lpc2148, addressing, ack]
status: evergreen
created: 2026-11-04
difficulty: intermediate
date: 2026-11-05
---

# I2C

> [!abstract] Summary
> I2C (Inter-Integrated Circuit) is a two-wire bus: one clock line (SCL) and one data line (SDA). Multiple compatible, addressed devices can share a bus; the practical number is limited by address availability and electrical loading. A controller starts a transfer, addresses a target, and the target can acknowledge. This note covers the wire rules, 7-bit address bytes, and the controller code I wrote on the PIC and LPC2148.

> [!info] Terms
> **Controller/target** - current I²C terms for the devices that initiate a transfer and respond to an address (older documents say master/slave). **ACK** - receiver pulls SDA low on the ninth clock. **NACK** - receiver leaves SDA high; this commonly terminates a read, but can also report that a target did not accept a byte. **Open drain** - a pin can pull low or release the line; a pull-up creates the high level.

## The wire rules

Bus drivers use open-drain/open-collector outputs. A device pulls a line low by switching a transistor on, and releases it by switching off. Pull-ups create the high level; 4.7 kΩ is a common starting value on some short, low-capacitance buses, not a universal choice.

- Compatible open-drain devices can pull low at the same time without directly shorting two push-pull outputs; the bus reads low.
- Calculate the effective pull-up resistance, including pull-ups fitted to breakout boards: `R_eff = 1 / (1/R₁ + 1/R₂ + …)`. Parallel pull-ups combine to a lower resistance than any single pull-up.
- During ordinary data bits, SDA changes while SCL is low and remains stable while SCL is high.
- A **start** is an SDA high-to-low transition while SCL is high. A **stop** is an SDA low-to-high transition while SCL is high.
- A repeated start is a start condition without a stop before it. The bus stays busy and the transfer changes direction.

![[Attachments/i2c_bus.svg|1104]]

| Speed mode | Clock | Who uses it |
|---|---|---|
| Standard | up to 100 kHz | 24Cxx EEPROMs, most sensors |
| Fast | up to 400 kHz | newer sensors, some EEPROMs |
| Fast-plus | up to 1 MHz | only when all devices and the electrical design support it |

Bus capacitance and pull-up resistance set rise time. Fast-mode I²C specifies up to 400 pF and a maximum rise time; whether a particular resistor value works depends on bus capacitance, supply voltage, and the devices' sink-current limits. Adding devices and cable adds capacitance.

## The address byte

For a 7-bit addressed transfer, the first byte after a start carries the 7-bit target address in bits 7:1 and the direction bit in bit 0 (`0` for write, `1` for read). Ten-bit addressing uses a different sequence.

| Address byte | Address | Direction |
|---|---|---|
| `0xA0` | `0x50` | write |
| `0xA1` | `0x50` | read |
| `0xD0` | `0x68` | write (DS1307 clock) |

`0x50` is a common 7-bit address for 24Cxx EEPROMs, not a universal address for every density. On a 24C02, address pins A2:A0 select the low address bits; the address is `0x50` when all three are tied low. Larger densities may use fewer address pins or internal block-address bits. Check the exact part's data sheet.

The receiver sends ACK by pulling SDA low during the ninth clock, or leaves it high for NACK. During a read, the controller normally NACKs the final byte to signal that it is done receiving; the target then releases SDA.

> [!warning] A NACK is information
> A NACK on the address byte means the addressed target did not acknowledge; common causes include a missing device, wrong address, wiring fault, or a target still completing a write. On the PIC16F877A MSSP, `ACKSTAT` is bit 6 of `SSPCON2`; `0` means ACK and `1` means NACK.

## Controller setup on the PIC16F877A

The partial teaching example below writes one byte to an EEPROM at address `0x50`. It assumes the oscillator configuration and board wiring are correct; pin direction/setup and device-specific configuration must also follow the PIC16F877A data sheet:

`Embedded/PIC/COMMUNICATION/i2c/EEPROM i2c/code.c`

```c
void main()
{
    TRISC3=1;       // SCL pin configured as input
    TRISC4=1;       // SDA pin configured as input
    SSPSTAT=0x80;   // SMP=1: slew-rate control disabled for 100 kHz mode
    SSPCON2=0x00;
    SSPADD=49;      // 100 kHz at Fosc = 20 MHz
    SSPCON=0b00101000;   // I2C MASTER MODE; enable MSSP
    SEN=1;          //Start condition
    while(SSPIF==0);
    SSPIF=0;
    // USE ADDRESS OF EEPROM WITH WRITE
    SSPBUF=0XA0;
    while(SSPIF==0);
    SSPIF=0;
    // For a 16-bit word address, send high and low bytes
    SSPBUF=0X00;   //HIGH ADDRESS
    while(SSPIF==0);
    SSPIF=0;
    SSPBUF=0X00;   //LOW ADDRESS
    while(SSPIF==0);
    SSPIF=0;
    // GIVE DATA TO WRITE
    SSPBUF='f';
    while(SSPIF==0);
    SSPIF=0;
    PEN=1;          //STOP CONDITION
    while(SSPIF==0);
    SSPIF=0;
    while(1);
}
```

Line by line:

1. `TRISC3 = 1` and `TRISC4 = 1` configure the PIC16F877A SCL and SDA pins as inputs for the MSSP I²C interface.
2. `SSPSTAT = 0x80` sets `SMP = 1`, which disables slew-rate control for Standard-mode (100 kHz) operation on this part. `SSPCON2 = 0` clears its control bits.
3. `SSPADD = 49` gives `Fosc / (4 × (49 + 1)) = 20 MHz / 200 = 100 kHz`. Verify that the selected EEPROM supports the configured bus rate.
4. `SSPCON = 0b00101000` selects `SSPM3:SSPM0 = 1000` and enables the MSSP in I²C controller mode. The example still omits oscillator configuration, timeouts, and bus-collision handling.
5. `SEN = 1` starts. `SSPIF` sets when the start is on the bus, and the `while(SSPIF==0);` poll waits for that.
6. `SSPBUF = 0XA0` sends the address plus the write bit. The hardware sends it and sets `SSPIF` again.
7. The two `SSPBUF` writes of `0X00` are the word address, high byte then low byte, for a 16-bit-address EEPROM such as the 24C256. A 24C02 has a one-byte address and would take only the low one.
8. `SSPBUF = 'f'` sends the data byte.
9. `PEN = 1` puts the stop on the bus.

> [!bug] There is no ACK check
> After each byte the code waits for `SSPIF` and clears it, then sends the next byte. `SSPIF` sets at the end of the address transfer whether the target acknowledged or not. A missing EEPROM or a wrong address therefore produces the same code path as a good one.

> [!bug] The EEPROM write cycle is not given time
> After a write, an EEPROM performs an internal write cycle. Its maximum duration is part-specific; many parts specify a few milliseconds. During that cycle it may NACK further address attempts. The stop in this example is followed by `while(1);`, so the write cycle finishes without another access. Production code should use the exact data-sheet timing or acknowledge-poll until the target responds.

> [!note] `SSPBUF` holds the byte, not the result
> `SSPBUF` is the transmit/receive buffer. In a receive operation it contains the byte received from the bus. After a write, do not treat the retained transmit value as an ACK result: check `ACKSTAT` in `SSPCON2` for the target's ACK/NACK status. `SSPIF` reports transfer events, not success by itself.

## Reading from an EEPROM

A read needs a write first, because the word address has to be set:

1. start, address byte with bit 0 = `0`, word address, repeated start
2. address byte with bit 0 = `1`
3. read `SSPBUF`, ACK each byte except the last, which gets a NACK
4. stop

On the PIC the receive is switched on with `RCEN = 1` and read after `SSPIF`; the ACK is sent with `ACKDT = 1` and `ACKEN = 1` for the last byte.

> [!warning] Disable the module before reconfiguring it
> On this PIC module, clear `SSPEN` before changing `SSPCON` or `SSPADD`, then enable it again after reconfiguration. This is specific to the PIC MSSP. A transfer direction change is handled through the I²C transaction (often using a repeated START), not by reconfiguring the peripheral. Check the exact peripheral documentation for other 8051-based MCUs and the LPC2148.

## What goes wrong on a bench

| Symptom | Cause |
|---|---|
| START fails or firmware waits indefinitely | Missing pull-ups can leave SDA/SCL without valid high levels; on PIC MSSP, inspect bus state and `BCLIF`, and use a timeout instead of waiting forever. |
| address phase gets a NACK | Wrong address, absent/unpowered target, or a target that is not ready; verify pull-ups and inspect the bus waveform. A missing pull-up often prevents a valid START rather than producing a clean address NACK. |
| SDA stays low after an interrupted transfer | If SCL is free and the target permits recovery, use the bus-clear procedure (up to nine SCL pulses, then a STOP); reset or power-cycle the target if needed. If SCL itself is held low, clock pulses cannot be generated. |
| the first byte works, then nothing | write-cycle time ignored on an EEPROM |
| a sensor reads but the next one hangs | bus capacitance or too fast a clock |
| garbled data only when the motor runs | Check return-current paths, routing, decoupling, bus edges, and grounding; choose pull-ups from capacitance and device sink limits rather than adding them blindly. |

The bus is shared, so one stuck device can stop every device. Missing pull-ups and a valid address-phase NACK are different failure modes: the former can prevent a valid START, while the latter means the receiver did not acknowledge the address byte.

## Key Takeaways

- I2C (Inter-Integrated Circuit) is a two-wire bus: one clock line (SCL) and one data line (SDA).
- Compatible devices can share the two bus lines, subject to address availability, device support, and electrical loading.
- A controller starts a transfer and sends a target address; a receiver may acknowledge each address or data byte.
- This note covers the wire rules, address bytes, and PIC/LPC2148 controller examples.

> [!question] Self-test
> 1. Explain **The wire rules** in your own words.
> 2. What goes wrong on an MCU when **The address byte** is handled carelessly?
> 3. Give one embedded example of **Controller setup on the PIC16F877A**.
> 4. How would you test **Reading from an EEPROM** on the bench?

## Related

- [[PIC - I2C EEPROM]]
- [[LPC2148 - I2C EEPROM]]
- [[Communication Protocols#SPI]] for a clocked serial alternative with separate chip-select wiring
- [[Data Movement and Event Handling]] for polling, interrupt, and DMA trade-offs

## References

- [NXP UM10204: I²C-bus specification and user manual](https://www.nxp.com/docs/en/user-guide/UM10204.pdf)
- [Microchip PIC16F87XA data sheet](https://ww1.microchip.com/downloads/en/devicedoc/39582b.pdf)
- Check the exact EEPROM datasheet for supported SCL rate, word-address length, write-cycle maximum, and address-pin behavior.
