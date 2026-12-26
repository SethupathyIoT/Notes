---
title: "PIC - LCD and Keypad Calculator"
type: project
tags: [embedded, pic, pic16f877a, lcd, hd44780, keypad, matrix, calculator, sprintf]
board: "PIC16F877A"
source: "Embedded/PIC/16x2 lcd, Embedded/PIC/LCD, Embedded/PIC/KEYPAD"
status: done
created: 2026-11-03
difficulty: intermediate
date: 2026-11-05
cssclasses: [lab-note, project-note]
---

# PIC - LCD and Keypad Calculator

> [!abstract] Summary
> A HD44780 16x2 LCD driven in 8-bit parallel mode, a 4x4 matrix keypad scanned by hand, and a four-function calculator on top of both. It is the same idea as [[8051 - LCD and Keypad Calculator]], with a different port map.
> The four working versions are here. The two broken ones are the first name print and the first keypad scan, and both bugs are still worth knowing.

## Hardware and wiring

![[Attachments/keypad_matrix.svg]]

| LCD pin | PIC pin | Notes |
|---|---|---|
| RS | RC0 | 1 = data, 0 = command |
| EN | RC1 | pulse high then low to latch |
| D0-D7 | PORTB RB0-RB7 | 8-bit mode; the whole port |
| VSS, VDD, V0 | GND, 5 V, pot | V0 to ground for best contrast |
| R/W | GND | write only, so tie it low |

| Keypad | PIC pin | Role |
|---|---|---|
| x1-x4 | RD4-RD7 | rows, driven low one at a time |
| y1-y2-y3-y4 | RD4-RD7 | columns, read |

The pin map in the code is the other way round: `x1-x4` on **RD0-RD3** and `y1-y3` on **RD4-RD6**. Only four lines of the keypad are used for columns `y1`, `y2`, `y3`, and `y4` on RD7 in the calculator. That gives a 4x4 keypad in `KEYPAD/Task1` and a 4x3 one in `KEYPAD/Task`.

## `16x2 lcd/Task1 lcd name print/Code/lcd.c` - the first try, which does not show

`Embedded/PIC/16x2 lcd/Task1 lcd name print/Code/lcd.c`

```c
    char name[]={"sethu"};
        int i;

        TRISB=0x00;
        TRISC =0x00;

        while(1)
        {

        lcd(0X0E,0);
        for(i=0;i<=4;i++)
        {
            lcd(80+i,0);
            lcd('s',1);
        }

 }
}
```

```c
    void lcd(char a,int b)
    {
        PORTC=a;
        RS=b;
        EN=0;
        __delay_ms(10);
        EN=1;
        __delay_ms(10);
    }
```

> [!bug] `80 + i` is decimal 0x50, a "set CGRAM address" command
> The author meant `0x80 + i`, cursor to line 1 column i. `80` in C is decimal, and 0x50 is `0b01010000`: bit 7 = 0, so it is a command, and bits 6-0 = `1010000` = 0x50 CGRAM address. The LCD then writes the character into its character RAM, not to the screen, and the display stays blank (or shows whatever it had).
> This is the hex/decimal mistake that looks like a wiring fault, because the program runs and nothing appears. Fix: `0x80 + i`.

> [!bug] It prints `'s'` five times, not `name[i]`
> `lcd('s', 1);` is a **character constant**, not the array. The loop repeats the same letter five times, and the `name` array is never read after it is created.
> With the cursor bug fixed, the display would show `sssss`. Fix: `lcd(name[i], 1);`.

> [!bug] EN comes on after the data, and RS changes with EN
> `lcd()` writes `PORTC = a; RS = b; EN = 0;` wait, `EN = 1;` wait. Two things are wrong for the HD44780.
> 1. The data is correct: an LCD latches data on the **falling** edge of EN, so RS and D0-D7 must be stable **before** EN rises and **while** it pulses. Here `PORTC` and `RS` are set, then EN is driven 0 and 1, which is a glitch the LCD may latch. Straight away the LCD latches on one edge only, but the order here is still "data first, then EN", which is right for the falling edge; the `ENrev =  powered 0` will also clock the LCD, which the datasheet calls out as a pin may not be pulsed.
> 2. The pulse is 20 ms wide, 10 ms high and 10 ms low. That is slow but not wrong; 1-2 ms is enough.
>
> The LCD latches D0-D7 on the falling edge of EN, and reads RS on that same edge. If RS and the data are both stable before EN rises, the fall sees the right pair. The safer order is `RS = b; PORTC = a; EN = 1; delay; EN = 0;`, and that is the order to copy.

> [!warning] This file uses PORTC for data, not PORTB
> The `#define` says `RS RB0` and `EN RB1` but `lcd()` writes `PORTC = a`. The bits go out the wrong port. The working copies use `PORTD` for data with RS/EN on RB0/RB1. Decide the map, and write it in one place.

## `LCD/lcd.c` - 8-bit, data on PORTD, RS/EN on RB0/RB1, 20 MHz

`Embedded/PIC/LCD/lcd.c`

```c
#include<pic.h>
#define _XTAL_FREQ 20000000

#define RS RB0
#define EN RB1
__CONFIG(0X3F3A);

void lcd(char a,int b);

void main()
{
    int i;
    char name[]={"sethu"};

    TRISB=0x00;
    TRISC=0X00;

    for(i=0;i<=4;i++)
    {
        lcd(0X0E,0);
        lcd(0x80+i,0);
        lcd(name[i],1);
    }
}

void lcd(char a,int b)
{
    PORTC=a;
    RS=b;
    EN=1;
    __delay_ms(10);
    EN=0;
    __delay_ms(10);
}
```

**The command bits**: `0x0E` is `0b0000 1110`. In a control-byte write (`RS = 0`) the low 3 bits are `D=1` (display on), `C=1` (cursor visible), `B=0` (no blink). The upper bits `00001` are the "set display mode" instruction. The author's comment "Cursor ON" is right. Note that `lcd()` here drives `PORTC` while `RS` and `EN` sit on RB0/RB1, so the byte reaches the LCD on the port C pins with the small `RS` pin telling it "this is a command".
3. `lcd(0x80 + i, 0)` sets the cursor to line 1 column i. `0x80` is the command, `i` the address 0-4.
4. `lcd(name[i], 1)` writes the character with RS high.
5. The order inside `lcd()` is `PORTC = a` (data), then `RS = b`, then pulse `EN`. If RS changes **after** the data, the LCD can see the old RS at the first instant of the data. It works here because the RS pin is set a few instructions before EN rises and the LCD latches on EN. A safer order is RS first, then data, then EN pulse.

> [!warning] Send the full init sequence, not just the first command
> None of these files runs the HD44780 power-on sequence (`0x38, 0x38, 0x38, 0x28/0x38` with waits, then `0x0C`, `0x06`, `0x01`). `0x0E` alone works on a real LCD only because the module's own power-on reset is usually fast and in 8-bit mode by the time the PIC, 20 MHz, has booted. On a slow supply, or after a warm reset of the PIC with the LCD still on, the LCD may stay in 4-bit mode the last time it started. In Proteus the model starts in a fixed state, which hides this.

> [!bug] `for(i=0;i<=4;i++)` and `char name[]={"sethu"}`
> `name` is 6 bytes: `s e t h u \0`. The loop goes over indices 0-4, the five letters, so it is correct here. `i<5` is the clearer way to say the same thing.
> The initialiser `={"sethu"}` is legal. `"sethu"` alone is also legal and shorter.

## `LCD/Task 1/Code/lcd.c` - the LCD written by the PC

`Embedded/PIC/LCD/Task 1/Code/lcd.c` is the USART receiver from [[PIC - UART]] with the LCD on PORTC/PORTD. It is not keypad-related; it is listed here because it shares `RS`, `EN` and `lcd()`.

## `KEYPAD/Task/Code/key.c` - 4x3 keypad prints on the LCD

`Embedded/PIC/KEYPAD/Task/Code/key.c`

```c
#define RS RC0
#define EN RC1
#define x1 RD0
...
#define y3 RD6

    TRISB=0X00;
    TRISD=0X00;
    TRISC=0X00;

    PORTC=0X00;
    PORTB=0X00;
    PORTD=0Xff;
        lcd(0x0E, 0); // Cursor ON
```

and then for every key:

```c
PORTD=0Xff;
        x1=0;x2=1;x3=1;x4=1;
		if(y1==0)
		{
		lcd('1',1);
		__delay_ms(200);

		}
```

> [!bug] `TRISD = 0x00` makes the columns outputs too
> RD0-RD3 are rows, driven. RD4-RD6 are columns, **read**. A `TRIS` bit of 0 turns the pin into an output, so `if(y1==0)` is testing the value the port driver itself puts on RD4, not the key. With `PORTD = 0xFF` written just before, RD4 reads **1**, never 0, so the `if` never runs and nothing appears on the LCD.
> Fix: `TRISD = 0xF0;` (low nibble rows = output, high nibble columns = input). The port read then returns the column pins and the written row pins together, which is how the scan is meant to work. `PORTD = 0xFF` turns the row outputs off (reading the port latch, not driving), on this family, after the TRIS change.

> [!bug] The rows are tested in pairs, one row at a time
> `x1=0;x2=1;x3=1;x4=1;` then `if(y1==0)` for key 1, `if(y2==0)` for 2, `if(y3==0)` for 3. That is a single row scan, and it repeats for each row with a fresh `PORTD=0Xff`. The structure is right for a 4x3 pad; only the direction is wrong. With `TRISD = 0xF0` the same code works.

> [!warning] `lcd('1',1)` in a 4x3 pad shows keys 1-9, `*`, `0`, `#`
> The last row drives `x4=0` and reads `y1,y2,y3`, which is the usual `* 0 #` on row 4. Fine.

## `KEYPAD/Task1/Code/main.c` - the calculator

`Embedded/PIC/KEYPAD/Task1/Code/main.c`

Global state:

```c
    		int a=0,b=0,count=0,i;
    		char c[10];
    		int add=0,sub=0,mul=0,div=0,op=0,ans=0;
```

1. `a` is the first operand, `b` the second. `count` says which operand is being typed: 0 = `a`, 1 = `b`.
2. `add`, `sub`, `mul`, `div` are flags for which operator was pressed.
3. `op = 1` means "equals was pressed", and it starts the result loop.
4. `sprintf(c, "%d", ans)` turns the number into a string, then each character is written to the LCD at `0xC0 + i`, line 2.
5. The result loop ends with `op=add=sub=mul=div=count=0; a=b=0;`, the reset for the next sum.

> [!bug] The digit is added even when the key is not pressed
> Look at key 4:
> ```c
>             if(y1==0)
>             {
>                 lcd('4',1);
>                 __delay_ms(200);
>             }
>                        			if(count ==0)
>     			{
>     				a=a*10+4;
>     			}
> ```
> The second `if` is **not** inside the first one. Its closing brace sits at the same level as the key test's. So on every pass of `while(1)`, whether `y1` is 0 or 1, `a = a*10 + 4` runs.
> The same is true of keys 5, 6, 1, 2, 3 and 0. Only keys 7, 8 and 9 and the operators have their brace in the right place, so only those behave.
> So `a` and `b` keep growing in a pattern of 4,5,6,1,2,3,0 on every pass of `while(1)`, not only when a key is pressed. Type `1` and the LCD shows `1`, but the variable behind it is much larger. Even while you hold an operator key, the digits keep moving in.

> [!bug] Unfolded with the loop
Key 4 is shown with its braces lined up, so the difference is easy to see:

<!-- own -->
```c
            if(y1==0)              /* key 4 pressed? */
            {
                lcd('4',1);         /* yes: print it   */
                __delay_ms(200);
            }                      /* key test closed  */
            if(count ==0)          /* runs every pass  */
            {
                a=a*10+4;          /* not tied to key 4 */
            }
```

The fix is to move the second `if` and its body **inside** the first braces, after the `__delay_ms(200)`, and delete the stray closing brace.

**How it works** (one key at a time, if the brace is added)

1. `PORTD = 0xFF; x1 = 1; x2 = 1; x3 = 1; x4 = 0;` drives **row 4** low.
2. A pressed key pulls its column low. `if(y1 == 0) lcd('1', 1)` prints it.
3. `__delay_ms(200)` gives you time to lift the finger. Without it, one press is added a hundred times.
4. `a`/`b` are built with `x = x*10 + digit`.
5. `=` runs `sprintf` on the answer and prints it on line 2.

> [!tip] The operator Wins
> Four flags (`add/sub/mul/div`) can be set at the same time, and at `=` the code tests `add == 1` first. Press `x` after `+` and the answer is still an addition. One `char op` holding `'+'`, `'-'`, `'*'` or `'/'` can hold only the last key, which is what you want.

## What I learned

- I learned that `80` is not `0x80` in C, and that hex literals in every LCD command then no more in decimal.
- I learned that the LCD needs its own init sequence, not one command, and that Proteus hides a bad one.
- I learned that a keypad READ needs the columns as inputs, `TRISD` high nibble 1.
- I learned that a missing closing brace moves an `if` inside another `if`, and that the code still builds. Only the behaviour changes.
- I learned that four functions sharing one `ans` variable and a list of flags is a recipe for wrong answers. One `char op` is clearer.

## Same idea on other boards

- [[8051 - LCD and Keypad Calculator]]
- [[STM32 - Bare-Metal GPIO]]
- [[LPC2148 - LCD]]
- [[Pico - UART, I2C LCD and Wi-Fi]]

## Key Takeaways

- A HD44780 16x2 LCD driven in 8-bit parallel mode, a 4x4 matrix keypad scanned by hand, and a four-function calculator on top of both.
- It is the same idea as [[8051 - LCD and Keypad Calculator]], with a different port map.
- The four working versions are here.
- The two broken ones are the first name print and the first keypad scan, and both bugs are still worth knowing.

> [!question] Self-test
> 1. Explain **Hardware and wiring** in your own words.
> 2. What goes wrong on an MCU when **`16x2 lcd/Task1 lcd name print/Code/lcd.c` - the first try, which does not show** is handled carelessly?
> 3. Give one embedded example of **`LCD/lcd.c` - 8-bit, data on PORTD, RS/EN on RB0/RB1, 20 MHz**.
> 4. How would you test **`LCD/Task 1/Code/lcd.c` - the LCD written by the PC** on the bench?

## Related

- [[GPIO]]
- [[Digital Electronics for Firmware]]
- [[Structures]], [[Arrays in C]]
- [[PIC - Overview]], [[PIC - LED, Buttons and 7-Segment]], [[PIC - UART]]
- [[0.Embedded C Index]], [[00 - IoT Journey Index]], [[Same Task on Every Board]]
