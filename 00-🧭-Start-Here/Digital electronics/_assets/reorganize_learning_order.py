from pathlib import Path
import re
b=Path(r"/home/moon/Documents/IoT/Embedded/Notes/Embedded/00-🧭-Start-Here/Digital electronics")
items=[
("01 Fundamentals/Law/03 Ohms Law.md","01 Electrical Foundations/03 Ohms Law.md"),
("05 Components/04 Resistor.md","01 Electrical Foundations/04 Resistor.md"),
("05 Components/05 Capacitor.md","01 Electrical Foundations/05 Capacitor.md"),
("05 Components/06 Inductor.md","01 Electrical Foundations/06 Inductor.md"),
("05 Components/07 Semiconductor and Discrete Devices.md","01 Electrical Foundations/07 Semiconductor and Discrete Devices.md"),
("05 Components/16 Passive Components Quick Reference.md","01 Electrical Foundations/08 Passive Components Quick Reference.md"),
("05 Components/08 Diode.md","02 Semiconductor and Switching/09 Diode.md"),
("05 Components/09 Diode Types and Applications.md","02 Semiconductor and Switching/10 Diode Types and Applications.md"),
("05 Components/10 BJT Transistor.md","02 Semiconductor and Switching/11 BJT Transistor.md"),
("05 Components/11 MOSFET.md","02 Semiconductor and Switching/12 MOSFET.md"),
("05 Components/12 JFET.md","02 Semiconductor and Switching/13 JFET.md"),
("05 Components/13 Power Switching Devices.md","02 Semiconductor and Switching/14 Power Switching Devices.md"),
("05 Components/14 Optocouplers and Isolation.md","02 Semiconductor and Switching/15 Optocouplers and Isolation.md"),
("05 Components/15 Thyristors and TRIACs.md","02 Semiconductor and Switching/16 Thyristors and TRIACs.md"),
("01 Fundamentals/20 Digital Systems and Signals.md","03 Digital Foundations/17 Digital Systems and Signals.md"),
("01 Fundamentals/21 Number Systems and Binary Codes.md","03 Digital Foundations/18 Number Systems and Binary Codes.md"),
("01 Fundamentals/22 Code Converters.md","03 Digital Foundations/19 Code Converters.md"),
("02 Logic Design/23 Boolean Algebra and Logic Gates.md","03 Digital Foundations/20 Boolean Algebra and Logic Gates.md"),
("02 Logic Design/24 Logic Minimization.md","03 Digital Foundations/21 Logic Minimization.md"),
("02 Logic Design/25 Combinational Logic.md","04 Combinational Logic/22 Combinational Logic.md"),
("02 Logic Design/26 Multiplexers and Demultiplexers.md","04 Combinational Logic/23 Multiplexers and Demultiplexers.md"),
("02 Logic Design/27 Decoders and Encoders.md","04 Combinational Logic/24 Decoders and Encoders.md"),
("02 Logic Design/28 Comparators and Parity.md","04 Combinational Logic/25 Comparators and Parity.md"),
("02 Logic Design/29 Arithmetic Circuits.md","04 Combinational Logic/26 Arithmetic Circuits.md"),
("03 Sequential Logic/30 Sequential Circuits and State Machines.md","05 Sequential Logic/27 Sequential Circuits and State Machines.md"),
("03 Sequential Logic/31 Counters and Shift Registers.md","05 Sequential Logic/28 Counters and Shift Registers.md"),
("04 System Architecture/32 Logic Families and CPU Architecture.md","06 System Architecture/29 Logic Families and CPU Architecture.md"),
("04 System Architecture/33 Logic IC Families and Selection.md","06 System Architecture/30 Logic IC Families and Selection.md"),
("04 System Architecture/34 Converters Memory and PLDs.md","06 System Architecture/31 Converters Memory and PLDs.md"),
("04 System Architecture/35 ADC and DAC Fundamentals.md","06 System Architecture/32 ADC and DAC Fundamentals.md"),
("04 System Architecture/36 Memory Devices and Programmable Logic.md","06 System Architecture/33 Memory Devices and Programmable Logic.md"),
("05 Components/17 Switches Displays and Interface Devices.md","07 Hardware Interfaces/34 Switches Displays and Interface Devices.md"),
("05 Components/18 Clock, Timers and Oscillators.md","07 Hardware Interfaces/35 Clock, Timers and Oscillators.md"),
("05 Components/19 Power, Regulators and Protection.md","07 Hardware Interfaces/36 Power, Regulators and Protection.md")
]
for old,new in items:
    if not (b/old).is_file(): raise SystemExit("Missing source: "+old)
    if (b/new).exists(): raise SystemExit("Target already exists: "+new)
# Rewrite wikilinks throughout active markdown before moving files.
repls=[]
for old,new in items:
    oldstem=Path(old).stem; newstem=Path(new).stem
    repls.append((old[:-3],new[:-3],oldstem,newstem))
for f in [p for p in b.rglob("*.md") if not any(x.startswith(".audit-backup-") for x in p.parts) and "_assets" not in p.parts]:
    t=f.read_text(encoding="utf-8")
    for oldpath,newpath,oldstem,newstem in repls:
        t=t.replace(oldpath,newpath)
        t=t.replace("[["+oldstem+"|","[["+newstem+"|")
        t=t.replace("[["+oldstem+"]]","[["+newstem+"]]")
        t=t.replace("[["+oldstem+"#","[["+newstem+"#")
    f.write_text(t,encoding="utf-8")
# Move via temporary names so no accidental overwrite.
temps=[]
for i,(old,new) in enumerate(items):
    src=b/old; tmp=src.with_name("__move__"+str(i)+"__"+src.name)
    src.rename(tmp); temps.append((tmp,b/new))
for tmp,dst in temps:
    dst.parent.mkdir(parents=True,exist_ok=True); tmp.rename(dst)
# Remove now-empty legacy topic folders.
for name in ["01 Fundamentals/Law","01 Fundamentals","02 Logic Design","03 Sequential Logic","04 System Architecture","05 Components"]:
    p=b/name
    if p.exists():
        try: p.rmdir()
        except OSError: pass
print("Moved and renumbered",len(items),"topic notes into seven ordered learning folders.")
