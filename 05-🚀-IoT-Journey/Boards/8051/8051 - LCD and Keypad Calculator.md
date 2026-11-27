---
title: "8051 - LCD and Keypad Calculator"
type: project
tags: [embedded, 8051, at89c51, lcd, hd44780, keypad, calculator, keil, proteus]
board: "8051 (AT89C51)"
source: "Embedded/8051/16x2 Lcd, Embedded/8051/Keypad"
status: done
created: 2026-11-03
difficulty: intermediate
date: 2026-11-05
cssclasses: [lab-note, project-note]
---

# 8051 - LCD and Keypad Calculator

> [!abstract] Summary
> Four programs that write to a 16x2 character LCD (HD44780 controller) and scan a keypad.
> The last one, `cal.c`, is a calculator: it uses Keil C51's 16-bit `int` values for two operands, applies `+`, `-`, `*` or `/`, and prints the answer on line 2 with `sprintf`. Inputs and results can exceed that range.

## Hardware and wiring

| Signal | `16x2 Lcd` tasks | `Keypad` tasks | Notes |
|---|---|---|---|
| LCD D0-D7 | P3.0-P3.7 | P2.0-P2.7 | 8-bit interface, whole byte at once |
| RS | P2.0 | P1.0 | 0 = command, 1 = character |
| EN | P2.1 | P1.1 | pulse high then low, the LCD reads on the falling edge |
| Keypad rows x1-x4 | - | P3.0-P3.3 | outputs, one row low at a time |
| Keypad columns y1-y4 | - | P3.4-P3.7 (`keylcd.c` reads y1-y3 only) | inputs, kept high by the P3 pull-ups |

> [!tip] R/W is tied to ground
> All four programs only **write** to the LCD. None of them reads the busy flag, so every byte is followed by a fixed wait instead of a "ready?" test.

**How it works**, in plain words:

1. RS says what the byte on D0-D7 means: `0` is an instruction, `1` is a character to show.
2. EN is the clock. While it is high the LCD watches the pins. On the falling edge it takes the byte.
3. The controller has an instruction table. The commands used in these files:

| Command | Hex | What it does |
|---|---|---|
| function set | `0x38` | 8-bit bus, 2 lines, 5x8 font; sent as part of the documented power-on initialization sequence |
| display on, cursor off | `0x0C` | shows the text, no cursor |
| display on, cursor on | `0x0E` | shows the text and the cursor |
| clear display | `0x01` | clears the display and returns the address counter to zero (up to 1.52 ms at the data sheet's stated oscillator frequency) |
| entry mode | `0x06` | cursor moves right after each character |
| line 1 address | `0x80 + i` | DDRAM address 0x00 plus column `i` |
| line 2 address | `0xC0 + i` | DDRAM address 0x40 plus column `i` |

The address command is `0x80` OR the DDRAM address. Line 1 starts at `0x00`, so the first-cell command is `0x80`. Line 2 starts at `0x40`, so its first-cell command is `0xC0`. The HD44780U data sheet lists a maximum 37 µs execution time for ordinary instructions and data writes, and 1.52 ms for clear/home at a 270 kHz controller frequency; compatible modules may differ, so check the controller used by the module. [HD44780U data sheet](https://cdn-shop.adafruit.com/datasheets/HD44780.pdf)

## Task 1: name on line 1, word on line 2

`Embedded/8051/16x2 Lcd/Task1/Code/lcd.c`

```c
#include<reg51.h>
#include<delay.h>
sbit RS = P2^0;
sbit EN = P2^1;
void lcd(int a,int b);

void main()
{
	unsigned char a[]={"   SETHUPATHY"};
	unsigned char c[]={"    Welcome"};

	int i,j;
	for(i=0;a[i]!='\0';i++)
	{
		lcd(0x0C,0);
		lcd(0x80+i,0);
		lcd(a[i],1);
	}
	for(j=0;c[j]!='\0';j++)
	{
		lcd(0x38,0);
		lcd(0xc0+j,0);
		lcd(c[j],1);
	}

}

void lcd(int a,int b)
{
	P3=a;
	RS=b;
	EN=1;
	delay_ms(10);
	EN=0;
	delay_ms(10);

}
```

**How it works**

1. `lcd(a, b)` writes the byte `a` to port 3 and sets RS from `b` (`0` = command, `1` = display data).
2. EN goes high, the code waits 10 ms, EN goes low. That falling edge latches the byte.
3. The first loop sends `0x0C` (display on, cursor off), then the address `0x80 + i`, then one letter. "S" lands at `0x80`, "E" at `0x81`, and the name walks along line 1.
4. The second loop sends `0x38` and the address `0xC0 + j`, so "Welcome" walks along line 2. The function-set command belongs in initialization, not in this text loop.

> [!bug] LCD initialization is missing and `0x38` is sent in the text loop
> The first loop sends `0x0C` and text before any function-set command; the second loop sends `0x38` once per character. An HD44780-compatible display needs the power-on initialization sequence before normal commands. Follow the selected controller's sequence, including its startup and command delays, then send `0x38`, display-control, clear, and entry-mode commands as required. Keep setup commands out of the text loops.

> [!bug] Setup commands are repeated for every character
> `0x0C` is inside the first loop and `0x38` inside the second, so the same setup command is sent once per character. Send each initialization command once before the loops; send the address and character inside each loop.

> [!bug] Every byte waits 20 ms
> `EN=1; delay_ms(10); EN=0; delay_ms(10);` waits 10 ms with EN high and 10 ms with it low. The HD44780U specifies a short enable pulse and a much shorter normal instruction execution time; exact requirements depend on the controller and interface mode. A 20 ms wait per byte is excessive for a typical character write.
> The strings have 13 and 11 characters. Each character currently causes three `lcd()` calls (command, address, data), each with a 20 ms delay, for about 1.44 s of explicit wait across both lines, before other loop overhead. That is why the text appears slowly.
> Fix: use the timing specified for the exact LCD controller. Keep the longer delay for clear/home when required, and use short enable pulses and instruction delays for other bytes.

## `16x2 Lcd/Task/Code/task.c` - two keys walk a text position

| Signal | Pin |
|---|---|
| LCD data | P3 |
| RS | P2.0 |
| EN | P2.1 |
| S1 (step forward) | P2.2 |
| S2 (step back) | P2.3 |

The file:

```c
#include<reg51.h>
#include<delay.h>
sbit RS = P2^0;
sbit EN = P2^1;
sbit S1 = P2^2;
sbit S2 = P2^3;
void lcd(int a,int b);
char ab[]={"123456789"};
int i,j;
void main()
{
		while(1)
		{
	for(i=0;ab[i]!='\0';i++)
	{

		if(S1==0)
		{
			delay_ms(150);
			j++;
		}
		if(S2==0)
		{
			delay_ms(150);
			j--;

	}

	}
		lcd(0x0E,0);
		lcd(0x80,0);
		lcd(ab[j],1);

	}
}
}
```

**How it works**

1. `S1` adds 1 to `j`, `S2` subtracts 1. The 150 ms post-detection wait slows repeated scans but is not complete debounce handling and does not prevent repeats because the code never waits for release.
2. `lcd(0x80, 0)` sets the cursor to the first cell of line 1; `lcd(ab[j], 1)` writes the selected character there.
3. `lcd(0x0E, 0)` enables the display and cursor. It is resent on every outer-loop pass even though it only needs to be set during initialization.

> [!bug] `j` has no limits
> `j` is a global `int`, starts at 0 and moves freely.
> - `S2` can take it below 0, so `ab[-1]` reads before the array.
> - The string has nine characters at indexes 0 through 8. `ab[9]` is the NUL terminator; higher indexes are out of bounds.
> Fix: clamp to 0 through 8 (`if (j > 0) j--;`, `if (j < 8) j++;`) or wrap with `j = (j + 1) % 9;`.

> [!bug] An extra brace breaks the function, and the scan loop is unnecessary
> The `if(S2==0)` block closes at line 154 and the `for` loop closes at line 156. The LCD writes are after the `for` loop, inside `while(1)`. The final extra `}` after `main()` is unmatched, so the excerpt as shown does not compile. Also, the `for` loop scans the same buttons once for every character in `ab` (nine times) before updating the display. Remove that loop and scan each button once per pass.

> [!bug] No release test
> Every pass of the loop that sees `S1 == 0` adds 1 to `j`. Hold the key for 2 s in Proteus and it counts a lot of presses, so the cursor runs away.
> Fix: debounce the press, update `j` once, then wait for release (`while (S1 == 0) { }` or `while (S2 == 0) { }`). Recheck the input after release if the switch is especially noisy.

Corrected loop pattern (assumes the pin declarations, `lcd()`, `lcd_init()`, `delay_ms()`, `ab[]`, and `j` are defined elsewhere):

```c
void main(void)
{
    lcd_init();                 /* function set, display control, clear, entry mode */
    lcd(0x80, 0);            /* cursor at the first cell */

    while (1)
    {
        if (S1 == 0)            /* pressed */
        {
            delay_ms(20);       /* bounce */
            if (S1 == 0)        /* still pressed */
            {
                if (j < 8) j++;  /* last character index is 8 */
                lcd(0x80, 0);    /* same cell */
                lcd(ab[j], 1);
                while (S1 == 0) { } /* wait for release */
            }
        }
        if (S2 == 0)
        {
            delay_ms(20);
            if (S2 == 0)
            {
                if (j > 0) j--;
                lcd(0x80, 0);
                lcd(ab[j], 1);
                while (S2 == 0) { }
            }
        }
    }
}
```

## `Keypad/Task1/Code/keylcd.c` - 4x3 keypad prints on the LCD

| Signal | Pin |
|---|---|
| LCD data | P2 |
| RS | P1.0 |
| EN | P1.1 |
| rows x1-x4 | P3.0-P3.3 |
| columns y1-y3 | P3.4-P3.6 |

![[Attachments/keypad_matrix.svg]]

```c
#include<reg51.h>
#include<delay.h>
sbit RS = P1^0;
sbit EN = P1^1;
sbit x1=P3^0;
sbit x2=P3^1;
sbit x3=P3^2;
sbit x4=P3^3;
sbit y1=P3^4;
sbit y2=P3^5;
sbit y3=P3^6;

void lcd(int a,int b);
void main()
{
		lcd(0x0E,0);
		lcd(0x80,0);

	while(1)
	{

		x1=0;x2=1;x3=1;x4=1;
		if(y1==0)
		{
		lcd('1',1);
		delay_s(1);

		}
				x1=0;x2=1;x3=1;x4=1;
		if(y2==0)
		{
		lcd('2',1);
		delay_s(1);

		}
		/* The remaining rows use the same scan pattern. */
	}
}
```

Full file: `Embedded/8051/Keypad/Task1/Code/keylcd.c` (111 lines). The second half uses the same pattern for x2 = 4, 5, 6, x3 = 7, 8, 9 and x4 = `*`, 0, `#`.

**How it works**

1. The rows are outputs. `x1 = 0; x2 = 1; x3 = 1; x4 = 1;` pulls only row 1 low.
2. The columns are inputs, held up by the internal pull-ups of P3. With no key pressed all three read `1`.
3. A pressed key connects its row to its column. The selected column follows the low row and reads `0`.
4. The code tests `y1`, `y2`, `y3` after each row write. The pair (row, column) names the key:

| Row low | y1 = 0 | y2 = 0 | y3 = 0 |
|---|---|---|---|
| x1 | 1 | 2 | 3 |
| x2 | 4 | 5 | 6 |
| x3 | 7 | 8 | 9 |
| x4 | * | 0 | # |

5. `delay_s(1)` slows repeated output to about once per second while a key remains pressed. It does not make the input one event per press because the code does not wait for release.

> [!warning] The picture shows a 4x4 keypad
> `Attachments/keypad_matrix.svg` has four rows and four columns, with A, B, C and D in the last column. That is the `cal.c` layout.
> `keylcd.c` is the 4x3 version: it only reads `y1`-`y3`, so a press on the fourth column does nothing here.
> The picture is right for the idea (row low, column read), not for this exact keypad.

> [!bug] A held key repeats because there is no release test
> The one-second wait slows the loop, but after it expires the code scans again while the key may still be pressed and prints it again. It does not distinguish one long press from repeated presses.
> Fix: after the debounce, add `while (y1 == 0);` for the row that was low, or a single "wait until all columns are high" line.

## `Keypad/Task2/Code/cal.c` - the 4x4 calculator

282 lines, the biggest file in the 8051 folder. Same LCD wiring as `keylcd.c` (RS P1.0, EN P1.1, data P2), keys on P3.

### Key map

| Row low | y1 (P3.4) | y2 (P3.5) | y3 (P3.6) | y4 (P3.7) |
|---|---|---|---|---|
| x1 (P3.0) | 7 | 8 | 9 | / |
| x2 (P3.1) | 4 | 5 | 6 | * |
| x3 (P3.2) | 1 | 2 | 3 | - |
| x4 (P3.3) | clear | 0 | = | + |

### State variables

```c
	int a=0,b=0,count=0,i;
	char c[10];
	int add=0,sub=0,mul=0,div=0,op=0,ans=0;
```

| Variable | Meaning |
|---|---|
| `a` | first number, typed before the operator |
| `b` | second number, typed after the operator |
| `count` | 0 = digits go to `a`, 1 = digits go to `b` |
| `add`, `sub`, `mul`, `div` | one flag per operator |
| `op` | 1 after `=`, so the result block runs |
| `ans` | the number to print |
| `c[10]` | text for `sprintf` on line 2 |

### Reading a digit

```c
			x1=0;x2=1;x3=1;x4=1;
			if(y1==0)                 //7
			{
			lcd('7',1);
			delay_ms(200);
			if(count ==0)
			{
				a=a*10+7;
			}
			else
			{
				b=b*10+7;
			}

			}
```

`a = a*10 + 7` moves the old digits left and puts the new one at the end: 1, then 2 gives `1*10+2 = 12`. `count` says which number is growing. `delay_ms(200)` after a detected key slows repeated scans, but without checking key stability and waiting for release it does not guarantee one event per press.

> [!bug] Calculator keys can repeat while held
> Each key handler delays and then returns to scanning; it does not wait for the pressed key to be released. A held digit can be appended repeatedly, and a held operator or `=` can be processed again. Add stable-state debounce and a release wait, or use a periodic scan with explicit pressed/released states.

### The operator keys

```c
			x1=0;x2=1;x3=1;x4=1;     //"/"
			if(y4==0)
			{
			lcd('/',1);
			delay_ms(200);
				div ++;
				count++;

			}
```

```c
			x1=1;x2=1;x3=0;x4=1;       //-
			if(y4==0)
			{
			lcd('-',1);
			delay_ms(200);
				sub ++;
				count++;
			}
```

```c
			x1=1;x2=1;x3=1;x4=0;    //+
			if(y4==0)
			{
					lcd('+',1);
			delay_ms(200);
				add ++;
				count++;
			}
```

```c
			x1=1;x2=1;x3=1;x4=1;       //*
			if(y3==0)
			{
			lcd('*',1);
			delay_ms(200);
				mul ++;
				count++;
			}
```

> [!bug] The multiplication scan selects no row and checks the wrong column
> The key map places `*` at row `x2`, column `y4`. This excerpt sets all rows high and tests `y3`, so it cannot identify the `*` key. Select `x2` low with the other rows high and test `y4`, then debounce and wait for release like the other key handlers.

### `=`: compute and print

```c
			x1=1;x2=1;x3=1;x4=0;    //=
			if(y3==0)
			{
						lcd('=',1);
			delay_ms(200);
				op ++;
			}
```

At the end of the loop body:

```c
		if(op==1)
		{
			if(add==1) ans=a+b;
			else if(sub==1) ans=a-b;
			else if(mul==1) ans=a*b;
			else if(div==1 && b!=0) ans=a/b;

			sprintf(c,"%d",ans);
			for(i=0;c[i]!='\0';i++)
			{
				lcd(0xC0+i,0);
				lcd(c[i],1);
			}
			delay_ms(500);
			op=add=sub=mul=div=count=0;
			a=b=0;
			}
```

**How the answer reaches the screen**

1. `sprintf(c, "%d", ans)` turns the number into characters: `-12` becomes `'-'`, `'1'`, `'2'`, `'\0'`.
2. `for(i=0; c[i]!='\0'; i++)` stops at the `'\0'`, so the terminator is not printed.
3. Each pass sends the address `0xC0 + i` (line 2, column `i`) and then the character. The digits appear left to right on line 2.
4. After 500 ms every flag and both numbers are cleared, so the next key starts a new sum.

> [!bug] Two operators: the second one is ignored, and `count` keeps growing
> Every operator block increments both its operation flag and `count`. Pressing `+` twice makes `add == 2`, so the calculation's `add == 1` test fails. Pressing `+` then `*` leaves both flags equal to 1; because the calculation checks `add` first, it computes addition and ignores multiplication. The displayed key can then disagree with the operation used.
> Keep one operator value and keep `count` as the operand-entry stage. For the `+` key, for example:
> ```c
> char oper = 0;              /* declare with the calculator state */
> if (oper == 0) {
>     oper = '+';
>     count = 1;
> }
> ```
> At `=`, calculate with `switch (oper)` and handle division by zero. Decide explicitly whether a second operator replaces the first or is rejected.

> [!bug] Second operator also adds a digit to `b`
> The digit-entry code uses `count == 0` for the first operand and every nonzero value for the second. Incrementing it for each operator mixes an operator count with the input stage; after the second operator it is 2, but all later digits still go to `b`. Keep `count` as a 0/1 stage and store the operator separately.

> [!bug] Keil C51 `int` is 16 bits
> Keil C51 uses a 16-bit `int`, whose range is −32768 to 32767. A larger entered value or an arithmetic result outside that range is not representable; signed overflow is not a portable wraparound behavior, so do not rely on a particular displayed result. Using 32-bit `long` expands the range, but the calculator still needs range checks for addition and multiplication. The AT89C51 has 128 bytes of internal RAM, so account for globals, local buffers, and stack use in the linker map. [Keil Cx51 data types](https://support.arm.com/documentation/101655/latest/Cx51-User-s-Guide/Language-Extensions/Data-Types) · [AT89C51 data sheet](https://ww1.microchip.com/downloads/en/DeviceDoc/doc0265.pdf)
> If the code keeps `sprintf`, use a buffer large enough for the largest formatted result. A signed 32-bit `long` needs up to 11 visible characters (minus sign plus 10 digits), plus a NUL terminator: 12 bytes.

> [!bug] `sprintf` is heavy for this chip
> Formatted I/O can add code and stack use, but the amount depends on the Keil library and build options; inspect the linker map instead of assuming a fixed size. This example avoids `sprintf` and handles the most-negative 32-bit value without negating it in signed arithmetic:
> ```c
> void show_long(long v)
> {
>     char buf[10];
>     unsigned char n = 0;
>     unsigned long magnitude;
>     if (v < 0) {
>         lcd('-', 1);
>         magnitude = 0UL - (unsigned long)v;
>     } else {
>         magnitude = (unsigned long)v;
>     }
>     do {
>         buf[n++] = (char)('0' + magnitude % 10UL);
>         magnitude /= 10UL;
>     } while (magnitude != 0UL);
>     while (n > 0) lcd(buf[--n], 1);
> }
> ```

> [!bug] `b == 0` when nothing was typed after the operator
> `if (div == 1 && b != 0) ans = a / b;`. Press `5 / =` and `b` is still 0, so this `if` is false and `ans` keeps its old value. The old value is printed as if it were the answer. `-` and `+` have no such check at all, they just do the math.
> Fix: `if (oper == '/' && b == 0) { lcd('E', 1); ... }`.

> [!bug] A shorter answer leaves old characters on line 2
> The result loop writes only the new characters and does not erase the rest of the previous result. For example, after displaying `123`, a result of `5` can leave `23` visible after it. Clear line 2 or overwrite the unused cells with spaces before displaying the new answer.

> [!bug] The clear-key scan may use the wrong row
> At x4, y1:
> ```c
>     lcd(0x01, 0);
>     delay_ms(2);
>     lcd(0x80, 0);
>     a = b = ans = 0;
>     add = sub = mul = div = op = count = 0;
> ```
> The `0x01` command clears the full display, including line 2. The problem is that the source checks `y1` before explicitly selecting row x4, so it may interpret a key in the previously selected row as the clear key. Select x4 low with the other rows high before reading y1; clear the display and reset calculator state only when that key is confirmed.

> [!note] Integer division truncates the fractional part
> The keypad has no decimal-point key and the calculator uses integer operands. `7 / 2` therefore produces `3`. This is a design limitation; add fractional arithmetic and a decimal-point input if the calculator should display `3.5`.

### Timing table

| Where | Wait | Why |
|---|---|---|
| after a detected key | `delay_ms(200)` | slows repeated scans, but does not guarantee one event per press without a release check |
| after the answer | `delay_ms(500)` | time to read the answer |
| in `lcd()`: EN high | `delay_ms(1)` | much longer than the HD44780U minimum pulse width; safe timing depends on the compatible controller and interface |
| in `lcd()`: EN low | `delay_ms(1)` | settling time before the next write |

Typing a three-digit number, one operator, and `=` triggers five 200 ms key delays, followed by a 500 ms result pause: at least 1.5 s of explicit delay, plus the LCD write delays and keypad scanning time.

## Testing notes

- The original notes list four Proteus `.pdsprj` files (`ts.pdsprj`, `lcd.pdsprj`, `keywithlcd.pdsprj`, and `key.pdsprj`), but those project files are not included here. Their simulation results could not be independently checked; no board test record is included.
- The code does not read the LCD busy flag, and the delay implementation is not included in this note. The controller timing values should be checked against the exact LCD module; they are not measurements from this review.

## Issues summary

| File | Problem | Severity |
|---|---|---|
| `16x2 Lcd/Task1/Code/lcd.c` | `0x38` sent only inside the line-2 loop | high |
| `16x2 Lcd/Task1/Code/lcd.c` | a setup command inside the character loop | medium |
| `16x2 Lcd/Task1/Code/lcd.c` | 20 ms per byte although ordinary HD44780U writes are typically tens of microseconds | low |
| `16x2 Lcd/Task/Code/task.c` | `j` has no bounds | high |
| `16x2 Lcd/Task/Code/task.c` | braces do not match | high |
| `16x2 Lcd/Task/Code/task.c` | 150 ms delay, no release test | medium |
| `Keypad/Task1/Code/keylcd.c` | `delay_s(1)` per key, no release test | medium |
| `Keypad/Task1/Code/keylcd.c` | 4x4 picture, 4x3 code | low |
| `Keypad/Task2/Code/cal.c` | two operators in one sum are silent | high |
| `Keypad/Task2/Code/cal.c` | multiplication scan selects no row and checks the wrong column | high |
| `Keypad/Task2/Code/cal.c` | `int` is 16 bits; input and arithmetic can exceed its range | high |
| `Keypad/Task2/Code/cal.c` | held keys can repeat and shorter results can leave stale digits | medium |
| `Keypad/Task2/Code/cal.c` | `sprintf` is big for 4 KB | medium |
| `Keypad/Task2/Code/cal.c` | divide by zero prints the old answer | medium |
| `Keypad/Task2/Code/cal.c` | clear-key check may use a stale row selection | medium |

## What I learned

- I learned that RS tells the LCD whether a byte is a command or a character, and EN is the clock that takes it.
- I learned the function set `0x38` must be sent before any other command, or the LCD is still in single-line mode.
- I learned that line 2 starts at data address `0x40`, not `0x10`; `0x80 + 0x40` is `0xC0`.
- I learned that a keypad scan is one row low and three or four columns read, and the row and column together name the key.
- I learned that `a = a * 10 + digit` builds a number without any library.
- I learned that a second operator key breaks a calculator that only has "operator flags" and one `count`, and one `oper` variable is cleaner.
- I learned that `sprintf` on an 8051 is very expensive, and a small `show_int()` is better.

## Same idea on other boards

- [[PIC - LCD and Keypad Calculator]]
- [[LPC2148 - LCD]]
- [[STM32 - I2C (EEPROM and LCD)]]
- [[Pico - UART, I2C LCD and Wi-Fi]]
- [[ESP32 - Overview and Projects]]
- [[8051 - 7-Segment Display and Traffic Light]]

## Key Takeaways

- Initialize the specific LCD controller before sending display data, and observe its instruction timing.
- Scan one keypad row at a time, debounce keys, and wait for release when the design expects one event per press.
- Bound array indexes and numeric input; the Keil C51 example's 16-bit `int` cannot hold arbitrary calculator values.
- The calculator excerpts are source examples with identified bugs, not a complete tested implementation.

> [!question] Self-test
> 1. Explain **`16x2 Lcd/Task/Code/task.c` - two keys walk a text position** in your own words.
> 2. What goes wrong on an MCU when **`Keypad/Task1/Code/keylcd.c` - 4x3 keypad prints on the LCD** is handled carelessly?
> 3. Give one embedded example of **`Keypad/Task2/Code/cal.c` - the 4x4 calculator**.
> 4. How would you test **Testing notes** on the bench?

## Related

- [[Interfacing Sensors and Displays]]
- [[GPIO]]
- [[Strings in C]]
- [[Arrays in C]]
- [[Structures]]
- [[1.1.Data Types and Fixed-Width Integers]]
- [[1.2.Type Conversion and Casting]]
- [[1.3.Operators]]
- [[1.4.Control Flow]]
- [[8051 - Overview]]
- [[0.Embedded C Index]], [[00 - IoT Journey Index]], [[Same Task on Every Board]]
