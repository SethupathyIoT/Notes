---
title: "8051 - Buttons and Logic Gates"
type: project
tags: [embedded, 8051, at89c51, gpio, button, logic, keil, proteus]
board: "8051 (AT89C51)"
source: "Embedded/8051/Button"
status: done
created: 2026-11-03
difficulty: intermediate
date: 2026-11-05
cssclasses: [lab-note, project-note]
---

# 8051 - Buttons and Logic Gates

> [!abstract] Summary
> Seven programs that read switches on port 2 and light LEDs on port 3.
> They build small digital logic in C: OR, AND, an on/off switch, and a set/reset latch that remembers its state.

## Hardware and wiring

![[Attachments/pull_up_pull_down.png]]

| Signal | Pin | Notes |
|---|---|---|
| Switches sw1-sw6 | P2.0-P2.5 | one side to the pin, the other to GND. Reads `0` when pressed |
| LEDs led1-led3 | P3.0-P3.2 | one side to +5 V through a resistor, the other to the pin |
| `sbit` | `sbit sw1=P2^0;` | names one pin, Keil C51 keyword |

**How it works**, in plain words:

1. Ports 1, 2 and 3 have internal pull-ups. The datasheet says so in the port description. With nothing connected a pin reads `1`. The switch connects the pin to GND, so pressing it makes the pin read `0`.
2. So my code is active low: `sw1==0` means "pressed".
3. Port 0 has no pull-up. I do not use port 0 for switches in these files.
4. Mechanical switch bounce varies by switch and circuit and commonly lasts several milliseconds. A fast polling loop can observe more than one transition during a single press.

> [!warning] No debouncing anywhere
> None of these seven programs waits after it sees a press. Every one of them reads the switch as fast as the loop runs.
> A level-following LED may briefly flicker during bounce. A counter or toggle action can register multiple transitions from one press unless it is debounced.

> [!tip] Write 1 before you read
> On ports 1-3 the internal pull-ups are enabled by writing 1s to the port latch, so the inputs have a high level when the switches are open. Port 0 is open-drain and needs external pull-ups for this use. Writing `P0 = 0xFF;` releases its pins but does not provide pull-ups.
> I also prefer to write the value I am about to read: `sw1 = 1; if (sw1 == 0) ...`. Then the code does not depend on the reset state.

## Project layout

| Task | File under `Embedded/8051/Button/` | What is different |
|---|---|---|
| Task 1 | `Task1/Code/sw.c` | one switch, one LED, read once |
| Task 2 | `Task2/Code/GATE.c` | OR gate, AND gate, one switch clears all |
| Task 3 | `Task3/Code/Objects/gate.c` | two LEDs, each with its own set and reset |
| Task 4 | `Task4/Code/` | no `.c` file |
| Task 5 | `Task5/Code/gate.c` | one light walks past three LEDs |
| Task 6 | `Task6/Code/gate.c` | the same walk, but with OR and AND conditions |
| Task 7 | `Task7/Code/task7.c` | four switches on one LED |

## Task 1: read the switch once

`Embedded/8051/Button/Task1/Code/sw.c`

```c
#include<reg51.h>
	sbit led=P3^0;
	sbit sw=P2^0;
void main()
{

if(sw==0)
	{
		led=0;
	}
	else
	{
		led=1;
	}
}
```

**How it works**

1. `sbit led=P3^0;` and `sbit sw=P2^0;` name one output pin and one input pin.
2. `if(sw==0)` reads bit 0 of port 2. The pressed switch pulls it to GND, so it reads 0.
3. Because the LED is active low, a pressed switch makes the output low and lights the LED; a released switch turns it off.

> [!bug] Not a button program yet
> There is no `while(1)`. The pin is read **once**, then `main()` returns.
> The program samples the switch once. What happens after `main()` returns depends on the compiler's startup/runtime code; do not assume it repeats or continues in a defined way. If the intended behavior is to keep tracking the switch, put the `if/else` inside `while (1)`.

## Task 2: OR and AND gates, plus one "all off" switch

`Embedded/8051/Button/Task2/Code/GATE.c`

```c
#include<reg51.h>
	sbit led1=P3^0;
	sbit led2=P3^1;
	sbit led3=P3^2;

	sbit sw1=P2^0;
	sbit sw2=P2^1;
	sbit sw3=P2^2;
	sbit sw4=P2^3;
	sbit sw5=P2^4;
	sbit sw6=P2^5;

void main()

{
	P3 = 0xFF;

	while(1)
	{
if(sw1==0) //on off
	{
		led1=0;
	}

if(sw2== 0 || sw3 == 0) //or
{
	led2=0;
}
if(sw4== 0 && sw5 == 0)  //and
{
	led3=0;
}

if(sw6==0) // all in 1 sw
{
	led1=1;
	led2=1;
	led3=1;
}
}
}
```

**How it works**

1. `P3 = 0xFF;` leaves the active-low LED pins high, so the LEDs start off.
2. `sw1` sets `led1` on. The code does not turn it off when `sw1` is released; `sw6` is the only reset for all three LEDs.
3. `sw2 || sw3` is the **OR** gate: LED2 turns on when either switch is pressed. The `||` operator stops at the first operand that is true.
4. `sw4 && sw5` is the **AND** gate: LED3 turns on only when both switches are pressed at the same time.
5. `sw6` is the "all off" switch: it drives all three active-low outputs high at the end of the loop, so it wins when several are pressed.

| sw2 | sw3 | LED2 on? |
|---|---|---|
| 0 | 0 | yes |
| 0 | 1 | yes |
| 1 | 0 | yes |
| 1 | 1 | no |

| sw4 | sw5 | LED3 on? |
|---|---|---|
| 0 | 0 | yes |
| 0 | 1 | no |
| 1 | 0 | no |
| 1 | 1 | no |

## Task 3: two lights, each with its own set and reset

`Embedded/8051/Button/Task3/Code/Objects/gate.c`

```c
#include<reg51.h>
	sbit led1=P3^0;
	sbit led2=P3^1;

	sbit sw1=P2^0;
	sbit sw2=P2^1;
	sbit sw3=P2^2;
	sbit sw4=P2^3;
	sbit sw5=P2^4;
	sbit sw6=P2^5;

void main()

{
	P3 = 0xFF;

	while(1)
	{
if(sw1==0) //on off
	{
		led1=0;
	}

if(sw2== 0 || sw3 == 0) //or
{
	led1=1;
}
if(sw4==0)
{
	led2=0;
}
if(sw5 ==0 && sw6 == 0)  //and
{
	led2=1;
}

}
}
```

**How it works**

1. `sw1` turns LED1 on. `sw2` or `sw3` turns it off. The last matching condition leaves the output in that state after you release the switch.
2. `sw4` turns LED2 on. `sw5` **and** `sw6` together turn it off.
3. The order of the `if`s decides a tie. If you hold `sw1` and `sw2` together, the OR test runs after the set test, so `led1` ends off.
4. A real SR latch has one state per pair of inputs. This one is simply "the last `if` in the loop wins".

## Task 5: one light walks past three LEDs

`Embedded/8051/Button/Task5/Code/gate.c`

```c
if(sw1==0)
	{
		led1=0;
	}
if(sw2==0)
	{
		led1=1;
		led2=0;
	}

if(sw3== 0)
{
	led2=1;
	led3=0;
}
if(sw4== 0)
{
	led3=1;
}
```

**How it works**

1. Each `if` drives the active-low output for the next LED low and releases the previous LED output high.
2. So `sw1` shows step 1, `sw2` shows step 2, `sw3` shows step 3, and `sw4` clears the line.
3. Press nothing and nothing changes. The LEDs keep their state because the 8051 port latch retains its last written value.
4. This is a **state machine** in its simplest form: the state is which LED is on, and the switches are the events.

> [!bug] The order of the `if`s matters
> `sw1` and `sw2` are independent, so pressing both runs both branches: the later `sw2` branch turns LED1 off and LED2 on. That is not a state machine; it is two independent `if`s. To make it one, test the switches in a chain or store the state explicitly.

## Task 6: OR and AND move the light

`Embedded/8051/Button/Task6/Code/gate.c`

Same idea as Task 5, but the steps use combined conditions:

| Condition in the code | What it does | Meaning |
|---|---|---|
| `sw1 == 0` | `led1 = 0` | turns LED1 on |
| `sw2 == 0 || sw3 == 0` | `led1 = 1; led2 = 0;` | OR moves the light |
| `sw4 == 0 && sw5 == 0` | `led2 = 1; led3 = 0;` | AND moves the light |
| `sw6 == 0` | `led3 = 1;` | plain clear |

```c
if(sw1==0)
	{
		led1=0;
	}
if(sw2 == 0|| sw3 ==0)
	{
		led1=1;
		led2=0;
	}
if(sw4==0 && sw5==0)
{
	led2=1;
	led3=0;
}
if(sw6== 0)
{
	led3=1;
}
```

**How it works**

1. `sw2` or `sw3` (OR) moves the light from led1 to led2.
2. `sw4` and `sw5` together (AND) move it from led2 to led3.
3. `sw6` turns all active-low LEDs off.
4. Again the `if`s are separate, so two conditions true in the same loop pass both run, and the later one wins.

## Task 7: four switches on one LED

`Embedded/8051/Button/Task7/Code/task7.c`

```c
if(sw1==0) //on off
	{
		led1=0;
	}

if(sw2== 0 ) //or
{
	led1=1;
}
if(sw3== 0)  //and
{
	led1=0;
}

if(sw4==0) // all in 1 sw
{
	led1=1;

}
```

**How it works**

1. `sw1` and `sw3` turn LED1 on. `sw2` and `sw4` turn it off.
2. While a switch is held, its value is written again on every loop. `sw2` wins over `sw1`, `sw3` wins over `sw2`, and `sw4` wins over `sw3`.
3. Release everything and the LED keeps the last value.
4. The comments say `//or` and `//and`, but the code is four separate `if`s and contains no `||` or `&&`.

> [!bug] The comments do not match the code
> The last two comments in `task7.c` say OR and AND, but there is no OR and no AND in the file.
> Fix: either describe the switches ("sw1 and sw3 set, sw2 and sw4 clear") or combine them with `if ((sw1 == 0) || (sw3 == 0)) led1 = 0; if ((sw2 == 0) || (sw4 == 0)) led1 = 1;`.

## Issues found

> [!bug] Task 4 has no source file
> `Button/Task4/Code` holds only `gate.uvproj`, `gate.uvopt` and the Keil GUI file. The `.c` file is not there, so the task cannot be read. The numbering skips from 3 to 5.

> [!bug] One `.c` file is inside `Objects/`
> `Button/Task3/Code/Objects/gate.c` sits with the object files that Keil writes. A clean build can delete them. Move the file up next to `gate.uvproj`.

> [!note] Active-low LED outputs
> `P3 = 0xFF` leaves these LEDs off. Drive a pin low to light its LED and high to turn it off.

## A debounce that works

```c
if (sw1 == 0)            /* pressed */
{
    delay_ms(20);        /* let the 20 ms of bouncing pass */
    if (sw1 == 0)        /* still pressed: a real press */
    {
        led1 = !led1;    /* toggle once */
        while (sw1 == 0);/* wait until the finger leaves */
    }
}
```

The first read detects a low level. The delay is a debounce interval, not a universal switch specification: choose it for the switch and response requirements. The second read confirms the input is still low. Waiting for release makes this example act once per press; a production loop should avoid an unbounded busy wait if other work must continue.

## What I learned

- I learned that a switch pin reads `0` when pressed only if something pulls it up, and on P1-P3 the chip does that itself.
- I learned that `||` in C is a digital OR and `&&` is a digital AND, so logic gates can be written as conditions.
- I learned that one `if` sets a value and another clears it, and the value stays until one of them runs: that is a latch.
- I learned that independent `if`s have no priority, so the last one in the loop wins.
- I learned to debounce a switch with a timing policy suited to the switch and application; 10–20 ms is only a common starting range.
- I learned that an active-low port must be written `0xFF` at power-up, not `0x00`, or the lights start on.

## Same idea on other boards

- [[PIC - LED, Buttons and 7-Segment]]
- [[LPC2148 - GPIO, 7-Segment and Traffic Light]]
- [[STM32 - Bare-Metal GPIO]]
- [[STM32 - EXTI Interrupts]]
- [[Pico - GPIO, Buttons and Interrupts]]
- [[ESP32 - Overview and Projects]]

## Key Takeaways

- Seven programs that read switches on port 2 and light LEDs on port 3.
- They build small digital logic in C: OR, AND, an on/off switch, and a set/reset latch that remembers its state.

> [!question] Self-test
> 1. Explain **Task 1: read the switch once** in your own words.
> 2. What goes wrong on an MCU when **Task 2: OR and AND gates, plus one "all off" switch** is handled carelessly?
> 3. Give one embedded example of **Task 3: two lights, each with its own set and reset**.
> 4. How would you test **Task 5: one light walks past three LEDs** on the bench?

## Related

- [[GPIO]]
- [[Digital Electronics for Firmware]]
- [[Bitwise Operations]]
- [[1.4.Control Flow]]
- [[Interrupts and ISRs]]
- [[State Machines in Firmware]]
- [[8051 - Overview]], [[8051 - LED Patterns]]
- [[0.Embedded C Index]], [[00 - IoT Journey Index]], [[Same Task on Every Board]]
