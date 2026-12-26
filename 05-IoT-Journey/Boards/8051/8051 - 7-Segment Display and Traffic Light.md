---
title: "8051 - 7-Segment Display and Traffic Light"
type: project
tags: [embedded, 8051, at89c51, gpio, seven-segment, multiplexing, traffic-light, keil, proteus]
board: "8051 (AT89C51)"
source: "Embedded/8051/7Seg"
status: done
created: 2026-11-03
difficulty: intermediate
date: 2026-11-05
cssclasses: [lab-note, project-note]
---

# 8051 - 7-Segment Display and Traffic Light

> [!abstract] Summary
> Seven programs that drive a common-cathode 7-segment display from port 2 and pick the digit with port 3.
> They go from one frozen digit to a 4-digit counter, and end with a two-road traffic light whose timers run on the display.

## Hardware and wiring

![[Attachments/seven_segment_map.svg]]

| Signal | Pin | Notes |
|---|---|---|
| Segments a-g | P2.0-P2.6 | through one resistor each. 1 = segment on (common cathode) |
| dp | P2.7 | the decimal point, the 8th bit |
| Digit select (Tasks 4-7 passengers and test.c) | P3.0-P3.3 | with one bit low the display reads "\u2013", which looks like a dark digit |
| Digit select (Task 2) | P3.0, P3.1 | two buttons, not digit select |

**How it works**, in plain words:

1. A common-cathode 7-segment **display** has one cathode per digit, shared by its seven segments.
2. Write the segment pattern to port 2. `0x3F` is `0011 1111`: segments a, b, c, d, e, f are on, g is off, and the display shows `0`.
3. If several digits share port 2, light one at a time: turn it on, wait a few ms, turn it off, turn the next one on. Above about 50 Hz (20 ms per round) the eye sees them all lit. That is **multiplexing**.
4. One round of the code costs more than the `delay()` call it names. 4 digits x two 10 ms waits is 80 ms per round, near 12 Hz. Some flicker is normal for these files.

> [!warning] Which pin selects a digit?
> On the AT89C51 the datasheet gives `P3.6` and `P3.7` other uses too: the external write and read strobes. For plain digit select they work as ordinary I/O, but check the wiring before you trust `P3=0x07`.

## Task 1: one digit, then all digits

`Embedded/8051/7Seg/Task1/Code/task1.c`

```c
#include<reg51.h>

void delay();
void main()
{
int a[]={0x3F,0x06,0x5B,0x4F,0x66,0x6D,0x7D,0x07,0x7F,0x6F};
int i;
	while(1)
	{
		for(i=0;a[i]!='\0';i++)
		{
			P2=a[i];
			delay();
			if(i>9)
			{
				i=0;
			}

		}
	}
}
void delay()
{
	int i,j;
	for(i=0;i<300;i++)
		{
			for(j=0;j<300;j++);
		}
}
```

**The segment table**

| Digit | Array | Segments a b c d e f g | Hex |
|---|---|---|---|
| 0 | `a[0]` | 1 1 1 1 1 1 0 | `0x3F` |
| 1 | `a[1]` | 0 1 1 0 0 0 0 | `0x06` |
| 2 | `a[2]` | 1 1 0 1 1 0 1 | `0x5B` |
| 3 | `a[3]` | 1 1 1 1 0 0 1 | `0x4F` |
| 4 | `a[4]` | 0 1 1 0 0 1 1 | `0x66` |
| 5 | `a[5]` | 1 0 1 1 0 1 1 | `0x6D` |
| 6 | `a[6]` | 1 0 1 1 1 1 1 | `0x7D` |
| 7 | `a[7]` | 1 1 1 0 0 0 0 | `0x07` |
| 8 | `a[8]` | 1 1 1 1 1 1 1 | `0x7F` |
| 9 | `a[9]` | 1 1 1 1 0 1 1 | `0x6F` |

Bit order is `dp g f e d c b a`. `0x7F` lights segments a–g and leaves the decimal point off; `0xFF` also lights the decimal point.

> [!bug] The loop has no end point
> `a[i]!='\0'` is looking for a zero byte. The array has no zero: `0x3F` down to `0x6F` are all non-zero. So the loop runs past `a[9]` into RAM, and port 2 shows garbage numbers until `i` happens to hit a byte from zero.
> `if(i>9){i=0;}` sits inside the loop body, after the array read. It cannot stop a read that already happened.
> Fix: `for (i = 0; i < 10; i++)` and delete the `if`.

## Task  2: your own counter, two buttons

`Embedded/8051/7Seg/Task2/Code/task2.c`

```c
#include<reg51.h>
sbit sw1=P3^0;
sbit sw2=P3^1;
void delay();
void main()
{
	int b=0,i=0;
int a[]={0x3F,0x06,0x5B,0x4F,0x66,0x6D,0x7D,0x07,0x7F,0x6F};
while(1)
{
	if(sw1==0)
	{
		b++;
		delay();
	}
	if(sw2==0)
	{
		i=b--;
		delay();
	}
		P2=a[i];

}
}
```

**How it works**

1. `sw1` increments `b`, the value, and `sw2` sets the index `i` to it and decrements `b` afterwards.
2. `P2=a[i]` writes the segment code for `i`.
3. `b` is the value during the press, `i` is the value shown after the release. Two variables for one thing.

> [!bug] Out of range and negative values
> Press `sw1` eleven times and `a[i]` reads `a[10]`, which is past the end of the array. Press `sw2` when `b` is 0. then `b--` leaves `i` negative and it reads `a[-1]`. Neither is checked  to.
> That memory is not a number's, and what it shows is not a number station.
> Fix: `b = (b + 1) % 10;` for the up. and `if (b > 0) b--;` for the down. One variable is enough: drop `i` and write `P2 = a[b];`.

## Task 3: two digits, unfinished

`Embedded/8051/7Seg/Task3/Code/task3.c`

The file declares one array `a[]` (common cathode), a second `b[]` (common anode), a `count`, a `ten`, a `one`, and `s1`/`s2` on P3.0/P3.1. The `while(1)` writes only:

```c
	while(1)
	{

			s1 = 1; s2 = 0;
			P2 = a[1];        // Use a[one] for standard 00-99
		}

}
		}
```

**What is wrong**

1. The braces do not match: the `while(1)` closes early enough for the file to end with two closers that do not belong.
2. The output never changes: `s1 = 1; s2 = 0;` and `a[1]` are writes, there is no counter loop, no `ten` digit, no second display in the loop.
3. `s1` and `s2` are declared `sbit` on pins of P3, but then the file also writes `P2 = a[1]`. The display select and the segment data are not set up  as  two digits.
4. `count`, `ten`, `one`, `b[]` and `i` are declared and never used.

It is a first attempt at two-digit multiplexing. Use Task 4 as the working base.

## Task 4: fixed "24" with multiplexing

`Embedded/8051/7Seg/Task4/Code/task4.c`

```c
#include <reg51.h>
void delay();

void main()
{
    int a[] = {0x3F, 0x06, 0x5B, 0x4F, 0x66, 0x6D, 0x7D, 0x07, 0x7F, 0x6F};

    while(1)
    {

            P3=0X02;
            P2 = a[2];
			      delay();
			      P3=0X01;
			      P2 = a[4];
			      delay();
}

		}

void delay()
{
    int i, j;
    for(i=0; i<20; i++)
        for(j=0; j<20; j++);
}
```

**How it works**

1. `P3=0x02` is `0000 0010`: bit 1 is high and bit 0 is low. If a low digit-select pin enables the digit, this selects the **ones** digit. Port 2 gets `a[2]` = `0x5B` = "2".
2. `delay()` holds it for a moment.
3. `P3=0x01` clears that select and makes bit 0 high: the **tens** digit. Port 2 gets `a[4]` = `0x66` = "4".
4. The loop goes back, so the two digits alternate fast and the eye reads "24".

> [!bug] "24" on a two-digit display, or "42"?
> The tens of a display usually go on the left. The left display position is normally digit 1. Here digit 1 gets `a[4]`, and digit 2 gets `a[2]`.
> If your Proteus wiring has position 1 on the left, the display reads **42**, not 24.
> Fix: `P3 = 0x02; P2 = a[4];` for the tens, then `P3 = 0x01; P2 = a[2];` for the ones. Or swap the display order in the schematic.

> [!tip] Two numbers, no loop index
> This program writes the two numbers itself. The next step is to put them in variables and let `one = i % 10;` and `ten = i / 10;` fill them.

## Task 5: count 00 to 99

`Embedded/8051/7Seg/Task5/Code/task5.c`

```c
#include <reg51.h>
void delay();

void main()
{
    int a[] = {0x3F, 0x06, 0x5B, 0x4F, 0x66, 0x6D, 0x7D, 0x07, 0x7F, 0x6F};

    int i,j,b;

    while(1)
    {

			for(i=0;i<=99;i++)
			{

		int one=i%10;
		int ten=i/10;

				for(j=0;j<100;j++)
				{
            P3=0X02;
            P2 = a[ten];
			      delay();
			      P3=0X01;
			      P2 = a[one];
			      delay();
}
}
		}
	}

void delay()
{
    int i, j;
    for(i=0; i<20; i++)
        for(j=0; j<20; j++);
}

```

**How it works**

1. `for(i=0;i<=99;i++)` is the number to show.
2. `one = i % 10;` is the last digit, `ten = i / 10;` is the first. `i=37` gives `one=7`, `ten=3`.
3. The inner `for(j=0;j<100;j++)` repeats the digit scan 100 times, so "37" stays on the display long enough to read before the next number goes out  on it.
4. Each scan: tens digit with `P3=0x02`, then ones digit with `P3=0x01`.

| Item | What it means |
|---|---|
| one digit | `delay()` is about 400 empty passes |
| one scan (two digits) | about 800 passes, probably 1-3 ms |
| one number shown | 100 scans, about 0.1-0.3 s |
| count from 00 to 99 | 10-30 s |

These numbers are estimates. Only the oscilloscope on a real board knows the truth.

> [!bug] The digit pins do not match Task 4
> Task 4 sends `P3=0x02` to the tens digit and `P3=0x01` to the ones digit. Task 5 does the opposite: `0x02` gets `a[ten]` and `0x01` gets `a[one]`.
> The code will run, but the display shows numbers mirrored. `23` appears as `32`. Pick one assignment and keep it.

## Task 6: two-road traffic light

`Embedded/8051/7Seg/Task6/Code/task6.c` (124 lines, the longest in this folder)

| Signal | Pin |
|---|---|
| red (road 1) | P1.0 |
| organ (road 1) | P1.1 (`org`) |
| gre (road 1) | P1.2 |
| red1 (road 2 cross) | P1.3 |
| org1 (road 2 cross) | P1.4 |
| gre1 (road 2 cross) | P1.5 |
| 7-segment data | P2 |
| digit select | P3.0 tens, P3.1 ones |

The display part of the file:

```c
sbit red=P1^0;
sbit org=P1^1;
sbit gre=P1^2;
sbit red1=P1^3;
sbit org1=P1^4;
sbit gre1=P1^5;

void main()
{
	int i,j;
  int a[] = {0x3F, 0x06, 0x5B, 0x4F, 0x66, 0x6D, 0x7D, 0x07, 0x7F, 0x6F};

		P1=0x00;
    while(1)
    {
			for(i=0;i<=30;i++)
			{
				      int one=i%10;
	  							int ten=i/10;

        gre = 1; red1 = 1;
        red = 0; org = 0; org1 = 0; gre1 = 0;
				for(j=0;j<30;j++)
				{
            P3=0X02;      // print 0 to 30 sec
            P2 = a[ten];
			      delay_ms(10);
			      P3=0X01;
			      P2 = a[one];
			      delay_ms(10);
				}
			}
      ...
```

**How it works**

1. `P1=0x00;` sends all six lamp pins low. With the lamps wired from +5 V to the pin that is "all on", then the phase lines below set the real pattern.
2. The outer loop `for(i=0;i<=30;i++)` is the number on the display.
3. The inner loop `for(j=0;j<30;j++)` repeats the two-digit scan 30 times for each number.
4. One number, then, lasts `j_max × 2 × delay_ms(10)` = `30 × 2 × 10 ms` = **600 ms**.
5. So "0 to 30" on the display takes 30 x 600 ms = **18 s**, not 30 s. The comment `// print 0 to 30 sec` is about the number, not the seconds.

| Phase in the file | Lamps set high | Display numbers | One number lasts |
|---|---|---|---|
| green road 1 | `gre`, `red1` | 0 to 30 | 600 ns (30 x 2 x 10 ms) |
| orange road 1 | `gre`, `org`  |
0 to 5 | 800 ms (40 x 2 x 10 ms) |
| red road 1, green road 2 | `red`, `gre1` | 0 to 5 | 800 ms |
| (same code repeated) | `red`, `gre1`, `red1 = 0` | 0 to 5 | 800 ms |
| orange road 2 | `gre1`, `org1` | 0 to 5 | 800 ms |

> [!bug] Only one direction is written, and one phase is missing
> The first block sets `gre` and `red1`: road 1 green, road 2 red. Good.
> The second block sets `gre` and `org` **at the same time**: green and orange on road 1 both on. Road 1 green should be turned off with `gre = 0;`, and road 2 stays red.
> The third and fourth blocks are identical, so the same phase runs twice.
>`org1 = 1` comes on but `gre1` is already high, and then the loop restarts. Road 2 green -> orange -> red never happens, and road 1 never turns orange after red.
> Fix: write all six lamps in each phase, not zero or a subset.

> [!bug] The "30 second" delay is a comment
> The intended 30 s green phase is in the file as `//delay_ms(30000);// 30 sec gre` (comment with a typo). With `delay.h` it may block the display for a whole 30 s, or it may time out early. Either way it is deleted from the traffic cycle.
> Because of it the phase length is 6 x 800 ms = 4.8 s per number, and the whole phase is 0.6 s x 31 = 18.6 s, as the table shows.

## The phases as a state machine

```mermaid
stateDiagram-v2
    [*] --> Road1Green
    Road1Green: road 1 green / road 2 red (18.6 s)
    Road1Green --> Road1Orange: 18.6 s
    Road1Orange: road 1 orange / road 2 red (4.8 s)
    Road1Orange --> Road2Green: 4.8 s
    Road2Green: road 1 red / road 2 green (18.6 s)
    Road2Green --> Road2Orange: 18.6 s
    Road2Orange: road 1 red / road 2 orange (4.8 s)
    Road2Orange --> Road1Green: 4.8 s
```

The long string of loops is this diagram written flat. See [[State Machines in Firmware]] for a `switch(state)` version.

## Task 7: four digits, 0 to 9999

`Embedded/8051/7Seg/Task7/Code/task.c`

```c
#include <reg51.h>
void delay();

void main()
{
    char e[] = {0x3F, 0x06, 0x5B, 0x4F, 0x66, 0x6D, 0x7D, 0x07, 0x7F, 0x6F};
  int i,j;
    while(1)
		{

	for(i=0;i<9999;i++)
	{
		int one=(i/1)%10;
	  int ten=(i/10)%10;
	  int hun=(i/100)%10;
	  int th=(i/1000)%10;
		for(j=0;j<5;j++)
		{

		P3=0X07;
		P2=e[one];
		delay();

		P3=0X0B;
		P2=e[ten];
		delay();

		P3=0X0D;
		P2=e[hun];
		delay();

		P3=0X0E;
		P2=e[th];
		delay();
		}
	}

	}
	}
```

**How it works**

1. `one = (i/1)%10`, `ten = (i/10)%10`, `hun = (i/100)%10`, `th = (i/1000)%10`. The divisions shift the number, and `%10` keeps the last digit. `i=1234` gives 4, 3, 2, 1.
2. The digit select runs with **one bit low** each time: `0x07` = `0000 0111` (bit 3 low), `0x0B` (bit 2), `0x0D` (bit 1), `0x0E` (bit 0). That fits a display whose common pins are active low and pulled up by P3.
3. `for(j=0;j<5;j++)` repeats the four digits five times per number.

| Item | Value |
|---|---|
| delay() loops | 30 x 30 = 900 empty passes |
| one digit | ~1 ms (guess) |
| one round of 4 digits | ~4 ms (guess) |
| one number | 5 rounds, ~20 ms (guess) |
| 9999 numbers | ~200 s (guess) |
| refresh rate | 1 round in 4 ms = 250 Hz, no visible flicker at that rate |

## `7Seg/test/test.c`: six digits

```c
    int a[] = {0x3F, 0x06, 0x5B, 0x4F, 0x66, 0x6D, 0x7D, 0x07, 0x7F, 0x6F};
			int i,j;
				int one;
				int ten;
				int hun;
				int tho;
				int lck;
			int tl;
			while(1)
			{

				for(i=0;i<999999;i++)
				{
					delay_ms(10);
				one=(i/1)%10;
				ten =(i/10)%10;
				hun=(i/100)%10;
				tho=(i/1000)%10;
				lck=(i/10000)%10;
				tl= (i/100000)%10;

        P3=0xDF;  //one
				P2=a[one];
				delay_ms(5);

				P3=0xEF;   //ten
				P2=a[ten];
				delay_ms(5);

				P3=0xF7;  //hun
				P2=a[hun];
				delay_ms(5);

				P3=0xFB;  //th
				P2=a[tho];
				delay_ms(5);

					P3=0xFD;  //lc
				P2=a[lck];
				delay_ms(5);

								P3=0xFE;  //ten th
				P2=a[tl];
				delay_ms(5);

			}
}
			}
```

**How it works**

1. Six digits, 000000 to 999999, with one bit low on P3: `0xDF` (`1101 1111`), `0xEF`, `0xF7`, `0xFB`, `0xFD`, `0xFE`.
2. `delay_ms(10)` at the top of the loop then `delay_ms(5)` after each digit. The 10 ms has no job: the last digit waits 5 ms, then the loop waits another 10 ms before the first digit is written again.

> [!bug] Two timing problems
> (a) `delay_ms(10)` once per number makes the counter slow and has no job in the scan.
> (b       ) The counter never reaches 999999: `for(i=0;i<999999;i++)` stops at 999998, and the number rolls back to 000000.
> Fix: delete the `delay_ms(10)`, use `i <= 999999` or `i < 1000000`, and `i = (i + 1) % 1000000;`.

## `7Seg/Task7/Code/test.c`: unfinished

```c
			for(i=0;i<=99;i++)
			{

		int one=i%10;
		int ten=i/10;
		int td=i/bg
		int fd=
				for(j=0;j<10;j++)
{
            P3=0X08;
```

Four things stop the compiler:

1. `int td=i/bg` has no semicolon, and `bg` is not declared anywhere.
2. `int fd=` has no value, then a `for` on the same line.
3. `P3=0x08` follows the two-digit list of `0x02`/`0x01`, so the display order is gone.
4. This file is named `test.c` and `7Seg/test/test.c` also exists, so it is easy to open the wrong one.

> [!bug] Two `test.c` files
> `7Seg/Task7/Code/test.c` (broken) and every project for 4 digits also has `7Seg/test/test.c` (6 digits, works). Rename the 4-digit draft to `four.c` or delete it.

## What I learned

- I learned that a 7-segment byte is seven bits: bit 0 to a, bit 1 to b, up to bit 6 to g, and bit 7 is the dot.
- I learned that `0x7F` displays 8 with the decimal point off; `0xFF` lights the decimal point too.
- I learned that `while (a[i] != '\0')` works only if the array has a zero in it. A digit table of 0 to 9 does not. Use a count.
- I learned that multiplexing means "one digit at a time, fast": the select pins move the digit,  the segment pins move every digit in step.
- I learned that the first error in a C file with broken braces is rarely

## Same idea on other boards

- [[PIC - LED, Buttons and 7-Segment]]
- [[LPC2148 - GPIO, 7-Segment and Traffic Light]]
- [[Pico - 7-Segment and LED Patterns]]
- [[ESP32 - Overview and Projects]]
- [[8051 - LED Patterns]]

## Key Takeaways

- Seven programs that drive a common-cathode 7-segment display from port 2 and pick the digit with port 3.
- They go from one frozen digit to a 4-digit counter, and end with a two-road traffic light whose timers run on the display.

> [!question] Self-test
> 1. Explain **Task  2: your own counter, two buttons** in your own words.
> 2. What goes wrong on an MCU when **Task 3: two digits, unfinished** is handled carelessly?
> 3. Give one embedded example of **Task 4: fixed "24" with multiplexing**.
> 4. How would you test **Task 5: count 00 to 99** on the bench?

## Related

- [[GPIO]]
- [[Timers and Counters]]
- [[Interfacing Sensors and Displays]]
- [[State Machines in Firmware]]
- [[1.4.Control Flow]], [[Arrays in C]]
- [[8051 - Overview]], [[8051 - LED Patterns]], [[8051 - Buttons and Logic Gates]]
- [[0.Embedded C Index]], [[00 - IoT Journey Index]], [[Same Task on Every Board]]
