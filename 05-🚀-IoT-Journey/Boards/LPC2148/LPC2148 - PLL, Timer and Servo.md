---
title: "LPC2148 - PLL, Timer and Servo"
type: project
tags: [embedded, lpc2148, pll, clock, timer, servo, pwm]
board: "LPC2148"
source: "Embedded/LPC/TImmer/tim0"
status: done
created: 2026-11-03
difficulty: intermediate
date: 2026-11-05
cssclasses: [lab-note, project-note]
---

# LPC2148 - PLL, Timer and Servo

> [!abstract] Summary
> `pll_init()` sets the CPU clock to 60 MHz and makes PCLK = 60 MHz. Timer0 then gives exact µs and ms delays, and `tim0/main.c` uses them to move a servo with 1, 1.5 and 2 ms pulses.
> It teaches the PLL feed sequence, the VPBDIV divider and prescaler math.

## Hardware and wiring

| Signal | Pin | Notes |
|---|---|---|
| Servo signal | P0.0 | GPIO output. The pulses are made by software timing. |
| Crystal | 12 MHz | `pll_init()` assumes this value |
| P0.1-P0.3 | outputs | set by `IODIR0=0X0F` but not used |

The Proteus design `Lcd/lcd.pdsprj` now loads `TImmer/tim0/code.hex` and contains a servo model (`MOTOR-PWMSERVO`). Its settings map a 1 ms pulse to -90° and a 2 ms pulse to +90°. The chip clock in that design is 12 MHz.

> [!warning] Crystal value
> All the PLL math below assumes a 12 MHz crystal. With another crystal, CCLK, every delay and every baud rate change.

## pll_init(): 60 MHz from a 12 MHz crystal

`Embedded/LPC/TImmer/tim0/main.c` (the same function is in the UART files):

```c
// ... (lines 1-1 not shown)
void pll_init(){
    PLL0CON=0X01; //enable PLL
    PLL0CFG=0X24; //M=36, P=2
    PLL0FEED=0XAA;
    PLL0FEED=0X55;
    while((PLL0STAT & (1<<10))==0); //wait for PLOCK
    PLL0CON=0X03;
    PLL0FEED=0XAA;
    PLL0FEED=0X55;
    VPBDIV=0X01; //PCLK=CCLK
}
// ... (lines 13-62 not shown)
```

The I2C and SPI files write the same value in a clearer way, `Embedded/LPC/I2C/multi/transmite/main.c`:

```c
// ... (lines 1-1 not shown)
void pll_init()
{
    PLL0CON = 0X01;              // enable PLL
    PLL0CFG = (4<<0) | (1<<5);  // M=5 (60MHz), P=2
    PLL0FEED = 0XAA;
    PLL0FEED = 0X55;
    while ((PLL0STAT & (1 << 10)) == 0);   // wait for PLOCK
    PLL0CON = 0X03;              // connect PLL
    PLL0FEED = 0XAA;
    PLL0FEED = 0X55;
    VPBDIV = 0X01;               // PCLK=CCLK
}
// ... (lines 18-116 not shown)
```

**How it works**

1. `PLL0CON = 0x01` turns the PLL on (PLLE) but does not connect it yet. The CPU still runs from the crystal. PLL0 is the CPU clock PLL.
2. `PLL0CFG = 0x24` sets the multiplier and divider (table below).
3. `PLL0FEED = 0xAA`, then `0x55`. This "feed" sequence makes the new PLL0CON and PLL0CFG values take effect. It protects the clock from a stray write.
4. `while((PLL0STAT & (1<<10))==0);` waits for PLOCK (bit 10). PLOCK = 1 means the PLL output is stable.
5. `PLL0CON = 0x03` sets PLLE and PLLC (connect). After another feed, the CPU runs at 60 MHz.
6. `VPBDIV = 0x01` makes PCLK = CCLK = 60 MHz. VPBDIV needs no feed.

| Item | Formula | Value |
|---|---|---|
| `PLL0CFG` | MSEL in bits 0-4, PSEL in bits 5-6: `(4<<0)` and `(1<<5)` | 0x24 |
| M | MSEL + 1 = 4 + 1 | 5 |
| P | PSEL 00 = 1, 01 = 2, 10 = 4, 11 = 8 | 2 |
| CCLK | M x crystal = 5 x 12 MHz | 60 MHz |
| FCCO (the PLL's internal oscillator) | CCLK x 2 x P = 60 x 2 x 2 | 240 MHz, inside the allowed 156-320 MHz |
| PCLK | CCLK / 1 (`VPBDIV = 0x01`) | 60 MHz |

P does not change CCLK. It only keeps FCCO inside its range. With P = 1, FCCO would be 120 MHz, which is too low.

```mermaid
flowchart TD
    A["PLL0CON = 0x01, enable but not connected"] --> B["PLL0CFG = 0x24, M = 5 and P = 2"]
    B --> C["Feed: PLL0FEED = 0xAA, then 0x55"]
    C --> D{"PLOCK set? PLL0STAT bit 10"}
    D -- no --> D
    D -- yes --> E["PLL0CON = 0x03, enable and connect"]
    E --> F["Feed again: 0xAA, then 0x55"]
    F --> G["VPBDIV = 0x01, PCLK = CCLK = 60 MHz"]
```

Keil's `Startup.s` already does the same PLL setup (`PLLCFG_Val EQU 0x00000024`) before `main()`. So in my projects `pll_init()` repeats it, and the change that matters is `VPBDIV = 0x01`.

## Timer0 delays and the servo (tim0)

`Embedded/LPC/TImmer/tim0/main.c` (`pll_init()` is shown above):

```c
// ... (lines 1-12 not shown)
void uf(int uf)
{
    T0CTCR=0X00;
    T0TCR=0X00;
    T0PR=59; //for 1ms
    T0TCR=0X02;
    T0TCR=0X01;
    while(T0TC<uf);
    T0TCR=0X00;
    T0TC=0;
}
void ms(int ms)
{
    T0CTCR=0X00;
    T0TCR=0X00;
    T0PR=59999; //for 1ms
    T0TCR=0X02;
    T0TCR=0X01;
    while(T0TC<ms);
    T0TCR=0X00;
    T0TC=0;
}
int main()
{
    IODIR0=0X0F;
    pll_init();
    IOCLR0=(1<<0);
    while(1){
    IOSET0=(1<<0);
    uf(1000);
    IOCLR0=(1<<0);
    uf(19000);
    ms(1000);
    IOSET0=(1<<0);
    uf(1500);
    IOCLR0=(1<<0);
    uf(18500);
    ms(1000);
    IOSET0=(1<<0);
    uf(2000);
    IOCLR0=(1<<0);
    uf(18000);
    ms(1000);
    }
}
```

**How it works**

1. `uf(n)` waits n microseconds. `T0CTCR=0X00` puts Timer0 in timer mode, so it counts PCLK cycles. `T0TCR=0X00` stops it.
2. `T0PR=59` is the prescaler. The timer counter `T0TC` goes up once every 59 + 1 = 60 PCLK cycles. At 60 MHz that is once every 1 µs.
3. `T0TCR=0X02` resets `T0TC` and the prescale counter. `T0TCR=0X01` starts counting.
4. `while(T0TC<uf);` waits until `T0TC` reaches n. Then the timer is stopped and `T0TC` cleared.
5. `ms(n)` is the same with `T0PR=59999`, so one tick is 60000 cycles = 1 ms.
6. `main()` sets P0.0-P0.3 as outputs, calls `pll_init()` and drives P0.0 low.
7. The loop sends one 20 ms frame with a 1 ms pulse, waits 1 s, sends one frame with a 1.5 ms pulse, waits 1 s, then one frame with a 2 ms pulse, and waits 1 s.

The parameter of `uf()` has the same name as the function (`uf`). C allows this, but a name like `us` is easier to read.

| `T0PR` | One tick at PCLK = 60 MHz | One tick at PCLK = 15 MHz |
|---|---|---|
| 59 | 1 µs | 4 µs |
| 14999 (`delay.h`) | 0.25 ms | 1 ms |
| 59999 | 1 ms | 4 ms |

Formula: tick = (T0PR + 1) / PCLK.

| Pulse (P0.0 high) | Low time | Frame | Position in the Proteus servo model |
|---|---|---|---|
| `uf(1000)` = 1 ms | `uf(19000)` = 19 ms | 20 ms | -90° (one end) |
| `uf(1500)` = 1.5 ms | `uf(18500)` = 18.5 ms | 20 ms | 0° (middle) |
| `uf(2000)` = 2 ms | `uf(18000)` = 18 ms | 20 ms | +90° (other end) |

```text
P0.0   __|‾‾‾‾|_______________________________| ... 1 s with no pulse ...
          1 ms            19 ms
         |<------------- 20 ms ------------->|
```

> [!tip] Busy waiting
> `uf()` and `ms()` keep the CPU in a loop, so it can do nothing else. A Timer0 match interrupt, or the LPC2148 PWM unit, can make the pulses in hardware. See [[Interrupts and ISRs]] and [[Timers and Counters]].

## Issues found

> [!bug] The comment "M=36" is wrong
> 0x24 is 36 as a number, but `PLL0CFG` holds two fields. MSEL (bits 0-4) is 4, so M = 5. PSEL (bits 5-6) is 1, so P = 2. The wrong comment is in `tim0/main.c` and the three UART files. Fixed line:
> ```c
> PLL0CFG=0X24; //MSEL=4 -> M=5 (60 MHz), PSEL=1 -> P=2
> ```

> [!bug] The comment "for 1ms" on uf() is wrong
> `T0PR=59` gives a 1 µs tick at PCLK = 60 MHz, not 1 ms. The wrong comment is in `tim0/main.c` and `UART/main.c`. The UART transmit files say "for 1Us", which is right. Fixed line:
> ```c
> T0PR=59; //1 us per tick at PCLK = 60 MHz
> ```

> [!bug] Only one pulse per servo position
> A hobby servo expects a new pulse about every 20 ms. One pulse followed by 1 s of nothing may not move a real servo all the way, and it will not hold the position under load. Repeat the frame for the whole second, 50 frames x 20 ms = 1 s. Declare `int k;` at the top of `main()`, because Keil's C90 mode does not allow a declaration after a statement (error #268 in my older 7-segment build logs).
> ```c
> for(k=0;k<50;k++)
> {
>     IOSET0=(1<<0);
>     uf(1500);
>     IOCLR0=(1<<0);
>     uf(18500);
> }
> ```

## What I learned

- I learned how the PLL multiplies the 12 MHz crystal to 60 MHz (M = 5), and why P = 2 keeps FCCO in range.
- I learned the feed sequence 0xAA then 0x55 that makes a PLL change take effect.
- I learned that VPBDIV sets the peripheral clock, and every timer and baud rate depends on it.
- I learned to compute a timer prescaler with tick = (PR + 1) / PCLK.
- I learned that a servo position is set by the pulse width (1 to 2 ms) inside a 20 ms frame.

## Same idea on other boards

- [[STM32 - Clock, SysTick and Timers]]
- [[PIC - Timers, Interrupts and PWM]]
- [[PIC - Motors (DC, Stepper, Servo)]]
- [[8051 - Motors (DC, Stepper, Servo)]]

## Key Takeaways

- `pll_init()` sets the CPU clock to 60 MHz and makes PCLK = 60 MHz.
- Timer0 then gives exact µs and ms delays, and `tim0/main.c` uses them to move a servo with 1, 1.5 and 2 ms pulses.
- It teaches the PLL feed sequence, the VPBDIV divider and prescaler math.

> [!question] Self-test
> 1. Explain **pll_init(): 60 MHz from a 12 MHz crystal** in your own words.
> 2. What goes wrong on an MCU when **Timer0 delays and the servo (tim0)** is handled carelessly?
> 3. Give one embedded example of **Issues found**.
> 4. How would you test **What I learned** on the bench?

## Related

- [[LPC2148 - Overview]] (clock chain and `delay.h`), [[LPC2148 - UART]] (baud rate from PCLK)
- [[Clock System]], [[Timers and Counters]], [[Interrupts and ISRs]]
- [[Memory-Mapped IO]], [[Bitwise Operations]], [[1.5.Functions in C]], [[1.6.Variables, Scope and Lifetime]]
