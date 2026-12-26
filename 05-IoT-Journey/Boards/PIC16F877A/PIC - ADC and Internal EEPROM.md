---
title: "PIC - ADC and Internal EEPROM"
type: project
tags: [embedded, pic, pic16f877a, adc, adcon0, adcon1, eeprom, eeadr, eecon1, wren, rd, potentiometer]
board: "PIC16F877A"
source: "Embedded/PIC/ADC, Embedded/PIC/EEPROM"
status: done
created: 2026-11-03
difficulty: intermediate
date: 2026-11-05
cssclasses: [lab-note, project-note]
---

# PIC - ADC and Internal EEPROM

> [!abstract] Summary
> Two peripherals live inside the chip, so no extra wires are needed: the 10-bit ADC, read from a potentiometer and printed on an LCD, and the 256 bytes of data EEPROM, written with a string and read back one character at a time.
> Each program leaves out one setup step, and both mistakes are easy to hide in a simulation.

## Hardware and wiring

![[Attachments/pic16f877a_pinout.png]]

| Project                  | What is outside the PIC                | Pins inside the code                         |
| :----------------------- | :------------------------------------- | :------------------------------------------- |
| `ADC/task1 pot with lcd` | a 10 k pot across 5 V, wiper to RA0    | AN0 = RA0, PORTC = LCD data, RB0/RB1 = RS/EN |
| `EEPROM/task1 syntex`    | nothing                                | writes `'S'` to address 0x00                 |
| `EEPROM/task 2 write`    | nothing                                | writes `"sethupathy"` to 0x00-0x09           |
| `EEPROM/task3 READ`      | an LCD, same wiring as the ADC project | reads 0x00 to 0x0A and prints                |

**How the ADC works**, in plain words:

1. `ADCON0` picks the channel, turns the ADC on, and holds the start bit. `ADCON1` picks the clock and sets which pins are analogue.
2. The chip has **8** analogue inputs, AN0 to AN7. The 40-pin part has all 8 on pins.
3. The result is **10 bits**, a number from 0 to 1023. With a 5 V reference, one step is `5 / 1024 = 4.88 mV`.
4. `GO/DONE` is `ADCON0 bit 2`. Writing 1 starts a conversion. Hardware clears it back to 0 when the result is ready.
5. The result lands in **two** 8-bit registers, `ADRESH` (high) and `ADRESL` (low). Ten bits do not fit in one byte.

## `ADC/task1 pot with lcd/adc.c` - pot to LCD

`Embedded/PIC/ADC/task1 pot with lcd/adc.c`

```c
#include<pic.h>
#include<stdio.h>
#define _XTAL_FREQ 20000000
__CONFIG(0X3F3A);
#define RS RB0
#define EN RB1
void lcd(char a,int b);
void main()
{
    int low,high;
    int ans, i;
    char a[20];
    TRISB=0X00;
    TRISC=0X00;

    while(1)
    {
     ADCON0=0b10000001; /* Fosc/32, AN0, ADC on: TAD = 1.6 us at 20 MHz */
    ADCON1=0b10000000;
      __delay_us(20); /* example acquisition time for a low-impedance source */
      ADCON0 |= 0x04;       /* GO/DONE is bit 2 on PIC16F877A */
      while(ADCON0 & 0x04) { }
    low=ADRESL;
    high=ADRESH;
    ans=low| (high<<8);
    sprintf(a,"%d",ans);
lcd(0x0e,0);
    for(i=0;a[i];i++)
    {

        lcd(0x80+i,0);
        lcd(a[i],1);
    }

}
}
void lcd(char a,int b)
{
    PORTC=a;
    RS=b;
    EN=1;
    __delay_ms(15);
    EN=0;
    __delay_ms(15);

}
```

**The bits**

| Register | Value | Bits set | Meaning |
|---|---|---|---|
| `ADCON0` | `0b10000001` | 7, 0 | `ADON = 1`: ADC powered up. `CHS2:CHS0 = 000`: AN0. `ADCS1:ADCS0 = 10`: `Fosc/32`; at 20 MHz this gives `TAD = 1.6 µs`. |
| `ADCON1` | `0b10000000` | 7 | `ADFM = 1`: result right justified. `ADCS2 = 0` combines with `ADCS1:ADCS0 = 10` in `ADCON0` to select `Fosc/32`. `PCFG3:PCFG0 = 0000`: all 8 analogue pins analogue |

**How it works**

1. `ADCON0 = 0b10000001` selects `Fosc/32`, turns the ADC on, and selects AN0. At 20 MHz this gives the minimum specified `TAD` of 1.6 µs.
2. `ADCON1 = 0b10000000` sets the result format and the pin map.
3. Allow acquisition time for the analog source and sample capacitor before setting `GO/DONE`; the 20 µs delay shown is an example for a low-impedance source, not a universal value.
4. Setting bit 2 of `ADCON0` starts a conversion. Hardware clears it when the result is ready.
5. With `ADFM = 1`, combine the right-justified result as `((uint16_t)ADRESH << 8) | ADRESL`; the value is 0–1023.
6. `sprintf` turns `ans` into decimal text. The loop prints each character at `0x80 + i`, line 1.

**The scale**

| Pot position | AN0 voltage | Expected `ans` |
|---|---|---|
| fully anti-clockwise | 0 V | 0 |
| about 1/4 | 1.25 V | approximately 256 |
| about 1/2 | 2.5 V | approximately 512 |
| about 3/4 | 3.75 V | approximately 768 |
| fully clockwise | 5 V | 1023 |

> [!note] Register bit names depend on the compiler header
> The device data sheet defines the GO/DONE control as bit 2 of `ADCON0`. Toolchains use different C names for that bit, so use the symbol supplied by the selected PIC16F877A header, or use the data-sheet bit mask shown in the code. The mask is specific to this device.

> [!warning] `ADFM` decides where the bits sit
> `ADCON1 = 0b10000000` sets `ADFM = 1`, right justified. If `ADFM` is cleared, decode the left-justified fields differently: `((uint16_t)ADRESH << 2) | (ADRESL >> 6)`. Concatenating `ADRESH` and `ADRESL` as though the result were right justified produces `result << 6` (512 becomes 32768), not the 10-bit sample.

> [!warning] `sprintf` is large
> `sprintf` pulls in the printf engine: roughly 1-2 kB of program memory and a few bytes of extra image on top of the format string. The 877A has 8192 words, so it fits here. On a smaller part (PIC16F628, 2 k word), this one line is most of the program.

## `EEPROM/task1 syntex/program/task1.c` - one byte, wrong order

`Embedded/PIC/EEPROM/task1 syntex/program/task1.c`

```c
    EEADR=0X00;                  // ADDRESS BIT
    EEDATA= 'S';                  // DATA
    EEPGD=0;                     // PROGRAM MEMORY 1; 0 DATA MEM
    WREN=1;                       // WRITE ENABLE
    WR=1;                         // WRITE
    EECON2=0X55;             //PUSH
    EECON2=0XAA;            //PUSH
    while(WR==1);           //WRITE ENABLE IF IS COMPLECTED IS END
        WREN=0;                // STOP WRITE CYCLE
```

**What the datasheet asks for**, in this order:

1. `EEPGD = 0`: point at the data EEPROM.
2. `EEADR` and `EEDATA`: the address and the byte.
3. `WREN = 1`: unlock writes.
4. `EECON2 = 0x55; EECON2 = 0xAA;` with interrupts off.
5. `WR = 1`: this starts the write.
6. Wait until `WR` clears (hardware does it after about 4 ms).
7. `WREN = 0`: lock again.

> [!bug] `WR = 1` before the two magic writes
> In this file `WR = 1` comes one line after `WREN = 1`:
> ```c
> WREN=1;    WR=1;    EECON2=0x55;    EECON2=0xAA;
> ```
> The datasheet says the two writes to `EECON2` come **first**, and `WR` starts the cycle.
> The same order is in `EEPROM/task 2 write/program/full.c`. `EEPROM/Untitled.c` is empty.
> The unlock sequence must immediately precede setting `WR`. Since this source sets `WR` before writing the key, it does not follow the required sequence and must not be expected to write the byte. The later `EECON2` writes do not start the cycle; the correct order is `WREN = 1; EECON2 = 0x55; EECON2 = 0xAA; WR = 1;`.

> [!bug] Interrupts are never turned off around the pair
> Keep the unlock writes and `WR = 1` in the protected sequence, following the PIC16F877A data-sheet procedure. If interrupts are enabled, disable them for the sequence and restore the prior interrupt state afterward. This source has interrupts disabled, but its ordering is still wrong.
> ```c
> unsigned char gie_was_enabled = GIE;
> GIE = 0;
> EECON2 = 0x55;
> EECON2 = 0xAA;
> WR = 1;
> if (gie_was_enabled) GIE = 1;
> ```

> [!tip] `while(WR==1);` is faster read as `while(WR);`
> When the write finishes, hardware clears `WR`. Both wait for the same thing. `while(WR);` is the usual form and shows the intent.

## `EEPROM/task 2 write/program/full.c` - a string into the data EEPROM

`Embedded/PIC/EEPROM/task 2 write/program/full.c`

The loop walks `"sethupathy"` and writes one character per `EEDATA`:

```c
        int i=0;
        char a[]={"sethupathy"};
        for(i=0;a[i]!='\0';i++)
        {
        EEADR=0X00+i;
        EEDATA= a[i];
        ...
        while(WR==1);
            WREN=0;
        }
```

**How it works**

1. `EEADR = 0x00 + i` puts the ten characters at 0x00-0x09 and the terminator at 0x0A. The terminator is not written, so address 0x0A keeps its old value.
2. The loop misses the same `EECON2` order.
3. `while (WR == 1);` after the write and before the next `EEADR` is the right place for the wait. The byte is safe to read back as soon as `WR` is 0.

## `EEPROM/task3 READ/read.c` - the read back

`Embedded/PIC/EEPROM/task3 READ/read.c`

```c
    for(i=0;i<=10;i++)
    {
    EEADR=0X00+i;
    EEPGD=0;
    RD=1;
    unsigned char V=EEDATA;
    __delay_ms(10);

    lcd(0X0C,0);
    lcd(0x80+i,0);
    lcd(V,1);
    }
```

> [!bug] `lcd(0x0C, 0)` runs inside the loop
> `0x0C` is display on, cursor off, blink off. It does not clear. It sets the display mode once, and the mode does not change. Eleven sends of the same command keep the screen working and waste bus time.

> [!warning] `RD = 1` is read, and `EEDATA` arrives one cycle later
> The datasheet says: write the address to `EEADR`, clear `EEPGD`, set `RD`. The data appears in `EEDATA` on the **next** instruction cycle. The next line reads `EEDATA` straight away, which trusts that no other code runs in between. With no interrupt enabled it works, because the next instruction really is the read. The safe form is `RD = 1;`, then any statement that does not touch an EEPROM register, then `V = EEDATA;`.

> [!warning] The mode command is sent once per character
> `lcd(0x0C, 0)` sits inside the `for` loop, so it runs eleven times. The clear command is `0x01`, and it is not used here, so the old text is not erased: `"sethupathy"` written over a shorter old string leaves the old tail visible.

> [!tip] The 2 ms LCD delay is generous, and that is fine
> `lcd()` has 2 ms high and 2 ms low. On the HD44780, a character write needs 40 us for most commands, and `1.08 ms` for the home and clear commands. The 2 ms covers both, with a large margin, and that is all the delay has to do.

## What the EEPROM write must do (clean version)

<!-- own -->
```c
void EEPROM_write(unsigned char addr, unsigned char val)
{
    while (WR);              /* never start while a write runs */
    EEADR = addr;
    EEDATA = val;
    EEPGD = 0;
    WREN = 1;
    GIE = 0;
    EECON2 = 0x55;
    EECON2 = 0xAA;
    WR = 1;
    GIE = 1;
    WREN = 0;
    while (WR);              /* about 4 ms later */
}

unsigned char EEPROM_read(unsigned char addr)
{
    EEADR = addr;
    EEPGD = 0;
    RD = 1;
    return EEDATA;
}
```

The whole chip survives about three decades of writing this way. The Flash survives about ten thousand erases, and a write that waits is 4 ms of idle time in a program that has other work to do.

## What I learned

- I learned that `ADCON1` does two jobs: the format and the pin map.
- I learned that right justified means the low byte is in `ADRESL`, and left justified means it is in `ADRESL` too, with bit 1 in the top. The word names the place of the **high** bits.
- I learned that an analogue pin is the `ANx` name, not the `RAx` name, and the pin can be either.
- I learned that `EECON2` is the two-key door: `0x55` then `0xAA` then, in a separate instruction, `WR = 1`.
- I learned that `WREN` is not cleared by hardware and must be cleared by the program.
- I learned that `RD` needs a cycle before `EEDATA` is ready.
- I learned to think about the interrupt before the pair of magic writes.

## Same idea on other boards

- [[8051 - Overview]]
- [[LPC2148 - I2C EEPROM]]
- [[Pico - ADC and DHT11]]

## Key Takeaways

- Each program leaves out one setup step, and both mistakes are easy to hide in a simulation.

> [!question] Self-test
> 1. Explain **`EEPROM/task 2 write/program/full.c` - a string into the data EEPROM** in your own words.
> 2. What goes wrong on an MCU when **`EEPROM/task3 READ/read.c` - the read back** is handled carelessly?
> 3. Give one embedded example of **What the EEPROM write must do (clean version)**.
> 4. How would you test **What I learned** on the bench?

## Related

- [[ADC and DAC]]
- [[PIC - Overview]], [[PIC - I2C EEPROM]]
- [[0.Embedded C Index]], [[00 - IoT Journey Index]], [[Same Task on Every Board]]
