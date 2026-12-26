---
title: "PIC - Motors (DC, Stepper, Servo)"
type: project
tags: [embedded, pic, pic16f877a, dc-motor, stepper-motor, servo, pwm, delay, transistor, driver]
board: "PIC16F877A"
source: "Embedded/PIC/moter"
status: done
created: 2026-11-03
difficulty: intermediate
date: 2026-11-05
cssclasses: [lab-note, project-note]
---

# PIC - Motors (DC, Stepper, Servo)

> [!abstract] Summary
> Three motor programs on the same port B, one pin group each: a DC motor pulsed on RB0, a stepper walked through the wave-drive sequence on RB0-RB3, and a servo given 1 / 1.5 / 2 ms pulses every 20 ms.
> None of them uses a timer or PWM. All three build the pulse with `__delay_us` and all three are Proteus simulations of the pin only, not of the motor.

## Hardware and wiring

![[Attachments/pic16f877a_pinout.png]]

| Task | File | Pins | Outside the PIC |
|---|---|---|---|
| 1 | `Task1/Code/dc.c` | RB0 pulse | a transistor or driver between RB0 and the motor |
| 2 | `Task2/Code/step.c` | RB0-RB3 coils | a driver with 4 outputs, 8 for a 6- or 8-wire winding |
| 3 | `Task3/Code/servo.c` | RB0 signal | the servo signal wire, 5 V supply, common ground |

**How it works**, in plain words:

1. A port pin gives 25 mA at most, and the whole port is less than that. A DC motor asks for hundreds of mA at 5 V and a stepper two coils each. **Never** drive a motor from the pin. A pin drives an NPN base or a MOSFET gate, and the transistor switches the motor current.
2. A DC motor also kicks back a reverse spike when it stops. A flyback diode across the motor (cathode to +, anode to the collector/drain) gives the current a path and protects the transistor.
3. A stepper moves in steps: the code switches the coil pattern and the rotor follows to the nearest tooth. The order of the pattern is the direction, the time between steps is the speed.
4. A servo is not a motor you drive with a voltage. It takes a **pulse position**: 1 ms pulse = one end, 1.5 ms = centre, 2 ms = the other end, and the pulse must repeat about every 20 ms.

## `Task1/Code/dc.c` - DC motor, on/off with speed by duty

`Embedded/PIC/moter/Task1/Code/dc.c`

```c
#include<pic.h>
#define _XTAL_FREQ 20000000

__CONFIG(0X3F3A);

void main()
{
    TRISB=0x00;
    while(1)
    {
    RB0=0x01;
    __delay_ms(500);
    RB0=0x00;
    __delay_ms(150);
    }
}
```

**The numbers**

| Item | Value | Meaning |
|---|---|---|
| on time | 500 ms | RB0 high, motor driven |
| off time | 150 ms | RB0 low, motor coasting |
| period | 650 ms | 1.54 Hz |
| duty on | 500 / 650 | **77 %** |
| `_XTAL_FREQ` | 20 MHz | used by `__delay_ms` |

**How it works**

1. `TRISB = 0x00` makes the port output, so RB0 drives the transistor base.
2. The loop is on for 500 ms and off for 150 ms. A 1.54 Hz on/off cycle is not typical motor-speed PWM: the motor is repeatedly switched between full drive and coast, which can be audible and may stress the motor or driver.
3. `RB0 = 0x01` writes a bit of a bit-addressable register. `RB0 = 1` is the same and clearer.

> [!warning] Inductive loads need a suitable clamp
> When a transistor switches off an inductive load, its current cannot change instantly and the resulting voltage can exceed the switch or driver ratings. Select a diode, TVS, snubber, or integrated clamp for the load and driver topology. A diode across a low-side-switched DC coil is common; its polarity and rating must match the circuit. Do not assume a simulator models the transient accurately.

> [!tip] This is a "slow blink", not speed control
> To change speed, change the **duty** at a high frequency (a few kHz): on 30 %, off 70 %, repeat every 1 ms. Here the duty is 77 % and the frequency is 1.5 Hz, so each "on" is a full second and a half. The motor runs at full speed while on, and stops while off. That is 77 % of the average torque, not 77 % of the speed.

## `Task2/Code/step.c` - stepper, wave drive

`Embedded/PIC/moter/Task2/Code/step.c`

```c
#include<pic.h>
#define _XTAL_FREQ 20000000
#define A RB0
#define B RB1
#define C RB2
#define D RB3

__CONFIG(0X3F3A);

void main()
{
    TRISB=0x00;
    while(1)
    {
    PORTB=0x01;
    __delay_ms(100);

    PORTB=0x02;
    __delay_ms(100);

    PORTB=0x04;
    __delay_ms(100);
    PORTB=0x08;
    __delay_ms(100);

    }
}
```

**The sequence**

| Step | PORTB | Coil on |
|---|---|---|
| 1 | 0x01 | A |
| 2 | 0x02 | B |
| 3 | 0x04 | C |
| 4 | 0x08 | D |
| back to 1 | - | - |

One coil at a time is **wave drive**, the full-step mode with the least torque. The two common alternatives: full step with two coils (`0x03, 0x06, 0x0C, 0x09`), and half step (eight states, `0x01, 0x03, 0x02, 0x06, 0x04, 0x0C, 0x08, 0x09`), which doubles the resolution.

> [!warning] 100 ms per step is slow, and the direction is fixed
> 100 ms per step is 10 steps per second. A 28BYJ-48 in a 4-step full-step mode has a 2048-step internal reducer; ten steps a second rotates once in about 3.5 minutes. A stepper does need a short first step, but not the same long wait for every step afterwards.
> The order is the direction. To reverse, run the table backwards: `0x08, 0x04, 0x02, 0x01`. The defines `A`, `B`, `C`, `D` at the top are never used; delete them or write the code with them.

## `Task3/Code/servo.c` - servo, three positions by pulse length

`Embedded/PIC/moter/Task3/Code/servo.c`

```c
        for(i=0;i<50;i++)
        {
    A=1;
    __delay_us(1000);
    A=0;
    __delay_us(19000);

    __delay_ms(250);

     A=1;
    __delay_us(1500);
    A=0;
    __delay_us(18500);

    __delay_ms(250);

    A=1;
    __delay_us(2000);
    A=0;
    __delay_us(18000);

    __delay_ms(250);
    }
```

**The numbers**

| Position | High | Low | Period | Angle (typical) |
|---|---|---|---|---|
| 1 | 1000 us | 19000 us | 20 ms | 0 deg |
| 2 | 1500 us | 18500 us | 20 ms | 90 deg |
| 3 | 2000 us | 18000 us | 20 ms | 180 deg |

At 20 MHz, `Tcy = 200 ns`. `__delay_us(1000)` is 5000 instructions, and the loop around it adds a few hundred cycles per call, so the real pulse is 1 ms **plus** the loop overhead: maybe 1.05 ms. At a servo tolerance of +/- 0.1 ms, the overhead is the error.

> [!warning] One pulse per 20 ms means one position per 20 ms
> The three blocks sit **inside** the same `for(i=0;i<50;i++)`, one after the other. That means 50 pulses of 1 ms, then 50 pulses of 1.5 ms, then 50 pulses of 2 ms, each 20 ms apart. The servo moves slowly: 3 ms of travel over about 3 seconds.
> Common beginner code writes all three pulses in one iteration, so the servo gets three conflicting positions in quick succession and only shakes. This file avoids that by using the `for` loop, and pays with a slow sweep. To **jump** from 0 to 180 fast, send a few pulses at 2 ms and then stop; to **sweep** and stop, send each position for the same number of frames and keep 20 ms between them.

> [!bug] `__delay_us(19000)` overruns at 20 MHz
> `__delay_us` builds a loop for the argument, and a 19000 us argument is 95000 instructions, close to the limit of the loop's 8-bit or 16-bit counters in some XC8 versions. HI-TECH C PRO's `__delay_us` accepts 19000 at 20 MHz, but XC8 may refuse it during the build with "delay too large". Check the compiler message, and if it refuses, count a `for` loop with `__delay_us(100)` inside.
> The safe pattern is one 1 ms pulse for the delay, then a plain loop for the milliseconds.

> [!bug] No `20 ms` pause between the frames
> The 20 ms period has to be the whole frame, not the pulse. The code does `1 ms high + 19 ms low = 20 ms`, correct; but after the 19 ms and the 250 ms wait, the next frame starts about 270 ms after the last. Most hobby servos expect a new pulse every 20 ms, and accept roughly 10-50 ms. At 270 ms the servo gets about 4 updates per second: it moves in jumps and shakes while it tries to hold a position. Reduce the `__delay_ms(250)` or remove it and keep the 20 ms frame.

## What I learned

- I learned that a pin drives a base or a gate, never a motor.
- I learned that an inductive load needs a flyback diode, and that a simulation will never teach me that.
- I learned that a DC motor "speed" needs kHz PWM with a low duty, not a slow blink.
- I learned that wave drive moves one coil at a time, full step drives two, and half step mixes both.
- I learned that a servo wants a 1-2 ms pulse every 20 ms treated separately, and that `__delay_us(19000)` may not build at my clock.
- I learned that the frame period (20 ms) and the wait (250 ms) are two different numbers, and mixing them up makes the servo sluggish.

## Same idea on other boards

- [[8051 - Motors (DC, Stepper, Servo)]]
- [[LPC2148 - PLL, Timer and Servo]]
- [[STM32 - Clock, SysTick and Timers]]
- [[Pico - PWM, ADC and Motors]]

## Key Takeaways

- None of them uses a timer or PWM.
- All three build the pulse with `__delay_us` and all three are Proteus simulations of the pin only, not of the motor.

> [!question] Self-test
> 1. Explain **`Task2/Code/step.c` - stepper, wave drive** in your own words.
> 2. What goes wrong on an MCU when **`Task3/Code/servo.c` - servo, three positions by pulse length** is handled carelessly?
> 3. Give one embedded example of **What I learned**.
> 4. How would you test **Same idea on other boards** on the bench?

## Related

- [[Timers and Counters]]
- [[GPIO]]
- [[Digital Electronics for Firmware]]
- [[PIC - Overview]], [[PIC - Timers, Interrupts and PWM]]
- [[0.Embedded C Index]], [[00 - IoT Journey Index]], [[Same Task on Every Board]]
