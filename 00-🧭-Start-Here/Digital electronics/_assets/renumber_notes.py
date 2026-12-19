from pathlib import Path
import re, json

base = Path(r"/home/moon/Documents/IoT/Embedded/Notes/Embedded/00-🧭-Start-Here/Digital electronics")

# One continuous learning order across the active notes. Backups and _assets are excluded.
ordered = [
"Digital Electronics Index.md",
"00 Digital Electronics Study Order.md",
"Course Syllabus.md",
"01 Fundamentals/Law/Ohms Law.md",
"05 Components/01.Resistor.md",
"05 Components/02.Capacitor.md",
"05 Components/03.Inductors.md",
"05 Components/04.Semiconductor and Discrete Devices.md",
"05 Components/Diode.md",
"05 Components/Diode Types and Applications.md",
"05 Components/BJT Transistor.md",
"05 Components/MOSFET.md",
"05 Components/JFET.md",
"05 Components/Power Switching Devices.md",
"05 Components/Optocouplers and Isolation.md",
"05 Components/Thyristors and TRIACs.md",
"05 Components/Passive Components Quick Reference.md",
"05 Components/Power, Regulators and Protection.md",
"05 Components/Switches Displays and Interface Devices.md",
"05 Components/Clock, Timers and Oscillators.md",
"01 Fundamentals/Digital Systems and Signals.md",
"01 Fundamentals/Number Systems and Binary Codes.md",
"01 Fundamentals/Code Converters.md",
"02 Logic Design/Boolean Algebra and Logic Gates.md",
"02 Logic Design/Logic Minimization.md",
"02 Logic Design/Combinational Logic.md",
"02 Logic Design/Multiplexers and Demultiplexers.md",
"02 Logic Design/Decoders and Encoders.md",
"02 Logic Design/Comparators and Parity.md",
"02 Logic Design/Arithmetic Circuits.md",
"03 Sequential Logic/Sequential Circuits and State Machines.md",
"03 Sequential Logic/Counters and Shift Registers.md",
"04 System Architecture/Logic Families and CPU Architecture.md",
"04 System Architecture/Logic IC Families and Selection.md",
"04 System Architecture/Converters Memory and PLDs.md",
"04 System Architecture/ADC and DAC Fundamentals.md",
"04 System Architecture/Memory Devices and Programmable Logic.md",
]
missing = [x for x in ordered if not (base/x).is_file()]
if missing:
    raise SystemExit("ABORT: missing files: " + repr(missing))

# Build old-path -> new-path and old-name -> new-name maps.
mapping = {}
for i, rel in enumerate(ordered):
    p = Path(rel)
    newname = f"{i:02d} {p.stem}.md"
    mapping[rel] = str(p.with_name(newname)).replace("\\", "/")

# Update references in active Markdown and the canvas before renaming.
files = [p for p in base.rglob("*.md") if ".audit-backup-" not in p.parts and "_assets" not in p.parts]
canvas_files = list(base.glob("*.canvas"))
for f in files + canvas_files:
    try:
        txt = f.read_text(encoding="utf-8")
    except Exception:
        continue
    for old, new in mapping.items():
        old_stem = Path(old).stem
        new_stem = Path(new).stem
        # Full vault-relative target and bare note target references.
        txt = txt.replace(old, new)
        txt = txt.replace(old_stem + ".md", new_stem + ".md")
        # Bare wikilink target (avoid altering aliases after |).
        txt = re.sub(r'(?<![\w/])' + re.escape(old_stem) + r'(?=(?:#[^|\]]*)?(?:\|[^\]]*)?\]\])',
                     new_stem, txt)
    f.write_text(txt, encoding="utf-8")

# Rename in place; two-phase names prevent collisions.
temps = {}
for old, new in mapping.items():
    src = base/old
    tmp = src.with_name("__renaming__" + src.name)
    src.rename(tmp)
    temps[old] = tmp
for old, new in mapping.items():
    dst = base/new
    dst.parent.mkdir(parents=True, exist_ok=True)
    temps[old].rename(dst)

print("RENAMED", len(mapping), "notes")
for old, new in mapping.items():
    print(old, "->", new)
