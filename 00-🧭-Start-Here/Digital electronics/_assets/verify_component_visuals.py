from pathlib import Path
import re, xml.etree.ElementTree as ET
root=Path(r'/home/moon/Documents/IoT/Embedded/Notes/Embedded/00-🧭-Start-Here/Digital electronics')
notes=['01 Electrical Foundations/04 Resistor.md','01 Electrical Foundations/05 Capacitor.md','01 Electrical Foundations/06 Inductor.md','01 Electrical Foundations/07 Semiconductor and Discrete Devices.md']
for n in notes:
 p=root/n; s=p.read_text(encoding='utf-8'); print('\nNOTE',n)
 for a,b in re.findall(r'!\[([^]]*)\]\(([^)]+)\)',s):
  q=(p.parent/b).resolve(); print(('OK' if q.exists() else 'BROKEN'),b,'|',a)
for p in sorted((root/'_assets').glob('*symbols*.svg'))+list((root/'_assets').glob('inductor-symbols-and-circuits.svg'))+list((root/'_assets').glob('semiconductor-foundations.svg')):
 try: ET.parse(p); print('SVG VALID',p.name)
 except Exception as e: print('SVG INVALID',p.name,e)
