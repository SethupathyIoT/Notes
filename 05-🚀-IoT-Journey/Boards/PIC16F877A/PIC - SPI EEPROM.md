---
title: "PIC - SPI EEPROM"
type: project
tags: [embedded, pic, pic16f877a, spi, mssp, eeprom, 25cxx, sspcon, sspstat, chip-select]
board: "PIC16F877A"
source: "Embedded/PIC/COMMUNICATION/SPI"
status: done
created: 2026-11-03
difficulty: intermediate
date: 2026-11-05
cssclasses: [lab-note, project-note]
---

# PIC - SPI EEPROM

> [!abstract] Summary
> The MSSP block in SPI **master** mode, talking to a 25xx serial EEPROM. Three commands only: write enable (0x06), write (0x02) and read (0x03), with a 16-bit address in two bytes.
> The bus is square and simple; the mistakes are in chip select and in the string loop.

## Hardware and wiring

![[Attachments/spi_bus.svg]]

| Signal | PIC pin | Direction | Notes |
|---|---|---|---|
| SCK | RC3 / SCK | out | from the MSSP, not a GPIO bit-bang |
| SDO | RC5 / SDO | out | master out, slave in |
| SDI | RC4 / SDI | in | master in, slave out |
| CS | RB0 | out | **software**, one per slave |
| VDD, VSS | 5 V, GND | - | plus a 100 nF at the chip |

| Command | Byte | What follows |
|---|---|---|
| Write enable | 0x06 | WREN sets the write-enable latch when CS rises after the command |
| Write | 0x02 | address high, address low, then data bytes |
| Read | 0x03 | address high, address low, then reads, with a dummy 0x00 written per byte |

`SSPCON = 0x20` is `0010 0000`:

| Bits | Value | Meaning |
|---|---|---|
| `WCOL` 7 | 0 | no write collision |
| `SSPOV` 6 | 0 | no receive overflow |
| `SSPEN` 5 | 1 | MSSP on, the pins are SCK/SDO/SDI |
| `CKP` 4 | 0 | clock idles low (`CPOL=0`) |
| `SSPM3:SSPM0` 3-0 | `0000` | SPI master, `Fosc / 4` |

`Fosc / 4` at 20 MHz is a 5 MHz clock. The 25xx data sheets allow up to 10-20 MHz at 5 V, so that is inside the limit for most parts.

**How it works**, in plain words:

1. For SPI mode 0, use `CKP = 0` (clock idle low) and `CKE = 1` (data changes on the active-to-idle edge); with `SMP = 0`, input is sampled in the middle of the output time. On the PIC16F877A this corresponds to `SSPSTAT = 0x40` and `CKP = 0`. Check the timing diagram for the selected EEPROM.
2. Writing `SSPBUF` shifts 8 bits out and stages 8 bits in. The received byte appears in `SSPBUF` when `SSPIF` sets.
3. `SSPIF` is the transfer flag and must be cleared in software. Reading `SSPBUF` clears the receive-buffer-full (`BF`) indication, not `SSPIF`.
4. `CS` is **not** part of the MSSP. Any GPIO does, and the code drives it. That is the usual choice because a slave needs CS low for the whole transaction, not just the 8 bits.
5. The write only reaches the memory cell when CS goes **high** after the last byte. The EEPROM latches the byte on that rising edge.

## `SPIWRITE.C` - the standalone program

`Embedded/PIC/COMMUNICATION/SPI/SPI WRITE/SPIWRITE.C`

```c
#include <pic.h>
#define _XTAL_FREQ 20000000
__CONFIG(0X3F3A);
#define CS RB0
#define CLK RB3
#define SDI RB4
#define SDO RB5

void main()
{
    //char s[]="HELLO WORLD";
    TRISB0=0; // Set PORTB0 as output
    TRISC3=0;
    TRISC4=1;

    SSPSTAT=0X40; /* mode 0: SMP=0, CKE=1 */
    SSPCON=0X20;
    CS=1; // Deselect slave
    __delay_ms(10);
    CS=0; // Select slave
    SSPBUF=0X06;
    while(SSPIF==0);
    SSPIF=0;
    CS=1;
    CS=0;
    SSPBUF=0X02;
    while(SSPIF==0);
    SSPIF=0;
    SSBUF='S';
    while(SSPIF==0);
    SSPIF=0;
    CS=1;
    while(1);
}
```

**How it works**

1. `TRISB0 = 0` makes RB0 an output, the CS line accessed by name (`RB0` bit). `TRISC3 = 0` makes SCK an output, `TRISC4 = 1` leaves SDI an input. SDO is RC5 and is left alone, so the pin keeps its reset state, which is an **input** on this chip. The MSSP cannot drive SDO out until `TRISC5 = 0`.
2. `CS = 1` before the first byte is the "bus idle" level. The EEPROM ignores SCK while CS is high.
3. `CS = 0`, `SSPBUF = 0x06`, wait `SSPIF`. The write-enable latch is now set.
4. `CS = 1; CS = 0;` starts a **second** transaction. `0x02` is the write command. But the code sends no address bytes: it sends `'S'` next, and the EEPROM takes `'S'` as the **address high byte** and then waits for a low byte that never comes in this program. Nothing is stored.
5. `SSBUF = 'S';` is a misspelling. The register is `SSPBUF`. `SSBUF` does not exist, so the compile stops here (or, in an older compiler with a "suggest nearest name" mode, it may point at `SSPBUF`; do not rely on that).

> [!bug] `SSBUF` is not a register
> Every other line in the file writes `SSPBUF`. This one writes `SSBUF`, one letter short. Nothing else in the file declares `SSBUF`, so the build fails with "undefined identifier".
> It is also the **only** data byte of the program, so even with the letter fixed nothing would be stored: a write needs the two address bytes as well.

> [!bug] `TRISC5` is never set to output
> The MSSP drives SDO on RC5 only when the pin is configured as an output (or as a peripheral pin in `TRIS = 0`). Reset makes every `TRIS` bit 1 = input. The file sets C3 and C4 and forgets C5, so on real silicon the SDO line stays high-impedance and the slave sees nothing on its SI pin. In Proteus this often still "works", because the model is not as strict about TRIS as the silicon. That is a classic simulator-only pass.
> Fix: `TRISC5 = 0;` next to `TRISC3 = 0;`.

> [!bug] `#define CLK RB3` and friends are dead and wrong
> `CLK`, `SDI`, `SDO` are defined as RB3, RB4, RB5 and never used; the code uses `TRISC3`/`TRISC4` and `SSPBUF`. On the PIC16F877A, SPI is on **RC3/RC4/RC5**, not RB3/RB4/RB5. If someone later swaps the code to bit-banging and trusts the defines, it drives the wrong pins, and RB3 is also the LVP programming pin.
> Fix: delete the three defines, or define them as `RC3`, `RC4`, `RC5` for a bit-bang version and keep one version.

## `SPIWRITE.X/CODE.c` - the string version

`Embedded/PIC/COMMUNICATION/SPI/SPI WRITE/SPIWRITE.X/CODE.c`

```c
    char s[]="HELLO WORLD";
    TRISB0=0; // Set PORTB0 as output
    TRISC3=0; //
    TRISC4=1; //
    TRISC5=0;

    SSPSTAT=0X40; /* mode 0: SMP=0, CKE=1 */
    SSPCON=0X20;

    CS=1; // Deselect slave
    __delay_ms(10);
    CS=0; // Select slave

    SSPBUF=0X06;
    while(SSPIF==0);
    SSPIF=0;

    CS=1;
    CS=0;

    SSPBUF=0X02;    //slave add
    while(SSPIF==0);
    SSPIF=0;

        SSPBUF=0X00;  //high
    while(SSPIF==0);
    SSPIF=0;

            SSPBUF=0X00;  //low
    while(SSPIF==0);
    SSPIF=0;

    for(i=0;s[i]!='/0';i++)
    {
    SSPBUF=s[i];    //single data
    while(SSPIF==0);
    SSPIF=0;
    }

    CS=1;         //stop
    while(1);
```

> [!bug] `'/0'` is two characters, not one
> The terminator is `'\0'`, one character, value 0. `'/0'` is a **multi-character constant**: the compiler packs `'/'` (0x2F) and `'0'` (0x30) into an `int`, and in practice the value comes out 0x2F30 or 0x302F depending on the order. It is not 0.
> The test `s[i] != '/0'` is therefore always true for every real character, so the loop runs past the `'\0'` and off the end of the array into whatever follows in RAM. A string of 11 letters plus the terminator becomes a long send of stack garbage.
> GCC warns "multi-character constant". Hi-TECH C may not warn at all. Fix: `'\0'`, or `s[i] != 0`, or `i < strlen(s)`.

## `multiletteer.X/newmain.c` - the same code twice

`newmain.c` and `newmain1.c` are byte-for-byte the same file. Both are a copy of the `CODE.c` body. Keep one: the second name looks like a different program and is not.

## What a real write looks like

<!-- own -->
```text
CS low
  send 0x06            (WREN)
CS high                                  -> write-enable latch is set
CS low
  send 0x02            (WRITE)
  send 0x00            (address high AM)
  send 0x10            (address low)
  send 'H' 'E' 'L' 'L' 'O'
CS high                                  -> the EEPROM starts its 5 ms self-timed write
wait 5 ms
CS low
  send 0x03            (READ)
  send 0x00 0x10
  send 0x00  'H' <- received in SSPBUF
```

| Point | Rule | Why |
|---|---|---|
| WREN | complete WREN with its own CS low-high cycle | the rising CS edge after WREN sets WEL; it remains set until a data-sheet reset condition |
| Address | Follow the exact part's command format | 25LC256 uses a 16-bit address; 25C020 uses an 8-bit address |
| CS timing | low before the first bit, high after the last | a CS change in the middle of a byte splits the command |
| Write time | 5 ms, by the data sheet | a read sooner returns old or 0xFF data |
| Read data | write a dummy 0x00 per byte | the clock comes from the master, so a byte must be sent to make a byte arrive |

## What I learned

- I learned that SPI is four pins and no addressing: the chip select **is** the address.
- I learned that `TRIS` must be cleared not only for the pins the code uses by name, but for every pin the peripheral drives.
- I learned that `'` plus one character is a character constant and two characters is a number.
- I learned that WREN must complete with CS rising before a separate WRITE command begins; WEL stays set until a data-sheet reset condition occurs.
- I learned that Proteus is not strict about a floating SDO pin, but the chip is.

## Same idea on other boards

- [[8051 - Overview]]
- [[LPC2148 - SPI EEPROM]]
- [[STM32 - SPI (EEPROM, MAX7219, Board-to-Board)]]
- [[Pico - UART, I2C LCD and Wi-Fi]]

## Key Takeaways

- The MSSP block in SPI **master** mode, talking to a 25xx serial EEPROM.
- Three commands only: write enable (0x06), write (0x02) and read (0x03), with a 16-bit address in two bytes.
- The bus is square and simple; the mistakes are in chip select and in the string loop.

> [!question] Self-test
> 1. Explain **`SPIWRITE.C` - the standalone program** in your own words.
> 2. What goes wrong on an MCU when **`SPIWRITE.X/CODE.c` - the string version** is handled carelessly?
> 3. Give one embedded example of **`multiletteer.X/newmain.c` - the same code twice**.
> 4. How would you test **What a real write looks like** on the bench?

## Related

- [[SPI]]
- [[Digital Electronics for Firmware]]
- [[Writing a Peripheral Driver]]
- [[PIC - Overview]], [[PIC - I2C EEPROM]], [[PIC - UART]]
- [[0.Embedded C Index]], [[00 - IoT Journey Index]], [[Same Task on Every Board]]
