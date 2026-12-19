from pathlib import Path
p=Path(r"/home/moon/Documents/IoT/Embedded/Notes/Embedded/00-🧭-Start-Here/Digital electronics/01 Electrical Foundations/03 Ohms Law.md")
t=p.read_text(encoding="utf-8")
t=t.replace("../../_assets/ohms-law-measurement.svg","../_assets/ohms-law-measurement.svg")
p.write_text(t,encoding="utf-8")
print("Corrected the image path to ../_assets/ohms-law-measurement.svg")
print("Target exists:", (p.parent/"../_assets/ohms-law-measurement.svg").resolve().exists())
