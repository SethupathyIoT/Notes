---
title: "Pico - Overview"
type: project
tags: [embedded, pico, pico-w, rp2040, micropython, c-sdk]
board: "Raspberry Pi Pico W"
source: "IoT/PICO"
status: done
created: 2026-11-03
difficulty: intermediate
date: 2026-11-05
cssclasses: [lab-note, project-note]
---

# Pico - Overview

> [!abstract] Summary
> My Raspberry Pi Pico W programs are MicroPython scripts, plus one unfinished C SDK test. They go from a button and an LED to UART commands, an I2C LCD and Wi-Fi.
> This note covers the RP2040 chip, the Pico W pins, how I flash MicroPython, my 12-step task list and the list of project notes.

## Hardware and wiring

| Item | Value | Notes |
|---|---|---|
| Board | Raspberry Pi Pico W | an RP2040 board with a wireless chip, 51 mm x 21 mm, 40 pins |
| CPU | 2 x Arm Cortex-M0+ | up to 133 MHz. The two cores can run code at the same time. |
| SRAM | 264 KB | in six banks: 4 x 64 KB and 2 x 4 KB |
| Flash | 2 MB, Winbond W25Q16JV | a separate QSPI chip (quad SPI: SPI with 4 data lines). The RP2040 runs code straight from it (XIP, "execute in place") through a 16 KB cache. |
| Wireless | Infineon CYW43439 | 2.4 GHz Wi-Fi 4 (802.11n) and Bluetooth 5.2. It talks to the RP2040 over SPI. As an access point it takes up to 4 clients. |
| GPIO | 26 pins on the header | GP0-GP22 are digital only. GP26-GP28 can also read analog voltages. All pins use 3.3 V. |
| ADC | 12-bit, 500 ksps | ksps = thousand samples per second. Five inputs: GP26-GP29 and an internal temperature sensor. |
| Peripherals | 2 x UART, 2 x I2C, 2 x SPI, 16 PWM channels, USB 1.1 | USB works as a device or as a host |
| PIO | 2 blocks, 8 state machines | PIO = programmable I/O: small engines that run their own pin programs, for example for WS2812 LEDs or VGA |
| Power | VSYS input 1.8 V to 5.5 V | a buck-boost SMPS (switch-mode power supply, RT6154) makes the 3.3 V. USB, one Li-ion cell or three AA cells all work. |
| Debug | 3-pin SWD port | SWD = Serial Wire Debug, for flashing and live debugging |
| Temperature | -20 °C to 70 °C | operating range from the Pico W datasheet |

The facts come from my Pico-notes, the Pico W datasheet (`Doc/PICO_Refrens.pdf`) and the RP2040 datasheet (`Doc/RP2040_Datasheet.pdf`).

| Tool | Files | What I used it for |
|---|---|---|
| MicroPython v1.28.0 for Pico W | `Firmware/RPI_PICO_W-20260406-v1.28.0.uf2` | runs all my `.py` programs |
| Pico C/C++ SDK with CMake | `build/CMakeLists.txt`, `build/main.c` | a first C blink test, not built yet (see [[Pico - Overview#Issues found]]) |

## Inside the RP2040

![[Attachments/rp2040_block_diagram.png|600]]

- **Proc0 and Proc1** are the two Cortex-M0+ cores.
- **SIO** (single-cycle IO) sits right next to the cores. It holds the GPIO registers, so a core can set or read a pin in one clock cycle.
- **Peripherals**: two SPI, two UART and two I2C blocks, PWM, a timer, the RTC (real-time clock), the watchdog, and the ADC with its temperature sensor (TS).
- **PIO0 and PIO1** are the two programmable I/O blocks.
- **Memory**: the ROM (it holds the USB boot code), six SRAM banks, and the XIP cache for the external flash.
- **IOs**: GPIO 0-29, the QSPI pins for the flash, the SWD pins and the crystal.

![[Attachments/rp2040_bus_fabric.png|600]]

The bus fabric connects the bus masters (blocks that start a read or a write) to the memories and peripherals.

| Part | What it does |
|---|---|
| 4 masters | core 0, core 1, DMA read and DMA write. DMA (direct memory access) copies data while the cores do other work. |
| AHB-Lite crossbar 4:10 | links the 4 masters to 10 ports. Up to four transfers can happen in the same cycle when they go to different ports. |
| Memory ports | ROM (16 KB), SRAM0-SRAM3 (64 KB each), SRAM4-SRAM5 (4 KB each), flash XIP |
| AHB-Lite splitter | PIO0, PIO1 and USB share one crossbar port |
| APB bridge | the slower peripherals: UART0/1, SPI0/1, I2C0/1, ADC, PWM, timer, watchdog, RTC |

Each SRAM bank has its own port, so core 0 and core 1 can use two different banks at the same time without waiting.

## GPIO registers and function select

MicroPython's `Pin` class and the C SDK's `gpio_put()` write the SIO registers for me. Bit n of each register is pin GPn.

| Register | Address | What it does |
|---|---|---|
| `GPIO_IN` | 0xD0000004 | read: the level on every pin |
| `GPIO_OUT` | 0xD0000010 | the output level of every pin |
| `GPIO_OUT_SET` | 0xD0000014 | each 1 bit sets that output high |
| `GPIO_OUT_CLR` | 0xD0000018 | each 1 bit sets that output low |
| `GPIO_OUT_XOR` | 0xD000001C | each 1 bit toggles that output |
| `GPIO_OE` | 0xD0000020 | output enable: 1 = output, 0 = input |

The SET, CLR and XOR registers work like `IOSET0` and `IOCLR0` on the LPC2148 (see [[LPC2148 - Overview]]): one write changes only the pins I pick.

Each pin can do several jobs. The FUNCSEL field in the pin's control register picks one. F5 (SIO) is plain GPIO. The first rows of the function table in the RP2040 datasheet:

| Pin | F1 | F2 | F3 | F4 | F5 |
|---|---|---|---|---|---|
| GP0 | SPI0 RX | UART0 TX | I2C0 SDA | PWM0 A | SIO |
| GP1 | SPI0 CSn | UART0 RX | I2C0 SCL | PWM0 B | SIO |
| GP2 | SPI0 SCK | UART0 CTS | I2C1 SDA | PWM1 A | SIO |

That is why GP0 and GP1 are UART0 in one of my programs and I2C0 in another (see [[Pico - UART, I2C LCD and Wi-Fi]]). `UART(0, tx=0, rx=1)` and `I2C(0, scl=Pin(1), sda=Pin(0))` set FUNCSEL for me, the same job PINSEL does on the LPC2148.

After reset, every user GPIO pad has its pull-down on, its Schmitt trigger on, and its drive setting at 4 mA. This setting describes the load current for which the specified output voltage is guaranteed; it is not a current limiter (RP2040 data sheet, pad control registers).

## Pico W pinout and power pins

![[Attachments/pico_w_gpio_pinout.png|500]]

The picture shows the GP numbers (green) and the physical pin numbers (grey). The pins without a GP label are power, ground and control pins:

| Pin | Name | What it does |
|---|---|---|
| 40 | VBUS | USB input, 5 V ± 10 %. It is 0 V when no USB is plugged in. |
| 39 | VSYS | main power input, 1.8 V to 5.5 V. USB feeds it through a Schottky diode, and the SMPS makes 3.3 V from it. |
| 37 | 3V3_EN | enable pin of the SMPS, pulled up to VSYS by 100 kΩ. Connect it to GND to switch off the 3.3 V and the RP2040. |
| 36 | 3V3 | 3.3 V output for sensors and modules. Keep the load under 300 mA. |
| 35 | ADC_VREF | reference voltage of the ADC. On the Pico W it is the 3.3 V supply after a filter. |
| 33 | AGND | ground reference for the ADC pins GP26-GP29 |
| 30 | RUN | enable pin of the RP2040, with a pull-up of about 50 kΩ inside the chip. Connect it to GND to reset the board. |
| 3, 8, 13, 18, 23, 28, 38 | GND | ground |

Some RP2040 pins are used on the board and do not reach the header:

| Signal | Job on the Pico W |
|---|---|
| GP23 | turns the wireless chip on |
| GP24 | wireless SPI data and IRQ |
| GP25 | wireless SPI chip select. When it is high, GP29 can also measure VSYS. |
| GP29 | wireless SPI clock, and ADC3 for VSYS / 3 |
| WL_GPIO0 | the user LED. This is a pin of the CYW43439, not of the RP2040. |
| WL_GPIO1 | power-save pin of the SMPS |
| WL_GPIO2 | VBUS sense: high when USB power is present |

> [!warning] The onboard LED is `Pin("LED")` on the Pico W
> On the plain Pico the LED is on GP25. On the Pico W it is on the wireless chip (WL_GPIO0), and GP25 is the wireless chip select. The example `led = Pin(25, Pin.OUT)` in my Pico-notes is for the plain Pico. On the Pico W:
> ```python
> from machine import Pin
> led = Pin("LED", Pin.OUT)   # onboard LED, through the CYW43439
> led.toggle()
> ```

> [!tip] Keep the antenna free
> The antenna sits on the short edge opposite the USB port. Metal under or near it lowers the Wi-Fi range.

## Flashing MicroPython with BOOTSEL

`IoT/PICO/Firmware/RPI_PICO_W-20260406-v1.28.0.uf2`

| Part of the name | Meaning |
|---|---|
| `RPI_PICO_W` | the build for the Pico W. It includes the Wi-Fi driver, which the plain Pico build does not have. |
| `20260406` | build date, 6 April 2026 |
| `v1.28.0` | MicroPython version |
| `.uf2` | a UF2 (USB Flashing Format) file, the format the boot ROM accepts |

```mermaid
flowchart LR
    A["Hold BOOTSEL"] --> B["Plug in USB"]
    B --> C["Drive RPI-RP2 appears"]
    C --> D["Copy the .uf2 file"]
    D --> E["Board writes flash and restarts"]
    E --> F["MicroPython REPL on USB serial"]
```

1. Unplug the USB cable and hold the BOOTSEL button.
2. Plug the cable in, then let go of the button.
3. The Pico W shows up as a USB drive named RPI-RP2. The boot ROM makes this drive, and ROM cannot be erased by mistake.
4. Drag the `.uf2` file onto the drive. The board writes it into flash and restarts by itself.
5. The board now shows up as a USB serial port. An editor such as Thonny opens the REPL there. The REPL (read-eval-print loop) is the `>>>` prompt where I type Python lines and see the `print()` output.
6. To run a program at power-up without a PC, save it on the board as `main.py`.

## Task list from my Pico-notes

My Pico-notes end with 12 tasks to do in order. This table shows which ones have code.

| # | Task | Code | Note |
|---|---|---|---|
| 1 | Blink LED | only in Pico-notes (GP2), plus the C test `build/main.c` (GP0) | this note, below |
| 2 | Read button | `led.py` (the same code as in Pico-notes), `Button.py` | [[Pico - GPIO, Buttons and Interrupts]] |
| 3 | Pull-up resistor | no file. All my button programs use `Pin.PULL_DOWN`. | [[Pico - GPIO, Buttons and Interrupts]] |
| 4 | PWM LED dimming | no code yet | |
| 5 | Servo motor | no code yet | |
| 6 | ADC potentiometer | `adc.py` | [[Pico - ADC and DHT11]] |
| 7 | Interrupt button | `Interrupts.py` | [[Pico - GPIO, Buttons and Interrupts]] |
| 8 | I2C OLED | no OLED code. `Protocol/i2c_lcd.py` drives a character LCD over I2C instead. | [[Pico - UART, I2C LCD and Wi-Fi]] |
| 9 | SPI display | no code yet | |
| 10 | UART debugging | `Protocol/Uart.py` (LED commands over UART) | [[Pico - UART, I2C LCD and Wi-Fi]] |
| 11 | PIO WS2812 LEDs | no code yet | |
| 12 | Logic analyzer debugging | no code yet | |

Programs that are not on the list: the 7-segment display and LED patterns, the DHT11 sensor and the Wi-Fi connection.

## Task 1: Blink LED

`IoT/PICO/Doc/Pico-notes.odt`, section "1.LED BLINK":

```python
from machine import Pin
import time
led=Pin(2,Pin.OUT)
while True:
    led.value(1)
    time.sleep(1)
    led.value(0)
time.sleep(1)
```

**How it works (as written)**

1. `Pin(2,Pin.OUT)` makes GP2 (physical pin 4) an output.
2. `led.value(1)` drives GP2 to 3.3 V and the LED turns on. `time.sleep(1)` waits 1 s.
3. `led.value(0)` drives GP2 to 0 V and the LED turns off.
4. The last `time.sleep(1)` has no indent, so it is not part of the loop. Python never reaches it, because `while True` never ends. See [[Pico - Overview#Issues found]].

## C SDK test: build/main.c

`IoT/PICO/build/main.c`

```c
#include "pico/stdlib.h"
int main()
{
    gpio_init(0);
    gpio_set_dir(0, GPIO_OUT);
    while (1)
    {
        gpio_put(0, 1);
        sleep_ms(500);
        gpio_put(0, 0);
        sleep_ms(500);
    }
}
```

`IoT/PICO/build/CMakeLists.txt`

```cmake
cmake_minimum_required(VERSION 3.13)
include($ENV{PICO_SDK_PATH}/external/pico_sdk_import.cmake)
project(blink C CXX ASM)
pico_sdk_init()
add_executable(blink
    main.c
)
target_link_libraries(blink pico_stdlib)
pico_add_extra_outputs(blink)
```

**How it works**

1. `gpio_init(0)` gives GP0 to the SIO (plain GPIO). The pin starts as an input with its output value at 0.
2. `gpio_set_dir(0, GPIO_OUT)` makes GP0 an output. This sets bit 0 in `GPIO_OE`.
3. `gpio_put(0, 1)` drives GP0 high and `gpio_put(0, 0)` drives it low. `sleep_ms(500)` waits 500 ms, so the LED blinks once per second.
4. In `CMakeLists.txt`, the `include(...)` line loads the SDK. It must come before `project()`.
5. `pico_sdk_init()` sets up the SDK, and `target_link_libraries(blink pico_stdlib)` adds the GPIO and time functions.
6. `pico_add_extra_outputs(blink)` also makes `blink.uf2`. It is flashed the same way as the MicroPython file.

## Docs in IoT/PICO/Doc

| File | What it is |
|---|---|
| `Pico-notes.odt` | my own notes (17 May 2026): Pico W features, important pins, 24 GPIO topics, the task list and the code for tasks 1 and 2 |
| `Pico-notes.pdf` | an older 4-page export (14 May 2026) with only the feature list and the important pins |
| `PICO_Refrens.pdf` | the Raspberry Pi Pico W Datasheet (28 pages, 2024 build): pinout, power, flashing, wireless |
| `RP2040_Datasheet.pdf` | the RP2040 chip datasheet (642 pages): registers, GPIO, ADC, electrical limits |
| `Raspberry_pico-C-SDK.pdf` | the Raspberry Pi Pico-series C/C++ SDK book (745 pages, July 2025 build) |
| `picow-pinout.svg`, `Output_pin.png` | Pico W pinout pictures. `Output_pin.png` is the same file as `Attachments/pico_w_gpio_pinout.png` above. |
| `Raspberry-Pi-Pico-R3-A4-Board-RP2040-Pinout-GPIOs.png` | the plain Pico pinout (the same file as `Attachments/pico_pinout.png` in my vault) |

## Projects

| Note | Files in `IoT/PICO/code` | File dates | What it covers |
|---|---|---|---|
| [[Pico - GPIO, Buttons and Interrupts]] | `led.py`, `Button.py`, `Interrupts.py` | 16 to 19 May 2026 | a button toggles an LED, edge detection, a pin interrupt |
| [[Pico - 7-Segment and LED Patterns]] | `7seg.py`, `7seg own.py`, `Led.py` and two copies | 16 to 18 May 2026 | digits 0-9 on a 7-segment display, 4-LED patterns from hex values |
| [[Pico - ADC and DHT11]] | `adc.py`, `DHT11.py` | 18 and 23 May 2026 | a voltage on GP28, temperature and humidity |
| [[Pico - UART, I2C LCD and Wi-Fi]] | `Protocol/Uart.py`, `Protocol/i2c_lcd.py`, `IoT/Wifi/wifi.py` | 20 to 24 May 2026 | LED commands over UART, text on an I2C LCD, Wi-Fi station mode |

The firmware file is dated 14 May 2026, and the code files 16 to 24 May 2026.

## Issues found

> [!bug] Blink code: the last sleep is outside the loop
> In Pico-notes the second `time.sleep(1)` has lost its indent. The LED is off for only microseconds before `led.value(1)` runs again, so it looks on all the time. Indent the line so it belongs to the loop:
> ```python
> while True:
>     led.value(1)
>     time.sleep(1)
>     led.value(0)
>     time.sleep(1)
> ```

> [!bug] The C SDK build stopped before it built anything (unfinished)
> `build/` holds `CMakeCache.txt`, but no `build.ninja` (the build file for the Ninja generator in the cache) and no `blink.uf2`. The cache names the PC compiler `/usr/bin/cc` instead of `arm-none-eabi-gcc`, so CMake did not load the SDK. The `include($ENV{PICO_SDK_PATH}/...)` line needs the `PICO_SDK_PATH` variable, and it was most likely not set.
> The cache also stores the old path `/home/moon/Documents/IoT/IOT/PICO/build` (capital `IOT`). CMake refuses to reuse a cache made in another folder, so delete `CMakeCache.txt` and `CMakeFiles/` first. Then keep `main.c` and `CMakeLists.txt` in a project folder and build inside a `build` folder in it (fish shell):
> ```text
> set -gx PICO_SDK_PATH ~/pico-sdk     # the folder where the SDK is
> mkdir build
> cd build
> cmake -G Ninja -DPICO_BOARD=pico_w ..
> ninja                                # makes blink.uf2
> ```

## What I learned

- I learned that the Pico W has 26 GPIO pins on the header, all at 3.3 V, and only GP26-GP28 can read analog voltages.
- I learned to flash MicroPython by holding BOOTSEL and copying a `.uf2` file to the RPI-RP2 drive.
- I learned that VSYS takes 1.8 V to 5.5 V and the board makes its own 3.3 V.
- I learned that one pin can do several jobs: my programs use GP0 and GP1 as UART0 in one file and as I2C0 in another.
- I learned that a C SDK project needs `PICO_SDK_PATH` and a separate build folder before CMake can make a `.uf2` file.
- I learned that indentation is part of the logic in Python: one missing indent breaks the blink loop.

## Same idea on other boards

- [[8051 - Overview]]
- [[PIC - Overview]]
- [[LPC2148 - Overview]]
- [[STM32 - Overview]]
- [[ESP32 - Overview and Projects]]
- [[Same Task on Every Board]]

## Key Takeaways

- My Raspberry Pi Pico W programs are MicroPython scripts, plus one unfinished C SDK test.
- They go from a button and an LED to UART commands, an I2C LCD and Wi-Fi.
- This note covers the RP2040 chip, the Pico W pins, how I flash MicroPython, my 12-step task list and the list of project notes.

> [!question] Self-test
> 1. Explain **Inside the RP2040** in your own words.
> 2. What goes wrong on an MCU when **GPIO registers and function select** is handled carelessly?
> 3. Give one embedded example of **Pico W pinout and power pins**.
> 4. How would you test **Flashing MicroPython with BOOTSEL** on the bench?

## Related

- [[GPIO]], [[Memory-Mapped IO]], [[Bitwise Operations]]
- [[Memory Map and Buses]], [[Clock System]], [[Flash, SRAM and EEPROM]], [[Microcontroller vs Microprocessor]]
- [[Toolchains and IDEs]], [[Compilation Process]], [[HAL vs LL vs Bare-Metal]]
- [[Wireless Basics]], [[Datasheets and Books]], [[Python Course]]
- [[0.Embedded C Index]], [[2. Microcontroller Architecture]], [[00 - IoT Journey Index]]
