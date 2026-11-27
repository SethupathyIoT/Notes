---
title: "PIC - I2C EEPROM"
type: project
tags: [embedded, pic, pic16f877a, i2c, mssp, eeprom, 24cxx, sspadd, ack, multislave, lcd]
board: "PIC16F877A"
source: "Embedded/PIC/COMMUNICATION/i2c, Embedded/PIC/COMMUNICATION/Multislave"
status: done
created: 2026-11-03
difficulty: intermediate
date: 2026-11-05
cssclasses: [lab-note, project-note]
---

# PIC - I2C EEPROM

> [!abstract] Summary
> The PIC16F877A MSSP block as an I2C **master**, talking to one or three 24xx serial EEPROMs. Start, send the address, send the two address bytes, send or read data, stop.
> The bus itself is easy. Every bug in these files is in the byte order, in the ACK at the end corrupted, or in a check that never happens.

## Hardware and wiring

![[Attachments/i2c_bus.svg]]

| Signal | PIC pin | Notes |
|---|---|---|
| SCL | RC3 | open drain; a pull-up (4.7 k to 5 V) is needed |
| SDA | RC4 | open drain; a pull-up is needed |
| EEPROM A0/A1/A2 | board | set the device address |
| EEPROM WP | ground | write protect off, usually |

| Project                                  | EEPROM address     | SCL at `SSPADD` | `Fosc` |
| ---------------------------------------- | ------------------ | --------------- | ------ |
| `i2c/EEPROM i2c/code.c`                  | 0xA0 write         | 24              | 20 MHz |
| `i2c/EEPROM i2c/read/read.c`             | 0xA1 read          | 24              | 20 MHz |
| `i2c/I2C with button/sendcode.c`         | 0xA0 write, unused | 24              | 20 MHz |
| `i2c/I2C with button/read`               | 0xA1 read          | 24              | 20 MHz |
| `i2c/I2C with button/test/test.c`        | 0xA1 read          | 24              | 20 MHz |
| `i2c/NEW I2C with button test/Transmite` | 0xA0 write         | 24              | 20 MHz |
| `i2c/NEW I2C with button test/Reciver`   | 0xA1 read          | 24              | 20 MHz |
| `Multislave`                             | 0xA0, 0xAE, 0xA8   | 49              | 20 MHz |

**How it works**, in plain words:

1. `SSPCON = 0b00101000`: bits 5-4 = `10` is the `SSPEN` bit, bit 5, with `SSPM3:SSPM0 = 1000` = I2C master mode in the low 4 bits. Set it once in `main`; it replaces the `SSPEN=1;` line, which then has nothing left to do.
2. `SSPADD` is the baud divider in **master** mode only: `SCL = Fosc / (4 x (SSPADD + 1))`. 24 gives 200 kHz at 20 MHz, 49 gives 100 kHz. In **slave** mode the same register holds the own address, and another I2C master talks to it. These files are masters, so 24 and 49 buy speed.
3. `SEN = 1` starts a START condition; the hardware runs it and sets `SSPIF` when done. `PEN = 1` is STOP. Same `SSPIF` flag (`PIR1` bit 3) for everything on the bus, so each step has `while (SSPIF==0);` then `SSPIF = 0;`.
4. `SSPBUF` is both the send and receive register. Writing it starts the 8-bit shift; after the ninth clock, `SSPCON2bits.ACKSTAT` reports the target's response (`0` = ACK, `1` = NACK). Reading `SSPBUF` returns received data and clears `BF`.
5. A 24xx EEPROM with a 16-bit address needs **three** bytes after START: control byte (0xA0 = 0x50<<1 with R/W = 0), address high, address low. Then the data.
6. `ACKDT` picks the ACK bit level for a master receive: `0` = ACK ("same byte, send more"), `1` = NACK ("last byte"). `ACKEN = 1` sends it on the next clock.

> [!warning] Two mistakes in how these files set the bus up
> `SMP` is bit 7 of `SSPSTAT`. On the PIC16F877A MSSP, `SMP = 1` disables slew-rate control for Standard-mode operation; `SMP = 0` enables it for Fast mode. Configure it for the selected bus speed and check the device data sheet.
> The pins RC3/RC4 still need `TRISC3 = 1; TRISC4 = 1;` (input) even when the MSSP drives them, because the MSSP drives the pin only to pull it low. These files leave `TRISC` at its reset value of all inputs. That is right by luck and not by a written line: add `TRISC3 = 1; TRISC4 = 1;` so the next reader sees why.

## `i2c/EEPROM i2c/code.c` - one byte to address 0x0000

`Embedded/PIC/COMMUNICATION/i2c/EEPROM i2c/code.c`

```c
void main()
{
    SSPSTAT=0X00;
    SSPCON=0b00101000;   // I2C MASTER MODE
    SSPCON2=0X00;
    SSPADD=24;
    SEN=1;          //Start condition
    while(SSPIF==0);
    SSPIF=0;
    // USE ADDRESS OF EEPROM WITH WRITE
    SSPBUF=0XA0;
    while(SSPIF==0);
    SSPIF=0;
    // IS 16BIT SLAVE USE HIGH AND LOW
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

**How it works**

1. `SEN=1` asks for a START. `SSPIF` sets when the bus is idle and SDA fell while SCL was high; the code clears the flag.
2. `SSPBUF=0xA0` sends the control byte: `1010 A2 A1 A0 0`, address 0x50 with the write bit 0.
3. Two more writes send address high and low, both 0 here. A 24C02 (2 kbit) takes only **one** address byte; a 24C256 (32 kbyte) takes **two**. If the part is 24C02, the `'f'` lands in the "address" and the second byte ends up as data, at the wrong place.
4. `SSPBUF='f'` sends the data byte.
5. `PEN=1` sends STOP.

> [!bug] No `ACKSTAT` check, and one `SSPIF` flag for five different events
> `SSPIF` is used for MSSP events including START/STOP completion and byte transfer. The code clears it and moves on without checking the operation result, and it never reads `ACKSTAT` (bit 6 of `SSPCON2`), which reports whether the target acknowledged a transmitted byte.
> If the EEPROM is missing, addressed incorrectly, or busy writing, the code does not report that failure. Check `SSPCON2bits.ACKSTAT` after each address and data byte, and handle NACK with a bounded retry or an error return.

> [!bug] The write cycle is not waited for
> After STOP the EEPROM starts its internal write, 5 ms for a 24C01/24C02 in the datasheet table. Until it finishes the chip **does not answer** any address. This file writes once and then sits in `while(1);`, so the delay does not matter here. If a second byte follows at once, the EEPROM ACKs nothing and the byte is lost. Two fixes: `__delay_ms(10)` after the STOP, or poll `SEN; SSPBUF=0xA0;` until `ACKSTAT==0`.

## `i2c/EEPROM i2c/read/read.c` - unfinished

`Embedded/PIC/COMMUNICATION/i2c/EEPROM i2c/read/read.c`

This file has the master setup, an `#include` for an LCD, and lcd helper definitions, but no read sequence. The `main` function ends with no START, no 0xA1 and no `RCEN`. It is unfinished, not wrong: the folder name promises a read and the code only prepares them.

> [!note] What a random read needs
> Random read takes two phases and two STARTs:
> ```text
> 1. START, 0xA0 (write), addrH, addrL            dummy write: sets the internal address
> 2. START (repeated), 0xA1 (read)
> 3. read one byte, master sends NACK (ACKDT=1)  "no more"
> 4. STOP
> ```
> Sending 0xA0 in phase 2 tells the EEPROM this is a write, not a read, so it sends nothing back.

## `i2c/I2C with button/sendcode.c` - the `write()` that writes the address

`Embedded/PIC/COMMUNICATION/i2c/I2C with button/sendcode.c`

The file has good helpers, `start()` and `stop()`, then:

```c
void write(unsigned char data)
{
    SSPBUF=0XA0;
    while(SSPIF==0);
    SSPIF=0;
}
```

> [!bug] `write()` ignores its argument
> `data` is never used. Every call sends **0xA0**, the control byte, again. The `clear()` function therefore sends 0xA0, 0xA0, 0xA0, and the string loop `write(a[i])` sends 0xA0 eleven times. The EEPROM sees one address byte followed by ten more "start of a new transfer to 0x50" bytes: that is garbage out.
> Fix: `SSPBUF = data;`.
>
> Then the second bug: the `if(S2==0)` branch sends `write(a[i])` where the comment says `b[i]` (the SETHUPATHY string). `i < 5` on the first string and the second loop runs to `'\0'` of `a`, so the shorter one stops it.
> The `write()` helper is a good idea. It just needs the argument to reach `SSPBUF`.

> [!note] Wait for the selected MSSP operation to finish
> `PEN` is cleared by hardware when the STOP sequence completes, and the data sheet also specifies the MSSP interrupt flag behavior for the STOP event. Either poll the operation bit or use the documented interrupt flag consistently, clearing stale flags and adding a timeout. Do not assume a stale `SSPIF` proves a newly started operation has completed.

## `i2c/I2C with button/read/read.c` and `test/test.c` - read ten bytes, ACK each

`Embedded/PIC/COMMUNICATION/i2c/I2C with button/read/read.c`

```c
    SEN = 1;              // Start
    while(SSPIF == 0);
    SSPIF = 0;

    SSPBUF = 0xA1;        // EEPROM Read Address
    while(SSPIF == 0);
    SSPIF = 0;

    for(i = 0; i < 10; i++)
    {
        RCEN = 1;             // Enable Receive
        while(SSPIF == 0);
        SSPIF = 0;

        c = SSPBUF;           // Read received byte

        lcd(c, 1);            // Display on LCD

        ACKEN = 1;
        while(SSPIF == 0);
        SSPIF = 0;
    }
```

**How it works**

1. START, then 0xA1 (read). No address was sent first, so this is a **current address read**: the EEPROM sends the bytes from wherever its internal pointer last was, and the pointer then moves on by one per byte. That is why the loop can read ten bytes in a row without sending an address each time.
2. `RCEN = 1` receives one byte into `SSPBUF` and sets `SSPIF`.
3. `ACKEN = 1` sends the master ACK, which tells the EEPROM "send the next byte". The EEPROM auto-increments its address.

> [!bug] The master ACKs the final byte
> A master receiver should send ACK after bytes it wants to continue reading and NACK after the final byte, then issue STOP. This loop ACKs all ten bytes. Change the final response to NACK with `ACKDT = 1` before setting `ACKEN`; this clearly terminates the read. Do not describe STOP after ACK as an electrical short or claim the EEPROM necessarily misbehaves.

> [!bug] The first byte has no read started properly
> `SEN=1` and `RCEN=1` are both master actions in `SSPCON2`. `SEN` is sampled once per I2C event, so the START and the first read cannot be issued on the same cycle. Each step needs its own wait on `SSPIF`. This works here because the loop is slow, but the pattern is wrong.

## `i2c/I2C with button/test/test.c` - ACKDT before ACKEN

The test copy sets `ACKDT` **before** `ACKEN`, so each ACK carries the previous byte's decision. It is closer, but it still ACKs every byte. The correct order is `ACKDT = ...; ACKEN = 1; while(SSPIF==0); SSPIF = 0;`.

## `i2c/NEW I2C with button test` - one START/STOP pair per byte

`Transmite/trasmite.X/main.c` and `Reciver/reciver.X/rec.c`

Transmitter: two strings `"HELLO        "` and `"SETHUPATHY"`, both with **fixed length** and no terminator. RD0 is checked with an `if`, RD1 with a second `if`; the `while(1)` around them is commented out, so the program runs once. `while (S1 == 0);` waits for the button to be released only inside the branch that was taken; the other branch returns at once.

Receiver:

```c
    for(i=0;i<10;i++)
    {
    SEN=1;          //Start condition
    while(SSPIF==0);
    SSPIF=0;

    SSPBUF=0XA1;
    while(SSPIF==0);
    SSPIF=0;

    RCEN=1;
    while(SSPIF==0);
    SSPIF=0;

     c[i]=SSPBUF;

    ACKDT=1;
    ACKEN=1;
    while(SSPIF==0);
    SSPIF=0;

    PEN=1;          //STOP CONDITION
    while(SSPIF==0);
    SSPIF=0;
}
```

> [!note] This code reads one byte per transaction
> `ACKDT = 1` sends NACK after the single byte in that transaction, which is the correct way to end that one-byte read. The next loop iteration starts another current-address read; the EEPROM's address pointer advances between reads. This is less efficient than a burst read, but NACK followed by STOP does not make the next transaction fail.
> The code still needs NACK checks after the address byte and bounded waits/timeouts so a missing or busy device cannot hang the program. Poll `ACKEN`/`PEN` or the documented completion flag consistently, clearing stale flags first.

## `COMMUNICATION/Multislave/Mltislave.X/main.c` - three EEPROMs, one bad nesting

1. `TRISB = 0x07` makes RB0-RB2 inputs; `PORTB = 0x00` does not enable their pull-ups. `RBPU` is bit 7 of `OPTION_REG`, not PORTB; after reset it is 1, which disables PORTB weak pull-ups. The buttons read low when pressed only if a pull-up is enabled or an external pull-up is fitted. Confirm this in the schematic.
2. `SSPADD = 49` gives 100 kHz at 20 MHz.
3. Devices: 0xA0 = 0x50, 0xAE = 0x57, 0xA8 = 0x54. That is a 24C-series A2/A1/A0 pin setting, three chips with 0x50, 0x54 and 0x57.

> [!bug] S2 and S3 sit inside `if (S1 == 0)`
> Read carefully:
> ```c
> if (S1 == 0) {
>     ... write 's' to 0xA0 ... while (S1 == 0);
>
>     if (S2 == 0) { ... 0xAE ... }
>     if (S3 == 0) { ... 0xA8 ... }
> }
> ```
> The S2 and S3 blocks are **nested inside the S1 block**, and the wait loop `while (S1 == 0);` runs before them. Pressing button 1 alone holds the program there until button 1 is released, and pressing S2 or S3 alone does nothing at all.
> Fix: close the S1 block before the `while (S1 == 0);` wait, and put the two `if` blocks at the same level as the first.

> [!bug] `0X0011000` is a valid hexadecimal literal with the wrong value for `SSPSTAT`
> This is hexadecimal, not binary: its value is `0x11000` (69,632). Assigning it to the 8-bit `SSPSTAT` register leaves `0x00` after truncation, so the requested settings are not applied. The intended bit pattern cannot be inferred safely; set the required fields explicitly from the PIC16F877A data sheet.
> It is followed by `while(SSPIF==0);` with **no `SSPIF=0`**, so the loop depends on the last cleared flag. If SSPIF is 1 at this point the loop returns at once, and if 0 the program waits for ever. A wait with no condition is a lock-up.

> [!tip] `I2C_Reset()` does not reset the bus
> The function name promises a bus recovery (clock SCL nine times and send a STOP), which is what an I2C master does when a slave holds SDA low. The body only re-writes the SSP registers. Write down what the function does, or write the real recovery.

## What I learned

- I learned that `SSPADD` is the divider as a **master** and own address as a **slave**.
- I learned that `SSPIF` is one flag for five events, and the code must check `ACKSTAT` to know whether anyone answered.
- I learned that the last read byte must be NACKed with `ACKDT = 1`, not ACKed.
- I learned that a 16-bit-address EEPROM needs three bytes before the data, and a 2 kbit one needs one.
- I learned that the EEPROM stays deaf for about 5 ms after a STOP.
- I learned that `SSPSTAT = 0x0011000;` is a hex literal, not a binary one.

## Same idea on other boards

- [[8051 - LCD and Keypad Calculator]]
- [[LPC2148 - I2C EEPROM]]
- [[STM32 - I2C (EEPROM and LCD)]]
- [[Pico - UART, I2C LCD and Wi-Fi]]

## Key Takeaways

- The PIC16F877A MSSP block as an I2C **master**, talking to one or three 24xx serial EEPROMs.
- Start, send the address, send the two address bytes, send or read data, stop.
- Every bug in these files is in the byte order, in the ACK at the end corrupted, or in a check that never happens.

> [!question] Self-test
> 1. Explain **`i2c/EEPROM i2c/code.c` - one byte to address 0x0000** in your own words.
> 2. What goes wrong on an MCU when **`i2c/EEPROM i2c/read/read.c` - unfinished** is handled carelessly?
> 3. Give one embedded example of **`i2c/I2C with button/sendcode.c` - the `write()` that writes the address**.
> 4. How would you test **`i2c/I2C with button/read/read.c` and `test/test.c` - read ten bytes, ACK each** on the bench?

## Related

- [[I2C]]
- [[Interfacing Sensors and Displays]]
- [[Writing a Peripheral Driver]]
- [[PIC - Overview]], [[PIC - UART]], [[PIC - ADC and Internal EEPROM]]
- [[0.Embedded C Index]], [[00 - IoT Journey Index]], [[Same Task on Every Board]]
