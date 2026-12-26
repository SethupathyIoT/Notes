---
title: "03 - STM32 - GPIO Architecture and Registers"
aliases: ["STM32 - GPIO Architecture and Registers"]
type: reference
tags: [embedded, stm32, stm32f4, stm32f411, gpio, registers, bare-metal, cmsis, digital-io]
board: "STM32F411RE Nucleo"
status: reviewed
created: 2026-12-19
difficulty: intermediate
cssclasses: [lab-note, project-note]
---

# STM32 - GPIO Architecture and Registers

> [!abstract] Purpose
> This note explains how GPIO works inside the STM32F411RE, why each register is needed, how to configure a pin as input or output, how to turn an output ON/OFF, and how to select alternate functions. It is the theory and register reference for the practical examples in [[STM32 - Bare-Metal GPIO]].

## 1. What GPIO does

GPIO means **General-Purpose Input/Output**. A GPIO pin is a configurable digital connection between the MCU and external hardware.

- **Input:** the MCU samples the voltage level on a pin. Examples: push-button, digital sensor output.
- **Output:** the MCU drives a logic level onto a pin. Examples: LED control, enable pin, logic signal.
- **Alternate Function (AF):** the pin is connected internally to a peripheral signal such as UART TX, SPI SCK, I2C SCL, or a timer channel.
- **Analog:** the digital input/output path is disabled for analog peripheral use, such as ADC input.

A GPIO pin does not directly provide unlimited power. It is a logic interface. Check the datasheet's output-current limits and use a transistor or driver for loads that need more current than a GPIO can safely provide.

## 2. STM32F411 GPIO architecture

The STM32F411 GPIO ports are memory-mapped peripherals on the **AHB1 bus**. The Cortex-M4 accesses their registers using normal load/store operations through the bus matrix.

The relevant GPIO ports on STM32F411 are GPIOA, GPIOB, GPIOC, GPIOD, GPIOE and GPIOH. A port has up to 16 pin positions, numbered 0 to 15. The actual pins available depend on the package and board.

Each port has its own register block. The CPU does not execute a special GPIO instruction. It writes or reads a memory-mapped register address.

### 2.1 Port base addresses

| Port  | Base address |
| ----- | -----------: |
| GPIOA | `0x40020000` |
| GPIOB | `0x40020400` |
| GPIOC | `0x40020800` |
| GPIOD | `0x40020C00` |
| GPIOE | `0x40021000` |
| GPIOH | `0x40021C00` |

The register offset is added to the port base address. For example, GPIOA_MODER is at GPIOA base + `0x00`; GPIOA_ODR is at base + `0x14`.

> [!tip] Use CMSIS names
> Prefer `GPIOA->MODER`, `GPIOA->IDR` and `RCC->AHB1ENR` from the STM32 device header. Hard-coded pointer addresses are useful for learning the memory map, but are easier to mistype and less portable.

### 2.2 Clock control: RCC

Before configuring a GPIO port, enable its peripheral clock through **RCC_AHB1ENR**. RCC means Reset and Clock Control.

| Port | Enable bit | CMSIS name |
|---|---:|---|
| GPIOA | 0 | `RCC_AHB1ENR_GPIOAEN` |
| GPIOB | 1 | `RCC_AHB1ENR_GPIOBEN` |
| GPIOC | 2 | `RCC_AHB1ENR_GPIOCEN` |
| GPIOD | 3 | `RCC_AHB1ENR_GPIODEN` |
| GPIOE | 4 | `RCC_AHB1ENR_GPIOEEN` |
| GPIOH | 7 | `RCC_AHB1ENR_GPIOHEN` |

Example, enabling GPIOA:

```c
RCC->AHB1ENR |= RCC_AHB1ENR_GPIOAEN;
```

Why this is required: the GPIO peripheral is clock-gated to reduce power. If its clock is disabled, the peripheral register interface is not operating. Enable the clock before accessing the port's configuration registers.

## 3. The ten GPIO registers

Each GPIO port has ten registers in the STM32F411 reference manual. The offsets below are relative to the port base address.

| Register        | Offset | Main purpose                                            |
| --------------- | -----: | ------------------------------------------------------- |
| `GPIOx_MODER`   | `0x00` | Select input, output, alternate-function or analog mode |
| `GPIOx_OTYPER`  | `0x04` | Select push-pull or open-drain output                   |
| `GPIOx_OSPEEDR` | `0x08` | Select output speed/slew setting                        |
| `GPIOx_PUPDR`   | `0x0C` | Select no pull, pull-up or pull-down                    |
| `GPIOx_IDR`     | `0x10` | Read pin input levels                                   |
| `GPIOx_ODR`     | `0x14` | Read/write output latch                                 |
| `GPIOx_BSRR`    | `0x18` | Set or reset individual output bits                     |
| `GPIOx_LCKR`    | `0x1C` | Lock selected pin configuration                         |
| `GPIOx_AFRL`    | `0x20` | Select AF for pins 0 to 7                               |
| `GPIOx_AFRH`    | `0x24` | Select AF for pins 8 to 15                              |

The `x` in GPIOx means the port letter, such as GPIOA or GPIOB.

## 4. MODER: choose what the pin does

`GPIOx_MODER` has two bits for each pin. For pin N, its field begins at bit position `2 × N`.

| MODER field | Mode |
|---|---|
| `00` | Input |
| `01` | General-purpose output |
| `10` | Alternate function |
| `11` | Analog |

Example: configure PA5 as a general-purpose output.

```c
/* Clear PA5 mode field: bits 11:10 */
GPIOA->MODER &= ~(3U << (5U * 2U));

/* Write 01: general-purpose output */
GPIOA->MODER |=  (1U << (5U * 2U));
```

Why clear first? The field may contain an old value. Clearing both bits guarantees that the new mode is written without changing the other pins.

For input mode, clear both bits:

```c
GPIOA->MODER &= ~(3U << (6U * 2U));  /* PA6 input */
```

## 5. OTYPER: push-pull or open-drain

`GPIOx_OTYPER` uses one bit per pin.

| OTYPER bit | Output type | Behaviour |
|---|---|---|
| `0` | Push-pull | The output stage actively drives both HIGH and LOW |
| `1` | Open-drain | The output stage pulls LOW or releases the pin to high-impedance |

### Push-pull

A push-pull output can source current to drive HIGH and sink current to drive LOW. It is the usual choice for a single LED control pin or a normal digital output, provided the load and current are within the datasheet limits.

### Open-drain

An open-drain output can pull the line LOW, but it does not actively drive the line HIGH. An external pull-up resistor, or an enabled internal pull-up where suitable, brings the released line HIGH.

Open-drain is useful for shared wired-AND style buses such as I2C. Multiple devices can pull the line low without one device driving high against another device.

Example: PA5 push-pull:

```c
GPIOA->OTYPER &= ~(1U << 5U);  /* 0 = push-pull */
```

Example: PA5 open-drain:

```c
GPIOA->OTYPER |= (1U << 5U);   /* 1 = open-drain */
```

## 6. OSPEEDR: output speed setting

`GPIOx_OSPEEDR` has two bits per pin.

| Field | Setting |
|---|---|
| `00` | Low |
| `01` | Medium |
| `10` | Fast |
| `11` | High |

This setting controls the output driver's transition/slew behaviour. It does **not** set the CPU clock, and it does not mean that a GPIO pin is guaranteed to toggle at a matching MHz value.

Use the lowest setting that meets the signal's timing and edge requirements. Higher speed can create sharper edges, more electromagnetic noise and more ringing on wires/tracks.

Example: PA5 low speed:

```c
GPIOA->OSPEEDR &= ~(3U << (5U * 2U));
```

Example: PA5 high speed:

```c
GPIOA->OSPEEDR &= ~(3U << (5U * 2U));
GPIOA->OSPEEDR |=  (3U << (5U * 2U));
```

## 7. PUPDR: internal pull-up and pull-down

`GPIOx_PUPDR` has two bits per pin.

| Field | Configuration |
|---|---|
| `00` | No pull-up or pull-down |
| `01` | Pull-up |
| `10` | Pull-down |
| `11` | Reserved |

A floating input is not reliably HIGH or LOW. If nothing drives the pin, electrical noise can make its reading change unpredictably.

- **Pull-up:** weakly connects the input toward VDD. A switch to GND makes the input LOW when pressed.
- **Pull-down:** weakly connects the input toward GND. A switch to VDD makes the input HIGH when pressed.
- **No pull:** use when an external circuit already defines the logic level or when the pin is intentionally left without an internal bias.

Example: PA6 input with pull-up:

```c
GPIOA->PUPDR &= ~(3U << (6U * 2U));
GPIOA->PUPDR |=  (1U << (6U * 2U));
```

The internal pull resistors are weak bias resistors, not load-driving outputs. Their approximate resistance and input thresholds are specified in the datasheet.

## 8. IDR: read an input pin

`GPIOx_IDR` is the Input Data Register. Each bit reports the sampled logic level of its corresponding pin.

Example: read PA6:

```c
if (GPIOA->IDR & (1U << 6U))
{
    /* PA6 reads HIGH */
}
else
{
    /* PA6 reads LOW */
}
```

To convert the bit test into a clean 0 or 1:

```c
uint32_t pin_state = (GPIOA->IDR >> 6U) & 1U;
```

IDR is for reading the physical input level. Reading ODR is different: ODR reports the output latch value, not necessarily the actual voltage on the pin.

## 9. ODR: write the output latch

`GPIOx_ODR` is the Output Data Register. Its lower 16 bits correspond to pin 0 through pin 15.

PA5 HIGH:

```c
GPIOA->ODR |= (1U << 5U);
```

PA5 LOW:

```c
GPIOA->ODR &= ~(1U << 5U);
```

Toggle PA5:

```c
GPIOA->ODR ^= (1U << 5U);
```

These are read-modify-write operations: the CPU reads ODR, changes a bit, then writes the whole value back. In a simple single-context example this is often fine. If main code and an interrupt can modify the same ODR at the same time, one update can overwrite the other. Use BSRR for independent single-pin set/reset operations.

## 10. BSRR: set and reset pins atomically

`GPIOx_BSRR` is the Bit Set/Reset Register. It is designed to change individual output bits with one write.

- Bits 0 to 15 set the corresponding ODR bit to 1.
- Bits 16 to 31 reset the corresponding ODR bit to 0.
- Writing 0 to a BSRR bit has no effect.
- BSRR is write-only; do not try to read it as the output state.

PA5 ON:

```c
GPIOA->BSRR = (1U << 5U);
```

PA5 OFF:

```c
GPIOA->BSRR = (1U << (5U + 16U));
```

The OFF operation writes bit 21 because the reset half starts at bit 16: 16 + pin number 5 = 21.

Why prefer BSRR? It avoids the ODR read-modify-write sequence for a single-pin change. It is therefore safer when different execution contexts update different pins on the same port.

## 11. AFRL and AFRH: select an alternate function

A pin in alternate-function mode (`MODER = 10`) must also select which peripheral signal is connected to it.

- `GPIOx_AFRL`: pins 0 to 7.
- `GPIOx_AFRH`: pins 8 to 15.
- Each pin has a 4-bit AF field.
- AF selections range from AF0 to AF15, but not every AF is available on every pin.

For pin N, the field shift is `4 × (N mod 8)`. Pins 0–7 use AFRL; pins 8–15 use AFRH.

Example pattern for PA2 selecting AF7 (USART2_TX on STM32F411):

```c
/* PA2 alternate-function mode */
GPIOA->MODER &= ~(3U << (2U * 2U));
GPIOA->MODER |=  (2U << (2U * 2U));

/* Select AF7 in AFRL field for pin 2 */
GPIOA->AFR[0] &= ~(0xFU << (2U * 4U));
GPIOA->AFR[0] |=  (7U   << (2U * 4U));
```

The exact AF mapping must be checked in the STM32F411 datasheet for the selected pin and package. Selecting AF7 on an arbitrary pin does not automatically make it a UART pin.

## 12. LCKR: lock a pin configuration

`GPIOx_LCKR` locks the configuration of selected GPIO pins after the required lock-key write sequence. It can protect a configuration from accidental software changes until the next MCU reset.

- Bits 0–15 select which pin configurations are locked.
- Bit 16 is the lock key bit.
- The lock sequence must follow the reference manual exactly and uses 32-bit accesses.
- A locked configuration cannot be changed until reset.

This is an optional protection feature. Most beginner GPIO programs do not need it.

## 13. Complete GPIO configuration sequence

For a normal output pin, the practical order is:

1. Enable the GPIO port clock in RCC.
2. Set a known output level first if avoiding an unwanted transition matters.
3. Configure output type with OTYPER.
4. Configure speed with OSPEEDR.
5. Configure pull-up/pull-down with PUPDR if required.
6. Select output mode in MODER.
7. Use BSRR to set or reset the output.

For an input pin:

1. Enable the GPIO port clock.
2. Select input mode in MODER.
3. Configure PUPDR according to the external circuit.
4. Read the pin through IDR.

For an alternate-function pin:

1. Enable the GPIO port clock.
2. Configure OTYPER, OSPEEDR and PUPDR as required by the peripheral and board.
3. Select the AF number in AFRL or AFRH.
4. Select alternate-function mode in MODER.
5. Configure and enable the corresponding peripheral and its RCC clock.

## 14. Complete example: Nucleo-F411RE LD2 LED on PA5

On the Nucleo-F411RE, the user LED LD2 is connected to PA5 and is active HIGH. The example below uses CMSIS register names and BSRR.

```c
#include "stm32f411xe.h"

static void gpio_pa5_init(void)
{
    /* 1. Enable GPIOA peripheral clock */
    RCC->AHB1ENR |= RCC_AHB1ENR_GPIOAEN;

    /* 2. Select push-pull */
    GPIOA->OTYPER &= ~(1U << 5U);

    /* 3. Select low output speed */
    GPIOA->OSPEEDR &= ~(3U << (5U * 2U));

    /* 4. No pull-up or pull-down */
    GPIOA->PUPDR &= ~(3U << (5U * 2U));

    /* 5. Start with LED OFF */
    GPIOA->BSRR = (1U << (5U + 16U));

    /* 6. Select general-purpose output mode */
    GPIOA->MODER &= ~(3U << (5U * 2U));
    GPIOA->MODER |=  (1U << (5U * 2U));
}

int main(void)
{
    gpio_pa5_init();

    while (1)
    {
        GPIOA->BSRR = (1U << 5U);          /* LED ON */
        for (volatile uint32_t i = 0; i < 500000U; ++i) {}

        GPIOA->BSRR = (1U << (5U + 16U));  /* LED OFF */
        for (volatile uint32_t i = 0; i < 500000U; ++i) {}
    }
}
```

The software loop is only a rough delay. Its duration depends on clock frequency, compiler optimisation and generated instructions. Use SysTick or a hardware timer for a controlled delay. The GPIO output itself is still a digital HIGH/LOW signal.

## 15. Complete example: read a button on PC13

On the Nucleo-F411RE, the B1 user button is connected to PC13 and is active LOW on the board: released is HIGH and pressed is LOW. The board circuitry provides the required bias; verify the exact board revision schematic before adding another pull resistor.

```c
static void gpio_pc13_input_init(void)
{
    RCC->AHB1ENR |= RCC_AHB1ENR_GPIOCEN;

    /* PC13 input mode */
    GPIOC->MODER &= ~(3U << (13U * 2U));

    /* No internal pull: use the board's existing circuit */
    GPIOC->PUPDR &= ~(3U << (13U * 2U));
}

static uint32_t button_is_pressed(void)
{
    return ((GPIOC->IDR & (1U << 13U)) == 0U);
}
```

A real button needs debounce handling. Mechanical contacts can produce several rapid transitions during one press or release. A simple delay-and-recheck method can demonstrate the idea; a timer-based debounce is more robust.

## 16. Electrical limits and board-level cautions

- STM32F411 I/O supply voltage is not the same as permission to apply any voltage to any pin. Check the pin's datasheet classification and absolute-maximum ratings.
- **FT** means 5 V tolerant under the datasheet's stated conditions. The datasheet explicitly excludes analog mode and certain oscillator-mode cases. Do not assume every pin is FT.
- PC13, PC14 and PC15 have special restrictions. The datasheet states a maximum 2 MHz speed with a maximum 30 pF load and limits their output current capability to about 3 mA. Do not use these pins to source LED current.
- The datasheet's general I/O drive figures are not a recommendation to operate every pin at its maximum current simultaneously. Respect per-pin and total-device current limits.
- Use a current-limiting resistor with an LED. Use a transistor or MOSFET driver for motors, relays, high-current LEDs and other loads.
- Do not connect two push-pull outputs together when they may drive opposite logic levels.
- For long wires or noisy environments, consider series resistance, external biasing, filtering and proper grounding based on the circuit requirements.

## 17. Nucleo-F411RE GPIO examples

| Function | Pin | Notes |
|---|---|---|
| User LED LD2 | PA5 | Active HIGH |
| User button B1 | PC13 | Active LOW; special low-drive pin |
| USART2 TX/RX | PA2 / PA3 | AF7; ST-LINK virtual COM connection |
| I2C1 SCL/SDA | PB8 / PB9 | AF4; open-drain bus with pull-ups |
| SPI1 SCK/MISO/MOSI | PA5 / PA6 / PA7 | AF5; PA5 is shared with LD2 |
| ADC1 channel 0 | PA0 | Analog mode for ADC use |

A pin can have multiple possible alternate functions, but only one selected configuration is active at a time. Check board connections as well as the MCU datasheet: a pin may already be connected to an LED, debugger, oscillator or another board component.

## 18. Common mistakes

> [!bug] Forgetting the RCC clock
> The GPIO port clock must be enabled before the port is configured. Check the correct AHB1ENR bit.

> [!bug] Using the wrong MODER shift
> Each pin uses two bits. The shift is `pin_number * 2`, not just the pin number.

> [!bug] Setting a mode without clearing its old field
> Clear both mode bits first, then write the new two-bit value.

> [!bug] Confusing IDR and ODR
> IDR reads the input pad. ODR is the output latch. They are not interchangeable.

> [!bug] Using ODR read-modify-write in concurrent code
> An interrupt can interleave with an ODR update. Prefer BSRR for atomic set/reset of individual pins.

> [!bug] Assuming HIGH always means LED ON
> Board LEDs can be active HIGH or active LOW. Check the schematic and board documentation.

> [!bug] Treating OSPEEDR as the CPU frequency
> OSPEEDR selects GPIO output transition characteristics; it does not configure SYSCLK.

> [!bug] Assuming all pins tolerate 5 V
> Only pins explicitly marked FT, and only under the datasheet conditions, are 5 V tolerant.

## 19. Quick register revision

| Question | Register |
|---|---|
| Enable GPIO port clock? | `RCC->AHB1ENR` |
| Select input/output/AF/analog? | `GPIOx->MODER` |
| Push-pull or open-drain? | `GPIOx->OTYPER` |
| Output slew/speed? | `GPIOx->OSPEEDR` |
| Internal pull-up/down? | `GPIOx->PUPDR` |
| Read physical input? | `GPIOx->IDR` |
| Read/write output latch? | `GPIOx->ODR` |
| Set/reset selected output bits? | `GPIOx->BSRR` |
| Lock configuration? | `GPIOx->LCKR` |
| Select peripheral function? | `GPIOx->AFR[0]` / `GPIOx->AFR[1]` |

## 20. Learning and practical order

1. Configure PA5 as output and blink LD2.
2. Change the LED using ODR, then repeat using BSRR.
3. Configure a spare pin as input and read IDR.
4. Add pull-up and pull-down configurations; observe the logic level.
5. Configure push-pull and open-drain and compare their electrical behaviour.
6. Configure an alternate function such as USART2 TX on PA2.
7. Use a scope or logic analyser to measure the PA5 waveform.
8. Build a small reusable GPIO driver with `gpio_init()`, `gpio_write()`, `gpio_read()` and `gpio_toggle()`.

> [!question] Self-test
> 1. Why must RCC enable the GPIO clock before configuring a pin?
> 2. Why does each pin use two MODER bits?
> 3. What is the difference between ODR and BSRR?
> 4. Why does open-drain need a pull-up to produce a HIGH level?
> 5. What is the purpose of AFRL and AFRH?
> 6. Why is OSPEEDR not the same as SYSCLK?
> 7. Why should PC13 not be used like PA5 to source LED current?
> 8. Which register would you inspect to read a button?

## Sources and verification

**Primary references used**

- STMicroelectronics, *RM0383 Reference Manual*, Rev. 4: GPIO main features and functional description, Section 8.2–8.4, printed pages 146–165. This is the register-level source for modes, register offsets, BSRR, AFR and LCKR.
- STMicroelectronics, *STM32F411xC/xE Datasheet*, DS10314 Rev. 8: pin definitions and alternate-function mapping, printed pages 21–47; electrical characteristics, printed pages 62 and 97–100.
- User-provided *STM32F411RE Course Notes.docx*, Chapter 8, GPIO. Its register overview was used as a study aid and checked against RM0383 and DS10314.

> [!warning] Corrections to broad claims in the course notes
> - The claim that every pin is a GPIO first is too broad. Pin availability and alternate functions depend on the exact package and board connections.
> - A 100 MHz core clock does not mean a GPIO pin can be toggled at 100 MHz. Actual output timing depends on the GPIO specification, load, code, bus access and signal integrity.
> - Do not treat “77 pins are 5 V tolerant” as a blanket rule. Check the FT/TC classification for the exact pin and the datasheet exceptions.
> - PC13–PC15 are not ordinary LED-drive pins; their current and speed restrictions are explicitly stated in DS10314.

**Related notes**

- [[STM32 - Bare-Metal GPIO]] — practical register examples and project review.
- [[STM32 - Overview]] — board pins, clocks and STM32 project map.
- [[STM32 - EXTI Interrupts]] — using GPIO pins as interrupt inputs.
- [[STM32 - Clock, SysTick and Timers]] — timing and output waveform measurement.
- [[Memory-Mapped IO]] — how the CPU accesses peripheral registers.
- [[HAL vs LL vs Bare-Metal]] — abstraction layers.
