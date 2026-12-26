---
title: "LPC2148 - SPI EEPROM"
type: project
tags: [embedded, lpc2148, spi, eeprom, 25aa010a, lcd]
board: "LPC2148"
source: "Embedded/LPC/SPI"
status: done
created: 2026-11-03
difficulty: intermediate
date: 2026-11-05
cssclasses: [lab-note, project-note]
---

# LPC2148 - SPI EEPROM

> [!abstract] Summary
> SPI0 master code that writes letters into a 25AA010A EEPROM one byte at a time and reads them back to the LCD, plus a second chip select on P0.8 for a second EEPROM.
> It teaches the SPI0 registers, chip select by GPIO, and the 25xx EEPROM commands WREN, WRITE and READ.

## Hardware and wiring

| Signal                  | Pin         | Notes                                      |
| ----------------------- | ----------- | ------------------------------------------ |
| SCK0                    | P0.4        | `PINSEL0` bits 9:8 = 01                    |
| MISO0                   | P0.5        | `PINSEL0` bits 11:10 = 01                  |
| MOSI0                   | P0.6        | `PINSEL0` bits 13:12 = 01                  |
| CS for EEPROM 1 (`SS`)  | P0.7        | GPIO output. `PINSEL0` bits 15:14 stay 00. |
| CS for EEPROM 2 (`SS1`) | P0.8        | GPIO output, used in `Multislave_write`    |
| LCD                     | P1.16-P1.25 | version 2 from [[LPC2148 - LCD]]           |

CS (chip select) is active low: the EEPROM listens only while its CS pin is low.

The Proteus design `SPI/Multislave_write/multi.pdsprj` has two 25AA010A EEPROMs (U2 and U3). A 25AA010A holds 128 bytes, has a 16-byte page and needs one address byte. `SPI/Transmite 1 lett` and `SPI/REC` have no Proteus file, but their code also sends one address byte, which fits this part.

The `#define SS (1<<7) // P0.7 = SSEL0` comment names the SSEL0 function, but P0.7 stays a GPIO. That is what the code needs, because it drives CS by hand.

## SPI0 setup

| Write | Meaning |
|---|---|
| `0x00001500` OR-ed into `PINSEL0` | P0.4 = SCK0, P0.5 = MISO0, P0.6 = MOSI0 |
| `SS` bit set in `IODIR0` and `IOSET0` | CS pin is an output and starts high (no chip selected) |
| `S0SPCR = 0X20` | bit 5 MSTR = 1: master. CPOL = 0 and CPHA = 0: SPI mode 0. LSBF = 0: MSB first. 8 bits per transfer. |
| `S0SPCCR = 0X3C` (60) | SCK = PCLK / 60 = 60 MHz / 60 = 1 MHz. The value must be even and at least 8. |
| `S0SPDR` | a write starts a transfer. A read gives the byte that came in on MISO during that transfer. |
| `S0SPSR` bit 7 (SPIF) | 1 = the transfer is done |

SPIF clears when the code reads `S0SPSR` and then accesses `S0SPDR`. The wait loop reads `S0SPSR`, and the next write to `S0SPDR` clears the flag.

| Command byte | Name | What follows |
|---|---|---|
| 0x06 | WREN (write enable) | nothing. CS must go high afterwards to set the write-enable latch. |
| 0x02 | WRITE | one address byte, then the data byte |
| 0x03 | READ | one address byte, then a dummy byte that clocks the data out |
| 0x05 | RDSR (read status) | not used in my code. Bit 0 = write in progress. |

```mermaid
sequenceDiagram
    participant M as LPC2148
    participant E as 25AA010A
    Note over M,E: CS low
    M->>E: 0x06 WREN
    Note over M,E: CS high, write-enable latch set
    Note over M,E: CS low
    M->>E: 0x02 WRITE
    M->>E: address
    M->>E: data byte
    Note over M,E: CS high, internal write up to 5 ms
    Note over M,E: CS low
    M->>E: 0x03 READ
    M->>E: address
    M->>E: 0x00 dummy byte
    E-->>M: data byte on MISO
    Note over M,E: CS high
```

## Transmite 1 lett: write "sethu"

`Embedded/LPC/SPI/Transmite 1 lett/main.c` (`pll_init()`, `ms()` and the LCD functions are not shown, and `main()` does not use the LCD):

```c
#include <lpc214x.h>
#define SCK   (1<<4)    // P0.4 = SCK0
#define MISO  (1<<5)    // P0.5 = MISO0
#define MOSI  (1<<6)    // P0.6 = MOSI0
#define SS    (1<<7)    // P0.7 = SSEL0
// ... (lines 6-79 not shown)
void init_spi(){
    PINSEL0 |=0x00001500;
    IODIR0 |= SS;
    IOSET0 = SS;
    S0SPCR=0X20;
    S0SPCCR=0X3C;
}
void spi_write(char data,char addr){
    IOSET0=SS;
    ms(10);
    IOCLR0=SS;
    S0SPDR=0X06;
    while((S0SPSR&0x80)==0);
    IOSET0=SS;
    ms(10);
    IOCLR0=SS;
    S0SPDR=0X02; ///WRITE ENABLE
    while((S0SPSR&0x80)==0);
    // S0SPDR=0X0;
    // while((S0SPSR&0x80)==0);
    S0SPDR=addr;
    while((S0SPSR&0x80)==0);
    S0SPDR =data;                // send one letter
    while(!(S0SPSR & (1<<7)));   // wait
    IOSET0 = SS;
}
int main()
{
    int i;
    char data[10]="sethu";
    pll_init();
    init_spi();
    for(i=0;data[i]!='\0';i++){
    spi_write(data[i],i);
    ms(5);
        }
    while(1);
}
```

**How it works**

1. `init_spi()` selects the SPI pins, makes P0.7 an output and drives it high, sets master mode 0 and a 1 MHz clock.
2. `spi_write(data, addr)` first raises CS for 10 ms, then pulls it low and sends 0x06 (WREN). It waits for SPIF.
3. CS goes high for 10 ms. This ends the WREN command, and the EEPROM sets its write-enable latch. Then CS goes low again.
4. It sends 0x02 (WRITE), the address and the data byte, waiting for SPIF after each one.
5. `IOSET0 = SS;` raises CS. Now the EEPROM writes the byte.
6. `main()` calls `spi_write()` for each letter of "sethu" with addresses 0 to 4, and waits `ms(5)` after each one for the write time.

## REC: read 7 bytes to the LCD

`Embedded/LPC/SPI/REC/main.c` (`main()` only. The other functions match `Transmite 1 lett`, plus the LCD code.):

```c
// ... (lines 1-112 not shown)
int main()
{
    char a[12];
    int i;
    pll_init();
    init_spi();
    lcd_init();
    for(i=0;i<=6;i++)
    {
    IOSET0=SS;
    ms(10);
    IOCLR0=SS;
    S0SPDR=0X03;
    while((S0SPSR & 0X80)==0);
    S0SPDR=0X00+i;
    while((S0SPSR & 0X80)==0);
    S0SPDR=0X00;
    while((S0SPSR  & 0X80)==0);
    a[i] =S0SPDR;
    ms(10);
    lcd_data(a[i]);
    }
    IOSET0=SS;
    while(1);
}
```

**How it works**

1. `pll_init()`, `init_spi()` and `lcd_init()`.
2. For i = 0 to 6: raise CS for 10 ms, pull it low, send 0x03 (READ) and the address i.
3. Send 0x00 as a dummy byte. During this transfer the EEPROM sends the stored byte on MISO.
4. `a[i] =S0SPDR;` takes that byte. After `ms(10)`, `lcd_data(a[i]);` shows it.
5. The next loop's `IOSET0=SS;` ends each read. After the loop, CS goes high.

`spi_write()` is in this file too, but `main()` does not call it.

## Multislave_write: second chip select

`Embedded/LPC/SPI/Multislave_write/main.c` (`pll_init()`, `ms()`, the LCD functions and a commented-out `spi_read()` are not shown, commented-out code removed):

```c
#include <lpc214x.h>
#define SCK   (1<<4)    // P0.4 = SCK0
#define MISO  (1<<5)    // P0.5 = MISO0
#define MOSI  (1<<6)    // P0.6 = MOSI0
#define SS    (1<<7)    // P0.7 = SSEL0
#define SS1   (1<<8)    //P0.8 == MULTISLAVE
// ... (lines 7-76 not shown)
void init_spi(){
    PINSEL0 |=(1<<8)|(1<<10)|(1<<12);
    IODIR0 |= SS | SS1;
    IOSET0 |= SS | SS1;
    S0SPCR=0X20;
    S0SPCCR=0X3C;
}
// ... (lines 85-109 not shown)
void spi_write(char data,char addr,char slave){
    IOSET0=slave;
    ms(10);
    IOCLR0=slave;
    S0SPDR=0X06;
    while((S0SPSR&0x80)==0);
    IOSET0=slave;
    ms(10);
    IOCLR0=slave;
    S0SPDR=0X02; ///WRITE ENABLE
    while((S0SPSR&0x80)==0);
    S0SPDR=addr;
    while((S0SPSR&0x80)==0);
    S0SPDR =data;                // send one letter
    while(!(S0SPSR & (1<<7)));   // wait
    IOSET0 = slave;
}
int main()
{
    int ab;
    char data[10]="sseth";
    pll_init();
    init_spi();
    for(ab=0;data[ab]!='\0';ab++){
    spi_write(data[ab],ab,SS1);
    ms(5);
    }
    while(1);
}
```

**How it works (as written)**

1. `SS1` is `(1<<8)`, a second CS pin on P0.8. `init_spi()` makes both CS pins outputs and drives them high.
2. `spi_write(data, addr, slave)` is the same as before, but the CS pin comes in as a parameter.
3. `main()` passes `SS1` for every letter of "sseth", so it means to write addresses 0 to 4 of the second EEPROM. The first EEPROM (`SS`) is not used.

## spi w.c (unfinished)

`Embedded/LPC/SPI/spi w.c` (`main()` only):

```c
// ... (lines 1-73 not shown)
int main(void)
{
    pll_init();
    while(1);
}
```

The file has `pll_init()`, `ms()` and the LCD functions, but no SPI code yet. `main()` only calls `pll_init()` and stops. It is dated 10 Feb 2026, two days before the other SPI programs.

## Issues found

> [!bug] char slave cannot hold SS1
> `spi_write(char data,char addr,char slave)` stores the pin mask in a `char`, which has 8 bits. `SS` = `(1<<7)` = 128 fits, but `SS1` = `(1<<8)` = 256 does not: it becomes 0. Then `IOSET0=slave;` and `IOCLR0=slave;` write 0, so P0.8 never goes low. The second EEPROM is never selected and nothing is written. Use a type that holds a 32-bit pin mask:
> ```c
> void spi_write(char data,char addr,unsigned int slave){
> ```
> See [[1.2.Type Conversion and Casting]].

> [!bug] The "WRITE ENABLE" comment is on the wrong line
> 0x02 is the WRITE command. Write enable (WREN) is 0x06, sent a few lines earlier. Fixed comment:
> ```c
> S0SPDR=0X02; //WRITE (WREN 0x06 was sent before)
> ```

> [!bug] REC reads 7 bytes, but only 5 were written
> `for(i=0;i<=6;i++)` reads addresses 0 to 6. "sethu" fills 0 to 4, so the last two characters on the LCD are whatever is stored at 5 and 6. Read only what was written:
> ```c
> for(i=0;i<5;i++)
> ```

> [!bug] spi w.c has no SPI code yet (unfinished)
> It is a starting template. `Transmite 1 lett` and `REC` contain the SPI code it was meant to hold.

> [!warning] One address byte works only for small parts
> The 25AA010A takes one address byte. A bigger 25xx EEPROM, such as the 25AA640, takes two. The commented-out `S0SPDR=0X0;` lines in `spi_write()` would be the high address byte for such a part.

> [!tip] Poll readiness with a timeout
> The code waits a fixed `ms(5)` after each write and keeps CS high for 10 ms before each command. For a part that provides a write-in-progress status bit, status polling can avoid unnecessary delay; use the part's data sheet and include a timeout and error path. The 16-byte page may allow all five letters in one page-write command if the address, page boundary, write-enable sequence, and part limits are handled correctly.

## What I learned

- I learned the SPI0 master setup on the LPC2148: `PINSEL0` for SCK, MISO and MOSI, `S0SPCR` for master mode 0, and `S0SPCCR` for the clock.
- I learned that SPI sends and receives at the same time, so a read needs a dummy byte.
- I learned the 25xx EEPROM commands WREN (0x06), WRITE (0x02) and READ (0x03), and that WREN needs its own CS cycle.
- I learned to use a GPIO pin as chip select, so one more pin adds one more slave.
- I learned that a `char` parameter cannot hold a pin mask like `(1<<8)`.

## Same idea on other boards

- [[PIC - SPI EEPROM]]
- [[STM32 - SPI (EEPROM, MAX7219, Board-to-Board)]]

## Key Takeaways

- It teaches the SPI0 registers, chip select by GPIO, and the 25xx EEPROM commands WREN, WRITE and READ.

> [!question] Self-test
> 1. Explain **REC: read 7 bytes to the LCD** in your own words.
> 2. What goes wrong on an MCU when **Multislave_write: second chip select** is handled carelessly?
> 3. Give one embedded example of **spi w.c (unfinished)**.
> 4. How would you test **Issues found** on the bench?

## Related

- [[LPC2148 - Overview]], [[LPC2148 - I2C EEPROM]], [[LPC2148 - LCD]]
- [[SPI]], [[Flash, SRAM and EEPROM]], [[Writing a Peripheral Driver]]
- [[1.2.Type Conversion and Casting]], [[1.1.Data Types and Fixed-Width Integers]], [[Bitwise Operations]]
