---
title: "PIC - LED, Buttons and 7-Segment"
type: project
tags: [embedded, pic, pic16f877a, gpio, led, button, 7-segment, multiplexing, traffic-light, c]
board: "PIC16F877A"
source: "Embedded/PIC/LED, Embedded/PIC/Button, Embedded/PIC/7seg"
status: done
created: 2026-11-04
difficulty: intermediate
date: 2026-11-05
cssclasses: [lab-note, project-note]
---

# PIC - LED, Buttons and 7-Segment

> [!abstract] Summary
> The first port work on the PIC16F877A: blink a bank of LEDs, read a button on RD0, copy a button to one pin, then drive a 7-segment display from one digit up to four digits, and finish with a two-road traffic light that counts down. Nine small programs on the same board, in the order I wrote them.

> [!info] Circuit facts used below
> Every LED here is on port B through its own resistor, and the button is on RD0 to ground. The 7-segment display is common cathode: the segment pattern `0x3F` shows `0`, and a digit line pulls the common pin of one digit low. Digit select is therefore **active low**, and segment data is written to PORTD (or PORTC in the traffic program).

## `LED/Task1/Code/led.c` - blink the whole of port B

`Embedded/PIC/LED/Task1/Code/led.c`

```c
void main()
{
    TRISB = 0x00;   // Set PORTB as output
    PORTB = 0x00;   // Initially all LEDs OFF

    while(1)
    {
        PORTB = 0xFF;   // Turn all LEDs ON
        __delay_ms(500);

        PORTB = 0x00;   // Turn all LEDs OFF
        __delay_ms(500);
    }
}
```

`TRISB = 0x00` sets all eight port B pins as outputs, because a `0` in a TRIS bit means output. `PORTB = 0xFF` then drives all eight high, one 500 ms delay, then `0x00` drives them all low. The loop repeats forever, so all eight LEDs flash together once per second.

> [!bug] There is no `__CONFIG` in this file
> The oscillator mode, the watchdog and the code protection are not set in `led.c`, and they are not stored in `led.mcp` either. The build and the programmer supply them, which means a rebuild on another machine can silently pick a different oscillator. Every later file in this folder has the same gap.
> `#define _XTAL_FREQ 4000000` only feeds `__delay_ms()`. If the chip is actually clocked at 20 MHz, as the other projects on this board are, every delay here runs 5 times too fast: 100 ms, not 500 ms. Change the macro to match the real crystal.

> [!tip] One port, one write
> `PORTB = 0xFF` writes the whole 8-bit latch in one instruction, so all LEDs change on the same instruction cycle. Setting them one pin at a time with `RB0 = 1; RB1 = 1;` would stretch the change over eight instructions and is visible as a slight smear.

## `Button/Task1/Code/button.c` - the button lights port B

`Embedded/PIC/Button/Task1/Code/button.c`

```c
void main()
{
    TRISB = 0xFE;
    TRISD =0X01;
    PORTB = 0x00;
    PORTD = 0x00;

    while(1)
    {
        if(RD0==0)
        {
        PORTB = 0xFF;
        __delay_ms(500);
        }

        if(RD0==1)
        {
        PORTB = 0x00;
        __delay_ms(500);
        }
    }
}
```

`TRISB = 0xFE` makes RB0 an output and RB1-RB7 inputs (`1` means input on PIC TRIS registers). `TRISD = 0x01` makes RD0 an input for the button and leaves RD1-RD7 as outputs. As written, the bank of LEDs on RB1-RB7 cannot be driven by this configuration.

Both `if` blocks contain their own 500 ms delay, so the response is slow and a short press can be missed while the code is waiting. While RD0 remains low, the first branch repeatedly writes `0xFF` and the LEDs stay on; after release, the second branch writes `0x00` and turns them off.

> [!bug] The source reverses the PORTB directions
> `TRISB = 0xFE` configures RB0 as an output and RB1-RB7 as inputs. If the seven LEDs are wired to RB1-RB7 and the button is on RD0, use `TRISB = 0x01` to configure RB0 as an input and RB1-RB7 as outputs. Confirm LED polarity against the actual wiring; the `PORTB = 0xFF` / `0x00` behavior below assumes active-high LEDs.

> [!bug] RD0 has no pull-up
> Port B has weak pull-ups, disabled after reset because `OPTION_REG` bit 7 (`RBPU`) is 1. Port D has no weak pull-ups. Since this button only connects RD0 to ground, RD0 needs an external pull-up to the appropriate logic supply; 10 kΩ is one common starting value, subject to the circuit's timing and current requirements.

## `Button/Task2/Code/gate.c` - the button drives one pin

`Embedded/PIC/Button/Task2/Code/gate.c`

```c
    void main()
    {
    TRISB=0x00;
    TRISD=0xFF;
    PORTB=0x00;

        while(1)
        {
        if (RD0 == 0)  RB0 = 1; else RB0=0;

        }
    }
```

`TRISB = 0x00` makes port B output, `TRISD = 0xFF` makes port D input, and the one-line `if` copies the inverted button state to RB0. The inversion is deliberate: with the button to ground and a pull-up on RD0, a press reads `0`, and the LED should come on for a press, so `RB0` gets `1` on `RD0 == 0`.

There is no delay in the loop, so the output follows the sampled key level quickly. Contact bounce can appear as brief flicker; debounce it if the application requires a stable state or counts/toggles presses.

> [!note] `_XTAL_FREQ 20000000` changes nothing here
> The file defines 20 MHz but contains no `__delay_ms()` call. The macro only matters where a delay is used.

## `7seg/7seg.c` - one digit, and the array is off by one

`Embedded/PIC/7seg/7seg.c`

```c
void main()
{
    TRISD =0X00;
    PORTD = 0x00;
    char a[10]={0x3F,0x06,0x5B,0x4F,0x66,0x6D,0x7D,0x07,0x7F,0x6F};
   unsigned int i=0;
    while(i<=9)
    {
        i++;
        PORTD = a[i];
        __delay_ms(1000);

    }
}
```

The array holds the ten segment patterns for `0` to `9`. `PORTD = a[i]` puts one pattern on the segments.

> [!bug] The index is incremented before the first use, and `a[10]` is read
> `i` starts at 0, then `i++; PORTD = a[i];` shows `a[1]` first. The count therefore starts at 1 and never shows 0, although `0x3F` for a zero sits unused at `a[0]`.
> The condition is `while(i <= 9)`. On the pass where `i` is 9 the test passes, `i` becomes 10, and `PORTD = a[10]` reads one byte past the end of the array. On this chip the next byte in RAM is whatever follows, so the last digit shown is usually garbage.
> The loop then ends, `main` returns, and with no `while(1)` the program runs on into the start-up code. A count display needs `for(i = 0; i <= 9; i++)` inside a `while(1)`, or `while(1) { for(i = 0; i < 10; i++) { ... } }`.

## `7seg/Task2 7 seg inc and dec` - two keys change one digit

`Embedded/PIC/7seg/Task2 7 seg inc and dec/Code/inc.c`

```c
void main()
{
    TRISD = 0X00;
    TRISB = 0x03;
    PORTD = 0x00;
    char a[10]={0x3F,0x06,0x5B,0x4F,0x66,0x6D,0x7D,0x07,0x7F,0x6F};
   unsigned int i=0;
   unsigned int count=0;
    while(1)
    {
        for(i=0;i<=9;i++)
        {
        if(RB0 ==0)
         count++;
        if(RB1 ==0)
        count--;
        PORTD = a[count];
        __delay_ms(700);
        }

    }
}
```

`TRISB = 0x03` makes RB0 and RB1 inputs for the two keys, and `TRISD = 0X00` makes port D output for the segments. Inside the loop the code tests RB0 (increment) and RB1 (decrement) and writes `a[count]` to the segments.

The key test sits inside `for(i = 0; i <= 9; i++)`, so the keys are sampled ten times and then the `for` restarts. The 700 ms delay sets the sample rate to about one and a half key reads per second.

> [!bug] `count` is unsigned, so decrementing past zero wraps
> `count` is `unsigned int`, and `count--` at 0 makes it 65535. `a[count]` with index 65535 reads far outside the ten-byte array, so the display shows a random pattern instead of 9. Guard with `if (count == 0) count = 9;` before the decrement, or wrap the array index with `% 10`.
> The same applies at the top: `count++` past 9 runs off the array before it ever wraps to 0.

## `7seg/Task3 0to 99` - two digits, multiplexed

`Embedded/PIC/7seg/Task3 0to 99/Code/oto99.c`

```c
    void main()
    {
        TRISD = 0X00;
        TRISB = 0x00;
        PORTD = 0x00;
        PORTB = 0x00;
        char a[10]={0x3F,0x06,0x5B,0x4F,0x66,0x6D,0x7D,0x07,0x7F,0x6F};
       unsigned int i=0;
       unsigned int j=0;
       unsigned int count=0;
       unsigned int one=0,ten=0;
        while(1)
        {

            for(i=0;i<=99;i++)
            {
            one=i%10;
            ten=i /10;
            for(j=0;j<100;j++)
            {
            PORTB=0x02;         //bit
            PORTD = a[ten];    //data
            __delay_ms(10);

             //rb1=ten
             PORTB=0x01;      //bit
            PORTD = a[one];   //data
            __delay_ms(10);
            }
            }

            }
        }
```

This is the first program with two digits. Both digits share the same eight segment lines on port D, so only one digit can be lit at a time. The code lights the tens digit for 10 ms, then the ones digit for 10 ms, and the eye fuses the pair into one number.

`one = i % 10` and `ten = i / 10` split the number into digits. `PORTB = 0x02` drives RB1 low, which selects the tens digit, and `PORTB = 0x01` drives RB0 low for the ones digit. Only one bit of PORTB is ever low, which is the active-low select.

> [!bug] The refresh loop also sets the counting rate
> The inner `for(j = 0; j < 100; j++)` runs the two-digit refresh 100 times, so each number stays on screen for 100 x (10 ms + 10 ms) = 2 seconds. The whole run from 00 to 99 takes 200 seconds.
> `i` is the number and `j` is a fixed refresh count. Two separate jobs, two variables, but the count range of 100 is hard-wired. A display that changes once per second needs `j < 50` here, or a timer tick that advances `i` on its own.

> [!tip] Why 10 ms per digit
> The refresh rate is 1 / 20 ms = 50 Hz, which is fast enough that the eye sees no flicker from a single digit. Below about 40 Hz the digit pair starts to strobe visibly.

## `7seg/Task 4 0 to 9999` - four digits and a moving select

`Embedded/PIC/7seg/Task 4 0 to 9999/Code/0 to 9999.c`

```c
    void main()
    {
        TRISB=0x00;
     TRISD=0x00;
        PORTB=0x00;
     PORTD=0x00;
        unsigned int one=0,ten=0,hun=0,tho=0;
        unsigned int i,j;
        int a[] = {0x3F, 0x06, 0x5B, 0x4F, 0x66, 0x6D, 0x7D, 0x07, 0x7F, 0x6F};

        while(1)
        {
            for(i=0;i<=9999;i++)
            {
                for(j=0;j<60;j++)
                {
                one=(i / 1)%10;
                ten=(i / 10)%10;
                hun=(i / 100)%10;
                tho=(i / 1000)%10;

                PORTB=0x0E;
                PORTD=a[one];
                __delay_ms(10);

                                PORTB=0x0D;
                PORTD=a[ten];
                __delay_ms(10);

                                PORTB=0x0B;
                PORTD=a[hun];
                __delay_ms(10);

                                PORTB=0x07;
                PORTD=a[tho];
                __delay_ms(10);
                }

            }
        }
    }
```

Four digits need four select lines, RB0 to RB3. The select values are chosen so that exactly one bit is low and the other three stay high:

| Write | Binary | Bit low | Digit lit |
|---|---|---|---|
| `PORTB = 0x0E` | `1110` | RB0 | ones |
| `PORTB = 0x0D` | `1101` | RB1 | tens |
| `PORTB = 0x0B` | `1011` | RB2 | hundreds |
| `PORTB = 0x07` | `0111` | RB3 | thousands |

Each digit shows for 10 ms, so one full pass over four digits takes 40 ms and the refresh rate is 25 Hz. The digits come from `(i / 1) % 10`, `(i / 10) % 10`, `(i / 100) % 10` and `(i / 1000) % 10`, which is the standard divide-and-remainder split.

> [!bug] The count cannot be read at this speed
> `for(j = 0; j < 60; j++)` repeats the four-digit pass 60 times, so each number is held for 60 x 40 ms = 2.4 seconds. Counting from 0 to 9999 at that rate takes about 6 hours 40 minutes. Watching it change is impossible; only the last digits move in a readable way.

> [!bug] The array is `int`, not `char`
> `int a[] = {...}` stores each pattern in two bytes on this compiler, 20 bytes in all, where `char` would use 10. The chip has 368 bytes of RAM, so it fits, but `char` is the honest type for a segment pattern and would halve the space.

> [!note] `(i / 1) % 10` for the ones digit
> Dividing by 1 does nothing, and the remainder keeps the last digit anyway. `i % 10` is the same value with less work for the compiler. It is written out in full so all four lines look alike.

## `7seg/Task5 traffic` - two roads, six lamps, one countdown

`Embedded/PIC/7seg/Task5 traffic/Code/trafic.c`

```c
    void main()
    {
        TRISD = 0X00;
        TRISB = 0x00;
        TRISC=0x00;
        PORTD = 0x00;
        PORTB = 0x00;
        char seg[10]={0x3F,0x06,0x5B,0x4F,0x66,0x6D,0x7D,0x07,0x7F,0x6F};
       unsigned int i=0;
       unsigned int j=0;
       unsigned int count=0;
       unsigned int one=0,ten=0;
        while(1)
        {
        R = 1; O = 0; G = 0;
        R1 = 0; O1 = 0; G1 = 1;

            for(i=0;i<30;i++)
            {
            one = i%10;
            ten  = i /10;

            for(j=0;j<50;j++)
            {
            PORTD=0x02;
            PORTC = seg[ten];
            __delay_ms(10);

             //rb1=ten
             PORTD=0x01;
            PORTC = seg[one];
            __delay_ms(10);
            }
            }

        R = 0; O = 1; G = 0;
        R1 = 0; O1 = 1; G1 = 0;

            for(i=0;i<5;i++)
            {
            one = i%10;
            ten  = i /10;

            for(j=0;j<50;j++)
            {
            PORTD=0x02;
            PORTC = seg[ten];
            __delay_ms(10);

             //rb1=ten
             PORTD=0x01;
            PORTC = seg[one];
            __delay_ms(10);

            }
            }

                    R = 0; O = 0; G = 1;
        R1 = 1; O1 = 0; G1 = 0;

            for(i=0;i<30;i++)
            {
            one = i%10;
            ten  = i /10;

            for(j=0;j<50;j++)
            {
            PORTD=0x02;
            PORTC = seg[ten];
            __delay_ms(5);

             //rb1=ten
             PORTD=0x01;
            PORTC = seg[one];
            __delay_ms(5);
            }
            }

                    R = 1; O = 0; G = 0;
        R1 = 0; O1 = 1; G1 = 0;

        for(i = 5; i > 0; i--)
        {
            one = i % 10;
            ten = i / 10;

            for(j = 0; j < 50; j++)
            {
                PORTD = 0x02;
                PORTC = seg[ten];
                __delay_ms(5);

                PORTD = 0x01;
                PORTC = seg[one];
                __delay_ms(5);
            }
            }

            }

            }
```

Six lamps: R, O and G for road 1 on RB0, RB1 and RB2, and R1, O1 and G1 for road 2 on RB3, RB4 and RB5. The macros are only names for single port pins. The two-digit display moves to port C for the segments, with the digit select on RD0 and RD1, which keeps port D free for the signs the code already uses.

The cycle is symmetric:

| Phase | Road 1 | Road 2 | Time | Display |
|---|---|---|---|---|
| 1 | red | green | 30 s | 0 to 29 |
| 2 | red | amber | 5 s | 0 to 4 |
| 3 | green | red | 30 s | 0 to 29 |
| 4 | amber | red | 2.5 s | 5 down to 1 |

During phase 2 road 2 is amber and road 1 stays red; phase 4 is the same pair with the roads swapped. The countdown runs during phase 4 and shows the seconds left on the amber.

The display refresh is 5 ms per digit, twice per loop, so 10 ms per pair and 50 digit passes per second of counting. The inner `j < 50` loop therefore makes each displayed second last one real second.

> [!bug] The countdown never shows 0
> The last block is `for(i = 5; i > 0; i--)`, so it displays 5, 4, 3, 2, 1 and then jumps back to the top of `while(1)`, where road 2 turns green. There is no 0 frame.

> [!bug] The two amber phases are not the same length
> Phases 1-3 refresh at 10 ms per digit; phase 4 refreshes at 5 ms per digit. With the same inner `j < 50`, phase 2 lasts 5 s and phase 4 lasts 2.5 s. Road 1 gets twice the amber of road 2, and the countdown in phase 4 drops two numbers per second.
> Either give phase 4 `__delay_ms(10)` like the others, or raise its `j` count to 100.

> [!bug] Time is made by long delay loops
> Every phase length is a loop count times a delay: 30 s is `i < 30` with an inner `j < 50` at 10 ms per pair. The CPU does nothing else for those 30 seconds, so a button added later would be read only between phases. A timer interrupt is the next step, and the timer note shows how.

> [!note] `count`, `one` and `ten`
> `count` is declared and never used in `trafic.c`. `one` and `ten` are shared by every phase, so the digit split happens on each pass of the refresh loop.

## What I learned

- A TRIS bit at `0` is an output and at `1` is an input. `TRISB = 0xFE` is not "port B output"; it is seven outputs and one input.
- Port D has no weak pull-ups on this chip, so any key there needs an external resistor.
- Multiplexing trades pins for time: four digits on four select lines cost a refresh loop on every program.
- Active-low digit select means the port write is a mask with one `0` walking along it, not a bit number.
- An array index from a counter needs a bound check or a modulo, or the code reads past the array.
- Delay loops set both the visual timing and the reaction time of the whole program.

## Key Takeaways

- Nine small programs on the same board, in the order I wrote them.

> [!question] Self-test
> 1. Explain **`7seg/7seg.c` - one digit, and the array is off by one** in your own words.
> 2. What goes wrong on an MCU when **`7seg/Task2 7 seg inc and dec` - two keys change one digit** is handled carelessly?
> 3. Give one embedded example of **`7seg/Task3 0to 99` - two digits, multiplexed**.
> 4. How would you test **`7seg/Task 4 0 to 9999` - four digits and a moving select** on the bench?
