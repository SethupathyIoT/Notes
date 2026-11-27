---
title: "LPC2148 - LCD"
type: project
tags: [embedded, lpc2148, lcd, hd44780, gpio]
board: "LPC2148"
source: "Embedded/LPC/Lcd"
status: done
created: 2026-11-03
difficulty: intermediate
date: 2026-11-05
cssclasses: [lab-note, project-note]
---

# LPC2148 - LCD

> [!abstract] Summary
> Two ways I drove a 16x2 character LCD (HD44780 type, LM016L in Proteus) in 8-bit mode. Version 1 uses port 0 and 1 s delays. Version 2 uses port 1 with a full init sequence, and I reused it in the I2C and SPI projects.
> They teach the LCD command bytes, the RS and EN pins, and how to put a byte on any group of pins with a shift.

## Hardware and wiring

| Signal | Version 1 (`Lcd/lcd.c`) | Version 2 (I2C and SPI projects) | Notes |
|---|---|---|---|
| RS | P0.0 | P1.16 | 0 = command, 1 = data (a character) |
| EN | P0.2 | P1.17 | the LCD reads the byte when EN goes from high to low |
| D0-D7 | P0.3-P0.10 (`a<<3`) | P1.18-P1.25 (`x << 18`) | 8-bit mode |
| RW | not driven | not driven | the code never reads the LCD, so RW must stay low (tied to GND) |
| P0.1 | output, always cleared | not used | inside the `0X000007FF` mask but has no job |

The Proteus design `Keypad/dia.pdsprj` has an LM016L LCD and loads `Lcd/lcd.hex`. The I2C and SPI designs also contain an LM016L.

| Command | Meaning |
|---|---|
| 0x38 | function set: 8-bit bus, 2 lines, 5x8 dots |
| 0x0E | display on, cursor on, no blinking |
| 0x01 | clear the display and move the cursor home (takes about 1.6 ms) |
| 0x06 | entry mode: move the cursor right after each character |
| 0x80 | cursor to line 1, column 0. 0x80 + n is column n. |

```mermaid
flowchart LR
    A["Put the byte on D0-D7"] --> B["RS = 0 for a command, 1 for data"]
    B --> C["EN = 1"]
    C --> D["Wait"]
    D --> E["EN = 0, LCD reads the byte"]
    E --> F["Wait"]
```

## Version 1: port 0, 1 s delays

`Embedded/LPC/Lcd/lcd.c`

```c
#include<lpc214x.h>
#include"delay.h"
void lcd(char a,int b)
{
IOCLR0=0X000007FF;
    IOSET0=(a<<3);
    if(b==1)
    {
    IOSET0=(1<<0);
    }
    else
    {
    IOCLR0=(1<<0);
    }
    IOSET0=(1<<2);
    delay(1);
    IOCLR0=(1<<2);
    delay(1);
}
int main()
{
    int i=0;
    char name[]={"sethu"};
    IODIR0=0X000007FF;
    IOCLR0=0X000007FF;
    for(i=0;i<=4;i++)
    {
        lcd(0X0E,0);
        lcd(0X80+i,0);
        lcd(name[i],1);
    }
}
```

**How it works**

1. `IODIR0=0X000007FF;` makes P0.0-P0.10 outputs (11 bits). `IOCLR0=0X000007FF;` drives them all low.
2. `lcd(a, b)` first clears all 11 pins. Then `IOSET0=(a<<3);` puts the byte on P0.3-P0.10. Shifting left by 3 moves bit 0 of `a` to bit 3, so D0 lands on P0.3 and D7 on P0.10.
3. `b == 1` sets RS high (data). `b == 0` sets RS low (command).
4. EN goes high, `delay(1)`, EN goes low, `delay(1)`. The LCD takes the byte on the falling edge of EN.
5. `main()` sends three bytes for each letter of "sethu": 0x0E (display on), 0x80 + i (cursor to column i), then the letter.

| Item | Time at PCLK = 15 MHz (what `delay.h` expects) |
|---|---|
| one `lcd()` call | 2 s (1 s with EN high, 1 s with EN low) |
| one letter (three calls) | 6 s |
| "sethu" (five letters) | 30 s |

There is no 0x38 command. After power-on, an HD44780 resets itself to 8-bit mode, 1 line, with the display off. That is why this code still works: it only uses line 1, and it sends 0x0E to turn the display on. The self-reset only works with a clean power-up, so sending the init commands is the safe way.

## Version 2: port 1 with full init

`Embedded/LPC/I2C/i2c recive 1 letter/main.c` (the LCD part only). The same functions are copied into the other I2C and SPI programs. In some of those copies, `lcd_data()` takes one `char` instead of a string.

```c
// ... (lines 1-35 not shown)
void lcd(char x,int b)
{
    IOCLR1 |= 0x03FC0000;    // clear data bits
    IOSET1 |= (x << 18);     // set data
    if(b)
        IOSET1 |= (1<<16);   // RS
    else
        IOCLR1 |= (1<<16);
    IOSET1 |= (1<<17);       // EN HIGH
    ms(2);
    IOCLR1 |= (1<<17);       // EN LOW
    ms(2);
}
void lcd_init()
{
    PINSEL2 = 0x00000000;
    IODIR1 |= 0x03FF0000;
    ms(50);        // power-up delay
    lcd(0x38,0);
    ms(5);
    lcd(0x0E,0);
    lcd(0x01,0);
    ms(5);
    lcd(0x06,0);
    lcd(0x80,0);
}
void lcd_data(char s[])
{
    unsigned int i;
    for(i = 0; s[i] != '\0'; i++)
    {
        lcd(s[i], 1);
    }
}
// ... (lines 80-114 not shown)
```

**How it works**

1. `PINSEL2 = 0x00000000;` makes the port 1 pins plain GPIO. `IODIR1 |= 0x03FF0000;` makes P1.16-P1.25 outputs (RS, EN and D0-D7).
2. `ms(50);` waits for the LCD to power up.
3. It sends 0x38, 0x0E, 0x01, 0x06 and 0x80, with an extra 5 ms after 0x38 and after 0x01 (clear needs time).
4. `lcd(x, b)` clears the data pins (0x03FC0000 is P1.18-P1.25), puts `x` on them with `x << 18`, sets RS, and pulses EN with 2 ms on each side. One byte takes about 4 ms.
5. `lcd_data(s)` sends each character until it finds `'\0'`.

**Why version 2 is better**

- It sends the full init sequence, so the LCD mode does not depend on the power-on reset.
- One byte takes about 4 ms instead of 2 s, because `ms(2)` uses Timer0 at PCLK = 60 MHz.
- It uses port 1, so the UART0, I2C0 and SPI0 pins on port 0 stay free. The commented-out LCD code in `I2C/transmite 1 letter/main.c` used P0.2 (RS) and P0.3 (EN), and those pins are SCL0 and SDA0 in that program.
- It clears only the data pins instead of a whole block of port 0.
- It sets the cursor once. Entry mode 0x06 moves it after each letter, so there is no need to resend 0x0E and 0x80 + i for every letter.
- `lcd_data()` prints a whole string.

A third pin layout is in `UART/main.c`: RS on P0.2, EN on P0.3, D0-D7 on P0.4-P0.11 (`x << 4`), init with only 0x0E and 0x80, and `ms(1)` on each side of the EN pulse. It keeps P0.0 and P0.1 free for UART0. See [[LPC2148 - UART]].

## Issues found

> [!bug] Version 2 uses |= on IOCLR1 and IOSET1
> `IOCLR1` is write-only. `IOCLR1 |= mask` first reads `IOCLR1`, and that read gives no useful value. If the value has extra 1 bits, those pins get cleared too. `IOSET1 |=` reads back the output latch and sets pins that are already high again. That does no harm, but it is not needed. Fixed lines in `lcd()`:
> ```c
> IOCLR1 = 0x03FC0000;    // clear data bits
> IOSET1 = (x << 18);     // set data
> if(b)
>     IOSET1 = (1<<16);   // RS
> else
>     IOCLR1 = (1<<16);
> IOSET1 = (1<<17);       // EN HIGH
> ms(2);
> IOCLR1 = (1<<17);       // EN LOW
> ms(2);
> ```

> [!bug] PINSEL2 = 0 also changes the debug pins
> `PINSEL2` also selects the debug function on P1.26-P1.31 and the trace function on P1.16-P1.25. Writing 0 to the whole register selects GPIO for both groups and can disconnect an attached debugger or trace port. NXP warns that writes to `PINSEL2` must use read-modify-write because clearing bits 2 or 3 can disrupt debug or trace operation. To select GPIO for only P1.16-P1.25 while preserving the other fields ([UM10139](https://www.nxp.com/docs/en/user-guide/UM10139.pdf)):
> ```c
> PINSEL2 &= ~(1<<3);
> ```

> [!bug] Version 1 is very slow
> Each byte takes 2 s because `delay(1)` is a full second. An HD44780 needs an EN pulse shorter than 1 µs, about 40 µs for most commands, and about 1.6 ms for clear (0x01). Use short delays, like `ms(2)` in version 2.

> [!bug] Version 1 has no init and no while(1)
> It relies on the LCD's power-on reset (no 0x38, no 0x01), and `main()` returns after the last letter. Use the version 2 `lcd_init()` and end `main()` with `while(1);`.

> [!tip] One driver file instead of copies
> The same version 2 functions are pasted into nine programs (five in `I2C`, four in `SPI`). Moving them into `lcd.c` and `lcd.h` means one fix updates every project. See [[Header Files and Modular Code]] and [[Writing a Peripheral Driver]].

## What I learned

- I learned the HD44780 command bytes 0x38, 0x0E, 0x01, 0x06 and 0x80, and what each one does.
- I learned that RS chooses command or data, and the falling edge of EN makes the LCD read the byte.
- I learned to place an 8-bit value on any group of pins with a shift, like `a<<3` or `x << 18`.
- I learned to move the LCD to port 1 so it does not block the UART, I2C and SPI pins on port 0.
- I learned that long delays inside a driver make the whole program slow.

## Same idea on other boards

- [[8051 - LCD and Keypad Calculator]]
- [[PIC - LCD and Keypad Calculator]]
- [[STM32 - Bare-Metal GPIO]] (16x2 parallel LCD)
- [[STM32 - I2C (EEPROM and LCD)]]
- [[Pico - UART, I2C LCD and Wi-Fi]]

## Key Takeaways

- Two ways I drove a 16x2 character LCD (HD44780 type, LM016L in Proteus) in 8-bit mode.
- Version 1 uses port 0 and 1 s delays.
- Version 2 uses port 1 with a full init sequence, and I reused it in the I2C and SPI projects.
- They teach the LCD command bytes, the RS and EN pins, and how to put a byte on any group of pins with a shift.

> [!question] Self-test
> 1. Explain **Hardware and wiring** in your own words.
> 2. What goes wrong on an MCU when **Version 1: port 0, 1 s delays** is handled carelessly?
> 3. Give one embedded example of **Version 2: port 1 with full init**.
> 4. How would you test **Issues found** on the bench?

## Related

- [[LPC2148 - Overview]], [[LPC2148 - I2C EEPROM]], [[LPC2148 - SPI EEPROM]]
- [[Interfacing Sensors and Displays]], [[GPIO]], [[Bitwise Operations]]
- [[Strings in C]], [[Header Files and Modular Code]], [[Writing a Peripheral Driver]]
