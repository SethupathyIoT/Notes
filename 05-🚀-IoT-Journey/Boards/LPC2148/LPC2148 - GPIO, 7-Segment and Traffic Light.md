---
title: "LPC2148 - GPIO, 7-Segment and Traffic Light"
type: project
tags: [embedded, lpc2148, gpio, led, button, seven-segment, multiplexing, traffic-light]
board: "LPC2148"
source: "Embedded/LPC"
status: done
created: 2026-11-03
difficulty: intermediate
date: 2026-11-05
cssclasses: [lab-note, project-note]
---

# LPC2148 - GPIO, 7-Segment and Traffic Light

> [!abstract] Summary
> LED blinking, two button programs, a 0-9 counter on one 7-segment digit, a 0-99 counter on two multiplexed digits, and an unfinished traffic light.
> They teach the four GPIO registers (`IODIR0`, `IOSET0`, `IOCLR0`, `IOPIN0`) and display multiplexing.

## Hardware and wiring

| Signal                      | Pin              | Notes                                                                      |
| --------------------------- | ---------------- | -------------------------------------------------------------------------- |
| LED (`LED/TASK1`)           | P0.0             | P0.0-P0.3 are set as outputs, only P0.0 is used                            |
| LEDs (`LED/TASK2`)          | P0.0-P0.11       | 12 outputs, all switched together                                          |
| Button (`button1.c`)        | P0.0, input      | reads 0 when pressed (active-low)                                          |
| LED (`button1.c`)           | P0.1             |                                                                            |
| Inputs A and B (`orgate.c`) | P0.0, P0.1       | read 1 when pressed (active-high)                                          |
| LED (`orgate.c`)            | P0.2             |                                                                            |
| Segments a-g, dp            | P0.0-P0.7        | a = P0.0 ... g = P0.6, dp = P0.7. A 1 turns a segment on (common cathode). |
| Digit select                | P0.14, P0.15     | P0.14 is high in the ones phase, P0.15 in the tens phase                   |
| Red, orange, green LEDs     | P0.7, P0.8, P0.9 | `mic.c` only. P0.7 is also the dp segment pin.                             |

Proteus designs (simulation projects) in these folders:

- `LED/TASK1/led.pdsprj` loads `led1.hex`. `LED/TASK2/dia.pdsprj` loads `BARHRAPH.hex` and uses an LED bar-graph part.
- `7seg/diafinal.pdsprj` has one common-cathode digit and loads `fixed.hex` (built from `7seg/main.c`).
- `7seg/double 7 seg/dia for 0 to 99.pdsprj` has a 2-digit common-cathode display (`7SEG-MPX2-CC`) and loads `DOUBLE/seg.axf`.
- `BUTTON1` and `7seg/Trafic` have no Proteus design.

![[Attachments/led_wiring.svg|450]]

## LED/TASK1: blink once

`Embedded/LPC/LED/TASK1/led.c`

```c
#include<lpc214x.h>
#include"delay.h"
int main()
{
IODIR0=0X0000000F;
IOSET0=(1<<0);
delay(1);
IOCLR0=(1<<0);
delay(1);
}
```

**How it works**

1. `IODIR0=0X0000000F;` makes P0.0-P0.3 outputs (0xF is binary 1111).
2. `IOSET0=(1<<0);` drives P0.0 high, so the LED turns on.
3. `delay(1);` waits 1 s with Timer0 (from `delay.h`, at PCLK = 15 MHz).
4. `IOCLR0=(1<<0);` drives P0.0 low, so the LED turns off. Then it waits 1 s again.
5. `main()` then ends. There is no `while(1)`, so the LED blinks only once.

The folder has two Keil projects for the same `led.c`. `led1.uvproj` includes `Startup.s`. `LED.uvproj` does not, so it skips the PLL setup that `delay.h` expects. The Proteus design loads `led1.hex`.

## LED/TASK2: all 12 LEDs on, then off

`Embedded/LPC/LED/TASK2/MAIN.c`

```c
#include<lpc214x.h>
void delay()
{
int i,j;
for(i=0;i<100;i++)
{
for(j=0;j<=400;j++);
}
}
int main()
{
IODIR0 =  0X00000FFF;
IOSET0  = 0X00000FFF;
delay();
IOCLR0  = 0X00000FFF;
delay();
}
```

**How it works**

1. `IODIR0 = 0X00000FFF;` makes P0.0-P0.11 outputs (12 bits set).
2. `IOSET0 = 0X00000FFF;` turns all 12 LEDs on.
3. `delay()` is a software loop: 100 x 401 empty passes. Its length depends on the CPU clock and the compiler.
4. `IOCLR0 = 0X00000FFF;` turns all 12 LEDs off, then it waits again.
5. There is no `while(1)`, so this happens only once.

The Keil project is named `BARHRAPH` (bar graph) because the Proteus design uses an LED bar-graph part. The code does not make a moving bar. It turns all 12 pins on and off once. The Keil project is also set to the LPC2138, not the LPC2148.

> [!tip] Software delay loops
> A `for` loop delay changes when the clock or the compiler settings change. An optimizing compiler may even remove an empty loop, because it has no visible effect. A `volatile` loop counter stops that (see [[Type Qualifiers: const, volatile, restrict]]). For an exact time, use a timer, like `delay.h` does.

## Button: LED follows an active-low button

`Embedded/LPC/BUTTON1/button1.c`

```c
#include<lpc214x.h>
int main()
{
IODIR0|=(1<<1);
IODIR0&=~(1<<0);
while(1)
{
    if((IOPIN0 & (1<<0))==0)
    {
    IOSET0=(1<<1);
    }
    else
    {
    IOCLR0=(1<<1);
    }
}
}
```

**How it works**

1. `IODIR0|=(1<<1);` makes P0.1 an output for the LED. The `|=` keeps the other pins as they were.
2. `IODIR0&=~(1<<0);` makes P0.0 an input for the button. `&= ~` clears only bit 0.
3. `(IOPIN0 & (1<<0))==0` is true when P0.0 reads 0. That means the button is pressed: it connects the pin to ground, and a pull-up resistor holds the pin at 1 when it is released.
4. Pressed: `IOSET0=(1<<1);` turns the LED on. Released: `IOCLR0=(1<<1);` turns it off.
5. The `while(1)` loop checks the button again and again.

![[Attachments/pull_up_pull_down.png|450]]

## OR gate with two buttons

`Embedded/LPC/BUTTON1/but2/orgate.c`

```c
#include<lpc214x.h>
int main()
{
IODIR0|=(1<<2);
IODIR0 &=~ (1<<1);
IODIR0&=~(1<<0);
while(1)
{
    if(	((IOPIN0 & (1<<0)) || (IOPIN0 & (1<<1))) ==1)
    {
    IOSET0=(1<<2);
    }
    else
    {
    IOCLR0=(1<<2);
    }
}
}
```

**How it works**

1. P0.2 is the LED output. P0.0 and P0.1 are inputs.
2. `(IOPIN0 & (1<<0))` is 1 when P0.0 is high. `(IOPIN0 & (1<<1))` is 2 when P0.1 is high.
3. `||` is the logical OR. It gives exactly 1 if either side is not zero, and 0 otherwise. So `(... || ...) ==1` is true when at least one input is high.
4. One or both buttons pressed: LED on. Both released: LED off. This is an OR gate made in software.
5. The buttons are active-high. A pressed button connects the pin to 3.3 V, and a pull-down resistor holds it at 0 when released.

> [!tip] `||` and `|` are different
> With `|` (bitwise OR) the P0.1 button would give 2, and `== 1` would be false. The code works because it uses `||`. A simpler test is `if ((IOPIN0 & (1<<0)) || (IOPIN0 & (1<<1)))` with no `== 1`.

## 7-segment: count 0 to 9

`Embedded/LPC/7seg/main.c`

```c
 #include<lpc214x.h>
void delay(void)
{
int i,j;
for(i=0;i<600;i++)
{ for(j=0;j<600;j++);
}
 }
int main()
{
unsigned int seg[]={0X3F,0X06,0X5B,0X4F,0X66,0X6D,0X7D,0X07,0XFF,0X6F};
IODIR0 = 0X000000FF;
IOCLR0 = 0X000000FF;
while(1)
{
int i;
for(i=0;i<=9;i++)
{
    IOSET0=seg[i];
    delay();
    IOCLR0=seg[i];
}
}}
```

**How it works**

1. `seg[]` holds the segment pattern of each digit. Bit 0 is segment a, bit 6 is g, bit 7 is the decimal point (dp). A 1 lights a segment, because the display is common cathode.
2. `IODIR0 = 0X000000FF;` makes P0.0-P0.7 outputs. `IOCLR0 = 0X000000FF;` turns every segment off.
3. For i = 0 to 9: `IOSET0=seg[i];` lights the digit, `delay()` waits (600 x 600 loop passes), and `IOCLR0=seg[i];` turns off exactly the segments it turned on.
4. `while(1)` repeats the count forever.

Two Keil projects in this folder, `button.uvproj` and `fixed.uvproj`, build the same `main.c`. The name "button" does not match what the code does.

![[Attachments/seven_segment_map.svg|500]]

## 7-segment: 0 to 99 on one digit (unfinished)

`Embedded/LPC/7seg/double 7 seg/0_99.c`

```c
 #include<lpc214x.h>
void delay(void)
{
    int n,m;
    for(n=0;n<2000;n++)
    {
        for(m=0;m<10000;m++);
    }
}
int main()
{
int seg[]={
    0X3F,
    0X06,
    0X5B,
    0X4F,
    0X66,
    0X6D,
    0X7D,
    0X07,
    0X7F,
    0X6F
};
int i;
int j;
int one=0;
int ten=0;
IODIR0 = 0X0000C0FF;
while(1)
{
for(i=0;i<=99;i++)
{
    one = i % 10;
    ten = i / 10;
    for(j=0;j<59;j++)
    {
    IOCLR0 = 0x0000C000;
    IOCLR0 = 0x000000FF;
    IOSET0 = seg[one];
    IOCLR0 = (1 << 14) | (1 << 15);
    delay();
  /*  IOCLR0 = 0x0000C000;
    IOCLR0 = 0x000000FF;
    IOSET0 = seg[ten];
    IOCLR0 = (1 << 15);
    delay();
    */
    }
}
}}
```

**How it works**

1. `IODIR0 = 0X0000C0FF;` makes P0.0-P0.7 (segments) and P0.14, P0.15 (digit select) outputs. 0xC0FF has bits 0-7, 14 and 15 set.
2. `one = i % 10;` is the ones digit and `ten = i / 10;` is the tens digit.
3. Inside the `j` loop: `IOCLR0 = 0x0000C000;` clears both select pins, `IOCLR0 = 0x000000FF;` clears the segments, and `IOSET0 = seg[one];` shows the ones digit.
4. `IOCLR0 = (1 << 14) | (1 << 15);` drives both select pins low again.
5. The tens part is inside `/* */`, so it never runs. `ten` is computed but not used.
6. `delay()` runs 2000 x 10000 = 20 million loop passes, and the `j` loop calls it 59 times for each number. So each number stays on for a long time.

Only the ones value is shown, so the file is unfinished. The Proteus design in this folder now loads `DOUBLE/seg.axf`, which is the finished version below.

## Two digits with multiplexing (0 to 99)

`Embedded/LPC/DOUBLE/mian.c`

```c
 #include<lpc214x.h>
void delay(void)
{
    int n,m;
    for(n=0;n<20;n++)
    {
        for(m=0;m<10;m++);
    }
}
int main()
{
int seg[]={
    0X3F,
    0X06,
    0X5B,
    0X4F,
    0X66,
    0X6D,
    0X7D,
    0X07,
    0X7F,
    0X6F
    };
int i;
int j;
int one=0;
int ten=0;
IODIR0 = 0X0000C0FF;
while(1)
{
for(i=0;i<=99;i++)
{
    one = i % 10;
    ten = i / 10;
    for(j=0;j<600;j++)
    {
    IOCLR0 = 0x000000FF;
    IOCLR0 = 0X0000C000;
    IOSET0 = 0x00004000;
    IOSET0 = seg[one];
    delay();
    IOCLR0 = 0x000000FF;
    IOCLR0 = 0X0000C000;
    IOSET0 = 0x00008000;
    IOSET0 = seg[ten];
    delay();
    //IOCLR0 = (1<<15);
    }
}
}}
```

Multiplexing means both digits share the same 8 segment pins. The code shows the ones digit for a short time, then the tens digit, and repeats this very fast. Your eye sees both digits lit at the same time.

**How it works**

1. The pin setup is the same as above (`0X0000C0FF`).
2. Ones phase: clear the segments (`0x000000FF`) and both selects (`0X0000C000`), set P0.14 high (`IOSET0 = 0x00004000;`), then put `seg[one]` on the segments. Wait a short time (20 x 10 loop passes).
3. Tens phase: the same with P0.15 high (`0x00008000`) and `seg[ten]`.
4. The pair of phases repeats 600 times (`j<600`), then `i` goes up by one. After 99 the count starts again at 0.
5. The segments are off while the select pins change. This stops "ghosting", where a faint copy of one digit shows on the other.

```mermaid
flowchart LR
    A["Segments off, selects low"] --> B["P0.14 high, show ones"]
    B --> C["Short delay"]
    C --> D["Segments off, selects low"]
    D --> E["P0.15 high, show tens"]
    E --> F["Short delay"]
    F --> A
```

> [!tip] Which digit lights?
> In each phase one select pin is high and the other is low. With a common-cathode display wired straight to the pins, the digit whose common pin is low is the one that lights. If the digits look swapped in Proteus, check which select pin goes to which digit. The time per number is set mostly by `j<600`, so change that number to count faster or slower.

## Traffic light with a 2-digit counter (unfinished)

`Embedded/LPC/7seg/Trafic/mic.c`

```c
 #include<lpc214x.h>
 #include "delay.h"
 #define R (1<<7)
 #define O (1<<8)
 #define G (1<<9)
void delay(void)
{
    int n,m;
    for(n=0;n<20;n++)
    {
        for(m=0;m<10;m++);
    }
}
void light(int colour)
{
    IOCLR0 = R | O | G;
    if(colour== 1)
    {
    IOSET0=R;
    IOCLR0=O;
    IOCLR0=G;
    }
    if(colour == 2)
    {
    IOSET0=O;
    IOCLR0=R;
    IOCLR0=G; }
    if(colour == 3)
    {
    IOSET0=G;
    IOCLR0=O;
    IOCLR0=G;
    }
}
int main()
{
int seg[]={
    0X3F,
    0X06,
    0X5B,
    0X4F,
    0X66,
    0X6D,
    0X7D,
    0X07,
    0X7F,
    0X6F
    };
int i;
int j;
int one=0;
int ten=0;
IODIR0 = 0X0000CFFF;
while(1)
{
for(i=0;i<=30;i++)
{
    one = i % 10;
    ten = i / 10;
    light(1);
    for(j=0;j<600;j++)
    {
    IOCLR0 = 0x000000FF;
    IOCLR0 = 0X0000C000;
    IOSET0 = 0x00004000;
    IOSET0 = seg[one];
    delay();
    IOCLR0 = 0x000000FF;
    IOCLR0 = 0X0000C000;
    IOSET0 = 0x00008000;
    IOSET0 = seg[ten];
    delay();
    }
}
}}
```

**How it works (as written)**

1. Red, orange and green are P0.7, P0.8 and P0.9. `IODIR0 = 0X0000CFFF;` makes P0.0-P0.11 and P0.14-P0.15 outputs.
2. `light(colour)` first clears all three LEDs with `IOCLR0 = R | O | G;`, then sets one: 1 = red, 2 = orange, 3 = green.
3. `main()` counts `i` from 0 to 30. For each number it calls `light(1)` (red) and then multiplexes the two digits 600 times, like `DOUBLE/mian.c`.
4. After 30 it starts again at 0, still red. Orange and green are never used.

The file does not compile in its current form (see the issues below). The `trafic.hex` in this folder (20 Dec 2025) is older than `mic.c` (22 Dec 2025), so the current code was never built.

A normal traffic light cycles red, green, orange, and back to red. Written as a state machine, the finished program could look like this. Only the Red state exists in `mic.c` today.

```mermaid
stateDiagram-v2
    [*] --> Red
    Red --> Green: red count done
    Green --> Orange: green count done
    Orange --> Red: orange count done
```

## Issues found

> [!bug] TASK1 and TASK2 blink only once
> `main()` has no `while(1)`, so the blink sequence runs once and `main()` returns. The behavior after that depends on the toolchain's freestanding runtime; it is not defined by portable C. For this application, keep blinking in a loop. Fixed `main()` of `led.c` (TASK2 needs the same loop):
> ```c
> int main()
> {
>     IODIR0=0X0000000F;
>     while(1)
>     {
>         IOSET0=(1<<0);
>         delay(1);
>         IOCLR0=(1<<0);
>         delay(1);
>     }
> }
> ```

> [!bug] seg[8] = 0XFF also lights the decimal point
> In `7seg/main.c`, 0xFF turns on bit 7 too, which is P0.7 (dp). The display shows "8." instead of "8". The other files use the right code:
> ```c
> unsigned int seg[]={0X3F,0X06,0X5B,0X4F,0X66,0X6D,0X7D,0X07,0X7F,0X6F};
> ```

> [!bug] 0_99.c shows only the ones digit (unfinished)
> The tens code is commented out and both select pins are driven low together. The folder name says "double 7 seg", but the program drives one value. `DOUBLE/mian.c` is the working version.

> [!bug] Traffic light: red shares P0.7 with the dp segment
> `R` is `(1<<7)`. Every refresh starts with `IOCLR0 = 0x000000FF;`, which clears P0.0-P0.7, so red goes off right after `light(1)` turns it on. Red is on only for a moment per number, and that moment also lights the dp segment. Move red to a free output pin. P0.10 is already an output (`0X0000CFFF`):
> ```c
> #define R (1<<10)
> ```

> [!bug] Traffic light: light(3) clears green right after setting it
> The third branch clears `G` instead of `R`:
> ```c
> IOSET0=G;
> IOCLR0=O;
> IOCLR0=R;
> ```
> The first line of `light()` already clears all three LEDs, so each branch only needs its `IOSET0` line.

> [!bug] Traffic light: only the red phase is written (unfinished)
> `main()` only calls `light(1)`. Add a green phase and an orange phase after the red count, for example as the state machine above (see [[State Machines in Firmware]]).

> [!bug] Traffic light: two functions named delay()
> `delay.h` defines `static inline void delay(unsigned int sec)`, and `mic.c` defines `void delay(void)`. One C file cannot have two functions with the same name, so the compiler stops with an error. An older build log of `LED/TASK1` shows the same clash: error #147, "declaration is incompatible with void delay(unsigned int)". `mic.c` does not use the header's delay, so remove the include. The top of the file becomes:
> ```c
> #include<lpc214x.h>
> #define R (1<<7)
> #define O (1<<8)
> #define G (1<<9)
> ```
> Renaming the local loop to `mux_delay()` also works.

## What I learned

- I learned to change only the pins I want with `IOSET0` and `IOCLR0`, without touching the others.
- I learned to read a button with `IOPIN0` and a bit mask, for both active-low and active-high wiring.
- I learned that `||` gives 0 or 1, but a masked bit gives its own value (1, 2, 4 ...).
- I learned how a 7-segment code table works, and that 0x7F, not 0xFF, is the code for 8.
- I learned to multiplex two digits on the same segment pins with two select pins.
- I learned that two signals must not share one pin, like the red LED and the dp segment on P0.7.

## Same idea on other boards

- [[8051 - LED Patterns]]
- [[8051 - Buttons and Logic Gates]]
- [[8051 - 7-Segment Display and Traffic Light]]
- [[PIC - LED, Buttons and 7-Segment]]
- [[STM32 - Bare-Metal GPIO]]
- [[Pico - GPIO, Buttons and Interrupts]]
- [[Pico - 7-Segment and LED Patterns]]
- [[Same Task on Every Board]]

## Key Takeaways

- LED blinking, two button programs, a 0-9 counter on one 7-segment digit, a 0-99 counter on two multiplexed digits, and an unfinished traffic light.
- They teach the four GPIO registers (`IODIR0`, `IOSET0`, `IOCLR0`, `IOPIN0`) and display multiplexing.

> [!question] Self-test
> 1. Explain **LED/TASK2: all 12 LEDs on, then off** in your own words.
> 2. What goes wrong on an MCU when **Button: LED follows an active-low button** is handled carelessly?
> 3. Give one embedded example of **OR gate with two buttons**.
> 4. How would you test **7-segment: count 0 to 9** on the bench?

## Related

- [[LPC2148 - Overview]] (GPIO registers and `delay.h`)
- [[GPIO]], [[Bitwise Operations]], [[Memory-Mapped IO]]
- [[Interfacing Sensors and Displays]], [[Digital Electronics for Firmware]], [[State Machines in Firmware]]
- [[Arrays in C]], [[1.3.Operators]], [[1.4.Control Flow]], [[1.5.Functions in C]], [[Type Qualifiers: const, volatile, restrict]]
