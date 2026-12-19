from pathlib import Path
import re
root=Path(r'/home/moon/Documents/IoT/Embedded/Notes/Embedded/00-🧭-Start-Here/Digital electronics')
folder=root/'01 Electrical Foundations'
changes={
'04 Resistor.md': [
('../../_assets/resistor-circuit-guide.svg','../_assets/resistor-circuit-guide.svg'),
('##  Practical resistor circuit diagrams','## Resistor Circuit Diagrams'),
('## 🔧 More practical applications','## More Practical Applications'),
('![Resistor applications: LED current limiting and voltage divider](../_assets/resistor-circuit-guide.svg)','![Resistor applications: LED current limiting and voltage divider](../_assets/resistor-circuit-guide.svg)\n\n![Resistor schematic symbols: IEC, ANSI, variable resistor and potentiometer](../_assets/resistor-symbols.svg)'),
],
'05 Capacitor.md': [
('../../_assets/capacitor-circuit-guide.svg','../_assets/capacitor-circuit-guide.svg'),
('##  Capacitor circuit diagrams','## Capacitor Circuit Diagrams'),
('## 🔌 Practical capacitor circuits','## Practical Capacitor Circuits'),
('![Capacitor applications: AC coupling, supply decoupling and RC timing](../_assets/capacitor-circuit-guide.svg)','![Capacitor applications: AC coupling, supply decoupling and RC timing](../_assets/capacitor-circuit-guide.svg)\n\n![Capacitor schematic symbols: non-polarized, polarized and variable](../_assets/capacitor-symbols.svg)'),
],
'06 Inductor.md': [
('![[inductor-field.svg|700]]','![Inductor schematic symbols, magnetic core and circuit applications](../_assets/inductor-symbols-and-circuits.svg)'),
],
'07 Semiconductor and Discrete Devices.md': [
('![[energy-bands.svg|782]]','![Conceptual semiconductor energy bands and PN junction structure](../_assets/semiconductor-foundations.svg)'),
('![[pn-junction-bias.svg|782]]','![PN junction, depletion region and semiconductor structure](../_assets/diode-bias.svg)'),
('![[npn-low-side-switch-v2.svg|782]]','![NPN and PNP transistor schematic symbols](../_assets/bjt-symbols.svg)\n\n![BJT low-side switching circuit](../_assets/bjt-low-side.svg)'),
]
}
for name,repls in changes.items():
 p=folder/name; s=p.read_text(encoding='utf-8')
 for old,new in repls:
  if old not in s: print('NOT FOUND',name,old[:70])
  s=s.replace(old,new)
 p.write_text(s,encoding='utf-8'); print('UPDATED',p.name)
