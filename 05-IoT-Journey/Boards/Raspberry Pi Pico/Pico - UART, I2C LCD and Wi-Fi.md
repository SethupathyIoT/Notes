---
title: "Pico - UART, I2C LCD and Wi-Fi"
type: project
tags: [embedded, pico, pico-w, micropython, uart, i2c, lcd, pcf8574, wifi]
board: "Raspberry Pi Pico W"
source: "IoT/PICO/code"
status: done
created: 2026-11-03
difficulty: intermediate
date: 2026-11-05
cssclasses: [lab-note, project-note]
---

# Pico - UART, I2C LCD and Wi-Fi

> [!abstract] Summary
> Three communication programs: `Protocol/Uart.py` switches an LED from text commands at 9600 baud, `Protocol/i2c_lcd.py` prints "Hello Moon" on a character LCD through a PCF8574 I2C backpack, and `IoT/Wifi/wifi.py` joins a Wi-Fi network and prints its IP address.
> They teach UART pins and baud rate, I2C addresses, 4-bit LCD commands and Wi-Fi station mode.

## Hardware and wiring

| Program | Signal | Pin | Notes |
|---|---|---|---|
| `Uart.py` | UART0 TX | GP0 (physical pin 1) | goes to RX of the other device, for example a 3.3 V USB-serial adapter |
| `Uart.py` | UART0 RX | GP1 (pin 2) | goes to TX of the other device |
| `Uart.py` | GND | any GND pin | both devices need a common ground |
| `Uart.py` | LED | GP2 (pin 4) | on after the command "1" |
| `i2c_lcd.py` | I2C0 SDA | GP0 (pin 1) | data line |
| `i2c_lcd.py` | I2C0 SCL | GP1 (pin 2) | clock line |
| `i2c_lcd.py` | LCD backpack | PCF8574 at address 0x27 | bit map below |
| `wifi.py` | antenna | on the board | no wiring |

TX always goes to RX, and RX to TX. GP0 and GP1 can be UART0 or I2C0 because of the pin function table in [[Pico - Overview#GPIO registers and function select]].

> [!warning] 5 V modules on 3.3 V pins
> Some LCD backpacks run from 5 V and have pull-up resistors to their own 5 V supply. Then SDA and SCL rest at 5 V, above the Pico's 3.8 V absolute limit. Use a level shifter, or pull-ups to 3.3 V. A USB-serial adapter must also use 3.3 V signal levels.

## Protocol/Uart.py: LED commands over UART

`IoT/PICO/code/Protocol/Uart.py` (blank lines removed)

```python
from machine import UART ,Pin
import time
uart = UART(0, baudrate=9600, tx=0, rx=1)
led=Pin(2,Pin.OUT)
uart.write("connected\n")
while True:
    if uart.any():
        val = uart.read().decode().strip()
        print(val)
        if val=="1":
            led.value(1)
            print("on")
            uart.write("on\n")
        else:
            led.value(0)
            uart.write("off\n")
```

**How it works**

1. `UART(0, baudrate=9600, tx=0, rx=1)` sets up UART0 with TX on GP0 and RX on GP1. The default frame is 8N1: 8 data bits, no parity bit, 1 stop bit.
2. `uart.write("connected\n")` sends a greeting to the other device.
3. `uart.any()` returns how many received bytes are waiting. 0 means nothing came, so the loop goes round again.
4. `uart.read()` takes all waiting bytes as a `bytes` object. `.decode()` turns them into a text string, and `.strip()` removes spaces and the Enter characters (`\r` and `\n`) at both ends.
5. `print(val)` shows the text on the USB console (the REPL). That is a different channel from the UART pins.
6. The text "1" turns the LED on and sends back "on". Any other text turns the LED off and sends back "off".

| Value | Math | Result |
|---|---|---|
| One bit at 9600 baud | 1 / 9600 s | about 104 µs |
| One 8N1 frame | 10 bits (start + 8 data + stop) | about 1.04 ms |
| Bytes per second | 9600 / 10 | 960 at most |
| The reply "on\n" | 3 frames | about 3.1 ms |

![[Attachments/uart_frame.svg|600]]

The picture shows one 8N1 frame for the letter 'S'. The line rests at 1, the start bit is 0, the data goes out with bit 0 first, and the stop bit is 1.

## Protocol/i2c_lcd.py: text on an I2C LCD

`IoT/PICO/code/Protocol/i2c_lcd.py` (blank lines removed)

```python
from machine import Pin, I2C
from time import sleep
# setup I2C
i2c = I2C(0, scl=Pin(1), sda=Pin(0), freq=400000)
LCD_ADDR = 0x27
ENABLE = 0b00000100
RS = 0b00000001
def lcd_write(byte, mode=0):
    high = mode | (byte & 0xF0) | 0x08
    low = mode | ((byte << 4) & 0xF0) | 0x08
    i2c.writeto(LCD_ADDR, bytes([high | ENABLE]))
    sleep(0.0005)
    i2c.writeto(LCD_ADDR, bytes([high]))
    sleep(0.0005)
    i2c.writeto(LCD_ADDR, bytes([low | ENABLE]))
    sleep(0.0005)
    i2c.writeto(LCD_ADDR, bytes([low]))
    sleep(0.0005)
def lcd_cmd(cmd):
    lcd_write(cmd, 0)
def lcd_data(data):
    lcd_write(data, RS)
def lcd_init():
    sleep(0.05)
    lcd_cmd(0x33)
    lcd_cmd(0x32)
    lcd_cmd(0x28)
    lcd_cmd(0x0C)
    lcd_cmd(0x06)
    lcd_cmd(0x01)
    sleep(0.005)
def lcd_print(text):
    for char in text:
        lcd_data(ord(char))
lcd_init()
lcd_print("Hello Moon")
```

The PCF8574 is an I2C I/O expander: each byte written to address 0x27 appears on its 8 output pins P0-P7, and those pins drive the LCD. The masks in the code match the usual backpack wiring:

| PCF8574 pin | Mask | LCD signal | In my code |
|---|---|---|---|
| P0 | 0x01 | RS (register select): 0 = command, 1 = character | `RS = 0b00000001`, passed in as `mode` |
| P1 | 0x02 | RW: 0 = write | never set, so the LCD is always written |
| P2 | 0x04 | EN (enable): the LCD takes the data when EN falls | `ENABLE = 0b00000100` |
| P3 | 0x08 | backlight | `0x08` in every write keeps the light on |
| P4-P7 | 0xF0 | D4-D7, one half of a byte (a nibble) | `byte & 0xF0` and `(byte << 4) & 0xF0` |

**How it works**

1. `I2C(0, scl=Pin(1), sda=Pin(0), freq=400000)` sets up I2C0 with SCL on GP1 and SDA on GP0, at a 400 kHz clock.
2. The LCD runs in 4-bit mode: only D4-D7 are connected, so each byte goes over in two nibbles. `high` holds the top nibble. `low` holds the bottom nibble, moved up into bits 4-7 by `byte << 4`.
3. Each nibble is written twice, first with EN = 1 and then with EN = 0. The LCD reads the nibble on that falling edge. Every write is followed by a 0.5 ms wait.
4. `lcd_cmd()` sends a byte with RS = 0 (a command). `lcd_data()` sends it with RS = 1 (a character).
5. `lcd_print()` sends the ASCII code of each character. `ord("H")` is 0x48.
6. The program has no loop. After "Hello Moon" it ends, and the text stays on the screen.

The four writes for the character "H" (0x48, RS = 1). The bits do not overlap, so OR gives the same result as adding:

| Write | Bits | Byte sent |
|---|---|---|
| top nibble, EN = 1 | RS 0x01 + data 0x40 + light 0x08 + EN 0x04 | 0x4D |
| top nibble, EN = 0 | 0x01 + 0x40 + 0x08 | 0x49 |
| bottom nibble, EN = 1 | 0x01 + data 0x80 + 0x08 + 0x04 | 0x8D |
| bottom nibble, EN = 0 | 0x01 + 0x80 + 0x08 | 0x89 |

`(0x48 << 4) & 0xF0` = `0x480 & 0xF0` = 0x80, so the bottom nibble 8 lands in bits 4-7.

| Step in `lcd_init()` | Meaning |
|---|---|
| `sleep(0.05)` | wait 50 ms after power-up |
| `0x33` | sends the nibbles 3 and 3: the first two "reset" steps |
| `0x32` | sends 3 once more, then 2: the LCD switches to 4-bit mode |
| `0x28` | function set: 4-bit bus, 2 lines, 5x8 dot font |
| `0x0C` | display on, cursor off, blink off |
| `0x06` | entry mode: the cursor moves right after each character |
| `0x01` | clear the screen and go to the first position. It needs about 1.5 ms, and the code waits 5 ms after it. |

| Value | Math | Result |
|---|---|---|
| One I2C write | start + address byte + data byte + stop, about 20 clock cycles at 400 kHz | about 50 µs |
| One character | 4 writes + 4 waits of 0.5 ms | about 2.2 ms |
| "Hello Moon" | 10 characters | about 22 ms |

> [!tip] When the screen stays empty
> Run `print(i2c.scan())`. It lists every address that answers on the bus. PCF8574 backpacks usually answer at 0x27 and PCF8574A backpacks at 0x3F. If the address is right, turn the contrast screw on the backpack.

> [!tip] Start-up timing
> The HD44780 LCD controller asks for more than 4.1 ms after the first 0x3 nibble. `lcd_cmd(0x33)` sends its two nibbles only about 1 ms apart. Most modules start anyway. If the screen stays blank after a cold power-up, write a small function that sends one nibble, and wait 5 ms after the first one.

## IoT/Wifi/wifi.py: join a Wi-Fi network

`IoT/PICO/code/IoT/Wifi/wifi.py` (Wi-Fi name and password replaced, blank lines removed)

```python
import socket
import time
import network
ssid="your-ssid"
password ="your-password"
wifi=network.WLAN(network.STA_IF)
wifi.active(True)
print("connecting Wifi....")
wifi.connect(ssid, password)
while not wifi.isconnected():
    print("connecting....")
    time.sleep(1)
print("connected!")
print("IP address:",wifi.ifconfig()[0])
```

**How it works**

1. `network.WLAN(network.STA_IF)` picks the station interface. In station (STA) mode the Pico W joins an existing router, like a phone does. In the other mode, access point (AP), the Pico W makes its own network for other devices to join.
2. `wifi.active(True)` switches the interface on, which powers up the CYW43439 radio.
3. `wifi.connect(ssid, password)` starts joining the network. It returns at once, and the joining goes on in the background.
4. The `while` loop prints "connecting...." once per second until `isconnected()` is true. That happens when the Pico W has joined and has an IP address from the router.
5. `wifi.ifconfig()` returns four values: the IP address, the subnet mask, the gateway and the DNS server. `[0]` picks the IP address.
6. `import socket` is not used yet. Sockets are the next step for a small web server or a TCP client.

```mermaid
stateDiagram-v2
    [*] --> Off
    Off --> Active: wifi.active(True)
    Active --> Connecting: wifi.connect(ssid, password)
    Connecting --> Connecting: not connected yet, wait 1 s
    Connecting --> Connected: the router gives an IP address
    Connected --> [*]: print the IP address
```

## Issues found

> [!bug] Uart.py: the Enter key can switch the LED off again
> `uart.read()` returns only the bytes that have arrived so far. Many terminal programs send each key as soon as I press it. Then "1" arrives alone and turns the LED on, and the Enter key arrives later in its own read. `.strip()` turns `"\r"` into an empty string, the `else` branch runs, and the LED goes off again. Skip empty text:
> ```python
>         val = uart.read().decode().strip()
>         if val == "":
>             continue            # only Enter or spaces arrived
>         print(val)
> ```

> [!bug] i2c_lcd.py: 400 kHz is faster than the PCF8574 is rated for
> The [NXP PCF8574 datasheet](https://www.mouser.com/datasheet/2/302/PCF8574_PCF8574A-3139141.pdf) describes a 100 kHz I2C interface. Many modules still work at 400 kHz, but 100 kHz is the safe value. The LCD stays fast enough, because the 0.5 ms waits take most of the time anyway:
> ```python
> i2c = I2C(0, scl=Pin(1), sda=Pin(0), freq=100000)
> ```

> [!bug] wifi.py: password in the code, and no time limit
> - The file holds the real Wi-Fi name and password. In this note I replaced them with "your-ssid" and "your-password".
> - If the password is wrong or the router is off, the loop prints "connecting...." forever. Add a time limit, and print `wifi.status()` when it fails. The [MicroPython WLAN docs](https://docs.micropython.org/en/v1.28.0/library/network.WLAN.html) list the status constants, such as `STAT_WRONG_PASSWORD` and `STAT_NO_AP_FOUND`.
> ```python
> for i in range(20):                    # wait up to 20 s
>     if wifi.isconnected():
>         break
>     print("connecting....")
>     time.sleep(1)
> if wifi.isconnected():
>     print("connected!")
>     print("IP address:",wifi.ifconfig()[0])
> else:
>     print("failed, status:", wifi.status())
> ```

> [!tip] Keep Wi-Fi passwords out of the code
> Save the name and password in a separate file on the board, for example `wifi_config.py`:
> ```python
> SSID = "your-ssid"
> PASSWORD = "your-password"
> ```
> Then write `from wifi_config import SSID, PASSWORD` in the program and call `wifi.connect(SSID, PASSWORD)`. Never upload `wifi_config.py` to GitHub: add it to `.gitignore`.

## What I learned

- I learned that UART needs TX to RX, RX to TX and a common ground, and both sides must use the same baud rate.
- I learned that `uart.read()` gives bytes, and `.decode().strip()` turns them into clean text.
- I learned that every I2C device answers at its own address, and `i2c.scan()` finds it.
- I learned that a 4-bit LCD takes each byte as two nibbles, and EN must go high and then low for each one.
- I learned that in station mode the Pico W joins a router and gets its IP address from it.

## Same idea on other boards

- [[PIC - UART]]
- [[LPC2148 - UART]]
- [[STM32 - UART, printf and RS-485]]
- [[STM32 - I2C (EEPROM and LCD)]]
- [[PIC - I2C EEPROM]], [[LPC2148 - I2C EEPROM]]
- [[8051 - LCD and Keypad Calculator]], [[PIC - LCD and Keypad Calculator]], [[LPC2148 - LCD]] (parallel LCDs)
- [[ESP32 - Overview and Projects]] (Wi-Fi station mode in Arduino C++)

## Key Takeaways

- They teach UART pins and baud rate, I2C addresses, 4-bit LCD commands and Wi-Fi station mode.

> [!question] Self-test
> 1. Explain **IoT/Wifi/wifi.py: join a Wi-Fi network** in your own words.
> 2. What goes wrong on an MCU when **Issues found** is handled carelessly?
> 3. Give one embedded example of **What I learned**.
> 4. How would you test **Same idea on other boards** on the bench?

## Related

- [[Pico - Overview]], [[UART]], [[I2C]], [[Wireless Basics]]
- [[Interfacing Sensors and Displays]], [[Writing a Peripheral Driver]]
- [[Bitwise Operations]], [[Strings in C]]
- [[3. Peripherals and Communication Protocols]], [[04 Communication Protocols]]
