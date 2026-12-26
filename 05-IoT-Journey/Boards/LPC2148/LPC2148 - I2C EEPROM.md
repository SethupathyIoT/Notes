---
title: "LPC2148 - I2C EEPROM"
type: project
tags: [embedded, lpc2148, i2c, eeprom, 24aa512, lcd]
board: "LPC2148"
source: "Embedded/LPC/I2C"
status: done
created: 2026-11-03
difficulty: intermediate
date: 2026-11-05
cssclasses: [lab-note, project-note]
---

# LPC2148 - I2C EEPROM

> [!abstract] Summary
> Source examples for LPC2148 I2C0 transfers to a 24AA512 EEPROM, including LCD output. They demonstrate polling the SI flag, but the excerpts have incomplete error handling and are not a validated driver.
> It teaches START, address, data and STOP, the I2C0 control bits, the SCL speed formula, and why each new slave needs a new START.

> [!warning] Example status
> The snippets below are transcribed from the project files named in each section. The original project trees are not included in this vault, so these excerpts have not been compiled or tested on an LPC2148 or in Proteus. Treat the examples and bug fixes as static source analysis; their polling loops also need timeouts and recovery paths for production use.

## Hardware and wiring

| Signal | Pin | Notes |
|---|---|---|
| SCL0 | P0.2 | `PINSEL0` bits 5:4 = 01 |
| SDA0 | P0.3 | `PINSEL0` bits 7:6 = 01 |
| Pull-up resistors | on SCL and SDA | I2C lines are only pulled low by the chips, so resistors pull them high |
| EEPROM | 24AA512 (Proteus part U2) | 64 KB, 2-byte memory address, write time 5 ms |
| LCD | P1.16-P1.25 | version 2 from [[LPC2148 - LCD]] |

The device address byte is `1010 A2 A1 A0 R/W`. "1010" is the 24xx EEPROM family code, A2-A0 are the address pins (all 0 here), and the last bit is 0 for write and 1 for read. So 0xA0 means "write" and 0xA1 means "read".

The Proteus part description says "100kHz/5ms write". The 24AA512 data sheet specifies up to 400 kHz at supported supply conditions, a 128-byte page buffer, and a maximum 5 ms page-write time. Use the simulator model's stated limit when simulating; check the exact device and supply voltage for physical hardware. Several I2C designs now load the read program (`read.hex` or `read.axf`), so check the program file of the chip before you run a simulation.

## I2C0 registers

| Bit | Name | Mask | Set it in `I2C0CONSET` | Clear it in `I2C0CONCLR` |
|---|---|---|---|---|
| 2 | AA (assert acknowledge) | 0x04 | answer ACK after a received byte | answer NACK (last byte) |
| 3 | SI (I2C interrupt flag) | 0x08 | (hardware sets it after each bus step) | start the next bus step |
| 4 | STO (stop) | 0x10 | send STOP (hardware clears it) | |
| 5 | STA (start) | 0x20 | send START or repeated START | stop asking for a START |
| 6 | I2EN (enable) | 0x40 | turn I2C0 on | turn I2C0 off |

The values in my code: 0x6C = 0x40 + 0x20 + 0x08 + 0x04 (clear I2EN, STA, SI and AA), 0x28 = STA + SI, 0x0C = SI + AA.

| `I2C0SCLH` | `I2C0SCLL` | SCL frequency, assuming PCLK = 60 MHz |
|---|---|---|
| 0x80 (128) | 0x80 (128) | 60 MHz / 256 = 234 kHz (my code) |
| 300 | 300 | 60 MHz / 600 = 100 kHz (standard mode) |

Formula: SCL frequency = PCLK / (SCLH + SCLL).

`I2C0STAT` holds a status code after each step. My code does not read it, but these are the codes it would see:

| Code | Meaning |
|---|---|
| 0x08 | START sent |
| 0x10 | repeated START sent |
| 0x18 | address + write sent, ACK received |
| 0x20 | address + write sent, NACK received |
| 0x28 | data byte sent, ACK received |
| 0x40 | address + read sent, ACK received |
| 0x50 | data byte received, ACK sent back |
| 0x58 | data byte received, NACK sent back |

```mermaid
sequenceDiagram
    participant M as LPC2148
    participant E as 24AA512
    Note over M,E: Write one byte to address 0x0000
    M->>E: START
    M->>E: 0xA0, address and write
    E-->>M: ACK
    M->>E: 0x00, memory address high byte
    E-->>M: ACK
    M->>E: 0x00, memory address low byte
    E-->>M: ACK
    M->>E: letter s
    E-->>M: ACK
    M->>E: STOP
    Note over E: internal write, up to 5 ms
    Note over M,E: Read one byte, current address read
    M->>E: START
    M->>E: 0xA1, address and read
    E-->>M: ACK
    E->>M: data byte
    M-->>E: NACK, no more bytes
    M->>E: STOP
```

## transmite 1 letter: write 's' to address 0x0000

`Embedded/LPC/I2C/transmite 1 letter/main.c` (`pll_init()`, `uf()`, `ms()` and the commented-out LCD code are not shown, commented-out code removed):

```c
// ... (lines 1-77 not shown)
int main(void)
{
    pll_init();
    PINSEL0=0X50;     //pinconfig
    I2C0CONCLR=0X6C;    //clr
    I2C0CONSET=0X40; //enable i2c
    I2C0SCLH=0X80;
    I2C0SCLL=0X80;
    I2C0CONSET=0X20;
    while((I2C0CONSET & 0X08)==0); //START
    I2C0DAT=0XA0;
    I2C0CONCLR=0X28;
    while((I2C0CONSET & 0X08 )==0);   //SLAVE ADDR
    I2C0DAT=0X00;
    I2C0CONCLR =0X08;
    while((I2C0CONSET & 0X08)==0); //HIGH BYTE
    I2C0DAT=0X00;
    I2C0CONCLR =0X08;
    while((I2C0CONSET & 0X08)==0); //LOW BYTE
// ... (lines 102-104 not shown)
       I2C0DAT='s';
    I2C0CONCLR =0X08;
    while((I2C0CONSET & 0X08)==0);
    I2C0CONSET=0x10;     //stop
    I2C0CONCLR=0X08;
    while(1);
}
```

**How it works**

1. `pll_init()` makes PCLK = 60 MHz.
2. `PINSEL0=0X50;` makes P0.2 = SCL0 and P0.3 = SDA0.
3. `I2C0CONCLR=0X6C;` clears AA, SI, STA and I2EN, so I2C0 starts from a clean state. `I2C0CONSET=0X40;` turns I2C0 on.
4. `I2C0SCLH` and `I2C0SCLL` = 0x80 give 234 kHz.
5. `I2C0CONSET=0X20;` asks for a START. `while((I2C0CONSET & 0X08)==0);` waits until SI (bit 3) is 1, which means the START is done.
6. `I2C0DAT=0XA0;` loads the address byte. `I2C0CONCLR=0X28;` clears STA and SI. Clearing SI tells the hardware to send the byte, and clearing STA stops it from sending another START.
7. Two `0X00` bytes send the memory address 0x0000 (high byte, then low byte).
8. `I2C0DAT='s';` sends the letter.
9. `I2C0CONSET=0x10;` and `I2C0CONCLR=0X08;` send STOP. Now the EEPROM writes 's' into address 0x0000.

Every step follows the same pattern: load `I2C0DAT`, clear SI, wait for SI.

## i2c recive 1 letter: read one byte to the LCD

`Embedded/LPC/I2C/i2c recive 1 letter/main.c` (`main()` only):

```c
// ... (lines 1-82 not shown)
int main()
{
   char str[2];
    pll_init();
    lcd_init();
    PINSEL0=0X50;     //pinconfig
    I2C0CONCLR=0X6C;    //clr
    I2C0CONSET=0X40; //enable i2c
    I2C0SCLH=0X80;
    I2C0SCLL=0X80;
    I2C0CONSET=0X20;
    while((I2C0CONSET & 0X08)==0); //START
    I2C0DAT=0XA1; //0 for write 1 for read
    I2C0CONCLR=0X08;
    while((I2C0CONSET & 0X08 )==0);   //SLAVE ADDR
    I2C0CONCLR=0X0C;
    while((I2C0CONSET & 0X08)==0); //ACK
    str[0] = I2C0DAT;
    str[1] = '\0';
    lcd_data(str);
    //while((I2C0CONSET & 0X08)==0);   //DATA
    I2C0CONSET=0x10;     //stop
    I2C0CONCLR=0X08;
    while(1);
}
```

**How it works**

1. `pll_init()`, `lcd_init()` and the same I2C0 setup as above.
2. START, then `I2C0DAT=0XA1;` (address + read). `I2C0CONCLR=0X08;` clears SI only.
3. `I2C0CONCLR=0X0C;` clears SI and AA. With AA = 0 the master receives one byte and answers NACK, which tells the EEPROM "this is the last byte".
4. `str[0] = I2C0DAT;` takes the byte, `str[1] = '\0';` ends the string, and `lcd_data(str);` shows it.
5. STOP, then `while(1);`.

No memory address is sent. This is a "current address read": the EEPROM returns the byte at its internal address counter.

## multi/transmite: write a string

`Embedded/LPC/I2C/multi/transmite/main.c` (`pll_init()`, `ms()` and the LCD functions are not shown, and `main()` does not use the LCD):

```c
// ... (lines 1-73 not shown)
void i2c_ini()
{
    PINSEL0=0X50;     //pinconfig
    I2C0CONCLR=0X6C;    //clr
    I2C0CONSET=0X40; //enable i2c
    I2C0SCLH=0X80;
    I2C0SCLL=0X80;
    I2C0CONSET=0X20;
    while((I2C0CONSET & 0X08)==0); //START
}
void i2c_write(char s[]){
    unsigned int i;
    I2C0DAT=0XA0;
    I2C0CONCLR=0X28;
    while((I2C0CONSET & 0X08 )==0);   //SLAVE ADDR
    I2C0DAT=0X00;
    I2C0CONCLR =0X08;
    while((I2C0CONSET & 0X08)==0); //HIGH BYTE
    I2C0DAT=0X00;
    I2C0CONCLR =0X08;
    while((I2C0CONSET & 0X08)==0); //LOW BYTE
    for(i = 0; s[i] != '\0'; i++)
    {
    I2C0DAT=s[i];
    ms(10);
    I2C0CONCLR =0X08;
    while((I2C0CONSET & 0X08)==0);}
}
void i2c_stop(){
    I2C0CONSET=0x10;     //stop
    I2C0CONCLR=0X08;
    while(1);
}
int main(void)
{
    pll_init();
    i2c_ini();
    i2c_write("sethu");
    i2c_stop();
}
```

**How it works**

1. `i2c_ini()` sets up I2C0 and sends START.
2. `i2c_write()` sends 0xA0, the address 0x0000, then each letter of the string. Before clearing SI for each letter it waits `ms(10)`.
3. `i2c_stop()` sends STOP and then stays in `while(1);`.

"sethu" goes to addresses 0x0000-0x0004 in one page write: the EEPROM keeps the bytes in a buffer and writes them all after STOP.

## multi/recive: read 5 bytes

`Embedded/LPC/I2C/multi/recive/main.c` (`pll_init()`, `ms()` and the other LCD functions are not shown):

```c
// ... (lines 1-64 not shown)
void lcd_data(char s)
{
   // unsigned int i;
   // for(i = 0; s[i] != '\0'; i++)
   // {
        lcd(s, 1);
    //}
}
void i2c_ini()
{
    PINSEL0=0X50;     //pinconfig
    I2C0CONCLR=0X6C;    //clr
    I2C0CONSET=0X40; //enable i2c
    I2C0SCLH=0X80;
    I2C0SCLL=0X80;
}
void i2c_read(){
    unsigned int i = 0;
    char r;
    for(i = 0;i<5; i++){
    I2C0CONSET=0X20;
    while((I2C0CONSET & 0X08)==0); //STARt
    I2C0DAT=0XA1; //0 for write 1 for read
    I2C0CONCLR=0X08;
    while((I2C0CONSET & 0X08 )==0);   //SLAVE ADDR
    I2C0CONCLR=0X0C;
    while((I2C0CONSET & 0X08)==0); //ACK
    r = I2C0DAT;
    I2C0CONCLR = 0x08;
    lcd_data(r);
    }
}
void i2c_stop(){
    I2C0CONSET=0x10;     //stop
    I2C0CONCLR=0X08;
}
int main(void)
{
    pll_init();
    i2c_ini();
    lcd_init();
    i2c_read();
    i2c_stop();
    while(1);
}
```

**How it works**

1. `i2c_ini()` only sets up I2C0. It sends no START.
2. `i2c_read()` loops 5 times: START (a repeated START after the first one), 0xA1, receive one byte with NACK, show it with `lcd_data(r)`.
3. Each loop is a separate current address read. The EEPROM's address counter goes up by one after each byte, so the five reads return five bytes in a row.
4. `i2c_stop()` sends STOP at the end.

## multi/Trand and Rec: write, then read (unfinished)

`Embedded/LPC/I2C/multi/Trand and Rec/main.c` (`i2c_read()` and `i2c_stop()` are the same as in `multi/recive`):

```c
// ... (lines 1-73 not shown)
void i2c_ini()
{
    PINSEL0=0X50;     //pinconfig
    I2C0CONCLR=0X6C;    //clr
    I2C0CONSET=0X40; //enable i2c
    I2C0SCLH=0X80;
    I2C0SCLL=0X80;
}
void i2c_write(char s[]){
    unsigned int i;
    I2C0DAT=0XA0;
    I2C0CONCLR=0X28;
    while((I2C0CONSET & 0X08 )==0);   //SLAVE ADDR
    I2C0DAT=0X00;
    I2C0CONCLR =0X08;
    while((I2C0CONSET & 0X08)==0); //HIGH BYTE
    I2C0DAT=0X00;
    I2C0CONCLR =0X08;
    while((I2C0CONSET & 0X08)==0); //LOW BYTE
    for(i = 0; s[i] != '\0'; i++)
    {
    I2C0DAT=s[i];
    ms(10);
    I2C0CONCLR =0X08;
    while((I2C0CONSET & 0X08)==0);}
}
// ... (lines 102-124 not shown)
int main(void)
{
    pll_init();
    i2c_ini();
    lcd_init();
    i2c_write("sethuuu");
    i2c_read();
    i2c_stop();
    while(1);
}
```

**How it works (the plan)**

1. `i2c_ini()` sets up I2C0 without a START.
2. `i2c_write("sethuuu")` should write 7 letters from address 0x0000.
3. `i2c_read()` should read 5 bytes back to the LCD.

This folder has only `main.c`, with no Keil project and no build output.

## multi/multi_slave: two writes (does not reach a second slave)

`Embedded/LPC/I2C/multi/multi_slave/main.c` (`pll_init()`, `ms()` and the LCD functions are not shown):

```c
// ... (lines 1-73 not shown)
void i2c_ini()
{
    PINSEL0=0X50;     //pinconfig
    I2C0CONCLR=0X6C;    //clr
    I2C0CONSET=0X40; //enable i2c
    I2C0SCLH=0X80;
    I2C0SCLL=0X80;
    I2C0CONSET=0X20;
    while((I2C0CONSET & 0X08)==0); //START
}
void i2c_slave(int add){
    I2C0DAT=add;
    I2C0CONCLR=0X28;
    while((I2C0CONSET & 0X08 )==0);   //SLAVE ADDR
}
void i2c_write(char s[]){
    unsigned int i;
    I2C0DAT=0X00;
    I2C0CONCLR =0X08;
    while((I2C0CONSET & 0X08)==0); //HIGH BYTE
    I2C0DAT=0X00;
    I2C0CONCLR =0X08;
    while((I2C0CONSET & 0X08)==0); //LOW BYTE
    for(i = 0; s[i] != '\0'; i++)
    {
    I2C0DAT=s[i];
    ms(10);
    I2C0CONCLR =0X08;
    while((I2C0CONSET & 0X08)==0);}
}
void i2c_stop(){
    I2C0CONSET=0x10;     //stop
    I2C0CONCLR=0X08;
    while(1);
}
int main(void)
{
    pll_init();
    i2c_ini();
    i2c_slave(0xA0);
    i2c_write("i am groot");
     i2c_slave(0xA0);
     i2c_write("i am sethu");
    i2c_stop();
}
```

**How it works (as written)**

1. `i2c_ini()` sets up I2C0 and sends START.
2. `i2c_slave(0xA0)` sends the address byte and clears STA and SI.
3. `i2c_write("i am groot")` sends the address 0x0000 and 10 letters.
4. The second `i2c_slave(0xA0)` comes with no new START, so 0xA0 goes out as a data byte.
5. `i2c_write("i am sethu")` sends 0x00, 0x00 and 10 more letters, also as data.
6. `i2c_stop()` sends STOP.

The result is one long write to the same chip: "i am groot", then 0xA0 0x00 0x00, then "i am sethu", 23 bytes from address 0x0000.

The folders `I2C/multi - copy/multi_slave` and `I2C/transmite 1 letter - copy` hold the same `main.c` as the originals, so I skip them.

## Issues found

> [!bug] No status checks
> The code never reads `I2C0STAT`, so it cannot see a NACK. If the EEPROM is missing or busy, the program goes on as if every byte arrived. Check the code after each step:
> ```c
> I2C0DAT=0XA0;
> I2C0CONCLR=0X28;
> while((I2C0CONSET & 0X08)==0);
> if(I2C0STAT != 0x18)          // 0x18 = address + write sent, ACK received
> {
>     I2C0CONSET=0x10;          // no ACK: send STOP and give up
>     I2C0CONCLR=0X08;
> }
> ```

> [!bug] The read code leaves STA set
> After the START, the read code loads 0xA1 and clears only SI (`I2C0CONCLR=0X08;`). STA remains set. NXP's LPC214x user manual states that when STA is still 1 in master mode after a byte has been transmitted or received, the controller sends a repeated START. The read sequence can therefore restart instead of receiving the data byte. Clear STA along with SI as the write code does:
> ```c
> I2C0DAT=0XA1;
> I2C0CONCLR=0X28;    // clear STA and SI
> ```
> This occurs in `i2c recive 1 letter`, `multi/recive` and `Trand and Rec`. See the [NXP LPC214x user manual, I2C control register](https://www.nxp.com/docs/en/user-guide/UM10139.pdf).

> [!bug] The read address is not set
> A current address read returns the byte at the EEPROM's internal counter, which depends on the last address it used. After `Trand and Rec` writes 7 letters from 0x0000, the counter points to 0x0007, so the read would start there, not at 's'. A "random read" sets the address first:
> ```c
> I2C0CONSET=0X20;                  // START
> while((I2C0CONSET & 0X08)==0);
> I2C0DAT=0XA0;                     // address + write
> I2C0CONCLR=0X28;
> while((I2C0CONSET & 0X08)==0);
> I2C0DAT=0X00;                     // memory address high byte
> I2C0CONCLR=0X08;
> while((I2C0CONSET & 0X08)==0);
> I2C0DAT=0X00;                     // memory address low byte
> I2C0CONCLR=0X08;
> while((I2C0CONSET & 0X08)==0);
> I2C0CONSET=0X20;                  // repeated START
> I2C0CONCLR=0X08;
> while((I2C0CONSET & 0X08)==0);
> I2C0DAT=0XA1;                     // address + read
> I2C0CONCLR=0X28;
> while((I2C0CONSET & 0X08)==0);
> ```
> To read several bytes after this, set AA (`I2C0CONSET=0X04;`) before clearing SI for every byte except the last, and clear AA for the last one. That is a "sequential read" with one START.

> [!bug] Trand and Rec: no START before the write (unfinished)
> `i2c_ini()` in this file sends no START, and `i2c_write()` starts with `I2C0DAT=0XA0;`. Without a START the bus never moves, SI never becomes 1, and the first wait loop runs forever. The write also ends without a STOP, and the EEPROM only starts writing after a STOP. Fixed start and end of `i2c_write()`:
> ```c
> I2C0CONSET=0X20;                  // START
> while((I2C0CONSET & 0X08)==0);
> /* ... address and data as before ... */
> I2C0CONSET=0x10;                  // STOP: the EEPROM starts its write
> I2C0CONCLR=0X08;
> ms(5);                            // 24AA512 write time
> ```

> [!bug] multi_slave: no new START, and the same address twice
> A device address is only seen as an address right after a START. The second `i2c_slave(0xA0)` goes out as data, and both calls use 0xA0 anyway. A second EEPROM needs its A0 pin tied high, so its address is 0xA2. `i2c_stop()` ends in `while(1);`, so the STOP between the two writes is written inline:
> ```c
> i2c_ini();                        // START
> i2c_slave(0xA0);                  // first EEPROM, A0 pin = 0
> i2c_write("i am groot");
> I2C0CONSET=0x10;                  // STOP
> I2C0CONCLR=0X08;
> I2C0CONSET=0X20;                  // new START
> while((I2C0CONSET & 0X08)==0);
> i2c_slave(0xA2);                  // second EEPROM, A0 pin = 1
> i2c_write("i am sethu");
> i2c_stop();
> ```

> [!bug] SCL runs at 234 kHz
> Assuming PCLK = 60 MHz, SCLH = SCLL = 0x80 gives about 234 kHz. That exceeds the simulator model's stated 100 kHz limit, so use standard mode for this simulation:
> ```c
> I2C0SCLH=300;     // 60 MHz / (300 + 300) = 100 kHz
> I2C0SCLL=300;
> ```

> [!tip] ms(10) before each byte is not needed
> In `i2c_write()`, the EEPROM collects the bytes in its page buffer and writes them after STOP. The wait that matters is the write time after STOP (up to 5 ms), before the next access to the same chip.

## What I learned

- I learned the I2C steps: START, address with the R/W bit, data bytes with ACK, and STOP.
- I learned the LPC2148 I2C pattern: load `I2C0DAT`, clear SI, wait for SI.
- I learned that a 24AA512 needs a 2-byte memory address after the device address.
- I learned that the EEPROM writes only after STOP, so a read must wait for the write time.
- I learned that every new device address needs a new START.
- I learned that `I2C0STAT` tells me what happened on the bus, and I should check it.

## References

- NXP, [LPC214x User Manual (UM10139)](https://www.nxp.com/docs/en/user-guide/UM10139.pdf) — pin functions, I2C control/status registers, and START/repeated-START behavior.
- Microchip, [24AA512/24LC512/24FC512 data sheet](https://ww1.microchip.com/downloads/en/DeviceDoc/24AA512-24LC512-24FC512-512K-Bit-I2C-Serial-EEPROM-20001754Q.pdf) — addressing, clock limits, page size, and write-cycle timing.

## Same idea on other boards

- [[PIC - I2C EEPROM]]
- [[STM32 - I2C (EEPROM and LCD)]]
- [[Pico - UART, I2C LCD and Wi-Fi]]

## Key Takeaways

- The LPC2148 controller signals transfer progress through SI and the status register; check the status after each bus step.
- Clear STA after START handling so it does not issue another START during the transfer.
- A 24AA512 write uses a two-byte memory address, buffers up to 128 bytes per page, and begins its internal write cycle after STOP.
- A current-address read uses the EEPROM's existing address counter; use a random read when a specific address is required.
- Confirm the clock limit for the exact EEPROM model, supply voltage, and simulator configuration.

> [!question] Self-test
> 1. Explain **transmite 1 letter: write 's' to address 0x0000** in your own words.
> 2. What goes wrong on an MCU when **i2c recive 1 letter: read one byte to the LCD** is handled carelessly?
> 3. Give one embedded example of **multi/transmite: write a string**.
> 4. How would you test **multi/recive: read 5 bytes** on the bench?

## Related

- [[LPC2148 - Overview]], [[LPC2148 - LCD]], [[LPC2148 - SPI EEPROM]]
- [[I2C]], [[Flash, SRAM and EEPROM]], [[State Machines in Firmware]]
- [[Writing a Peripheral Driver]], [[Interrupts and ISRs]], [[Bitwise Operations]], [[Strings in C]]
