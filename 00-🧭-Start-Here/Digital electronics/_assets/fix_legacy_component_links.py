from pathlib import Path
import re
b=Path(r"/home/moon/Documents/IoT/Embedded/Notes/Embedded/00-🧭-Start-Here/Digital electronics")
alias={"Resistor":"04 Resistor","Capacitor":"05 Capacitor","Capacitors":"05 Capacitor","Inductor":"06 Inductor","Inductors":"06 Inductor"}
pat=re.compile(r'\[\[([^\]|#]+)(#[^\]|]*)?(?:\|([^\]]*))?\]\]')
for f in b.rglob("*.md"):
    if any(x.startswith(".audit-backup-") for x in f.parts) or "_assets" in f.parts: continue
    t=f.read_text(encoding="utf-8")
    def sub(m):
        target=m.group(1); leaf=target.rsplit("/",1)[-1]
        if leaf in alias: target=target[:-len(leaf)]+alias[leaf]
        return "[["+target+(m.group(2) or "")+(("|"+m.group(3)) if m.group(3) is not None else "")+"]]"
    f.write_text(pat.sub(sub,t),encoding="utf-8")
print("Updated legacy passive-component links.")
