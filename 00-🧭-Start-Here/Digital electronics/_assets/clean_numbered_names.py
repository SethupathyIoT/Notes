from pathlib import Path
import re
base=Path(r"/home/moon/Documents/IoT/Embedded/Notes/Embedded/00-🧭-Start-Here/Digital electronics")
rows=[
("00 Digital Electronics Index.md","00 Digital Electronics Index.md"),
("01 00 Digital Electronics Study Order.md","01 Digital Electronics Study Order.md"),
("02 Course Syllabus.md","02 Course Syllabus.md"),
("01 Fundamentals/Law/03 Ohms Law.md","01 Fundamentals/Law/03 Ohms Law.md"),
("05 Components/04 01.Resistor.md","05 Components/04 Resistor.md"),
("05 Components/05 02.Capacitor.md","05 Components/05 Capacitor.md"),
("05 Components/06 03.Inductors.md","05 Components/06 Inductor.md"),
("05 Components/07 04.Semiconductor and Discrete Devices.md","05 Components/07 Semiconductor and Discrete Devices.md"),
("05 Components/08 Diode.md","05 Components/08 Diode.md"),
("05 Components/09 Diode Types and Applications.md","05 Components/09 Diode Types and Applications.md"),
("05 Components/10 BJT Transistor.md","05 Components/10 BJT Transistor.md"),
("05 Components/11 MOSFET.md","05 Components/11 MOSFET.md"),
("05 Components/12 JFET.md","05 Components/12 JFET.md"),
("05 Components/13 Power Switching Devices.md","05 Components/13 Power Switching Devices.md"),
("05 Components/14 Optocouplers and Isolation.md","05 Components/14 Optocouplers and Isolation.md"),
("05 Components/15 Thyristors and TRIACs.md","05 Components/15 Thyristors and TRIACs.md"),
("05 Components/16 Passive Components Quick Reference.md","05 Components/16 Passive Components Quick Reference.md"),
("05 Components/17 Power, Regulators and Protection.md","05 Components/17 Power, Regulators and Protection.md"),
("05 Components/18 Switches Displays and Interface Devices.md","05 Components/18 Switches Displays and Interface Devices.md"),
("05 Components/19 Clock, Timers and Oscillators.md","05 Components/19 Clock, Timers and Oscillators.md"),
("01 Fundamentals/20 Digital Systems and Signals.md","01 Fundamentals/20 Digital Systems and Signals.md"),
("01 Fundamentals/21 Number Systems and Binary Codes.md","01 Fundamentals/21 Number Systems and Binary Codes.md"),
("01 Fundamentals/22 Code Converters.md","01 Fundamentals/22 Code Converters.md"),
("02 Logic Design/23 Boolean Algebra and Logic Gates.md","02 Logic Design/23 Boolean Algebra and Logic Gates.md"),
("02 Logic Design/24 Logic Minimization.md","02 Logic Design/24 Logic Minimization.md"),
("02 Logic Design/25 Combinational Logic.md","02 Logic Design/25 Combinational Logic.md"),
("02 Logic Design/26 Multiplexers and Demultiplexers.md","02 Logic Design/26 Multiplexers and Demultiplexers.md"),
("02 Logic Design/27 Decoders and Encoders.md","02 Logic Design/27 Decoders and Encoders.md"),
("02 Logic Design/28 Comparators and Parity.md","02 Logic Design/28 Comparators and Parity.md"),
("02 Logic Design/29 Arithmetic Circuits.md","02 Logic Design/29 Arithmetic Circuits.md"),
("03 Sequential Logic/30 Sequential Circuits and State Machines.md","03 Sequential Logic/30 Sequential Circuits and State Machines.md"),
("03 Sequential Logic/31 Counters and Shift Registers.md","03 Sequential Logic/31 Counters and Shift Registers.md"),
("04 System Architecture/32 Logic Families and CPU Architecture.md","04 System Architecture/32 Logic Families and CPU Architecture.md"),
("04 System Architecture/33 Logic IC Families and Selection.md","04 System Architecture/33 Logic IC Families and Selection.md"),
("04 System Architecture/34 Converters Memory and PLDs.md","04 System Architecture/34 Converters Memory and PLDs.md"),
("04 System Architecture/35 ADC and DAC Fundamentals.md","04 System Architecture/35 ADC and DAC Fundamentals.md"),
("04 System Architecture/36 Memory Devices and Programmable Logic.md","04 System Architecture/36 Memory Devices and Programmable Logic.md"),
]
mp={a:b for a,b in rows}
for a,b in rows:
    if not (base/a).is_file(): raise SystemExit("Missing "+a)
# Replace references, including links without .md suffix.
for f in [p for p in base.rglob("*.md") if ".audit-backup-" not in p.parts and "_assets" not in p.parts]+list(base.glob("*.canvas")):
    try: t=f.read_text(encoding="utf-8")
    except: continue
    for a,b in rows:
        old=Path(a).stem; new=Path(b).stem
        t=t.replace(a,b).replace(old+".md",new+".md")
        t=re.sub(r'(?<![\w/])'+re.escape(old)+r'(?=(?:#[^|\]]*)?(?:\|[^\]]*)?\]\])',new,t)
    f.write_text(t,encoding="utf-8")
temps={}
for a,b in rows:
    src=base/a
    if a==b: continue
    tmp=src.with_name("__cleaning__"+src.name); src.rename(tmp); temps[a]=tmp
for a,b in rows:
    if a==b: continue
    temps[a].rename(base/b)
print("CLEANED",sum(a!=b for a,b in rows),"filenames")
