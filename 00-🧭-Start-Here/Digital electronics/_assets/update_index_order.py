from pathlib import Path
p=Path(r"/home/moon/Documents/IoT/Embedded/Notes/Embedded/00-🧭-Start-Here/Digital electronics/00 Digital Electronics Index.md")
t=p.read_text(encoding="utf-8")
a=t.index("## Learning route")
z=t.index("## Core digital electronics")
section="""## Learning route

Follow the folders in this order. The note numbers continue from 03 through 36.

| Folder | Learning category | Number range |
|---|---|---:|
| [[01 Electrical Foundations/03 Ohms Law|01 Electrical Foundations]] | Voltage, current, passive components and semiconductor basics | 03–08 |
| [[02 Semiconductor and Switching/09 Diode|02 Semiconductor and Switching]] | Diodes, transistors, switching and isolation | 09–16 |
| [[03 Digital Foundations/17 Digital Systems and Signals|03 Digital Foundations]] | Signals, number systems, codes, gates and Boolean simplification | 17–21 |
| [[04 Combinational Logic/22 Combinational Logic|04 Combinational Logic]] | MUX, decoders, comparators and arithmetic circuits | 22–26 |
| [[05 Sequential Logic/27 Sequential Circuits and State Machines|05 Sequential Logic]] | Latches, flip-flops, counters and state machines | 27–28 |
| [[06 System Architecture/29 Logic Families and CPU Architecture|06 System Architecture]] | Logic families, IC selection, ADC/DAC, memory and PLDs | 29–33 |
| [[07 Hardware Interfaces/34 Switches Displays and Interface Devices|07 Hardware Interfaces]] | Switches, displays, timing, power and protection | 34–36 |

**Learning rule:** Finish one folder's checkpoint in the Study Order before moving to the next folder.

"""
t=t[:a]+section+t[z:]
t=t.replace("| [[02 Semiconductor and Switching/09 Diode|08 Diode]]","| [[02 Semiconductor and Switching/09 Diode|09 Diode]]")
p.write_text(t,encoding="utf-8")
