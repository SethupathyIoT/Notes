---
title: "LPC2148 - UART"
type: project
tags: [embedded, lpc2148, uart, serial, baud-rate]
board: "LPC2148"
source: "Embedded/LPC/UART"
status: done
created: 2026-11-03
difficulty: intermediate
date: 2026-11-05
cssclasses: [lab-note, project-note]
---

# LPC2148 - UART

> [!abstract] Summary
> UART0 set to 8N1 at about 9600 baud from PCLK = 60 MHz. One finished program sends "sethu". Two unfinished programs try to receive text or show it on an LCD.
> It teaches PINSEL for TXD0/RXD0, the DLAB bit, baud divisor math and polling the line status register.

## Hardware and wiring

| Signal | Pin | Notes |
|---|---|---|
| TXD0 | P0.0 | `PINSEL0` bits 1:0 = 01 |
| RXD0 | P0.1 | `PINSEL0` bits 3:2 = 01 |
| LCD in `UART/main.c` | RS P0.2, EN P0.3, D0-D7 P0.4-P0.11 | keeps P0.0 and P0.1 free |
| LCD in `UART SINGLE-LETTER REC` | RS P0.0, EN P0.2, D0-D7 P0.3-P0.10 | clashes with TXD0 and RXD0 |

UART sends each byte as a frame: a start bit (0), 8 data bits with bit 0 first, and a stop bit (1). "8N1" means 8 data bits, no parity bit, 1 stop bit.

![[Attachments/uart_frame.svg|600]]

In Proteus, a Virtual Terminal set to 9600 baud, 8 data bits, no parity and 1 stop bit shows the text.

> [!warning] The UART Proteus design was reused
> `UART/uart.pdsprj` now loads `I2C\transmite 1 letter\i2c.hex`, so it was reused for the I2C test. Set its program file back to a UART hex file before you test UART again.

## UART0 setup and baud rate

| Write | Meaning |
|---|---|
| `PINSEL0 = 0X05` | P0.0 = TXD0, P0.1 = RXD0 |
| `U0LCR = 0X83` | bits 1:0 = 11 (8 data bits), bit 2 = 0 (1 stop bit), bit 3 = 0 (no parity), bit 7 = 1 (DLAB on) |
| `U0DLM = 0X01`, `U0DLL = 0X87` | divisor = 256 x 1 + 0x87 (135) = 391. These registers are reachable only while DLAB = 1. |
| `U0LCR = 0X03` | still 8N1, DLAB off, so the address works as `U0THR`/`U0RBR` again |
| `U0THR` | write a byte here to send it |
| `U0RBR` | read a received byte here |
| `U0LSR` bit 5 (THRE) | 1 = the transmit register is empty, you can write the next byte |
| `U0LSR` bit 0 (RDR) | 1 = a received byte is waiting in `U0RBR` |

| Step | Math | Result |
|---|---|---|
| Ideal divisor | 60,000,000 / (16 x 9600) | 390.6 |
| Divisor used | 0x0187 | 391 |
| Real baud rate | 60,000,000 / (16 x 391) | 9591 baud |
| Error | (9591 - 9600) / 9600 | -0.1 %, very small |
| Same divisor at PCLK = 15 MHz | 15,000,000 / (16 x 391) | 2398 baud, about 2400 |

The last row shows why PCLK matters: without `VPBDIV = 0x01` the same code runs at about 2400 baud.

## UART MULTI-LETTER TR: send "sethu"

`Embedded/LPC/UART/UART MULTI-LETTER TR/Main.c` (`pll_init()`, `uf()` and `ms()` are the same as in [[LPC2148 - PLL, Timer and Servo]]):

```c
// ... (lines 1-36 not shown)
int main()
{
    char a[] = "sethu";
    int i=0;
    PINSEL0 = 0X05;
    U0LCR = 0X83;
    U0DLM = 0X01;
    U0DLL = 0X87;
    U0LCR = 0X03;
    pll_init();
    while (1)
    {
        for(i=0;i<=5;i++)
        {
        U0THR = a[i];
        while ((U0LSR & (1 << 5)) == 0);
        }
        while(1);
        }
        }
```

**How it works**

1. `char a[] = "sethu";` is 6 bytes: s, e, t, h, u and the hidden `'\0'` at the end.
2. The UART setup (table above) runs before `pll_init()`. That is fine: the divisor is only a number, and the baud rate comes from PCLK at the moment of sending. All sending happens after `pll_init()`, so it runs at 9591 baud.
3. The `for` loop writes `a[0]` to `a[5]` into `U0THR`. After each byte it waits until THRE (bit 5 of `U0LSR`) is 1.
4. The inner `while(1);` stops the program after one send.

## UART SINGLE-LETTER REC (unfinished)

`Embedded/LPC/UART/UART SINGLE-LETTER REC/main.c` (`pll_init()` and `uf()` not shown):

```c
// ... (lines 1-24 not shown)
void uart0_tr(char data[]){
    int i=0;
    PINSEL0 = 0X05;
    U0LCR = 0X83;
    U0DLM = 0X01;
    U0DLL = 0X87;
    U0LCR = 0X03;
    for(i=0;data[i]!='\0';i++)
    {
    U0THR = data[i];
    while ((U0LSR & (1 << 5)) == 0);
    }
    while(1);
}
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
lcd init(char lcdd[]){
        for(i=0;lcdd[i]!='\0';i++)
    {
        lcd(0X0E,0);
        lcd(0X80+i,0);
        lcd(lcdd[i],1);
    }
}
int main()
{
    pll_init();
    while (1)
    {
        uart0_tr("sethu");
    }
}
```

**How it works (as written)**

1. `main()` calls `pll_init()`, then `uart0_tr("sethu")` inside `while(1)`.
2. `uart0_tr()` sets up UART0 and sends the string until `'\0'`. Then it reaches its own `while(1);`, so it never returns. The program sends "sethu" once.
3. `lcd()` and `lcd init` are never called.

The folder name says "receive", but the code only transmits. The last build log is from an older 40-line version of this file, and the current file is newer than that build.

## UART/main.c: receive text and show it on the LCD (unfinished)

`Embedded/LPC/UART/main.c` (the timer functions and the LCD functions are not shown):

```c
// ... (lines 1-40 not shown)
void uart0_init()
{
    PINSEL0 = 0X05;
    U0LCR = 0X83;
    U0DLM = 0X01;
    U0DLL = 0X87;
    U0LCR = 0X03;
}
void uart0_tr(char data[])
{
    int i = 0;
    for (i = 0; data[i] != '\0'; i++)
    {
        U0THR = data[i];
        while ((U0LSR & (1 << 5)) == 0)
            ;
    }
}
char uart0_rec(void)
{
    int i=0;
    for(i=0;i<=16;i++)
    {
        while (!(U0LSR & (1 << 0)));
        a[i]= U0RBR;
    }
    return a;
}
// ... (lines 69-103 not shown)
int main(void)
{
    pll_init();
    uart0_init();
    lcd_init();
   // uart0_rec();
    for(i=0;i<=16;i++)
    {
        while (!(U0LSR & (1 << 0)));
        a[i]= U0RBR;
    }
    ms(20);
    lcd_data(a[]);
}
```

**How it works (the plan)**

1. `pll_init()`, `uart0_init()` (the same setup as above) and `lcd_init()` (only 0x0E and 0x80).
2. For 17 bytes: wait until RDR (bit 0 of `U0LSR`) is 1, then read `U0RBR` into `a[i]`.
3. Wait 20 ms, then print the text on the LCD.

The last build of this file (3 Feb 2026) ended with errors and "Target not created", and the file was edited again after that.

## Issues found

> [!bug] MULTI-LETTER sends the '\0' byte too
> `for(i=0;i<=5;i++)` sends 6 bytes, and the 6th is 0x00. A terminal may show it as a strange symbol or as nothing. Stop at the end of the string instead:
> ```c
> for(i=0;a[i]!='\0';i++)
> ```

> [!bug] SINGLE-LETTER REC does not compile (unfinished)
> - `lcd init(char lcdd[])` has a space instead of `_` and no return type. Write `void lcd_init(char lcdd[])`.
> - `i` is not declared inside that function. Add `int i;`.
> - `delay(1)` is used, but `delay.h` is not included.
> - The LCD pins (`0X000007FF` = P0.0-P0.10) include P0.0 and P0.1, which are TXD0 and RXD0 after `PINSEL0 = 0X05`. Use the port 1 LCD from [[LPC2148 - LCD]].
> - The program transmits, so the folder name ("REC") does not match the code.

> [!bug] UART/main.c does not compile (unfinished)
> - `char a;` is one character, but the code uses `a[i]`. This is error #142 in the build log.
> - `i` is not declared in `main()`.
> - `lcd_data(a[]);` is not valid C. Pass the array name: `lcd_data(a);`.
> - `uart0_rec()` returns a `char` but tries to return the whole array.
> - 17 bytes with no `'\0'` after them would make `lcd_data()` run past the data. A 16x2 line also holds only 16 characters.
>
> A version that follows the same plan:
> ```c
> char a[17];                          // 16 characters + '\0'
> int main(void)
> {
>     int i;
>     pll_init();
>     uart0_init();
>     lcd_init();
>     for(i=0;i<16;i++)
>     {
>         while (!(U0LSR & (1 << 0)));  // wait for RDR
>         a[i]= U0RBR;
>     }
>     a[16] = '\0';
>     lcd_data(a);
>     while(1);
> }
> ```

> [!bug] Copied comments in pll_init() and uf()
> The UART files repeat the wrong "M=36" comment, and `UART/main.c` repeats "for 1ms" on `uf()`. See [[LPC2148 - PLL, Timer and Servo#Issues found]].

## What I learned

- I learned to select the UART pins with `PINSEL0` before I use UART0.
- I learned that DLAB in `U0LCR` switches the same addresses between the divisor registers and the data registers.
- I learned to compute the divisor and check the baud error: 60 MHz / (16 x 391) = 9591 baud.
- I learned to poll THRE before sending and RDR before reading.
- I learned that a C string ends with a hidden `'\0'`, and a send loop must stop before it.

## Same idea on other boards

- [[PIC - UART]]
- [[STM32 - UART, printf and RS-485]]
- [[Pico - UART, I2C LCD and Wi-Fi]]

## Key Takeaways

- UART0 set to 8N1 at about 9600 baud from PCLK = 60 MHz.
- One finished program sends "sethu".
- Two unfinished programs try to receive text or show it on an LCD.
- It teaches PINSEL for TXD0/RXD0, the DLAB bit, baud divisor math and polling the line status register.

> [!question] Self-test
> 1. Explain **Hardware and wiring** in your own words.
> 2. What goes wrong on an MCU when **UART0 setup and baud rate** is handled carelessly?
> 3. Give one embedded example of **UART MULTI-LETTER TR: send "sethu"**.
> 4. How would you test **UART SINGLE-LETTER REC (unfinished)** on the bench?

## Related

- [[LPC2148 - Overview]], [[LPC2148 - PLL, Timer and Servo]], [[LPC2148 - LCD]]
- [[UART]], [[Memory-Mapped IO]], [[Bitwise Operations]]
- [[Strings in C]], [[Arrays in C]], [[1.6.Variables, Scope and Lifetime]]
