from pathlib import Path
import re
base=Path(r"/home/moon/Documents/IoT/Embedded/Notes/Embedded/00-🧭-Start-Here/Digital electronics")
# Original note stem -> current numbered stem
m={
"Digital Electronics Index":"00 Digital Electronics Index",
"00 Digital Electronics Study Order":"01 Digital Electronics Study Order",
"Course Syllabus":"02 Course Syllabus",
"Ohms Law":"03 Ohms Law",
"01.Resistor":"04 Resistor","02.Capacitor":"05 Capacitor","03.Inductors":"06 Inductor",
"04.Semiconductor and Discrete Devices":"07 Semiconductor and Discrete Devices",
"Diode":"08 Diode","Diode Types and Applications":"09 Diode Types and Applications",
"BJT Transistor":"10 BJT Transistor","MOSFET":"11 MOSFET","JFET":"12 JFET",
"Power Switching Devices":"13 Power Switching Devices","Optocouplers and Isolation":"14 Optocouplers and Isolation",
"Thyristors and TRIACs":"15 Thyristors and TRIACs","Passive Components Quick Reference":"16 Passive Components Quick Reference",
"Power, Regulators and Protection":"17 Power, Regulators and Protection",
"Switches Displays and Interface Devices":"18 Switches Displays and Interface Devices",
"Clock, Timers and Oscillators":"19 Clock, Timers and Oscillators",
"Digital Systems and Signals":"20 Digital Systems and Signals",
"Number Systems and Binary Codes":"21 Number Systems and Binary Codes","Code Converters":"22 Code Converters",
"Boolean Algebra and Logic Gates":"23 Boolean Algebra and Logic Gates","Logic Minimization":"24 Logic Minimization",
"Combinational Logic":"25 Combinational Logic","Multiplexers and Demultiplexers":"26 Multiplexers and Demultiplexers",
"Decoders and Encoders":"27 Decoders and Encoders","Comparators and Parity":"28 Comparators and Parity",
"Arithmetic Circuits":"29 Arithmetic Circuits","Sequential Circuits and State Machines":"30 Sequential Circuits and State Machines",
"Counters and Shift Registers":"31 Counters and Shift Registers",
"Logic Families and CPU Architecture":"32 Logic Families and CPU Architecture",
"Logic IC Families and Selection":"33 Logic IC Families and Selection",
"Converters Memory and PLDs":"34 Converters Memory and PLDs","ADC and DAC Fundamentals":"35 ADC and DAC Fundamentals",
"Memory Devices and Programmable Logic":"36 Memory Devices and Programmable Logic"}
pat=re.compile(r'\[\[([^\]|#]+)(#[^\]|]*)?(?:\|([^\]]*))?\]\]')
def fix(t):
 def sub(x):
  target=x.group(1); anchor=x.group(2) or ""; alias=x.group(3)
  leaf=target.rsplit("/",1)[-1].removesuffix(".md")
  if leaf in m:
   target=target[:len(target)-len(leaf)]+m[leaf]
  if alias in ("11 MOSFET","12 JFET"): alias=alias.split(" ",1)[1]
  return "[["+target+anchor+(("|"+alias) if alias is not None else "")+"]]"
 return pat.sub(sub,t)
for f in [p for p in base.rglob("*.md") if ".audit-backup-" not in p.parts and "_assets" not in p.parts]:
 t=f.read_text(encoding="utf-8")
 f.write_text(fix(t),encoding="utf-8")
print("Updated Obsidian wikilink targets and preserved aliases.")
