from pathlib import Path
import re
b=Path(r"/home/moon/Documents/IoT/Embedded/Notes/Embedded/00-🧭-Start-Here/Digital electronics")
moves={
"05 Components/17 Power, Regulators and Protection.md":"05 Components/19 Power, Regulators and Protection.md",
"05 Components/18 Switches Displays and Interface Devices.md":"05 Components/17 Switches Displays and Interface Devices.md",
"05 Components/19 Clock, Timers and Oscillators.md":"05 Components/18 Clock, Timers and Oscillators.md"}
for a in moves:
    if not (b/a).is_file(): raise SystemExit("Missing "+a)
for f in [p for p in b.rglob("*.md") if not any(x.startswith(".audit-backup-") for x in p.parts) and "_assets" not in p.parts]:
    t=f.read_text(encoding="utf-8")
    for a,d in moves.items():
        old=Path(a).stem; new=Path(d).stem
        t=t.replace(a,d)
        t=re.sub(r'\[\[([^\]|#]*?/)?'+re.escape(old)+r'(?=([#|][^\]]*)?\]\])',
                 lambda m:'[['+(m.group(1) or '')+new,t)
    f.write_text(t,encoding="utf-8")
temps={}
for a,d in moves.items():
    src=b/a; tmp=src.with_name("__swap__"+src.name); src.rename(tmp); temps[a]=tmp
for a,d in moves.items(): temps[a].rename(b/d)
print("Aligned final component filenames with study steps 31–33.")
