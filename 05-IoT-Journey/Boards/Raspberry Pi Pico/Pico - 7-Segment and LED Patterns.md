---
title: "Pico - 7-Segment and LED Patterns"
type: project
tags: [embedded, pico, pico-w, micropython, gpio, 7-segment, led, bitwise]
board: "Raspberry Pi Pico W"
source: "IoT/PICO/code"
status: done
created: 2026-11-03
difficulty: intermediate
date: 2026-11-05
cssclasses: [lab-note, project-note]
---

# Pico - 7-Segment and LED Patterns

> [!abstract] Summary
> Two programs count from 0 to 9 on a 7-segment display (`7seg.py`, `7seg own.py`), and one plays a 15-step pattern on four LEDs (`Led.py`). All three store each picture as a hex number and send one bit to each pin.
> They teach lists of `Pin` objects, hex codes, and testing one bit with `value & (1 << i)`.

## Hardware and wiring

| Program | Signal | GP pins | Physical pins | Notes |
|---|---|---|---|---|
| `7seg.py` | segments a, b, c, d, e, f, g | GP2, GP3, GP4, GP5, GP6, GP7, GP8 | 4, 5, 6, 7, 9, 10, 11 | `Pin(i + 2)`. The dot (dp) is not used. |
| `7seg own.py` | segments a to g | GP1 to GP7 | 2, 4, 5, 6, 7, 9, 10 | `Pin(i+1)` |
| `Led.py` | LED 1 to LED 4 | GP1 to GP4 | 2, 4, 5, 6 | bit 0 to bit 3 of each pattern |

The codes turn a segment on with a 1. That fits a common-cathode display, where the common pin goes to GND. Each segment needs its own resistor, for example 330 Ω.

Current estimate: with a 3.3 V output, a red LED near 2.0 V, and 330 Ω per segment, each segment draws about 4 mA ideally; seven lit segments draw about 28 mA total from the GPIO outputs. Verify the actual LED forward voltage and the GPIO output-voltage specification at the configured drive setting. The RP2040 data sheet lists separate 50 mA aggregate limits for current sourced and sunk by GPIO and QSPI pins; this is a maximum, not a recommended target.

![[Attachments/seven_segment_map.svg|600]]

## Testing one bit: value & (1 << i)

All three programs use the same `show()` idea:

```python
def show(value):
    for i in range(7):
        bit = value & (1 << i)
        pins[i].value(bit)
```

1. `1 << i` shifts a 1 to the left by `i` places. The result is a mask with only bit `i` set: 0x01, 0x02, 0x04, 0x08, 0x10, 0x20, 0x40.
2. `value & mask` keeps only that one bit. The result is 0 when the bit is 0. When the bit is 1, the result is the mask value (for example 0x40), not 1.
3. `pins[i].value(bit)` sets the pin LOW for 0 and HIGH for any other number. So 0x40 still drives the pin high.

Example: the digit 2 is `0x5B`, which is `0101 1011` in binary.

| i | Segment | Pin in `7seg.py` | `1 << i` | `0x5B & (1 << i)` | Pin level |
|---|---|---|---|---|---|
| 0 | a | GP2 | 0x01 | 0x01 | 1 |
| 1 | b | GP3 | 0x02 | 0x02 | 1 |
| 2 | c | GP4 | 0x04 | 0x00 | 0 |
| 3 | d | GP5 | 0x08 | 0x08 | 1 |
| 4 | e | GP6 | 0x10 | 0x10 | 1 |
| 5 | f | GP7 | 0x20 | 0x00 | 0 |
| 6 | g | GP8 | 0x40 | 0x40 | 1 |

Segments a, b, d, e and g light up, and that is the shape of a "2".

On an 8-bit port, one write such as `P2 = 0x5B` (8051) or `PORTB = 0x5B` (PIC) sets all segments at once. Here every segment is a separate `Pin` object, so the loop sets them one by one.

```mermaid
flowchart LR
    A["Digit number"] --> B["digits list gives the hex code"]
    B --> C["show: for i in 0 to 6"]
    C --> D["bit = code AND mask, mask = 1 shifted left by i"]
    D --> E["pins i set HIGH or LOW"]
```

> [!tip] All seven segments in one write
> The SIO registers from [[Pico - Overview#GPIO registers and function select]] can change many pins at once. After the `Pin(..., Pin.OUT)` setup in `7seg.py`, these two writes show "2" on GP2-GP8:
> ```python
> import machine
> SIO = 0xD0000000
> machine.mem32[SIO + 0x18] = 0x7F << 2   # GPIO_OUT_CLR: GP2-GP8 low
> machine.mem32[SIO + 0x14] = 0x5B << 2   # GPIO_OUT_SET: the segments of "2"
> ```
> `<< 2` moves bit 0 (segment a) up to GP2. This is memory-mapped I/O, the same idea as `IOSET0` and `IOCLR0` on the LPC2148.

## 7seg.py: count 0 to 9

`IoT/PICO/code/7seg.py` (blank lines removed)

```python
from machine import Pin
import time
# GPIO pins A-G
pins = []
for i in range(7):
    pins.append(Pin(i + 2, Pin.OUT))
# HEX patterns for digits
digits = [
    0x3F, # 0
    0x06, # 1
    0x5B, # 2
    0x4F, # 3
    0x66, # 4
    0x6D, # 5
    0x7D, # 6
    0x07, # 7
    0x7F, # 8
    0x6F  # 9
]
def show(value):
    for i in range(7):
        bit = value & (1 << i)
        pins[i].value(bit)
while True:
    for num in range(10):
        show(digits[num])
        time.sleep(1)
```

**How it works**

1. The first loop makes seven output pins, GP2 to GP8, and keeps them in the list `pins`. `pins[0]` is segment a and `pins[6]` is segment g.
2. `digits` holds the segment code for each digit 0 to 9. Bit 0 = a, bit 1 = b, and so on up to bit 6 = g. Bit 7 (dp) is always 0.
3. `show(value)` sends bit `i` of the code to `pins[i]`.
4. The main loop shows 0, 1, 2 and so on up to 9, one digit per second, and then starts again.

## 7seg own.py: second version on GP1-GP7

`IoT/PICO/code/7seg own.py` (blank lines removed)

```python
from machine import Pin
import time
pins=[]
i=2
for i in range(7):
    pins.append(Pin(i+1,Pin.OUT))
digits = [
    0x3F, # 0
    0x06, # 1
    0x5B, # 2
    0x4F, # 3
    0x66, # 4
    0x6D, # 5
    0x7D, # 6
    0x07, # 7
    0x7F, # 8
    0x6F  # 9
]
def show(hex):
    for i in range(7):
        bit = hex & (1<<i)
        pins[i].value(bit)
while True:
    for i in range(10):
        show(digits[i])
        time.sleep(1)
```

**How it works**

1. It is the same program as `7seg.py`, but the segments are on GP1 to GP7 (`Pin(i+1)`).
2. `i=2` does nothing. The `for` loop sets `i` to 0 straight away, so the first segment is GP1, not GP3.
3. `show(hex)` and the main loop work as in `7seg.py`.

## Led.py: 4-LED patterns

`IoT/PICO/code/Led.py` (blank lines removed)

```python
from machine import Pin
import time
led=[]
for i in range(4):
    led.append(Pin(i+1,Pin.OUT))
val=[0x1 ,0x2 ,0x4, 0x8, 0xf ,0x0 ,0x8,0x4,0x2,0x1,0x9,0x6,0x0,0x6,0x9]
def show(hex):
    for i in range (4):
        bit = hex & (1<<i)
        led[i].value(bit)
while True:
    for i in range(len(val)):
        show(val[i])
        time.sleep(0.5)
```

**How it works**

1. Four output pins, GP1 to GP4, go into the list `led`. Bit 0 of a pattern drives GP1 and bit 3 drives GP4.
2. `val` holds 15 patterns. `show()` tests 4 bits instead of 7.
3. The loop shows each pattern for 0.5 s. One full cycle takes 15 x 0.5 s = 7.5 s, and then it repeats.

| Step | Value | Bits (GP4 GP3 GP2 GP1) | LEDs on |
|---|---|---|---|
| 1 | 0x1 | 0 0 0 1 | GP1 |
| 2 | 0x2 | 0 0 1 0 | GP2 |
| 3 | 0x4 | 0 1 0 0 | GP3 |
| 4 | 0x8 | 1 0 0 0 | GP4 |
| 5 | 0xF | 1 1 1 1 | all four |
| 6 | 0x0 | 0 0 0 0 | none |
| 7 | 0x8 | 1 0 0 0 | GP4 |
| 8 | 0x4 | 0 1 0 0 | GP3 |
| 9 | 0x2 | 0 0 1 0 | GP2 |
| 10 | 0x1 | 0 0 0 1 | GP1 |
| 11 | 0x9 | 1 0 0 1 | GP1 and GP4 (outer pair) |
| 12 | 0x6 | 0 1 1 0 | GP2 and GP3 (inner pair) |
| 13 | 0x0 | 0 0 0 0 | none |
| 14 | 0x6 | 0 1 1 0 | inner pair |
| 15 | 0x9 | 1 0 0 1 | outer pair |

So one light walks from GP1 to GP4, all four flash on and off, the light walks back, and then the outer and inner pairs swap.

> [!tip] `hex` is a built-in name
> `hex()` is a built-in Python function that turns a number into text such as `'0x5b'`. The parameter `hex` in `show(hex)` hides that function inside `show()`. It does no harm here, but a name such as `pattern` is clearer.

### Copies: led with hex.py and led with hexLed.py

`IoT/PICO/code/led with hex.py` and `IoT/PICO/code/led with hexLed.py` are byte-for-byte copies of `Led.py` (both saved on 17 May 2026), so the code is not repeated here.

## Issues found

> [!bug] Three copies of one program
> `led with hex.py` and `led with hexLed.py` are the same as `Led.py`. With three copies it is easy to edit the wrong one. Keep `Led.py` and delete the other two.

> [!bug] led.py and Led.py differ only in capital letters
> Linux sees `led.py` (the button toggle in [[Pico - GPIO, Buttons and Interrupts]]) and `Led.py` (these LED patterns) as two files. Windows and macOS treat the two names as the same by default, so copying the folder there keeps only one of them. Rename them, for example to `button_toggle.py` and `led_patterns.py`.

## What I learned

- I learned to keep `Pin` objects in a list, so `pins[i]` picks segment number `i`.
- I learned to store a display picture as one hex number, with one bit per segment or LED.
- I learned to test one bit with `value & (1 << i)`, and that any non-zero result switches a pin on.
- I learned that the same hex table works on any board, as long as bit 0 goes to segment a.
- I learned to add up the LED currents before I light many LEDs from GPIO pins.

## Same idea on other boards

- [[8051 - 7-Segment Display and Traffic Light]]
- [[8051 - LED Patterns]]
- [[PIC - LED, Buttons and 7-Segment]]
- [[LPC2148 - GPIO, 7-Segment and Traffic Light]]
- [[Same Task on Every Board]]

## Key Takeaways

- Two programs count from 0 to 9 on a 7-segment display (`7seg.py`, `7seg own.py`), and one plays a 15-step pattern on four LEDs (`Led.py`).
- All three store each picture as a hex number and send one bit to each pin.
- They teach lists of `Pin` objects, hex codes, and testing one bit with `value & (1 << i)`.

> [!question] Self-test
> 1. Explain **Testing one bit: value & (1 << i)** in your own words.
> 2. What goes wrong on an MCU when **7seg.py: count 0 to 9** is handled carelessly?
> 3. Give one embedded example of **7seg own.py: second version on GP1-GP7**.
> 4. How would you test **Led.py: 4-LED patterns** on the bench?

## Related

- [[Pico - Overview]], [[Pico - GPIO, Buttons and Interrupts]]
- [[Bitwise Operations]], [[Memory-Mapped IO]], [[GPIO]]
- [[Interfacing Sensors and Displays]], [[Digital Electronics for Firmware]]
- [[Arrays in C]] (a Python list does the job of a C array here)
