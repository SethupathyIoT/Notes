---
title: "02 Embedded C on 8051"
type: reference
tags: [embedded, c-programming, 8051, book-notes]
status: done
created: 2026-11-03
difficulty: beginner
date: 2026-11-05
cssclasses: [lab-note]
---

# [[Embedded C]] on 8051 (Pont v1.4a) — In Depth

Tags: #embedded-systems #embedded-c #8051 #study-notes
Source: From Book - Embedded C — Seminars 1–10. Full 9603-line read 2026-09-12.
Book: Pont, Addison-Wesley 2002 (ISBN 0-201-79523X); course slides 2002–2013.
Target: 8051 family (Standard/Small), Keil C51, 12 MHz unless noted.
AUDIT CORRECTIONS applied: traffic 20/5/30/5 s; SCON init 0x42 in book lib;
intruder = keypad + window/door sensors (not PIR); crystal caps 30 pF.

## Sem1 — Super-loop + ports (book-derived)
- `void main{ X_Init(); while(1){ X(); } }` — no OS to return to.
- Strengths: simple, efficient, portable. Weaknesses: no precise timing, full
  power always → scheduler (Sem6) answers both.
- SFRs: P0 0x80, P1 0x90, P2 0xA0, P3 0xB0. Port law: write 1 before reading
  (`P1=0xFF; b=P1;`). Bit access: `sbit LED = P1^5;` with ON/OFF defines so
  logic flips in one place. Quasi-bidirectional: last-write-1 required.
- Software delay (`for x..65535`) works anywhere but drifts with clock, chip,
  optimisation → measure with performance analyzer; hardware timers replace it.
- Example: byte mirror P1→P2; central-heating controller structure.

## Sem2 — Hardware foundations (book-derived)
- Oscillator = heartbeat: dead clock = dead system; irregular = wrong timing.
  8051 needs crystal + 2× 30 pF on XTL1/XTL2 (Pierce variant on-chip).
  Machine cycle = 12 osc periods (later variants 6/1). Crystal ±10–100 ppm
  (~5–50 min/year); resonator ±5000 ppm (unsuited to async serial); TCXO ±0.1.
- Reset: RC (10k + 10u to RST) is minimal; DS1812-class supervisor is robust
  (brown-out, watchdog). Ports reset to 0xFF.
- Loads: 8051 sinks better than sources; buffer (74HC04) three LEDs example;
  7-seg single digit via port pair. P0 is open-drain → external pull-up.

## Sem3 — Switches (book-derived)
- Internal pull-ups on P1–P3: open switch reads 1, pressed-to-GND reads 0.
  Without pull-up, released reads 0 too — the classic floating bug. P0 needs
  external 10 k.
- Bounce: every press/release chatters; symptom `A` → `AAAAA`, counters
  runaway. Fix: read 0 → wait 20–30 ms → re-read → (counting variant) wait for
  release. Goat sensor = same circuit, measures escapes: time-based read fails,
  edge-based `while(pin==0);` + increment works.
- Library shape: SWITCH_Init (pin=1), SWITCH_Get_Input(DEBOUNCE) returning
  bit, DISPLAY + DELAY_LOOP_Wait (~1 ms per unit at 12 MHz, y≤120 inner).

## Sem4 — Structure: O-O C, Main.H, Port.H (book-derived)
- File = class: public .H (prototypes, no state), private static .C state.
- Main.H per project: MCU header, OSC_FREQ (12000000UL), OSC_PER_INST (12/6/4/1),
  tByte/tWord/tLong (unsigned only — 8051 signed costs code/size), ISR numbers
  (T0=1, T1=3, T2=5). Port.H: every pin in one place (P3.0/3.1 fenced for
  RS-232; `sbit LED_pin = P1^5;`). Refactor proof: HELLO2 + goat counter split
  into Main/Port/Delay/LED/Display modules with identical behaviour.

## Sem5 — Hardware delays + timeouts (book-derived)
- TCON: TF1 TR1 TF0 TR0 IE1 IT1 IE0 IT0. TMOD: GATE C/T M1 M0 per timer;
  mode 1 = 16-bit manual, mode 2 = 8-bit auto-reload. THx/TLx hold preload.
- 50 ms @12 MHz: 50000 ticks → 65536−50000 = 15536 = 0x3CB0 → TH0 0x3C TL0 0xB0,
  `TMOD&=0xF0; TMOD|=0x01; ET0=0; TF0=0; TR0=1; while(!TF0); TR0=0;`
- Portable: PRELOAD01 = 65536 − OSC_FREQ/(OSC_PER_INST×1020); TimeoutH.H gives
  T_50micros … T_50ms from OSC_FREQ/OSC_PER_INST.
- Loop timeout: `while(((ADCON&ADCI)==0) && (++Timeout_loop!=0));`
  (TimeoutL.H 1 ms/10 ms/500 ms/10 s seeds, tune per build). Hardware timeout:
  run T0 alongside the wait, exit on TF0. Reliable switch = debounce via
  DELAY_T0_Wait + 10 s release timeout returning NOT_PRESSED on expiry.

## Sem6 — sEOS (book-derived, DEEP)
- Core: Timer 2 auto-reload (TH2/TL2 + RCAP2H/RCAP2L; FC18 = 1 ms @12 MHz),
  ISR `sEOS_ISR() interrupt 5`, manual `TF2=0`, tasks called from ISR,
  main sleeps (`PCON|=0x01`, wakes on tick). 89S53: 11 mA → 2 mA idle.
- Tick math: Inc = TICK_MS×(OSC_FREQ/1000)/OSC_PER_INST; Reload_16 = 65536−Inc;
  split to bytes. 12 MHz: 1–60 ms precise; 11.0592 MHz: narrow exact range —
  verify by exposing reloads on P2/P3 in simulator.
- Task = periodic function; cooperative (no preemption) — tasks must be short.
  Milk pasteurization: pulse-count falling-edge shift register (5×30 ms
  samples), 45-call average, threshold alarm, bargraph display.
- sEOS becomes part of the app, not a separate layer — portable, tiny load.

## Sem7 — State machines (book-derived, code values)
- Timed (time only): traffic `enum {RED, RED_AND_AMBER, GREEN, AMBER}`,
  durations 20/5/30/5 s, `Time_in_state` + switch in 50 ms-tick update;
  dinosaur SLEEPING 255 / WAKING 60 / GROWLING 40 / ATTACKING 120 with per-state
  functions. Input/timed (time + inputs): washer INIT→START→FILL_DRUM→
  HEAT_WATER→WASH_01→WASH_02 + ERROR, 10 programs via Detergent/Hot_Water
  tables, MAX_FILL/MAX_HEAT timeouts, door/sensor reads. States named for
  observable physics; switch statement lives in the tick update.

## Sem8 — RS-232 (book-derived, DEEP)
- Standard: TIA-232-F (1960s RS-232, ITU V.28), ≤115/330 kbaud, 15 m+ (30 m
  modern transceivers), peer-to-peer, no HW error check (unlike CAN).
- Frame: Start(0) + 8 data LSB-first + Stop; UART handles it. Async: matched
  clocks re-synced per Start; 9600 = safe default from 75…330000 set.
- Levels: receiver thresholds +3/−3 V inverted, max ±15 V → Max232/233
  required (Max233 + 1 µF caps example); MCU TTL must never touch line.
  Ceramic resonators unfit for async — use crystal.
- 8051 init (book lib): `PCON&=0x7F; SCON=0x42; TMOD|=0x20;` TH1 from portable
  formula `256−(((OSC_FREQ/100)×3125)/(BAUD×OSC_PER_INST×1000))` (=0xFD @9600
  11.0592 MHz); T1 auto-reload, `TI=1` kick, polled `PC_LINK_O_Update()` every
  5 ms tick with `while(++Timeout1 && TI==0)` guards; `\n` expands to CR.
  printf() discouraged: blocking + timeout-less.
- Apps: elapsed clock (Hou/Min/Sec + CHAR_MAP, colon blink, 5 ms tick ÷200 =
  1 s), P1/P2 menu (`a/b/?`) via buffered IO lib (127 = empty).

## Sem9/10 — Capstones (book-derived)
- Intruder: states DISARMED→ARMING(60 s)→ARMED→DISARMING(60 s)→INTRUDER;
  password `1234` via 8-key (0–7) keypad with debounce + no-autorepeat buffer;
  window/door sensors; toggling sounder; RS-232 trace; 5 ms tick, intruder
  decimated to 50 ms. Port.H: KEYPAD P2, sensor P1.0, sounder P1.7.
- Robot (Mr Line, AT89C2051/4051, 2×DC motors, IR line sensors): average motor
  voltage depends on PWM duty cycle and the applied load voltage; software PWM
  (`PWM_position < PWM_G → ON`) from an sEOS tick. The full code was discussed
  in the lecture; the book page reference was not captured.

## Flashcards (verified)
Machine cycle 12 MHz = 1 µs. sbit form `sbit X = P1^0;`. Read needs prior 1.
Bounce 5–20 ms, debounce 20–30 ms. TCON TF1 TR1 TF0 TR0 IE1 IT1 IE0 IT0.
TMOD 01 = 16-bit. 50 ms = 0x3CB0. 11.0592 MHz → TH1 0xFD @9600. SCON 0x42 =
mode-1 TX-only TI-preset. sEOS tick 60/5/50 ms per app; TF2 cleared by hand.
RS-232 ±15 V max, ±3 V thresholds inverted. Traffic 20/5/30/5. Intruder 5
states, 1234, 60 s.

> [!question] Self-test
> 1. Explain **Sem5 — Hardware delays + timeouts (book-derived)** in your own words.
> 2. What goes wrong on an MCU when **Sem6 — sEOS (book-derived, DEEP)** is handled carelessly?
> 3. Give one embedded example of **Sem7 — State machines (book-derived, code values)**.
> 4. How would you test **Sem8 — RS-232 (book-derived, DEEP)** on the bench?
