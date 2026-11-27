---
title: "Pico - ADC and DHT11"
type: project
tags: [embedded, pico, pico-w, micropython, adc, dht11, sensor]
board: "Raspberry Pi Pico W"
source: "IoT/PICO/code"
status: done
created: 2026-11-03
difficulty: intermediate
date: 2026-11-05
cssclasses: [lab-note, project-note]
---

# Pico - ADC and DHT11

> [!abstract] Summary
> `adc.py` reads the voltage on GP28 once per second and prints the raw number and the volts. `DHT11.py` reads the temperature and humidity from a DHT11 sensor on GP0.
> They teach the RP2040's 12-bit ADC, the 16-bit scale of `read_u16()`, the volts formula, and how to use a sensor driver module.

## Hardware and wiring

| Program | Signal | Pin | Notes |
|---|---|---|---|
| `adc.py` | analog input | GP28 = ADC2 (physical pin 34) | 0 V to 3.3 V only |
| `adc.py` | source | 3V3 (pin 36) and AGND (pin 33) | The variable names `potpin` and `pot` point to a potentiometer: its two ends go to 3V3 and AGND, and its middle pin (the wiper) goes to GP28. |
| `DHT11.py` | DHT11 data | GP0 (physical pin 1) | The line needs a pull-up resistor. Most DHT11 modules have one on the board. |
| `DHT11.py` | DHT11 power | 3V3 (pin 36) and GND | The DHT11 also runs at 3.3 V. Then the module's pull-up keeps the data line at 3.3 V, not 5 V. |

ADC inputs on the Pico W:

| ADC input | Pin | Use |
|---|---|---|
| ADC0 | GP26 (pin 31) | free |
| ADC1 | GP27 (pin 32) | free |
| ADC2 | GP28 (pin 34) | my `adc.py` |
| ADC3 | GP29 (not on the header) | measures VSYS / 3 on the board |
| ADC4 | inside the chip | temperature sensor |

## How the ADC works

An ADC (analog-to-digital converter) turns a voltage into a number. The RP2040 ADC is a SAR type (successive approximation register): it compares the input with test voltages, one bit at a time, from the top bit down. One sample takes 96 cycles of its 48 MHz clock, which is 2 µs, so it can make 500,000 samples per second.

The formula from my Pico-notes, for the 12-bit result:

```text
ADC_value = Vin / Vref x (2^12 - 1)

Vin = 1.65 V, Vref = 3.3 V  ->  0.5 x 4095 = about 2048
```

MicroPython's `read_u16()` gives 0 to 65535 (16 bits) on every board. On the RP2040 it scales the 12-bit result up to that range. So my code uses 65535 instead of 4095:

```text
volts = raw x 3.3 / 65535
```

| Vin | 12-bit result | `read_u16()` | Volts printed |
|---|---|---|---|
| 0 V | 0 | 0 | 0.0 |
| 1.65 V | about 2048 | about 32768 | 1.65 |
| 3.3 V | 4095 | 65535 | 3.3 |

| Value | Math | Result |
|---|---|---|
| Step size | 3.3 V / 4096 | about 0.8 mV |
| `read_u16()` step | 65536 / 4096 | the number moves in steps of about 16 |
| Real precision | 8.7 ENOB (effective number of bits) in the RP2040 datasheet | the reading moves by several steps even when the input is steady |

The 16-bit number looks finer, but it holds no more detail than the 12-bit result.

```mermaid
flowchart LR
    P["Voltage on GP28, 0 to 3.3 V"] --> S["12-bit SAR ADC, 0 to 4095"]
    S --> U["read_u16 scales it to 0 to 65535"]
    U --> V["volts = raw x 3.3 / 65535"]
```

> [!warning] Never put more than 3.3 V on an ADC pin
> The RP2040 datasheet says the ADC input must not go above IOVDD (3.3 V). A higher voltage pushes current through the protection diodes and can damage the chip. Use a voltage divider (two resistors) for bigger signals.

## adc.py: read the voltage on GP28

`IoT/PICO/code/adc.py` (blank lines removed)

```python
import machine
import time
potpin=28
pot=machine.ADC(potpin)
while True:
    potval=pot.read_u16()
    volt=potval*3.3 /65535
    print(potval)
    print(round(volt ,2))
    time.sleep(1)
```

**How it works**

1. `machine.ADC(28)` opens the ADC on GP28. MicroPython reads 28 as a pin number, so this is ADC input 2. It also puts the pin in high-impedance mode, so the digital part of the pin does not load the signal (MicroPython rp2 quick reference).
2. `pot.read_u16()` makes one conversion and returns 0 to 65535.
3. `potval*3.3 /65535` turns the number into volts. 65535 stands for 3.3 V.
4. `round(volt ,2)` keeps 2 decimal places, for example `1.65`.
5. `time.sleep(1)` repeats this once per second. Each pass prints two lines: the raw number and the volts.

## DHT11.py: temperature and humidity

`IoT/PICO/code/DHT11.py` (blank lines removed)

```python
from machine import Pin
import dht
import utime as time
dht_pin=Pin(0)
sensor = dht.DHT11(dht_pin)
while True:
    sensor.measure()
    temp=sensor.temperature()
    hum=sensor.humidity()
    print("Temperature:",temp,'C',"humidity:",hum, '%',end="\r")
    time.sleep(1)
```

**How it works**

1. `dht` is a driver module that comes with MicroPython. `dht.DHT11(dht_pin)` connects it to GP0.
2. `utime` is the old name of the `time` module. `import utime as time` lets the code call it `time`.
3. The DHT11 uses one data wire for both directions. `sensor.measure()` pulls the line low to wake the sensor. The sensor answers with 40 bits: 16 bits of humidity, 16 bits of temperature and an 8-bit checksum. The driver does this exact timing for me.
4. `sensor.temperature()` returns °C and `sensor.humidity()` returns % relative humidity, both from the last `measure()`.
5. `end="\r"` ends the line with a carriage return instead of a new line. The cursor goes back to the start of the same line, so in a terminal each new reading prints over the old one.
6. The loop reads once per second. That is the fastest rate the DHT11 allows, according to the MicroPython DHT tutorial.

## Issues found

> [!bug] DHT11.py stops at the first failed reading
> `sensor.measure()` raises an exception when the sensor does not answer (for example `OSError: [Errno 110] ETIMEDOUT`) or when the data fails the checksum. A loose wire or electrical noise is enough. The code has no `try`/`except`, so the error ends the whole program. My ESP32 DHT11 program already catches it (see [[ESP32 - Overview and Projects]]). The same fix here:
> ```python
> while True:
>     try:
>         sensor.measure()
>         temp=sensor.temperature()
>         hum=sensor.humidity()
>         print("Temperature:",temp,'C',"humidity:",hum, '%',end="\r")
>     except Exception as e:
>         print("DHT11 read failed:", e)
>     time.sleep(1)
> ```

## What I learned

- I learned that the RP2040 ADC has 12 bits (0 to 4095), and MicroPython's `read_u16()` scales the result to 0 to 65535.
- I learned to turn a raw reading into volts with raw x 3.3 / 65535.
- I learned that only GP26, GP27 and GP28 on the header can read analog voltages, and never above 3.3 V.
- I learned that a DHT11 sends its data on one wire, and a driver module does the timing for me.
- I learned that a sensor read can fail, so a program should catch the error and keep running.

## Same idea on other boards

- [[PIC - ADC and Internal EEPROM]]
- [[STM32 - ADC]]
- [[ESP32 - Overview and Projects]] (a DHT11 with MicroPython on the ESP32)
- [[Same Task on Every Board]]

## Key Takeaways

- `adc.py` reads the voltage on GP28 once per second and prints the raw number and the volts.
- `DHT11.py` reads the temperature and humidity from a DHT11 sensor on GP0.
- They teach the RP2040's 12-bit ADC, the 16-bit scale of `read_u16()`, the volts formula, and how to use a sensor driver module.

> [!question] Self-test
> 1. Explain **How the ADC works** in your own words.
> 2. What goes wrong on an MCU when **adc.py: read the voltage on GP28** is handled carelessly?
> 3. Give one embedded example of **DHT11.py: temperature and humidity**.
> 4. How would you test **Issues found** on the bench?

## Related

- [[Pico - Overview]], [[ADC and DAC]], [[Interfacing Sensors and Displays]]
- [[1.2.Type Conversion and Casting]] (the int to float step in the volts formula)
- [[1.1.Data Types and Fixed-Width Integers]] (what "u16" means)
- [[Digital Electronics for Firmware]], [[Python Course]]
