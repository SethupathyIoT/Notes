---
title: "PIC - Timers, Interrupts and PWM"
type: project
tags: [embedded, pic, pic16f877a, timer0, timer1, timer2, interrupt, intcon, option-reg, ccp, pwm, isr]
board: "PIC16F877A"
source: "Embedded/PIC/TIMER, Embedded/PIC/INT, Embedded/PIC/PWM"
status: done
created: 2026-11-03
difficulty: intermediate
date: 2026-11-05
cssclasses: [lab-note, project-note]
---

# PIC - Timers, Interrupts and PWM

> [!abstract] Summary
> Delay with Timer0, delay with Timer1, count a button press with the RB0/INT interrupt, and dimay an LED with the CCP PWM. Four small programs, four peripherals of the same chip.
> The timer math is the point. In four places the code disagrees with itself between comment, constant and crystal, and the notes say which one wins.

## Hardware and wiring

![[Attachments/pic16f877a_pinout.png]]

| Project | Output | Input | Notes |
|---|---|---|---|
| `TIMER/TIMER 0/TASK1 DELAY` | RB0-RB7 | - | XT crystal 4 MHz in Proteus |
| `TIMER/TIMER 0/TASK 2` | RB0-RB7 | - | same board, Timer1 |
| `INT/TASK1/int.c` | RC2 | RB0/INT button | RC1 toggles, RC0 blinks |
| `INT/TASK1/int - Copy.c` | RB0-RB3 7-seg | RB0/INT button | 7-segment on PORTB |
| `PWM/pwm.c` | RC2/CCP1 | - | duty 32 % and 64 % alternating |
| `PWM/pwm INC and DEC` | RC2/CCP1 | RD0-RD3 keys | `fan.pdsprj`, 4 duty steps |

**How it works**, in plain words:

1. **Timer0** is an 8-bit counter clocked by `Fosc / 4` or the external T0CKI input. Its prescaler is assigned to either Timer0 or the watchdog; it has no postscaler.
2. **Timer1** is a 16-bit counter in `TMR1H:TMR1L`. `T1CON` selects its prescaler, clock source, on/off state, synchronization, and optional low-power oscillator.
3. **Timer2** is an 8-bit counter with `PR2` as its period register. It has a prescaler and a postscaler. The postscaler affects the Timer2 interrupt rate; it does not set the CCP PWM frequency.
4. **INT** is the pin **RB0/INT**. A rising or falling edge sets `INTF` in `INTCON` and, if `INTE` is 1 and `GIE` is 1, jumps to the interrupt vector at **0x0004**.
5. **CCP1 and CCP2** support capture, compare, and PWM modes. Their pin mapping and configuration bits are device-specific; consult the PIC16F877A data sheet. The CCP mode is selected by the `CCPxM` bits in the corresponding control register.

## `TIMER/TIMER 0/TASK1 DELAY/DELAY.C` - Timer0, 1:256 prescaler

`Embedded/PIC/TIMER/TIMER 0/TASK1 DELAY/DELAY.C`

```c
void main()
{
    T0CS=0;
    T0SE=0;
    PSA=0;
    PS2=1;
    PS1=1;
    PS0=1;
    TRISB=0X00;
    while(1)
    {
    PORTB=0XFF;
    delay();
    PORTB=0X00;
    delay();
    }
}

void delay()
{

    TMR0=1697;
    while(TMR0IF==0);
    TMR0IF=0;

}
```

**How it works**

1. `T0CS=0` clocks Timer0 from the internal instruction clock, `T0SE` is the edge of the external clock and does not matter here.
2. `PSA=0` puts the prescaler **on the timer**, and `PS2:PS1:PS0 = 111` picks **1:256**.
3. `TRISB = 0` makes port B an output.
4. `delay()` loads `TMR0 = 1697` and waits for `TMR0IF` (the overflow flag). On overflow, `TMR0IF=0` clears it for the next call.

**The numbers**

| Item | Value |
|---|---|
| crystal (TASK1 `.pdsprj`) | 4 MHz |
| instruction cycle | `4 / 4 = 1 us` |
| prescaler | 1:256 |
| one tick | `256 x 1 us = 256 us` |
| `TMR0 = 1697` | only `8 bits` kept: 1697 & 0xFF = **0xA1 = 161** |
| counts to overflow | `256 - 161 = 95` |
| real delay | `95 x 256 us = 24.3 ms` |

> [!bug] `TMR0 = 1697` cannot load 1697
> `TMR0` is **8 bits** wide on this chip. Writing 1697 stores its low byte only, `0xA1` = 161. The `TMR0IF` comes after 95 counts, 24.3 ms at 4 MHz, not after the 4.86 ms the comment in a 20 MHz version assumes, and not the 999 ms a 20 MHz project might have aimed for.
> A count of 999 needs Timer1 (16-bit) or a different prescaler, or software counts that add each overflow to their own total.
> The delay also depends on **which crystal** the Proteus project has. If the project is 20 MHz, one tick is 256 x 0.2 us = 51.2 us, and 95 ticks are 4.86 ms.

> [!bug] `T0SE = 0` is set and never used
> `T0CS = 0` uses the internal clock, so `T0SE` means nothing until `T0CS = 1`. It is harmless, but it invites a reader to think the code uses the external clock.

> [!warning] Check all fields in `OPTION_REG`
> `PSA`, `PS2:PS0`, and `T0CS` control the Timer0 prescaler and clock. After reset `OPTION_REG` reads `0xFF`: `T0CS=1` selects external T0CKI, `PSA=1` assigns the prescaler to the watchdog, and `PS=111` selects the watchdog's 1:128 prescale. `RBPU=1` disables PORTB weak pull-ups and `INTEDG=1` selects a rising edge. If code writes this whole register, set every field intentionally; for example, `0x07` selects the internal Timer0 clock and a 1:256 Timer0 prescaler, while enabling PORTB pull-ups and selecting a falling INT edge.

## `TIMER/TIMER 0/TASK 2/TIMER1.C` - Timer1, 16-bit

`Embedded/PIC/TIMER/TIMER 0/TASK 2/TIMER1.C`

```c
void main()
{
T1CON =0b00100101;
    TRIS=0X00;
    while(1)
    {
    PORTB=0XFF;
    delay();
    PORTB=0X00;
    delay();
    }
}

void delay()
{

    TMR1H=0X02;
    TMR1L=0X18;
    while(TMR1IF==0);
    TMR1IF=0;

}
```

**How it works**

1. `T1CON = 0b00100101`: bit 0 (`TMR1ON`) turns the timer on; bits 5:4 select a **1:4** prescaler; bit 3 (`T1OSCEN`) is 0; bit 2 (`T1SYNC`) is ignored because the internal clock is selected by bit 1 (`TMR1CS=0`). Bits 7:6 are unimplemented on this device.
2. Preload `TMR1H:TMR1L = 0x0218` = **536**. The counter advances from 536 through `0xFFFF`, so the nominal interval is 65,000 counts before overflow.
3. One count at 4 MHz is 1 us, and the 1:4 prescaler makes each count 4 us. So one overflow is 65000 x 4 us = **260 ms**.

> [!bug] `TRIS = 0X00;` is not a register
> There is no `TRIS` in this chip; the direction registers are `TRISA`, `TRISB`, `TRISC`, `TRISD`, `TRISE`. The line does not compile ("undefined identifier"). Dropping it would leave `TRISB` at its power-on value of all inputs, so `PORTB = 0xFF` would pull the port B weak pull-ups instead of driving the LEDs. Fix: `TRISB = 0x00;`.

> [!bug] The comments and the code disagree on the tick
> The file comments assume 1:1 prescale; `T1CON = 0b00100101` uses 1:4. At 20 MHz the intended 52 ms would be 65000 x 4 x 0.2 us = 52 ms — that math **just fits** the 1:4 bits and 20 MHz. At 4 MHz (the timer0 project clock) the same code overflows at 260 ms. Check the crystal in the `.pdsprj` before claiming a period.

## `INT/TASK1/int.c` - the RB0 interrupt, two bugs

`Embedded/PIC/INT/TASK1/int.c`

```c
void interrupt ISR()
{
    if(INTF==0)
    {
        INTF=1;
        RC1=RC1^1;
    }
}

void main()
{
  //  TRISB=0x01;
    TRISC=0X00;
    INTCON=0b11010000;
    while(1);
    {
        RC0=1;
        __delay_ms(1000);
        RC0=0;
        __delay_ms(1000);
    }
}
```

| Bit | Name | Value set | What it does |
|---|---|---|---|
| 7 | GIE | 1 | all interrupts on |
| 6 | PEIE | 1 | peripheral interrupt on |
| 5 | T0IE | 0 | Timer0 interrupt off |
| 4 | INTE | 1 | **RB0/INT** interrupt on |
| 3 | RBIE | 0 | port B change off |
| 2 | T0IF | 0 | Timer0 flag |
| 1 | INTF | 0 | edge flag, cleared |
| 0 | RBIF | 0 | port B change flag |

> [!bug] `if(INTF==0)` runs when there was no interrupt
> An interrupt enters the handler because a flag is **1**. `INTF== actions 1` on RB0/INT if `INTE` is set and the edge is right. `if(INTF==0)`, followed by `INTF=1;`, is inverted: on a real interrupt, `INTF` is 1, the body is skipped, and not only `INTF` is **not cleared** but is also set to 1. With `GIE = 1` the ISR then re-enters at once again and for ever: an interrupt storm, and the firmware looks hung.
> Fix: `if (INTF) { INTF = 0; RC1 = RC1 ^ 1; }`. Clear the flag first, then do the small job.

> [!bug] `while(1);` with the semicolon
> The `;` is the whole loop body. The braces after it hold dead code: the compiler builds it, and nothing ever runs it. The blink on RC0 never starts, and the observable behaviour of the whole program is "nothing works".
> Fix: `while(1) { ... }`.

> [!warning] RC0/RC1 are not the LED pins on the board
> RC0, RC1, RC2 are the PIC pins, not LEDs on the Nucleo. The Proteus project has to put the LEDs there; on a real PIC16F877A board, check which port the LEDs use before believing "the LED toggles".

## `INT/TASK1/int - Copy.c` - the flag fixed, the ISR too long

`Embedded/PIC/INT/TASK1/int - Copy.c` (the same as `int - Copy (2).c`)

```c
void interrupt ISR()
{
    if(INTF==1)
    {
      char a[10]={0x3F,0x06,0x5B,0x4F,0x66,0x6D,0x7D,0x07,0x7F,0x6F};
      ...
    }
}
```

**How it works**

1. `INTF==1` separates the real interrupt from the spurious entry that `int.c` allowed.
2. A local 7-segment table plus long delays (`__delay_ms`) runs **inside** the ISR. Every interrupt holds the main program for the whole count, and a second press during that time is lost.

> [!bug] Too much work in the ISR, and a local array on the stack
> The ISR should: clear `INTF`, increment a `volatile` counter, and return. The main loop looks at the counter and draws the digit.
> `char a[10]` is allocated in data memory according to the compiler's memory model; the PIC's eight-level hardware stack stores return addresses, not local arrays. The long delays still keep the CPU in the handler and delay main-side work. Keep interrupts short.

> [!warning] Want `INTEDG`?
> The edge is set by `INTEDG` (bit 6 of `OPTION_REG`): 1 selects rising and 0 falling. The reset value is 1. For a switch that pulls RB0 to ground, provide a pull-up and select the falling edge. Check each project's actual wiring and configuration.

## `PWM/pwm.c` - the register setup, and it stops there

`Embedded/PIC/PWM/pwm.c`

```c
void main()
{
    TRISC=0X00;
    int i;
    T2CON=0b00000101;
    PR2=74;
    CCPR1L=35;
    CCP1CON=0b00001100;

}
```

**How it works**

1. `TRISC = 0X00` makes all of port C output, RC2/CCP1 included.
2. `T2CON = 0b00000101`: bit 2 `TMR2ON = 1` (the timer runs), bits 1-0 = `01`, the **1:4** prescaler, postscaler bits 6-3 = `0000`, 1:1.
3. `PR2 = 74` sets the period: Timer2 counts 0-74, 75 ticks, and PWM restarts there.
4. `CCPR1L = 35` is the duty value at start.
5. `CCP1CON = 0b00001100` is `CCP1M3:CCP1M0 = 1100`, PWM mode: `CCP1` high, `DC1B1:DC1B0 = 00`.

> [!bug] The file has no `while(1)`
> `main` ends after `CCP1CON = 0b00001100;`. Nothing loops and nothing changes the duty, so the output is a fixed waveform at 35/75, and the program counter runs off the end of `main` into whatever follows. On this family `main` should end in a loop.
> The working version in the next folder has the loop and the keys. This file is the setup half of the same idea, left without the second half.

**The numbers** (20 MHz crystal in `fan.pdsprj`)

| Step | Calculation | Value |
|---|---|---|
| instruction cycle | `1 / (20 MHz / 4)` | 200 ns |
| Timer2 prescale | `T2CKPS1:T2CKPS0 = 01` | 1:4 |
| Timer2 tick | `Tcy x 4` | 800 ns |
| Timer2 postscale | `TOUTPS3:TOUTPS0 = 0000` | 1:1 |
| PWM period | `(PR2 + 1) x 4 x Tcy` | `75 x 4 x 200 ns = 60 us` |
| PWM frequency | `1 / 60 us` | **16.67 kHz** |
| one duty step | one tick of 75 | 1.33 % |
| `CCPR1L = 35` | `35 / 75` | **46.7 %** |

> [!warning] 74 as the period and 74 as a duty are two different things
> `PR2 = 74` makes the period 75 ticks. A duty value of 74 is then 98.7 %, not 74 %. The number 74 is used for both jobs in these two files, and only the period meaning is exact.
> On a fan, 98.7 % looks like full speed, so the mistake is invisible in the simulation.

## `PWM/pwm INC and DEC/pwm.c` - four keys choose the duty

`Embedded/PIC/PWM/pwm INC and DEC/pwm.c` (`fan.pdsprj`)

```c
#define S1 RD0
#define S2 RD1
#define S3 RD2
#define S4 RD3
void main()
{
    TRISD=0XFF;
    PORTD=0x00;
    TRISC2 = 0;
    int i;
    int a=0;
    T2CON=0b00000101;
    PR2=74;
    CCPR1L =0;
    CCP1CON=0b00001100;

    while(1)
    {
    if(S1==0)
    {

      CCPR1L =24;
      __delay_ms(20);

    }

    if(S2==0)
    {

        CCPR1L =48;
        __delay_ms(20);
    }

        if(S3==0)
    {

       CCPR1L =74;
       __delay_ms(20);

    }

        if(S4==0)
    {

        CCPR1L =0;
        __delay_ms(20);

    }

    }
}
```

| Key | `CCPR1L` | Duty of 75 ticks | Percent |
|---|---|---|---|
| S1 (RD0) | 24 | 24 | 32 % |
| S2 (RD1) | 48 | 48 | 64 % |
| S3 (RD2) | 74 | 74 | 98.7 % |
| S4 (RD3) | 0 | 0 | 0 % |

1. `TRISD = 0XFF` makes port D input for the four buttons. `PORTD = 0x00` writes the latch low, which also turns the weak pull-ups on if `RBPU` allows; port D has no weak pull-ups on this chip, so the buttons need external resistors.
2. `TRISC2 = 0` makes the CCP1 pin an output.
3. Each `if` writes a duty value and waits 20 ms. `__delay_ms` inside the loop also debounces: a held key repeats every 20 ms of loop time, and the value does not change when the key is held, so the pin stays put.

> [!bug] The `while(1)` loop has no `for` around the key reads, and `i` and `a` are unused
> `int i;` and `int a=0;` are declared and never read. That is dead state, and the compiler drops it. Either delete them or use them to hold the duty step.

> [!tip] Four fixed duties beat a true up/down ramp
> The keys jump straight to 32 %, 64 %, 98.7 % and 0 %. There is no "increment" and no "decrement" in the code, despite the folder name. A real ramp needs one `duty` variable, bounds checks at 0 and 75, and one key each for up and down.

## What I learned

- I learned that `TMR0` is 8 bits, so `TMR0 = 1697` is really `TMR0 = 161`.
- I learned that an 8-bit register plus a 1:256 prescaler gives a 65.5 ms tick at 4 MHz, not a second.
- I learned that `T1CON` bit 4-5 default to `1:4`, not `1:1`, and the prescaler can make a comment true or false.
- I learned that the interrupt flag test must be `==1`, and that the handler must clear the flag.
- I learned that `while (1);` is an infinite loop with an empty body; it intentionally keeps the processor there but performs no other work.
- I learned that an ISR with long delays inside is a program that cannot do anything else while an interrupt is pending.
- I learned that `PR2 + 1` sets the PWM period and that the duty is a fraction of that period, not of 100.
- I learned to check `OPTION_REG` bits 7 and 6 (`RBPU` and `INTEDG`) when I only meant to touch bits 0-5.

## Same idea on other boards

- [[8051 - Timers, Interrupts and PWM]]
- [[LPC2148 - PLL, Timer and Servo]]
- [[STM32 - Clock, SysTick and Timers]]
- [[STM32 - EXTI Interrupts]]
- [[Pico - GPIO, Buttons and Interrupts]]

## Key Takeaways

- Delay with Timer0, delay with Timer1, count a button press with the RB0/INT interrupt, and dimay an LED with the CCP PWM.
- Four small programs, four peripherals of the same chip.
- The timer math is the point.
- In four places the code disagrees with itself between comment, constant and crystal, and the notes say which one wins.

> [!question] Self-test
> 1. Explain **Hardware and wiring** in your own words.
> 2. What goes wrong on an MCU when **`TIMER/TIMER 0/TASK1 DELAY/DELAY.C` - Timer0, 1:256 prescaler** is handled carelessly?
> 3. Give one embedded example of **`TIMER/TIMER 0/TASK 2/TIMER1.C` - Timer1, 16-bit**.
> 4. How would you test **`INT/TASK1/int.c` - the RB0 interrupt, two bugs** on the bench?

## Related

- [[Timers and Counters]]
- [[Interrupts and ISRs]]
- [[Clock System]]
- [[PIC - Overview]], [[PIC - LED, Buttons and 7-Segment]], [[PIC - Motors (DC, Stepper, Servo)]]
- [[0.Embedded C Index]], [[00 - IoT Journey Index]], [[Same Task on Every Board]]
