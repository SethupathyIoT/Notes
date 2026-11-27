---
title: "8051 - LED Patterns"
type: project
tags: [embedded, 8051, at89c51, gpio, led, keil, proteus]
board: "8051 (AT89C51)"
source: "Embedded/8051/LED"
status: done
created: 2026-11-03
difficulty: intermediate
date: 2026-11-05
cssclasses: [lab-note, project-note]
---

# 8051 - LED Patterns

> [!abstract] Summary
> Six small programs that write different patterns to P2. Whether a high or low pin level lights an LED depends on the wiring.
> They teach me the first two things of every microcontroller: how a pin drives an LED, and how one byte `0xAA` becomes eight pin states.

## Hardware and wiring

![[Attachments/led_wiring.svg]]

| Signal | Pin | Notes |
|---|---|---|
| LED 0 | P2.0 | `sbit LED = P2^0;` in `led1.c` and `led.c` |
| LEDs 0-7 | P2.0-P2.7 | `P2 = 0xAA;` writes all eight at once |
| LED anode | 5 V (source wiring) or P2.x (sink wiring) | see the image above |
| Resistor | Calculate for the LED and port-current limit; one per LED | limits current; see the data-sheet limit below |

**How it works**, in plain words:

1. To turn an LED **on**, the pin must be at `1` for source wiring (chip gives current) and at `0` for sink wiring (chip takes current).
2. The AT89C51 data sheet guarantees `VOL ≤ 0.45 V` at a sink current of 1.6 mA on P1/P2/P3 (3.2 mA on P0); it does not guarantee that voltage at 7.7 mA. The listed source-current condition is 60 µA at `VOH ≥ 2.4 V`, so use a suitable driver for higher LED current.
3. The wiring decides the meaning of 1 and 0, so read the `.pdsprj` before you trust the words "on" and "off" below. Every program here writes one byte to the whole port, and that is the main lesson.
4. The 10 mA per-pin and 15 mA per P1/P2/P3 port values are maximum limits, not recommended operating targets. With a red LED near 2 V and a 2.2 kΩ resistor, the approximate sink current is `(5 V - 0.45 V - 2 V) / 2.2 kΩ ≈ 1.16 mA`. Check the actual LED forward voltage and keep the total port current within the data-sheet limit. Use an external driver for higher current.

| Bit | P2.7 | P2.6 | P2.5 | P2.4 | P2.3 | P2.2 | P2.1 | P2.0 |
|---|---|---|---|---|---|---|---|---|
| Bit of `0xAA` | 1 | 0 | 1 | 0 | 1 | 0 | 1 | 0 |
| Pin | P2.7 | P2.6 | P2.5 | P2.4 | P2.3 | P2.2 | P2.1 | P2.0 |

## Task 1: one LED on and off

`Embedded/8051/LED/task1/Code/led.c`

```c
#include<reg51.h>
sbit LED=P2^0;
void delay();
void main()
{
	LED=1;
	delay();
	LED=0;
	delay();
}
void delay()
{
	int i,j;
	for(i=0;i<=300;i++)
	{
		for(j=0;j<=300;j++);
	}
}
```

`Embedded/8051/LED/CODE/led1.c` is the same file. `Embedded/8051/LED/CODE/LED.c` does the same with the whole byte `P2=0X01;` instead of one bit.

**How it works**

1. `sbit LED=P2^0;` makes `LED` a one-bit name for pin P2.0. Writing `LED=1;` changes only bit 0 of port 2.
2. `LED=1;` then `delay()` holds P2.0 high. With active-low sink wiring this turns the LED off; with source wiring it requests the LED on, subject to the port's limited source current.
3. `LED=0;` then `delay()` holds P2.0 low. With active-low sink wiring this turns the LED on, within the port's current limits.
4. `main()` returns after that.
5. `delay()` is two nested loops of 301 steps each, about 90 000 empty passes.

> [!bug] No loop
> There is no `while(1)`. After one on/off cycle `main()` returns. What happens next depends on the start-up code that Keil puts after `main()`.
> In Proteus the LED may look steady because the repeat is very fast, but the program is not a blink. Fix: put the four lines inside `while(1) { ... }`.

> [!warning] The delay is not 1 second
> `300 x 300` loops are not calibrated. With a 12 MHz crystal one machine cycle is 12 clocks = 1 us, but one loop pass is several
> cycles plus the `int` range code. Nobody can say the blink is 1 s without measuring it.

## Task 2: one LED of the port

`Embedded/8051/LED/Task2/code/led2.c`

```c
#include<reg51.h>
void delay();
void main()
{
	P2=0x01;
	delay();
	P2=0x00;
	delay();
}
```
(same `delay()` as Task 1)

**How it works**

1. `P2=0x01;` writes 0000 0001 to port 2: P2.0 is high and the other bits are low. Which LEDs light depends on the wiring polarity.
2. `delay();` waits.
3. `P2=0x00;` clears all eight pins.
4. Also no loop.

## Task 3: alternate pattern 0xAA / 0x55

`Embedded/8051/LED/Task3/Code/led.c`

```c
#include<reg51.h>
void delay();
void main()
{
	P2=0xAA;
	delay();
	P2=0x55;
	delay();
}
```

| Write | Binary | Pins high (source) | Pins low (sink) |
|---|---|---|---|
| `0xAA` | 1010 1010 | P2.7, P2.5, P2.3, P2.1 | P2.6, P2.4, P2.2, P2.0 |
| `0x55` | 0101 0101 | P2.6, P2.4, P2.2, P2.0 | P2.7, P2.5, P2.3, P2.1 |

`0x55` is the 8-bit complement of `0xAA`. The writes alternate which four pin levels are high; the corresponding LEDs' on/off pattern depends on whether they are wired active-high or active-low.

## Task 4 and Task 5: 0xCC/0x33 and 0x0F/0xF0

`Embedded/8051/LED/Task4/Code/task4.c`

```c
#include<reg51.h>
void delay();
void main()
{
	P2=0xCC;
	delay();
	P2=0x33;
	delay();
}
```

`Embedded/8051/LED/Task5/Code/task5.c` (`task5.c` also sits in `LED/Task4/Code/` and is identical):

```c
#include<reg51.h>
void delay();
void main()
{
	P2=0x0F;
	delay();
	P2=0xF0;
	delay();
}
```

| Write | Binary | Pins in 1 |
|---|---|---|
| `0xCC` | 1100 1100 | 7, 6, 3, 2 |
| `0x33` | 0011 0011 | 5, 4, 1, 0 |
| `0x0F` | 0000 1111 | low nibble: 3, 2, 1, 0 |
| `0xF0` | 1111 0000 | high nibble: 7, 6, 5, 4 |

## Task 6

`Embedded/8051/LED/Task 6/Code/task6.c` is **empty** (a Keil project was created, no code written). Not written yet.

> [!tip] One line that repeats forever
> `while(1) { P2 = 0xAA; delay(); P2 = 0x55; delay(); }` repeats the two pin-state patterns. The visible LED pattern depends on the circuit wiring. Every pattern in this note only needs the `while(1)` wrapper to repeat.

## Issues found

> [!bug] `main()` returns in every file
> All five programs finish after one or two writes, because nothing repeats. Add `while(1)` around the body.
> With the Keil C51 start-up code, the code after `main()` usually runs `while(1)` itself, so what I see in Proteus can look like a blink with a random timing. Do not depend on that.

> [!bug] `LED/task1/Code/led.c` and `LED/CODE/led1.c` are the same file
> Same code, two folders, two names. Pick one and delete the other, or the next reader will think there are two different examples.

> [!bug] `LED/Task2/design/ES.c` is empty
> A leftover from creating the Keil project. Delete it or write the Task 2 code there.

## What I learned

- I learned that `sbit LED=P2^0;` changes one pin, while `P2=0x01;` writes the whole port. A pin level lights an LED only according to its wiring polarity.
- I learned that each bit of a hex number is one pin, so `0xAA` and `0x55` make a checkerboard.
- I learned that `~0xAA` is `0x55` in 8 bits, and that the pair alternates high and low pin levels.
- I learned that 8051 pins sink more current than they source, so the LED cathode usually goes to the pin.
- I learned that a program without a loop is not a working firmware.

## Same idea on other boards

- [[PIC - LED, Buttons and 7-Segment]]
- [[LPC2148 - GPIO, 7-Segment and Traffic Light]]
- [[STM32 - Bare-Metal GPIO]]
- [[STM32 - Arduino-Style GPIO Driver]]
- [[Pico - 7-Segment and LED Patterns]]
- [[ESP32 - Overview and Projects]]

## Key Takeaways

- Six small programs that light eight LEDs on port 2 with different patterns.
- They teach me the first two things of every microcontroller: how a pin drives an LED, and how one byte `0xAA` becomes eight pin states.

> [!question] Self-test
> 1. Explain **Task 2: one LED of the port** in your own words.
> 2. What goes wrong on an MCU when **Task 3: alternate pattern 0xAA / 0x55** is handled carelessly?
> 3. Give one embedded example of **Task 4 and Task 5: 0xCC/0x33 and 0x0F/0xF0**.
> 4. How would you test **Task 6** on the bench?

## Related

- [[GPIO]]
- [[Bitwise Operations]]
- [[Digital Electronics for Firmware]]
- [[1.4.Control Flow]]
- [[8051 - Overview]]
- [[0.Embedded C Index]], [[00 - IoT Journey Index]], [[Same Task on Every Board]]
