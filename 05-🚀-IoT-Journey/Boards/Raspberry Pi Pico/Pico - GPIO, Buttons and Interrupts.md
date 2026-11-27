---
title: "Pico - GPIO, Buttons and Interrupts"
type: project
tags: [embedded, pico, pico-w, micropython, gpio, button, debounce, interrupts]
board: "Raspberry Pi Pico W"
source: "IoT/PICO/code"
status: done
created: 2026-11-03
difficulty: intermediate
date: 2026-11-05
cssclasses: [lab-note, project-note]
---

# Pico - GPIO, Buttons and Interrupts

> [!abstract] Summary
> Three MicroPython programs: in `led.py` and `Button.py` a button toggles an LED, and in `Interrupts.py` a pin interrupt toggles an LED while the main loop runs.
> They teach input and output pins, pull-down resistors, edge detection, debouncing, and why an interrupt handler must stay short.

## Hardware and wiring

| Program | Signal | GP pin | Physical pin | Notes |
|---|---|---|---|---|
| `led.py` | LED | GP2 | 4 | output. LED and resistor from the pin to GND, so 1 = on. |
| `led.py` | button | GP0 | 1 | input with the internal pull-down. The button goes to 3V3. |
| `Button.py` | LED | GP0 | 1 | output |
| `Button.py` | button | GP1 | 2 | input with the internal pull-down |
| `Interrupts.py` | `led1` | GP0 | 1 | toggled by the interrupt |
| `Interrupts.py` | `led2` | GP1 | 2 | turned on by the main loop, off by the interrupt |
| `Interrupts.py` | button `b` | GP2 | 4 | input with the internal pull-down, interrupt on the rising edge |

All three programs use `Pin.PULL_DOWN`, so the button connects the pin to 3V3 (physical pin 36). Released reads 0 and pressed reads 1.

![[Attachments/pull_up_pull_down.png|350]]

The top row is a pull-up: the pin reads Vcc while the button is open and 0 V when it is closed. The bottom row is a pull-down, the type my programs use: 0 V while open and Vcc when closed.

## GPIO basics (from my Pico-notes)

- **3.3 V only.** HIGH is 3.3 V and LOW is 0 V. The absolute maximum on a pin is IOVDD + 0.5 V (RP2040 datasheet). IOVDD is the I/O supply, 3.3 V on the Pico W, so the limit is 3.8 V. 5 V on a GPIO pin can damage the chip.
- **Input levels.** The pin reads LOW below 0.8 V and HIGH above 2.0 V. Between those two values the result is not defined.
- **Floating pins.** An input that is connected to nothing picks up noise, like a small antenna, and gives random values. A pull resistor gives it a fixed default level.
- **Pull-up and pull-down.** `Pin.PULL_UP` makes the default HIGH (button to GND, pressed = 0). `Pin.PULL_DOWN` makes the default LOW (button to 3V3, pressed = 1). The internal resistors are 50 kΩ to 80 kΩ.
- **Schmitt trigger.** The input has hysteresis: the switching point for a rising signal is higher than for a falling one (at least 0.2 V apart at 3.3 V). Small noise around one level cannot flip the reading back and forth. It is on by default.
- **Output drive.** The pad drive setting selects the load current for which the data-sheet output-voltage specification is met; it is not a current limiter or a recommended load current. RP2040 provides 2, 4, 8, and 12 mA settings, with 4 mA as the reset setting. The data sheet separately limits total current sourced by GPIO and QSPI pins to 50 mA and total current sunk into them to 50 mA. Treat those as chip limits, not design targets. Use a suitable transistor, MOSFET, or driver IC for motors, relays, and heavier loads. See the [RP2040 data sheet, GPIO electrical characteristics](https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf).
- **Debouncing.** Contact bounce varies by switch and circuit, so a fixed delay is only a starting point. A time-based filter can accept a new state only after it remains stable for the chosen interval. An RC circuit is another option when sized for the input thresholds and response time.

Example LED resistor, assuming a 3.3 V supply, a red LED with about 2.0 V forward voltage, and a nominal 4 mA target:

| Value | Number |
|---|---|
| Supply | 3.3 V |
| Red LED forward voltage (typical) | about 2.0 V |
| Target current | 4 mA, subject to the LED and GPIO electrical specifications |
| R = (3.3 V - 2.0 V) / 0.004 A | 325 Ω, so 330 Ω is a nearby standard value; actual current depends on LED forward voltage and GPIO output voltage |

## led.py: a button toggles the LED

`IoT/PICO/code/led.py` (the same code as task 2 "Read button" in my Pico-notes)

```python
from machine import Pin
import time
led = Pin(2, Pin.OUT)
button = Pin(0, Pin.IN, Pin.PULL_DOWN)
last = 0
state = 0
while True:
    current = button.value()
    if current == 1 and last == 0:
        state = not state
        led.value(state)
        time.sleep(0.2)
    last = current
```

**How it works**

1. `Pin(2, Pin.OUT)` makes GP2 an output for the LED.
2. `Pin(0, Pin.IN, Pin.PULL_DOWN)` makes GP0 an input and turns on its internal pull-down. Released reads 0, pressed reads 1.
3. `last` keeps the reading from the previous pass of the loop. `state` keeps the LED state.
4. `current == 1 and last == 0` is true only on the pass where the button goes from released to pressed. This change from 0 to 1 is a rising edge. Holding the button down does not toggle again.
5. `state = not state` flips the state. `not 0` gives `True` and `not True` gives `False`. `led.value()` takes `True` as 1 and `False` as 0.
6. `time.sleep(0.2)` waits 200 ms after each toggle, acting as a crude lockout. That helps with common button bounce, but is not a guarantee for every switch and blocks the rest of the loop during that time.
7. `last = current` saves the reading for the next pass.

| Pass | Button | `last` | `current` | Toggle? |
|---|---|---|---|---|
| 1 | released | 0 | 0 | no |
| 2 | pressed | 0 | 1 | yes |
| 3 | still pressed | 1 | 1 | no |
| 4 | released | 1 | 0 | no |

```mermaid
flowchart TD
    A["Read the button into current"] --> B{"current == 1 and last == 0?"}
    B -->|yes, a new press| C["state = not state, LED = state"]
    C --> D["Wait 0.2 s for the bounce to end"]
    D --> E["last = current"]
    B -->|no| E
    E --> A
```

## Button.py: the same idea, but slow

`IoT/PICO/code/Button.py`

```python
from machine import Pin
import time
led = Pin(0, Pin.OUT)
button = Pin(1, Pin.IN, Pin.PULL_DOWN)
s = 0
last = 0
while True:
    current=button.value()
    if current == 1 and last ==0:
        s=not s
        led.value(s)
    time.sleep(0.5)
    last = current
```

**How it works**

1. The LED is on GP0 and the button is on GP1 with the internal pull-down.
2. The edge test is the same as in `led.py`: toggle only when the reading goes from 0 to 1.
3. Here `time.sleep(0.5)` runs on every pass, not only after a toggle. So the program reads the button only twice per second.

| Program | When it sleeps | Button reads | Result |
|---|---|---|---|
| `led.py` | 0.2 s, only after a toggle | all the time while it waits for a press | fast reaction, debounced |
| `Button.py` | 0.5 s, on every pass | about 2 per second | slow reaction, short presses can be missed |

## Interrupts.py: a button interrupt

`IoT/PICO/code/Interrupts.py` (blank lines removed)

```python
from machine import Pin
import time
led1=Pin(0,Pin.OUT)
led2=Pin(1,Pin.OUT)
b=Pin(2,Pin.IN ,Pin.PULL_DOWN)
def press(pin):
    print("button pressed")
    led1.toggle()
    led2.value(0)
    time.sleep(1)
b.irq(trigger=Pin.IRQ_RISING, handler=press)
while True:
    print("Main loop")
    led2.value(1)
    time.sleep(1)
```

**How it works**

1. `led1` (GP0) and `led2` (GP1) are outputs. The button `b` on GP2 is an input with the internal pull-down.
2. `b.irq(trigger=Pin.IRQ_RISING, handler=press)` asks the hardware to watch GP2. On each rising edge (0 to 1, a press) MicroPython calls `press()`. The main loop does not read the button at all.
3. MicroPython passes the pin object to the handler, so `press` takes one parameter (`pin`).
4. `press()` prints "button pressed", flips `led1` with `toggle()` and turns `led2` off.
5. Then `press()` sleeps for 1 s. MicroPython runs this handler as a soft interrupt (the default): it waits for a safe point and then runs on the same thread as the main loop. So during that second the main loop stops. No "Main loop" text appears and `led2` stays off.
6. The main loop prints "Main loop" and turns `led2` on once per second. `led2` shows that the main loop is running.

```mermaid
sequenceDiagram
    participant M as Main loop
    participant H as Handler press
    M->>M: print Main loop, led2 on, sleep 1 s
    Note over M,H: button press, rising edge on GP2
    M->>H: MicroPython calls press with the pin
    H->>H: print, toggle led1, led2 off
    H->>H: sleep 1 s, the main loop is blocked
    H-->>M: return
    M->>M: next pass turns led2 on again
```

## Issues found

> [!bug] Button.py reacts slowly
> `time.sleep(0.5)` runs on every pass, so the button is read only twice per second. A press shorter than 0.5 s can be missed, and the LED can react up to 0.5 s late. A 20 ms polling interval improves response but can still miss short presses and does not guarantee debouncing for every switch. Use a stable-state time filter when the application needs reliable press events:
> ```python
>     time.sleep(0.02)    # read the button about 50 times per second
> ```

> [!bug] Interrupts.py: the handler sleeps for 1 s
> An interrupt handler should finish fast. `time.sleep(1)` inside `press()` stops the main loop for a full second on every press. Contact bounce can also make several rising edges for one press, and more of them when the button is released, so `press()` can run more than once. Let the handler only set a flag, and do the slow work and the debounce in the main loop:
> ```python
> pressed = False
>
> def press(pin):
>     global pressed
>     pressed = True                 # only set a flag, then return
>
> b.irq(trigger=Pin.IRQ_RISING, handler=press)
>
> while True:
>     if pressed:
>         time.sleep_ms(20)          # wait for the bounce to end
>         pressed = False            # forget the extra bounce edges
>         if b.value() == 1:         # still pressed, so it is a real press
>             print("button pressed")
>             led1.toggle()
>     led2.value(1)
>     time.sleep_ms(10)              # a short sleep keeps the loop quick
> ```
> The "Main loop" print is left out, because this loop runs about 100 times per second. A release bounce reads 0 after the 20 ms wait, so it no longer toggles `led1`.

## What I learned

- I learned that `Pin.PULL_DOWN` gives a button input a clean 0 when it is released, and then the button must go to 3V3.
- I learned to detect a press by comparing the new reading with the last one (a rising edge), so holding the button toggles only once.
- I learned that the place of `time.sleep()` matters: after a toggle it debounces, on every pass it makes the program slow.
- I learned to use `Pin.irq()` so the hardware tells my program about a press, instead of reading the pin all the time.
- I learned that an interrupt handler must be short, and a sleep inside it stops the main loop.

## Same idea on other boards

- [[8051 - Buttons and Logic Gates]]
- [[PIC - LED, Buttons and 7-Segment]]
- [[PIC - Timers, Interrupts and PWM]] (the RB0/INT interrupt)
- [[LPC2148 - GPIO, 7-Segment and Traffic Light]]
- [[STM32 - Bare-Metal GPIO]]
- [[STM32 - EXTI Interrupts]]
- [[ESP32 - Overview and Projects]] (a button and an LED in Arduino C++)
- [[Same Task on Every Board]]

## Key Takeaways

- They teach input and output pins, pull-down resistors, edge detection, debouncing, and why an interrupt handler must stay short.

> [!question] Self-test
> 1. Explain **Button.py: the same idea, but slow** in your own words.
> 2. What goes wrong on an MCU when **Interrupts.py: a button interrupt** is handled carelessly?
> 3. Give one embedded example of **Issues found**.
> 4. How would you test **What I learned** on the bench?

## Related

- [[Pico - Overview]], [[Pico - 7-Segment and LED Patterns]]
- [[GPIO]], [[Interrupts and ISRs]], [[ISR and RTOS Interaction]], [[Race Conditions and Critical Sections]]
- [[Digital Electronics for Firmware]], [[State Machines in Firmware]], [[Firmware Architectures]]
- [[Python Course]], [[3. Peripherals and Communication Protocols]]
