---
title: "ESP32 - Overview and Projects"
type: project
tags: [embedded, esp32, arduino, cpp, micropython, wifi, stepper, dht11]
board: "ESP32"
source: "IoT/ESP-32, IoT/ESP32-MicroPython"
status: done
created: 2026-11-03
difficulty: intermediate
date: 2026-11-05
cssclasses: [lab-note, project-note]
---

# ESP32 - Overview and Projects

> [!abstract] Summary
> Four Arduino sketches in C++ (an LED blink, a button and an LED, Wi-Fi station mode, and a stepper motor in a folder called "Soft-AP") and one MicroPython program (a DHT11 sensor in a file called `Led_blink.py`).
> They teach the Arduino `setup()` and `loop()` style, strapping pins, input pull resistors, Wi-Fi station mode and the Stepper library.

## Hardware and wiring

![[Attachments/esp32_dev_board.webp|600]]

The picture shows a 38-pin ESP32 DevKit board. The same picture is in my MicroPython repository as `ESP32-Development-Board.webp`.

| Item | Value | Notes |
|---|---|---|
| Chip | ESP32 | 2 x Xtensa LX6 cores up to 240 MHz, 520 KB SRAM |
| Wireless | 2.4 GHz Wi-Fi (802.11 b/g/n) and Bluetooth | Bluetooth Classic and BLE |
| Board | ESP32 DevKit, 38 pins | ESP32 module, USB-serial chip, EN (reset) and BOOT buttons, a 5 V input pin (Vin) |
| GPIO | 34 pins: GPIO0-19, 21-23, 25-27, 32-39 | 3.3 V logic |
| Input only | GPIO34-39 | no internal pull-up or pull-down |
| Flash pins | GPIO6-11 | wired to the SPI flash on the module, do not use |
| Serial | GPIO1 (TX0), GPIO3 (RX0) | used for uploading and for `Serial.print()` |
| ADC2 pins | GPIO0, 2, 4, 12-15, 25-27 | do not work while Wi-Fi is on. Use the ADC1 pins (GPIO32-39) then. |

Pin facts are from the [ESP-IDF GPIO reference](https://docs.espressif.com/projects/esp-idf/en/stable/esp32/api-reference/peripherals/gpio.html).

### Strapping pins

The chip reads five pins at reset to choose how it starts. They are called strapping pins.

| Pin | What the chip reads at reset | Advice |
|---|---|---|
| GPIO0 | high (internal pull-up) = run my program from flash. Low = download mode, which waits for new firmware. The BOOT button pulls it low. | keep LEDs and buttons off it |
| GPIO2 | must be low or floating to enter download mode | drives the onboard LED on many DevKit boards |
| GPIO12 | flash voltage: high selects 1.8 V, and most 3.3 V flash modules then fail to boot | keep it low at reset |
| GPIO15 | low = no boot messages on the serial port | fine for a sensor with a pull-up |
| GPIO5 | timing of the SDIO slave interface | usually fine |

```mermaid
flowchart LR
    R["Reset or power-up"] --> S{"GPIO0 level?"}
    S -->|high, BOOT not pressed| N["Run the program in flash"]
    S -->|low, BOOT pressed| D["Download mode: wait for new firmware"]
```

### Pins in my programs

| Program | Signal | GPIO | Notes |
|---|---|---|---|
| `Led_Blink.ino` | LED | GPIO0 | a strapping pin |
| `Button_led.ino` | LED | GPIO0 | a strapping pin |
| `Button_led.ino` | button | GPIO4 | `INPUT` with no pull resistor |
| `Station_mode.ino` | Wi-Fi | built in | messages at 115200 baud |
| `Soft-AP.ino` (stepper) | IN1, IN2, IN3, IN4 | GPIO19, GPIO18, GPIO5, GPIO17 | the inputs of a ULN2003-style driver board for a 28BYJ-48 motor. GPIO17 is free on WROOM-32 modules (WROVER modules use it for PSRAM). |
| `LED/Led_blink.py` (DHT11) | DHT11 data | GPIO15 | a strapping pin, but the sensor's pull-up keeps it high at reset |

## Arduino sketches: setup() and loop()

An Arduino sketch is C++. The Arduino core writes `main()` for me: it calls `setup()` once, then `loop()` again and again. On the ESP32 the core runs them inside a FreeRTOS task. Each sketch must sit in a folder with the same name, as in `Led_Blink/Led_Blink.ino`.

## Led_Blink: blink on GPIO0

`IoT/ESP-32/Led_Blink/Led_Blink.ino`

```cpp
void setup(){
  pinMode(0,OUTPUT);
}
void loop(){
  digitalWrite(0,HIGH);
  delay(500);
  digitalWrite(0,LOW);
  delay(500);
}
```

**How it works**

1. `pinMode(0,OUTPUT)` makes GPIO0 an output.
2. `digitalWrite(0,HIGH)` drives 3.3 V and `delay(500)` waits 500 ms. Then `LOW` and another 500 ms.
3. One on-off cycle takes 1 s.

## Button_led: the button controls the LED

`IoT/ESP-32/Button_led/Button_led.ino` (blank lines removed)

```cpp
void setup() {
  pinMode(0,OUTPUT);
  pinMode(4,INPUT);
}
void loop() {
  bool val=digitalRead(4);
  if(val==1)
    {
      digitalWrite(0,HIGH);
    }
  else{
    digitalWrite(0,LOW);
  }
}
```

**How it works**

1. GPIO0 is the LED output and GPIO4 is the button input.
2. `digitalRead(4)` returns 1 (HIGH) or 0 (LOW). `bool val` stores it as true or false.
3. The LED copies the button: on while it is pressed, off when it is released. There is no toggle, so no debounce is needed.
4. `pinMode(4,INPUT)` turns on no pull resistor, so the pin needs a resistor in the circuit (see [[ESP32 - Overview and Projects#Issues found]]).

## WiFi/Station_mode: join a network

`IoT/ESP-32/WiFi/Station_mode/Station_mode.ino` (Wi-Fi name and password replaced, blank lines removed)

```cpp
#include <WiFi.h>
void setup() {
  Serial.begin(115200);
  WiFi.mode(WIFI_STA);
  WiFi.begin("your-ssid","your-password");
  Serial.print("Connecting WiFi! \n");
  while(WiFi.status() != WL_CONNECTED)
  {
    Serial.print('.');
    delay(200);
  }
  Serial.print("\n");
  Serial.print("Connected \n");
  Serial.print(WiFi.localIP());
  Serial.print("\n");
  Serial.print(WiFi.macAddress());
}
void loop() {
  // put your main code here, to run repeatedly:
}
```

**How it works**

1. `Serial.begin(115200)` starts the USB serial port at 115200 baud for the messages.
2. `WiFi.mode(WIFI_STA)` selects station mode: the ESP32 joins an existing router.
3. `WiFi.begin(...)` starts joining. `WiFi.status()` becomes `WL_CONNECTED` when the connection is up.
4. While it waits, the loop prints a dot every 200 ms.
5. `WiFi.localIP()` prints the IP address the router gave. `WiFi.macAddress()` prints the ESP32's own hardware address, six bytes such as `AA:BB:CC:DD:EE:FF`.
6. `loop()` is empty, so the program does nothing more after `setup()`.

## WiFi/Soft-AP: a stepper motor program

`IoT/ESP-32/WiFi/Soft-AP/Soft-AP.ino` (blank lines removed)

The folder name says "Soft-AP" (the ESP32 as its own access point), but the code drives a stepper motor. None of my folders has Soft-AP code yet.

```cpp
#include <Stepper.h>
const int stepsPerRevolution = 2048;
// ESP32 Pins
#define IN1 19
#define IN2 18
#define IN3 5
#define IN4 17
// Note the pin order: IN1, IN3, IN2, IN4
Stepper stepper(stepsPerRevolution, IN1, IN3, IN2, IN4);
void setup() {
  Serial.begin(115200);
  // Motor speed (RPM)
  stepper.setSpeed(1);
}
void loop() {
  Serial.println("Clockwise");
  stepper.step(stepsPerRevolution);   // 1 revolution
  delay(1000);
  Serial.println("Counter Clockwise");
  stepper.step(-stepsPerRevolution);  // 1 revolution back
  delay(1000);
}
```

**How it works**

1. `Stepper stepper(...)` creates a `Stepper` object and calls its constructor (see [[C++ Basics]]). 2048 is the number of steps for one turn of the output shaft. The 28BYJ-48 has 32 full steps per motor turn and a gearbox of about 64:1, and 32 x 64 = 2048.
2. The library switches its four pins in a fixed pattern. The motor coils on IN1-IN4 must switch on in neighbour pairs, so the code passes the pins as IN1, IN3, IN2, IN4. The table below shows the result.
3. `setSpeed(1)` sets 1 RPM (revolution per minute).
4. `stepper.step(2048)` turns one full revolution. The code calls this direction "Clockwise"; the real direction depends on the wiring. `step()` blocks: the function returns only when all steps are done.
5. After 1 s, `step(-2048)` turns one revolution back.

| Library step | Library pins set high | With my pin order |
|---|---|---|
| 0 | pin 1 and pin 3 | IN1 + IN2 |
| 1 | pin 2 and pin 3 | IN2 + IN3 |
| 2 | pin 2 and pin 4 | IN3 + IN4 |
| 3 | pin 1 and pin 4 | IN4 + IN1 |

With the plain order IN1, IN2, IN3, IN4, step 0 would switch on IN1 + IN3, which are not neighbours, and the motor would shake instead of turning smoothly.

| Value | Math | Result |
|---|---|---|
| Wait per step | 60,000,000 µs / 2048 steps / 1 RPM | about 29,300 µs (29.3 ms) |
| One revolution | 2048 x 29.3 ms | 60 s |
| One pass of `loop()` | 60 s + 1 s + 60 s + 1 s | about 2 minutes |

## ESP32 MicroPython: LED/Led_blink.py (a DHT11)

`IoT/ESP32-MicroPython/Micropython-with-ESP32/LED/Led_blink.py` (blank lines removed)

```python
from machine import Pin
import dht
import time
sensor = dht.DHT11(Pin(15))
while True:
    try:
        sensor.measure()
        print(sensor.temperature())
        print(sensor.humidity())
    except Exception as e:
        print("Error:", e)
    time.sleep(2)
```

**How it works**

1. `dht.DHT11(Pin(15))` puts the DHT11 driver on GPIO15.
2. Every 2 s the loop calls `measure()` and prints the temperature (°C) and the humidity (%) on two lines.
3. `try`/`except` catches a failed read. The program prints "Error:" with the reason and tries again 2 s later. My Pico version in [[Pico - ADC and DHT11]] has no `try` and stops at the first error.

The file name says "LED blink" because the file started as one. The folder is a Git repository (`Micropython-with-ESP32`, linked to GitHub). Its last commit (19 June 2026, "Led blink code") holds this blink on GPIO0:

```python
from machine import Pin
from utime import sleep
led=Pin(0,Pin.OUT)
while True:
    led.on()
    sleep(0.5)
    led.off()
    sleep(0.5)
```

On 21 June the file on disk was changed to the DHT11 code, and that change is not committed yet. The repository also holds `README.md`, an empty `main.c` and the board picture. The README says:

> This repository documents my MicroPython and ESP32 learning path. It includes study notes, code snippets, hardware interfacing examples, IoT projects, and hands-on experiments.

## Arduino C++ and MicroPython side by side

| Job | Arduino C++ (`.ino`) | MicroPython (`.py`) |
|---|---|---|
| Program shape | `setup()` once, then `loop()` forever. The core writes `main()`. | The file runs from the top. I write `while True:` myself. |
| Output pin | `pinMode(0,OUTPUT);` then `digitalWrite(0,HIGH);` | `led=Pin(0,Pin.OUT)` then `led.on()` or `led.value(1)` |
| Input pin | `pinMode(4,INPUT_PULLDOWN);` then `digitalRead(4)` | `Pin(4, Pin.IN, Pin.PULL_DOWN)` then `.value()` |
| Wait | `delay(500);` in ms | `sleep(0.5)` in seconds, or `time.sleep_ms(500)` |
| Print | `Serial.begin(115200);` then `Serial.print(...)` | `print(...)` on the REPL |
| Wi-Fi station | `WiFi.mode(WIFI_STA);` `WiFi.begin(ssid, pass);` | `wlan = network.WLAN(network.STA_IF)` `wlan.connect(ssid, pass)` |
| Errors | return values that I check myself | exceptions, caught with `try`/`except` |
| Changing the code | compile on the PC and upload the whole program again | copy the new `.py` file to the board and run it; the firmware stays |
| Speed | compiled to machine code, fast | compiled to bytecode on the board and interpreted, slower |

## Issues found

> [!bug] The LED is on GPIO0, a strapping pin
> `Led_Blink.ino`, `Button_led.ino` and the committed MicroPython blink all drive the LED from GPIO0. At reset the chip reads GPIO0 to choose the boot mode. An LED circuit can pull the pin low enough to start download mode instead of my program. On most DevKit boards the BOOT button also connects GPIO0 to GND, so pressing it while the sketch drives the pin high shorts the output. Use a free pin, for example GPIO23:
> ```cpp
>   pinMode(23,OUTPUT);
>   digitalWrite(23,HIGH);
> ```

> [!bug] Button_led: GPIO4 floats while the button is open
> `pinMode(4,INPUT)` turns on no pull resistor. With the button released, the pin is connected to nothing, so it can read random values and the LED can flicker. Turn on the internal pull-down (the button then goes to 3.3 V), or fit an external 10 kΩ resistor from GPIO4 to GND:
> ```cpp
>   pinMode(4,INPUT_PULLDOWN);
> ```

> [!bug] Station_mode: password in the code, and no time limit
> - The sketch holds the real Wi-Fi name and password. In this note I replaced them with "your-ssid" and "your-password".
> - If the password is wrong, the dots never stop. Add a time limit, and check `WiFi.status()` again before printing the IP address:
> ```cpp
>   unsigned long start = millis();
>   while(WiFi.status() != WL_CONNECTED && millis() - start < 20000)
>   {
>     Serial.print('.');
>     delay(200);
>   }
> ```

> [!bug] Folder and file names do not match the code
> - `WiFi/Soft-AP/Soft-AP.ino` is a stepper motor program. Rename the folder and the sketch together, for example `Stepper_28BYJ48/Stepper_28BYJ48.ino`, because the Arduino IDE needs both names to match.
> - `LED/Led_blink.py` now reads a DHT11. Save the DHT11 code under a new name, for example `DHT11/dht11.py`, and keep the committed blink in `LED/Led_blink.py`.
> - `main.c` in the repository is empty.

> [!tip] Keep Wi-Fi passwords out of the code
> In Arduino, put them in a header next to the sketch, for example `secrets.h` with `#define WIFI_SSID "your-ssid"`, and write `#include "secrets.h"`. In MicroPython, use a small file such as `wifi_config.py`. Add that file to `.gitignore`, so it never reaches GitHub. This matters here, because the MicroPython folder is already a GitHub repository.

## What I learned

- I learned that an Arduino sketch is C++ with `setup()` and `loop()`, and the core writes `main()` for me.
- I learned that the ESP32 reads GPIO0, 2, 5, 12 and 15 at reset, so I keep LEDs and buttons off those pins.
- I learned that `INPUT` alone leaves a pin floating, and `INPUT_PULLDOWN` gives it a clear 0.
- I learned that `WiFi.begin()` in station mode joins a router, and `WiFi.localIP()` shows the address it got.
- I learned that the 28BYJ-48 needs 2048 steps per turn, and the Stepper library needs the pin order IN1, IN3, IN2, IN4.
- I learned that `try`/`except` keeps a MicroPython sensor program running after a bad read.

## Same idea on other boards

- [[Pico - Overview]]
- [[Pico - GPIO, Buttons and Interrupts]] (a button and an LED)
- [[Pico - ADC and DHT11]] (a DHT11 in MicroPython)
- [[Pico - UART, I2C LCD and Wi-Fi]] (Wi-Fi station mode)
- [[8051 - Motors (DC, Stepper, Servo)]], [[PIC - Motors (DC, Stepper, Servo)]] (stepper motors)
- [[STM32 - Arduino-Style GPIO Driver]] (Arduino-style pin functions on the STM32)
- [[Same Task on Every Board]]

## Key Takeaways

- They teach the Arduino `setup()` and `loop()` style, strapping pins, input pull resistors, Wi-Fi station mode and the Stepper library.

> [!question] Self-test
> 1. Explain **Button_led: the button controls the LED** in your own words.
> 2. What goes wrong on an MCU when **WiFi/Station_mode: join a network** is handled carelessly?
> 3. Give one embedded example of **WiFi/Soft-AP: a stepper motor program**.
> 4. How would you test **ESP32 MicroPython: LED/Led_blink.py (a DHT11)** on the bench?

## Related

- [[C++ Basics]] (classes and objects such as `Stepper`, `Serial` and `WiFi`)
- [[GPIO]], [[Wireless Basics]], [[Interfacing Sensors and Displays]], [[Digital Electronics for Firmware]]
- [[RTOS Fundamentals]] (the Arduino core runs `loop()` as a FreeRTOS task)
- [[Toolchains and IDEs]], [[HAL vs LL vs Bare-Metal]], [[Python Course]]
- [[00 - IoT Journey Index]]
