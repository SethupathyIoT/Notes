---
title: "03 STM32 Cortex-M4"
type: reference
tags: [embedded, stm32, cortex-m4, book-notes]
status: done
created: 2026-11-03
difficulty: beginner
date: 2026-11-05
cssclasses: [lab-note]
---

# [[STM32]] Cortex-M4 + STM32F411RE — In Depth

Tags: #embedded-systems #stm32 #cortex-m4 #study-notes
Sources: Stm32_ppt DAY1–26 (full read, text + renders) + stm32f411re.pdf
(DS10314 Rev8) + RM0383 sampled. Refs: datasheet p15, RM p62/248/258.
Board: STM32F411 Nucleo. Toolchain: STM32CubeIDE, arm-none-eabi-gcc.

## Cortex-M4 core (DAY3)
- ARM (1990 Acorn spin-out) licenses RISC cores; ST fabricates. Extensions:
  Thumb-2 density, DSP, Jazelle Java, TrustZone TEE.
- Arch (ISA + programmer/exception/memory model, in ARM ARM) vs processor
  (timing/implementation, in TRM). AMBA: AHB system + APB peripherals via
  bridges; core has I-Bus (instructions) + D-Bus (data/vectors) for
  0x00000000–0x1FFFFFFC, System bus outside (DAY8).
- F411: Cortex-M4F 100 MHz, 125 DMIPS, 512 KB Flash / 128 KB SRAM, 1.7–3.6 V,
  11 timers, 1×12-bit 2.4 MSPS ADC, 16-stream DMA, 3×I2C, 3×USART, 5×SPI/I2S,
  SDIO, USB OTG FS, CRC, RTC, 81 IO, SWD/JTAG + ETM.

## Memory map + clocks (DAY8)
- 32-bit = 4 GB, 0x00000000–0xFFFFFFFF. Bases: AHB1 0x40020000, GPIOA
  0x40020000, RCC 0x40023800, APB1 0x40000000, FLASH 0x08000000,
  SRAM 0x20000000, ADC 0x40012000.
- Clock sources: HSE crystal (external), HSI 16 MHz RC (internal), PLL
  (internal). ICODE/DCODE inside code region, System bus outside.

## Stack: FD, MSP/PSP, AAPCS (DAY9)
- Cortex-M4 uses Full Descending stack. SRAM layout: globals/statics → heap →
  stack. Pointers: SP current, MSP (reset default, all handlers), PSP (thread
  tasks, e.g. RTOS threads). Reset loads MSP from vector[0] (0x00000000).
  Thread mode may select PSP via CONTROL.SPSEL; Handler always MSP.
- MRS/MSR + `__attribute__((naked))` to touch MSP/PSP from C.
- AAPCS: R0–R3/R12/LR/PSR caller-saved; R4–R11 callee-saved. Exception entry
  auto-stacks R0–R3/R12/LR/PC/xPSR (8-word frame) so C handlers need no
  prologue for those.

## Exceptions + NVIC (DAY10/16)
- 15 system exceptions (Reset, NMI, HardFault, MemManage, BusFault, UsageFault,
  SVCall, PendSV, SysTick + reserved) + up to 240 IRQs = 255 (M4 UG p34;
  F411 vector table RM p248). Vector table = MSP + handler addresses.
- NVIC: ISER/ICER/ISPR/ICPR/IABR (M4 pp219–221) + IPR (p223). Flow: IRQ# from
  vendor table → ISER bit (IRQ%32) → optional priority → peripheral enable →
  pend → preempt iff higher priority, else pends (even disabled IRQs pend and
  fire on enable). USART2 = IRQ38 example.
- Priority: smaller value = more urgent (F411: 16 levels); preempt > subpriority
  > IRQ# tiebreak. Entry: pend → stack + vector fetch → active (HW clears
  pend) → Handler mode. Exit via EXC_RETURN in LR → BX LR → unstack.
- EXTI: rising/falling/both; SYSCFG_EXTICRx maps GPIO→line (RM p258). PC13
  button: AHB1ENR bit2 (GPIOC) + APB2ENR bit14 (SYSCFG) + EXTICR4 bit5 + FTSR
  bit13 + IMR bit13 + NVIC ISER1 bit8. Addresses: AHB1ENR 0x40023830, APB2ENR
  0x40023844, EXTI PR 0x40013C14 / IMR 0x40013C00 / FTSR 0x40013C0C,
  EXTICR4 0x40013814, ISER1 0xE000E104. Always clear pending in handler.
- Polling vs interrupt: polling wastes CPU and is non-real-time; interrupts
  give real-time at the cost of design discipline. Tail-chaining serves back-
  to-back ISRs without returning to main.

## Toolchain + startup + linker (DAY11/12)
- Cross toolchain: arm-none-eabi-gcc/as/ld/objdump/readelf/nm/objcopy.
  Stages .c→.i→.s→.o (relocatable, no addresses)→.elf→.hex/.bin.
  `CFLAGS=-c -mcpu=cortex-m4 -mthumb -std=gnu11 -O0`.
- Sections: .text (Flash code), .data (init globals: Flash LMA → RAM VMA,
  startup copies via _etext/_sdata/_edata), .bss (zero-init, RAM only, no Flash
  image), .rodata (const). Startup (before main): place vector table, enable
  basics, reinit stack if needed, init .data/.bss, call main.
- Vector: `uint32_t vectors[] __attribute__((section("ISR_VECTOR")))` holds
  `{STACK_START, (uint32_t)&Reset_Handler};` and is fixed in Flash.
  SRAM_END = 0x20000000 + 128K.
  `weak + alias` default handlers so user code overrides by name.
- Linker (.ld): ENTRY(Reset_Handler) for GDB; MEMORY (ORIGIN/LENGTH, R/W/X/A/I);
  SECTIONS merge order + `>FLASH/>RAM`, VMA vs LMA (`AT>`); `.` location
  counter; ALIGN(4); KEEP(*(.interrupt_vector)); ramfunc attr; /DISCARD/;
  PROVIDE_HIDDEN.

## Faults (DAY13)
- HardFault (default, FAULTMASK-maskable): escalated config faults, vector-fetch
  bus error, SVC-in-SVC, BKPT with halt+debug off.
- MemManage/Bus/UsageFault: disabled by default, enable via SHCSR, configurable
  priority. MemManage: MPU priv-violation, RO write, XN execute. BusFault: bus
  error on fetch/RW, unready SDRAM, priv PPB access, invalid address (vector-
  fetch bus error escalates to HardFault regardless). UsageFault: undefined
  Thumb instruction, disabled-FPU float, return-to-thread with active IRQ,
  multi-load/store unaligned, DIV0 if enabled.

## GPIO + LED/switch (DAY6/7)
- Pull-up (to VCC) / pull-down (to GND) park floating pins. Push-pull drives
  both levels (source+sink via transistor pair); open-drain drives GND only +
  Hi-Z — needs pull-up, correct for shared buses (I2C). Default input.
- Registers: MODER, OTYPER, OSPEEDR, PUPDR, IDR, ODR, BSRR, AFRL/AFRH.
  Input path: output buffer off, Schmitt on, sampled each AHB1, read IDR.
- LED on PA: RCC AHB1ENR GPIOA clock → MODER output → ODR set. Button on PC:
  + GPIOC clock, PC stays input, read IDR bit.

## UART (DAY14/15)
- Async byte-framed (vs sync bulk). Params: 9600/19200/115200, 7/8 data,
  parity on/off, 0/1/2 stop, flow none/HW.
- F411 hookup: GPIOA clock → PA2 AF mode AF07 (TX) → USART2 clock → BRR →
  TE/RE → UE. BRR @16 MHz/9600 = (16000000+4800)/9600 = 1667 = 0x0683.

## SysTick + scheduler (DAY17–19)
- Round-robin, equal quanta, no priorities (teaching scheduler): 1 ms tick
  from 16 MHz → RELOAD 16000 (0.0625 µs/count, 16/µs, 16000/ms).
- Layout: 1 KB scheduler (MSP) + 1 KB private stack per task (PSP), T1–T4.
- Switch: save T1 context (auto SF1 + manual STMDB R4–R11) + PSP to global →
  pick next → LDMIA restore → run. First run needs dummy SF1 (xPSR
  0x01000000 + task PC + EXC_RETURN) + SF2.
- Naked helpers: `switch_sp_to_psp()` (PUSH LR / BL get_psp / MSR PSP,R0 /
  POP LR / MOV R0,2 MSR CONTROL / BX LR) and SysTick_Handler (MRS PSP /
  STMDB / PUSH LR / save / update_next / get / LDMIA / MSR PSP / POP LR / BX).
  TCB holds PSP value, state, handler.

## Peripherals survey (day21–26)
- LCD 16×2: PC0–7 data, PB5 RS, PB6 RW, PB7 EN. PWM: duty % = ON share; timer
  = up/down counter (8-bit 0–255 rollover); 50% demo via timer.
- I2C @100 kHz, PCLK1 16 MHz: CR2 FREQ=16, CCR standard mode, Thigh+Tlow
  5+5 µs → CCR = 5 µs/62.5 ns = 80 = 0x50; TRISE 17. Steps: GPIOB clock, pins
  AF + open-drain + pull-up, reset in/out, PE=0 while configuring. Bits: CR1
  START 1<<8 PE 1<<0 ACK 1<<10 STOP 1<<9; SR1 SB/ADDR/BTF/TXE/RXNE;
  ADXL345 DEV 0x53, DEVID 0x00, FORMAT 0x31, POWER 0x2D, DATA from 0x32,
  scale 0.0078 g/LSB. Flows: ByteRead / BurstRead (restart + NACK + STOP) /
  BurstWrite; `adxl_init()` then loop convert.
- SPI: NSS slave = chip-select in; master = output (single slave) or input
  (multimaster guard). CR1: BIDIMODE/BIDIOE/CRCEN/DFF/RXONLY/SSM/SSI/LSBFIRST/
  SPE/BR/MSTR/CPOL/CPHA; SR: TXE 1<<1 RXNE 1<<0 BSY 1<<7. GPIOAEN 1<<0,
  SPI1EN 1<<12. Tx-only / Rx-only modes exist.

## Interview + TODO
Bases above by heart; I/D-code vs System bus rule; FD stack; MSP/PSP switch;
AAPCS split; NVIC enable/priority/pending flow; EXC_RETURN; ENTRY/MEMORY/
SECTIONS/VMA-LMA; fault enablement; BRR math; CCR math; SysTick reload math.
TODO: blink via registers → EXTI button → UART 9600 loopback → SysTick 1 ms →
4-task scheduler → ADXL345 readout → SPI loopback.

> [!question] Self-test
> 1. Explain **Toolchain + startup + linker (DAY11/12)** in your own words.
> 2. What goes wrong on an MCU when **Faults (DAY13)** is handled carelessly?
> 3. Give one embedded example of **GPIO + LED/switch (DAY6/7)**.
> 4. How would you test **UART (DAY14/15)** on the bench?
