---
title: "PIC - UART (USART Send and Receive)"
type: project
tags: [embedded, pic, pic16f877a, uart, usart, serial, brgh, baud-rate, lcd]
board: "PIC16F877A"
source: "Embedded/PIC/UART, Embedded/PIC/COMMUNICATION/2_TRANSMIT, Embedded/PIC/COMMUNICATION/EEPROM with uart, Embedded/PIC/LCD/Task 1"
status: done
created: 2026-11-03
difficulty: intermediate
date: 2026-11-05
cssclasses: [lab-note, project-note]
---

# PIC - UART (USART Send and Receive)

> [!abstract] Summary
> Two small programs that talk to a PC terminal at 9600 baud over the PIC16F877A USART. The first sends the five letters of a name, the second receives bytes and prints each one on an LCD.
> The baud rate comes from one number, `SPBRG = 129`, and every other project in the folder copies that number without asking which crystal it belongs to.

## Hardware and wiring

![[Attachments/uart_frame.svg]]

| Item | Value | Why |
|---|---|---|
| TX pin | RC6 | USART transmit, output |
| RX pin | RC7 | USART receive, input |
| Crystal | 20 MHz | `_XTAL_FREQ 20000000` in every UART file |
| Baud rate | 9600 | from `SPBRG = 129` at 20 MHz, BRGH = 1 |
| Frame | 8 data bits, no parity, 1 stop | `TXSTA`/`RCSTA` default (SYNC = 0 terre, 8-bit async) |
| PC side | USB-to-serial or a logic analyser | 9600 8N1 |

**How it works**, in plain words:

1. The USART is **synchronous/asynchronous** (SYNC bit in `TXSTA`) and **8 or 9 bits** wide. In async mode it sends a start bit, then the data, then an optional parity, then a stop bit.
2. `TXSTA` holds the transmit settings: `TXEN` (bit 5) turns the transmitter on, `BRGH` (bit 2) picks the high or low baud range, `TRMT` (bit 1) says the shift register is empty when the byte has fully left the pin.
3. `RCSTA` holds the receive settings: `SPEN` (bit 7) turns the whole serial port on, `CREN` (bit 4) keeps the receiver listening.
4. `SPBRG-Step` is the divider that makes the baud clock from the CPU clock. With `BRGH = 1` the formula is `baud = Fosc / (16 x (SPBRG + 1))`.
5. `TXREG`/`RCREG` are the data registers. A byte reads into `TXREG`, the hardware shifts it out one bit at a time, and `TXIF`/`RCIF` tell the code when the next action is allowed.

## `UART/SEND 1 Let/uart1.c` - send five letters

`Embedded/PIC/UART/SEND 1 Let/uart1.c`

```c
#include<pic.h>
#define _XTAL_FREQ 20000000
__CONFIG(0X3F3A);
void main()
{
    TXSTA=0b00100100;
    RCSTA=0b10010000;
    SPBRG=129;
    char a[5]={"sethu"};
    int i;

        for(i=0;i<=5;i++)
        {
      TXREG=a[i];

        while(TXIF==0);
               TXIF=0;
               __delay_ms(50);

               }
               while(1);

    }
```

**The bits**

| Register | Value | Bits set | Meaning |
|---|---|---|---|
| `TXSTA` | `0b00100100` | 5, 2 | `TXEN = 1` transmitter on, `BRGH = 1` high baud range |
| `RCSTA` | `0b10010000` | 7, 4 | `SPEN = 1` serial port on, `CREN = 1` receiver on |
| `SPBRG` | 129 = 0x81 | - | divider 130 |
| baud | `20e6 / (16 x 130)` | - | **9615** Baud, about +0.16 % above 9600 |

The error is small enough that a PC accepts it. The same 129 in a 4 MHz project gives `4e6 / (16 x 130) = 1923` Baud, and nothing on the PC side hears it.

> [!bug] `a[5]` cannot hold "sethu"
> `"sethu"` is five letters plus a `'\0'` terminator, which is 6 bytes. `char a[5]` has room for 5. The compiler may accept the initialiser, or warn, but the terminator is written to a 6th byte that the array does not have.
> The loop then reads `i` from 0 to 5, six bytes, which is exactly those six. Here the count matches and nothing explodes, but the size and the loop are both off by one from a safe version: `char a[] = "sethu";` and `for (i = 0; i < 5; i++)`. If the array were used with a `printf("%s")`, the missing terminator would print garbage after `sethu`.

> [!bug] `TXIF=0` is a read-only bit and does nothing
> `TXIF` in `PIR1` sets when `TXREG` becomes empty and the transmitter can take another byte. Hardware clears it when `TXREG` is written. Software can only clear it by **reading `TXIF` while it is 1**; there is no 0 to write there.
> So `TXIF=0;` is ignored. It is harmless here because the next `while(TXIF==0)` waits on hardware again, but it teaches a wrong habit: on a PIC, check which `PIR1` flags can be written before poking one.
> To wait until the byte has left the pin, use `TRMT`, the bit that mirrors the transmit shift register `TSR`: `while (!TRMT);`.

> [!bug] `TXIF` is not `TXEN`
> `TXSTA` bit 5 is `TXEN`, the transmit enable. `TXIF` lives on `PIR1` bit 4, and `RCIF` on `PIR1` bit 5. HI-TECH C gives bit names for both, so the source compiles, but the two bits sit in different registers and do different jobs. Say `TRMT` or `TXIF` on purpose.

## `UART/recive/rec.c` - receive and print on the LCD

`Embedded/PIC/UART/recive/rec.c`

```c
#include<pic.h>
#define _XTAL_FREQ 20000000
__CONFIG(0X3F3A);

#define RS RB0
#define EN RB1

void lcd(char a,int b);
void main()
{
    TRISD=0X00;
   // PORTD=0X00;
    TRISB=0X00;

    TXSTA=0b00100100;
    RCSTA=0b10010000;
    SPBRG=129;
            lcd(0X0C,0);
            lcd(0x80,0);

      while(1)
      {

              while(RCIF==0);
        lcd(RCREG,1);
               __delay_ms(50);
              RCIF=0;
    }
  }
void lcd(char a,int b)
{
    PORTD=a;
    RS=b;
    EN = 1;
    __delay_ms(1);
    EN = 0;
    __delay_ms(1);

}
```

1. RX mode is the `CREN = 1` bit of `RCSTA`. It needs `SPEN = 1` as well, and both are set.
2. `while(RCIF==0);` waits for the next complete byte at 9600 baud.
3. `lcd(RCREG,1)` sends that byte to the LCD with RS = 1 (command or data for the LCD, RS = 1 means data). Reading `RCREG` is also what lets the next byte in.
4. `__delay_ms(50)` gives the LCD time for the next byte at 9600 baud. One byte takes about 1 ms on the wire; the LCD needs microseconds, not tens of ms.

> [!bug] `RCIF=0` after the byte cannot help
> `RCIF` is set by RCREG being full and cleared by reading `RCREG`. It is read only. `lcd(RCREG,1)` already read it, so the line does nothing, and it cannot clear a byte that arrived in the meantime.
> With a 20-char LCD and a 9600 PC terminal, the second line overflows in one screen: the LCD gets bytes faster than a human types, and each byte overwrites the cursor.

> [!bug] The first two `lcd()` calls cannot be told apart
> `lcd(0x0C,0)` is "display on, cursor off"; `lcd(0x80,0)` is "cursor to line 1, position  syl 0". Both run at the start. The LCD runs at 5 V and the PIC at 5 V, so the levels match, but an LCD from a 3.3 V kit needs a level shifter.
> The init does not run the LCD's own power-on sequence (`0x30, wait 5 ms, 0x30, 0x30, 0x0F`), so the result depends on the LCD controller's own reset.

## `COMMUNICATION/2_TRANSMIT/uart.c` - a key chooses the string

`Embedded/PIC/COMMUNICATION/2_TRANSMIT/uart.c`

1. TXSTA, RCSTA and SPBRG are set the same way as the first file, plus `TRISC=0x00` so RC6/RC7 are both outputs.
2. Two arrays hold two strings. A button input picks which one is sent, then the same character loop runs.
3. There is no outer `while(1)`: the code runs once at reset and stops. A press after the first byte is never seen.

> [!warning] `TRISC = 0x00` forces RC7 to output too
> RC7/RX must stay an **input** for the receiver. `TRISC = 0x00` makes it a driven output, and the PC's transmit line then fights the pin. Even in a project that only sends, only clear the TX bit: `TRISC &= ~0x40;` (bit 6 = RC6/TX, bit 7 = RC7/RX).

## `COMMUNICATION/EEPROM with uart` - bytes from the PC into the data EEPROM

1. The receive half is the same `while(RCIF==0);` wait, `char b = RCREG;`.
2. The write half stores 55h then AAh into `EECON2` and sets `WR` **after** the two pushes. That is the order in the datasheet.
3. `EEADR` is **never incremented**, so every received byte overwrites address 0.

> [!bug] Compare the two EEPROM files
> `UART/uartre.c` pushes `EECON2 = 0x55; EECON2 = 0xAA; WR = 1;` and does not step the address.
> `EEPROM/task1 syntex`, `EEPROM/task 2 write/full.c` set `WR=1` **before** the pushes, so the write never starts there.
> Neither file is right for a string. The full sequence is: check `WR == 0`, write `EEDATA` and `EEADR`, clear `EEPGD`, set `WREN`, then `0x55/0xAA` to `EECON2`, then `WR = 1`, then `WREN = 0`, then wait `WR == 0`, then `EEADR++`. Turn interrupts off around the 55h/AAh pair: if an ISR lands between them, the pattern is broken.

## `LCD/Task 1` - the LCD written by the PC

This copy puts the LCD data port on PORTC and its control on RB0/RB1, with the same `lcd(char a, int b)` split. The difference: it comments the `PORTD=0x00` line and leaves only `TRISD = 0X00`. With PORTD never cleared, the first write after reset may show garbage until the first real command. The clean version in `PIC - LCD and Keypad Calculator` keeps the `PORTD = 0x00;`.

## What I learned

- I learned that `SPBRG` is not "a baud rate" but a divider number: 129 is 9600 only because the crystal is 20 MHz.
- I learned that `BRGH = 1` is the high-speed range and `BRGH = 0` is the low-speed one, and the formula must match the bit.
- I learned that `TXIF` and `RCIF` are read only and that `TRMT` is the flag to wait on after the last byte.
- I learned that `TRISC = 0x00` closes the RX door by driving the receive pin.
- I learned that 160 x 20 symbols is not what a 9615 baud frame means: it is 8N1, and the HC-05 or the USB-serial adapter has to be set to 9600 8N1.

## Same idea on other boards

- [[8051 - Overview]]
- [[LPC2148 - UART]]
- [[STM32 - UART, printf and RS-485]]
- [[Pico - UART, I2C LCD and Wi-Fi]]
- [[ESP32 - Overview and Projects]]

## Key Takeaways

- Two small programs that talk to a PC terminal at 9600 baud over the PIC16F877A USART.
- The first sends the five letters of a name, the second receives bytes and prints each one on an LCD.

## Related

- [[UART]]
- [[Digital Electronics for Firmware]]
- [[Interrupts and ISRs]]
- [[PIC - Overview]], [[PIC - LCD and Keypad Calculator]], [[PIC - ADC and Internal EEPROM]]
- [[0.Embedded C Index]], [[00 - IoT Journey Index]], [[Same Task on Every Board]]

## I2C in the same folder

The SSP block also does I2C at `SSPADD = 24`, which is odd for a 20 MHz crystal: the SCL clock is `Fosc / (4 x (SSPADD + 1))`, so 24 gives 20 MHz / 100 = 200 kHz. The notes in [[PIC - I2C EEPROM]] work through `SSPCON` and the 0xA0 address byte.

## Self-test questions

> [!question]- Why 9600 baud at 20 MHz does not give an exact divider?
> 20 000 000 / (16 x 9600) = 130.2. `SPBRG` holds an integer, 130, which is 9615 Baud, +0.16 %. A UART samples the middle of the bit, so a few percent is fine and many percent is not.

> [!question]- What is the difference between `TXIF` and `TRMT`?
> `TXIF` = the transmit buffer (`TXREG`) is empty and can take a new byte; it sets again at once. `TRMT` = the shift register is empty, so the byte has physically left the pin. To know the frame is really out, wait on `TRMT`.

> [!question]- Why does `TRISC = 0x00` break the receiver?
> RC7/RX is the USART input. As an output, the pin driver fights the signal from the PC, and RX reads the pin value, not the line.

> [!question]- What does `RCSTA.SPEN` do compared with `TXSTA.TXEN`?
> `SPEN` turns the whole serial port on and takes over RC6/RC7. `TXEN` only enables the transmitter part. With `SPEN = 0` the USART is off and `RCIF` never sets.

## Same idea on other boards

- [[8051 - UART]]
- [[LPC2148 - UART]]
- [[STM32 - UART, printf and RS-485]]
- [[ESP32 - Overview and Projects]]

## Related

- [[UART]]
- [[Interrupts and ISRs]]
- [[PIC - Overview]], [[PIC - ADC and Internal EEPROM]], [[PIC - I2C EEPROM]]
- [[0.Embedded C Index]], [[00 - IoT Journey Index]], [[Same Task on Every Board]]
