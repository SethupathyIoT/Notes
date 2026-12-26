---
title: "8051 - Motors (DC, Stepper, Servo)"
type: project
tags: [embedded, 8051, at89c51, gpio, motor, stepper, servo, pwm, keil, proteus]
board: "8051 (AT89C51)"
source: "Embedded/8051/Moter"
status: done
created: 2026-11-03
difficulty: intermediate
date: 2026-11-05
cssclasses: [lab-note, project-note]
---

# 8051 - Motors (DC, Stepper, Servo)

> [!abstract] Summary
> Three motor programs on port 2: a DC motor pulse, a stepper motor in wave drive, and a servo driven by 1-2 ms pulses.
> The lesson is how a pin changes a pulse delay into motor position, and why a driver chip is needed between the pin and the coil.

## Hardware and wiring

![[Attachments/at89c51_pinout.png]]

| Task | Signal | Pin | Drive needed |
|---|---|---|---|
| DC motor | one control output | P2.0 (`sbit M=P2^0;`) | transistor (e.g. BC547) + flyback diode, or a motor driver |
| Stepper | coil A, B, C, D | P2.0, P2.1, P2.2, P2.3 | ULN2003 or L293D, **not** the pin directly |
| Servo | control pulse | P2.0 (`sbit s=P2^0;`) | nothing for the signal, but the servo needs its own 5 V supply |

**How it works**, in plain words:

1. A DC motor turns when current flows. One pin and a delay gives a pulse of current: the motor twitches, runs for the delay, then stops.
2. A stepper motor has several coils. Energise them **in order** and the shaft steps a fixed angle each time. The order `0x01, 0x02, 0x04, 0x08` is **wave drive**: one coil on at a time.
3. A hobby servo reads the **pulse width**, not the pulse count. A pulse near 1.5 ms and a frame near 20 ms are common starting values, but accepted pulse range, center, frame period, and travel vary by model. Follow that servo's data sheet and avoid driving it beyond its limits.

> [!warning] Never drive a motor coil from an AT89C51 port pin
> P1/P2/P3 are specified at 1.6 mA sink current for `VOL ≤ 0.45 V`; the port limit is 15 mA. A stepper coil or DC motor usually needs far more current and can produce an inductive transient when switched. Use a suitable driver and a clamp selected for the circuit.
> The pin controls the driver chip, the driver chip feeds the motor. Do not connect the motor to P2.
> None of my Proteus designs show a driver. A simulation may not model the port's electrical limits, so a simulated motor response does not make direct pin drive valid on hardware; use a suitable driver and clamp.

## Task 1: DC motor pulse

`Embedded/8051/Moter/Task1/Code/dc.c`

```c
#include<reg51.h>
#include<delay.h>
sbit M=P2^0;
void main()
{
	M=1;

	delay(10);
	M=0;

	delay(50);
}
```

**How it works**

1. `M=1` makes P2.0 high.
2. `delay(10)` holds it high for 10 units of the delay function from `delay.h`. The units are not documented in the file, and the source of `delay.h` is not in the 8051 folder, so I cannot say it is 10 ms.
3. `M=0` makes it low, then `delay(50)` waits again.
4. `main()` returns, so there is **no loop**: the motor gets **one** pulse. `delay(50)` after the last write does nothing user-visible.

> [!bug] One pulse, because there is no `while(1)`
> The `delay(50)` at the end only makes sense inside a loop:
> ```c
> while (1)
> {
>     M = 1; delay(10);
>     M = 0; delay(50);
> }
> ```
> That gives 10 units on and 50 off, about 17 % on-time, and the motor runs slowly. This is the simplest PWM: fixed frequency, one fixed duty.

> [!warning] `delay.h` is not in the project
> Several 8051 folders use `#include<delay.h>` and `delay_ms()` / `delay_s()` / `delay_us()` / `delay(, )`. The header is **not** anywhere under `Embedded/8051`, so I cannot show what the numbers mean. It was probably placed in Keil's `INC` folder or next to the project. Check that before you copy a timing from these notes.

## Task 2: stepper motor, wave drive

`Embedded/8051/Moter/Task 2/Code/step.c`

```c
#include<reg51.h>
#include<delay.h>

void main()
{
	while(1)
	{
	P2=0x01;
		delay(1);
	P2=0x02;
		delay(1);
  P2=0x04;
		delay(1);
  P2=0x08;
		delay(1);
	}
}
```

**How it works**

1. P2.0-P2.3 are the four coil drivers A, B, C, D.
2. The pattern walks one "1" along the pins: `0000 0001`, `0000 0010`, `0000 0100`, `0000 1000`, then back to the start. At every moment exactly **one** coil is on. That is **wave drive**.
3. Each step waits one `delay(1)` period.

| Step | P2 | Coil on |
|---|---|---|
| 1 | `0x01` | A |
| 2 | `0x02` | B |
| 3 | `0x04` | C |
| 4 | `0x08` | D |

The other full-step order, `1001, 1100, 0110, 0011`, is **two-phase on** (more torque). The half-step order `A, AB, B, BC, C, CD, D, DA` mixes both and doubles the resolution.

> [!warning] Speed is decided by `delay(1)`
> A 28BYJ-48 stepper with the ULN2003 board steps 64 times per output revolution (with the gear box it is about 2048 steps per turn of the output shaft). If each step costs one delay unit, a "for ever" loop at 1 ms per step turns at about 15 rpm. Change the step delay and the speed changes; make it faster than the motor can follow and the shaft just vibrates.
> I do not know what `delay(1)` means in `delay.h`, so all speeds stay unmeasured.

> [!bug] Only four real steps, all in one direction
> The sequence goes 0x01, 0x02, 0x04, 0x08, then jumps back to 0x01. That is one direction only: the shaft turns the same way for ever. A reverse direction needs the order walked backwards.
> Fix: use a lookup table and walk it forwards or backwards:
> ```c
> const unsigned char wave[4] = {0x01, 0x02, 0x04, 0x08};
> ...
> for (k = 0; k < 4; k++)    { P2 = wave[k]; delay(1); }
> for (k = 3; k >= 0; k--)   { P2 = wave[k]; delay(1); }
> ```

## Task 3: servo motor (named `step.c`)

`Embedded/8051/Moter/Task 3/Code/step.c`

The name says stepper, the code is a servo: three fixed pulse widths inside a 20 ms frame.

```c
#include<reg51.h>
#include<delay.h>
sbit s=P2^0;
void main()
{
	while(1)
	{
	s=1; //0
	delay_ms(1);
	s=0;
	delay_ms(19);
			delay_ms(1000);

	s=1; //90
	delay_us(1500);
	s=0;
	delay_us(18500);

	delay_ms(1000);

  s=1; //180
	delay_ms(2);
	s=0;
	delay_ms(18);
			delay_ms(1000);

	}

}
```

**How it works**

1. `s = 1; delay_ms(1); s = 0; delay_ms(19);` is a 1 ms high pulse and a 19 ms low pulse: one 20 ms frame, 50 Hz. The servo goes to 0 degrees.
2. `delay_us(1500)` high and `delay_us(18500)` low is a 20 ms frame as well, with 1.5 ms high: 90 degrees, the middle.
3. `delay_ms(2)` high and `delay_ms(18)` low: 2 ms high, 20 ms period: the other end, 180 degrees.
4. So the servo moves 0, 90, 180, waits 1 s at each position and repeats.

| Position | High | Low | Period | Duty (PWM) |
|---|---|---|---|---|
| 0 deg | 1.0 ms | 19 ms | 20 ms | 5 % |
| 90 deg | 1.5 ms | 18.5 ms | 20 ms | 7.5 % |
| 180 deg | 2.0 ms | 18 ms | 20 ms | 10 % |

The duty is `high / 20 ms`. The servo maker's typical range is 1-2 ms, and the exact travel differs between models.

> [!bug] One pulse per position, then a 1 s gap
> Servo behavior after pulses stop is model-dependent: some hold torque for a while, some relax, and some return an error. Do not claim every servo releases after a fixed interval. If the application requires continued position control, keep sending valid pulses at the rate specified by the servo manufacturer. Keep any one-second wait outside the pulse frame.
> ```c
> /* hold 90 degrees for one second */
> for (k = 0; k < 50; k++)          /* 50 frames x 20 ms = 1 s */
> {
>     s = 1; delay_us(1500); s = 0;
>     delay_us(18500);
> }
> ```

> [!bug] The 20 ms frames are not exact
> `delay_ms(1)` plus two `delay_ms` calls of 19 and 1000 give a 1.02 s frame, and `delay_ms(2)` plus `delay_ms(18)` gives 20 ms. The 1 ms and 2 ms pulse lengths are near the servo's 0.5 ms resolution, so a small error becomes a small angle error.
> Fix: use a timer for the pulse. The 8051 has two 16-bit timers, and a servo pulse is a classic Timer 0 job:
> ```c
> /* 1 ms tick on Timer 0, 12 MHz crystal, 16-bit mode */
> TMOD = 0x01;
> TH0  = 0xFC;  TL0 = 0x18;   /* 65536 - 1000 = 64536 = 0xFC18 */
> ...
> s = 1;  TR0 = 1;            /* start the pulse */
> /* in the Timer 0 ISR: s = 0; TR0 = 0; and count the frame */
> ```

> [!tip] What `step.c` really changed
> Task 2 `step.c` sends four coils forever. Task 3 `step.c` sends **one** pin three times and waits a second. The name stayed, the practice moved from stepper to servo.

Another "servo" is the second half of my LPC2148 and PIC servo notes; see [[LPC2148 - PLL, Timer and Servo]] and [[PIC - Motors (DC, Stepper, Servo)]] for the timer-based version.

## What I learned

- I learned that a DC motor only needs one pin and a duty: high for a while, low for a while, and the average current sets the speed.
- I learned that a stepper needs an **ordered** pattern on several pins, not one pin, and the order sets the direction.
- I learned that wave drive uses one coil at a time, and that this costs torque but the code is the shortest.
- I learned that a servo is controlled by the **width** of a pulse in a 20 ms frame, not by the number of pulses.
- I learned that a servo must receive a pulse every frame, or it stops holding.
- I learned that software delay loops make the pulse width depend on the compiler and the crystal, and a timer makes it exact.
- I learned that the motor goes through a driver, never through the pin.

## Same idea on other boards

- [[PIC - Motors (DC, Stepper, Servo)]]
- [[LPC2148 - PLL, Timer and Servo]]
- [[STM32 - Clock, SysTick and Timers]]
- [[ESP32 - Overview and Projects]]
- [[Pico - GPIO, Buttons and Interrupts]]

## Key Takeaways

- Three motor programs on port 2: a DC motor pulse, a stepper motor in wave drive, and a servo driven by 1-2 ms pulses.
- The lesson is how a pin changes a pulse delay into motor position, and why a driver chip is needed between the pin and the coil.

> [!question] Self-test
> 1. Explain **Task 2: stepper motor, wave drive** in your own words.
> 2. What goes wrong on an MCU when **Task 3: servo motor (named `step.c`)** is handled carelessly?
> 3. Give one embedded example of **What I learned**.
> 4. How would you test **Same idea on other boards** on the bench?

## Related

- [[Timers and Counters]]
- [[Interfacing Sensors and Displays]]
- [[Digital Electronics for Firmware]]
- [[GPIO]]
- [[8051 - Overview]], [[8051 - LED Patterns]]
- [[0.Embedded C Index]], [[00 - IoT Journey Index]], [[Same Task on Every Board]]
