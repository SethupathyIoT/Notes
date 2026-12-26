---
title: "Master Syllabus"
type: index
tags: [index, moc, embedded, c-programming, firmware]
aliases: [0.Embedded C Index, 0. Embedded C Index, Master Index, Syllabus]
status: done
created: 2026-10-31
difficulty: beginner
date: 2026-11-05
cssclasses: [moc]
---

# Master Syllabus

> [!abstract] What this is
> This is the course roadmap, with subjects, subtopics, and progress checkboxes. Notes are added over time; some linked topics are planned and do not have an article yet. Work through it alongside [[Learning-Path]].

---

## How to Read This Index

| Level | What it is | Where you see it |
|---|---|---|
| **Part** | A main file covering one big area | `## Part 1: ...` headings |
| **Category** | A group of related topics inside a part | `### 1.1 ...` headings |
| **Topic** | An article page, existing now or planned for later | `**1.1.1 [[Link]]**` |
| **Subtopic** | A section inside that note, with a checkbox | Nested `- [ ]` items |
| **Detail** | What to cover inside the subtopic | Text after the colon |

**Legend:** (written) = note written · (high) = high priority for firmware work and interviews · `[ ]` = planned (the linked note may not exist yet) · `[x]` = written/mastered

**Jump to:** [[#Part 1 C Topics]] · [[#Part 2 Microcontroller Architecture]] · [[#Part 3 Peripherals and Communication]] · [[#Part 4 RTOS and Firmware Architecture]] · [[#Part 5 Debugging and Tools]] · [[#Part 6 Projects and Interview Prep]]

---

## Dashboard

| Part | Main file                                      | Topics  | Done  |
| ---- | ---------------------------------------------- | ------- | ----- |
| 1    | [[1.C Topics]]                                 | 43      | 2     |
| 2    | [[2. Microcontroller Architecture]]            | 11      | 0     |
| 3    | [[3. Peripherals and Communication Protocols]] | 17      | 0     |
| 4    | [[4. RTOS and Scheduling]]                     | 13      | 0     |
| 5    | [[5. Debugging and Tools]]                     | 13      | 0     |
| 6    | [[6. Projects and Interview Prep]]             | 9       | 0     |
|      | **Total**                                      | **106** | **2** |

> [!tip] Suggested path
> Part 1 first (especially 1.1 to 1.4), then Part 2 → Part 3, then Part 4. Do Parts 5 and 6 alongside everything else.

> [!abstract] Digital electronics foundation
> If circuits, components and logic gates are new, start with [[00 Digital Electronics Index|Digital Electronics]] and its [[01 Digital Electronics Study Order|study order]]. It is supporting hardware knowledge; the six parts below remain the core firmware track.

---

## Part 1 C Topics

Main file: [[1.C Topics]]

### 1.1 Language Core

- [x] **1.1.1 [[Data Types and Fixed-Width Integers]]** (high)
  - [x] Basic types: `char`, `short`, `int`, `long`, `long long`, `float`, `double`
  - [x] Fixed-width types: `<stdint.h>`, `uint8_t` to `uint64_t`, `uintptr_t`, `size_t`
  - [x] Signed vs unsigned: two's complement, ranges, overflow (unsigned wraps, signed is UB)
  - [x] `sizeof` and platform differences: 8/16/32-bit MCUs
  - [x] Boolean: `_Bool`, `<stdbool.h>`
  - [x] Floating point on MCUs: FPU vs software float, fixed-point alternative, avoid in ISRs
- [ ] **1.1.2 [[1.2.Type Conversion and Casting]]** (written)
  - [ ] Implicit conversion: integer promotion, usual arithmetic conversions
  - [ ] Signed/unsigned mixing: comparison traps, negative to unsigned
  - [ ] Explicit casts: truncation, sign extension
  - [ ] Pointer casts: `void *`, alignment, strict aliasing
- [ ] **1.1.3 [[Operators]]** (written)
  - [ ] Arithmetic, relational, logical: short-circuit evaluation
  - [ ] Assignment, compound assignment, pre/post increment
  - [ ] Ternary, comma, `sizeof`
  - [ ] Precedence and associativity: `==` vs `=`, `&` vs `&&`, bitwise vs comparison
- [ ] **1.1.4 [[Control Flow]]** (written)
  - [ ] Conditionals: `if/else`, `switch`, fall-through, `default`
  - [ ] Loops: `for`, `while`, `do-while`, the super-loop `while(1)`
  - [ ] Jumps: `break`, `continue`, `goto` for error cleanup, `return`
  - [ ] Polling loops with timeouts: never wait forever on hardware
- [ ] **1.1.5 [[Functions in C]]** (written)
  - [ ] Declaration vs definition, prototypes, headers
  - [ ] Parameters: by value, by pointer, arrays as parameters, multiple return values
  - [ ] `static` and `inline` functions
  - [ ] Recursion: why it's avoided on MCUs (stack)
  - [ ] Variadic functions and `printf` overhead
  - [ ] Calling convention basics: AAPCS, registers `R0` to `R3` for arguments
- [ ] **1.1.6 [[Variables, Scope and Lifetime]]** (written)
  - [ ] Local, global, block scope
  - [ ] Lifetime: automatic vs static
  - [ ] Default initialization: `.data` / `.bss` vs uninitialized locals
  - [ ] Shadowing and naming conventions

### 1.2 Bits and Hardware Access

- [ ] **1.2.1 [[Bitwise Operations]]** (high)
  - [ ] Operators: `&`, `|`, `^`, `~`, `<<`, `>>`
  - [ ] Set, clear, toggle, check a bit
  - [ ] Masks and multi-bit fields: extract and insert
  - [ ] Shift rules: logical vs arithmetic, shifting signed values (UB), shift count limits
  - [ ] Tricks: power-of-two check, count set bits, reverse bits, lowest set bit, swap without temp
- [ ] **1.2.2 [[Bit-Fields and Register Manipulation]]** (high)
  - [ ] Read-modify-write and why it's not atomic
  - [ ] Special register types: write-1-to-clear, write-only, reserved bits
  - [ ] C bit-fields: syntax, layout, portability problems
  - [ ] Mask/position macros: `_Pos`, `_Msk` style
- [ ] **1.2.3 [[Endianness]]**
  - [ ] Little vs big endian
  - [ ] Detecting endianness at runtime
  - [ ] Byte swapping: `htons`-style helpers, manual shifts
  - [ ] Parsing protocol frames safely
- [ ] **1.2.4 [[Memory-Mapped IO]]** (high)
  - [ ] Registers at fixed addresses: `*(volatile uint32_t *)ADDR`
  - [ ] Struct overlay on peripherals (`GPIOA->ODR`)
  - [ ] Register access patterns: set/clear registers (BSRR), atomic bit operations
  - [ ] Reading vendor headers (CMSIS)
- [ ] **1.2.5 [[Type Qualifiers: const, volatile, restrict]]** (high)
  - [ ] `volatile`: when it's required (registers, ISR-shared, DMA)
  - [ ] `const`: read-only data placed in flash
  - [ ] Combinations: `const volatile`, `volatile * const`, reading declarations right to left
  - [ ] `restrict`: purpose and use

### 1.3 Pointers and Memory

- [x] **1.3.1 [[Pointers in C - Embedded|Pointers]]** (written) (high)
  - [x] Basics: declare, initialize, dereference, `&` and `*`
  - [x] Pointer representation and size depend on the implementation, ABI, and memory model
  - [x] Types: NULL, void, wild, dangling
  - [x] Pointer arithmetic, alignment, endianness
  - [x] Constant pointers and pointers to constant
  - [x] Function pointers and multilevel pointers
- [ ] **1.3.2 [[Arrays in C]]** (high)
  - [ ] Declaration and initialization, designated initializers
  - [ ] Array decay: array vs pointer, `sizeof` inside functions
  - [ ] Multidimensional arrays, arrays of structs
  - [ ] Lookup tables in flash (`const`)
  - [ ] Passing arrays: always pass length; avoiding overflow
- [ ] **1.3.3 [[Strings in C]]**
  - [ ] Null terminator, string literals, where they live (flash vs RAM)
  - [ ] `<string.h>`: `strlen`, `strcpy`, `strncpy`, `memcpy`, `memset`, `memcmp`
  - [ ] Safe string handling: buffer sizes, `snprintf`
  - [ ] Avoiding heavy `printf`: small `itoa` / custom print
- [ ] **1.3.4 [[Function Pointers and Callbacks]]** (high)
  - [ ] Declaration syntax and `typedef`
  - [ ] Callbacks and registration APIs
  - [ ] Vector table as an array of function pointers
  - [ ] State-machine tables and driver abstraction (ops structs)
- [ ] **1.3.5 [[Memory Layout of a C Program]]** (high)
  - [ ] Sections: `.text`, `.rodata`, `.data`, `.bss`, stack, heap
  - [ ] Where each kind of variable lives on an MCU (flash vs RAM)
  - [ ] Initialization at startup: copy `.data`, zero `.bss`
  - [ ] Checking usage with the `size` tool
- [ ] **1.3.6 [[Stack vs Heap]]** (high)
  - [ ] Stack frames: locals, return address, saved registers
  - [ ] Stack overflow: causes, detection (canaries, watermark)
  - [ ] Estimating stack usage
  - [ ] Why firmware avoids the heap
- [ ] **1.3.7 [[Dynamic Memory Allocation]]**
  - [ ] `malloc`, `calloc`, `realloc`, `free`
  - [ ] Problems: fragmentation, leaks, non-deterministic timing
  - [ ] Alternatives: static allocation, fixed-size memory pools
  - [ ] MISRA stance on dynamic memory
- [ ] **1.3.8 [[Memory Alignment and Padding]]**
  - [ ] Natural alignment per type
  - [ ] Struct padding and reordering members to save RAM
  - [ ] `__attribute__((packed))` and `aligned`
  - [ ] Unaligned access faults (Cortex-M0)

### 1.4 Data Organization

- [ ] **1.4.1 [[Structures]]** (high)
  - [ ] Declaration, initialization, nested structs
  - [ ] Struct pointers and `->`
  - [ ] Passing and returning structs (by value vs by pointer)
  - [ ] Layout, padding, size
  - [ ] Arrays of structs (config tables, command tables)
- [ ] **1.4.2 [[Unions]]** (high)
  - [ ] Shared memory layout
  - [ ] Register/byte access: word vs bytes
  - [ ] Type punning rules
  - [ ] Protocol frames: union + struct
- [ ] **1.4.3 [[Enums]]**
  - [ ] Named constants and automatic values
  - [ ] State and error code enums
  - [ ] Underlying type and size
  - [ ] `enum` vs `#define`
- [ ] **1.4.4 [[Typedef]]**
  - [ ] Type aliases for readability and portability
  - [ ] `typedef struct`, `typedef enum`
  - [ ] Function pointer typedefs
  - [ ] Naming conventions (`_t` suffix)
- [ ] **1.4.5 [[Embedded Data Structures]]** (high)
  - [ ] Ring (circular) buffer: UART RX/TX buffering
  - [ ] Queue and stack (static arrays)
  - [ ] Linked list (static node pool)
  - [ ] Lookup tables and command tables
  - [ ] Finite state machine implementation

### 1.5 Program Structure

- [ ] **1.5.1 [[Storage Classes]]** (high)
  - [ ] `auto`, `register`, `static`, `extern`
  - [ ] `static` locals vs `static` globals
  - [ ] Internal vs external linkage
  - [ ] Hiding module internals with `static`
- [ ] **1.5.2 [[Preprocessor and Macros]]** (high)
  - [ ] `#include`, include guards, `#pragma once`
  - [ ] `#define`: constants, function-like macros, pitfalls (parentheses, side effects)
  - [ ] Conditional compilation: `#if`, `#ifdef`, config flags
  - [ ] Stringify `#` and token paste `##`, `do { } while(0)` idiom
  - [ ] Predefined macros: `__FILE__`, `__LINE__`
- [ ] **1.5.3 [[Header Files and Modular Code]]**
  - [ ] `.h` vs `.c`: what goes where
  - [ ] Public API design, opaque types
  - [ ] Minimizing globals
  - [ ] Layered design: driver → HAL → application
- [ ] **1.5.4 [[Inline Functions vs Macros]]**
  - [ ] Type safety and debugging
  - [ ] Side effects and multiple evaluation
  - [ ] Code size and speed trade-offs
  - [ ] `static inline` in headers
- [ ] **1.5.5 [[Error Handling in C]]**
  - [ ] Return codes and error enums
  - [ ] `assert` and custom assertion handlers
  - [ ] Defensive programming: argument checks, timeouts
  - [ ] Fail-safe states and recovery

### 1.6 Interrupts and Concurrency

- [ ] **1.6.1 [[Interrupts and ISRs]]** (high)
  - [ ] Interrupt flow: request, vector, handler, return
  - [ ] ISR rules: keep short, no blocking, no `printf`
  - [ ] Flag-and-handle pattern (deferred processing)
  - [ ] Clearing interrupt flags, nested interrupts
- [ ] **1.6.2 [[Volatile and ISR-Shared Data]]** (high)
  - [ ] Variables shared between ISR and main
  - [ ] Atomic access: when 32-bit access isn't atomic (8/16-bit MCUs)
  - [ ] Protecting multi-byte data
  - [ ] Double-buffering and lock-free ring buffers
- [ ] **1.6.3 [[Reentrancy and Thread Safety]]** (high)
  - [ ] Reentrant vs non-reentrant functions
  - [ ] Hidden state: `static` locals, globals
  - [ ] Library functions that aren't safe in ISRs
  - [ ] Implications for RTOS tasks
- [ ] **1.6.4 [[Race Conditions and Critical Sections]]**
  - [ ] Read-modify-write hazards
  - [ ] Disabling interrupts (and restoring state)
  - [ ] Mutexes vs interrupt disable
  - [ ] Keeping critical sections short

### 1.7 Build and Toolchain

![[Attachments/c_compilation_process.png]]

- [ ] **1.7.1 [[Compilation Process]]** (high)
  - [ ] Stages: preprocess, compile, assemble, link
  - [ ] Object files, static libraries, symbols
  - [ ] Cross-compilation: `arm-none-eabi-gcc`
  - [ ] Output formats: `.elf`, `.hex`, `.bin`
- [ ] **1.7.2 [[Linker Script and Startup Code]]** (high)
  - [ ] Memory regions: FLASH and RAM
  - [ ] Sections and placement: `.isr_vector`, `.text`, `.data`, `.bss`
  - [ ] Startup code: `Reset_Handler`, stack pointer setup, `SystemInit`, `main`
  - [ ] Custom sections and symbols
- [ ] **1.7.3 [[Makefile Basics]]**
  - [ ] Targets, variables, dependencies
  - [ ] Pattern rules and automatic variables
  - [ ] Building an embedded project, flashing target
  - [ ] Intro to CMake
- [ ] **1.7.4 [[Compiler Optimization Levels]]**
  - [ ] `-O0`, `-O1`, `-O2`, `-O3`, `-Os`
  - [ ] What breaks at higher levels (missing `volatile`, UB)
  - [ ] Debug vs release builds
  - [ ] Useful flags: `-Wall -Wextra`, `-ffunction-sections`, `-Wl,--gc-sections`
- [ ] **1.7.5 [[Map Files and Binary Size]]**
  - [ ] Reading the `.map` file
  - [ ] `size` output: text, data, bss
  - [ ] Finding what uses flash and RAM
  - [ ] Reducing code size

### 1.8 Quality and Debugging

- [ ] **1.8.1 [[Undefined Behavior in C]]** (high)
  - [ ] Signed overflow, division by zero
  - [ ] Uninitialized variables, out-of-bounds access
  - [ ] Strict aliasing violations, unaligned access
  - [ ] Unspecified and implementation-defined behavior
- [ ] **1.8.2 [[MISRA C and Coding Standards]]**
  - [ ] Why standards exist: safety-critical code
  - [ ] Key rules: no dynamic memory, no recursion, braces always, fixed-width types
  - [ ] Naming and style guides
  - [ ] Checking tools
- [ ] **1.8.3 [[Common C Bugs in Firmware]]** (high)
  - [ ] Buffer overflow and off-by-one
  - [ ] Missing `volatile`, integer promotion bugs
  - [ ] Stack overflow, dangling pointers
  - [ ] `=` vs `==`, missing `break` in `switch`
- [ ] **1.8.4 [[Debugging Embedded C]]**
  - [ ] HardFault analysis: fault registers, stacked PC/LR
  - [ ] GDB with SWD/JTAG, breakpoints, watchpoints
  - [ ] Logging over UART
  - [ ] Assertions and sanity checks
- [ ] **1.8.5 [[C Interview Questions for Embedded]]** (high)
  - [ ] `volatile`, `static`, `const` questions
  - [ ] Bit manipulation problems
  - [ ] Pointer puzzles, memory layout questions
  - [ ] Output-prediction questions

---

## Part 2 Microcontroller Architecture

Main file: [[2. Microcontroller Architecture]]

### 2.1 CPU and Core

- [ ] **2.1.1 [[Microcontroller vs Microprocessor]]**
  - [ ] MCU vs MPU vs SoC
  - [ ] Harvard vs Von Neumann architecture
  - [ ] RISC vs CISC
  - [ ] 8-bit, 16-bit, 32-bit MCUs and when to use each
- [ ] **2.1.2 [[ARM Cortex-M Architecture]]** (high)
  - [ ] Cortex-M0 / M3 / M4 / M7 differences
  - [ ] Registers: `R0` to `R12`, `SP`, `LR`, `PC`, `xPSR`
  - [ ] Thread and Handler modes, privilege levels
  - [ ] Thumb / Thumb-2 instruction set, FPU
- [ ] **2.1.3 [[Memory Map and Buses]]** (high)
  - [ ] Code, SRAM, peripheral, and system regions
  - [ ] Bus matrix: AHB and APB
  - [ ] Bit-banding
  - [ ] Reading the reference manual memory map

### 2.2 Memory Types

- [ ] **2.2.1 [[Flash, SRAM and EEPROM]]**
  - [ ] Flash: sectors, erase/write limits, wait states
  - [ ] SRAM: speed, size, retention
  - [ ] EEPROM and external memory (SPI flash)
  - [ ] Which data goes where
- [ ] **2.2.2 [[Non-Volatile Storage in Firmware]]**
  - [ ] Flash write/erase procedure
  - [ ] Wear leveling and emulated EEPROM
  - [ ] Option bytes and config storage
  - [ ] Power-loss-safe writes

### 2.3 Clock, Reset and Boot

- [ ] **2.3.1 [[Clock System]]**
  - [ ] Clock sources: HSI, HSE, LSI, LSE
  - [ ] PLL and prescalers, the clock tree
  - [ ] Enabling peripheral clocks
  - [ ] Clock security and failure
- [ ] **2.3.2 [[Reset and Boot Process]]** (high)
  - [ ] Reset sources: power-on, pin, watchdog, software
  - [ ] Boot pins and boot modes
  - [ ] From reset to `main`: vector table, `Reset_Handler`
  - [ ] What runs before `main`
- [ ] **2.3.3 [[Bootloader Design]]**
  - [ ] Bootloader vs application memory layout
  - [ ] Jumping to the application
  - [ ] Firmware update methods: UART, USB, OTA
  - [ ] Integrity checks: CRC, signatures
- [ ] **2.3.4 [[Power Management]]**
  - [ ] Sleep, stop, standby modes
  - [ ] Wake-up sources
  - [ ] Low-power firmware design
  - [ ] Measuring current consumption

### 2.4 Interrupt and Exception Hardware

- [ ] **2.4.1 [[NVIC and Exceptions]]** (high)
  - [ ] Exception types: Reset, NMI, HardFault, SysTick, IRQs
  - [ ] Priorities: preemption vs sub-priority
  - [ ] Enabling, pending, and clearing interrupts
  - [ ] Tail-chaining, late arrival
- [ ] **2.4.2 [[Fault Handling on Cortex-M]]**
  - [ ] HardFault, MemManage, BusFault, UsageFault
  - [ ] Fault status registers (CFSR, HFSR, BFAR)
  - [ ] Writing a HardFault handler
  - [ ] Common fault causes

---

## Part 3 Peripherals and Communication

Main file: [[3. Peripherals and Communication Protocols]]

### 3.1 Core Peripherals

- [ ] **3.1.1 [[GPIO]]** (high)
  - [ ] Modes: input, output, analog, alternate function
  - [ ] Output types: push-pull vs open-drain
  - [ ] Pull-up / pull-down, speed settings
  - [ ] Button debouncing (hardware and software)
  - [ ] External interrupts (EXTI)
- [ ] **3.1.2 [[Timers and Counters]]** (high)
  - [ ] Basic timers, prescaler and auto-reload math
  - [ ] PWM generation: frequency, duty cycle
  - [ ] Input capture and output compare
  - [ ] SysTick and delay functions
  - [ ] Encoder mode
- [ ] **3.1.3 [[ADC and DAC]]**
  - [ ] Resolution, sampling rate, reference voltage
  - [ ] Single, continuous, scan modes
  - [ ] Converting readings to real units
  - [ ] Noise, filtering, oversampling
- [ ] **3.1.4 [[DMA]]** (high)
  - [ ] What DMA does and when to use it
  - [ ] Modes: memory-to-memory, peripheral-to-memory, circular
  - [ ] Configuring a transfer: source, destination, size
  - [ ] DMA and cache coherency
- [ ] **3.1.5 [[Watchdog Timers]]**
  - [ ] Independent vs window watchdog
  - [ ] Feeding the watchdog correctly
  - [ ] Recovery after watchdog reset
- [ ] **3.1.6 [[RTC and Time Keeping]]**
  - [ ] RTC clock source and backup domain
  - [ ] Alarms and wake-up
  - [ ] Calendar and timestamp handling

### 3.2 Communication Protocols

- [ ] **3.2.1 [[UART]]** (high)
  - [ ] Frame format: start, data, parity, stop
  - [ ] Baud rate calculation and error
  - [ ] Polling vs interrupt vs DMA
  - [ ] RX ring buffer, framing and overrun errors
  - [ ] RS-232 and RS-485
- [ ] **3.2.2 [[SPI]]** (high)
  - [ ] Signals: SCLK, MOSI, MISO, CS
  - [ ] Clock polarity and phase (modes 0 to 3)
  - [ ] Multi-slave configuration
  - [ ] Speed and timing considerations
- [ ] **3.2.3 [[I2C]]** (high)
  - [ ] Signals: SDA, SCL, pull-ups
  - [ ] Addressing, start/stop, ACK/NACK
  - [ ] Read/write sequences and repeated start
  - [ ] Clock stretching, bus errors, bus recovery
- [ ] **3.2.4 [[CAN Bus]]**
  - [ ] Frame format and arbitration
  - [ ] Bit timing and baud rate
  - [ ] Filters and mailboxes
  - [ ] Error handling
- [ ] **3.2.5 [[USB Basics]]**
  - [ ] Device classes: CDC, HID, MSC
  - [ ] Enumeration overview
  - [ ] Endpoints and transfer types
- [ ] **3.2.6 [[Wireless Basics]]**
  - [ ] BLE, Wi-Fi, LoRa overview
  - [ ] Interfacing modules over UART/SPI
  - [ ] AT commands

### 3.3 Driver Development

- [ ] **3.3.1 [[Writing a Peripheral Driver]]** (high)
  - [ ] Init, configure, read/write, deinit API pattern
  - [ ] Polling vs interrupt vs DMA designs
  - [ ] Error handling and timeouts
  - [ ] Separating hardware layer from logic
- [ ] **3.3.2 [[HAL vs LL vs Bare-Metal]]**
  - [ ] Register-level programming
  - [ ] Vendor HAL / LL libraries
  - [ ] Trade-offs: speed, size, portability
- [ ] **3.3.3 [[Interfacing Sensors and Displays]]**
  - [ ] Temperature, IMU, and other I2C/SPI sensors
  - [ ] Character LCD, OLED, 7-segment
  - [ ] Reading a sensor datasheet and register map

### 3.4 Hardware Basics for Firmware

- [ ] **3.4.1 [[Digital Electronics for Firmware]]**
  - [ ] Logic levels and level shifting
  - [ ] Pull-ups, pull-downs, current limiting
  - [ ] Reading schematics
- [ ] **3.4.2 [[Reading Datasheets and Reference Manuals]]** (high)
  - [ ] Finding register descriptions and reset values
  - [ ] Electrical characteristics and timing diagrams
  - [ ] Pinout and alternate function tables

---

## Part 4 RTOS and Firmware Architecture

Main file: [[4. RTOS and Scheduling]]

### 4.1 Firmware Architectures

- [ ] **4.1.1 [[Firmware Architectures]]** (high)
  - [ ] Super loop (bare-metal)
  - [ ] Interrupt-driven design
  - [ ] Event-driven / queue-based design
  - [ ] RTOS-based design
  - [ ] Choosing the right one
- [ ] **4.1.2 [[State Machines in Firmware]]** (high)
  - [ ] `switch`-case FSM
  - [ ] Table-driven FSM
  - [ ] Events, transitions, actions
  - [ ] Designing with state diagrams
- [ ] **4.1.3 [[Non-Blocking Delays and Time Management]]**
  - [ ] Tick counter and `millis`-style timing
  - [ ] Timeouts without `delay`
  - [ ] Software timers
  - [ ] Handling tick overflow

### 4.2 RTOS Basics

- [ ] **4.2.1 [[RTOS Fundamentals]]** (high)
  - [ ] RTOS vs bare-metal, real-time concepts (hard vs soft)
  - [ ] Tasks, scheduler, tick, idle task
  - [ ] Preemptive vs cooperative
  - [ ] Context switch (PendSV, SVC)
- [ ] **4.2.2 [[Task Management]]**
  - [ ] Task states: running, ready, blocked, suspended
  - [ ] Priorities and stack sizing
  - [ ] Creating, deleting, delaying tasks
- [ ] **4.2.3 [[Scheduling Algorithms]]**
  - [ ] Round robin, time slicing
  - [ ] Fixed-priority preemptive
  - [ ] Rate monotonic, earliest deadline first

### 4.3 Synchronization and Communication

- [ ] **4.3.1 [[Semaphores and Mutexes]]** (high)
  - [ ] Binary vs counting semaphore
  - [ ] Mutex and ownership
  - [ ] Priority inheritance
- [ ] **4.3.2 [[Queues and Message Passing]]**
  - [ ] Producer/consumer pattern
  - [ ] Blocking send/receive with timeouts
  - [ ] Passing data vs pointers
- [ ] **4.3.3 [[Event Flags and Task Notifications]]**
  - [ ] Event groups
  - [ ] Direct-to-task notifications
- [ ] **4.3.4 [[Priority Inversion and Deadlock]]** (high)
  - [ ] Priority inversion: cause and fixes
  - [ ] Deadlock conditions and avoidance
  - [ ] Starvation

### 4.4 RTOS in Practice

- [ ] **4.4.1 [[RTOS Memory Management]]**
  - [ ] Static vs dynamic allocation of tasks/queues
  - [ ] Heap schemes
  - [ ] Stack overflow detection
- [ ] **4.4.2 [[ISR and RTOS Interaction]]** (high)
  - [ ] `FromISR` API variants
  - [ ] Deferred interrupt handling to a task
  - [ ] Interrupt priorities and the RTOS
- [ ] **4.4.3 [[FreeRTOS Cheat Sheet]]**
  - [ ] Task, queue, semaphore, timer API
  - [ ] Configuration (`FreeRTOSConfig.h`)
  - [ ] Common pitfalls

---

## Part 5 Debugging and Tools

Main file: [[5. Debugging and Tools]]

### 5.1 Hardware Debug Tools

- [ ] **5.1.1 [[SWD and JTAG]]**
  - [ ] Debug interfaces and pins
  - [ ] Breakpoints, watchpoints, trace
- [ ] **5.1.2 [[Debuggers and Programmers]]**
  - [ ] ST-Link, J-Link, CMSIS-DAP
  - [ ] Flashing and erasing
- [ ] **5.1.3 [[Logic Analyzer and Oscilloscope]]** (high)
  - [ ] Decoding UART, SPI, I2C
  - [ ] Measuring timing, PWM, and glitches
  - [ ] Triggering and probing basics
- [ ] **5.1.4 [[Multimeter and Bench Basics]]**
  - [ ] Continuity, voltage, current checks
  - [ ] Power-supply troubleshooting

### 5.2 Software Debugging

- [ ] **5.2.1 [[GDB for Embedded]]**
  - [ ] GDB + OpenOCD workflow
  - [ ] Breakpoints, watch, backtrace, memory and register inspection
- [ ] **5.2.2 [[HardFault Debugging]]** (high)
  - [ ] Capturing the stack frame
  - [ ] Decoding fault registers
  - [ ] Mapping the address to source
- [ ] **5.2.3 [[Logging and Tracing]]**
  - [ ] UART logging, retargeting `printf`
  - [ ] Semihosting, SWO/ITM, RTT
  - [ ] Log levels and low-overhead logging
- [ ] **5.2.4 [[Assertions and Defensive Debugging]]**
  - [ ] `assert` handlers, runtime checks
  - [ ] Stack and heap watermarks

### 5.3 Testing and Quality

- [ ] **5.3.1 [[Unit Testing for Embedded C]]**
  - [ ] Host-based testing, mocking hardware
  - [ ] Unity / CMock style frameworks
  - [ ] Designing code to be testable
- [ ] **5.3.2 [[Static Analysis Tools]]**
  - [ ] Compiler warnings, `cppcheck`, `clang-tidy`
  - [ ] MISRA checkers
- [ ] **5.3.3 [[Code Review Checklist for Firmware]]**
  - [ ] Pointers, `volatile`, ISRs, buffers
  - [ ] Error handling and timeouts

### 5.4 Development Environment

- [ ] **5.4.1 [[Toolchains and IDEs]]**
  - [ ] GCC (`arm-none-eabi`), STM32CubeIDE, VS Code, PlatformIO
  - [ ] CMake / Make setup
- [ ] **5.4.2 [[Git for Firmware Projects]]**
  - [ ] Commit, branch, merge basics
  - [ ] `.gitignore` for build output
  - [ ] Versioning firmware releases

---

## Part 6 Projects and Interview Prep

Main file: [[6. Projects and Interview Prep]]

### 6.1 Interview Preparation

- [ ] **6.1.1 [[Embedded Systems Interview Questions]]** (high)
  - [ ] MCU basics, memory, boot, interrupts
  - [ ] Peripherals and protocols
- [ ] **6.1.2 [[RTOS Interview Questions]]**
  - [ ] Scheduling, synchronization, priority inversion
- [ ] **6.1.3 [[Protocol Interview Questions]]**
  - [ ] UART vs SPI vs I2C vs CAN
  - [ ] Timing diagrams and configuration
- [ ] **6.1.4 [[Coding Problems for Embedded]]** (high)
  - [ ] Bit manipulation: reverse bits, count set bits, endian swap
  - [ ] Implement `memcpy`, `strlen`, `atoi`
  - [ ] Ring buffer, linked list reversal
  - [ ] Output-prediction questions
- [ ] See also: [[C Interview Questions for Embedded]]

### 6.2 Projects

- [ ] **6.2.1 [[Project Ideas]]**
  - [ ] Beginner: LED blink with registers, button + debounce, UART echo
  - [ ] Intermediate: PWM motor control, I2C sensor reader, UART command parser
  - [ ] Advanced: RTOS multitasking, bootloader, data logger
- [ ] **6.2.2 [[Project Template]]**
  - [ ] Folder structure, README, hardware list
  - [ ] Block diagram and pin map
- [ ] **6.2.3 [[Projects for Resume]]** (high)
  - [ ] Choosing 2 to 5 strongest projects
  - [ ] Describing problem, approach, and measurable result
  - [ ] Key skills to highlight (C, peripherals, RTOS, debugging)

### 6.3 Reference Material

- [ ] **6.3.1 [[Cheat Sheets]]**
  - [ ] [[Bit Manipulation Cheat Sheet]]
  - [ ] [[Qualifier Cheat Sheet]]
  - [ ] [[Fixed-Width Types Cheat Sheet]]
- [ ] **6.3.2 [[Learning Resources]]**
  - [ ] Books, reference manuals, courses

---

## Current Vault Structure

```
Embedded/
├── Home.md
├── 00-Start-Here/            ← path, plan, this index, Digital electronics
├── 02-Microcontroller-Architecture/  ← Embedded C and MCU architecture
├── 03-Peripherals-and-Protocols/
├── 04-RTOS-and-Firmware/
├── 05-IoT-Journey/            ← board tracks and projects
├── 06-Reference/              ← glossary, book notes, checklists, audits
├── 07-Vault-Design/
├── Attachments/
├── Templates/
│   └── Topic Note Template.md
└── Daily Notes/
```

The original `Embedded C/` tree above this section was the early plan. The vault now uses the numbered folders shown here; keep new notes in the folder that matches their topic and put images in `Attachments/`.

---

## Topic Note Template

Use the same layout for every sub page so the vault stays consistent. The template is saved as [[Topic Note Template]].

````markdown
---
title: "Topic Name"
tags: [embedded, c-programming]
part: 1
category: "1.1 Language Core"
status: todo
created: {{date}}
---

# Topic Name

> [!abstract] Summary
> One or two lines: what it is and why it matters in firmware.

## Concept
## Syntax / Key Points
## Embedded Example
## Common Mistakes
## Interview Questions
## Checklist
- [ ] Understood the concept
- [ ] Wrote and ran an example
- [ ] Practiced interview questions

## Related
- [[0. Embedded C Index]]
````

---

## Progress Notes

- **Written so far:** [[1.1.Data Types and Fixed-Width Integers|Data types]] · [[1.2.Type Conversion and Casting|Casts]] · [[1.3.Operators|Operators]] · [[1.4.Control Flow|Control flow]] · [[1.5.Functions in C|Functions]] · [[1.6.Variables, Scope and Lifetime|Scope and lifetime]] · [[Pointers in C - Embedded|Pointers]] · [[00 Digital Electronics Index|Digital Electronics]]
- **Next up:** [[Bitwise Operations]] → [[Bit-Fields and Register Manipulation]] → [[Memory-Mapped IO]] → [[Type Qualifiers: const, volatile, restrict]]
